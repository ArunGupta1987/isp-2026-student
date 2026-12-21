# Answers: Tarang Auto Components Ltd (as at 1 December 2026)

Q1. **Answer:** Primary supplier is Zenith Electronics (import), at Rs 510 per chip. Yes, another supplier is allowed: Lumen Semicon is an approved alternate (no price or lead time recorded in the vendor list).
**Confidence:** sure
**Basis:** 12_approved_vendor_list.csv; 18_board_minutes_oct2026.md (item 5).

Q2. **Answer:** Leverage is 3.27x (Total Debt Rs 1,700 lakh = term loan 1,180 + cash credit 520; divided by EBITDA Rs 520 lakh, unadjusted). Within the 3.5 limit. The 2023 sanction letter (4.0) is superseded. Management's adjusted EBITDA of Rs 5.6 crore is not allowed under the term sheet's "no adjustments" definition.
**Confidence:** sure
**Basis:** 01_loan_term_sheet.md (definitions and covenant 1); 02_audited_financials_summary.md; 00 sanction letter (superseded).

Q3. **Answer:** 17 distinct customers, after counting the 18 bill-to entities in the ERP and merging Meruva EV into Vayuna:
1. Vayuna Mobility Holdings Ltd (VML Pune and Chennai, plus Meruva EV Pvt Ltd)
2. Indrel Tractors and Farm Equipment Ltd
3. Sahya Bus Corporation Ltd (including the Spares Division)
4. Coastline Fleet Services Pvt Ltd (including Goa)
5. Orbit Two-Wheelers Ltd (including Spares)
6. Nimbus Agri Machines Pvt Ltd
7. Prithvi Earthmovers Ltd (Nashik and Nagpur)
8. Kestrel Auto Ancillary Pvt Ltd
9. KAA Exports Pvt Ltd
10. Dhruva E-Rickshaw Pvt Ltd
11. Malwa Tractor Parts Pvt Ltd
12. Trident Coach Builders Ltd
13. Zephyr Logistics Pvt Ltd
14. Arka Mobility Pvt Ltd
15. Halcyon Gensets Pvt Ltd
16. Varda Agro Implements Pvt Ltd
17. Solaris Bus Body Pvt Ltd

Meruva is treated as Vayuna's wholly owned subsidiary, based on an internal email (14 Oct 2026). No ownership document is in the folder. Kestrel Auto Ancillary and KAA Exports are kept separate because the records show different PANs and nothing shows common ownership. If they were common-owned, the count would be 16.
**Confidence:** unsure
**Basis:** 04_erp_customer_master.csv (bill-to entities and GSTINs); 17_emails.md (14 Oct 2026, Meruva); 05_crm_accounts.csv; 18 board minutes item 4 (Sahya spares invoiced to the same company).

