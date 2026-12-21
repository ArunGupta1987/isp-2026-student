# System: ERP

Page type: system / source. The ERP is the source of these files:

> **Decided by the owners (1 December 2026):** the ERP inventory report is the authority for stock (decision 5); revenue comes from the ERP and the audited accounts, net of GST (decision 2); two ERP codes that bill to the same company are the same customer (decision 1); a supplier's latest written notice of a new delivery date overrides the ERP purchase order due date until the ERP is updated (decision 8), so PO-5512 is due 29 December 2026, not 8 December. (source: `owner_decisions.md`)

| File | Holds | Key | As of |
|---|---|---|---|
| `sources/04_erp_customer_master.csv` | Customer codes, ERP short name, billing entity, GSTIN, city | `cust_code` | not dated |
| `sources/06_erp_sales_fy2025-26.csv` | Net sales FY 2025-26 and last order date per code | `cust_code` | holds last order dates up to 25 Nov 2026 |
| `sources/07_erp_open_sales_orders.csv` | 90 open sales orders: product, quantity, net unit price, promised date, status | `so_no` | not dated |
| `sources/09_erp_inventory.csv` | On hand, reserved, quality hold for 6 products and 5 components | `item` | 1 Dec 2026 |

The bill of materials (`sources/11_bill_of_materials.csv`), approved vendor list (`sources/12_approved_vendor_list.csv`) and open purchase orders (`sources/13_purchase_orders_open.csv`) carry no "erp" prefix; which system holds them is not stated.

Things to know when reading ERP data:
- One legal customer can have several codes (plants, spares divisions). Sales and orders are by code; invoices are by billing entity. Join through the customer master.
- ERP names are short forms ("VML PUNE PLANT", "KAA EXPORTS"). The CRM uses different names and has no code. See [CRM](crm.md).
- Sales are net of GST and reconcile to the audited revenue of Rs 3,640.0 lakh.
- Sales orders have no order date and no line numbers: one product per order.
- Order status values: "Open" (89 orders) and "Allocated" (1 order, SO-2207). Their meaning is not defined in the file.
- PO due dates are not updated when a supplier writes to change a date: PO-5512 still shows 8 December 2026. See [ZX-9 chip delay](../events/zx9-chip-delay.md).
- Inventory conflicts with the warehouse count. See [stock available](../metrics/stock-available.md).
- Customer code C-120 does not exist.
