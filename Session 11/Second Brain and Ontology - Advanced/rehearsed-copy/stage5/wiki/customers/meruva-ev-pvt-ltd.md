# Customer: Meruva EV Pvt Ltd

Page type: customer (one page per billing entity, the legal company that is invoiced). Figures as at 1 December 2026.

## Identity

- Billing entity (name on invoices): **Meruva EV Pvt Ltd** (source: `sources/04_erp_customer_master.csv`, `sources/08_receivables_ledger.csv`)
- CRM account: **Meruva EV**, status Active, account manager R. Kulkarni, key account: Yes, CRM note: "EV programme, fast growing" (source: `sources/05_crm_accounts.csv`)
- The ERP and the CRM share no common key. This CRM account was matched to this billing entity by comparing names; see [conflicts](../conflicts.md).

## Customer group (decided by the owners, 1 December 2026)

- This billing entity is part of the **[Vayuna group](../customer-groups/vayuna-group.md)**, which counts as **one customer**. Decision: "Meruva is wholly owned by Vayuna." (source: `owner_decisions.md`, decision 1).
- Other members: [Vayuna Mobility Holdings Ltd](vayuna-mobility-holdings-ltd.md), [Arka Mobility Pvt Ltd](arka-mobility-pvt-ltd.md).
- Group net sales FY 2025-26: Rs 1470.0 lakh = 40.38% of Revenue. Use the group figure, not this entity's figure, for the bank's customer concentration covenant.
- Active customer (decided: at least one order in the last 12 months, that is on or after 1 December 2025, by ERP last order date): **yes**. The CRM status field is not maintained and is not to be relied on (decision 4).

## ERP customer codes

| Code | ERP name | GSTIN | City | Net sales FY 2025-26 (Rs lakh) | Last order date |
|---|---|---|---|---|---|
| C-107 | MERUVA EV PVT LTD | 27AAHCM6607Q1Z9 | Pune | 330.0 | 2026-11-21 |

Sources: `sources/04_erp_customer_master.csv`, `sources/06_erp_sales_fy2025-26.csv`.

Net sales FY 2025-26 for this billing entity, all codes: **Rs 330.0 lakh**, which is 9.07% of the ERP total of Rs 3640.0 lakh. See [customer concentration](../metrics/customer-concentration.md).

## Open sales orders

| SO | Code | Product | Qty | Net unit price (Rs) | Net value (Rs) | Promised date | Status |
|---|---|---|---|---|---|---|---|
| SO-2211 | C-107 | [AS-440](../products/as-440.md) | 800 | 1850 | 1,480,000 | 2026-12-10 | Open |
| SO-2267 | C-107 | [BD-110](../products/bd-110.md) | 200 | 1200 | 240,000 | 2026-12-10 | Open |
| SO-2292 | C-107 | [BD-110](../products/bd-110.md) | 250 | 1200 | 300,000 | 2026-12-11 | Open |
| SO-2212 | C-107 | [EP-660](../products/ep-660.md) | 400 | 2750 | 1,100,000 | 2026-12-12 | Open |
| SO-2300 | C-107 | [CP-330](../products/cp-330.md) | 250 | 950 | 237,500 | 2026-12-30 | Open |
| SO-2303 | C-107 | [CP-330](../products/cp-330.md) | 400 | 950 | 380,000 | 2027-01-10 | Open |
| SO-2233 | C-107 | [EP-660](../products/ep-660.md) | 300 | 2750 | 825,000 | 2027-01-15 | Open |

7 open orders, net value Rs 4,562,500 (source: `sources/07_erp_open_sales_orders.csv`).

## Receivables

4 invoices in the ledger, 2 open, 2 paid. Amounts include GST. Terms on every invoice: 45 days (source: `sources/08_receivables_ledger.csv`).

| Invoice | Invoice date | Amount incl. GST (Rs lakh) | Age in days at 1 Dec 2026 | Past 45-day terms | More than 90 days old |
|---|---|---|---|---|---|
| INV-803 | 2026-08-28 | 35.4 | 95 | yes | yes |
| INV-815 | 2026-11-05 | 29.5 | 26 | no | no |

Open total Rs 64.9 lakh; past 45-day terms Rs 35.4 lakh; more than 90 days from invoice date Rs 35.4 lakh. The two meanings of "overdue" are explained in [overdue receivables](../metrics/overdue-receivables.md).

## Mailbox mentions (routine mail, September to November 2026)

- 2026-10-23, "Delivery reminder for SO-2183" (names MERUVA EV PVT LTD): Meruva Ev Pvt Ltd called about SO-2183. Please confirm the dispatch date by end of day.
- 2026-10-31, "Debit note" (names MERUVA EV PVT LTD): Meruva Ev Pvt Ltd has raised a debit note for short supply of 12 pieces. Dispatch to check the weighbridge slip.

Source: `sources/17_emails.md`. Routine mail names the ERP short name, not the billing entity. See [mailbox](../systems/mailbox.md) for how reliable it is.

## Notes and conflicts

- **Decided by the owners:** "Meruva is wholly owned by Vayuna." The statement below that the claim is unconfirmed is superseded. The credit limit request itself is still unanswered in the sources.
- A sales email of 14 October 2026 (R. Kulkarni to Finance) says: "Meruva is Vayuna's EV arm (wholly owned since 2024), so the parent stands behind it. Their buyer sits in the same Pune office as VML purchasing." It asks Finance to raise Meruva's credit limit. No ownership document is in the sources, the current credit limit is not in the sources, and no reply is in the mailbox. See [Meruva credit limit request](../events/meruva-credit-limit-request.md) and [Vayuna Mobility Holdings Ltd](vayuna-mobility-holdings-ltd.md).
- Largest open order for the delayed ABS sensor: SO-2211. See [ZX-9 chip delay](../events/zx9-chip-delay.md).
