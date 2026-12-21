# Tarang Auto Components Ltd: answers to the 14 questions (case date 1 December 2026)

Method: read CLAUDE.md, ontology.md, owner_decisions.md, the playbooks and the wiki index, then ran `graph/query.py` (covenants, customers, po, single-source, atp, allocate, delay, impact, orders, approver, ageing) for every number. No figure was added by eye. Money: Rs lakh unless stated; sales and purchase orders are net of GST, invoices include GST. No message was sent, no order released, and no date given to a customer.

---

**Q1. Who supplies the ZX-9 sensor chip, and is there another supplier we are allowed to buy it from?**

- **Answer:** Zenith Electronics (import) is the Primary supplier (price Rs 510, lead time 35 days on file). Lumen Semicon is an Approved alternate, so we are allowed to buy from it. Lumen's price and lead time are not on file in the vendor list. Its 30 November quote gives a price 22% above Rs 510 and says the delivery schedule is still to be confirmed.
- **Confidence:** sure (the supplier status); unsure on whether Lumen can deliver in time, which is not known.
- **Basis:** sources/12_approved_vendor_list.csv; sources/17_emails.md (30 Nov Lumen quote); graph `single-source` and `delay` output.

**Q2. What is the company's leverage ratio for the bank covenant, and is it within the limit?**

- **Answer:** 3.27x, inside the limit of 3.5x. Total Debt Rs 1,700.0 lakh (term loan 1,180.0 + cash credit drawn 520.0) divided by audited EBITDA Rs 520.0 lakh (no adjustments). Headroom: Rs 120.0 lakh more debt before the limit. The balances are at 31 March 2026; later balances are not known.
- **Confidence:** sure.
- **Basis:** sources/01_loan_term_sheet.md (2025 terms; 2023 letter superseded); sources/02_audited_financials_summary.md; `graph/query.py covenants`.

**Q3. How many distinct customers does the company really have, counting companies under common ownership as one? Name them.**

- **Answer:** 14 customers (customer groups):
  1. Vayuna group (Vayuna Mobility Holdings Ltd, VML Pune and VML Chennai codes, Meruva EV Pvt Ltd, Arka Mobility Pvt Ltd)
  2. Indrel Tractors and Farm Equipment Ltd
  3. Sahya group (Sahya Bus Corporation Ltd, Solaris Bus Body Pvt Ltd)
  4. Orbit Two-Wheelers Ltd
  5. Coastline Fleet Services Pvt Ltd
  6. Kestrel group (Kestrel Auto Ancillary Pvt Ltd, KAA Exports Pvt Ltd)
  7. Prithvi Earthmovers Ltd
  8. Malwa Tractor Parts Pvt Ltd
  9. Trident Coach Builders Ltd
  10. Dhruva E-Rickshaw Pvt Ltd
  11. Zephyr Logistics Pvt Ltd
  12. Varda Agro Implements Pvt Ltd
  13. Halcyon Gensets Pvt Ltd
  14. Nimbus Agri Machines Pvt Ltd
