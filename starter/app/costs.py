"""Cost ledger and budget cap: deterministic code, never the LLM, decides whether we can spend."""
import csv
from datetime import datetime, timezone
from pathlib import Path

FIELDS = ["timestamp", "model", "purpose", "prompt_tokens", "completion_tokens", "cost_usd", "priced"]


class BudgetExceeded(Exception):
    """Raised before a call when the project has already spent its budget."""


class CostLedger:
    def __init__(self, path: Path):
        self.path = Path(path)

    def record(self, model, purpose, prompt_tokens, completion_tokens, cost_usd, priced=True):
        new = not self.path.exists()
        with self.path.open("a", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=FIELDS)
            if new:
                w.writeheader()
            w.writerow({"timestamp": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                        "model": model, "purpose": purpose, "prompt_tokens": prompt_tokens,
                        "completion_tokens": completion_tokens, "cost_usd": f"{cost_usd:.6f}",
                        "priced": priced})

    def rows(self):
        if not self.path.exists():
            return []
        with self.path.open(encoding="utf-8") as f:
            return list(csv.DictReader(f))

    def total(self) -> float:
        return sum(float(r["cost_usd"]) for r in self.rows())

    def check_budget(self, budget_usd: float):
        spent = self.total()
        if spent >= budget_usd:
            raise BudgetExceeded(f"Spent ${spent:.4f} of ${budget_usd:.2f} budget; call blocked.")

    def summary(self) -> dict:
        rows = self.rows()
        by_purpose = {}
        for r in rows:
            by_purpose[r["purpose"]] = by_purpose.get(r["purpose"], 0) + float(r["cost_usd"])
        return {"calls": len(rows), "total_usd": round(self.total(), 6),
                "unpriced_calls": sum(r["priced"] == "False" for r in rows), "by_purpose": by_purpose}
