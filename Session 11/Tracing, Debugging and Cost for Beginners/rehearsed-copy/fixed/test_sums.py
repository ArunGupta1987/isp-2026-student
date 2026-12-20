import os, re, subprocess, sys, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))

def run_sums(csv_text=None):
    """Run sums.py (on transactions.csv, or on csv_text in a temp folder) and return {label: rupees}."""
    cwd = HERE
    if csv_text is not None:
        cwd = tempfile.mkdtemp()
        with open(os.path.join(cwd, "transactions.csv"), "w", encoding="utf-8") as f:
            f.write(csv_text)
    out = subprocess.run([sys.executable, os.path.join(HERE, "sums.py")], cwd=cwd,
                         capture_output=True, text=True, check=True).stdout
    nums = [int(x.replace(",", "")) for x in re.findall(r"Rs (-?[\d,]+)", out)]
    return dict(zip(["in", "out", "surplus"], nums))

def cover_ratio(surplus, existing=20000, principal=600000, yearly=0.14, months=24):
    r = yearly / 12
    emi = principal * r * (1 + r) ** months / ((1 + r) ** months - 1)
    return surplus / (existing + emi)

class SumsTests(unittest.TestCase):
    def test_real_statement_cover_ratio_is_1_23(self):  # the user's symptom (policy rules 2, 3, 5)
        s = run_sums()
        self.assertEqual(round(cover_ratio(s["surplus"]), 2), 1.23, s)

    def test_minimal_owner_transfer_and_loan_repayment_not_counted(self):
        s = run_sums("date,description,amount\n"
                     "2026-07-01,UPI sale,1000\n"
                     "2026-07-01,Transfer from A Kulkarni savings account,500\n"
                     "2026-07-01,Shop rent,-400\n"
                     "2026-07-01,Loan repayment Sahyadri Finance,-200\n")
        self.assertEqual((s["in"], s["out"]), (1000, 400), s)

if __name__ == "__main__":
    unittest.main()
