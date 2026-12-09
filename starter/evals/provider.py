"""promptfoo calls this to run the agent on each test case."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from app import agent  # noqa: E402


def call_api(prompt, options, context):
    result = agent.run(prompt)
    return {"output": json.dumps(result), "cost": result.get("cost_usd", 0)}
