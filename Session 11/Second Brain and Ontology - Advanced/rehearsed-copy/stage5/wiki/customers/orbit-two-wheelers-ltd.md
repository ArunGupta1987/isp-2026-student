# Customer: Orbit Two-Wheelers Ltd

Page type: customer (one page per billing entity, the legal company that is invoiced). Figures as at 1 December 2026.

## Identity

- Billing entity (name on invoices): **Orbit Two-Wheelers Ltd** (source: `sources/04_erp_customer_master.csv`, `sources/08_receivables_ledger.csv`)
- CRM account: **Orbit Two-Wheelers**, status Active, account manager A. Thomas, key account: No (source: `sources/05_crm_accounts.csv`)
- The ERP and the CRM share no common key. This CRM account was matched to this billing entity by comparing names; see [conflicts](../conflicts.md).

## Customer group (decided by the owners, 1 December 2026)

- This billing entity is not in any group named by the owners, so it is a customer on its own (a group of one). See [customer groups](../customer-groups/index.md). (source: `owner_decisions.md`, decision 1)
- Its ERP codes bill to the same company, so they are the same customer (decision 1).
- Active customer (decided: at least one order in the last 12 months, that is on or after 1 December 2025, by ERP last order date): **yes**. The CRM status field is not maintained and is not to be relied on (decision 4).

## ERP customer codes

| Code | ERP name | GSTIN | City | Net sales FY 2025-26 (Rs lakh) | Last order date |
|---|---|---|---|---|---|
| C-106 | ORBIT 2W | 27AAGCO5506P1Z3 | Aurangabad | 300.0 | 2026-11-19 |
| C-122 | ORBIT 2W SPARES | 27AAGCO5506P1Z3 | Aurangabad | 20.0 | 2026-11-10 |

Sources: `sources/04_erp_customer_master.csv`, `sources/06_erp_sales_fy2025-26.csv`.

Net sales FY 2025-26 for this billing entity, all codes: **Rs 320.0 lakh**, which is 8.79% of the ERP total of Rs 3640.0 lakh. See [customer concentration](../metrics/customer-concentration.md).

## Open sales orders

| SO | Code | Product | Qty | Net unit price (Rs) | Net value (Rs) | Promised date | Status |
|---|---|---|---|---|---|---|---|
| SO-2255 | C-106 | [BC-220](../products/bc-220.md) | 150 | 2400 | 360,000 | 2026-12-07 | Open |
| SO-2309 | C-106 | [BD-110](../products/bd-110.md) | 100 | 1200 | 120,000 | 2026-12-10 | Open |
| SO-2213 | C-106 | [BD-110](../products/bd-110.md) | 900 | 1200 | 1,080,000 | 2026-12-14 | Open |
| SO-2222 | C-106 | [AS-440](../products/as-440.md) | 400 | 1850 | 740,000 | 2026-12-19 | Open |
| SO-2275 | C-106 | [EP-660](../products/ep-660.md) | 200 | 2750 | 550,000 | 2026-12-20 | Open |
| SO-2250 | C-122 | [EP-660](../products/ep-660.md) | 150 | 2750 | 412,500 | 2026-12-25 | Open |
| SO-2266 | C-106 | [CP-330](../products/cp-330.md) | 80 | 950 | 76,000 | 2027-01-02 | Open |
| SO-2284 | C-122 | [BD-110](../products/bd-110.md) | 100 | 1200 | 120,000 | 2027-01-05 | Open |

8 open orders, net value Rs 3,458,500 (source: `sources/07_erp_open_sales_orders.csv`).

## Receivables

7 invoices in the ledger, 3 open, 4 paid. Amounts include GST. Terms on every invoice: 45 days (source: `sources/08_receivables_ledger.csv`).

| Invoice | Invoice date | Amount incl. GST (Rs lakh) | Age in days at 1 Dec 2026 | Past 45-day terms | More than 90 days old |
|---|---|---|---|---|---|
| INV-810 | 2026-10-12 | 33.0 | 50 | yes | no |
| INV-818 | 2026-11-20 | 27.1 | 11 | no | no |
| INV-826 | 2026-11-28 | 9.2 | 3 | no | no |

Open total Rs 69.3 lakh; past 45-day terms Rs 33.0 lakh; more than 90 days from invoice date Rs 0.0 lakh. The two meanings of "overdue" are explained in [overdue receivables](../metrics/overdue-receivables.md).

## Mailbox mentions (routine mail, September to November 2026)

- 2026-09-26, "Debit note" (names ORBIT 2W): Orbit 2W has raised a debit note for short supply of 12 pieces. Dispatch to check the weighbridge slip.
- 2026-10-04, "Visit by Orbit 2W" (names ORBIT 2W): Orbit 2W's buyer will visit the plant next Tuesday. Please keep the shop floor audit-ready.
- 2026-10-05, "Payment advice" (names ORBIT 2W SPARES): Orbit 2W Spares has remitted against last month's invoices. Finance to reconcile by Friday.
- 2026-10-14, "Debit note" (names ORBIT 2W): Orbit 2W has raised a debit note for short supply of 12 pieces. Dispatch to check the weighbridge slip.
- 2026-10-24, "Sample approval" (names ORBIT 2W): Samples of AS-440 sent to Orbit 2W have been approved. Awaiting the schedule.
- 2026-11-21, "Sample approval" (names ORBIT 2W): Samples of BD-110 sent to Orbit 2W have been approved. Awaiting the schedule.
- 2026-11-24, "Debit note" (names ORBIT 2W SPARES): Orbit 2W Spares has raised a debit note for short supply of 12 pieces. Dispatch to check the weighbridge slip.
- 2026-11-29, "Payment advice" (names ORBIT 2W): Orbit 2W has remitted against last month's invoices. Finance to reconcile by Friday.

Source: `sources/17_emails.md`. Routine mail names the ERP short name, not the billing entity. See [mailbox](../systems/mailbox.md) for how reliable it is.

## Notes and conflicts

- Two ERP codes (C-106, C-122 spares) with the same GSTIN and the same billing entity.
