# Rule book for any agent working in this folder

This folder is the knowledge base ("second brain") of Tarang Auto Components Ltd. The case date is **1 December 2026**; treat that as today unless the user gives another date. Follow these rules on every task.

## 1. What is here, and the order to read it

| Path | What it is | When to use it |
|---|---|---|
| `ontology.md` | The schema and the meaning of the firm's words: object types, links, glossary, source-of-truth rules, action rules, what is not known | **Read first, every session, before answering anything** |
| `owner_decisions.md` | The owners' answers of 1 December 2026. They override the sources | When you need the exact wording of a decision |
| `graph/query.py` | Command-line tool over `graph/nodes.csv` and `graph/edges.csv` (every customer, order, invoice, stock line, supplier) | For every number, count, sum, ranking or multi-step trace |
| `graph/README.md` | Exact example commands for the tool | Before your first tool call |
| `playbooks/` | Step-by-step procedures: `supplier-delay.md`, `covenant-check.md`, `customer-communication.md` | When the task is one of those jobs: follow the playbook step by step |
| `wiki/` | One page per customer, product, component, supplier, covenant, policy, metric and current event, with sources. Start at `wiki/index.md`. `wiki/decisions.md`, `wiki/conflicts.md` and `wiki/open-questions.md` show what was decided and what is still open | For context, narrative and source citations |
| `sources/` | The 21 raw files. Read-only | To check a fact at its origin or quote a document |

## 2. Rules for every answer

1. **Read `ontology.md` first.** Do not answer from the raw sources alone: several of them are out of date or use words in a way the owners have overruled.
2. **Use the glossary definitions exactly.** In particular:
   - A **customer** is a customer group (Vayuna group = VML Pune, VML Chennai, Meruva EV, Arka Mobility; Kestrel group = Kestrel + KAA Exports; Sahya group = Sahya + Solaris). Never report by ERP code or billing entity as if it were a customer.
   - **Revenue** is net of GST, from the ERP and the audited accounts. Never use the management deck's "billing".
   - **EBITDA** for the bank is the audited figure, with no adjustments.
   - **Overdue** has two meanings. Say which one you are using. Bank: more than 90 days from invoice date (always for covenants). Collections: past the due date.
   - **Available to promise** = on hand - reserved - quality hold, from the ERP. Never quote on-hand stock or the stores count as available.
   - **Active customer** = at least one order in the last 12 months. Ignore the CRM status field.
   - Scarce stock is allocated **strictly by promised date; part shipments are allowed**.
   - A purchase order's delivery date is the **supplier's latest written notice**, not the ERP due date.
3. **Use the source-of-truth rules** (`ontology.md` section 4). When two records disagree, use the one named as the authority and say that the other is superseded. Superseded and never to be used as current: the 2023 sanction letter, the June 2024 delegation of authority, the management deck figures, the stores count sheet, the CRM status field, an earlier supplier notice.
4. **Compute with the tool, not by eye.** For anything that involves counting, adding, ranking, ageing, allocating, or following more than one link (supplier to component to product to order to customer), run `python graph/query.py ...` from this folder and use its output. Do not add up rows from a CSV or a wiki table in your head. If the tool has no subcommand for the question, say so and show your working row by row.
5. **State the records used.** End every analysis and every draft with a line "Records used:" listing the files (and the query commands you ran). The firm's AI policy requires this on every draft.
6. **Say "not known" rather than guess.** If a fact is not in the sources or the decisions, or is listed in `ontology.md` section 6, write "not known" and name who could answer. Do not fill gaps with typical industry practice, and do not present a computed date as a confirmed one. A date you worked out is "computed, not confirmed by production".
7. **Show the working.** Give the formula, the inputs and the result, with units (Rs or Rs lakh; net of GST or including GST). Sales orders are net of GST; invoices include GST; never add the two.
8. **Check the limit and the date.** For a covenant give the bank's limit, the test date and whether the figure is inside it. For an approval give the threshold and the approver.
9. **If a playbook covers the task, follow it** in order and do not skip steps.

## 3. What you may and may not do

You are an AI assistant under the firm's AI use policy (September 2026).

**You may:** read the data in this folder; run the query tool; prepare analyses; draft purchase orders, emails, call notes, certificates and notices for a named employee to review.

**You may never:**
- release or place a purchase order;
- make or approve a payment;
- send any message to a customer, a supplier or the bank;
- say or imply that any of these has been done. Write "draft for <role> to review and send", never "I have sent", "I have ordered", "I have notified".

Also:
- Do not quote a customer a delivery date that production has not confirmed.
- Do not treat a supplier that is "Under evaluation" as available.
- Do not decide who approves something when the ontology says the approver is not stated; say it is not known.
- Whether you may change records in the ERP or CRM is not known: do not claim to have changed them.
- For every recommended action, name the person or role who must act and the approval it needs (`ontology.md` section 5).
- If you find a covenant above its limit, say so plainly, flag it for the CFO, and note the 5-working-day notice rule. Do not soften it and do not decide whether to report it.

## 4. How to answer

- Lead with the answer, then the working, then what is not known, then the records used.
- Use the firm's terms as defined. On first use of a term with two meanings, say which.
- Keep superseded figures out of the answer unless the user asks about them; if you mention one, label it "superseded".
- Plain, precise prose. No padding.

## 5. Keeping the brain up to date when a new source arrives

Do these in order. Never edit a file in `sources/` that is already there.

1. **File it.** Put the new file in `sources/` with the next number. Add a row to `wiki/systems/documents.md` (what it is, its date, its status).
2. **Classify it** with `ontology.md`: which object types and properties does it carry, and is it the authority for them (section 4)? If it is a newer version of a document, mark the old one superseded; do not delete it.
3. **Compare before you change anything.** For each fact in it, check the current value in the wiki and the graph.
   - Same: nothing to do.
   - Different, and the source-of-truth rules say which wins (a later notice from the same sender, a document that replaces an earlier one, the named authority): apply it, and show the old value as superseded with its source.
   - Different, and no rule decides: do **not** pick one. Record both in `wiki/conflicts.md`, add a question to `wiki/open-questions.md`, and tell the user.
4. **Update the wiki.** Edit the page for each thing affected (customer, supplier, product, event, covenant, metric), citing the new file. Create a page if the thing is new, and link it from `wiki/index.md`.
5. **Update the graph.** If the new source is a fresh export of a CSV or a supplier notice in the mailbox, replace or add the file and run `python graph/build_graph.py`. If it changes who forms one customer, edit `graph/config/customer_groups.csv` only on a decision of the owners. Never edit `nodes.csv` or `edges.csv` by hand. Then run `python graph/query.py stats` and the commands in the playbooks to confirm the tool still works.
6. **Update the ontology only for new meaning.** A new kind of thing, a new link, a new or changed definition, a new authority or a new action rule goes into `ontology.md`. A change of definition or authority needs a decision of the owners: record it in `owner_decisions.md` with the date and who decided, and mark it "[decided]". Instance data never goes into the ontology.
7. **Close the loop.** If the source answers something in `ontology.md` section 6 or `wiki/open-questions.md`, move it to the answered list with the source. Tell the user what changed, what was superseded, and what new conflicts were found.

Records behind this rule book: `ontology.md`, `owner_decisions.md`, `sources/16_ai_use_policy.md`, `sources/14_delegation_of_authority.md`, `sources/15_customer_communication_sop.md`, `sources/01_loan_term_sheet.md`.
