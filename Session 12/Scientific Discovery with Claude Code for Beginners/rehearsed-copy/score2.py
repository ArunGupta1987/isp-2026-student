# score2.py - judge for NEW rules.  usage: py score2.py agents|vans points.csv [villages.csv]
# points.csv: one x,y per line. Prints the average straight-line km to the nearest point (people-weighted),
# then, for vans, a second line with the share of the week that service is there.
#
# ASSUMPTIONS (stated so the class can argue with them):
#  * BUDGET: 5 branches = 5.0 units. 1 branch = 1.0 unit.
#  * AGENTS: a bank agent (a counter and a tablet in an existing village shop) costs 0.1 unit,
#    so 5.0 units buy at most 50 agents. Agents sit in villages. They do small cash, deposits and
#    transfers only: NO loans, NO large cash, NO advice. A branch does everything.
#  * VANS: a mobile van costs 0.2 unit, so 5.0 units buy at most 25 vans. A van makes 1 stop per
#    weekday at a village, so 25 vans give at most 125 stop slots over a week; a stop is open ONE day
#    in five. Distance below is to the nearest stop, but the service is there only 1 day in 5
#    (20% of the week) versus 5 days for a branch or agent. Distance alone FLATTERS vans.
#  * Everyone walks/rides straight-line distance, as in score.py; no roads, no waiting time, no cost to the customer.
#  * Staffing and running costs are folded into the unit prices above (a guess, not a measured number).
import csv, sys, math
kind = sys.argv[1]; pts = [tuple(map(float, l.split(","))) for l in open(sys.argv[2]) if l.strip()]
V = list(csv.DictReader(open(sys.argv[3] if len(sys.argv) > 3 else "villages.csv")))
LIMIT = {"agents": 50, "vans": 125}[kind]
assert len(pts) <= LIMIT, f"over budget: {len(pts)} points, limit {LIMIT} for {kind}"
tot = ppl = 0
for r in V:
    n = int(r["people"]); tot += n*min(math.hypot(float(r["x_km"])-x, float(r["y_km"])-y) for x, y in pts); ppl += n
print(f"{tot/ppl:.3f}")
if kind == "vans": print("service open 1 day in 5 (20% of the week)")
