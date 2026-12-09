"""Tests for the contextual bandit side quest (offline, deterministic)."""
import json

import pytest

from app.bandit import Bandit, simulate


def test_learns_the_best_option_for_each_context():
    result = simulate(rounds=400, seed=7)
    for context, share in result["share_of_last_50_choices_that_were_best"].items():
        assert share >= 0.8, f"{context}: best option chosen only {share:.0%} of the time"


def test_only_chooses_from_the_fixed_list():
    b = Bandit(["a", "b"], seed=1)
    for _ in range(50):
        assert b.choose("x")["arm"] in {"a", "b"}
    with pytest.raises(ValueError):
        b.update("x", "transfer_money", 1.0)


def test_rejects_unsafe_settings_and_rewards():
    with pytest.raises(ValueError):
        Bandit(["a"], epsilon=0.9)           # mostly random choices are not allowed
    with pytest.raises(ValueError):
        Bandit(["a"]).update("x", "a", 5.0)  # rewards must be between 0 and 1


def test_every_choice_is_logged_with_an_explanation(tmp_path):
    log = tmp_path / "bandit_log.jsonl"
    b = Bandit(["a", "b"], log_file=log, seed=1)
    d = b.choose("x")
    b.update("x", d["arm"], 1.0)
    entries = [json.loads(line) for line in log.read_text().splitlines()]
    assert entries[0]["event"] == "choose" and entries[0]["explanation"]
    assert entries[1] == {**entries[1], "event": "update", "reward": 1.0}


def test_learning_persists_between_runs(tmp_path):
    state = tmp_path / "bandit_state.json"
    b1 = Bandit(["a", "b"], state_file=state, seed=1)
    b1.update("x", "b", 1.0)
    b2 = Bandit(["a", "b"], state_file=state, seed=1)
    assert b2.estimates("x")["b"] == {"tries": 1, "avg_reward": 1.0}
