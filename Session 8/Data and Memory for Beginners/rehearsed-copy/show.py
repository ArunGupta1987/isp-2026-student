"""Print one table of case-desk.db as a neat text table:  python show.py borrowers"""
import sqlite3
import sys

table = sys.argv[1]
db = sqlite3.connect("case-desk.db")
if not db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name=?", (table,)).fetchone():
    sys.exit(f"There is no table called {table}")
cur = db.execute(f"SELECT * FROM {table}")
rows = [[str(v) if v is not None else "" for v in row] for row in cur]
head = [c[0] for c in cur.description]
widths = [max(len(head[i]), *(len(r[i]) for r in rows)) if rows else len(head[i]) for i in range(len(head))]
line = lambda cells: "  ".join(c.ljust(w) for c, w in zip(cells, widths)).rstrip()
print(line(head))
print(line(["-" * w for w in widths]))
for r in rows:
    print(line(r))
print(f"({len(rows)} rows)")
