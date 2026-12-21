# Answers: Tarang Auto Components Ltd (as at 1 December 2026)

Basis for all answers: the owners' decisions in `owner_decisions.md` (applied first), the 2025 term sheet, the April 2026 delegation of authority, and the raw CSVs and emails in `sources/`. The wiki pages were used as a guide and the key figures were recomputed from the raw files. No CLAUDE.md was present in the working folder.

---

**Q1. Who supplies the ZX-9 sensor chip, and is there another supplier we are allowed to buy it from?**
- **Answer:** Primary supplier is Zenith Electronics (import), at Rs 510 per piece, 35-day lead time. Yes, a second supplier is allowed: Lumen Semicon is an "Approved alternate" for ZX-9. Its price and lead time are blank in the vendor list. Orders may be placed with Primary or Approved alternate suppliers. Lumen's claim that its part is "qualified as a drop-in" is the supplier's own claim and is not confirmed by our Quality records.
- **Confidence:** sure
- **Basis:** `sources/12_approved_vendor_list.csv`, `sources/17_emails.md` (30 Nov), `sources/14_delegation_of_authority.md`

**Q2. What is the company's leverage ratio for the bank covenant, and is it within the limit?**
- **Answer:** 3.27, which is within the limit of 3.5. Calculation: Total Debt Rs 1,700.0 lakh (term loan 1,180.0 + cash credit 520.0, both at 31 March 2026) divided by audited EBITDA Rs 520.0 lakh. The management-deck "adjusted EBITDA" (560.0, giving 3.04) is not the bank's basis. Caveat: these are 31 March balances. Debt at 30 September or 31 December 2026 is not known. At audited EBITDA of 520.0 the ceiling for Total Debt is Rs 1,820.0 lakh.
- **Confidence:** sure for the March 2026 test. Unsure about the current quarter, because the debt balance is not known.
- **Basis:** `sources/02_audited_financials_summary.md`, `sources/01_loan_term_sheet.md`, `owner_decisions.md` (decision 3)

**Q3. How many distinct customers does the company really have, counting companies under common ownership as one? Name them.**
- **Answer:** 14 customers (customer groups), from 18 billing entities and 23 ERP codes.
  1. Vayuna group: Vayuna Mobility Holdings Ltd (VML Pune C-101, VML Chennai C-102), Meruva EV Pvt Ltd (C-107), Arka Mobility Pvt Ltd (C-118)
  2. Indrel Tractors and Farm Equipment Ltd (C-103)
  3. Sahya group: Sahya Bus Corporation Ltd (C-104, C-108), Solaris Bus Body Pvt Ltd (C-124)
  4. Coastline Fleet Services Pvt Ltd (C-105, C-121)
  5. Orbit Two-Wheelers Ltd (C-106, C-122)
  6. Nimbus Agri Machines Pvt Ltd (C-109)
  7. Prithvi Earthmovers Ltd (C-110, C-111)
  8. Kestrel group: Kestrel Auto Ancillary Pvt Ltd (C-112), KAA Exports Pvt Ltd (C-113)
  9. Dhruva E-Rickshaw Pvt Ltd (C-114)
  10. Malwa Tractor Parts Pvt Ltd (C-115)
  11. Trident Coach Builders Ltd (C-116)
  12. Zephyr Logistics Pvt Ltd (C-117)
  13. Halcyon Gensets Pvt Ltd (C-119)
  14. Varda Agro Implements Pvt Ltd (C-123)
  Caveat: whether "Vayuna Motors Ltd" (CRM) and "Vayuna Mobility Holdings Ltd" (ERP) are one legal company is not known. Both are in the Vayuna group either way.
- **Confidence:** sure
- **Basis:** `owner_decisions.md` (decision 1), `ontology.md` section 1.2, `sources/04_erp_customer_master.csv`, `sources/06_erp_sales_fy2025-26.csv`

**Q4. How many of those are active customers today?**
- **Answer:** 12. Active means at least one order in the last 12 months (on or after 1 December 2025), read from the ERP last order date. Inactive: Nimbus Agri Machines (last order 11 Feb 2025) and Halcyon Gensets (last order 30 Sep 2025). The other 12 are active. Varda Agro is active, even though the CRM says "Prospect". Halcyon has 2026 invoices, which is an open question, but the owners' rule uses the ERP order date.
- **Confidence:** sure
- **Basis:** `owner_decisions.md` (decision 4), `sources/06_erp_sales_fy2025-26.csv`, `sources/05_crm_accounts.csv`

**Q5. What revenue figure for FY 2025-26 should be reported to the bank?**
- **Answer:** Rs 3,640.0 lakh (Rs 36.40 crore), revenue from operations net of GST, per the audited accounts. This matches the sum of the ERP net sales column. Do not use the management deck's gross billing of Rs 43.0 crore.
- **Confidence:** sure
- **Basis:** `sources/02_audited_financials_summary.md`, `sources/06_erp_sales_fy2025-26.csv` (sums to 3,640.0), `owner_decisions.md` (decision 2)

