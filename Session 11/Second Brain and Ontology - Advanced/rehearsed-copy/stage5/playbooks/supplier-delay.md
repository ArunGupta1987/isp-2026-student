# Playbook: a supplier is late

Use this when a supplier says a purchase order will arrive late, or a component has run out. The aim is a short brief for Procurement, Planning and Sales: which customer orders are late, by how many days, how much money, what may be done, and who must approve. Run every command from the top folder. You prepare the brief and drafts only; people act.

## Steps

1. **Fix the delivery date.** Run `python graph/query.py po`. Use the *effective due date*: the supplier's latest written notice overrides the ERP due date until the ERP is updated (owners' decision 8). If a new notice has arrived and is not yet in the graph, file it (see `CLAUDE.md` section 5), rebuild, and run the command again. Quote the notice (sender, date) in the brief and note that the ERP is not updated.

2. **Trace what the component feeds.** Run `python graph/query.py impact <component>` (for example `impact ZX-9`). Note: the products that use it, quantity per unit, component stock on hand, other suppliers and their status, and the open sales orders downstream.

3. **Get the process time.** Look in `sources/19_production_notes.md` (and the product's wiki page) for the days between receiving the component and shipping finished goods. For AS-440 it is 7 days. If the notes give none, the ship date is not known: say so and stop at exposure. The days are counted as calendar days; whether they are working days is not known.

4. **Work out who is late, by how much, and the money.** Run
   `python graph/query.py delay <PO> --process-days <N>`
   (for example `delay PO-5512 --process-days 7`). The tool:
   - takes available to promise = on hand - reserved - quality hold (decision 5);
   - leaves reserved stock with the order it is reserved for;
   - allocates the rest strictly by promised date, with part shipments (decision 6);
   - sets the earliest ship date of new production = effective due date + process days;
   - marks an order late if the part of it not covered by stock ships after its promised date, and gives days late and net value.
   Report: late orders, late units, days late for each, late net value (net of GST), and the split by customer group. Do not report the whole order as late when part ships from stock.

5. **Check the what-ifs that are real options.**
   - Quality hold released: add `--release-hold`. Only QA can release it; when QA will decide may be not known.
   - A different arrival date: add `--arrival YYYY-MM-DD`.
   - If stock runs out among orders with the same promised date, the tool says so. The tie-break is not decided: report it as not known.

6. **List the permitted responses, each with who may do it** (`ontology.md` section 5):

   | Response | Who | Conditions and approval |
   |---|---|---|
   | Part-ship from available stock in promised-date order | Not stated who releases a shipment | Allocation rule, decision 6 |
   | Buy from another supplier | Procurement raises; approver by order value before GST: up to Rs 5 lakh Head of Procurement; above Rs 5 lakh and up to Rs 25 lakh CFO; above Rs 25 lakh Managing Director with a note to the Board | Supplier status must be Primary or Approved alternate. "Under evaluation" = no order until a quality audit and the Head of Quality's approval |
   | Change the promised date | The account manager | Production must confirm the new date first |
   | Tell the customer | The account manager, by phone first | Follow `playbooks/customer-communication.md` |
   | Cancel an order, or agree a price change | Head of Sales | |
   | Chase or negotiate with the late supplier | A named employee in Procurement | You draft; you do not send |

7. **Cost the alternate.** Take the shortfall quantity from step 4 ("needed to build every unit not covered by stock"). If an alternate has quoted, run
   `python graph/query.py delay <PO> --process-days <N> --alt-price <price> --alt-moq <minimum>`
   or `python graph/query.py approver --qty <q> --price <p> --supplier <name> --component <code>`.
   Report the order value before GST, the approver, the extra cost against the current price, and the supplier's status. If the alternate's delivery date or lead time is not on file, say the benefit is **not known** until it is: do not assume it arrives sooner.

8. **Say what is not known.** Typically: whether production has confirmed the computed ship date; daily output; contract penalties for late delivery; whether the customer accepts a part shipment or a substitute component; the alternate's delivery date; whether the late supplier can part-ship; what has already been done.

9. **Write the brief** in this order: the answer in two lines; the table of late orders; the money; the permitted responses with approvers; what is not known; then "Records used:" (copy the tool's line and add any documents you read). Mark the ship date "computed, not confirmed by production".

10. **Prepare drafts if asked**, each headed "DRAFT, for <role> to review and send/release": a purchase order to the alternate, a note to the late supplier, call notes for the account managers. Never state that anything has been sent, ordered or agreed.

## Check before you finish

- Delivery date taken from the latest supplier notice, not the ERP.
- Stock figure is available to promise, not on hand, not the stores count.
- Customers named as groups; account manager and key-account flag given for each late order.
- Every action has a named role and approval.
- No date presented to a customer as firm.
