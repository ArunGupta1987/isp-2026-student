# Customer: Varda Agro Implements Pvt Ltd

Page type: customer (one page per billing entity, the legal company that is invoiced). Figures as at 1 December 2026.

## Identity

- Billing entity (name on invoices): **Varda Agro Implements Pvt Ltd** (source: `sources/04_erp_customer_master.csv`, `sources/08_receivables_ledger.csv`)
- CRM account: **Varda Agro Implements**, status Prospect, account manager S. Mehta, key account: No, CRM note: "Converted to customer in 2025" (source: `sources/05_crm_accounts.csv`)
- The ERP and the CRM share no common key. This CRM account was matched to this billing entity by comparing names; see [conflicts](../conflicts.md).

## Customer group (decided by the owners, 1 December 2026)

- This billing entity is not in any group named by the owners, so it is a customer on its own (a group of one). See [customer groups](../customer-groups/index.md). (source: `owner_decisions.md`, decision 1)
- Active customer (decided: at least one order in the last 12 months, that is on or after 1 December 2025, by ERP last order date): **yes**. The CRM status field is not maintained and is not to be relied on (decision 4).

## ERP customer codes

| Code | ERP name | GSTIN | City | Net sales FY 2025-26 (Rs lakh) | Last order date |
|---|---|---|---|---|---|
| C-123 | VARDA AGRO IMPLEMENTS | 08AATCV1718B1Z7 | Kota | 35.0 | 2026-08-19 |

Sources: `sources/04_erp_customer_master.csv`, `sources/06_erp_sales_fy2025-26.csv`.

Net sales FY 2025-26 for this billing entity, all codes: **Rs 35.0 lakh**, which is 0.96% of the ERP total of Rs 3640.0 lakh. See [customer concentration](../metrics/customer-concentration.md).

## Open sales orders

| SO | Code | Product | Qty | Net unit price (Rs) | Net value (Rs) | Promised date | Status |
|---|---|---|---|---|---|---|---|
| SO-2283 | C-123 | [CP-330](../products/cp-330.md) | 50 | 950 | 47,500 | 2026-12-08 | Open |
| SO-2277 | C-123 | [CP-330](../products/cp-330.md) | 250 | 950 | 237,500 | 2026-12-10 | Open |
| SO-2286 | C-123 | [BC-220](../products/bc-220.md) | 300 | 2400 | 720,000 | 2026-12-11 | Open |
| SO-2278 | C-123 | [EP-660](../products/ep-660.md) | 50 | 2750 | 137,500 | 2026-12-31 | Open |
| SO-2252 | C-123 | [BD-110](../products/bd-110.md) | 150 | 1200 | 180,000 | 2027-01-02 | Open |
| SO-2261 | C-123 | [CP-330](../products/cp-330.md) | 400 | 950 | 380,000 | 2027-01-08 | Open |
| SO-2311 | C-123 | [BC-220](../products/bc-220.md) | 400 | 2400 | 960,000 | 2027-01-13 | Open |
| SO-2296 | C-123 | [BC-220](../products/bc-220.md) | 150 | 2400 | 360,000 | 2027-01-22 | Open |

8 open orders, net value Rs 3,022,500 (source: `sources/07_erp_open_sales_orders.csv`).

## Receivables

5 invoices in the ledger, 2 open, 3 paid. Amounts include GST. Terms on every invoice: 45 days (source: `sources/08_receivables_ledger.csv`).

| Invoice | Invoice date | Amount incl. GST (Rs lakh) | Age in days at 1 Dec 2026 | Past 45-day terms | More than 90 days old |
|---|---|---|---|---|---|
| INV-891 | 2026-10-09 | 3.6 | 53 | yes | no |
| INV-873 | 2026-10-15 | 8.9 | 47 | yes | no |

Open total Rs 12.5 lakh; past 45-day terms Rs 12.5 lakh; more than 90 days from invoice date Rs 0.0 lakh. The two meanings of "overdue" are explained in [overdue receivables](../metrics/overdue-receivables.md).

## Mailbox mentions (routine mail, September to November 2026)

- 2026-09-22, "Sample approval" (names VARDA AGRO IMPLEMENTS): Samples of BD-110 sent to Varda Agro Implements have been approved. Awaiting the schedule.
- 2026-11-21, "Debit note" (names VARDA AGRO IMPLEMENTS): Varda Agro Implements has raised a debit note for short supply of 12 pieces. Dispatch to check the weighbridge slip.

Source: `sources/17_emails.md`. Routine mail names the ERP short name, not the billing entity. See [mailbox](../systems/mailbox.md) for how reliable it is.

## Notes and conflicts

- **Decided by the owners:** the CRM status field is not maintained. On the ERP record (last order 19 August 2026) Varda is an **active customer**. The CRM "Prospect" status is superseded.
- Conflict: the CRM status is "Prospect", yet its own note says "Converted to customer in 2025", and the ERP shows sales, open orders and invoices. See [conflicts](../conflicts.md).
