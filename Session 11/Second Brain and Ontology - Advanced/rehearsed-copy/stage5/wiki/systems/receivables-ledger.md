# System: Receivables ledger

Page type: system / source. File: `sources/08_receivables_ledger.csv` (100 invoices dated 1 June 2026 to 28 November 2026; extract date not stated).

> **Decided by the owners (1 December 2026):** "overdue" for collections means past the due date; for the bank it means more than 90 days from the invoice date (source: `owner_decisions.md`, decision 7). The owners did not say whether the ledger is up to date; that is still not known.

Columns: invoice number, billing entity, invoice date, amount including GST (Rs lakh), status (Open or Paid), terms.

Things to know:
- Keyed by billing entity (legal name), not by customer code. An invoice cannot be traced to a plant, a sales order or a product from this file.
- Amounts include GST. Sales and orders elsewhere are net of GST.
- 45 invoices are Open (Rs 741.3 lakh), 55 are Paid. No payment date and no part-payment amount is recorded.
- Terms are "45 days" on every invoice.
- The mailbox holds 21 routine "Payment advice" emails saying a customer "has remitted against last month's invoices. Finance to reconcile by Friday." They give no invoice numbers or amounts. The ledger may therefore lag cash actually received; by how much is not known.
- 10 routine "Debit note" emails say a customer raised a debit note "for short supply of 12 pieces". No debit note appears in the ledger.
- Nimbus Agri Machines has no invoices in the ledger.

See [overdue receivables](../metrics/overdue-receivables.md) and [covenant: overdue receivables](../covenants/overdue-receivables.md).
