# Ontology of Tarang Auto Components Ltd

This file is the schema and the semantics of the firm's knowledge base: what kinds of things exist, how they are identified and linked, what the firm's words mean, which record is the authority for which fact, and who may do what. It holds no instance data, except where a decision of the owners is about named instances (the customer groups in section 1.2).

Basis: the 21 files in `sources/` and the owners' answers in `owner_decisions.md` (CFO and Head of Sales, 1 December 2026). Where the two conflict, the owners' decision wins and is marked **[decided]**. The case date ("today") is 1 December 2026. Anything not in the sources or the decisions is listed in section 6 as not known; it must not be filled in.

---

## 1. Object types

Each object type has one identifying key. Use the key, never the display name, to join records.

### 1.1 Customer side

| Object type | What it is | Identifying key | Properties | Comes from |
|---|---|---|---|---|
| **CustomerGroup** (= "customer") | One or more companies under common ownership or control. **[decided]** This is what the firm and the bank mean by one customer. A billing entity that is in no named group is a group of one. | group id (group name) | name; basis of grouping; active (derived); net sales (derived roll-up) | `owner_decisions.md` decision 1 |
| **BillingEntity** | The legal company that is invoiced. | legal name exactly as in the ERP `bill_to_entity` column | legal name | ERP customer master; receivables ledger |
| **CustomerCode** | An ERP account for a plant, division or site of a billing entity. Several codes can bill to one entity. | `cust_code` (e.g. C-101) | ERP short name; GSTIN; city; net sales FY 2025-26 (Rs lakh, net of GST); last order date | ERP customer master; ERP sales file |
| **CRMAccount** | A sales-team record of a relationship, at company level. Has no code. | `account_name` | status (not maintained **[decided]**); account manager; key account flag (Yes/No); notes | CRM |
| **Person** | A named employee. | name | department | CRM, mailbox |
| **Role** | A position that holds authority (Head of Procurement, CFO, Managing Director, Head of Quality, Head of Sales, account manager). | role title | authority held (see section 5) | delegation of authority; SOP |

### 1.2 Customer groups named by the owners **[decided]**

| CustomerGroup | Member billing entities (ERP codes) | Basis stated by the owners |
|---|---|---|
| Vayuna group | Vayuna Mobility Holdings Ltd (C-101 VML Pune, C-102 VML Chennai); Meruva EV Pvt Ltd (C-107); Arka Mobility Pvt Ltd (C-118) | "Meruva is wholly owned by Vayuna. Arka Mobility is a joint venture that Vayuna controls (60%)." |
| Kestrel group | Kestrel Auto Ancillary Pvt Ltd (C-112); KAA Exports Pvt Ltd (C-113) | "KAA Exports is the export arm of Kestrel Auto Ancillary: same owners." |
| Sahya group | Sahya Bus Corporation Ltd (C-104, C-108); Solaris Bus Body Pvt Ltd (C-124) | "Solaris Bus Body was bought by Sahya Bus Corporation in June 2026." |

Every other billing entity is its own customer. "Two ERP codes that bill to the same company are the same customer."

### 1.3 Product and supply side

| Object type | What it is | Identifying key | Properties | Comes from |
|---|---|---|---|---|
| **Product** | A finished item the firm sells. | item code (e.g. AS-440) | name | bill of materials |
| **Component** | A bought-in part or material used to make a product. | item code (e.g. ZX-9) | name | bill of materials |
| **Supplier** | A company that supplies, or may supply, a component. | supplier name as in the approved vendor list | name | approved vendor list |
| **InventoryPosition** | The ERP stock record of one item on one date. | item code + as-of date | on hand; reserved; quality hold; available to promise (derived: on hand - reserved - quality hold) **[decided]** | ERP inventory report |
| **StockCount** | A physical count of one product by Stores. A monthly check; **not** the authority **[decided]**. | item code + count date | counted quantity; counted by | stores count sheet |
| **SupplierNotice** | A written message from a supplier that changes the delivery date of a purchase order. The latest one overrides the PO due date **[decided]**. | PO number + notice date | new delivery date; quantity covered; whether superseded by a later notice | mailbox |

### 1.4 Transactions

