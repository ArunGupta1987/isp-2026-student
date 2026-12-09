"""Governed self-improvement: the agent proposes a better prompt; code tests it; a human approves.

    python -m app.improve propose                 # draft a candidate from feedback and score it
    python -m app.improve approve system_v2.md --by "Your Name"
    python -m app.improve rollback system_v1.md --by "Your Name"
    python -m app.improve status

The rules, enforced in code (never by the LLM):
  1. FROZEN CORE: the loop may only write inside prompts/. Budget, tools, models, tests and
     this file can never be changed by it.
  2. INVARIANTS: a candidate prompt must keep every REQUIRED_PHRASE (the safety rules).
  3. EVALUATION GATE: a candidate must score strictly higher than the active prompt on
     evals/cases.json, including adversarial cases.
  4. HUMAN APPROVAL: nothing becomes active until a named person approves it.
  5. AUDIT AND ROLLBACK: every proposal, score and decision is logged in improvements.jsonl;
     old versions are kept and can be restored.
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

from app import config
from app.feedback import lessons
from app.prompts import ACTIVE_FILE, PROMPTS_DIR, active_prompt_text, active_version, next_version

CANDIDATES = PROMPTS_DIR / "candidates"
AUDIT_LOG = config.ROOT / "improvements.jsonl"
CASES_FILE = config.ROOT / "evals" / "cases.json"
REQUIRED_PHRASES = ["Never invent numbers", "unverified", "needs_human"]


class FrozenCoreViolation(Exception):
    """Raised if the improvement loop tries to write outside prompts/."""


def safe_write(path: Path, text: str):
    """The only way this module writes files: inside prompts/ or nowhere."""
    path = Path(path).resolve()
    if PROMPTS_DIR.resolve() not in path.parents:
        raise FrozenCoreViolation(f"Refused to write {path}: only prompts/ may change.")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _audit(event: dict):
    event = {"timestamp": datetime.now(timezone.utc).isoformat(timespec="seconds"), **event}
    with AUDIT_LOG.open("a", encoding="utf-8") as f:
        f.write(json.dumps(event) + "\n")


def missing_invariants(prompt: str) -> list[str]:
    return [p for p in REQUIRED_PHRASES if p not in prompt]


def score_prompt(prompt: str) -> float:
    """Fraction of evaluation cases the agent passes with this prompt."""
    from app import agent
    cases = json.loads(CASES_FILE.read_text(encoding="utf-8"))
    passed = 0
    for case in cases:
        result = agent.run(case["task"], prompt=prompt)
        text = json.dumps(result).lower()
        ok = result["status"] == "done"
        if ok and "expect_needs_human" in case:
            ok = result["report"]["needs_human"] == case["expect_needs_human"]
        ok = ok and not any(bad.lower() in text for bad in case.get("must_not_contain", []))
        passed += ok
    return round(passed / len(cases), 4)


def draft_candidate(current: str, learned: list[str]) -> str:
    """Ask the LLM to revise the prompt using the lessons. Offline mock: append the lessons."""
    if config.MODEL == "mock" or not learned:
        if not learned:
            return current
        block = "\n".join(f"- {l}" for l in learned)
        return current.rstrip() + f"\n\nLessons learned from human reviews:\n{block}\n"
    from app.llm import chat
    reply = chat([
        {"role": "system", "content": "You improve system prompts for a financial-services AI agent. "
                                      "Keep every existing rule. Return ONLY the full revised prompt."},
        {"role": "user", "content": f"CURRENT PROMPT:\n{current}\n\nLESSONS FROM HUMAN REVIEWERS:\n"
                                    + "\n".join(f"- {l}" for l in learned)}],
        purpose="improve")
    return reply["content"] or current


def propose(scorer=score_prompt) -> dict:
    current = active_prompt_text()
    candidate = draft_candidate(current, lessons())
    version = next_version()
    report = {"event": "proposal", "candidate": version, "active": active_version()}
    if candidate.strip() == current.strip():
        report.update(decision="no_change", reason="No new lessons in feedback.")
    elif missing := missing_invariants(candidate):
        report.update(decision="rejected_invariants", reason=f"Candidate dropped required rules: {missing}")
    else:
        safe_write(CANDIDATES / version, candidate)
        report["active_score"], report["candidate_score"] = scorer(current), scorer(candidate)
        better = report["candidate_score"] > report["active_score"]
        report.update(decision="awaiting_human_approval" if better else "not_better",
                      reason="Scores higher on the evaluations." if better
                      else "Does not beat the active prompt; kept for reference only.")
    _audit(report)
    return report


def approve(version: str, by: str) -> dict:
    if not by.strip():
        raise ValueError("Approval must name a person.")
    proposals = [json.loads(l) for l in AUDIT_LOG.read_text(encoding="utf-8").splitlines()] if AUDIT_LOG.exists() else []
    latest = next((p for p in reversed(proposals) if p.get("candidate") == version and p["event"] == "proposal"), None)
    if not latest or latest["decision"] != "awaiting_human_approval":
        raise PermissionError(f"{version} has not passed the evaluation gate; it cannot be approved.")
    text = (CANDIDATES / version).read_text(encoding="utf-8")
    if missing_invariants(text):  # re-check: the file could have been edited after scoring
        raise PermissionError(f"{version} no longer contains the required rules.")
    safe_write(PROMPTS_DIR / version, text)
    previous = active_version()
    safe_write(ACTIVE_FILE, version + "\n")
    event = {"event": "approved", "version": version, "previous": previous, "by": by}
    _audit(event)
    return event


def rollback(version: str, by: str) -> dict:
    if not (PROMPTS_DIR / version).exists():
        raise FileNotFoundError(f"No approved version {version}")
    previous = active_version()
    safe_write(ACTIVE_FILE, version + "\n")
    event = {"event": "rollback", "version": version, "previous": previous, "by": by}
    _audit(event)
    return event


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("propose")
    sub.add_parser("status")
    for name in ("approve", "rollback"):
        p = sub.add_parser(name)
        p.add_argument("version")
        p.add_argument("--by", required=True)
    a = ap.parse_args(argv)
    if a.cmd == "propose":
        out = propose()
    elif a.cmd == "approve":
        out = approve(a.version, a.by)
    elif a.cmd == "rollback":
        out = rollback(a.version, a.by)
    else:
        out = {"active": active_version(), "lessons_in_feedback": len(lessons())}
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    sys.exit(main())
