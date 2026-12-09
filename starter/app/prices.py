"""Prices per million tokens, in US dollars: (input, output). Code, not the AI, works out what each call cost.

Free tiers (Gemini in Google AI Studio, build.nvidia.com, Hugging Face's free credits) cost you nothing, but a real
customer would pay list prices, so record those here when you compare models in Session 10. Check each provider's
current price page and write the date you checked. A model that is not listed is recorded as cost 0 and flagged
"unpriced" in the cost ledger, so you can see what still needs a price.
"""

PRICES_PER_MILLION: dict[str, tuple[float, float]] = {
    # Used to price mock mode, so the cost ledger shows realistic numbers offline. Illustrative, not a real model.
    "example-small-model": (0.15, 0.60),
    # Add real models in the same form as you use them in .env, for example:
    # "gemini/<model-id>": (input_price, output_price),   # checked on <date> at ai.google.dev/pricing
}


def price(model: str, prompt_tokens: int, completion_tokens: int) -> tuple[float, bool]:
    """Return (cost_usd, priced). Unknown models cost 0 and are flagged as unpriced."""
    if model not in PRICES_PER_MILLION:
        return 0.0, False
    p_in, p_out = PRICES_PER_MILLION[model]
    return (prompt_tokens * p_in + completion_tokens * p_out) / 1_000_000, True
