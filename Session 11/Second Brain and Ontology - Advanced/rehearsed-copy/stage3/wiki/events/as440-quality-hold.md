# Event: AS-440 stock position and quality hold (lot 44-B)

Page type: current event. Status at 1 December 2026: open.

> **Decided by the owners (1 December 2026):** the ERP inventory report is the authority and available to promise = on hand minus reserved minus quality hold. **AS-440 available to promise is 600** (900 if QA releases lot 44-B). The figures 1,550 (stores count, management deck) and 1,400 (on hand before deductions) in the table below are superseded as measures of what can be promised. Stock is allocated strictly by promised date, with part shipments allowed: see [ZX-9 chip delay](zx9-chip-delay.md). (source: `owner_decisions.md`, decisions 5 and 6)

## Facts

- Stores to Planning, 30 November 2026: "300 pcs of AS-440 from lot 44-B are on quality hold (connector fit). Not to be shipped until QA clears. 500 pcs are picked and packed for Coastline (SO-2207)." (source: `sources/17_emails.md`)
- ERP inventory, 1 December 2026: AS-440 on hand 1,400, reserved 500, quality hold 300 (source: `sources/09_erp_inventory.csv`). The ERP agrees with the email.
- SO-2207 (C-105 Coastline, 500 units, promised 4 December 2026) is the only sales order with status "Allocated" (source: `sources/07_erp_open_sales_orders.csv`).
- Warehouse count on 9 November 2026: 1,550 (source: `sources/10_warehouse_stock_count.csv`).

## Conflict: how much AS-440 is there?

| Figure | Meaning | Source |
|---|---|---|
| 1,550 | Physical count, 9 November. Quoted by the management deck as a "healthy" stock position | `sources/10_warehouse_stock_count.csv`, `sources/03_management_deck_notes.md` |
| 1,400 | ERP on hand, 1 December | `sources/09_erp_inventory.csv` |
| 600 | 1,400 less 500 reserved less 300 on hold, if both are inside on hand | computed |
| 900 | As above, if QA releases the 300 | computed |

When QA will clear or reject lot 44-B is not known. No production is possible until chips arrive: see [ZX-9 chip delay](zx9-chip-delay.md). The line is stopped, so stock cannot be topped up before 5 January 2027 at the earliest on present information.

See also [stock available](../metrics/stock-available.md), [AS-440](../products/as-440.md).