| Object type | What it is | Identifying key | Properties | Comes from |
|---|---|---|---|---|
| **SalesOrder** | A customer's open order for one product. | `so_no` | quantity; unit price net of GST (Rs); net value (derived); promised date; status (Open, Allocated) | ERP open sales orders |
| **Invoice** | A bill raised on a billing entity. | `invoice_no` | invoice date; amount **including GST** (Rs lakh); status (Open, Paid); terms (days); due date (derived: invoice date + terms) | receivables ledger |
| **PurchaseOrder** | An open order placed on a supplier for one component. | `po_no` | quantity; unit price (Rs); value before GST (derived); ERP due date; effective due date (derived, see glossary); approver level (derived from value) | open purchase orders |

### 1.5 Bank and governance

| Object type | What it is | Identifying key | Properties | Comes from |
|---|---|---|---|---|
| **Facility** | A loan agreement with a lender. | lender + document date | facility amounts; whether in force | 2025 summary of terms (in force); 2023 sanction letter (superseded) |
| **Covenant** | A financial test the bank applies on the last day of each quarter. | covenant name | formula; limit; the bank's defined terms; test dates; reporting deadline (30 days) | 2025 summary of terms |
| **FinancialFact** | An audited figure for a financial year. | item + financial year | amount (Rs lakh) | audited financial statements |
| **Policy** | A standing internal rule. | title + approval date | whether in force; what it governs | delegation of authority (April 2026 in force); late-delivery SOP; AI use policy |
| **SourceDocument** | Any file in `sources/`, or `owner_decisions.md`. | file name | date; status (in force / superseded / not the authority) | the files |

---

## 2. Link types

Direction is "from -> to". Cardinality is written from the "from" side.

| Link | From -> To | Cardinality | Properties | Meaning |
|---|---|---|---|---|
| BILLS_TO | CustomerCode -> BillingEntity | many to one | | Orders under this code are invoiced to this legal company |
| MEMBER_OF | BillingEntity -> CustomerGroup | many to one | basis | This company is part of this customer **[decided]** |
| CRM_FOR | CRMAccount -> BillingEntity | one to one | basis: matched by name | The CRM account describes this company. There is no shared key; the match is by name |
| MANAGED_BY | CRMAccount -> Person | many to one | | The account manager |
| PLACED_BY | SalesOrder -> CustomerCode | many to one | | Who ordered |
| ORDERS_PRODUCT | SalesOrder -> Product | many to one | | What was ordered (one product per order) |
| BILLED_TO | Invoice -> BillingEntity | many to one | | Who owes the money. Invoices do not link to a customer code, a sales order or a product |
| USES_COMPONENT | Product -> Component | many to many | quantity per unit | Bill of materials |
| SUPPLIES | Supplier -> Component | many to many | status (Primary / Approved alternate / Under evaluation); unit price; lead time in days | Approved vendor list |
| PLACED_WITH | PurchaseOrder -> Supplier | many to one | | |
| ORDERS_COMPONENT | PurchaseOrder -> Component | many to one | | |
| STOCK_OF | InventoryPosition -> Product or Component | one to one per date | | |
| COUNT_OF | StockCount -> Product | one to one per date | | |
| REVISES | SupplierNotice -> PurchaseOrder | many to one | | The notice changes this order's delivery date |
| TESTED_UNDER | Covenant -> Facility | many to one | | |

Useful paths:
- Customer of an order: SalesOrder -PLACED_BY-> CustomerCode -BILLS_TO-> BillingEntity -MEMBER_OF-> CustomerGroup.
- Customer of an invoice: Invoice -BILLED_TO-> BillingEntity -MEMBER_OF-> CustomerGroup.
- Who to call: CustomerCode -BILLS_TO-> BillingEntity <-CRM_FOR- CRMAccount -MANAGED_BY-> Person.
- Downstream of a supplier: Supplier -SUPPLIES-> Component <-USES_COMPONENT- Product <-ORDERS_PRODUCT- SalesOrder -> ... -> CustomerGroup.
- Supply of a product: Product -USES_COMPONENT-> Component <-ORDERS_COMPONENT- PurchaseOrder <-REVISES- SupplierNotice.

---

## 3. Glossary

Where a word has more than one meaning, the table says which meaning applies where. **[decided]** marks a definition given by the owners.

