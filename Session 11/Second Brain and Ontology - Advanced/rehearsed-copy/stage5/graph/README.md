# graph/: the instance graph and its query tool

This folder holds every instance the firm's records contain, typed according to `../ontology.md`, with the owners' decisions (`../owner_decisions.md`) applied.

| File | What it is |
|---|---|
| `nodes.csv` | One row per thing: 327 nodes |
| `edges.csv` | One row per link between two things: 412 edges |
| `build_graph.py` | Rebuilds both CSVs from `../sources/`. Never edit the CSVs by hand |
| `query.py` | Command-line tool for look-ups, traversals and roll-ups. Python 3, no packages to install |
| `config/customer_groups.csv` | Which billing entities form one customer (owners' decision 1). The only hand-kept data |
| `config/crm_account_map.csv` | Which CRM account describes which billing entity (matched by name; the systems share no key) |

Run every command from the folder that contains `graph/` (the top of this knowledge base).

## Rebuild the graph

```
python graph/build_graph.py
```

Expected: `nodes: 327  edges: 412` and a count per node type. It reads the ten source CSVs, the audited figures (`02`), the covenant limits (`01`) and supplier notices of new delivery dates in the mailbox (`17`). It stops with an error if a source no longer has the expected layout. Run it again whenever a file in `sources/` or `config/` changes.

## What is in the graph

Node types (id pattern): `customer_group` (GRP-VAYUNA), `billing_entity` (BE-MERUVA), `customer_code` (C-107), `crm_account` (CRM-MERUVA), `person` (PER-KULKARNI), `product` (AS-440), `component` (ZX-9), `supplier` (SUP-ZENITH), `inventory_position` (INVPOS-AS-440), `stock_count` (COUNT-AS-440; not the authority), `sales_order` (SO-2211), `invoice` (INV-803), `purchase_order` (PO-5512), `supplier_notice` (NOTICE-PO-5512-2026-11-28), `financial_fact` (FIN-REVENUE), `covenant` (COV-OVERDUE).

Edge types: `BILLS_TO` (code -> billing entity), `MEMBER_OF` (billing entity -> customer group), `CRM_FOR` (CRM account -> billing entity), `MANAGED_BY` (CRM account -> person), `PLACED_BY` (sales order -> code), `ORDERS_PRODUCT` (sales order -> product), `BILLED_TO` (invoice -> billing entity), `USES_COMPONENT` (product -> component, with quantity per unit), `SUPPLIES` (supplier -> component, with status, price, lead time), `PLACED_WITH` (purchase order -> supplier), `ORDERS_COMPONENT` (purchase order -> component), `STOCK_OF`, `COUNT_OF`, `REVISES` (supplier notice -> purchase order).

Decisions already applied in the data:
- A customer is a customer group (14 of them). A billing entity in no named group is a group of one.
- `active` = at least one order on or after 1 December 2025 (12 months before the case date).
- `available_to_promise` = on hand - reserved - quality hold, from the ERP inventory report.
- `effective_due_date` of a purchase order = the supplier's latest written notice, else the ERP due date.
- `due_date` of an invoice = invoice date + terms (45 days).

Units: sales orders and purchase orders are in rupees, net of / before GST. Invoices are in Rs lakh, including GST. 1 lakh = 100,000 rupees. "Today" is 1 December 2026 unless `--as-of` is given.

Anywhere a command takes a node you may give its id (`GRP-VAYUNA`, `SO-2211`) or part of its name (`vayuna`, `kiran`). If the text matches more than one node the tool lists the candidates and stops.

## Commands, with exact examples

Every command ends with a "Records used" line. Copy it into any draft (the AI use policy requires it).

### Looking around

```
python graph/query.py -h
python graph/query.py stats
python graph/query.py find kiran
python graph/query.py find vml --type customer_code
python graph/query.py node SO-2211
python graph/query.py neighbours ZX-9 --depth 2
python graph/query.py neighbours GRP-VAYUNA --depth 2 --types billing_entity,customer_code,crm_account
python graph/query.py path SUP-ZENITH GRP-VAYUNA
```

- `neighbours` lists everything linked to a node, in either direction, out to `--depth` steps. `--types` limits what is shown.
- `path` gives the shortest chain of links between two nodes (how a supplier reaches a customer, for example).

### Customers and revenue

```
python graph/query.py customers
python graph/query.py customers --active-only
python graph/query.py revenue --by group
python graph/query.py revenue --by group --top 5
python graph/query.py revenue --by entity
python graph/query.py revenue --by code
```

- `customers`: the 14 customers with member companies, codes, net sales, share of Revenue, active flag, account manager and key-account flag.
- `revenue --by group` is the only view to use for the bank's 40% test. The entity and code views are for detail.

### Receivables ageing, under either meaning of overdue

```
python graph/query.py ageing
python graph/query.py ageing --definition bank --by invoice --overdue-only
python graph/query.py ageing --definition collections --by entity
python graph/query.py ageing --customer GRP-VAYUNA --by entity
python graph/query.py ageing --as-of 2026-12-31 --definition bank --overdue-only
```

- `--definition bank`: unpaid and more than 90 days from the invoice date. Use for covenants.
- `--definition collections`: unpaid and past the due date (invoice date + 45 days). Use for chasing payment.
- `--definition both` (the default) shows both side by side.
- `--as-of` for a future date assumes nothing more is paid and nothing new is invoiced; the tool says so.

### Stock, available to promise, allocation

```
python graph/query.py atp
python graph/query.py atp AS-440
python graph/query.py allocate AS-440
python graph/query.py allocate AS-440 --ship-date 2027-01-05
python graph/query.py allocate AS-440 --release-hold --ship-date 2027-01-05
python graph/query.py allocate WH-550
python graph/query.py orders --product AS-440
python graph/query.py orders --customer GRP-SAHYA --before 2026-12-31
```

- `atp`: on hand, reserved, quality hold, available to promise, open order quantity, and how much of it stock does not cover.
- `allocate`: shares available-to-promise stock among open orders strictly by promised date, allowing part shipments. An order with status "Allocated" keeps its reserved stock. `--ship-date` is the first date new production can ship; the tool then gives days late and the net value that is late. `--release-hold` is a what-if that counts quality-hold stock as available.
- If stock runs out among orders with the same promised date the tool says so: the owners have not decided the tie-break.

### Supply risk and supplier delays

```
python graph/query.py impact SUP-KIRAN
python graph/query.py impact ZX-9
python graph/query.py impact AS-440
python graph/query.py single-source
python graph/query.py po
python graph/query.py delay PO-5512 --process-days 7
python graph/query.py delay PO-5512 --process-days 7 --alt-price 622.2 --alt-moq 1000
python graph/query.py delay PO-5512 --process-days 7 --release-hold
python graph/query.py delay PO-5512 --process-days 7 --arrival 2026-12-22
```

- `impact <supplier or component>`: everything downstream: components, whether each is single source, open purchase orders, products, open sales orders and the customers behind them. This is exposure, not lateness. `impact <product>` shows the same from the product upward.
- `single-source`: components with only one supplier that may be ordered from.
- `po`: open purchase orders with value, the approver level the delegation of authority requires, the ERP due date and the effective due date.
- `delay <PO>`: the full working for a late purchase order: the effective due date, the earliest ship date (`--process-days` after receipt; 7 for AS-440 per `sources/19_production_notes.md`), the allocation of existing stock, which orders are late, by how many days, the net value, who must call each customer, and the alternates. `--alt-price` and `--alt-moq` cost the shortfall at a quoted price (Lumen's quote of 30 November 2026 is 22% above Rs 510 = Rs 622.20, minimum 1,000). `--arrival` tests a different arrival date.

### Approvals

```
python graph/query.py approver --value 2560000
python graph/query.py approver --qty 1000 --price 622.2 --supplier SUP-LUMEN --component ZX-9
python graph/query.py approver --value 100000 --supplier SUP-VINDHYA --component CA-21
```

Gives the approver for an order value before GST under the April 2026 delegation of authority and, if a supplier and component are named, whether the supplier's status allows an order at all.

### Bank covenants

```
python graph/query.py covenants
python graph/query.py covenants --as-of 2026-12-31
```

Tests leverage, customer concentration and overdue receivables with the bank's definitions, shows the working, and names the records used. `--as-of` moves only the receivables test.

## Limits of the graph

- It holds what the source files hold. Anything listed in `../ontology.md` section 6 is not in it.
- Production capacity is not modelled. "Short" in `allocate` means not covered by finished stock today.
- A ship date computed by `delay` is not a date confirmed by production and must not be quoted to a customer.
- Invoices link to billing entities only; an invoice cannot be traced to an order or a product.
- Payment status is as in the ledger extract; payment dates are not known.
