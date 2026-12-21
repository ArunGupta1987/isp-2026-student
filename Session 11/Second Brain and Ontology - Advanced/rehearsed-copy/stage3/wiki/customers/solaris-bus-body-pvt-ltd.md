# Customer: Solaris Bus Body Pvt Ltd

Page type: customer (one page per billing entity, the legal company that is invoiced). Figures as at 1 December 2026.

## Identity

- Billing entity (name on invoices): **Solaris Bus Body Pvt Ltd** (source: `sources/04_erp_customer_master.csv`, `sources/08_receivables_ledger.csv`)
- CRM account: **Solaris Bus Body**, status Active, account manager S. Mehta, key account: No (source: `sources/05_crm_accounts.csv`)
- The ERP and the CRM share no common key. This CRM account was matched to this billing entity by comparing names; see [conflicts](../conflicts.md).

## Customer group (decided by the owners, 1 December 2026)

- This billing entity is part of the **[Sahya group](../customer-groups/sahya-group.md)**, which counts as **one customer**. Decision: "Solaris Bus Body was bought by Sahya Bus Corporation in June 2026." (source: `owner_decisions.md`, decision 1).
- Other members: [Sahya Bus Corporation Ltd](sahya-bus-corporation-ltd.md).
- Group net sales FY 2025-26: Rs 400.0 lakh = 10.99% of Revenue. Use the group figure, not this entity's figure, for the bank's customer concentration covenant.
- Active customer (decided: at least one order in the last 12 months, that is on or after 1 December 2025, by ERP last order date): **yes**. The CRM status field is not maintained and is not to be relied on (decision 4).

## ERP customer codes

| Code | ERP name | GSTIN | City | Net sales FY 2025-26 (Rs lakh) | Last order date |
|---|---|---|---|---|---|
| C-124 | SOLARIS BUS BODY | 29AAUCS1819C1Z4 | Tumakuru | 50.0 | 2026-11-17 |

Sources: `sources/04_erp_customer_master.csv`, `sources/06_erp_sales_fy2025-26.csv`.

Net sales FY 2025-26 for this billing entity, all codes: **Rs 50.0 lakh**, which is 1.37% of the ERP total of Rs 3640.0 lakh. See [customer concentration](../metrics/customer-concentration.md).

## Open sales orders

| SO | Code | Product | Qty | Net unit price (Rs) | Net value (Rs) | Promised date | Status |
|---|---|---|---|---|---|---|---|
| SO-2264 | C-124 | [CP-330](../products/cp-330.md) | 400 | 950 | 380,000 | 2026-12-20 | Open |
| SO-2305 | C-124 | [CP-330](../products/cp-330.md) | 80 | 950 | 76,000 | 2027-01-24 | Open |

2 open orders, net value Rs 456,000 (source: `sources/07_erp_open_sales_orders.csv`).

## Receivables

5 invoices in the ledger, 2 open, 3 paid. Amounts include GST. Terms on every invoice: 45 days (source: `sources/08_receivables_ledger.csv`).

| Invoice | Invoice date | Amount incl. GST (Rs lakh) | Age in days at 1 Dec 2026 | Past 45-day terms | More than 90 days old |
|---|---|---|---|---|---|
| INV-894 | 2026-09-24 | 12.2 | 68 | yes | no |
| INV-870 | 2026-11-25 | 3.2 | 6 | no | no |

Open total Rs 15.4 lakh; past 45-day terms Rs 12.2 lakh; more than 90 days from invoice date Rs 0.0 lakh. The two meanings of "overdue" are explained in [overdue receivables](../metrics/overdue-receivables.md).

## Mailbox mentions (routine mail, September to November 2026)

- 2026-10-02, "Payment advice" (names SOLARIS BUS BODY): Solaris Bus Body has remitted against last month's invoices. Finance to reconcile by Friday.
- 2026-11-08, "Debit note" (names SOLARIS BUS BODY): Solaris Bus Body has raised a debit note for short supply of 12 pieces. Dispatch to check the weighbridge slip.
- 2026-11-12, "Visit by Solaris Bus Body" (names SOLARIS BUS BODY): Solaris Bus Body's buyer will visit the plant next Tuesday. Please keep the shop floor audit-ready.
- 2026-11-21, "Delivery reminder for SO-2133" (names SOLARIS BUS BODY): Solaris Bus Body called about SO-2133. Please confirm the dispatch date by end of day.
- 2026-11-27, "Delivery reminder for SO-2143" (names SOLARIS BUS BODY): Solaris Bus Body called about SO-2143. Please confirm the dispatch date by end of day.

Source: `sources/17_emails.md`. Routine mail names the ERP short name, not the billing entity. See [mailbox](../systems/mailbox.md) for how reliable it is.

## Notes and conflicts

- **Decided by the owners:** "Solaris Bus Body was bought by Sahya Bus Corporation in June 2026." No source before the decision linked the two.