| Term | Exact definition | Applies when |
|---|---|---|
| **Customer** | A customer group: companies under common ownership count as one customer, and ERP codes that bill to the same company are the same customer. **[decided]** | Always: counting customers, concentration, revenue by customer, the bank |
| **Customer code** | An ERP account (C-nnn). Not a customer. | Only as a key for orders and sales records |
| **Billing entity** | The legal company invoiced. Not necessarily a whole customer. | Only as the key for invoices |
| **Affiliate** | Bank definition: "any company that controls, is controlled by, or is under common control with the customer". Members of one customer group are affiliates of each other. | Covenant 2 |
| **Active customer** | A customer with at least one order in the last 12 months. **[decided]** Read from the ERP last order date. The CRM status field is not maintained and must not be used. **[decided]** | Any count of active customers |
| **Key account** | An account whose CRM key account flag is "Yes". The late-delivery SOP uses the term without defining it; that the SOP means the CRM flag is not confirmed (section 6). | Late-delivery SOP |
| **Revenue** | Revenue from operations, net of GST, from the ERP and the audited accounts. **[decided]** For the bank: for the last completed financial year, as per the audited accounts. | Always. Any figure given outside the company. All covenants |
| **Gross billing** ("billing") | Invoiced value including GST, as quoted in the management deck. Internal only; "not to be used outside the company". **[decided]** | Never for the bank, covenants or external use |
| **Net sales** | The ERP column of sales net of GST by customer code. Adds up to Revenue. | Revenue by customer |
| **EBITDA** | Earnings before interest, tax, depreciation and amortisation as per the audited accounts, with no adjustments. **[decided]** for the bank. | Covenant 1; anything external |
| **Adjusted EBITDA** | EBITDA with one-off costs added back. An internal number. **[decided]** | Internal discussion only; never for the bank |
| **Total Debt** | Bank definition: "all outstanding borrowings, including the cash credit drawn". | Covenant 1 |
| **Unpaid receivables** | The total of invoices with status Open in the receivables ledger, including GST. | Covenant 3 (denominator); collections |
| **Overdue (bank)** = "Overdue Receivables" | Unpaid invoices outstanding for more than 90 days from the **invoice date**. **[decided]**: use this meaning for anything about covenants. | Covenant 3; anything said to or about the bank |
| **Overdue (collections)** | Unpaid and past the **due date**. **[decided]** Due date = invoice date + payment terms (45 days on every invoice in the ledger). | Chasing payment; internal collections reports |
| **Due date (invoice)** | Invoice date plus the terms on the invoice. | Collections |
| **On hand** | Quantity physically held, per the ERP inventory report. Includes reserved and quality-hold stock. | Stock |
| **Reserved** | On-hand stock already set aside for a specific sales order. | Stock |
| **Quality hold** | On-hand stock that may not be shipped until QA clears it. | Stock |
| **Available to promise (ATP)** | On hand, minus reserved, minus quality hold. **[decided]** | Any statement of what stock can be promised or allocated |
| **Stock count** | The Stores monthly physical count. A check, usually out of date; not the authority. **[decided]** | Never for available stock |
| **Allocation rule** | Scarce stock is allocated strictly in order of promised date; part shipments are allowed. **[decided]** | Whenever open orders for an item exceed available to promise |
| **Part shipment** | Shipping part of an order's quantity now and the rest later. Allowed. **[decided]** | Allocation |
| **Promised date** | The delivery date on the sales order. | Allocation; lateness |
| **Late (order)** | An order, or the unshipped part of it, whose earliest possible ship date is after its promised date. Days late = earliest ship date minus promised date. | Supplier delays |
| **ERP due date (PO)** | The due date recorded on the purchase order in the ERP. | Only when no later supplier notice exists |
| **Effective due date (PO)** | The supplier's latest written notice of a new delivery date; it overrides the ERP due date until the ERP is updated. **[decided]** If there is no notice, the ERP due date. | All planning |
| **Order value (PO)** | Quantity x unit price, before GST. | Approval thresholds |
| **Primary / Approved alternate / Under evaluation** | Status of a supplier for a component in the approved vendor list. Orders may be placed only with Primary or Approved alternate. Under evaluation needs a quality audit and the Head of Quality's approval before any order. | Purchasing |
| **Single source** | A component with only one supplier that may be ordered from (Primary or Approved alternate). | Supply risk |
| **Test date** | The last day of each quarter (31 March, 30 June, 30 September, 31 December). Covenants are tested then and reported within 30 days. | Covenants |
| **Financial year (FY)** | 1 April to 31 March. FY 2025-26 ended 31 March 2026 and is the last completed, audited year. | Revenue, EBITDA |
| **Lakh / crore** | 1 lakh = 100,000. 1 crore = 100 lakh. | All money |
| **In force / superseded** | In force: the 2025 loan terms and the April 2026 delegation of authority. Superseded: the 2023 sanction letter and the June 2024 delegation of authority, "kept only for the record". **[decided]** | Any question about covenants or approval limits |

