# Metric: Number of customers / active customers

Page type: metric.

**Decided by the owners (1 December 2026):** "Active customer means at least one order in the last 12 months. The CRM status field is not maintained." A customer is a customer group (source: `owner_decisions.md`, decisions 1 and 4).

**Answer at 1 December 2026: 14 customers, of which 12 are active.**

- "Order in the last 12 months" is read from the ERP `last_order_date` (source: `sources/06_erp_sales_fy2025-26.csv`): on or after 1 December 2025.
- Not active: Nimbus Agri Machines (last order 11 February 2025) and Halcyon Gensets (last order 30 September 2025). Every other customer has a last order date between 19 August and 25 November 2026.
- At lower levels: 21 of 23 ERP codes and 16 of 18 billing entities have an order in the last 12 months.

## Superseded counts (kept for the record)

| Way of counting | Count | Why superseded |
|---|---|---|
| Management deck: "nineteen active accounts across five segments" | 19 | Not the decided definition. Which accounts were meant, and the five segments, are not known |
| CRM accounts with status Active | 17 | The CRM status field is not maintained (Nimbus shown Active; Varda shown Prospect) |
| ERP customer codes | 23 | Codes that bill to the same company are the same customer |
| Billing entities | 18 | Companies under common ownership count as one customer |
| ERP codes with net sales above zero in FY 2025-26 | 22 | Not the decided definition |
| ERP codes with an open sales order | 19 | Not the decided definition |

Still not known: why Halcyon has invoices dated July and September 2026 with a last order date of 30 September 2025; why routine emails mention Nimbus. If either reflects a real order in the last 12 months, the active count would change; the ERP last order date is what the record shows.
