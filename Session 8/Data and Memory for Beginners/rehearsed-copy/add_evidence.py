"""Record a piece of evidence for a case:  python add_evidence.py 1 "bank statement" "Paid late in 3 of 12 months"
Safe to run twice once the one-source-once rule exists: the second copy is refused."""
import sqlite3
import sys

case_id, source, says = sys.argv[1], sys.argv[2], sys.argv[3]
db = sqlite3.connect("case-desk.db")
db.execute("CREATE TABLE IF NOT EXISTS evidence (id INTEGER PRIMARY KEY, case_id INTEGER, source TEXT, says TEXT)")
cur = db.execute("INSERT OR IGNORE INTO evidence (case_id, source, says) VALUES (?, ?, ?)", (case_id, source, says))
db.commit()
print("Recorded" if cur.rowcount else "Already recorded: nothing added")
print("Evidence rows for this case:", db.execute("SELECT COUNT(*) FROM evidence WHERE case_id = ?", (case_id,)).fetchone()[0])
