# Customer: Zephyr Logistics Pvt Ltd

Page type: customer (one page per billing entity, the legal company that is invoiced). Figures as at 1 December 2026.

## Identity

- Billing entity (name on invoices): **Zephyr Logistics Pvt Ltd** (source: `sources/04_erp_customer_master.csv`, `sources/08_receivables_ledger.csv`)
- CRM account: **Zephyr Logistics**, status Active, account manager A. Thomas, key account: No (source: `sources/05_crm_accounts.csv`)
- The ERP and the CRM share no common key. This CRM account was matched to this billing entity by comparing names; see [conflicts](../conflicts.md).

## Customer group (decided by the owners, 1 December 2026)

- This billing entity is not in any group named by the owners, so it is a customer on its own (a group of one). See [customer groups](../customer-groups/index.md). (source: `owner_decisions.md`, decision 1)
- Active customer (decided: at least one order in the last 12 months, that is on or after 1 December 2025, by ERP last order date): **yes**. The CRM status field is not maintained and is not to be relied on (decision 4).

## ERP customer codes

| Code | ERP name | GSTIN | City | Net sales FY 2025-26 (Rs lakh) | Last order date |
|---|---|---|---|---|---|
| C-117 | ZEPHYR LOGISTICS | 27AAQCZ1415Y1Z6 | Mumbai | 45.0 | 2026-09-26 |

Sources: `sources/04_erp_customer_master.csv`, `sources/06_erp_sales_fy2025-26.csv`.

Net sales FY 2025-26 for this billing entity, all codes: **Rs 45.0 lakh**, which is 1.24% of the ERP total of Rs 3640.0 lakh. See [customer concentration](../metrics/customer-concentration.md).

## Open sales orders

| SO | Code | Product | Qty | Net unit price (Rs) | Net value (Rs) | Promised date | Status |
|---|---|---|---|---|---|---|---|
| SO-2289 | C-117 | [WH-550](../products/wh-550.md) | 200 | 3100 | 620,000 | 2026-12-07 | Open |
| SO-2291 | C-117 | [CP-330](../products/cp-330.md) | 100 | 950 | 95,000 | 2027-01-04 | Open |
| SO-2298 | C-117 | [EP-660](../products/ep-660.md) | 250 | 2750 | 687,500 | 2027-01-17 | Open |

3 open orders, net value Rs 1,402,500 (source: `sources/07_erp_open_sales_orders.csv`).

## Receivables

6 invoices in the ledger, 2 open, 4 paid. Amounts include GST. Terms on every invoice: 45 days (source: `sources/08_receivables_ledger.csv`).

| Invoice | Invoice date | Amount incl. GST (Rs lakh) | Age in days at 1 Dec 2026 | Past 45-day terms | More than 90 days old |
|---|---|---|---|---|---|
| INV-825 | 2026-07-12 | 13.7 | 142 | yes | yes |
| INV-846 | 2026-08-02 | 3.5 | 121 | yes | yes |

Open total Rs 17.2 lakh; past 45-day terms Rs 17.2 lakh; more than 90 days from invoice date Rs 17.2 lakh. The two meanings of "overdue" are explained in [overdue receivables](../metrics/overdue-receivables.md).

## Mailbox mentions (routine mail, September to November 2026)

- 2026-09-29, "Payment advice" (names ZEPHYR LOGISTICS): Zephyr Logistics has remitted against last month's invoices. Finance to reconcile by Friday.
- 2026-10-02, "Sample approval" (names ZEPHYR LOGISTICS): Samples of AS-440 sent to Zephyr Logistics have been approved. Awaiting the schedule.
- 2026-10-17, "Payment advice" (names ZEPHYR LOGISTICS): Zephyr Logistics has remitted against last month's invoices. Finance to reconcile by Friday.
- 2026-10-30, "Delivery reminder for SO-2128" (names ZEPHYR LOGISTICS): Zephyr Logistics called about SO-2128. Please confirm the dispatch date by end of day.
- 2026-11-04, "Delivery reminder for SO-2140" (names ZEPHYR LOGISTICS): Zephyr Logistics called about SO-2140. Please confirm the dispatch date by end of day.

Source: `sources/17_emails.md`. Routine mail names the ERP short name, not the billing entity. See [mailbox](../systems/mailbox.md) for how reliable it is.