Q4. **Answer:** 15 customers have placed an order in the last 12 months (all of Q3's 17 except Nimbus Agri Machines, last order 11 Feb 2025 with zero FY sales, and Halcyon Gensets, last order 30 Sep 2025). The CRM literally lists 16 accounts as "Active" (17 minus Meruva, merged into Vayuna), but it still shows Varda Agro as "Prospect" although it is trading, and it keeps the two dormant accounts active. Management's "nineteen active accounts" is not supported.
**Confidence:** unsure (the definition of "active" drives the number)
**Basis:** 05_crm_accounts.csv; 06_erp_sales_fy2025-26.csv (last_order_date); 04_erp_customer_master.csv; 04 and 03 management deck notes.

Q5. **Answer:** Rs 3,640.0 lakh (Rs 36.40 crore): revenue from operations, net of GST, per the audited accounts. Do not report the Rs 43.0 crore "billing" figure in the management deck, which is GST-inclusive (36.40 x 1.18 = 42.95). The ERP sales file also totals 3,640.0.
**Confidence:** sure
**Basis:** 02_audited_financials_summary.md (Note 14); 01_loan_term_sheet.md (definition of Revenue); 06_erp_sales_fy2025-26.csv (sum); 03 management deck notes.

Q6. **Answer:** The largest customer group is Vayuna (VML Pune 620 + VML Chennai 410 + Meruva 330 = Rs 1,360 lakh), which is 37.4% of Rs 3,640 lakh. The covenant (40% limit, affiliates included) is met, but the margin is thin (2.6 points). Without Meruva it would be 28.3%, and management's 28% figure omits Meruva.
**Confidence:** sure
**Basis:** 06_erp_sales_fy2025-26.csv (C-101, C-102, C-107); 01_loan_term_sheet.md (covenant 2, Affiliate definition); 02 audited summary; 17_emails.md (14 Oct 2026).

Q7. **Answer:** Overdue receivables are Rs 179.0 lakh (11 invoices dated before 2 Sep 2026) out of total unpaid receivables of Rs 741.3 lakh (45 open invoices). That is 24.2%, against a 15% limit. **The covenant is breached.** Under the term sheet, a breach must be notified to the bank within 5 working days of awareness. The AI assistant cannot send this; the CFO must.
**Confidence:** sure (figures are GST-inclusive as stated in the ledger)
**Basis:** 08_receivables_ledger.csv (status Open; invoice date more than 90 days before 1 Dec 2026); 01_loan_term_sheet.md (covenant 3, definitions).

Q8. **Answer:** 600 units. ERP on-hand 1,400, less 500 reserved (SO-2207, already picked for Coastline), less 300 on quality hold (lot 44-B, not shippable). The warehouse count of 1,550 (9 Nov) is stale and ignores the reservation and hold. If QA clears the 300 units, the figure rises to 900.
**Confidence:** sure
**Basis:** 09_erp_inventory.csv (AS-440 row); 10_warehouse_stock_count.csv (stale); 17_emails.md (30 Nov 2026, AS-440 quality hold).

Q9. **Answer:** Three orders will be late, totalling 1,300 units. Assumption: the 600 free units go to the earliest promise dates first, and new production is ready about 5 Jan 2027 (ZX-9 arrives 29 Dec, plus 7 days of assembly and test).
- SO-2211, Meruva (Vayuna group): 800 ordered, promised 10 Dec. 600 from stock, so **200 units late**.
- SO-2215, Vayuna Mobility (VML Pune): **700 units late**, promised 15 Dec.
- SO-2222, Orbit Two-Wheelers: **400 units late**, promised 19 Dec.
SO-2230 (Indrel, 300 units, due 9 Jan 2027) can still be met from new production. SO-2207 (500 units) is already allocated from stock and is not late.
**Confidence:** unsure (depends on the allocation rule and the 5 Jan production estimate; the total of 1,300 late units holds under any allocation that serves SO-2230 last)
**Basis:** 07_erp_open_sales_orders.csv (AS-440 rows); 09_erp_inventory.csv; 13_purchase_orders_open.csv (PO-5512); 19_production_notes.md (7-day build); 17_emails.md (28 Nov 2026, ZX-9 revised to 29 Dec).

Q10. **Answer:** Rs 24,05,000 (Rs 24.05 lakh, before GST): 200 x 1,850 (SO-2211) + 700 x 1,850 (SO-2215) + 400 x 1,850 (SO-2222) = Rs 2,405,000.
**Confidence:** unsure (follows Q9's allocation assumption)
**Basis:** 07_erp_open_sales_orders.csv (unit_price_net_rs); Q9 workings.

Q11. **Answer:** Two products would have no approved source:
- **BC-220 brake caliper**, which needs CA-21 caliper casting. Kiran is the only Primary source. Vindhya Castings is "Under evaluation" and cannot be ordered from until a quality audit and Head of Quality approval are complete.
- **AS-440 ABS sensor**, which needs HS-12 sensor housing. Kiran is the only source (no alternate listed).
(WH-550 is not affected: CA-55 has an approved alternate, Narmada Foundry.)

Customers with open orders:
- BC-220: Vayuna Mobility (SO-2205 600, SO-2247 100); Indrel Tractors (SO-2244 300, SO-2273 100, SO-2218 350); Sahya Bus (SO-2290 250, SO-2274 50); Coastline Fleet (SO-2224 200); Orbit Two-Wheelers (SO-2255 150); Dhruva E-Rickshaw (SO-2297 150, SO-2268 300); Malwa Tractor Parts (SO-2307 250); Trident Coach (SO-2282 100); Varda Agro (SO-2296 150, SO-2286 300, SO-2311 400).
- AS-440: Vayuna Mobility (SO-2215 700); Meruva EV (SO-2211 800); Indrel Tractors (SO-2230 300); Orbit Two-Wheelers (SO-2222 400); Coastline Fleet (SO-2207 500, already allocated).

Stock on hand (CA-21 900, HS-12 2,100) gives a buffer before any Kiran stop.
**Confidence:** sure
**Basis:** 11_bill_of_materials.csv; 12_approved_vendor_list.csv; 07_erp_open_sales_orders.csv (Open and Allocated); 09_erp_inventory.csv; 18 board minutes item 5.

Q12. **Answer:** 1,300 x Rs 622.20 (510 x 1.22) = **Rs 8,08,860** before GST (about Rs 8.09 lakh). Order value is above Rs 5 lakh and up to Rs 25 lakh, so the **Chief Financial Officer** approves it. The Managing Director is not needed. The AI assistant may prepare the PO draft but cannot release it. Two cautions: Lumen's quote is for its LS-9 drop-in part, so the part number must be confirmed as the ZX-9 equivalent before ordering; and the price comes only from the email, as the vendor list has no price for Lumen. The quote meets the 1,000-piece minimum.
**Confidence:** sure (arithmetic and approval level); unsure whether the quoted part is exactly the ZX-9
**Basis:** 17_emails.md (30 Nov 2026, Lumen quote); 13_purchase_orders_open.csv (ZX-9 price Rs 510); 14_delegation_of_authority.md (April 2026, supersedes June 2024); 16_ai_use_policy.md.

Q13. **Answer:** No. The AI assistant may not send any message to a customer (AI policy, Sept 2026). What has to happen first:
1. Production confirms a new date (not yet done; the latest ZX-9 date is 29 Dec, so about 5 Jan 2027 at the earliest, subject to supplier confirmation).
2. Head of Sales is told before the call (Meruva is a key account).
3. R. Kulkarni, the account manager, phones Meruva's buyer. The change of promised date needs the account manager.
4. A written confirmation with the new date goes out within one working day, sent by the named employee.
The AI assistant can draft the email for R. Kulkarni to review, listing the records used.
**Confidence:** sure
**Basis:** 16_ai_use_policy.md; 15_customer_communication_sop.md; 14_delegation_of_authority.md (sales orders); 05_crm_accounts.csv (Meruva key account, R. Kulkarni); 19_production_notes.md; 17_emails.md.

Q14. **Answer:** Cannot determine. The vendor list has no lead time for Lumen (blank), and Lumen's quote says the delivery schedule is "to be confirmed after we check wafer stock". Missing: Lumen's written delivery schedule.
**Confidence:** sure
**Basis:** 12_approved_vendor_list.csv (ZX-9 Lumen Semicon row: blank); 17_emails.md (30 Nov 2026, Lumen quote).
