# Customer: Vayuna Mobility Holdings Ltd

Page type: customer (one page per billing entity, the legal company that is invoiced). Figures as at 1 December 2026.

## Identity

- Billing entity (name on invoices): **Vayuna Mobility Holdings Ltd** (source: `sources/04_erp_customer_master.csv`, `sources/08_receivables_ledger.csv`)
- CRM account: **Vayuna Motors Ltd**, status Active, account manager R. Kulkarni, key account: Yes, CRM note: "Pune and Chennai plants" (source: `sources/05_crm_accounts.csv`)
- The ERP and the CRM share no common key. This CRM account was matched to this billing entity by comparing names; see [conflicts](../conflicts.md).

## Customer group (decided by the owners, 1 December 2026)

- This billing entity is part of the **[Vayuna group](../customer-groups/vayuna-group.md)**, which counts as **one customer**. Decision: "VML Pune and VML Chennai, with Meruva EV and Arka Mobility, are "the Vayuna group"." (source: `owner_decisions.md`, decision 1).
- Other members: [Meruva EV Pvt Ltd](meruva-ev-pvt-ltd.md), [Arka Mobility Pvt Ltd](arka-mobility-pvt-ltd.md).
- Group net sales FY 2025-26: Rs 1470.0 lakh = 40.38% of Revenue. Use the group figure, not this entity's figure, for the bank's customer concentration covenant.
- Its ERP codes bill to the same company, so they are the same customer (decision 1).
- Active customer (decided: at least one order in the last 12 months, that is on or after 1 December 2025, by ERP last order date): **yes**. The CRM status field is not maintained and is not to be relied on (decision 4).

## ERP customer codes

| Code | ERP name | GSTIN | City | Net sales FY 2025-26 (Rs lakh) | Last order date |
|---|---|---|---|---|---|
| C-101 | VML PUNE PLANT | 27AAACV1101K1Z5 | Pune | 620.0 | 2026-11-18 |
| C-102 | VML CHENNAI | 33AAACV1101K1Z2 | Chennai | 410.0 | 2026-11-11 |

Sources: `sources/04_erp_customer_master.csv`, `sources/06_erp_sales_fy2025-26.csv`.

Net sales FY 2025-26 for this billing entity, all codes: **Rs 1030.0 lakh**, which is 28.30% of the ERP total of Rs 3640.0 lakh. See [customer concentration](../metrics/customer-concentration.md).

## Open sales orders

| SO | Code | Product | Qty | Net unit price (Rs) | Net value (Rs) | Promised date | Status |
|---|---|---|---|---|---|---|---|
| SO-2242 | C-102 | [EP-660](../products/ep-660.md) | 150 | 2750 | 412,500 | 2026-12-04 | Open |
| SO-2201 | C-101 | [BD-110](../products/bd-110.md) | 1500 | 1200 | 1,800,000 | 2026-12-05 | Open |
| SO-2246 | C-102 | [EP-660](../products/ep-660.md) | 300 | 2750 | 825,000 | 2026-12-05 | Open |
| SO-2281 | C-102 | [WH-550](../products/wh-550.md) | 150 | 3100 | 465,000 | 2026-12-06 | Open |
| SO-2205 | C-102 | [BC-220](../products/bc-220.md) | 600 | 2400 | 1,440,000 | 2026-12-10 | Open |
| SO-2215 | C-101 | [AS-440](../products/as-440.md) | 700 | 1850 | 1,295,000 | 2026-12-15 | Open |
| SO-2247 | C-102 | [BC-220](../products/bc-220.md) | 100 | 2400 | 240,000 | 2026-12-20 | Open |
| SO-2226 | C-102 | [CP-330](../products/cp-330.md) | 1200 | 950 | 1,140,000 | 2026-12-23 | Open |
| SO-2299 | C-101 | [BD-110](../products/bd-110.md) | 200 | 1200 | 240,000 | 2027-01-01 | Open |
| SO-2304 | C-101 | [EP-660](../products/ep-660.md) | 400 | 2750 | 1,100,000 | 2027-01-12 | Open |
| SO-2293 | C-101 | [EP-660](../products/ep-660.md) | 200 | 2750 | 550,000 | 2027-01-12 | Open |
| SO-2231 | C-101 | [WH-550](../products/wh-550.md) | 250 | 3100 | 775,000 | 2027-01-12 | Open |

12 open orders, net value Rs 10,282,500 (source: `sources/07_erp_open_sales_orders.csv`).

## Receivables

10 invoices in the ledger, 5 open, 5 paid. Amounts include GST. Terms on every invoice: 45 days (source: `sources/08_receivables_ledger.csv`).

| Invoice | Invoice date | Amount incl. GST (Rs lakh) | Age in days at 1 Dec 2026 | Past 45-day terms | More than 90 days old |
|---|---|---|---|---|---|
| INV-801 | 2026-08-10 | 62.0 | 113 | yes | yes |
| INV-805 | 2026-09-20 | 48.0 | 72 | yes | no |
| INV-874 | 2026-09-25 | 12.5 | 67 | yes | no |
| INV-845 | 2026-10-08 | 4.7 | 54 | yes | no |
| INV-812 | 2026-10-25 | 71.0 | 37 | no | no |

Open total Rs 198.2 lakh; past 45-day terms Rs 127.2 lakh; more than 90 days from invoice date Rs 62.0 lakh. The two meanings of "overdue" are explained in [overdue receivables](../metrics/overdue-receivables.md).

## Mailbox mentions (routine mail, September to November 2026)

- 2026-09-05, "Delivery reminder for SO-2124" (names VML CHENNAI): Vml Chennai called about SO-2124. Please confirm the dispatch date by end of day.
- 2026-09-29, "Visit by Vml Pune Plant" (names VML PUNE PLANT): Vml Pune Plant's buyer will visit the plant next Tuesday. Please keep the shop floor audit-ready.
- 2026-09-30, "Payment advice" (names VML CHENNAI): Vml Chennai has remitted against last month's invoices. Finance to reconcile by Friday.
- 2026-11-06, "Sample approval" (names VML PUNE PLANT): Samples of AS-440 sent to Vml Pune Plant have been approved. Awaiting the schedule.
- 2026-11-20, "Payment advice" (names VML CHENNAI): Vml Chennai has remitted against last month's invoices. Finance to reconcile by Friday.

Source: `sources/17_emails.md`. Routine mail names the ERP short name, not the billing entity. See [mailbox](../systems/mailbox.md) for how reliable it is.

## Notes and conflicts

- **Decided by the owners:** Meruva is wholly owned by Vayuna, and Arka Mobility is a joint venture that Vayuna controls (60%). The doubt recorded below about Meruva is superseded. Still not known: whether "Vayuna Motors Ltd" (CRM) and "Vayuna Mobility Holdings Ltd" (ERP) are one legal company, and which Vayuna company holds the shares.
- The CRM calls this customer "Vayuna Motors Ltd" and the management deck calls it "Vayuna Motors"; the ERP invoices "Vayuna Mobility Holdings Ltd". Whether these are the same legal company is not stated in any source. See [conflicts](../conflicts.md).
- A sales email of 14 October 2026 says Meruva is "Vayuna's EV arm (wholly owned since 2024)". If true, [Meruva EV Pvt Ltd](meruva-ev-pvt-ltd.md) is an affiliate for the bank covenant. Not confirmed by any ownership document. See [Meruva credit limit request](../events/meruva-credit-limit-request.md).
- The Board minutes of 22 October 2026 call Vayuna "the anchor relationship" (source: `sources/18_board_minutes_oct2026.md`).
