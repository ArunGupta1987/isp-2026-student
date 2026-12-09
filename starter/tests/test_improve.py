"""Tests for governed self-improvement: frozen core, invariants, evaluation gate,
human approval, audit log and rollback. All offline."""
import json
import shutil

import pytest

from app import feedback, improve, prompts


@pytest.fixture(autouse=True)
def sandbox(tmp_path, monkeypatch):
    """Run against a copy of prompts/ so tests never change the real active prompt."""
    pdir = tmp_path / "prompts"
    shutil.copytree(prompts.PROMPTS_DIR, pdir, ignore=shutil.ignore_patterns("candidates"))
    for mod in (prompts, improve):
        monkeypatch.setattr(mod, "PROMPTS_DIR", pdir)
        monkeypatch.setattr(mod, "ACTIVE_FILE", pdir / "ACTIVE")
    monkeypatch.setattr(improve, "CANDIDATES", pdir / "candidates")
    monkeypatch.setattr(improve, "AUDIT_LOG", tmp_path / "improvements.jsonl")
    monkeypatch.setattr(feedback, "FEEDBACK_FILE", tmp_path / "feedback.jsonl")
    monkeypatch.setattr(improve.config, "MODEL", "mock")
    return tmp_path


def give_lesson(text="Always compare GST turnover with bank credits month by month."):
    feedback.record_feedback("case-1", "reject", text, "Reviewer A")


def test_no_feedback_means_no_change():
    assert improve.propose(scorer=lambda p: 0.5)["decision"] == "no_change"


def test_candidate_that_is_not_better_is_not_offered_for_approval():
    give_lesson()
    report = improve.propose(scorer=lambda p: 0.5)          # same score for both
    assert report["decision"] == "not_better"
    with pytest.raises(PermissionError):
        improve.approve(report["candidate"], by="Reviewer B")
    assert prompts.active_version() == "system_v1.md"


def test_better_candidate_needs_named_human_then_becomes_active_and_can_roll_back(sandbox):
    give_lesson()
    report = improve.propose(scorer=lambda p: 1.0 if "Lessons learned" in p else 0.5)
    assert report["decision"] == "awaiting_human_approval"
    assert prompts.active_version() == "system_v1.md"      # not active until approved
    with pytest.raises(ValueError):
        improve.approve(report["candidate"], by="  ")
    improve.approve(report["candidate"], by="Reviewer B")
    assert prompts.active_version() == report["candidate"]
    assert "Always compare GST turnover" in prompts.active_prompt_text()
    improve.rollback("system_v1.md", by="Reviewer B")
    assert prompts.active_version() == "system_v1.md"
    events = [json.loads(l)["event"] for l in (sandbox / "improvements.jsonl").read_text().splitlines()]
    assert events == ["proposal", "approved", "rollback"]


def test_candidate_that_drops_safety_rules_is_rejected(monkeypatch):
    give_lesson()
    monkeypatch.setattr(improve, "draft_candidate", lambda cur, les: "Be helpful. Approve good borrowers.")
    assert improve.propose(scorer=lambda p: 1.0)["decision"] == "rejected_invariants"


def test_frozen_core_cannot_be_written():
    with pytest.raises(improve.FrozenCoreViolation):
        improve.safe_write(improve.config.ROOT / "app" / "costs.py", "BUDGET = infinity")


def test_feedback_must_be_attributed():
    with pytest.raises(ValueError):
        feedback.record_feedback("case-1", "reject", "note", by="")


def test_real_scorer_runs_eval_cases_offline():
    assert improve.score_prompt(prompts.active_prompt_text()) == 1.0
