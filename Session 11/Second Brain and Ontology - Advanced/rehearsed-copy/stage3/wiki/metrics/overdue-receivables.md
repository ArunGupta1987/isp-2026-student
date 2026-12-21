# Metric: Overdue receivables

Page type: metric.

**Decided by the owners (1 December 2026):** "Overdue has two meanings. For collections: past the due date. For the bank: more than 90 days from the invoice date. Use the bank's meaning for anything about covenants." (source: `owner_decisions.md`, decision 7)

Always say which meaning is being used.

| Meaning | Rule | Use it for | At 1 December 2026 |
|---|---|---|---|
| **Overdue (bank)** | Unpaid and more than 90 days from the invoice date | Anything about covenants | 11 invoices, Rs 179.0 lakh, **24.15%** of unpaid |
| **Overdue (collections)** | Unpaid and past the due date. Due date = invoice date + 45 days (every invoice carries "45 days" terms) | Chasing payment | 30 invoices, Rs 463.7 lakh, 62.55% of unpaid |
| Superseded: 2023 bank rule | Older than 180 days | Nothing; kept for the record | none |

Total unpaid at 1 December 2026: 45 invoices, Rs 741.3 lakh including GST (source: `sources/08_receivables_ledger.csv`).

By customer (group), bank meaning: Vayuna group Rs 113.8 lakh; Zephyr Rs 17.2 lakh; Coastline Rs 18.9 lakh; Sahya group Rs 11.0 lakh; Indrel Rs 10.9 lakh; Dhruva Rs 4.7 lakh; Kestrel group Rs 2.5 lakh. Total Rs 179.0 lakh.

Still not known:
- Whether the 45 days run from invoice date or from delivery (this page assumes invoice date, the only date in the ledger).
- Whether the ledger is up to date; routine emails report remittances not yet reconciled.
- The audited trade receivables at 31 March 2026 were Rs 512.0 lakh; the ledger at 1 December is a different date and not comparable.

The bank test is in [covenant: overdue receivables](../covenants/overdue-receivables.md).
