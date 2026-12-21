# Customer: Coastline Fleet Services Pvt Ltd

Page type: customer (one page per billing entity, the legal company that is invoiced). Figures as at 1 December 2026.

## Identity

- Billing entity (name on invoices): **Coastline Fleet Services Pvt Ltd** (source: `sources/04_erp_customer_master.csv`, `sources/08_receivables_ledger.csv`)
- CRM account: **Coastline Fleet Services**, status Active, account manager A. Thomas, key account: No (source: `sources/05_crm_accounts.csv`)
- The ERP and the CRM share no common key. This CRM account was matched to this billing entity by comparing names; see [conflicts](../conflicts.md).

## Customer group (decided by the owners, 1 December 2026)

- This billing entity is not in any group named by the owners, so it is a customer on its own (a group of one). See [customer groups](../customer-groups/index.md). (source: `owner_decisions.md`, decision 1)
- Its ERP codes bill to the same company, so they are the same customer (decision 1).
- Active customer (decided: at least one order in the last 12 months, that is on or after 1 December 2025, by ERP last order date): **yes**. The CRM status field is not maintained and is not to be relied on (decision 4).

## ERP customer codes

| Code | ERP name | GSTIN | City | Net sales FY 2025-26 (Rs lakh) | Last order date |
|---|---|---|---|---|---|
| C-105 | COASTLINE FLEET SVCS | 32AAFCC4405N1Z6 | Kochi | 250.0 | 2026-11-14 |
| C-121 | COASTLINE FLEET - GOA | 30AAFCC4405N1Z0 | Panaji | 25.0 | 2026-10-02 |

Sources: `sources/04_erp_customer_master.csv`, `sources/06_erp_sales_fy2025-26.csv`.

Net sales FY 2025-26 for this billing entity, all codes: **Rs 275.0 lakh**, which is 7.55% of the ERP total of Rs 3640.0 lakh. See [customer concentration](../metrics/customer-concentration.md).

## Open sales orders

| SO | Code | Product | Qty | Net unit price (Rs) | Net value (Rs) | Promised date | Status |
|---|---|---|---|---|---|---|---|
| SO-2207 | C-105 | [AS-440](../products/as-440.md) | 500 | 1850 | 925,000 | 2026-12-04 | Allocated |
| SO-2249 | C-121 | [CP-330](../products/cp-330.md) | 100 | 950 | 95,000 | 2026-12-08 | Open |
| SO-2270 | C-121 | [WH-550](../products/wh-550.md) | 200 | 3100 | 620,000 | 2026-12-10 | Open |
| SO-2224 | C-105 | [BC-220](../products/bc-220.md) | 200 | 2400 | 480,000 | 2026-12-22 | Open |
| SO-2259 | C-105 | [CP-330](../products/cp-330.md) | 400 | 950 | 380,000 | 2026-12-28 | Open |
| SO-2276 | C-105 | [BD-110](../products/bd-110.md) | 300 | 1200 | 360,000 | 2027-01-05 | Open |
| SO-2251 | C-121 | [BD-110](../products/bd-110.md) | 80 | 1200 | 96,000 | 2027-01-07 | Open |
| SO-2248 | C-105 | [WH-550](../products/wh-550.md) | 80 | 3100 | 248,000 | 2027-01-07 | Open |
| SO-2240 | C-105 | [CP-330](../products/cp-330.md) | 300 | 950 | 285,000 | 2027-01-12 | Open |
| SO-2271 | C-121 | [WH-550](../products/wh-550.md) | 200 | 3100 | 620,000 | 2027-01-16 | Open |
| SO-2310 | C-105 | [BD-110](../products/bd-110.md) | 400 | 1200 | 480,000 | 2027-01-22 | Open |

11 open orders, net value Rs 4,589,000 (source: `sources/07_erp_open_sales_orders.csv`).

## Receivables

7 invoices in the ledger, 3 open, 4 paid. Amounts include GST. Terms on every invoice: 45 days (source: `sources/08_receivables_ledger.csv`).

| Invoice | Invoice date | Amount incl. GST (Rs lakh) | Age in days at 1 Dec 2026 | Past 45-day terms | More than 90 days old |
|---|---|---|---|---|---|
| INV-802 | 2026-07-15 | 18.9 | 139 | yes | yes |
| INV-814 | 2026-10-30 | 21.2 | 32 | no | no |
| INV-863 | 2026-11-16 | 13.0 | 15 | no | no |

Open total Rs 53.1 lakh; past 45-day terms Rs 18.9 lakh; more than 90 days from invoice date Rs 18.9 lakh. The two meanings of "overdue" are explained in [overdue receivables](../metrics/overdue-receivables.md).

## Mailbox mentions (routine mail, September to November 2026)

- 2026-09-03, "Sample approval" (names COASTLINE FLEET - GOA): Samples of BD-110 sent to Coastline Fleet - Goa have been approved. Awaiting the schedule.
- 2026-09-27, "Sample approval" (names COASTLINE FLEET SVCS): Samples of EP-660 sent to Coastline Fleet Svcs have been approved. Awaiting the schedule.
- 2026-10-02, "Sample approval" (names COASTLINE FLEET SVCS): Samples of BC-220 sent to Coastline Fleet Svcs have been approved. Awaiting the schedule.
- 2026-10-03, "Visit by Coastline Fleet Svcs" (names COASTLINE FLEET SVCS): Coastline Fleet Svcs's buyer will visit the plant next Tuesday. Please keep the shop floor audit-ready.
- 2026-10-12, "Delivery reminder for SO-2198" (names COASTLINE FLEET SVCS): Coastline Fleet Svcs called about SO-2198. Please confirm the dispatch date by end of day.
- 2026-10-15, "Payment advice" (names COASTLINE FLEET - GOA): Coastline Fleet - Goa has remitted against last month's invoices. Finance to reconcile by Friday.
- 2026-10-15, "Delivery reminder for SO-2196" (names COASTLINE FLEET - GOA): Coastline Fleet - Goa called about SO-2196. Please confirm the dispatch date by end of day.
- 2026-10-17, "Payment advice" (names COASTLINE FLEET SVCS): Coastline Fleet Svcs has remitted against last month's invoices. Finance to reconcile by Friday.
- 2026-11-20, "Payment advice" (names COASTLINE FLEET - GOA): Coastline Fleet - Goa has remitted against last month's invoices. Finance to reconcile by Friday.
- 2026-11-21, "Payment advice" (names COASTLINE FLEET - GOA): Coastline Fleet - Goa has remitted against last month's invoices. Finance to reconcile by Friday.
- 2026-11-30, "Sample approval" (names COASTLINE FLEET SVCS): Samples of BC-220 sent to Coastline Fleet Svcs have been approved. Awaiting the schedule.

Source: `sources/17_emails.md`. Routine mail names the ERP short name, not the billing entity. See [mailbox](../systems/mailbox.md) for how reliable it is.

## Notes and conflicts

- SO-2207 (500 AS-440) is the only order with status "Allocated"; Stores wrote on 30 November 2026 that 500 pcs are "picked and packed for Coastline (SO-2207)". See [AS-440 stock position](../events/as440-quality-hold.md).
- Two ERP codes (C-105 Kochi, C-121 Panaji) with different GSTINs and the same billing entity.
