"""What a login service stores instead of your password: a one-way hash."""
import hashlib
import hmac
import os


def make_hash(password, salt):
    return hashlib.scrypt(password.encode(), salt=salt, n=2**14, r=8, p=1).hex()


salt = os.urandom(16)                       # random extra data, so two people with one password get different hashes
stored = make_hash("mango-train-42", salt)
print("The password typed:  mango-train-42")
print("What is stored:     ", stored[:48] + "...")
for attempt in ("mango-train-42", "mango-train-43"):
    ok = hmac.compare_digest(make_hash(attempt, salt), stored)
    print(f"Sign in with {attempt}: {'let in' if ok else 'refused'}")
