# Customer: Sahya Bus Corporation Ltd

Page type: customer (one page per billing entity, the legal company that is invoiced). Figures as at 1 December 2026.

## Identity

- Billing entity (name on invoices): **Sahya Bus Corporation Ltd** (source: `sources/04_erp_customer_master.csv`, `sources/08_receivables_ledger.csv`)
- CRM account: **Sahya Bus Corporation**, status Active, account manager S. Mehta, key account: No, CRM note: "Spares ordered by a separate division" (source: `sources/05_crm_accounts.csv`)
- The ERP and the CRM share no common key. This CRM account was matched to this billing entity by comparing names; see [conflicts](../conflicts.md).

## Customer group (decided by the owners, 1 December 2026)

- This billing entity is part of the **[Sahya group](../customer-groups/sahya-group.md)**, which counts as **one customer**. Decision: "Solaris Bus Body was bought by Sahya Bus Corporation in June 2026." (source: `owner_decisions.md`, decision 1).
- Other members: [Solaris Bus Body Pvt Ltd](solaris-bus-body-pvt-ltd.md).
- Group net sales FY 2025-26: Rs 400.0 lakh = 10.99% of Revenue. Use the group figure, not this entity's figure, for the bank's customer concentration covenant.
- Its ERP codes bill to the same company, so they are the same customer (decision 1).
- Active customer (decided: at least one order in the last 12 months, that is on or after 1 December 2025, by ERP last order date): **yes**. The CRM status field is not maintained and is not to be relied on (decision 4).

## ERP customer codes

| Code | ERP name | GSTIN | City | Net sales FY 2025-26 (Rs lakh) | Last order date |
|---|---|---|---|---|---|
| C-104 | SAHYA BUS CORP | 29AAECS3304M1Z1 | Bengaluru | 290.0 | 2026-11-06 |
| C-108 | SAHYA BUSES - SPARES DIV | 29AAECS3304M1Z1 | Bengaluru | 60.0 | 2026-10-29 |

Sources: `sources/04_erp_customer_master.csv`, `sources/06_erp_sales_fy2025-26.csv`.

Net sales FY 2025-26 for this billing entity, all codes: **Rs 350.0 lakh**, which is 9.62% of the ERP total of Rs 3640.0 lakh. See [customer concentration](../metrics/customer-concentration.md).

## Open sales orders

| SO | Code | Product | Qty | Net unit price (Rs) | Net value (Rs) | Promised date | Status |
|---|---|---|---|---|---|---|---|
| SO-2204 | C-104 | [WH-550](../products/wh-550.md) | 300 | 3100 | 930,000 | 2026-12-09 | Open |
| SO-2302 | C-108 | [BD-110](../products/bd-110.md) | 400 | 1200 | 480,000 | 2026-12-14 | Open |
| SO-2216 | C-108 | [WH-550](../products/wh-550.md) | 120 | 3100 | 372,000 | 2026-12-16 | Open |
| SO-2288 | C-104 | [BD-110](../products/bd-110.md) | 400 | 1200 | 480,000 | 2026-12-31 | Open |
| SO-2274 | C-108 | [BC-220](../products/bc-220.md) | 50 | 2400 | 120,000 | 2027-01-02 | Open |
| SO-2228 | C-104 | [BD-110](../products/bd-110.md) | 500 | 1200 | 600,000 | 2027-01-06 | Open |
| SO-2245 | C-104 | [EP-660](../products/ep-660.md) | 150 | 2750 | 412,500 | 2027-01-11 | Open |
| SO-2295 | C-108 | [CP-330](../products/cp-330.md) | 250 | 950 | 237,500 | 2027-01-11 | Open |
| SO-2280 | C-104 | [WH-550](../products/wh-550.md) | 400 | 3100 | 1,240,000 | 2027-01-11 | Open |
| SO-2290 | C-104 | [BC-220](../products/bc-220.md) | 250 | 2400 | 600,000 | 2027-01-18 | Open |

10 open orders, net value Rs 5,472,000 (source: `sources/07_erp_open_sales_orders.csv`).

## Receivables

8 invoices in the ledger, 3 open, 5 paid. Amounts include GST. Terms on every invoice: 45 days (source: `sources/08_receivables_ledger.csv`).

| Invoice | Invoice date | Amount incl. GST (Rs lakh) | Age in days at 1 Dec 2026 | Past 45-day terms | More than 90 days old |
|---|---|---|---|---|---|
| INV-822 | 2026-07-10 | 11.0 | 144 | yes | yes |
| INV-809 | 2026-10-08 | 23.6 | 54 | yes | no |
| INV-854 | 2026-11-25 | 8.4 | 6 | no | no |

Open total Rs 43.0 lakh; past 45-day terms Rs 34.6 lakh; more than 90 days from invoice date Rs 11.0 lakh. The two meanings of "overdue" are explained in [overdue receivables](../metrics/overdue-receivables.md).

## Mailbox mentions (routine mail, September to November 2026)

- 2026-09-12, "Visit by Sahya Bus Corp" (names SAHYA BUS CORP): Sahya Bus Corp's buyer will visit the plant next Tuesday. Please keep the shop floor audit-ready.
- 2026-09-16, "Payment advice" (names SAHYA BUSES - SPARES DIV): Sahya Buses - Spares Div has remitted against last month's invoices. Finance to reconcile by Friday.
- 2026-10-04, "Visit by Sahya Buses - Spares Div" (names SAHYA BUSES - SPARES DIV): Sahya Buses - Spares Div's buyer will visit the plant next Tuesday. Please keep the shop floor audit-ready.
- 2026-10-04, "Sample approval" (names SAHYA BUS CORP): Samples of BD-110 sent to Sahya Bus Corp have been approved. Awaiting the schedule.
- 2026-10-13, "Visit by Sahya Bus Corp" (names SAHYA BUS CORP): Sahya Bus Corp's buyer will visit the plant next Tuesday. Please keep the shop floor audit-ready.
- 2026-11-09, "Delivery reminder for SO-2162" (names SAHYA BUSES - SPARES DIV): Sahya Buses - Spares Div called about SO-2162. Please confirm the dispatch date by end of day.
- 2026-11-23, "Debit note" (names SAHYA BUSES - SPARES DIV): Sahya Buses - Spares Div has raised a debit note for short supply of 12 pieces. Dispatch to check the weighbridge slip.

Source: `sources/17_emails.md`. Routine mail names the ERP short name, not the billing entity. See [mailbox](../systems/mailbox.md) for how reliable it is.

## Notes and conflicts

- **Decided by the owners:** "Solaris Bus Body was bought by Sahya Bus Corporation in June 2026." Solaris is in the Sahya group. The purchase was after the end of FY 2025-26; whether Solaris's FY 2025-26 sales count with Sahya's for the bank test is not known (it does not change the result: the group is far below 40%).
- Two ERP codes (C-104 and C-108) carry the same GSTIN and the same billing entity. The Board minutes of 22 October 2026 say the spares orders "now come through its separate spares division but are invoiced to the same company" (source: `sources/18_board_minutes_oct2026.md`).
