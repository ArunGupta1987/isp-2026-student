"""Tests for the code that enforces the rules: budget cap, step limit, tool whitelist,
and output checking. None of these need an LLM or an API key."""
import json

import pytest

from app import agent, llm, tools
from app.costs import BudgetExceeded, CostLedger
from app.models import Report


@pytest.fixture(autouse=True)
def fresh_ledger(tmp_path, monkeypatch):
    """Each test gets its own empty cost ledger and runs in offline mock mode."""
    led = CostLedger(tmp_path / "costs.csv")
    monkeypatch.setattr(llm, "ledger", led)
    monkeypatch.setattr(agent, "ledger", led)
    monkeypatch.setattr(llm.config, "MODEL", "mock")
    return led


def test_mock_agent_completes_with_valid_report(fresh_ledger):
    result = agent.run("Review borrower Sabarmati Agro Traders")
    assert result["status"] == "done"
    Report.model_validate(result["report"])          # output matches the data model
    assert result["report"]["needs_human"] is True
    assert fresh_ledger.summary()["calls"] == result["steps"]
    assert result["cost_usd"] > 0                    # every call was costed


def test_budget_cap_blocks_calls_before_spending(fresh_ledger, monkeypatch):
    monkeypatch.setattr(llm.config, "BUDGET_USD", 0.0001)
    fresh_ledger.record("mock", "earlier", 10, 10, 0.0002)
    with pytest.raises(BudgetExceeded):
        llm.chat([{"role": "user", "content": "hi"}])
    assert agent.run("anything")["status"] == "budget_exceeded"


def test_step_limit_escalates_to_human(monkeypatch):
    bad = {"content": "not json", "tool_calls": [], "prompt_tokens": 1, "completion_tokens": 1, "cost_usd": 0}
    monkeypatch.setattr(agent, "chat", lambda *a, **k: bad)
    result = agent.run("anything", max_steps=3)
    assert result["status"] == "max_steps"
    assert "human" in result["reason"]


def test_unknown_tool_is_refused():
    assert "refused" in json.loads(tools.run_tool("transfer_money", {"amount": 1e6}))["error"]


def test_tools_compute_facts_in_code():
    gst = tools.gst_turnover("24AAKCS4821M1Z2", ["082026", "092026"])["turnover_by_period"]
    assert gst["092026"] < 0.7 * gst["082026"]       # the ~40% GST drop in the demo case
    bank = tools.bank_credit_summary("sabarmati")["monthly"]
    assert bank["2026-11"]["largest_payer"] == "NARMADA FOODS LLP"
    assert bank["2026-11"]["largest_payer_share_pct"] > 35