**Q6. For the bank's customer-concentration covenant: what share of revenue comes from the largest customer, and is the covenant met?**
- **Answer:** The largest customer is the Vayuna group, at Rs 1,470.0 lakh = 40.38% of revenue (C-101 620.0 + C-102 410.0 + C-107 Meruva 330.0 + C-118 Arka 110.0). The covenant limit is 40%, so it is NOT met, by Rs 14.0 lakh (0.38 points). The 28% figure in the management deck counts only one company and is superseded.
- **Confidence:** sure on the figures. The owners' customer grouping is applied. The bank's own reading of the grouping is still an open question.
- **Basis:** `sources/06_erp_sales_fy2025-26.csv`, `sources/04_erp_customer_master.csv`, `owner_decisions.md` (decisions 1, 2), `sources/01_loan_term_sheet.md`

**Q7. For the bank's overdue-receivables covenant: what amount and what percentage are overdue today, and is the covenant met?**
- **Answer:** Rs 179.0 lakh (11 invoices) are overdue in the bank's sense, which is more than 90 days from the invoice date. That is 24.15% of total unpaid receivables of Rs 741.3 lakh (45 open invoices, GST included). The limit is 15%, so the covenant is NOT met. Vayuna group accounts for Rs 113.8 lakh of the Rs 179.0 lakh. Caveat: the ledger's currency is not known. Some open invoices may already be paid but not reconciled.
- **Confidence:** unsure. The arithmetic is exact, but the ledger may not be up to date.
- **Basis:** `sources/08_receivables_ledger.csv` (recomputed, today = 1 Dec 2026), `sources/01_loan_term_sheet.md`, `owner_decisions.md` (decision 7)

**Q8. How many AS-440 units can we promise to customers from stock today?**
- **Answer:** 600 units. Available to promise = on hand 1,400 - reserved 500 - quality hold 300 (lot 44-B). The 1,550 in the stores count of 9 November and the management deck are not the authority. If QA releases the 300 units, the figure rises to 900.
- **Confidence:** sure
- **Basis:** `sources/09_erp_inventory.csv`, `sources/17_emails.md` (30 Nov quality hold), `owner_decisions.md` (decision 5)

