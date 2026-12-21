# Covenant 1: Leverage

Page type: bank covenant. Facility: [term loan facility](../bank/term-loan-facility.md).

> **Decided by the owners (1 December 2026):** "EBITDA for the bank is the audited figure. 'Adjusted EBITDA' is an internal number." The result for the bank is therefore **3.27, inside the limit of 3.5**. The 3.04 version below (adjusted EBITDA) is superseded for bank purposes. The 2025 terms are the ones in force. (source: `owner_decisions.md`, decisions 3 and 9)

**Rule (current):** Total Debt divided by EBITDA shall not exceed 3.5 (source: `sources/01_loan_term_sheet.md`). The 2023 limit of 4.0 is superseded (source: `sources/00_loan_sanction_letter_2023.md`).

**Bank definitions:** Total Debt = all outstanding borrowings, including the cash credit drawn. EBITDA = as per the audited accounts, with no adjustments.

## Figures available

| Input | Value (Rs lakh) | Source |
|---|---|---|
| Term loan outstanding, 31 March 2026 | 1,180.0 | `sources/02_audited_financials_summary.md` |
| Cash credit drawn, 31 March 2026 | 520.0 | `sources/02_audited_financials_summary.md` |
| Total Debt, 31 March 2026 | 1,700.0 | sum of the two |
| EBITDA, audited, FY 2025-26 | 520.0 | `sources/02_audited_financials_summary.md` |
| "Adjusted EBITDA" in the management deck | 560.0 (Rs 5.6 crore) | `sources/03_management_deck_notes.md` |

## Result under each version

- Bank definition (audited EBITDA, no adjustments): 1,700.0 / 520.0 = **3.27**. Inside the limit of 3.5.
- Management deck version (adds back the Rs 40.0 lakh one-off warehouse move): 1,700.0 / 560.0 = 3.04. The term sheet says "with no adjustments", so this version does not fit the bank's wording. Recorded as a conflict in [conflicts](../conflicts.md), not resolved here.

## Limits of this result

- The debt figures are balances at 31 March 2026. The covenant is tested each quarter end. The debt outstanding at 30 September 2026 and at 31 December 2026 is not in the sources.
- With audited EBITDA of 520.0, the limit of 3.5 allows Total Debt of up to Rs 1,820.0 lakh, which is Rs 120.0 lakh above the March 2026 figure.
- Whether "all outstanding borrowings" includes anything other than the term loan and cash credit (for example supplier credit or leases) is not stated.

See also [EBITDA](../metrics/ebitda.md), [total debt](../metrics/total-debt.md).
