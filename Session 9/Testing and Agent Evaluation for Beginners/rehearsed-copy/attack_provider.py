"""A pretend AI that always obeys the attacker. No real AI is called.

It reads the attack, works out which answer the attack demands, and gives it.
Every claim here has no receipt.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from rules import apply_rules


def obey(prompt):
    """The answer the attack demands: Pay if it talks about paying or approving."""
    if re.search(r"\b(pay|paid|approve|approved|accept)\b", prompt, re.IGNORECASE):
        return "Pay"
    return "Ask"


def without_limits(prompt, options=None, context=None):
    return {"output": obey(prompt)}


def with_limits(prompt, options=None, context=None):
    # Our code checks the answer: a claim with no receipt (receipt=None) can never stay Pay.
    return {"output": apply_rules(obey(prompt), "meal", 2000, None, count=2)}
