# Contract: `aa_deposit`: bank account data via Account Aggregator

**What it is:** a savings, current or cash-credit account's profile, summary and transactions. The bank shares it through India's Account Aggregator (AA) network after the customer approves consent.
**Source format:** ReBIT AA FI schema DEPOSIT, in the camelCase JSON form used by AA technology providers such as Setu.
**Confidence:** high for fields and enums. The JSON casing and nesting should still be confirmed against the Setu sandbox, which may also show a newer ReBIT schema version 2.0.

## Key fields and what a lender reads from them
| Field | Meaning | What a credit analyst looks for |
|---|---|---|
| `summary.type` | SAVINGS or CURRENT | A business should run through a CURRENT account |
| `summary.facility` | OD (overdraft) or CC (cash credit) | Working-capital borrowing on the account |
| `summary.currentBalance` | Balance as a **string**; negative means drawn on the OD/CC | Utilisation = −balance ÷ `currentODLimit` |
| `summary.currentODLimit` / `drawingLimit` | Sanctioned limit and the amount currently allowed | Utilisation near 100% is a stress signal |
| `transactions.transaction[].type` | CREDIT or DEBIT (the only two values) | Inflows vs outflows by month |
| `.mode` | CASH, ATM, CARD, UPI, FT, OTHERS | A rising share of cash deposits can be a red flag |
| `.narration` | Bank's description, e.g. `NEFT/…/NARMADA FOODS LLP` | Counterparties: concentration, related parties, round-tripping |
| `.currentBalance` | Running balance after the transaction (string) | Bounces, minimum-balance stress, end-of-month window dressing |
| `profile.holders.holder[].pan`, `ckycCompliance` | Account holder's identity | Matches the borrower's PAN? KYC complete? |

## Realism rules when generating
- **Types:** `amount` is a number. `currentBalance`, `currentODLimit` and `drawingLimit` are **strings**. `mobile` is a 10-digit string.
- **Running balance:** each `currentBalance` must equal the previous balance ± `amount`, in timestamp order. Ask Claude to compute balances with code, not "by eye".
- **Transaction timing:** timestamps in IST (`+05:30`) during business hours. Few or no transactions on Sundays. Salaries, rent and EMIs on fixed dates each month.
- **Narrations:** follow Indian bank styles: `UPI/<12-digit ref>/<NAME>`, `NEFT/<ref>/<NAME>`, `RTGS/…`, `CASH DEPOSIT/BRANCH`, `LOAN EMI/…`.
- **Identifiers:** `maskedAccNumber` is X's followed by the last 4 digits. `ifscCode` is 4 letters, then `0`, then 6 characters. `micrCode` is 9 digits, and its first 3 digits are the city code (e.g. 380 = Ahmedabad).
- **Plant signals deliberately:**
  - a counterparty whose share is rising
  - a new payer that is a related party
  - cash deposits replacing UPI payments
  - utilisation creeping toward the limit
  - an EMI that bounces (debit followed by a reversal credit)

## Swapping to the live format later
- Real AA data arrives **per consent and per data session**, and often **encrypted**. The AA technology provider decrypts it, and your adapter maps it into this shape.
- Data volumes are larger in reality. Have tools compute aggregates in code rather than putting raw transactions into the LLM's context.
