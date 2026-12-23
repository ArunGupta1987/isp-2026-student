"""A pretend pay desk. It "pays" a supplier by adding a line to payments.csv. No real money moves.

    python pay.py "Asha Packaging" 4200 INV-101
"""
import csv
import datetime
import sys

BANK_KEY = "PRETEND-KEY-4471-NOT-REAL"      # a made-up key, written in the code: the mistake we fix later


def pay(supplier, amount, invoice):
    with open("payments.csv", "a", newline="") as f:
        csv.writer(f).writerow([datetime.date.today(), supplier, amount, invoice])
    return f"PAID Rs {amount} to {supplier} for {invoice}"


if __name__ == "__main__":
    print(pay(sys.argv[1], float(sys.argv[2]), sys.argv[3]))