---

## 4. Source-of-truth rules

For each fact, one record is the authority. Other records that mention the fact are not to be used for it.

| Fact | Authority | Not the authority | Basis |
|---|---|---|---|
| Who is one customer (group membership) | `owner_decisions.md`, decision 1 | CRM accounts; ERP codes; billing entities taken singly; the management deck | **[decided]** |
| Which code bills to which legal company; GSTIN; city | ERP customer master | CRM names; names in emails | only source |
| Revenue, total | Audited accounts (net of GST) | Management deck ("billing") | **[decided]** |
| Revenue by customer | ERP net sales by code, rolled up to the customer group | Management deck percentages | **[decided]** |
| EBITDA for the bank | Audited accounts | Management deck (adjusted EBITDA) | **[decided]** |
| Debt balances | Audited accounts (as at 31 March 2026 only) | Facility limits in the loan documents | only source |
| Covenant limits and definitions | Summary of terms dated 3 March 2025 | Sanction letter 2023 | **[decided]**; also stated in the 2025 document |
| Whether a customer is active | ERP orders (last order date) | CRM status field | **[decided]** |
| Account manager; key account flag | CRM | | only source |
| Stock on hand, reserved, quality hold | ERP inventory report | Stores count sheet; management deck | **[decided]** |
| Open sales orders, quantities, net prices, promised dates | ERP open sales orders | Emails | only source |
| Unpaid invoices and their dates | Receivables ledger (amounts include GST) | Payment advice emails (no amounts) | only source; whether it is up to date is not known |
| Bill of materials | Bill of materials file | | only source |
| Which suppliers may be ordered from; price; lead time | Approved vendor list | Supplier emails | delegation of authority |
| Delivery date of a purchase order | The supplier's latest written notice, until the ERP is updated; otherwise the ERP due date | An earlier notice; the ERP due date once a later notice exists | **[decided]** |
| Purchase and sales order approval limits | Delegation of authority, April 2026 | June 2024 version | **[decided]** |
| How to tell a customer about a late delivery | Customer communication SOP | | only source |
| What an AI assistant may do | AI use policy, September 2026 | | only source |
| Production status and process times | Production planning notes | | only source |
| Board-level facts (supplier approvals, certificates sent) | Board minutes | | only source |

General rules:
1. A decision of the owners overrides any source.
2. A document that says it replaces an earlier one overrides it.
3. Between two notices from the same sender on the same matter, the later one wins.
4. The management deck (prepared by the sales team) is not the authority for any figure.
5. Routine mailbox items (payment advice, debit notes, delivery reminders, sample approvals, rate requests) are weak evidence and never override a system record.
6. If no authority exists for a fact, the fact is not known.

---

## 5. Action types

For every action: an AI assistant may read the data it has been given and may prepare a draft; it may never release a purchase order, make or approve a payment, or send any message to a customer, a supplier or the bank. Every draft must say which records it used. (AI use policy, September 2026.)

