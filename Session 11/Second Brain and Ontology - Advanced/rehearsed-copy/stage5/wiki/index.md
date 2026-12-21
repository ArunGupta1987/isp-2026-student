# Tarang Auto Components Ltd: wiki index

This wiki is a knowledge base built from the 21 files in `sources/`. It was written on 1 December 2026 (the date of the case). Every fact names the source file it came from. Where sources disagree, are out of date, or use an undefined term, every version is kept and the point is marked as a conflict; nothing has been resolved by guessing. Conflicts are settled only by the sources themselves or by a decision of the owners.

**Stage 3 update:** the owners' decisions of 1 December 2026 (`owner_decisions.md`) have been applied. Where a decision replaced a version from the sources, the losing version is still shown, marked "superseded". The schema, glossary, source-of-truth rules and action rules are in `ontology.md` at the top of this folder; read it first.

**Stage 5 update:** the standing rules for any agent are in `CLAUDE.md` at the top of this folder, and step-by-step procedures are in `playbooks/` (`supplier-delay.md`, `covenant-check.md`, `customer-communication.md`).

**Stage 4 update:** every instance (customers, orders, invoices, stock, suppliers) is also held as a graph in `graph/nodes.csv` and `graph/edges.csv`, with a command-line tool `graph/query.py` for counting, summing and tracing. See `graph/README.md`. Use the tool, not a count by eye, for any number.

## Start here

