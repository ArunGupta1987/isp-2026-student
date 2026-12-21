# System: CRM

Page type: system / source. File: `sources/05_crm_accounts.csv` (18 accounts; not dated).

> **Decided by the owners (1 December 2026):** "The CRM status field is not maintained." Do not use CRM status to decide whether a customer is active; use ERP orders in the last 12 months (source: `owner_decisions.md`, decision 4). The CRM remains the only record of account manager and key account flag.

Columns: account name, status (Active or Prospect), account manager, key account (Yes or No), notes.

Things to know:
- The CRM has no customer code and no legal name. Accounts were matched to ERP billing entities in this wiki by reading the names. 17 matches are plain. One is not: CRM "Vayuna Motors Ltd" against ERP billing entity "Vayuna Mobility Holdings Ltd".
- The CRM is the only source of account manager and of the key account flag.
- Status looks unreliable: Varda is "Prospect" although its note says "Converted to customer in 2025" and the ERP shows sales; Nimbus is "Active" with zero ERP sales in FY 2025-26.
- CRM accounts are at the level of the company, not the plant or division (for example one account for both Sahya codes, one for both Vayuna codes).

See [active customers](../metrics/active-customers.md) and [conflicts](../conflicts.md).
