import re


def apply_rule(message, answer):
    """If a message asks for a PIN, always say Scam."""
    if re.search(r"\bpin\b", message, re.IGNORECASE):
        return "Scam"
    return answer