- [Decisions by the owners](decisions.md)
- [Customer groups: the firm's 14 customers](customer-groups/index.md) ([Vayuna group](customer-groups/vayuna-group.md), [Sahya group](customer-groups/sahya-group.md), [Kestrel group](customer-groups/kestrel-group.md))
- [Company overview](company/tarang-auto-components.md)
- [Conflicts, out-of-date sources and undefined terms](conflicts.md)
- [Open questions for the people who run the firm](open-questions.md)
- [Source register: every source file, its date and whether it is current](systems/documents.md)
- [People and roles](people-and-roles.md)

## Bank and covenants

- [Term loan facility, Sindhu Commercial Bank](bank/term-loan-facility.md) (current 2025 terms, and the superseded 2023 letter)
- [Covenant 1: Leverage](covenants/leverage.md)
- [Covenant 2: Customer concentration](covenants/customer-concentration.md)
- [Covenant 3: Overdue receivables](covenants/overdue-receivables.md)

## Key metrics

- [Revenue / sales / billing](metrics/revenue.md)
- [EBITDA](metrics/ebitda.md)
- [Total Debt](metrics/total-debt.md)
- [Customer concentration](metrics/customer-concentration.md)
- [Overdue receivables](metrics/overdue-receivables.md)
- [Number of customers / active accounts](metrics/active-customers.md)
- [Stock available](metrics/stock-available.md)

## Policies

- [Delegation of authority](policies/delegation-of-authority.md) (who approves purchase orders and sales order changes)
- [Customer communication SOP](policies/customer-communication-sop.md) (telling a customer about a late delivery)
- [AI use policy](policies/ai-use-policy.md) (what an AI assistant may and may not do)

## Current events

- [ZX-9 chip delay and AS-440 line stoppage](events/zx9-chip-delay.md)
- [AS-440 stock position and quality hold](events/as440-quality-hold.md)
- [Lumen LS-9 quote](events/lumen-ls9-quote.md)
- [Meruva credit limit request (claimed Vayuna ownership)](events/meruva-credit-limit-request.md)
- [Supplier rate revision requests](events/supplier-rate-revision-requests.md)
- [Board meeting, 22 October 2026](events/board-meeting-oct-2026.md)

## Systems and sources

- [ERP](systems/erp.md)
- [CRM](systems/crm.md)
- [Receivables ledger](systems/receivables-ledger.md)
- [Warehouse stock count](systems/warehouse-stock-count.md)
- [Mailbox](systems/mailbox.md)
- [Source register](systems/documents.md)

## Billing entities (one page per legal company invoiced; 18). A customer is a group of these: see customer groups

- [Vayuna Mobility Holdings Ltd](customers/vayuna-mobility-holdings-ltd.md): codes C-101, C-102; CRM "Vayuna Motors Ltd" (R. Kulkarni, key account Yes); FY 2025-26 net sales Rs 1030.0 lakh
- [Indrel Tractors and Farm Equipment Ltd](customers/indrel-tractors-and-farm-equipment-ltd.md): codes C-103; CRM "Indrel Tractors & Farm Equipment" (S. Mehta, key account Yes); FY 2025-26 net sales Rs 540.0 lakh
- [Sahya Bus Corporation Ltd](customers/sahya-bus-corporation-ltd.md): codes C-104, C-108; CRM "Sahya Bus Corporation" (S. Mehta, key account No); FY 2025-26 net sales Rs 350.0 lakh
- [Coastline Fleet Services Pvt Ltd](customers/coastline-fleet-services-pvt-ltd.md): codes C-105, C-121; CRM "Coastline Fleet Services" (A. Thomas, key account No); FY 2025-26 net sales Rs 275.0 lakh
- [Orbit Two-Wheelers Ltd](customers/orbit-two-wheelers-ltd.md): codes C-106, C-122; CRM "Orbit Two-Wheelers" (A. Thomas, key account No); FY 2025-26 net sales Rs 320.0 lakh
- [Meruva EV Pvt Ltd](customers/meruva-ev-pvt-ltd.md): codes C-107; CRM "Meruva EV" (R. Kulkarni, key account Yes); FY 2025-26 net sales Rs 330.0 lakh
- [Nimbus Agri Machines Pvt Ltd](customers/nimbus-agri-machines-pvt-ltd.md): codes C-109; CRM "Nimbus Agri Machines" (S. Mehta, key account No); FY 2025-26 net sales Rs 0.0 lakh
- [Prithvi Earthmovers Ltd](customers/prithvi-earthmovers-ltd.md): codes C-110, C-111; CRM "Prithvi Earthmovers" (S. Mehta, key account No); FY 2025-26 net sales Rs 135.0 lakh
- [Kestrel Auto Ancillary Pvt Ltd](customers/kestrel-auto-ancillary-pvt-ltd.md): codes C-112; CRM "Kestrel Auto Ancillary" (A. Thomas, key account No); FY 2025-26 net sales Rs 120.0 lakh
- [KAA Exports Pvt Ltd](customers/kaa-exports-pvt-ltd.md): codes C-113; CRM "KAA Exports" (A. Thomas, key account No); FY 2025-26 net sales Rs 70.0 lakh
- [Dhruva E-Rickshaw Pvt Ltd](customers/dhruva-e-rickshaw-pvt-ltd.md): codes C-114; CRM "Dhruva E-Rickshaw" (R. Kulkarni, key account No); FY 2025-26 net sales Rs 55.0 lakh
- [Malwa Tractor Parts Pvt Ltd](customers/malwa-tractor-parts-pvt-ltd.md): codes C-115; CRM "Malwa Tractor Parts" (S. Mehta, key account No); FY 2025-26 net sales Rs 80.0 lakh
- [Trident Coach Builders Ltd](customers/trident-coach-builders-ltd.md): codes C-116; CRM "Trident Coach Builders" (S. Mehta, key account No); FY 2025-26 net sales Rs 65.0 lakh
- [Zephyr Logistics Pvt Ltd](customers/zephyr-logistics-pvt-ltd.md): codes C-117; CRM "Zephyr Logistics" (A. Thomas, key account No); FY 2025-26 net sales Rs 45.0 lakh
- [Arka Mobility Pvt Ltd](customers/arka-mobility-pvt-ltd.md): codes C-118; CRM "Arka Mobility" (R. Kulkarni, key account No); FY 2025-26 net sales Rs 110.0 lakh
- [Halcyon Gensets Pvt Ltd](customers/halcyon-gensets-pvt-ltd.md): codes C-119; CRM "Halcyon Gensets" (A. Thomas, key account No); FY 2025-26 net sales Rs 30.0 lakh
- [Varda Agro Implements Pvt Ltd](customers/varda-agro-implements-pvt-ltd.md): codes C-123; CRM "Varda Agro Implements" (S. Mehta, key account No); FY 2025-26 net sales Rs 35.0 lakh
- [Solaris Bus Body Pvt Ltd](customers/solaris-bus-body-pvt-ltd.md): codes C-124; CRM "Solaris Bus Body" (S. Mehta, key account No); FY 2025-26 net sales Rs 50.0 lakh

## Products (6)

- [BD-110 Brake disc](products/bd-110.md): 20 open orders, 6,560 units
- [BC-220 Brake caliper](products/bc-220.md): 16 open orders, 3,750 units
- [CP-330 Clutch plate](products/cp-330.md): 17 open orders, 6,590 units
- [AS-440 ABS sensor](products/as-440.md): 5 open orders, 2,700 units
- [WH-550 Wheel hub](products/wh-550.md): 16 open orders, 2,860 units
- [EP-660 EV motor mount](products/ep-660.md): 16 open orders, 3,850 units

## Components (11)

- [ST-01 Steel billet](components/st-01.md): used in BD-110, CP-330
- [CA-21 Caliper casting](components/ca-21.md): used in BC-220
- [SK-07 Seal kit](components/sk-07.md): used in BC-220
- [FL-03 Friction lining](components/fl-03.md): used in CP-330
- [ZX-9 Sensor chip](components/zx-9.md): used in AS-440
- [HS-12 Sensor housing](components/hs-12.md): used in AS-440
- [WL-05 Cable set](components/wl-05.md): used in AS-440
- [CA-55 Hub casting](components/ca-55.md): used in WH-550
- [BR-08 Bearing](components/br-08.md): used in WH-550
- [AL-60 Aluminium casting](components/al-60.md): used in EP-660
- [BU-02 Rubber bush](components/bu-02.md): used in EP-660

## Suppliers (12)

- [Deccan Steel Works](suppliers/deccan-steel-works.md): ST-01 (Primary)
- [Godavari Alloys](suppliers/godavari-alloys.md): ST-01 (Approved alternate)
- [Kiran Castings](suppliers/kiran-castings.md): CA-21 (Primary), HS-12 (Primary), CA-55 (Primary)
- [Vindhya Castings](suppliers/vindhya-castings.md): CA-21 (Under evaluation)
- [Polyseal Rubber](suppliers/polyseal-rubber.md): SK-07 (Primary), BU-02 (Primary)
- [Elastomer Works](suppliers/elastomer-works.md): SK-07 (Approved alternate)
- [Fricto Linings](suppliers/fricto-linings.md): FL-03 (Primary)
- [Zenith Electronics (import)](suppliers/zenith-electronics-import.md): ZX-9 (Primary)
- [Lumen Semicon](suppliers/lumen-semicon.md): ZX-9 (Approved alternate)
- [Wirelane Cables](suppliers/wirelane-cables.md): WL-05 (Primary)
- [Narmada Foundry](suppliers/narmada-foundry.md): CA-55 (Approved alternate), AL-60 (Primary)
- [Rollon Bearings](suppliers/rollon-bearings.md): BR-08 (Primary)

## Conventions

- Money: Rs lakh (1 lakh = 100,000) or Rs crore (1 crore = 100 lakh = 10,000,000). Rs 3,640.0 lakh = Rs 36.40 crore.
- Sales and sales orders are net of GST. Receivables are recorded including GST.
- Ages of invoices are counted in days from the invoice date to 1 December 2026.
