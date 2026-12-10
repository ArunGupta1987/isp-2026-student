# Reserve projects: five ready-to-build agentic finance products

**For teams that have not found their own project by the end of Session 2.** Each one fits the whole course: synthetic data in the starter's real Indian formats (Session 5), cited documents and a tamper-proof record (Session 6), tests and evaluations (Session 7), screens with approve or override (Session 9), and a pilot plan (Session 12). In every one, **the AI reads and proposes, code enforces the rules, and a named person decides.**

**1. Working-capital renewal assistant** (lending)

- **User:** a credit analyst at an NBFC renewing a small business's cash-credit limit each year.
- **The agent:** compares GST returns, bank-account flows and the promoter's credit report; drafts a renewal note with cited evidence and three questions for the borrower.
- **Code enforces:** limit and ratio rules, missing months flagged, no figure without a source.
- **A person decides:** renew, reduce or refer the limit. **Data:** GST returns, bank account (Account Aggregator), credit report.

**2. Collections priority planner** (collections)

- **User:** a collections manager with hundreds of overdue small loans.
- **The agent:** ranks overdue accounts by risk and likely cause (a missed payment, falling account balance, new loans elsewhere) and drafts a respectful call script for each.
- **Code enforces:** RBI fair-practice rules (calling hours, no threats, no contact with third parties); the agent never contacts a borrower itself.
- **A person decides:** who is called and what is offered. **Data:** loan payments, bank account, credit report.

**3. Small-business onboarding checker** (KYC)

- **User:** a branch officer opening accounts for small businesses.
- **The agent:** reads the application documents and checks them against PAN, GSTIN and registration records; lists mismatches with citations.
- **Code enforces:** identifier formats and checksums, expired or mismatched documents never marked "verified", personal data hidden before any AI call.
- **A person decides:** approve, ask for more documents, or reject. **Data:** PAN and GSTIN verification, made-up application documents.

**4. Suspicious-transaction review assistant** (anti-money-laundering)

- **User:** a compliance officer reviewing alerts on business accounts.
- **The agent:** looks for patterns (many deposits just below reporting limits, money going round between related firms, sudden new payers) and drafts the case narrative with cited transactions.
- **Code enforces:** the alert thresholds, every quoted transaction checked to exist, a full audit trail.
- **A person decides:** close the alert or file a report with FIU-India. **Data:** bank account flows, GSTIN records of payers.

**5. Invoice-financing verifier** (trade and supply-chain finance)

- **User:** a credit officer at a lender that pays suppliers early against their invoices.
- **The agent:** checks each invoice against the supplier's GST returns, the buyer's GSTIN and past payments; flags duplicates, inflated amounts or a buyer that does not match.
- **Code enforces:** no invoice financed twice, amounts within the supplier's declared sales, GSTIN checks.
- **A person decides:** finance, finance part, or decline. **Data:** GST returns, GSTIN verification, payment records, made-up invoices.

**Choosing one:** score it with the six questions in the Session 2 Afternoon Guide (Step 2), then rename your repository and write your problem brief as usual. Two teams may pick the same reserve project; each builds its own version.
