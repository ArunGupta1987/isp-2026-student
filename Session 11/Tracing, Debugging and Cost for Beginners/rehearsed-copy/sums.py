import csv
from collections import defaultdict

money_in = defaultdict(float)
money_out = defaultdict(float)

with open("transactions.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        month = row["date"][:7]
        amount = float(row["amount"])
        if amount > 0:
            money_in[month] += amount
        else:
            money_out[month] += -amount

months = sorted(set(money_in) | set(money_out))
n = len(months)
avg_in = sum(money_in[m] for m in months) / n
avg_out = sum(money_out[m] for m in months) / n

print(f"Months: {n}")
print(f"Average monthly money in:  Rs {avg_in:,.0f}")
print(f"Average monthly money out: Rs {avg_out:,.0f}")
print(f"Monthly surplus (in - out): Rs {avg_in - avg_out:,.0f}")
