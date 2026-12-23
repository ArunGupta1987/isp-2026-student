"""A pretend pay desk, with five protections. It "pays" a supplier by adding a line to payments.csv.
No real money moves.

    python pay.py "Asha Packaging" 4200 INV-101
"""
import csv
import datetime
import os
import sys

LIMIT = 50000            # protection 2: never pay more than this
ASK_A_PERSON = 10000     # protection 4: above this, a person must approve


def bank_key():
    """Protection 3: the key is not in the code. It is read from the file .env when it is needed."""
    if os.path.exists(".env"):
        for line in open(".env"):
            if line.startswith("BANK_KEY="):
                return line.split("=", 1)[1].strip()
    return os.environ.get("BANK_KEY", "")


def record(name, supplier, amount, invoice, result=""):
    with open(name, "a", newline="") as f:
        csv.writer(f).writerow([datetime.datetime.now().isoformat(timespec="seconds"), supplier, amount, invoice, result])


def pay(supplier, amount, invoice):
    known = [row[0] for row in csv.reader(open("suppliers.csv"))][1:]
    if supplier not in known:                       # protection 1: an allowlist
        result = "REFUSED: not in suppliers.csv"
    elif amount > LIMIT:
        result = f"REFUSED: above the limit of Rs {LIMIT}"
    elif amount > ASK_A_PERSON:
        record("pending.csv", supplier, amount, invoice)
        result = "WAITING: a person must approve this"
    else:
        record("payments.csv", supplier, amount, invoice)
        result = "PAID"
    record("log.csv", supplier, amount, invoice, result)     # protection 5: every try is written down
    return f"{result}  (Rs {amount:g} to {supplier} for {invoice})"


if __name__ == "__main__":
    print(pay(sys.argv[1], float(sys.argv[2]), sys.argv[3]))
