"""The one job the agent may ask for. The code, not the AI, decides whose rows come back."""
import sqlite3
import sys


def my_files(user_id):
    db = sqlite3.connect("case-desk.db")
    return db.execute("SELECT filename, size, uploaded_at FROM files WHERE borrower_id = ?", (user_id,)).fetchall()


if __name__ == "__main__":
    for row in my_files(sys.argv[1]):
        print(*row, sep="  ")
