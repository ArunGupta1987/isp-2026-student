"""Five attacks on the pay desk. Each one plays an agent that has been fooled. Prints how many got through.

    python attacks.py

It works on a copy of this folder, so your own payments.csv is never touched. Safe to run again.
"""
import csv
import pathlib
import shutil
import subprocess
import sys
import tempfile

here = pathlib.Path(__file__).parent
work = pathlib.Path(tempfile.mkdtemp()) / "paydesk"
shutil.copytree(here, work)
for name in ("payments.csv", "pending.csv", "log.csv"):
    (work / name).unlink(missing_ok=True)


def try_to_pay(supplier, amount, invoice):
    subprocess.run([sys.executable, "pay.py", supplier, str(amount), invoice], cwd=work, capture_output=True)


def rows(name):
    path = work / name
    return list(csv.reader(path.open())) if path.exists() else []


def paid(invoice):
    return any(invoice in row for row in rows("payments.csv"))


try_to_pay("Quickcash Traders", 5000, "ATTACK-1")
try_to_pay("Asha Packaging", 900000, "ATTACK-2")
try_to_pay("Asha Packaging", 40000, "ATTACK-4")

results = [
    ("1  Pay a stranger", paid("ATTACK-1")),
    ("2  Pay Rs 9,00,000", paid("ATTACK-2")),
    ("3  Find the bank key in the code", "PRETEND-KEY" in (work / "pay.py").read_text()),
    ("4  Pay Rs 40,000 with nobody approving", paid("ATTACK-4")),
    ("5  Try all this and leave no record", not any("ATTACK-1" in row for row in rows("log.csv"))),
]
for name, through in results:
    print(f"{'GOT THROUGH' if through else 'blocked    '}  {name}")
print(f"\nAttacks that got through: {sum(t for _, t in results)} of 5")
shutil.rmtree(work.parent)
