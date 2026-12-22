# usage: py score.py plan.csv [villages.csv]
# plan.csv has one branch per line: x_km,y_km  (exactly 5 lines)
# Prints ONE number: average straight-line km a person travels to the nearest branch,
# every village counted by how many people live in it.
import csv, sys, math
def load_plan(p):
    return [tuple(map(float, l.split(","))) for l in open(p) if l.strip()]
def score(plan, villages):
    tot = ppl = 0
    for r in villages:
        x, y, n = float(r["x_km"]), float(r["y_km"]), int(r["people"])
        tot += n * min(math.hypot(x-bx, y-by) for bx, by in plan); ppl += n
    return tot / ppl
if __name__ == "__main__":
    plan = load_plan(sys.argv[1])
    assert len(plan) == 5, "a plan must have exactly 5 branches"
    for bx, by in plan: assert 0 <= bx <= 60 and 0 <= by <= 60, "branch outside the district"
    v = list(csv.DictReader(open(sys.argv[2] if len(sys.argv) > 2 else "villages.csv")))
    print(f"{score(plan, v):.3f}")
