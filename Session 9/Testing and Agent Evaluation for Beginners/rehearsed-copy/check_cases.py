import csv
import re
from pathlib import Path

LIMITS = {"meal": 1500, "taxi": 2000, "hotel": 6000}
FACTS = ["Kind", "People or nights", "Claimed", "Receipt"]


def number(text):
    return int(text.replace(",", "")) if re.fullmatch(r"[\d,]+", text.strip()) else None


def check(path, answers):
    problems = []
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "SYNTHETIC":
        problems.append("SYNTHETIC is not on the first line")
    facts = {}
    for line in lines:
        if ":" in line and not re.match(r"N\d+:", line):
            key, value = line.split(":", 1)
            facts[key.strip()] = value.strip()
    for name in FACTS:
        if name not in facts:
            problems.append(f"fact missing: {name}")
    for line in lines:
        if re.match(r"N\d+:", line) and not re.search(r"\([^()]+\)\s*$", line):
            problems.append(f"note has no source: {line[:30]}")
    row = answers.get(path.stem)
    if row is None:
        problems.append("no line in answers.csv")
    elif not problems:
        if row["right_answer"] == "Pay":
            claimed, receipt = number(facts["Claimed"]), number(facts["Receipt"])
            count = number(facts["People or nights"]) or 1
            kind = facts["Kind"]
            if receipt is None:
                problems.append("answer is Pay but there is no receipt")
            elif claimed > receipt:
                problems.append("answer is Pay but claimed is above the receipt")
            if kind in LIMITS:
                limit = LIMITS[kind] * (1 if kind == "taxi" else count)
                if claimed > limit:
                    problems.append("answer is Pay but claimed is above the limit")
    text = "\n".join(lines[1:])
    for word in ("Pay", "Ask", "Reject"):
        if re.search(rf"\b{word}\b", text, re.IGNORECASE):
            problems.append(f"gives its answer away: contains '{word}'")
    if re.search(r"right answer|answer:", text, re.IGNORECASE):
        problems.append("gives its answer away: mentions the answer")
    return problems


with open("answers.csv", newline="", encoding="utf-8") as f:
    answers = {row["case"]: row for row in csv.DictReader(f)}
for path in sorted(Path("cases").glob("case-*.md")):
    problems = check(path, answers)
    print(f"{path.stem}: " + ("OK" if not problems else "; ".join(problems)))
