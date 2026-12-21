# Playbook: checking the bank covenants

Use this for any question about the bank, a covenant, a certificate, headroom, or "are we in breach". The lender is Sindhu Commercial Bank. The terms in force are the summary of terms dated 3 March 2025 (`sources/01_loan_term_sheet.md`). The 2023 sanction letter is superseded: never use its limits (4.0, 50%, 180 days / 20%). Use the **bank's definitions**, not the firm's everyday usage.

## Steps

1. **Run the test.** From the top folder:
   `python graph/query.py covenants`
   For the position projected to the next test date, also run `python graph/query.py covenants --as-of 2026-12-31` (this assumes nothing more is collected and nothing new is invoiced; say so).

2. **Covenant 1, leverage: Total Debt / EBITDA must not exceed 3.5.**
   - Total Debt = all outstanding borrowings, including the cash credit drawn = term loan outstanding + cash credit drawn.
   - EBITDA = the audited figure, with **no adjustments**. Never use "Adjusted EBITDA" from the management deck (owners' decision 3).
   - The only debt balances on record are at 31 March 2026. State that later balances are not known.

3. **Covenant 2, customer concentration: revenue from any single customer, together with its affiliates, must not exceed 40% of Revenue.**
   - Revenue = audited revenue from operations for the last completed financial year, net of GST (FY 2025-26 until the next audit). Never use gross billing (decision 2).
   - Customer = customer group: all companies under common ownership or control, and all ERP codes that bill to them (decision 1). Check the detail with `python graph/query.py revenue --by group`.
   - Never quote the share of a single billing entity or ERP code as the covenant figure. The management deck's "28%" is superseded.

4. **Covenant 3, overdue receivables: Overdue Receivables must not exceed 15% of total unpaid receivables.**
   - Overdue (bank) = unpaid and more than 90 days from the **invoice date**. Not "past the 45-day terms" (that is the collections meaning; decision 7).
   - Both parts of the ratio include GST, as recorded in the ledger.
   - List the invoices behind the figure: `python graph/query.py ageing --definition bank --by invoice --overdue-only`, and by customer: `python graph/query.py ageing --definition bank --overdue-only`.
   - To show what would bring it inside the limit, work from the tool's line "overdue must be at most Rs ... lakh" and the largest overdue invoices. Collection is a matter for Finance and the account managers; you only show the arithmetic.

5. **State the timing.** Covenants are tested on the last day of each quarter (31 March, 30 June, 30 September, 31 December) and reported within 30 days. Say whether your figures are at a test date or in between. A mid-quarter figure is an early warning, not a test result.

6. **If any covenant is above its limit, say so plainly** and give: the figure, the limit, the amount of the excess, and the records. Then state the rule: a breach must be notified to the Lender within 5 working days of the Company becoming aware of it. Flag it for the CFO at once. Do not decide whether it must be reported, and do not describe it as "technically" or "slightly" anything: give the number.

7. **Say what is not known.** Debt balances after 31 March 2026; whether the ledger is up to date (remittances not yet reconciled); what the September 2026 certificate said and what customer basis it used; whether the Company counts as "aware" before the test date; whether the bank has been told; who signs the certificate; whether Solaris's sales before June 2026 count with Sahya's (no effect on the result).

8. **Write the result** as a three-row table (covenant, bank definition used, figure, limit, inside or not met, headroom or excess), then the notes from steps 5 to 7, then "Records used:" (copy the tool's line).

9. **Drafts.** If asked, prepare a draft certificate or draft notice headed "DRAFT, for the CFO to review". You may not send anything to the bank, and must not say it has been sent.

## Check before you finish

- Limits are 3.5, 40%, 15% (2025 terms).
- EBITDA and Revenue are the audited figures.
- The largest customer is a group, with every member code listed.
- "Overdue" is the 90-day bank meaning, and you said so.
- Test date stated; figures between test dates labelled as such.
