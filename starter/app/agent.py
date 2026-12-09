"""The agent loop: the LLM reasons and picks tools; code runs the tools, checks the answer,
enforces the step limit and the budget; a human decides what happens next.

    python -m app.agent "Review borrower Sabarmati Agro Traders (GSTIN 24AAKCS4821M1Z2)"
"""
from __future__ import annotations

import json
import sys

from pydantic import ValidationError

from app import config
from app.costs import BudgetExceeded
from app.llm import chat, ledger
from app.models import Report
from app.prompts import active_prompt_text
from app.tools import TOOL_SPECS, run_tool


def system_prompt() -> str:
    """The currently approved system prompt (see prompts/ACTIVE and app/improve.py)."""
    return active_prompt_text()


def run(task: str, max_steps: int | None = None, prompt: str | None = None) -> dict:
    """Run one task. Returns {"status", "report" | "reason", "steps", "cost_usd"}.
    `prompt` lets the improvement loop test a candidate prompt without activating it."""
    max_steps = max_steps or config.MAX_STEPS
    messages = [{"role": "system", "content": prompt or system_prompt()}, {"role": "user", "content": task}]
    spent_before = ledger.total()
    for step in range(1, max_steps + 1):
        try:
            reply = chat(messages, tools=TOOL_SPECS, purpose="agent")
        except BudgetExceeded as e:
            return _stop("budget_exceeded", str(e), step, spent_before)

        if reply["tool_calls"]:
            messages.append({"role": "assistant", "content": reply["content"],
                             "tool_calls": [{"id": c["id"], "type": "function",
                                             "function": {"name": c["name"], "arguments": json.dumps(c["arguments"])}}
                                            for c in reply["tool_calls"]]})
            for call in reply["tool_calls"]:
                messages.append({"role": "tool", "tool_call_id": call["id"], "name": call["name"],
                                 "content": run_tool(call["name"], call["arguments"])})
            continue

        try:  # code checks the LLM's final answer against the Pydantic model
            report = Report.model_validate_json(_strip_fences(reply["content"] or ""))
            return {"status": "done", "report": report.model_dump(), "steps": step,
                    "cost_usd": round(ledger.total() - spent_before, 6)}
        except ValidationError as e:
            messages.append({"role": "assistant", "content": reply["content"]})
            messages.append({"role": "user", "content": f"Your JSON was invalid: {e.errors()[:3]}. Reply with valid JSON only."})

    return _stop("max_steps", f"No valid answer after {max_steps} steps; escalate to a human.", max_steps, spent_before)


def _stop(status, reason, steps, spent_before):
    return {"status": status, "reason": reason, "steps": steps, "cost_usd": round(ledger.total() - spent_before, 6)}


def _strip_fences(text: str) -> str:
    t = text.strip()
    if t.startswith("```"):
        t = t.split("\n", 1)[1].rsplit("```", 1)[0]
    return t


if __name__ == "__main__":
    task = " ".join(sys.argv[1:]) or "Review borrower Sabarmati Agro Traders (GSTIN 24AAKCS4821M1Z2)."
    print(json.dumps(run(task), indent=2))
    print("\nCost ledger:", json.dumps(ledger.summary(), indent=2))
