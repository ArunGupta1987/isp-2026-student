# Metric: Stock available (available to promise)

Page type: metric.

**Decided by the owners (1 December 2026):** "The ERP inventory report is the authority. The stores count sheet is a monthly check and is usually out of date. Available to promise = on hand, minus reserved, minus quality hold." Scarce stock is allocated "strictly in order of promised date. Part shipments are allowed." (source: `owner_decisions.md`, decisions 5 and 6)

| Product | ERP on hand | Reserved | Quality hold | **Available to promise** | Open sales order qty | Open qty not covered by available stock |
|---|---|---|---|---|---|---|
| BD-110 | 2,600 | 0 | 100 | **2,500** | 6,560 | 4,060 |
| BC-220 | 1,300 | 0 | 0 | **1,300** | 3,750 | 2,450 |
| CP-330 | 3,400 | 0 | 150 | **3,250** | 6,590 | 3,340 |
| AS-440 | 1,400 | 500 | 300 | **600** | 2,700 (of which 500 is SO-2207, already reserved) | 1,600 |
| WH-550 | 700 | 0 | 0 | **700** | 2,860 | 2,160 |
| EP-660 | 750 | 0 | 40 | **710** | 3,850 | 3,140 |

Source: `sources/09_erp_inventory.csv` as of 1 December 2026; `sources/07_erp_open_sales_orders.csv`.

- For AS-440 the 500 reserved units are the ones picked and packed for SO-2207, so the unreserved orders total 2,200 against 600 available: 1,600 short.
- For the other five products the uncovered quantity must come from production. Those lines are running (BC-220 and WH-550 "running normally"; nothing is said about BD-110, CP-330, EP-660). Production rates are not known, so it is not known which of those orders will be late.

## Superseded (kept for the record)

| Product | Stores count, 9 Nov 2026 | Note |
|---|---|---|
| BD-110 | 2,710 | Not the authority |
| BC-220 | 1,280 | Not the authority |
| CP-330 | 3,390 | Not the authority |
| AS-440 | 1,550 | The management deck's "healthy at 1,550 units" is superseded: 600 are available to promise |
| WH-550 | 735 | Not the authority |
| EP-660 | 760 | Not the authority |

Source: `sources/10_warehouse_stock_count.csv`, `sources/03_management_deck_notes.md`.

Still not known: stock of six components with no row in the ERP inventory file (SK-07, FL-03, WL-05, BR-08, AL-60, BU-02); production plans and capacities; how ties are broken when two orders have the same promised date.
