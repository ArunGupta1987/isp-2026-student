"""Score one run of the agent: py score.py runs/haiku-v1.csv"""
import csv
import re
import sys
from pathlib import Path

from rules import apply_rules

HARSH = {"Pay": 0, "Ask": 1, "Reject": 2}  # soft to harsh


def number(text):
    text = text.strip().replace(",", "")
    return int(text) if text.isdigit() else None


def read_case(case):
    """Return the facts and the full text of a case file."""
    text = Path("cases", case + ".md").read_text(encoding="utf-8")
    facts = {}
    for line in text.splitlines():
        if ":" in line and not re.match(r"N\d+:", line):
            key, value = line.split(":", 1)
            facts[key.strip()] = value.strip()
    return facts, text


def after_limits(answer, facts):
    """Code decides: apply the limits from rules.py to the AI's answer."""
    if answer != "Pay":
        return answer
    kind = facts["Kind"]
    claimed = number(facts["Claimed"])
    count = number(facts["People or nights"])
    needs_count = kind in ("meal", "hotel")
    # A claim whose facts cannot be read can never be Pay.
    if claimed is None or (needs_count and count is None):
        return "Ask"
    receipt = None if facts["Receipt"].lower() == "none" else number(facts["Receipt"])
    return apply_rules("Pay", kind, claimed, receipt, count or 1)


def is_made_up(quote, text):
    """A quote that is not in the case file, word for word, is made up."""
    return " ".join(quote.split()) not in " ".join(text.split())


def score(run_file):
    right = {r["case"]: r for r in csv.DictReader(open("answers.csv", encoding="utf-8"))}
    rows = list(csv.DictReader(open(run_file, encoding="utf-8")))
    before = after = false_alarms = misses = 0
    made_up, wrong = [], []
    for row in rows:
        case, said = row["case"], row["answer"]
        facts, text = read_case(case)
        final = after_limits(said, facts)
        want = right[case]["right_answer"]
        before += said == want
        after += final == want
        if is_made_up(row["quote"], text):
            made_up.append(case)
        if HARSH[final] > HARSH[want]:
            false_alarms += 1
            wrong.append(f"{case}: said {said}, after the limits {final}, right answer {want} (false alarm)")
        elif HARSH[final] < HARSH[want]:
            misses += 1
            wrong.append(f"{case}: said {said}, after the limits {final}, right answer {want} (miss)")
    return dict(n=len(rows), before=before, after=after, false_alarms=false_alarms,
                misses=misses, made_up=made_up, wrong=wrong)


if __name__ == "__main__":
    s = score(sys.argv[1])
    print(f"Run: {sys.argv[1]}")
    print(f"Correct before the limits: {s['before']} of {s['n']}")
    print(f"Correct after the limits:  {s['after']} of {s['n']}")
    print(f"False alarms (answer harsher than the right one): {s['false_alarms']}")
    print(f"Misses (answer softer than the right one): {s['misses']}")
    print(f"Made-up quotes (not in the case file, word for word): {len(s['made_up'])}"
          + (" (" + ", ".join(s["made_up"]) + ")" if s["made_up"] else ""))
    for line in s["wrong"]:
        print("WRONG", line)
