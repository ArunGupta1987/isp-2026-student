# Customer: Nimbus Agri Machines Pvt Ltd

Page type: customer (one page per billing entity, the legal company that is invoiced). Figures as at 1 December 2026.

## Identity

- Billing entity (name on invoices): **Nimbus Agri Machines Pvt Ltd** (source: `sources/04_erp_customer_master.csv`, `sources/08_receivables_ledger.csv`)
- CRM account: **Nimbus Agri Machines**, status Active, account manager S. Mehta, key account: No, CRM note: "Annual buyer" (source: `sources/05_crm_accounts.csv`)
- The ERP and the CRM share no common key. This CRM account was matched to this billing entity by comparing names; see [conflicts](../conflicts.md).

## Customer group (decided by the owners, 1 December 2026)

- This billing entity is not in any group named by the owners, so it is a customer on its own (a group of one). See [customer groups](../customer-groups/index.md). (source: `owner_decisions.md`, decision 1)
- Active customer (decided: at least one order in the last 12 months, that is on or after 1 December 2025, by ERP last order date): **no**. The CRM status field is not maintained and is not to be relied on (decision 4).

## ERP customer codes

| Code | ERP name | GSTIN | City | Net sales FY 2025-26 (Rs lakh) | Last order date |
|---|---|---|---|---|---|
| C-109 | NIMBUS AGRI MACHINES | 23AAJCN7708R1Z4 | Indore | 0.0 | 2025-02-11 |

Sources: `sources/04_erp_customer_master.csv`, `sources/06_erp_sales_fy2025-26.csv`.

Net sales FY 2025-26 for this billing entity, all codes: **Rs 0.0 lakh**, which is 0.00% of the ERP total of Rs 3640.0 lakh. See [customer concentration](../metrics/customer-concentration.md).

## Open sales orders

None in `sources/07_erp_open_sales_orders.csv`.

## Receivables

No invoices for this entity in `sources/08_receivables_ledger.csv`.

## Mailbox mentions (routine mail, September to November 2026)

- 2026-09-09, "Payment advice" (names NIMBUS AGRI MACHINES): Nimbus Agri Machines has remitted against last month's invoices. Finance to reconcile by Friday.
- 2026-09-17, "Sample approval" (names NIMBUS AGRI MACHINES): Samples of BC-220 sent to Nimbus Agri Machines have been approved. Awaiting the schedule.
- 2026-10-03, "Visit by Nimbus Agri Machines" (names NIMBUS AGRI MACHINES): Nimbus Agri Machines's buyer will visit the plant next Tuesday. Please keep the shop floor audit-ready.
- 2026-11-13, "Delivery reminder for SO-2147" (names NIMBUS AGRI MACHINES): Nimbus Agri Machines called about SO-2147. Please confirm the dispatch date by end of day.
- 2026-11-16, "Delivery reminder for SO-2140" (names NIMBUS AGRI MACHINES): Nimbus Agri Machines called about SO-2140. Please confirm the dispatch date by end of day.
- 2026-11-23, "Sample approval" (names NIMBUS AGRI MACHINES): Samples of BC-220 sent to Nimbus Agri Machines have been approved. Awaiting the schedule.

Source: `sources/17_emails.md`. Routine mail names the ERP short name, not the billing entity. See [mailbox](../systems/mailbox.md) for how reliable it is.

## Notes and conflicts

- **Decided by the owners:** an active customer has at least one order in the last 12 months, and the CRM status field is not maintained. On the ERP record (last order 11 February 2025) Nimbus is **not active**. The CRM "Active" status is superseded. The routine emails naming Nimbus remain unexplained.
- Conflict: the ERP shows zero net sales in FY 2025-26, a last order date of 11 February 2025, no open orders and no invoices. The CRM shows the account as Active with the note "Annual buyer". Routine mail in September to November 2026 mentions a remittance, sample approvals, a plant visit and delivery reminders for Nimbus. See [conflicts](../conflicts.md) and [active customers](../metrics/active-customers.md).
