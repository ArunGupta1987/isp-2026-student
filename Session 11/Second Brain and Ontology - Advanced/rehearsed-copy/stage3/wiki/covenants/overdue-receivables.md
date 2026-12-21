# Covenant 3: Overdue receivables

Page type: bank covenant. Facility: [term loan facility](../bank/term-loan-facility.md).

> **Decided by the owners (1 December 2026):** "Overdue has two meanings. For collections: past the due date. For the bank: more than 90 days from the invoice date. Use the bank's meaning for anything about covenants." This page uses the bank's meaning throughout. Measured at 1 December 2026 the ratio is **24.15%, above the 15% limit**. Customers are groups: the [Vayuna group](../customer-groups/vayuna-group.md) accounts for Rs 113.8 lakh of the Rs 179.0 lakh. (source: `owner_decisions.md`, decisions 1 and 7)

**Rule (current):** Overdue Receivables shall not exceed 15% of total unpaid receivables (source: `sources/01_loan_term_sheet.md`). The 2023 rule (older than 180 days, not above 20%) is superseded.

**Bank definition:** "Overdue Receivables" means unpaid invoices outstanding for more than 90 days from the invoice date. Note that this counts from the **invoice date**, not from the due date, and that it is different from "past the 45-day payment terms". See [overdue receivables metric](../metrics/overdue-receivables.md).

## Figures from the receivables ledger (amounts include GST)

| Measured as at | Open invoices | Total unpaid (Rs lakh) | More than 90 days from invoice date (Rs lakh) | Ratio | Inside 15%? |
|---|---|---|---|---|---|
| 1 December 2026 (today) | 45 | 741.3 | 179.0 (11 invoices) | **24.15%** | **no** |
| 31 December 2026, if nothing more is collected and no new invoices are raised | 45 | 741.3 | 375.9 (22 invoices) | 50.71% | no |

Source: `sources/08_receivables_ledger.csv`, computed with today = 1 December 2026.

The 11 invoices more than 90 days old today:

| Invoice | Billing entity | Invoice date | Rs lakh | Age (days) |
|---|---|---|---|---|
| INV-844 | KAA Exports Pvt Ltd | 2026-06-05 | 2.5 | 179 |
| INV-897 | Dhruva E-Rickshaw Pvt Ltd | 2026-07-01 | 4.7 | 153 |
| INV-868 | Arka Mobility Pvt Ltd | 2026-07-06 | 12.5 | 148 |
| INV-822 | Sahya Bus Corporation Ltd | 2026-07-10 | 11.0 | 144 |
| INV-825 | Zephyr Logistics Pvt Ltd | 2026-07-12 | 13.7 | 142 |
| INV-802 | Coastline Fleet Services Pvt Ltd | 2026-07-15 | 18.9 | 139 |
| INV-846 | Zephyr Logistics Pvt Ltd | 2026-08-02 | 3.5 | 121 |
| INV-890 | Arka Mobility Pvt Ltd | 2026-08-07 | 3.9 | 116 |
| INV-836 | Indrel Tractors and Farm Equipment Ltd | 2026-08-08 | 10.9 | 115 |
| INV-801 | Vayuna Mobility Holdings Ltd | 2026-08-10 | 62.0 | 113 |
| INV-803 | Meruva EV Pvt Ltd | 2026-08-28 | 35.4 | 95 |

## Limits of this result

- The covenant is tested on the last day of each quarter. 1 December is not a test date. The next test date is 31 December 2026. Whether a mid-quarter reading above 15% counts as "becoming aware" of a breach, which would start the 5-working-day notice period, is not stated. See [open questions](../open-questions.md).
- The position at 30 September 2026 cannot be rebuilt: the ledger shows whether an invoice is paid, but not the date it was paid.
- The ledger is the status at an unstated date. Routine "Payment advice" emails say customers "remitted against last month's invoices" with Finance still to reconcile, so some open invoices may already be paid. See [receivables ledger](../systems/receivables-ledger.md).
- The ledger starts at invoices dated 1 June 2026. Whether older unpaid invoices exist is not known.
- The ratio uses amounts including GST for both top and bottom, so GST does not distort it.
- Collecting INV-801 (Vayuna, Rs 62.0 lakh) and INV-803 (Meruva, Rs 35.4 lakh) alone would bring today's figure to 81.6 / 643.9 = 12.67%.