| Action | Who may do it | Preconditions | Approval thresholds | AI assistant may | AI assistant may not |
|---|---|---|---|---|---|
| **Release a purchase order** | The approver for the order value | Supplier status for that component is Primary or Approved alternate | Order value before GST: up to Rs 5 lakh, Head of Procurement; above Rs 5 lakh and up to Rs 25 lakh, CFO; above Rs 25 lakh, Managing Director with a note to the Board | Draft the order; work out value and approver; check supplier status | Release the order; send it to the supplier |
| **Order from a supplier "Under evaluation"** | Nobody, until approved | A quality audit, then the approval of the Head of Quality; after that the normal thresholds apply | as above | State that the supplier may not be used yet | Draft an order as if it could be placed |
| **Change a promised date on a sales order** | The account manager | Production has confirmed the new date | none stated | Work out which orders are late and by how much; propose dates, marked "not confirmed by production" | State a new date to a customer; treat a computed date as confirmed. Whether it may change the ERP record is not known |
| **Cancel a confirmed sales order** | Head of Sales | none stated | none stated | Prepare the case | Cancel; tell the customer |
| **Agree a price change on a sales order** | Head of Sales | none stated | none stated | Prepare the figures | Agree or quote a price |
| **Allocate scarce stock** | Not stated who | Open orders exceed available to promise | Rule: strictly in order of promised date; part shipments allowed **[decided]** | Compute the allocation by the rule and show it | Depart from the rule; release a shipment |
| **Tell a customer about a late delivery** | The account manager, by phone to the customer's buyer, before anything in writing | For a key account, the Head of Sales is informed before the call. Never quote a date production has not confirmed | Written confirmation with the new date within one working day of the call | Draft a call note and the written confirmation, for the account manager to send | Send anything to the customer |
| **Send a message to a supplier** (chase, accept a quote, change an order) | A named employee with authority (Procurement) | | Any resulting order follows the purchase order thresholds | Draft the message | Send it |
| **Release stock from quality hold** | QA | QA has cleared the lot | | Show the effect on available to promise | Treat held stock as available |
| **Report covenants to the bank** | A named employee with authority; the CFO confirmed to the Board that the September certificate was sent | Tested on the last day of each quarter with the bank's definitions | Report within 30 days of the test date | Compute each covenant with the bank's definitions; draft the certificate | Send anything to the bank |
| **Notify the bank of a covenant breach** | A named employee with authority (the role is not stated) | The Company has become aware of a breach | Within 5 working days of becoming aware | Flag the breach to the CFO at once, with the figures and records; draft the notice | Send the notice; decide that a breach need not be reported |
| **Make or approve a payment** | A named employee with authority (roles and limits not stated) | | not stated | Prepare supporting analysis | Make or approve any payment |
| **Change a customer's credit limit** | Not stated | Not stated | Not stated | Prepare an analysis at customer group level | Change or promise a limit |
| **Agree a supplier price change** | Not stated ("to be discussed in the sourcing review") | Not stated | Not stated | Prepare the cost effect | Agree a price |
| **Update the ERP due date of a purchase order** | Not stated | A supplier's written notice | | Use the latest notice as the effective due date; point out that the ERP is not updated | Whether it may change the ERP is not known |
| **Use a figure outside the company** | Anyone speaking for the firm | The figure is Revenue net of GST and audited EBITDA, not gross billing or adjusted EBITDA **[decided]** | | Use only the authorised figures in any draft for outsiders | Quote management deck figures in a draft for the bank, a customer or a supplier |

---

## 6. What is still not known

Record these as "not known". Do not fill them in.

**People and authority**
- The names of the CFO, Managing Director, Head of Sales, Head of Procurement and Head of Quality.
- Who approves credit limits, payments and supplier price changes, and the limits.
- Who carries out a stock allocation and releases a shipment.
- Who signs and sends covenant certificates and breach notices.
- Whether an AI assistant may change records in the ERP or CRM.

**Customers**
- Whether "Vayuna Motors Ltd" (CRM) and "Vayuna Mobility Holdings Ltd" (ERP) are one legal company; which Vayuna company owns Meruva and the 60% of Arka; from what date.
- Whether any customers besides the three named groups are related.
- Whether "key account" in the SOP means the CRM flag, and whether a group is a key account when one member is.
- The "five segments" and the "nineteen active accounts" of the management deck.
- Why routine emails mention Nimbus; why Halcyon has 2026 invoices with a last order date of September 2025.
- Credit limits, and whether they are per company or per group.
- Contract terms: late-delivery penalties; whether customers must approve a change of component.

**Bank**
- Whether the Company is treated as aware of a breach before the next test date, and whether the bank has been told.
- The contents and customer basis of the September 2026 certificate.
- Debt balances after 31 March 2026; whether Total Debt includes anything besides the term loan and cash credit.
- Whether Solaris's sales before June 2026 count with Sahya's.

**Receivables**
- Whether the ledger is up to date; payment dates; unreconciled remittances; disputed invoices; invoices before June 2026.
- Whether payment terms run from the invoice date or from delivery.

**Supply and production**
- Lumen's price on file, lead time and delivery date; whether Quality's records confirm LS-9 as a drop-in for ZX-9.
- When QA will decide on AS-440 lot 44-B.
- Whether the "7 days" of assembly and test are calendar or working days; output per day; production plans and capacities for any product.
- Stock of components with no row in the ERP inventory report.
- Whether the Vindhya Castings audit has been done.
- Whether any supplier rate revision has been agreed.
- How ties are broken when two orders have the same promised date.
- The meaning of the order statuses "Open" and "Allocated", and when an order is "confirmed".
