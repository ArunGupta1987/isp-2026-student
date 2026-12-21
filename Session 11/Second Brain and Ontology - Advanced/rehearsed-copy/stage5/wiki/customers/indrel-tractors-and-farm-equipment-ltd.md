# Customer: Indrel Tractors and Farm Equipment Ltd

Page type: customer (one page per billing entity, the legal company that is invoiced). Figures as at 1 December 2026.

## Identity

- Billing entity (name on invoices): **Indrel Tractors and Farm Equipment Ltd** (source: `sources/04_erp_customer_master.csv`, `sources/08_receivables_ledger.csv`)
- CRM account: **Indrel Tractors & Farm Equipment**, status Active, account manager S. Mehta, key account: Yes (source: `sources/05_crm_accounts.csv`)
- The ERP and the CRM share no common key. This CRM account was matched to this billing entity by comparing names; see [conflicts](../conflicts.md).

## Customer group (decided by the owners, 1 December 2026)

- This billing entity is not in any group named by the owners, so it is a customer on its own (a group of one). See [customer groups](../customer-groups/index.md). (source: `owner_decisions.md`, decision 1)
- Active customer (decided: at least one order in the last 12 months, that is on or after 1 December 2025, by ERP last order date): **yes**. The CRM status field is not maintained and is not to be relied on (decision 4).

## ERP customer codes

| Code | ERP name | GSTIN | City | Net sales FY 2025-26 (Rs lakh) | Last order date |
|---|---|---|---|---|---|
| C-103 | INDREL TRACTORS | 24AABCI2203L1Z8 | Rajkot | 540.0 | 2026-11-20 |

Sources: `sources/04_erp_customer_master.csv`, `sources/06_erp_sales_fy2025-26.csv`.

Net sales FY 2025-26 for this billing entity, all codes: **Rs 540.0 lakh**, which is 14.84% of the ERP total of Rs 3640.0 lakh. See [customer concentration](../metrics/customer-concentration.md).

## Open sales orders

| SO | Code | Product | Qty | Net unit price (Rs) | Net value (Rs) | Promised date | Status |
|---|---|---|---|---|---|---|---|
| SO-2244 | C-103 | [BC-220](../products/bc-220.md) | 300 | 2400 | 720,000 | 2026-12-05 | Open |
| SO-2202 | C-103 | [CP-330](../products/cp-330.md) | 2000 | 950 | 1,900,000 | 2026-12-08 | Open |
| SO-2273 | C-103 | [BC-220](../products/bc-220.md) | 100 | 2400 | 240,000 | 2026-12-11 | Open |
| SO-2218 | C-103 | [BC-220](../products/bc-220.md) | 350 | 2400 | 840,000 | 2026-12-18 | Open |
| SO-2262 | C-103 | [WH-550](../products/wh-550.md) | 80 | 3100 | 248,000 | 2026-12-19 | Open |
| SO-2260 | C-103 | [BD-110](../products/bd-110.md) | 250 | 1200 | 300,000 | 2026-12-23 | Open |
| SO-2241 | C-103 | [BD-110](../products/bd-110.md) | 80 | 1200 | 96,000 | 2026-12-25 | Open |
| SO-2269 | C-103 | [WH-550](../products/wh-550.md) | 100 | 3100 | 310,000 | 2026-12-30 | Open |
| SO-2230 | C-103 | [AS-440](../products/as-440.md) | 300 | 1850 | 555,000 | 2027-01-09 | Open |
| SO-2263 | C-103 | [WH-550](../products/wh-550.md) | 50 | 3100 | 155,000 | 2027-01-17 | Open |

10 open orders, net value Rs 5,364,000 (source: `sources/07_erp_open_sales_orders.csv`).

## Receivables

5 invoices in the ledger, 4 open, 1 paid. Amounts include GST. Terms on every invoice: 45 days (source: `sources/08_receivables_ledger.csv`).

| Invoice | Invoice date | Amount incl. GST (Rs lakh) | Age in days at 1 Dec 2026 | Past 45-day terms | More than 90 days old |
|---|---|---|---|---|---|
| INV-836 | 2026-08-08 | 10.9 | 115 | yes | yes |
| INV-807 | 2026-09-30 | 55.0 | 62 | yes | no |
| INV-862 | 2026-10-28 | 13.9 | 34 | no | no |
| INV-816 | 2026-11-12 | 41.3 | 19 | no | no |

Open total Rs 121.1 lakh; past 45-day terms Rs 65.9 lakh; more than 90 days from invoice date Rs 10.9 lakh. The two meanings of "overdue" are explained in [overdue receivables](../metrics/overdue-receivables.md).

## Mailbox mentions (routine mail, September to November 2026)

- 2026-09-23, "Visit by Indrel Tractors" (names INDREL TRACTORS): Indrel Tractors's buyer will visit the plant next Tuesday. Please keep the shop floor audit-ready.
- 2026-09-26, "Delivery reminder for SO-2105" (names INDREL TRACTORS): Indrel Tractors called about SO-2105. Please confirm the dispatch date by end of day.
- 2026-10-18, "Visit by Indrel Tractors" (names INDREL TRACTORS): Indrel Tractors's buyer will visit the plant next Tuesday. Please keep the shop floor audit-ready.
- 2026-10-21, "Visit by Indrel Tractors" (names INDREL TRACTORS): Indrel Tractors's buyer will visit the plant next Tuesday. Please keep the shop floor audit-ready.
- 2026-10-28, "Delivery reminder for SO-2159" (names INDREL TRACTORS): Indrel Tractors called about SO-2159. Please confirm the dispatch date by end of day.
- 2026-11-02, "Debit note" (names INDREL TRACTORS): Indrel Tractors has raised a debit note for short supply of 12 pieces. Dispatch to check the weighbridge slip.

Source: `sources/17_emails.md`. Routine mail names the ERP short name, not the billing entity. See [mailbox](../systems/mailbox.md) for how reliable it is.
