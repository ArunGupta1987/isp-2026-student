# Event: ZX-9 sensor chip delay (PO-5512) and the AS-440 line stoppage

Page type: current event. Status at 1 December 2026: open. This page applies the owners' decisions of 1 December 2026 (`owner_decisions.md`).

## Facts

- [ZX-9 Sensor chip](../components/zx-9.md) is used only in [AS-440 ABS sensor](../products/as-440.md), 1 per unit (source: `sources/11_bill_of_materials.csv`).
- ERP stock of ZX-9: 0. "AS-440 (ABS sensor): line is stopped. No ZX-9 chips on hand." (sources: `sources/09_erp_inventory.csv`, `sources/19_production_notes.md`)
- The only open order for the chip is PO-5512: 6,000 pcs from [Zenith Electronics (import)](../suppliers/zenith-electronics-import.md) at Rs 510 (source: `sources/13_purchase_orders_open.csv`).
- "Once chips are received, assembly and test take 7 days before finished sensors can be shipped." (source: `sources/19_production_notes.md`)

## When will the chips arrive? 29 December 2026 (decided rule)

**Decided by the owners:** "A supplier's latest written notice of a new delivery date overrides the due date on the purchase order until the ERP is updated." (decision 8)

| Date | Source | Status |
|---|---|---|
| **29 December 2026** | Zenith email, 28 November 2026: "This replaces our note of 12 November... All 6,000 pieces will arrive together." | **In force** |
| 22 December 2026 | Zenith email, 12 November 2026 | Superseded by Zenith's later email |
| 8 December 2026 | ERP purchase order due date | Superseded by decision 8 until the ERP is updated |

First new AS-440 can ship: 29 December 2026 + 7 days = **5 January 2027** (calendar days; whether the 7 days are working days is not known).

## Allocation of the stock that exists (decided rule)

**Decided by the owners:** available to promise = on hand minus reserved minus quality hold = 1,400 - 500 - 300 = **600** (decision 5). Scarce stock goes "strictly in order of promised date. Part shipments are allowed." (decision 6)

| SO | Customer code | Customer (group) | Qty | Promised | From stock now | Waits for new production | Earliest ship of the rest | Days late | Net value late (Rs) |
|---|---|---|---|---|---|---|---|---|---|
| SO-2207 | C-105 | Coastline Fleet Services | 500 | 2026-12-04 | 500 (already reserved, picked and packed) | 0 | on time | 0 | 0 |
| SO-2211 | C-107 | Vayuna group (Meruva EV) | 800 | 2026-12-10 | **600** (part shipment) | 200 | 2027-01-05 | 26 | 3,70,000 |
| SO-2215 | C-101 | Vayuna group (VML Pune) | 700 | 2026-12-15 | 0 | 700 | 2027-01-05 | 21 | 12,95,000 |
| SO-2222 | C-106 | Orbit Two-Wheelers | 400 | 2026-12-19 | 0 | 400 | 2027-01-05 | 17 | 7,40,000 |
| SO-2230 | C-103 | Indrel Tractors | 300 | 2027-01-09 | 0 | 300 | 2027-01-05 | 0 (4 days to spare) | 0 |

- **Late: 1,300 units on three orders, net value Rs 24,05,000** (unit price Rs 1,850, net of GST). Two of the three late orders, 900 units and Rs 16,65,000, belong to the Vayuna group.
- Chips needed for everything not covered by stock: 200 + 700 + 400 + 300 = **1,600**. PO-5512 brings 6,000.
- If QA releases the 300 units on hold (lot 44-B), they go next in promised-date order: SO-2211's last 200, then 100 of SO-2215. Late units would fall to 1,000. When QA will decide is not known.
- Source for orders: `sources/07_erp_open_sales_orders.csv`. Customer groups: [customer groups](../customer-groups/index.md).

## Superseded reading (kept for the record)

Before the decisions this page listed the 600 free units as unallocated and the three December orders as wholly at risk (Rs 35,15,000). The management deck's "stock position is healthy at 1,550 units" is superseded.

## Permitted responses

| Response | Who may do it | Rule |
|---|---|---|
| Part-ship 600 to SO-2211 now | Not stated who releases a shipment | Allocation rule, decision 6 |
| Change the promised dates of SO-2211 (balance), SO-2215, SO-2222 | The account manager: R. Kulkarni for C-107 and C-101; A. Thomas for C-106 | [Delegation of authority](../policies/delegation-of-authority.md). Production must confirm the date first |
| Tell the customers | Account manager, by phone first; Head of Sales informed before the call for a key account (CRM flag: Vayuna Motors Ltd and Meruva EV are key accounts; Orbit is not); written confirmation within one working day | [Customer communication SOP](../policies/customer-communication-sop.md) |
| Buy LS-9 chips from Lumen Semicon | 1,000 pcs (the minimum) = Rs 6,22,200 and 1,600 pcs = Rs 9,95,520, both before GST: CFO approval | [Lumen LS-9 quote](lumen-ls9-quote.md). Delivery date not known, so the benefit is not known |
| Cancel an order or agree a price change | Head of Sales | [Delegation of authority](../policies/delegation-of-authority.md) |
| What an AI assistant may do | Prepare the analysis, a draft purchase order, draft emails; state the records used. It may not release a PO, pay, or send anything to a customer, supplier or the bank | [AI use policy](../policies/ai-use-policy.md) |

## Not known

Penalty clauses for late delivery; whether customers accept part shipments in practice or accept LS-9; Lumen's delivery date; whether Zenith can part-ship or air-freight; how many sensors can be built in the 7 days; whether 5 January 2027 has been confirmed by production (it is computed here, not confirmed); what has been done so far.
