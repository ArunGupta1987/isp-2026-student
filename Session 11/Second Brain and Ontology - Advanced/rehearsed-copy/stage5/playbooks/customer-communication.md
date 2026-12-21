# Playbook: telling a customer about a late delivery

Use this when a customer has to be told that an order will be late, or when asked to draft a message to a customer. The rule is the firm's standard operating procedure (`sources/15_customer_communication_sop.md`), the delegation of authority (`sources/14_delegation_of_authority.md`) and the AI use policy (`sources/16_ai_use_policy.md`).

**You never contact a customer.** You prepare a call note and a draft written confirmation for the account manager. Only the account manager speaks to or writes to the customer.

## The procedure the people follow (SOP)

1. The account manager speaks to the customer's buyer **by phone before anything is sent in writing**.
2. For a **key account**, the Head of Sales is informed **before the call**.
3. A **written confirmation with the new date** follows within **one working day** of the call.
4. **Never quote a new date that production has not confirmed.**

## Steps for the agent

1. **Establish the facts first.** If the cause is a supplier delay, complete `playbooks/supplier-delay.md` first. You need, for each late order: SO number, customer code, product, quantity, promised date, the quantity that can ship from stock now, the quantity that waits, and the computed ship date.
   Useful commands: `python graph/query.py delay <PO> --process-days <N>`, `python graph/query.py orders --customer <name>`, `python graph/query.py node <SO number>`.

2. **Find who calls, and whether the Head of Sales comes first.** The `delay` output lists the CRM account, account manager and key-account flag for each late order. Otherwise trace it: `python graph/query.py neighbours <customer code> --depth 2 --types billing_entity,crm_account,customer_group`, then `python graph/query.py node <CRM id>`.
   - The account manager is the one on the CRM account of the company that placed the order.
   - Key account = the CRM key account flag is "Yes". If it is, the Head of Sales must be informed before the call. Whether the SOP means exactly this flag, and whether a whole customer group counts when one member is flagged, is not known: when an order belongs to a group with any flagged member, say so and recommend informing the Head of Sales.
   - The names of the customer's buyer and of the Head of Sales are not in the records: write "customer's buyer" and "Head of Sales".

3. **Group by customer.** A customer is a customer group. If several late orders belong to one group (for example Meruva EV and VML Pune are both in the Vayuna group), say so, so that the customer hears one consistent message. Each company's own account manager still makes the call for its orders.

4. **Check the date.** A ship date you computed is **not confirmed by production**. In every draft write the date as "[date to be confirmed by Production before this is used]" unless the user tells you production has confirmed it, and say who told you. Never present a computed date as a commitment.

5. **Check what may be offered.**
   - A part shipment from stock in promised-date order: allowed (owners' decision 6).
   - A new promised date: the account manager may change it, once production confirms.
   - A price change, a discount, compensation, or cancelling the order: only the Head of Sales. Do not offer any of these in a draft.
   - A substitute component: whether the customer must approve it is not known. Do not promise it.
   - Late-delivery penalties in the contract: not known. Do not state that none apply.

6. **Prepare three things**, each headed "DRAFT, for <name of account manager> to review. Not sent."
   - **Internal note to the Head of Sales** (key accounts only): the orders, quantities, days late, cause, what is proposed.
   - **Call note** for the account manager: the facts in order, what can ship now, what waits and why, the date subject to production's confirmation, what may and may not be offered, and questions to ask the buyer (is a part shipment acceptable; which lines matter most).
   - **Written confirmation** to follow within one working day of the call: order numbers, original promised dates, quantities shipping now, quantities to follow, the new date placeholder, a named contact. Plain and factual. No internal detail the customer does not need (other customers' orders, internal stock policy, margins), and no figure from the management deck.

7. **Give the sequence** in your reply: (1) production confirms the date; (2) Head of Sales informed, for key accounts; (3) account manager phones the buyer; (4) written confirmation within one working day; (5) the account manager changes the promised date on the order.

8. **End with "Records used:"** and what is not known.

## Never

- Send, or say you have sent, anything to a customer.
- Put a date in front of a customer that production has not confirmed.
- Write to the customer before the phone call has happened.
- Offer a price change, compensation or cancellation.
- Tell one customer about another customer's orders or allocation.
