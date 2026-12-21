# Customer: Kestrel Auto Ancillary Pvt Ltd

Page type: customer (one page per billing entity, the legal company that is invoiced). Figures as at 1 December 2026.

## Identity

- Billing entity (name on invoices): **Kestrel Auto Ancillary Pvt Ltd** (source: `sources/04_erp_customer_master.csv`, `sources/08_receivables_ledger.csv`)
- CRM account: **Kestrel Auto Ancillary**, status Active, account manager A. Thomas, key account: No (source: `sources/05_crm_accounts.csv`)
- The ERP and the CRM share no common key. This CRM account was matched to this billing entity by comparing names; see [conflicts](../conflicts.md).

## Customer group (decided by the owners, 1 December 2026)

- This billing entity is part of the **[Kestrel group](../customer-groups/kestrel-group.md)**, which counts as **one customer**. Decision: "KAA Exports is the export arm of Kestrel Auto Ancillary: same owners." (source: `owner_decisions.md`, decision 1).
- Other members: [KAA Exports Pvt Ltd](kaa-exports-pvt-ltd.md).
- Group net sales FY 2025-26: Rs 190.0 lakh = 5.22% of Revenue. Use the group figure, not this entity's figure, for the bank's customer concentration covenant.
- Active customer (decided: at least one order in the last 12 months, that is on or after 1 December 2025, by ERP last order date): **yes**. The CRM status field is not maintained and is not to be relied on (decision 4).

## ERP customer codes

| Code | ERP name | GSTIN | City | Net sales FY 2025-26 (Rs lakh) | Last order date |
|---|---|---|---|---|---|
| C-112 | KESTREL AUTO ANCILLARY | 33AALCK9910T1Z1 | Hosur | 120.0 | 2026-11-22 |

Sources: `sources/04_erp_customer_master.csv`, `sources/06_erp_sales_fy2025-26.csv`.

Net sales FY 2025-26 for this billing entity, all codes: **Rs 120.0 lakh**, which is 3.30% of the ERP total of Rs 3640.0 lakh. See [customer concentration](../metrics/customer-concentration.md).

## Open sales orders

None in `sources/07_erp_open_sales_orders.csv`.

## Receivables

3 invoices in the ledger, 1 open, 2 paid. Amounts include GST. Terms on every invoice: 45 days (source: `sources/08_receivables_ledger.csv`).

| Invoice | Invoice date | Amount incl. GST (Rs lakh) | Age in days at 1 Dec 2026 | Past 45-day terms | More than 90 days old |
|---|---|---|---|---|---|
| INV-856 | 2026-10-19 | 2.5 | 43 | no | no |

Open total Rs 2.5 lakh; past 45-day terms Rs 0.0 lakh; more than 90 days from invoice date Rs 0.0 lakh. The two meanings of "overdue" are explained in [overdue receivables](../metrics/overdue-receivables.md).

## Mailbox mentions (routine mail, September to November 2026)

- 2026-11-04, "Delivery reminder for SO-2197" (names KESTREL AUTO ANCILLARY): Kestrel Auto Ancillary called about SO-2197. Please confirm the dispatch date by end of day.

Source: `sources/17_emails.md`. Routine mail names the ERP short name, not the billing entity. See [mailbox](../systems/mailbox.md) for how reliable it is.

## Notes and conflicts

- **Decided by the owners:** "KAA Exports is the export arm of Kestrel Auto Ancillary: same owners." The question below is answered.
- The name "KAA Exports Pvt Ltd" could be read as an abbreviation of Kestrel Auto Ancillary. No source says the two companies are related. See [open questions](../open-questions.md).
