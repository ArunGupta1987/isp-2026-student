# Customer: Prithvi Earthmovers Ltd

Page type: customer (one page per billing entity, the legal company that is invoiced). Figures as at 1 December 2026.

## Identity

- Billing entity (name on invoices): **Prithvi Earthmovers Ltd** (source: `sources/04_erp_customer_master.csv`, `sources/08_receivables_ledger.csv`)
- CRM account: **Prithvi Earthmovers**, status Active, account manager S. Mehta, key account: No, CRM note: "Nashik and Nagpur plants" (source: `sources/05_crm_accounts.csv`)
- The ERP and the CRM share no common key. This CRM account was matched to this billing entity by comparing names; see [conflicts](../conflicts.md).

## Customer group (decided by the owners, 1 December 2026)

- This billing entity is not in any group named by the owners, so it is a customer on its own (a group of one). See [customer groups](../customer-groups/index.md). (source: `owner_decisions.md`, decision 1)
- Its ERP codes bill to the same company, so they are the same customer (decision 1).
- Active customer (decided: at least one order in the last 12 months, that is on or after 1 December 2025, by ERP last order date): **yes**. The CRM status field is not maintained and is not to be relied on (decision 4).

## ERP customer codes

| Code | ERP name | GSTIN | City | Net sales FY 2025-26 (Rs lakh) | Last order date |
|---|---|---|---|---|---|
| C-110 | PRITHVI EARTHMOVERS | 27AAKCP8809S1Z7 | Nashik | 95.0 | 2026-11-03 |
| C-111 | PRITHVI EM - NAGPUR | 27AAKCP8809S2Z6 | Nagpur | 40.0 | 2026-10-17 |

Sources: `sources/04_erp_customer_master.csv`, `sources/06_erp_sales_fy2025-26.csv`.

Net sales FY 2025-26 for this billing entity, all codes: **Rs 135.0 lakh**, which is 3.71% of the ERP total of Rs 3640.0 lakh. See [customer concentration](../metrics/customer-concentration.md).

## Open sales orders

| SO | Code | Product | Qty | Net unit price (Rs) | Net value (Rs) | Promised date | Status |
|---|---|---|---|---|---|---|---|
| SO-2257 | C-111 | [WH-550](../products/wh-550.md) | 80 | 3100 | 248,000 | 2026-12-09 | Open |
| SO-2294 | C-110 | [BD-110](../products/bd-110.md) | 250 | 1200 | 300,000 | 2026-12-12 | Open |
| SO-2256 | C-111 | [EP-660](../products/ep-660.md) | 400 | 2750 | 1,100,000 | 2026-12-23 | Open |

3 open orders, net value Rs 1,648,000 (source: `sources/07_erp_open_sales_orders.csv`).

## Receivables

12 invoices in the ledger, 3 open, 9 paid. Amounts include GST. Terms on every invoice: 45 days (source: `sources/08_receivables_ledger.csv`).

| Invoice | Invoice date | Amount incl. GST (Rs lakh) | Age in days at 1 Dec 2026 | Past 45-day terms | More than 90 days old |
|---|---|---|---|---|---|
| INV-843 | 2026-09-23 | 4.5 | 69 | yes | no |
| INV-842 | 2026-11-08 | 12.6 | 23 | no | no |
| INV-881 | 2026-11-14 | 6.3 | 17 | no | no |

Open total Rs 23.4 lakh; past 45-day terms Rs 4.5 lakh; more than 90 days from invoice date Rs 0.0 lakh. The two meanings of "overdue" are explained in [overdue receivables](../metrics/overdue-receivables.md).

## Mailbox mentions (routine mail, September to November 2026)

- 2026-09-01, "Payment advice" (names PRITHVI EARTHMOVERS): Prithvi Earthmovers has remitted against last month's invoices. Finance to reconcile by Friday.
- 2026-09-13, "Payment advice" (names PRITHVI EARTHMOVERS): Prithvi Earthmovers has remitted against last month's invoices. Finance to reconcile by Friday.
- 2026-09-26, "Debit note" (names PRITHVI EM - NAGPUR): Prithvi Em - Nagpur has raised a debit note for short supply of 12 pieces. Dispatch to check the weighbridge slip.
- 2026-10-04, "Visit by Prithvi Em - Nagpur" (names PRITHVI EM - NAGPUR): Prithvi Em - Nagpur's buyer will visit the plant next Tuesday. Please keep the shop floor audit-ready.
- 2026-11-07, "Payment advice" (names PRITHVI EARTHMOVERS): Prithvi Earthmovers has remitted against last month's invoices. Finance to reconcile by Friday.
- 2026-11-29, "Sample approval" (names PRITHVI EM - NAGPUR): Samples of EP-660 sent to Prithvi Em - Nagpur have been approved. Awaiting the schedule.

Source: `sources/17_emails.md`. Routine mail names the ERP short name, not the billing entity. See [mailbox](../systems/mailbox.md) for how reliable it is.

## Notes and conflicts

- Two ERP codes (C-110 Nashik, C-111 Nagpur) with different GSTINs and the same billing entity.
