# Customer: Halcyon Gensets Pvt Ltd

Page type: customer (one page per billing entity, the legal company that is invoiced). Figures as at 1 December 2026.

## Identity

- Billing entity (name on invoices): **Halcyon Gensets Pvt Ltd** (source: `sources/04_erp_customer_master.csv`, `sources/08_receivables_ledger.csv`)
- CRM account: **Halcyon Gensets**, status Active, account manager A. Thomas, key account: No (source: `sources/05_crm_accounts.csv`)
- The ERP and the CRM share no common key. This CRM account was matched to this billing entity by comparing names; see [conflicts](../conflicts.md).

## Customer group (decided by the owners, 1 December 2026)

- This billing entity is not in any group named by the owners, so it is a customer on its own (a group of one). See [customer groups](../customer-groups/index.md). (source: `owner_decisions.md`, decision 1)
- Active customer (decided: at least one order in the last 12 months, that is on or after 1 December 2025, by ERP last order date): **no**. The CRM status field is not maintained and is not to be relied on (decision 4).

## ERP customer codes

| Code | ERP name | GSTIN | City | Net sales FY 2025-26 (Rs lakh) | Last order date |
|---|---|---|---|---|---|
| C-119 | HALCYON GENSETS | 24AASCH1617A1Z0 | Vadodara | 30.0 | 2025-09-30 |

Sources: `sources/04_erp_customer_master.csv`, `sources/06_erp_sales_fy2025-26.csv`.

Net sales FY 2025-26 for this billing entity, all codes: **Rs 30.0 lakh**, which is 0.82% of the ERP total of Rs 3640.0 lakh. See [customer concentration](../metrics/customer-concentration.md).

## Open sales orders

None in `sources/07_erp_open_sales_orders.csv`.

## Receivables

2 invoices in the ledger, 1 open, 1 paid. Amounts include GST. Terms on every invoice: 45 days (source: `sources/08_receivables_ledger.csv`).

| Invoice | Invoice date | Amount incl. GST (Rs lakh) | Age in days at 1 Dec 2026 | Past 45-day terms | More than 90 days old |
|---|---|---|---|---|---|
| INV-839 | 2026-09-15 | 5.8 | 77 | yes | no |

Open total Rs 5.8 lakh; past 45-day terms Rs 5.8 lakh; more than 90 days from invoice date Rs 0.0 lakh. The two meanings of "overdue" are explained in [overdue receivables](../metrics/overdue-receivables.md).

## Mailbox mentions (routine mail, September to November 2026)

None.

## Notes and conflicts

- **Decided by the owners:** an active customer has at least one order in the last 12 months. On the ERP last order date (30 September 2025) Halcyon is **not active**. The invoices dated July and September 2026 are still unexplained: recorded as not known.
- Oddity: the ERP last order date is 30 September 2025, but the ledger holds invoices dated 22 July 2026 and 15 September 2026. Not explained in the sources. See [conflicts](../conflicts.md).
