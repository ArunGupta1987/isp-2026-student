"""Contradictions: the AI finds them; code checks every quote and sets the strength from the sources."""
import pytest

from app import agent, contradictions, llm
from app.costs import CostLedger
from app.models import Citation, Contradiction, Source

SRC = {s.id: s for s in [
    Source(id="gst", kind="api_data", content="GST turnover: 092026: INR 30.4 lakh"),
    Source(id="bank", kind="api_data", content="Bank credits: 2026-09: INR 44.1 lakh"),
    Source(id="audio", kind="audio_transcript", content="Interview\n[00:15] Promoter: Narmada Foods has nothing to do with my family."),
]}


@pytest.fixture(autouse=True)
def offline(tmp_path, monkeypatch):
    led = CostLedger(tmp_path / "costs.csv")
    monkeypatch.setattr(llm, "ledger", led)
    monkeypatch.setattr(agent, "ledger", led)
    monkeypatch.setattr(llm.config, "MODEL", "mock")


def c(*cites):
    return Contradiction(id="x", explanation="These cannot both be true.",
                         citations=[Citation(source_id=s, quote=q, locator=loc) for s, q, loc in cites])


def test_real_quotes_are_verified_and_strength_comes_from_the_sources():
    assert contradictions.check(c(("gst", "INR 30.4 lakh", ""), ("bank", "INR 44.1 lakh", "")), SRC).strength == "HARD"
    soft = contradictions.check(c(("audio", "nothing to do with my family", "00:15"), ("bank", "INR 44.1 lakh", "")), SRC)
    assert soft.status == "verified" and soft.strength == "SOFT"


@pytest.mark.parametrize("cites, reason", [
    ((("audio", "admitted Narmada is his", ""), ("gst", "INR 30.4 lakh", "")), "quote not found"),
    ((("audio", "nothing to do with my family", "00:02"), ("gst", "INR 30.4 lakh", "")), "no [00:02]"),
    ((("ghost", "anything at all", ""), ("gst", "INR 30.4 lakh", "")), "does not exist"),
    ((("gst", "092026", ""), ("gst", "INR 30.4 lakh", "")), "two different sources"),
])
def test_invented_misplaced_or_single_source_contradictions_are_rejected(cites, reason):
    r = contradictions.check(c(*cites), SRC)
    assert r.status == "rejected" and any(reason in n for n in r.notes)


def test_the_ai_finds_contradictions_across_numbers_and_media_and_code_rejects_invented_quotes():
    found, refused = contradictions.find(contradictions.demo_sources())
    assert found and refused and all(x.status == "verified" for x in found)
    assert any("quote not found" in n for x in refused for n in x.notes)


def test_an_unusable_answer_finds_nothing(monkeypatch):
    monkeypatch.setattr(contradictions, "chat", lambda *a, **k: {"content": "not json"})
    assert contradictions.find(SRC) == ([], [])
