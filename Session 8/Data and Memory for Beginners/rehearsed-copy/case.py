"""Case state: where each case stands.
    python case.py open SME-7291
    python case.py move 1 waiting_for_evidence"""
import sqlite3
import sys
from datetime import datetime

STATUSES = ("open", "waiting_for_evidence", "needs_human", "closed")
db = sqlite3.connect("case-desk.db")
db.execute("""CREATE TABLE IF NOT EXISTS cases (id INTEGER PRIMARY KEY, borrower_id TEXT, status TEXT,
              assigned_to TEXT, updated_at TEXT)""")
now = datetime.now().strftime("%Y-%m-%d %H:%M")
if sys.argv[1] == "open":
    cur = db.execute("INSERT INTO cases (borrower_id, status, updated_at) VALUES (?, 'open', ?)", (sys.argv[2], now))
    print(f"Case {cur.lastrowid} opened for {sys.argv[2]}")
else:
    case_id, status = sys.argv[2], sys.argv[3]
    if status not in STATUSES:
        sys.exit(f"Refused: status must be one of {', '.join(STATUSES)}")
    db.execute("UPDATE cases SET status = ?, updated_at = ? WHERE id = ?", (status, now, case_id))
    print(f"Case {case_id} is now {status}")
db.commit()
