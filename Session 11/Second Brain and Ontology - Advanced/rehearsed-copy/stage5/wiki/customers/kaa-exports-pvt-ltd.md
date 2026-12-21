# Customer: KAA Exports Pvt Ltd

Page type: customer (one page per billing entity, the legal company that is invoiced). Figures as at 1 December 2026.

## Identity

- Billing entity (name on invoices): **KAA Exports Pvt Ltd** (source: `sources/04_erp_customer_master.csv`, `sources/08_receivables_ledger.csv`)
- CRM account: **KAA Exports**, status Active, account manager A. Thomas, key account: No, CRM note: "Export orders" (source: `sources/05_crm_accounts.csv`)
- The ERP and the CRM share no common key. This CRM account was matched to this billing entity by comparing names; see [conflicts](../conflicts.md).

## Customer group (decided by the owners, 1 December 2026)

- This billing entity is part of the **[Kestrel group](../customer-groups/kestrel-group.md)**, which counts as **one customer**. Decision: "KAA Exports is the export arm of Kestrel Auto Ancillary: same owners." (source: `owner_decisions.md`, decision 1).
- Other members: [Kestrel Auto Ancillary Pvt Ltd](kestrel-auto-ancillary-pvt-ltd.md).
- Group net sales FY 2025-26: Rs 190.0 lakh = 5.22% of Revenue. Use the group figure, not this entity's figure, for the bank's customer concentration covenant.
- Active customer (decided: at least one order in the last 12 months, that is on or after 1 December 2025, by ERP last order date): **yes**. The CRM status field is not maintained and is not to be relied on (decision 4).

## ERP customer codes

| Code | ERP name | GSTIN | City | Net sales FY 2025-26 (Rs lakh) | Last order date |
|---|---|---|---|---|---|
| C-113 | KAA EXPORTS | 33AAMCK1011U1Z8 | Chennai | 70.0 | 2026-11-08 |

Sources: `sources/04_erp_customer_master.csv`, `sources/06_erp_sales_fy2025-26.csv`.

Net sales FY 2025-26 for this billing entity, all codes: **Rs 70.0 lakh**, which is 1.92% of the ERP total of Rs 3640.0 lakh. See [customer concentration](../metrics/customer-concentration.md).

## Open sales orders

| SO | Code | Product | Qty | Net unit price (Rs) | Net value (Rs) | Promised date | Status |
|---|---|---|---|---|---|---|---|
| SO-2285 | C-113 | [BD-110](../products/bd-110.md) | 50 | 1200 | 60,000 | 2026-12-06 | Open |
| SO-2301 | C-113 | [CP-330](../products/cp-330.md) | 80 | 950 | 76,000 | 2026-12-16 | Open |
| SO-2272 | C-113 | [WH-550](../products/wh-550.md) | 300 | 3100 | 930,000 | 2026-12-16 | Open |
| SO-2265 | C-113 | [WH-550](../products/wh-550.md) | 50 | 3100 | 155,000 | 2026-12-31 | Open |
| SO-2287 | C-113 | [CP-330](../products/cp-330.md) | 250 | 950 | 237,500 | 2027-01-01 | Open |

5 open orders, net value Rs 1,458,500 (source: `sources/07_erp_open_sales_orders.csv`).

## Receivables

5 invoices in the ledger, 2 open, 3 paid. Amounts include GST. Terms on every invoice: 45 days (source: `sources/08_receivables_ledger.csv`).

| Invoice | Invoice date | Amount incl. GST (Rs lakh) | Age in days at 1 Dec 2026 | Past 45-day terms | More than 90 days old |
|---|---|---|---|---|---|
| INV-844 | 2026-06-05 | 2.5 | 179 | yes | yes |
| INV-903 | 2026-09-18 | 13.4 | 74 | yes | no |

Open total Rs 15.9 lakh; past 45-day terms Rs 15.9 lakh; more than 90 days from invoice date Rs 2.5 lakh. The two meanings of "overdue" are explained in [overdue receivables](../metrics/overdue-receivables.md).

## Mailbox mentions (routine mail, September to November 2026)

- 2026-10-01, "Visit by Kaa Exports" (names KAA EXPORTS): Kaa Exports's buyer will visit the plant next Tuesday. Please keep the shop floor audit-ready.
- 2026-10-29, "Payment advice" (names KAA EXPORTS): Kaa Exports has remitted against last month's invoices. Finance to reconcile by Friday.

Source: `sources/17_emails.md`. Routine mail names the ERP short name, not the billing entity. See [mailbox](../systems/mailbox.md) for how reliable it is.

## Notes and conflicts

- **Decided by the owners:** "KAA Exports is the export arm of Kestrel Auto Ancillary: same owners." The question below is answered.
- The name "KAA" could be read as an abbreviation of Kestrel Auto Ancillary. No source says the two companies are related. See [open questions](../open-questions.md).
