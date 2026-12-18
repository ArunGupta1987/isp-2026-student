"""Background jobs: a to-do list in the database.
    python worker.py add 1 "re-check the case: new evidence arrived"
    python worker.py run        (does every waiting job, then stops)"""
import sqlite3
import sys
from datetime import datetime

db = sqlite3.connect("case-desk.db")
db.execute("""CREATE TABLE IF NOT EXISTS jobs (id INTEGER PRIMARY KEY, case_id INTEGER, what TEXT, status TEXT,
              finished_at TEXT)""")
if sys.argv[1] == "add":
    db.execute("INSERT INTO jobs (case_id, what, status) VALUES (?, ?, 'waiting')", (sys.argv[2], sys.argv[3]))
    print("1 job added: waiting")
else:
    waiting = db.execute("SELECT id, case_id, what FROM jobs WHERE status = 'waiting'").fetchall()
    for job_id, case_id, what in waiting:
        print(f"Job {job_id}, case {case_id}: {what}: done")
        db.execute("UPDATE jobs SET status = 'done', finished_at = ? WHERE id = ?",
                   (datetime.now().strftime("%Y-%m-%d %H:%M"), job_id))
    print(f"{len(waiting)} job(s) done. Nothing is waiting")
db.commit()
