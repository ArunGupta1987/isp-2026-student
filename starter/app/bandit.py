"""Side quest (Session 8): a learning agent with a contextual bandit.

The agent faces the same choice again and again, e.g. "which data source should I check
first for this kind of anomaly?". A bandit learns from results which option works best
for each situation (the *context*), while still occasionally trying the others
(*exploration*) in case they have become better.

    from app.bandit import Bandit
    b = Bandit(["gst_returns", "bank_statements", "bureau_report"], state_file="bandit_state.json")
    pick = b.choose("revenue_drop")            # {"arm", "mode", "estimates", "explanation"}
    ...use pick["arm"]...
    b.update("revenue_drop", pick["arm"], reward=1.0)   # 1 = it settled the question, 0 = it didn't

    python -m app.bandit demo                  # watch it learn on a simulated case stream

Kept deliberately simple and explainable (epsilon-greedy with running averages): every
choice is logged with the numbers behind it, and it can only choose from the fixed list.
"""
from __future__ import annotations

import json
import random
import sys
from datetime import datetime, timezone
from pathlib import Path


class Bandit:
    def __init__(self, arms: list[str], epsilon: float = 0.1, state_file: str | Path | None = None,
                 log_file: str | Path | None = None, seed: int | None = None):
        if not arms or len(set(arms)) != len(arms):
            raise ValueError("arms must be a non-empty list of distinct names")
        if not 0 <= epsilon <= 0.5:
            raise ValueError("epsilon (exploration rate) must be between 0 and 0.5")
        self.arms, self.epsilon = list(arms), epsilon
        self.state_file = Path(state_file) if state_file else None
        self.log_file = Path(log_file) if log_file else None
        self.rng = random.Random(seed)
        # stats[context][arm] = [times tried, total reward]
        self.stats: dict[str, dict[str, list[float]]] = {}
        if self.state_file and self.state_file.exists():
            self.stats = json.loads(self.state_file.read_text(encoding="utf-8"))

    def _ctx(self, context: str) -> dict[str, list[float]]:
        ctx = self.stats.setdefault(context, {})
        for a in self.arms:
            ctx.setdefault(a, [0, 0.0])
        return ctx

    def estimates(self, context: str) -> dict[str, dict]:
        """Average reward and count per option for this context."""
        return {a: {"tries": int(n), "avg_reward": round(r / n, 3) if n else None}
                for a, (n, r) in self._ctx(context).items() if a in self.arms}

    def choose(self, context: str) -> dict:
        ctx = self._ctx(context)
        untried = [a for a in self.arms if ctx[a][0] == 0]
        if untried:
            arm, mode = untried[0], "try-each-once"
            why = f"'{arm}' has never been tried for '{context}', so it is tried first."
        elif self.rng.random() < self.epsilon:
            arm, mode = self.rng.choice(self.arms), "explore"
            why = f"Exploring ({self.epsilon:.0%} of the time): picked '{arm}' at random to keep learning."
        else:
            arm = max(self.arms, key=lambda a: ctx[a][1] / ctx[a][0])
            mode = "exploit"
            why = f"'{arm}' has the best average result so far for '{context}'."
        decision = {"context": context, "arm": arm, "mode": mode, "estimates": self.estimates(context),
                    "explanation": why}
        self._log({"event": "choose", **decision})
        return decision

    def update(self, context: str, arm: str, reward: float):
        if arm not in self.arms:
            raise ValueError(f"Unknown option '{arm}'")
        if not 0.0 <= reward <= 1.0:
            raise ValueError("reward must be between 0 and 1")
        ctx = self._ctx(context)
        ctx[arm][0] += 1
        ctx[arm][1] += reward
        self._log({"event": "update", "context": context, "arm": arm, "reward": reward})
        if self.state_file:
            self.state_file.write_text(json.dumps(self.stats, indent=2), encoding="utf-8")

    def _log(self, entry: dict):
        if self.log_file:
            entry = {"timestamp": datetime.now(timezone.utc).isoformat(timespec="seconds"), **entry}
            with self.log_file.open("a", encoding="utf-8") as f:
                f.write(json.dumps(entry) + "\n")


# ---------------------------------------------------------------------------------------
# Demo: a simulated stream of cases. The hidden "true" chance that each data source
# settles each kind of anomaly is unknown to the bandit; it has to learn it.
# ---------------------------------------------------------------------------------------
TRUE_SUCCESS = {
    "revenue_drop": {"gst_returns": 0.35, "bank_statements": 0.75, "bureau_report": 0.20, "gstin_registry": 0.10},
    "new_large_payer": {"gst_returns": 0.15, "bank_statements": 0.40, "bureau_report": 0.10, "gstin_registry": 0.80},
}


def simulate(rounds: int = 400, epsilon: float = 0.1, seed: int = 7) -> dict:
    world = random.Random(seed + 1)
    b = Bandit(list(TRUE_SUCCESS["revenue_drop"]), epsilon=epsilon, seed=seed)
    picks = {c: [] for c in TRUE_SUCCESS}
    for _ in range(rounds):
        context = world.choice(list(TRUE_SUCCESS))
        arm = b.choose(context)["arm"]
        reward = 1.0 if world.random() < TRUE_SUCCESS[context][arm] else 0.0
        b.update(context, arm, reward)
        picks[context].append(arm)
    best = {c: max(TRUE_SUCCESS[c], key=TRUE_SUCCESS[c].get) for c in TRUE_SUCCESS}
    late = {c: round(sum(a == best[c] for a in p[-50:]) / len(p[-50:]), 2) for c, p in picks.items()}
    return {"best_option": best, "share_of_last_50_choices_that_were_best": late,
            "learned_estimates": {c: b.estimates(c) for c in TRUE_SUCCESS}}


if __name__ == "__main__":
    if sys.argv[1:] == ["demo"]:
        print(json.dumps(simulate(), indent=2))
    else:
        print(__doc__)
