"""Human feedback on the agent's work: the raw material for self-improvement (level 1).

Every approve / reject / override from a person is recorded with who gave it and why.
The improvement loop turns reject and override notes into "lessons learned".
"""
import json
from datetime import datetime, timezone

from app import config

FEEDBACK_FILE = config.ROOT / "feedback.jsonl"
VERDICTS = {"approve", "reject", "override"}


def record_feedback(case: str, verdict: str, note: str, by: str) -> dict:
    if verdict not in VERDICTS:
        raise ValueError(f"verdict must be one of {sorted(VERDICTS)}")
    if not by.strip():
        raise ValueError("feedback must say who gave it")
    entry = {"timestamp": datetime.now(timezone.utc).isoformat(timespec="seconds"),
             "case": case, "verdict": verdict, "note": note.strip(), "by": by.strip()}
    with FEEDBACK_FILE.open("a", encoding="utf-8") as f:
        f.write(json.dumps(entry) + "\n")
    return entry


def load_feedback() -> list[dict]:
    if not FEEDBACK_FILE.exists():
        return []
    return [json.loads(line) for line in FEEDBACK_FILE.read_text(encoding="utf-8").splitlines() if line.strip()]


def lessons() -> list[str]:
    """Distinct notes from rejections and overrides, oldest first."""
    seen, out = set(), []
    for e in load_feedback():
        if e["verdict"] in {"reject", "override"} and e["note"] and e["note"] not in seen:
            seen.add(e["note"])
            out.append(e["note"])
    return out
