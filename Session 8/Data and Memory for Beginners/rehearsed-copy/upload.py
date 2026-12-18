"""Upload a file for a borrower:  python upload.py SME-7291 statement.txt
The file itself is copied into uploads/; the database keeps one row that says where it is."""
import shutil
import sqlite3
import sys
from datetime import datetime
from pathlib import Path

borrower, source = sys.argv[1], Path(sys.argv[2])
db = sqlite3.connect("case-desk.db")
db.execute("""CREATE TABLE IF NOT EXISTS files (id INTEGER PRIMARY KEY, borrower_id TEXT, stored_at TEXT,
              filename TEXT, size INTEGER, uploaded_at TEXT)""")
folder = Path("uploads") / borrower
folder.mkdir(parents=True, exist_ok=True)
stored = folder / source.name
shutil.copy(source, stored)
db.execute("INSERT INTO files (borrower_id, stored_at, filename, size, uploaded_at) VALUES (?, ?, ?, ?, ?)",
           (borrower, stored.as_posix(), source.name, stored.stat().st_size, datetime.now().strftime("%Y-%m-%d %H:%M")))
db.commit()
print(f"Stored the file at {stored.as_posix()} and added 1 row to files")
