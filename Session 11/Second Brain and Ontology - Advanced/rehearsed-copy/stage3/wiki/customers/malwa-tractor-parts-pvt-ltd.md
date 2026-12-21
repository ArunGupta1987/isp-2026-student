# Customer: Malwa Tractor Parts Pvt Ltd

Page type: customer (one page per billing entity, the legal company that is invoiced). Figures as at 1 December 2026.

## Identity

- Billing entity (name on invoices): **Malwa Tractor Parts Pvt Ltd** (source: `sources/04_erp_customer_master.csv`, `sources/08_receivables_ledger.csv`)
- CRM account: **Malwa Tractor Parts**, status Active, account manager S. Mehta, key account: No (source: `sources/05_crm_accounts.csv`)
- The ERP and the CRM share no common key. This CRM account was matched to this billing entity by comparing names; see [conflicts](../conflicts.md).

## Customer group (decided by the owners, 1 December 2026)

- This billing entity is not in any group named by the owners, so it is a customer on its own (a group of one). See [customer groups](../customer-groups/index.md). (source: `owner_decisions.md`, decision 1)
- Active customer (decided: at least one order in the last 12 months, that is on or after 1 December 2025, by ERP last order date): **yes**. The CRM status field is not maintained and is not to be relied on (decision 4).

## ERP customer codes

| Code | ERP name | GSTIN | City | Net sales FY 2025-26 (Rs lakh) | Last order date |
|---|---|---|---|---|---|
| C-115 | MALWA TRACTOR PARTS | 23AAOCM1213W1Z2 | Dewas | 80.0 | 2026-10-21 |

Sources: `sources/04_erp_customer_master.csv`, `sources/06_erp_sales_fy2025-26.csv`.

Net sales FY 2025-26 for this billing entity, all codes: **Rs 80.0 lakh**, which is 2.20% of the ERP total of Rs 3640.0 lakh. See [customer concentration](../metrics/customer-concentration.md).

## Open sales orders

| SO | Code | Product | Qty | Net unit price (Rs) | Net value (Rs) | Promised date | Status |
|---|---|---|---|---|---|---|---|
| SO-2243 | C-115 | [BD-110](../products/bd-110.md) | 300 | 1200 | 360,000 | 2026-12-06 | Open |
| SO-2307 | C-115 | [BC-220](../products/bc-220.md) | 250 | 2400 | 600,000 | 2026-12-07 | Open |
| SO-2253 | C-115 | [EP-660](../products/ep-660.md) | 250 | 2750 | 687,500 | 2026-12-31 | Open |
| SO-2258 | C-115 | [EP-660](../products/ep-660.md) | 100 | 2750 | 275,000 | 2027-01-19 | Open |

4 open orders, net value Rs 1,922,500 (source: `sources/07_erp_open_sales_orders.csv`).

## Receivables

2 invoices in the ledger, 0 open, 2 paid. Amounts include GST. Terms on every invoice: 45 days (source: `sources/08_receivables_ledger.csv`).

## Mailbox mentions (routine mail, September to November 2026)

- 2026-09-01, "Visit by Malwa Tractor Parts" (names MALWA TRACTOR PARTS): Malwa Tractor Parts's buyer will visit the plant next Tuesday. Please keep the shop floor audit-ready.
- 2026-09-01, "Sample approval" (names MALWA TRACTOR PARTS): Samples of BD-110 sent to Malwa Tractor Parts have been approved. Awaiting the schedule.
- 2026-09-23, "Sample approval" (names MALWA TRACTOR PARTS): Samples of AS-440 sent to Malwa Tractor Parts have been approved. Awaiting the schedule.
- 2026-10-12, "Debit note" (names MALWA TRACTOR PARTS): Malwa Tractor Parts has raised a debit note for short supply of 12 pieces. Dispatch to check the weighbridge slip.
- 2026-10-31, "Payment advice" (names MALWA TRACTOR PARTS): Malwa Tractor Parts has remitted against last month's invoices. Finance to reconcile by Friday.

Source: `sources/17_emails.md`. Routine mail names the ERP short name, not the billing entity. See [mailbox](../systems/mailbox.md) for how reliable it is.
