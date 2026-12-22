# usage: py make_villages.py villages.csv SEED
import random, sys, csv
out, seed = sys.argv[1], int(sys.argv[2])
rnd = random.Random(seed)
centres = [(rnd.uniform(8,52), rnd.uniform(8,52), rnd.uniform(3,8)) for _ in range(6)]
rows = []
while len(rows) < 200:
    cx, cy, sd = rnd.choice(centres)
    x, y = rnd.gauss(cx, sd), rnd.gauss(cy, sd)
    if 0 <= x <= 60 and 0 <= y <= 60:
        rows.append((len(rows)+1, round(x,2), round(y,2), int(rnd.lognormvariate(6.2, 0.9))+50))
with open(out, "w", newline="") as f:
    w = csv.writer(f); w.writerow(["id","x_km","y_km","people"]); w.writerows(rows)
print(out, len(rows), "villages,", sum(r[3] for r in rows), "people")
