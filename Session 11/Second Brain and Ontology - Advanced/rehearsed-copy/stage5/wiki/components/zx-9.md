# Component: ZX-9 (Sensor chip)

Page type: component (bought-in part or material). Figures as at 1 December 2026.

## Used in

- [AS-440 ABS sensor](../products/as-440.md): 1 per unit. Open sales orders for AS-440: 2,700 units, so 2,700 of this component if every unit still had to be built.

Gross component need implied by all open sales orders: 2,700. This ignores finished stock already made, so it is an upper bound (sources: `sources/11_bill_of_materials.csv`, `sources/07_erp_open_sales_orders.csv`).

## Suppliers

| Supplier | Status | Unit price (Rs) | Lead time (days) |
|---|---|---|---|
| [Zenith Electronics (import)](../suppliers/zenith-electronics-import.md) | Primary | 510 | 35 |
| [Lumen Semicon](../suppliers/lumen-semicon.md) | Approved alternate | blank in file | blank in file |

Source: `sources/12_approved_vendor_list.csv`. Suppliers that may be ordered from today (Primary or Approved alternate): 2.

## Stock and open purchase orders

- ERP on hand 0 as of 2026-12-01 (source: `sources/09_erp_inventory.csv`).
- Open PO PO-5512: 6,000 from [Zenith Electronics (import)](../suppliers/zenith-electronics-import.md) at Rs 510, value Rs 3,060,000 before GST, ERP due date 2026-12-08 (source: `sources/13_purchase_orders_open.csv`).

## Notes

- **Decided by the owners (1 December 2026): the effective due date of PO-5512 is 29 December 2026**, because a supplier's latest written notice overrides the ERP due date until the ERP is updated (`owner_decisions.md`, decision 8). The ERP date of 8 December and the earlier notice of 22 December are superseded.
- Superseded note from stage 2. Conflict on the delivery date of PO-5512: ERP says 8 December 2026; the supplier wrote 22 December (email 12 November), then 29 December 2026 (email 28 November, "replaces our note of 12 November"). See [ZX-9 chip delay](../events/zx9-chip-delay.md).
- Lumen Semicon offers an equivalent part, LS-9. See [Lumen LS-9 quote](../events/lumen-ls9-quote.md).
- The Board noted single-source exposure on this chip on 22 October 2026 (source: `sources/18_board_minutes_oct2026.md`).