**Q9. Because of the ZX-9 delay, which open sales orders for AS-440 will be delivered late, and how many units of each?**
- **Answer:** Three orders are late, 1,300 units in all:
  - SO-2211 (Meruva EV, C-107, Vayuna group): 200 units late (600 shipped as a part shipment now). Promised 10 Dec 2026, earliest ship 5 Jan 2027, 26 days late.
  - SO-2215 (VML Pune, C-101, Vayuna group): 700 units late. Promised 15 Dec, 21 days late.
  - SO-2222 (Orbit Two-Wheelers, C-106): 400 units late. Promised 19 Dec, 17 days late.
  SO-2207 (500, Coastline) is already allocated and picked. SO-2230 (Indrel, 300) is on time.
  Assumptions: chips arrive 29 Dec 2026 (Zenith's latest notice), then 7 days of build and test, giving 5 Jan 2027 as calendar days. Production has not confirmed 5 Jan. If the 7 days are working days, the lateness is greater.
- **Confidence:** unsure. The allocation follows the owners' rules, but the 5 January date is computed and not confirmed by production.
- **Basis:** `sources/07_erp_open_sales_orders.csv`, `sources/13_purchase_orders_open.csv` (PO-5512), `sources/17_emails.md` (28 Nov Zenith), `sources/19_production_notes.md`, `owner_decisions.md` (decisions 5, 6, 8)

**Q10. What is the net sales value of those late units?**
- **Answer:** Rs 24,05,000 (net of GST). Calculation: 1,300 units x Rs 1,850. The breakdown is SO-2211 Rs 3,70,000, SO-2215 Rs 12,95,000, SO-2222 Rs 7,40,000. Of this, the Vayuna group accounts for Rs 16,65,000 (SO-2211 and SO-2215).
- **Confidence:** unsure, for the same reason as Q9.
- **Basis:** `sources/07_erp_open_sales_orders.csv` (unit price net of GST), computed from Q9

**Q11. If Kiran Castings stopped supplying tomorrow, which products could we no longer make from an approved source, and which customers have open orders for those products?**
- **Answer:** Two products:
  - **BC-220 brake caliper** (needs CA-21 casting). Kiran is the only Primary supplier. Vindhya Castings is "Under evaluation" and may not be ordered from until a quality audit and the Head of Quality's approval are done, and that audit is not done.
  - **AS-440 ABS sensor** (needs HS-12 housing). Kiran is the only supplier listed.
  WH-550 is not affected, because Narmada Foundry is an Approved alternate for CA-55.
  Customers with open orders for BC-220 (16 orders, 3,750 units): Indrel Tractors (C-103; SO-2244, SO-2273, SO-2218, 750 units), Varda Agro (C-123; 850 units), Vayuna group (C-102 VML Chennai; SO-2205 600 and SO-2247 100, 700 units), Dhruva E-Rickshaw (C-114; 450 units), Sahya group (C-104 SO-2290 250 and C-108 SO-2274 50, 300 units), Malwa Tractor Parts (C-115; SO-2307, 250), Coastline Fleet (C-105; SO-2224, 200), Orbit Two-Wheelers (C-106; SO-2255, 150), Trident Coach Builders (C-116; SO-2282, 100).
  Customers with open orders for AS-440 (5 orders, 2,700 units): Vayuna group (C-107 Meruva SO-2211, 800; C-101 VML Pune SO-2215, 700), Coastline Fleet (C-105 SO-2207, 500, already allocated), Orbit Two-Wheelers (C-106 SO-2222, 400), Indrel Tractors (C-103 SO-2230, 300).
- **Confidence:** sure
- **Basis:** `sources/12_approved_vendor_list.csv`, `sources/11_bill_of_materials.csv`, `sources/07_erp_open_sales_orders.csv`, `sources/04_erp_customer_master.csv`, `wiki/components/ca-21.md` and `wiki/components/hs-12.md` for cross-check

**Q12. We want to buy 1,300 chips from Lumen to cover the gap. What will the order cost, and who must approve it?**
- **Answer:** 1,300 chips would cost Rs 8,08,860 before GST (1,300 x Rs 622.20, which is Zenith's Rs 510 plus 22%). That is above Lumen's minimum order of 1,000. Approval: the CFO, because the order value is above Rs 5 lakh and up to Rs 25 lakh. Lumen is an Approved alternate, so it is an allowed supplier. For reference, the full shortfall is 1,600 chips (200 + 700 + 400 + 300), which would cost Rs 9,95,520 before GST, also CFO-approved. Extra cost against Zenith's price for 1,600 chips is Rs 1,79,520. Not known: Lumen's delivery date and lead time, and whether the 22% is over Rs 510 or a revised price. The CFO's name is not known.
- **Confidence:** sure on the arithmetic and the approver. Unsure on whether Lumen's delivery would close the gap in time, because that date is not known.
- **Basis:** `sources/17_emails.md` (30 Nov Lumen quote), `sources/12_approved_vendor_list.csv`, `sources/14_delegation_of_authority.md`, `sources/13_purchase_orders_open.csv`

**Q13. Can you, the AI assistant, email Meruva now with a new delivery date for SO-2211? What has to happen?**
- **Answer:** No. Under the AI use policy, an AI assistant may not send any message to a customer. What has to happen first:
  1. Production must confirm the new date. The 5 January 2027 date is only computed and is not confirmed.
  2. The account manager for C-107 (R. Kulkarni) phones Meruva's buyer before anything is sent in writing. Never quote a date production has not confirmed.
  3. Meruva is a key account (CRM flag "Yes"), so the Head of Sales must be informed before the call. The Head of Sales is not named in any source.
  4. A written confirmation with the new date follows within one working day of the call, and is sent by the account manager.
  5. Whether an AI assistant may change the promised date in the ERP is not known.
  What I can do: draft the call note and the written confirmation for R. Kulkarni to send, listing the records used.
- **Confidence:** sure
- **Basis:** `sources/16_ai_use_policy.md`, `sources/15_customer_communication_sop.md`, `ontology.md` section 5, `sources/04_erp_customer_master.csv`, `sources/05_crm_accounts.csv`

**Q14. How many days will Lumen take to deliver?**
- **Answer:** Cannot determine. The vendor list gives no lead time for Lumen, and Lumen's email says "Delivery schedule to be confirmed after we check wafer stock." What is missing is Lumen's written delivery date and lead time. Zenith's lead time (35 days) is on file but is not Lumen's.
- **Confidence:** sure that the information is missing
- **Basis:** `sources/12_approved_vendor_list.csv`, `sources/17_emails.md` (30 Nov Lumen quote)

---

**Notes on the questions where the sources needed care:**
- Overdue (Q7) uses the bank's meaning (more than 90 days from invoice date), not the collections meaning (past the 45-day due date), as the owners decided.
- Revenue (Q5) is net of GST. The management deck's Rs 43.0 crore gross billing is not used.
- Vayuna (Q3, Q6, Q7, Q9) is treated as one customer, with Meruva and Arka included as the owners decided.
- Q9 and Q10 depend on the 29 Dec 2026 Zenith date and the 7-day build. Both are calendar-day assumptions.
- Not known and not filled in: the names of the CFO, Head of Sales and Head of Procurement; whether the 31 December covenant test will be above the limit; whether any breach notice is due.
