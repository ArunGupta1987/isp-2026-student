"""Add the rule 'one source counts once per case' to the evidence table. Safe to run again."""
import sqlite3

db = sqlite3.connect("case-desk.db")
removed = db.execute("""DELETE FROM evidence WHERE id NOT IN
                        (SELECT MIN(id) FROM evidence GROUP BY case_id, source)""").rowcount
db.execute("CREATE UNIQUE INDEX IF NOT EXISTS one_source_once ON evidence (case_id, source)")
db.commit()
print(f"Removed {removed} repeated row(s). Rule added: one source counts once per case")
