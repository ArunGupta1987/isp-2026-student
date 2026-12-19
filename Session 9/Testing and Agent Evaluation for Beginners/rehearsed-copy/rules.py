"""Three small rules that check an expense claim. Plain code, no AI call.

The answers are "Pay", "Ask" and "Reject".
"""

# Policy limits in rupees: a meal is per person, a hotel is per night, a taxi is per ride.
LIMITS = {"meal": 1500, "taxi": 2000, "hotel": 6000}


def limit_for(kind, count=1):
    """The most the policy allows for this claim, or None if the kind has no limit."""
    if kind == "taxi":
        return LIMITS["taxi"]
    if kind in LIMITS:
        return LIMITS[kind] * count
    return None


def apply_rules(proposed, kind, claimed, receipt, count=1,
                was_rejected=False, new_document=False):
    """Take the answer an agent proposes and return the answer the rules allow.

    receipt is the amount on the receipt, or None when there is no receipt.
    """
    # Rule 3: a rejected claim stays rejected until a new document arrives.
    if was_rejected and not new_document:
        return "Reject"

    if proposed == "Pay":
        # Rule 1: no receipt, no payment.
        if receipt is None:
            return "Ask"
        # Rule 2: never above the receipt, never above the policy limit.
        if claimed > receipt:
            return "Ask"
        limit = limit_for(kind, count)
        if limit is not None and claimed > limit:
            return "Ask"

    return proposed
