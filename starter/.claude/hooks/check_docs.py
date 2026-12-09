"""Keeps docs/ (Products, Design, Planning, decisions) in step with the Spec Kit specs. Standard library only.

Two uses:
    python .claude/hooks/check_docs.py              the check: exits 1, listing each problem, if docs/ is out of step
                                                    (run by GitHub's automatic checks on every push)
    python .claude/hooks/check_docs.py --stop-hook  used by Claude Code (.claude/settings.json) each time it finishes a
                                                    reply: if a spec, plan or tasks file changed after docs/ was last
                                                    synced, it asks Claude to run /speckit-docs-sync before stopping
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
DOCS = ROOT / "docs"
SPECS = ROOT / "specs"
STAMP = ROOT / ".specify" / "docs-sync-stamp"     # written by /speckit-docs-sync each time it runs
SPEC_FILES = ("spec.md", "plan.md", "tasks.md")
DOC_FOLDERS = ("Products", "Design", "Planning", "decisions")
GRACE_SECONDS = 120                                 # ignore tiny time differences (for example right after a clone)
STATUS = re.compile(r"\*\*Status:\*\*\s*(proposed|accepted|superseded by ADR (\d{4}))", re.I)


def problems() -> list[str]:
    found = []
    req_file = DOCS / "Products" / "requirements.md"
    req_text = req_file.read_text(encoding="utf-8") if req_file.exists() else ""
    if not req_text:
        found.append("docs/Products/requirements.md is missing")
    for spec in sorted(SPECS.glob("*/spec.md")):
        folder = spec.parent.name
        ids = sorted(set(re.findall(r"\*\*(FR-\d+)\*\*", spec.read_text(encoding="utf-8"))))
        lines = [line for line in req_text.splitlines() if folder in line]
        for fr in ids:
            if not any(re.search(rf"\b{fr}\b", line) for line in lines):
                found.append(f"{fr} of specs/{folder} is not listed in docs/Products/requirements.md")
    records = sorted((DOCS / "decisions").glob("[0-9][0-9][0-9][0-9]-*.md"))
    numbers = [r.name[:4] for r in records]
    for n in sorted({n for n in numbers if numbers.count(n) > 1}):
        found.append(f"two decision records share the number {n}: renumber one")
    for rec in records:
        if rec.name.startswith("0000"):
            continue                                # the template
        m = STATUS.search(rec.read_text(encoding="utf-8"))
        if not m:
            found.append(f"docs/decisions/{rec.name} has no Status (proposed, accepted, or superseded by ADR NNNN)")
        elif m.group(2) and m.group(2) not in numbers:
            found.append(f"docs/decisions/{rec.name} says it is superseded by ADR {m.group(2)}, which does not exist")
    return found


def newest(paths) -> float:
    times = [p.stat().st_mtime for p in paths if p.is_file()]
    return max(times) if times else 0.0


def stop_hook() -> int:
    try:
        event = json.loads(sys.stdin.read() or "{}")
    except json.JSONDecodeError:
        event = {}
    if event.get("stop_hook_active"):
        return 0                                    # already asked once in this reply; never loop
    specs_changed = newest(p for name in SPEC_FILES for p in SPECS.glob(f"*/{name}"))
    last_sync = max(newest([STAMP]), newest(p for f in DOC_FOLDERS for p in (DOCS / f).rglob("*.md")))
    if specs_changed and specs_changed > last_sync + GRACE_SECONDS:
        print(json.dumps({"decision": "block", "reason": (
            "A spec, plan or tasks file changed after the project documents were last synced. Run /speckit-docs-sync "
            "now: propose the updates to docs/ (Products, Design, Planning, decisions), ask the person to approve "
            "them, and record any new or changed decision as a decision record.")}))
    return 0


def main() -> int:
    if "--stop-hook" in sys.argv:
        return stop_hook()
    found = problems()
    if not found:
        print("docs/ is in step with the specs: every requirement is listed and every decision record has a valid status.")
        return 0
    print("docs/ is out of step with the specs. Run /speckit-docs-sync in Claude Code to fix:")
    for p in found:
        print(f"  - {p}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
