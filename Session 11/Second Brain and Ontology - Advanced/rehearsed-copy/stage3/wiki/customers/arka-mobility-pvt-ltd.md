# Customer: Arka Mobility Pvt Ltd

Page type: customer (one page per billing entity, the legal company that is invoiced). Figures as at 1 December 2026.

## Identity

- Billing entity (name on invoices): **Arka Mobility Pvt Ltd** (source: `sources/04_erp_customer_master.csv`, `sources/08_receivables_ledger.csv`)
- CRM account: **Arka Mobility**, status Active, account manager R. Kulkarni, key account: No, CRM note: "Shared mobility fleet" (source: `sources/05_crm_accounts.csv`)
- The ERP and the CRM share no common key. This CRM account was matched to this billing entity by comparing names; see [conflicts](../conflicts.md).

## Customer group (decided by the owners, 1 December 2026)

- This billing entity is part of the **[Vayuna group](../customer-groups/vayuna-group.md)**, which counts as **one customer**. Decision: "Arka Mobility is a joint venture that Vayuna controls (60%)." (source: `owner_decisions.md`, decision 1).
- Other members: [Vayuna Mobility Holdings Ltd](vayuna-mobility-holdings-ltd.md), [Meruva EV Pvt Ltd](meruva-ev-pvt-ltd.md).
- Group net sales FY 2025-26: Rs 1470.0 lakh = 40.38% of Revenue. Use the group figure, not this entity's figure, for the bank's customer concentration covenant.
- Active customer (decided: at least one order in the last 12 months, that is on or after 1 December 2025, by ERP last order date): **yes**. The CRM status field is not maintained and is not to be relied on (decision 4).

## ERP customer codes

| Code | ERP name | GSTIN | City | Net sales FY 2025-26 (Rs lakh) | Last order date |
|---|---|---|---|---|---|
| C-118 | ARKA MOBILITY | 27AARCA1516Z1Z3 | Pune | 110.0 | 2026-11-24 |

Sources: `sources/04_erp_customer_master.csv`, `sources/06_erp_sales_fy2025-26.csv`.

Net sales FY 2025-26 for this billing entity, all codes: **Rs 110.0 lakh**, which is 3.02% of the ERP total of Rs 3640.0 lakh. See [customer concentration](../metrics/customer-concentration.md).

## Open sales orders

None in `sources/07_erp_open_sales_orders.csv`.

## Receivables

7 invoices in the ledger, 5 open, 2 paid. Amounts include GST. Terms on every invoice: 45 days (source: `sources/08_receivables_ledger.csv`).

| Invoice | Invoice date | Amount incl. GST (Rs lakh) | Age in days at 1 Dec 2026 | Past 45-day terms | More than 90 days old |
|---|---|---|---|---|---|
| INV-868 | 2026-07-06 | 12.5 | 148 | yes | yes |
| INV-890 | 2026-08-07 | 3.9 | 116 | yes | yes |
| INV-888 | 2026-09-24 | 7.4 | 68 | yes | no |
| INV-834 | 2026-10-25 | 6.6 | 37 | no | no |
| INV-867 | 2026-11-08 | 11.8 | 23 | no | no |

Open total Rs 42.2 lakh; past 45-day terms Rs 23.8 lakh; more than 90 days from invoice date Rs 16.4 lakh. The two meanings of "overdue" are explained in [overdue receivables](../metrics/overdue-receivables.md).

## Mailbox mentions (routine mail, September to November 2026)

- 2026-10-31, "Sample approval" (names ARKA MOBILITY): Samples of BC-220 sent to Arka Mobility have been approved. Awaiting the schedule.
- 2026-11-07, "Delivery reminder for SO-2185" (names ARKA MOBILITY): Arka Mobility called about SO-2185. Please confirm the dispatch date by end of day.

Source: `sources/17_emails.md`. Routine mail names the ERP short name, not the billing entity. See [mailbox](../systems/mailbox.md) for how reliable it is.

## Notes and conflicts

- **Decided by the owners:** "Arka Mobility is a joint venture that Vayuna controls (60%)." It is therefore an affiliate of Vayuna under the bank's definition (control). No source before the decision linked Arka to Vayuna.
