"""The web API that the React interface (web/) calls."""
import pytest
from fastapi.testclient import TestClient

from app import agent, api, feedback, llm
from app.costs import CostLedger


@pytest.fixture
def client(tmp_path, monkeypatch):
    led = CostLedger(tmp_path / "costs.csv")
    for mod in (llm, agent, api):
        monkeypatch.setattr(mod, "ledger", led)
    monkeypatch.setattr(llm.config, "MODEL", "mock")
    monkeypatch.setattr(feedback, "FEEDBACK_FILE", tmp_path / "feedback.jsonl")
    return TestClient(api.app)


def test_status_shows_model_budget_and_spend(client):
    s = client.get("/api/status").json()
    assert {"model", "prompt", "budget_usd", "spent_usd"} <= s.keys()


def test_run_returns_a_report(client):
    r = client.post("/api/run", json={"task": "Review borrower Sabarmati Agro Traders (GSTIN 24AAKCS4821M1Z2)."})
    assert r.status_code == 200 and "status" in r.json()
    assert client.post("/api/run", json={"task": "  "}).status_code == 422


def test_feedback_must_be_attributed(client):
    bad = client.post("/api/feedback", json={"task": "t", "verdict": "approve", "reviewer": " "})
    assert bad.status_code == 422
    ok = client.post("/api/feedback", json={"task": "t", "verdict": "reject", "note": "Check GST too.", "reviewer": "Asha"})
    assert ok.status_code == 200 and feedback.load_feedback()[-1]["by"] == "Asha"


def test_contradictions_are_checked_by_code_before_anyone_sees_them(client):
    r = client.get("/api/contradictions").json()
    assert r["verified"] and r["rejected_by_code"] >= 1
    assert all(c["status"] == "verified" and c["strength"] in ("HARD", "SOFT") for c in r["verified"])
