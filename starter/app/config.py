"""All settings come from environment variables (or a .env file). Change behaviour here, not in code."""
import os
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent.parent
load_dotenv(ROOT / ".env")

# Which model to use. "mock" runs fully offline with scripted answers (no key, no cost).
# Examples: "gemini/<model-id>", "nvidia/<model-id>", "huggingface/<model-id>" (see app/llm.py)
MODEL = os.getenv("MODEL", "mock")

# Hard spending cap for the whole project, in US dollars. Enforced in code before every call.
BUDGET_USD = float(os.getenv("BUDGET_USD", "2.00"))

# Agent stopping rule: maximum LLM calls per task before handing the case to a human.
MAX_STEPS = int(os.getenv("MAX_STEPS", "6"))

# Where every call's tokens and cost are recorded.
COST_LEDGER = Path(os.getenv("COST_LEDGER", ROOT / "costs.csv"))

# Mock mode is priced as if it were this model, so the cost ledger shows realistic numbers.
MOCK_PRICED_AS = os.getenv("MOCK_PRICED_AS", "example-small-model")   # a name in app/prices.py

# Optional tracing to Langfuse (introduced in Session 7, monitoring in Session 11): set LANGFUSE_PUBLIC_KEY, LANGFUSE_SECRET_KEY, LANGFUSE_HOST.
LANGFUSE_ENABLED = bool(os.getenv("LANGFUSE_PUBLIC_KEY") and os.getenv("LANGFUSE_SECRET_KEY"))
LANGFUSE_HOST = os.getenv("LANGFUSE_HOST", "https://cloud.langfuse.com").rstrip("/")

# Data source for tools: see kit/providers.py (DATA_PROVIDER=mock|setu, DATA_DIR=...).
