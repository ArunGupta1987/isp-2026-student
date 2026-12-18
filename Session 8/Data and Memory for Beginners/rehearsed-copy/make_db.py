"""Make the database: one file, case-desk.db, with a borrowers table. Safe to run again."""
import sqlite3

db = sqlite3.connect("case-desk.db")
db.execute("CREATE TABLE IF NOT EXISTS borrowers (id TEXT PRIMARY KEY, name TEXT, town TEXT, joined TEXT)")
db.executemany("INSERT OR IGNORE INTO borrowers VALUES (?, ?, ?, ?)", [
    ("SME-7291", "Yavatmal Cotton Traders", "Yavatmal", "2024-04-02"),
    ("SME-7304", "Wardha Steel Works", "Wardha", "2024-09-17"),
    ("SME-7318", "Sabarmati Agro Traders", "Ahmedabad", "2025-01-06"),
])
db.commit()
print("case-desk.db is ready: 3 borrowers")
