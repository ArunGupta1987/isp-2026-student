# Customer: Trident Coach Builders Ltd

Page type: customer (one page per billing entity, the legal company that is invoiced). Figures as at 1 December 2026.

## Identity

- Billing entity (name on invoices): **Trident Coach Builders Ltd** (source: `sources/04_erp_customer_master.csv`, `sources/08_receivables_ledger.csv`)
- CRM account: **Trident Coach Builders**, status Active, account manager S. Mehta, key account: No (source: `sources/05_crm_accounts.csv`)
- The ERP and the CRM share no common key. This CRM account was matched to this billing entity by comparing names; see [conflicts](../conflicts.md).

## Customer group (decided by the owners, 1 December 2026)

- This billing entity is not in any group named by the owners, so it is a customer on its own (a group of one). See [customer groups](../customer-groups/index.md). (source: `owner_decisions.md`, decision 1)
- Active customer (decided: at least one order in the last 12 months, that is on or after 1 December 2025, by ERP last order date): **yes**. The CRM status field is not maintained and is not to be relied on (decision 4).

## ERP customer codes

| Code | ERP name | GSTIN | City | Net sales FY 2025-26 (Rs lakh) | Last order date |
|---|---|---|---|---|---|
| C-116 | TRIDENT COACH BUILDERS | 29AAPCT1314X1Z9 | Mysuru | 65.0 | 2026-11-13 |

Sources: `sources/04_erp_customer_master.csv`, `sources/06_erp_sales_fy2025-26.csv`.

Net sales FY 2025-26 for this billing entity, all codes: **Rs 65.0 lakh**, which is 1.79% of the ERP total of Rs 3640.0 lakh. See [customer concentration](../metrics/customer-concentration.md).

## Open sales orders

| SO | Code | Product | Qty | Net unit price (Rs) | Net value (Rs) | Promised date | Status |
|---|---|---|---|---|---|---|---|
| SO-2282 | C-116 | [BC-220](../products/bc-220.md) | 100 | 2400 | 240,000 | 2026-12-09 | Open |
| SO-2254 | C-116 | [EP-660](../products/ep-660.md) | 250 | 2750 | 687,500 | 2026-12-21 | Open |
| SO-2308 | C-116 | [WH-550](../products/wh-550.md) | 300 | 3100 | 930,000 | 2027-01-18 | Open |

3 open orders, net value Rs 1,857,500 (source: `sources/07_erp_open_sales_orders.csv`).

## Receivables

3 invoices in the ledger, 2 open, 1 paid. Amounts include GST. Terms on every invoice: 45 days (source: `sources/08_receivables_ledger.csv`).

| Invoice | Invoice date | Amount incl. GST (Rs lakh) | Age in days at 1 Dec 2026 | Past 45-day terms | More than 90 days old |
|---|---|---|---|---|---|
| INV-885 | 2026-09-28 | 15.9 | 64 | yes | no |
| INV-878 | 2026-10-05 | 3.1 | 57 | yes | no |

Open total Rs 19.0 lakh; past 45-day terms Rs 19.0 lakh; more than 90 days from invoice date Rs 0.0 lakh. The two meanings of "overdue" are explained in [overdue receivables](../metrics/overdue-receivables.md).

## Mailbox mentions (routine mail, September to November 2026)

- 2026-09-23, "Payment advice" (names TRIDENT COACH BUILDERS): Trident Coach Builders has remitted against last month's invoices. Finance to reconcile by Friday.
- 2026-10-18, "Payment advice" (names TRIDENT COACH BUILDERS): Trident Coach Builders has remitted against last month's invoices. Finance to reconcile by Friday.
- 2026-11-05, "Delivery reminder for SO-2123" (names TRIDENT COACH BUILDERS): Trident Coach Builders called about SO-2123. Please confirm the dispatch date by end of day.

Source: `sources/17_emails.md`. Routine mail names the ERP short name, not the billing entity. See [mailbox](../systems/mailbox.md) for how reliable it is.
