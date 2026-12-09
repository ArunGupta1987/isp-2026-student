"""Web research (Session 6) on the REAL web, with the guardrails in code.

    python -m app.web_research "Kandla Mundra port operations September 2026"

What the guardrails are, and where they live:
1. Only sites on the allowlist (data/web/allowlist.json), only https. Add a site only after reading its terms.
2. Public pages only: if a page asks for a login or a captcha, the agent stops and a person checks by hand.
   (Getting past a captcha is evading bot detection. The agent never does it.)
3. robots.txt is respected. Pages are read slowly, one at a time, never crawled.
4. Every page is saved as a snapshot (URL, time, SHA-256 of the text) in data/web/snapshots/, so every quote can
   be checked later against exactly what the agent read, even if the page changes.
5. What a web page says is SOFT evidence: it can point the investigation somewhere, never prove anything alone.
6. Real web only for public subjects (a sector, a port, a listed company), never to profile a real private person.
   The example case is fictional, so its pages are synthetic snapshots on fictional *.example sites.

Modes: WEB_MODE=offline (the default) uses only saved snapshots, so class and tests run with no network.
WEB_MODE=live reads new pages with agent-browser (npm install -g agent-browser; agent-browser install), or plain
HTTPS if it is not installed, and searches with the Brave Search API if BRAVE_API_KEY is set.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.parse
import urllib.request
import urllib.robotparser
from datetime import datetime, timezone
from pathlib import Path

from app.models import Source

WEB = Path(__file__).resolve().parent.parent / "data" / "web"
USER_AGENT = "AgenticFinanceStarter-coursework/1.0 (teaching project; reads public pages only)"
BLOCKED = re.compile(r"captcha|verify you are (a )?human|sign in to continue|log ?in to continue|access denied", re.I)


class WebRefused(Exception):
    """The guardrails stopped this request. The reason says what a person should do instead."""


def _config() -> dict:
    return json.loads((WEB / "allowlist.json").read_text(encoding="utf-8"))


def url_id(url: str) -> str:
    return "web:" + hashlib.sha1(url.encode()).hexdigest()[:8]


def allowed(url: str) -> bool:
    """Code decides which sites the agent may read: https, and the host (or its parent) on the allowlist."""
    u = urllib.parse.urlparse(url)
    host = (u.hostname or "").lower()
    return u.scheme == "https" and any(host == d or host.endswith("." + d) for d in _config()["domains"])


def _robots_ok(url: str) -> bool:
    u = urllib.parse.urlparse(url)
    rp = urllib.robotparser.RobotFileParser(f"{u.scheme}://{u.netloc}/robots.txt")
    try:
        rp.read()
    except OSError:
        return False                                   # cannot check the rules: do not read
    return rp.can_fetch(USER_AGENT, url)


def _read_live(url: str) -> str:
    """Read a public page as text: agent-browser if installed (it re-checks the allowlist itself), else plain HTTPS."""
    host = urllib.parse.urlparse(url).hostname
    if shutil.which("agent-browser"):
        out = subprocess.run(["agent-browser", "read", url, "--allowed-domains", host, "--max-output", "20000"],
                             capture_output=True, text=True, timeout=90)
        if out.returncode == 0:
            return out.stdout
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=30) as r:           # noqa: S310 (https and allowlist checked above)
        html = r.read(2_000_000).decode("utf-8", errors="replace")
    html = re.sub(r"(?is)<(script|style).*?</\1>", " ", html)
    return re.sub(r"[ \t]+", " ", re.sub(r"(?s)<[^>]+>", "\n", html))


def fetch(url: str) -> dict:
    """A snapshot of one page: the saved copy if there is one, otherwise (live mode only) a fresh, guarded read."""
    if not allowed(url):
        raise WebRefused(f"{url} is not on the allowlist (data/web/allowlist.json).")
    saved = WEB / "snapshots" / f"{url_id(url)[4:]}.json"
    if saved.exists():
        return json.loads(saved.read_text(encoding="utf-8"))
    if os.getenv("WEB_MODE", "offline") != "live":
        raise WebRefused(f"No saved copy of {url}, and WEB_MODE is offline.")
    if not _robots_ok(url):
        raise WebRefused(f"{url}: robots.txt does not allow automated reading. A person can read it by hand.")
    text = _read_live(url)
    if BLOCKED.search(text[:3000]):
        raise WebRefused(f"{url} asks for a login or a captcha. The agent stops here; a person checks by hand.")
    snap = {"url": url, "fetched_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "sha256": hashlib.sha256(text.encode()).hexdigest(), "text": text.strip()}
    saved.parent.mkdir(parents=True, exist_ok=True)
    saved.write_text(json.dumps(snap, indent=2), encoding="utf-8")
    return snap


def as_evidence(snap: dict) -> Source:
    """SOFT evidence, one located line per paragraph ([para 2]), with where and when it was read."""
    paras = [re.sub(r"\s+", " ", p).strip() for p in re.split(r"\n\s*\n", snap["text"]) if p.strip()]
    lines = []
    for i, p in enumerate(paras, 1):
        lines.append(f"[para {i}] {p}")
    head = f"Web page {snap['url']} read {snap['fetched_at']} (sha256 {snap['sha256'][:12]})."
    return Source(id=url_id(snap["url"]), kind="web_page", content=head + "\n" + "\n".join(lines))


def search(query: str) -> list[str]:
    """Result URLs for a query: saved results offline; the Brave Search API live. Only allowlisted URLs survive."""
    saved = json.loads((WEB / "searches.json").read_text(encoding="utf-8"))
    if query in saved or os.getenv("WEB_MODE", "offline") != "live":
        urls = saved.get(query, [])
    else:
        key = os.getenv("BRAVE_API_KEY")
        if not key:
            raise WebRefused("Live search needs BRAVE_API_KEY (or add saved results to data/web/searches.json).")
        req = urllib.request.Request("https://api.search.brave.com/res/v1/web/search?" + urllib.parse.urlencode({"q": query}),
                                     headers={"X-Subscription-Token": key, "Accept": "application/json"})
        with urllib.request.urlopen(req, timeout=30) as r:       # noqa: S310
            urls = [x["url"] for x in json.load(r).get("web", {}).get("results", [])]
    return [u for u in urls if allowed(u)]


def research(query: str, k: int = 3) -> tuple[dict[str, Source], list[str]]:
    """Search, then read up to k allowed pages. Returns (evidence, what the guardrails refused and why)."""
    found, refused = {}, []
    for url in search(query)[:k]:
        try:
            e = as_evidence(fetch(url))
            found[e.id] = e
        except WebRefused as why:
            refused.append(str(why))
    return found, refused


if __name__ == "__main__":
    ev, no = research(" ".join(sys.argv[1:]) or "Kandla Mundra port operations September 2026")
    for e in ev.values():
        print(f"--- {e.id} ({e.kind}, {'HARD' if e.hard else 'SOFT'})\n{e.content}\n")
    for r in no:
        print("REFUSED:", r)
