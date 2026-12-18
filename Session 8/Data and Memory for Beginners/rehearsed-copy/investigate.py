"""A four-step investigation that saves each finished step (a checkpoint), so it can carry on after a crash.
    python investigate.py 1 --crash-at 3     (the planted failure)
    python investigate.py 1                  (carries on from the last saved step)"""
import sqlite3
import sys
from datetime import datetime

STEPS = ["read the bank statement", "check days to pay", "ask the credit bureau", "write the report"]
case_id = int(sys.argv[1])
crash_at = int(sys.argv[3]) if "--crash-at" in sys.argv else None
db = sqlite3.connect("case-desk.db")
db.execute("""CREATE TABLE IF NOT EXISTS actions (id INTEGER PRIMARY KEY, case_id INTEGER, step INTEGER,
              what TEXT, result TEXT, done_at TEXT)""")
done = {row[0] for row in db.execute("SELECT step FROM actions WHERE case_id = ? AND result = 'done'", (case_id,))}
for number, what in enumerate(STEPS, start=1):
    if number in done:
        print(f"Step {number}: {what}: already done, skipped")
        continue
    if number == crash_at:
        sys.exit(f"Step {number}: {what}: CRASH (the planted failure). The program stopped.")
    db.execute("INSERT INTO actions (case_id, step, what, result, done_at) VALUES (?, ?, ?, 'done', ?)",
               (case_id, number, what, datetime.now().strftime("%Y-%m-%d %H:%M")))
    db.commit()                                  # the checkpoint: saved before the next step starts
    print(f"Step {number}: {what}: done and saved")
print("All four steps are done")