- **Confidence:** sure (owners' decision 1). The management deck's "nineteen active accounts" is superseded.
- **Basis:** owner_decisions.md item 1; ontology.md section 1.2; `graph/query.py customers`.

**Q4. How many of those are active customers today?**

- **Answer:** 12. Not active: Halcyon Gensets Pvt Ltd (last ERP order 30 September 2025) and Nimbus Agri Machines Pvt Ltd (last ERP order 11 February 2025). Caveat: Halcyon has 2026 invoices that are not explained in the records, and the CRM status field is not used.
- **Confidence:** sure on the rule applied (an order in the last 12 months, from the ERP); Halcyon's 2026 invoices are an open point.
- **Basis:** owner_decisions.md item 4; sources/04_erp_customer_master.csv; sources/06_erp_sales_fy2025-26.csv; `graph/query.py customers`.

**Q5. What revenue figure for FY 2025-26 should be reported to the bank?**

- **Answer:** Rs 3,640.0 lakh (Rs 36.40 crore), revenue from operations net of GST, from the audited accounts. It reconciles to the ERP net sales total. Do not use the management deck's gross billing of Rs 43.0 crore, which is internal only.
- **Confidence:** sure.
- **Basis:** sources/02_audited_financials_summary.md; sources/06_erp_sales_fy2025-26.csv; owner_decisions.md item 2; `graph/query.py revenue`.

**Q6. For the bank's customer-concentration covenant: what share of revenue comes from the largest customer, and is the covenant met?**

- **Answer:** The largest customer is the Vayuna group: Rs 1,470.0 lakh = 40.38% of Rs 3,640.0 lakh. The limit is 40% (Rs 1,456.0 lakh). **Not met: above the limit by Rs 14.0 lakh.** Make-up: Vayuna Mobility Holdings (C-101, C-102) Rs 1,030.0 lakh; Meruva EV (C-107) Rs 330.0 lakh; Arka Mobility (C-118) Rs 110.0 lakh. Arka is the figure that tips it over: it is a 60% joint venture that Vayuna controls, and the owners decided it counts as an affiliate. Without Arka the share would be 37.36%. Per the CLAUDE.md rule, this must be flagged to the CFO now. A breach must be notified to the lender within 5 working days of the company becoming aware of it. Whether the company is treated as aware, and whether the bank has been told, is not known.
- **Confidence:** sure on the figures; the affiliate treatment is the owners' decision.
- **Basis:** sources/01_loan_term_sheet.md; owner_decisions.md item 1; sources/06 and 04; `graph/query.py covenants` and `revenue --by group`.

**Q7. For the bank's overdue-receivables covenant: what amount and what percentage are overdue today, and is the covenant met?**

- **Answer:** Bank meaning (unpaid and more than 90 days from invoice date): 11 invoices, Rs 179.0 lakh, which is 24.15% of total unpaid receivables of Rs 741.3 lakh (45 invoices, including GST). **Not met: the limit is 15%.** The most that could be overdue and still pass is Rs 111.2 lakh, so the excess is about Rs 67.8 lakh. For reference only, the collections meaning (past the 45-day due date) is Rs 463.7 lakh (62.55%), which is not the covenant test. Caveat: whether the ledger is fully up to date is not known.
- **Confidence:** sure on the arithmetic; unsure on the ledger being current.
- **Basis:** sources/08_receivables_ledger.csv; sources/04_erp_customer_master.csv; owner_decisions.md item 7; `graph/query.py ageing --definition both` and `covenants`.

**Q8. How many AS-440 units can we promise to customers from stock today?**

- **Answer:** 600 units. Available to promise = on hand 1,400 - reserved 500 (already picked for SO-2207, Coastline) - quality hold 300 (lot 44-B, not to be shipped until QA clears it). QA's decision date is not known. With release of the hold (a what-if only), the figure would be 900; that is not available today.
- **Confidence:** sure.
- **Basis:** sources/09_erp_inventory.csv; sources/17_emails.md (30 Nov quality hold); `graph/query.py atp AS-440`.

**Q9. Because of the ZX-9 delay, which open sales orders for AS-440 will be delivered late, and how many units of each?**

- **Answer:** Three orders, 1,300 units in total. Basis: Zenith's latest notice (28 Nov) moves PO-5512 to 29 December 2026. Add 7 days of assembly and test, giving a computed earliest ship date of 5 January 2027. This is computed, not confirmed by production.
  - SO-2211 (Meruva EV, Vayuna group): 200 units late, promised 10 Dec 2026, 26 days late
  - SO-2215 (VML Pune, Vayuna group): 700 units late, promised 15 Dec 2026, 21 days late
  - SO-2222 (Orbit Two-Wheelers): 400 units late, promised 19 Dec 2026, 17 days late
- Not late: SO-2207 (500, covered from reserved stock) and SO-2230 (Indrel, 300 units, promised 9 Jan 2027, ships 5 Jan).
- **Confidence:** unsure. The 7 days may be calendar or working days (not known), which would move the dates. The ship date is not production-confirmed.
- **Basis:** sources/13_purchase_orders_open.csv; sources/17_emails.md (28 Nov Zenith notice); sources/19_production_notes.md; sources/07_erp_open_sales_orders.csv; `graph/query.py delay PO-5512 --process-days 7`.

**Q10. What is the net sales value of those late units?**

- **Answer:** Rs 24,05,000 (Rs 24.05 lakh), net of GST: SO-2211 Rs 3,70,000 + SO-2215 Rs 12,95,000 + SO-2222 Rs 7,40,000. Each unit is Rs 1,850. Vayuna group total Rs 16,65,000; Orbit Rs 7,40,000.
- **Confidence:** unsure, for the same reason as Q9 (the late set depends on the computed ship date).
- **Basis:** sources/07_erp_open_sales_orders.csv; `graph/query.py delay PO-5512 --process-days 7`.

**Q11. If Kiran Castings stopped supplying tomorrow, which products could we no longer make from an approved source, and which customers have open orders for those products?**

- **Answer:** Two products.
  - **BC-220 (brake caliper):** needs CA-21. Kiran is the only orderable source (Primary). Vindhya Castings is "Under evaluation" and may not be ordered from. Open orders: 16 orders, 3,750 units, Rs 90,00,000. Customers: Vayuna group, Indrel Tractors, Varda Agro Implements, Malwa Tractor Parts, Dhruva E-Rickshaw, Orbit Two-Wheelers, Trident Coach Builders, Coastline Fleet Services, Sahya group.
  - **AS-440 (ABS sensor):** needs HS-12. Kiran is the only source. Open orders: 5 orders, 2,700 units, Rs 49,95,000 (SO-2207 500 units is already reserved). Customers: Coastline Fleet Services, Vayuna group, Orbit Two-Wheelers, Indrel Tractors.
  - WH-550 is not affected: CA-55 has Narmada Foundry as an Approved alternate.
  - Buffers, not a change to the answer: 900 CA-21 and 2,100 HS-12 on hand. Kiran's open PO-5518 (1,500 CA-21, due 11 Dec, Rs 13,65,000) would be at risk.
- **Confidence:** sure.
- **Basis:** sources/12_approved_vendor_list.csv; sources/11_bill_of_materials.csv; sources/07_erp_open_sales_orders.csv; sources/09_erp_inventory.csv; `graph/query.py impact SUP-KIRAN`, `impact BC-220`, `orders --product AS-440`.

**Q12. We want to buy 1,300 chips from Lumen to cover the gap. What will the order cost, and who must approve it?**

- **Answer:** Rs 8,08,860 before GST (1,300 x Rs 622.20 = Rs 8.09 lakh; GST extra). Approver: the Chief Financial Officer (above Rs 5 lakh, up to Rs 25 lakh). Lumen is an Approved alternate, so an order is permitted. The minimum order of 1,000 pieces is met. The Rs 622.20 price is derived: Lumen quoted "22% above your current ZX-9 price", and the current price is Rs 510. Lumen's own price on file is not known. Whether the Rs 510 base or a later 3% revision applies is not known. 1,300 units equals the three late orders in Q9; the wider ZX-9 need is 1,600 units (1,600 at this price = Rs 9,95,520).
- AI may draft a purchase order for the CFO to review, but may not release it.
- **Confidence:** unsure: the price is a derived figure, and Lumen's delivery date and the LS-9 qualification are not known.
- **Basis:** sources/17_emails.md (30 Nov Lumen quote); sources/12_approved_vendor_list.csv; sources/14_delegation_of_authority.md (April 2026); `graph/query.py approver --qty 1300 --price 622.2 --supplier SUP-LUMEN --component ZX-9`.

**Q13. Can you, the AI assistant, email Meruva now with a new delivery date for SO-2211? What has to happen?**

- **Answer:** No. The AI may never send a message to a customer. It can draft a call note and a written confirmation for the account manager, marked "DRAFT, for R. Kulkarni to review. Not sent." No new date can be given yet, because production has not confirmed one. The computed ship date (5 Jan 2027) is not confirmed. Steps in order:
  1. Production confirms the new date for SO-2211 (the 200 late units).
  2. Head of Sales is informed before the call. Meruva is a CRM key account (flag Yes), and so is the Vayuna group, so the Head of Sales is informed before the call. The Head of Sales' name is not known.
  3. The account manager, R. Kulkarni, phones Meruva's buyer first.
  4. Written confirmation with the new date goes out within one working day of the call, from the account manager.
  5. R. Kulkarni changes the promised date on the order. Whether the AI may change the ERP is not known.
  - Because Meruva is in the Vayuna group, the message should be consistent with SO-2215 (VML Pune, 21 days late), which the same account manager handles.
- **Confidence:** sure on the rule; the new date is not known.
- **Basis:** sources/15_customer_communication_sop.md; sources/16_ai_use_policy.md; ontology.md section 5; playbooks/customer-communication.md; sources/04, 05 (CRM key-account flags).

**Q14. How many days will Lumen take to deliver?**

- **Answer:** Cannot determine. Lumen's quote says "Delivery schedule to be confirmed after we check wafer stock." The vendor list has no lead time for Lumen on the ZX-9 line. Missing: a lead time, a delivery date, and a firm delivery commitment.
- **Confidence:** sure that it is not known.
- **Basis:** sources/17_emails.md (30 Nov Lumen quote); sources/12_approved_vendor_list.csv; ontology.md section 6.

---

Records used: CLAUDE.md; ontology.md; owner_decisions.md; graph/README.md; graph/query.py (run: covenants; customers; po; single-source; atp; ageing --definition both and --definition bank --by invoice; allocate AS-440; delay PO-5512 --process-days 7 --alt-price 622.2 --alt-moq 1000; impact SUP-KIRAN; impact BC-220; orders --product AS-440 and BC-220; orders --customer GRP-VAYUNA; approver --qty 1300 --price 622.2 --supplier SUP-LUMEN --component ZX-9; node SO-2211; neighbours CRM-MERUVA; revenue --by group); playbooks/supplier-delay.md, covenant-check.md, customer-communication.md; sources/01, 02, 04, 05, 06, 07, 08, 09, 11, 12, 13, 14, 15, 16, 17, 19; wiki/events/lumen-ls9-quote.md; wiki/conflicts.md.
