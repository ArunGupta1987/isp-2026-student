# System: Warehouse stock count

Page type: system / source. File: `sources/10_warehouse_stock_count.csv`.

> **Decided by the owners (1 December 2026):** "The ERP inventory report is the authority. The stores count sheet is a monthly check and is usually out of date." Do not use the count for available stock. The count figures below are superseded and kept for the record. (source: `owner_decisions.md`, decision 5)

A physical count by Stores of the six finished products on 9 November 2026. Routine emails say "Monthly stock count is on the 9th. Stores to freeze movements from 6 am to 11 am" (source: `sources/17_emails.md`). Components are not in the count file.

| Product | Counted 9 Nov 2026 | ERP on hand 1 Dec 2026 | Count minus ERP |
|---|---|---|---|
| BD-110 | 2,710 | 2,600 | +110 |
| BC-220 | 1,280 | 1,300 | -20 |
| CP-330 | 3,390 | 3,400 | -10 |
| AS-440 | 1,550 | 1,400 | +150 |
| WH-550 | 735 | 700 | +35 |
| EP-660 | 760 | 750 | +10 |

The two dates are 22 days apart and receipts and dispatches in between are not in the sources, so the differences may be ordinary movement or may be errors. Which record is the authority is an [open question](../open-questions.md). See [stock available](../metrics/stock-available.md).
