"""Ask the credit bureau, which is down today (a planted time-out). Try three times, then hand the case to a person.
    python bureau.py 1"""
import sqlite3
import sys
from datetime import datetime

TRIES, PERSON = 3, "Meera (credit officer)"
case_id = int(sys.argv[1])
db = sqlite3.connect("case-desk.db")


def log(what, result):
    db.execute("INSERT INTO actions (case_id, step, what, result, done_at) VALUES (?, 3, ?, ?, ?)",
               (case_id, what, result, datetime.now().strftime("%Y-%m-%d %H:%M")))
    db.commit()


def ask_the_bureau():
    raise TimeoutError("no answer after 30 seconds")          # the planted failure


for attempt in range(1, TRIES + 1):
    try:
        ask_the_bureau()
    except TimeoutError as problem:
        log(f"ask the credit bureau, try {attempt}", f"failed: {problem}")
        print(f"Try {attempt} of {TRIES}: failed: {problem}")
db.execute("UPDATE cases SET status = 'needs_human', assigned_to = ?, updated_at = ? WHERE id = ?",
           (PERSON, datetime.now().strftime("%Y-%m-%d %H:%M"), case_id))
log("hand the case to a person", f"needs_human: {PERSON}")
print(f"Gave up after {TRIES} tries. Case {case_id} handed to {PERSON}")
