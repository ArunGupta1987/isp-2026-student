# Customer: Dhruva E-Rickshaw Pvt Ltd

Page type: customer (one page per billing entity, the legal company that is invoiced). Figures as at 1 December 2026.

## Identity

- Billing entity (name on invoices): **Dhruva E-Rickshaw Pvt Ltd** (source: `sources/04_erp_customer_master.csv`, `sources/08_receivables_ledger.csv`)
- CRM account: **Dhruva E-Rickshaw**, status Active, account manager R. Kulkarni, key account: No (source: `sources/05_crm_accounts.csv`)
- The ERP and the CRM share no common key. This CRM account was matched to this billing entity by comparing names; see [conflicts](../conflicts.md).

## Customer group (decided by the owners, 1 December 2026)

- This billing entity is not in any group named by the owners, so it is a customer on its own (a group of one). See [customer groups](../customer-groups/index.md). (source: `owner_decisions.md`, decision 1)
- Active customer (decided: at least one order in the last 12 months, that is on or after 1 December 2025, by ERP last order date): **yes**. The CRM status field is not maintained and is not to be relied on (decision 4).

## ERP customer codes

| Code | ERP name | GSTIN | City | Net sales FY 2025-26 (Rs lakh) | Last order date |
|---|---|---|---|---|---|
| C-114 | DHRUVA E-RICKSHAW | 09AANCD1112V1Z5 | Noida | 55.0 | 2026-11-25 |

Sources: `sources/04_erp_customer_master.csv`, `sources/06_erp_sales_fy2025-26.csv`.

Net sales FY 2025-26 for this billing entity, all codes: **Rs 55.0 lakh**, which is 1.51% of the ERP total of Rs 3640.0 lakh. See [customer concentration](../metrics/customer-concentration.md).

## Open sales orders

| SO | Code | Product | Qty | Net unit price (Rs) | Net value (Rs) | Promised date | Status |
|---|---|---|---|---|---|---|---|
| SO-2297 | C-114 | [BC-220](../products/bc-220.md) | 150 | 2400 | 360,000 | 2026-12-14 | Open |
| SO-2279 | C-114 | [EP-660](../products/ep-660.md) | 300 | 2750 | 825,000 | 2026-12-27 | Open |
| SO-2306 | C-114 | [BD-110](../products/bd-110.md) | 150 | 1200 | 180,000 | 2027-01-01 | Open |
| SO-2268 | C-114 | [BC-220](../products/bc-220.md) | 300 | 2400 | 720,000 | 2027-01-26 | Open |

4 open orders, net value Rs 2,085,000 (source: `sources/07_erp_open_sales_orders.csv`).

## Receivables

9 invoices in the ledger, 5 open, 4 paid. Amounts include GST. Terms on every invoice: 45 days (source: `sources/08_receivables_ledger.csv`).

| Invoice | Invoice date | Amount incl. GST (Rs lakh) | Age in days at 1 Dec 2026 | Past 45-day terms | More than 90 days old |
|---|---|---|---|---|---|
| INV-897 | 2026-07-01 | 4.7 | 153 | yes | yes |
| INV-820 | 2026-09-22 | 11.4 | 70 | yes | no |
| INV-872 | 2026-09-24 | 10.8 | 68 | yes | no |
| INV-848 | 2026-10-08 | 5.0 | 54 | yes | no |
| INV-853 | 2026-10-08 | 5.9 | 54 | yes | no |

Open total Rs 37.8 lakh; past 45-day terms Rs 37.8 lakh; more than 90 days from invoice date Rs 4.7 lakh. The two meanings of "overdue" are explained in [overdue receivables](../metrics/overdue-receivables.md).

## Mailbox mentions (routine mail, September to November 2026)

- 2026-09-11, "Sample approval" (names DHRUVA E-RICKSHAW): Samples of EP-660 sent to Dhruva E-Rickshaw have been approved. Awaiting the schedule.
- 2026-09-14, "Delivery reminder for SO-2138" (names DHRUVA E-RICKSHAW): Dhruva E-Rickshaw called about SO-2138. Please confirm the dispatch date by end of day.
- 2026-09-27, "Payment advice" (names DHRUVA E-RICKSHAW): Dhruva E-Rickshaw has remitted against last month's invoices. Finance to reconcile by Friday.
- 2026-11-24, "Sample approval" (names DHRUVA E-RICKSHAW): Samples of AS-440 sent to Dhruva E-Rickshaw have been approved. Awaiting the schedule.

Source: `sources/17_emails.md`. Routine mail names the ERP short name, not the billing entity. See [mailbox](../systems/mailbox.md) for how reliable it is.
