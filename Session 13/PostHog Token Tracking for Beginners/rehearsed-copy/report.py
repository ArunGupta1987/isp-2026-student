"""Send one $ai_generation event per Claude Code model call to PostHog.

Trace = one prompt you typed (promptId). Main-session calls are spans named
"main"; each helper's calls are spans named after the helper (its description)
and point at the main call that launched it. Numbers only: no prompts/answers.
A call is sent once: deterministic event uuid + a local sent.json ledger.
"""
import json
import re
import urllib.request
import uuid
from pathlib import Path

HERE = Path(__file__).parent
LEDGER = HERE / "sent.json"


def load_env(path):
    env = {}
    for line in Path(path).read_text().splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            k, v = line.split("=", 1)
            env[k.strip()] = v.strip().strip('"').strip("'")
    return env


def rows(path):
    with open(path, encoding="utf-8") as f:
        for line in f:
            try:
                yield json.loads(line)
            except ValueError:
                pass


def calls_in(path, span_name, trace_for_row, parent_for_row):
    """Yield one dict per distinct model call (assistant rows repeat per content block)."""
    seen = set()
    prompt = None
    for r in rows(path):
        if r.get("type") == "user" and r.get("promptId"):
            prompt = r["promptId"]
        if r.get("type") != "assistant":
            continue
        m = r.get("message", {})
        u = m.get("usage")
        if not u or not m.get("id") or m["id"] in seen:
            continue
        seen.add(m["id"])
        yield {
            "id": m["id"],
            "trace": trace_for_row(prompt),
            "span": span_name,
            "parent": parent_for_row,
            "model": m.get("model"),
            "ts": r.get("timestamp"),
            "in": u.get("input_tokens", 0),
            "out": u.get("output_tokens", 0),
            "cache_read": u.get("cache_read_input_tokens", 0),
            "cache_write": u.get("cache_creation_input_tokens", 0),
        }


def collect(project_dir):
    out = []
    for session in sorted(project_dir.glob("*.jsonl")):
        # tool_use id -> id of the main call that issued it (to parent helpers)
        spawner = {}
        for r in rows(session):
            m = r.get("message", {})
            if r.get("type") == "assistant" and isinstance(m.get("content"), list):
                for b in m["content"]:
                    if b.get("type") == "tool_use":
                        spawner[b["id"]] = m.get("id")
        out += list(calls_in(session, "main", lambda p: p, None))
        for sub in sorted((project_dir / session.stem / "subagents").glob("agent-*.jsonl")):
            meta_path = sub.with_suffix(".meta.json")
            meta = json.loads(meta_path.read_text()) if meta_path.exists() else {}
            name = meta.get("description") or meta.get("agentType") or sub.stem
            out += list(calls_in(sub, name, lambda p: p, spawner.get(meta.get("toolUseId"))))
    return out


def main():
    env = load_env(HERE / ".env")
    slug = re.sub(r"[^A-Za-z0-9]", "-", str(HERE))
    project_dir = Path.home() / ".claude" / "projects" / slug
    sent = set(json.loads(LEDGER.read_text())) if LEDGER.exists() else set()
    url = env["POSTHOG_HOST"].rstrip("/") + "/i/v0/e/"
    n_sent = n_skipped = 0
    for c in collect(project_dir):
        if c["id"] in sent:
            n_skipped += 1
            continue
        props = {
            "$ai_trace_id": c["trace"],
            "$ai_span_id": c["id"],
            "$ai_span_name": c["span"],
            "$ai_model": c["model"],
            "$ai_provider": "anthropic",
            "$ai_input_tokens": c["in"],
            "$ai_output_tokens": c["out"],
            "$ai_cache_read_input_tokens": c["cache_read"],
            "$ai_cache_creation_input_tokens": c["cache_write"],
        }
        if c["parent"]:
            props["$ai_parent_id"] = c["parent"]
        event = {
            "api_key": env["POSTHOG_KEY"],
            "event": "$ai_generation",
            "distinct_id": "asha-loan-desk",
            "uuid": str(uuid.uuid5(uuid.NAMESPACE_URL, "claude-call/" + c["id"])),
            "timestamp": c["ts"],
            "properties": props,
        }
        req = urllib.request.Request(
            url, data=json.dumps(event).encode(),
            headers={"Content-Type": "application/json"}, method="POST",
        )
        with urllib.request.urlopen(req) as resp:
            ok = resp.status == 200
        if ok:
            sent.add(c["id"])
            LEDGER.write_text(json.dumps(sorted(sent)))  # save as we go
            n_sent += 1
            print(f"sent  {c['span']:<28} {c['model']}  in={c['in']} out={c['out']}")
    print(f"done: {n_sent} sent, {n_skipped} already sent")


if __name__ == "__main__":
    main()
