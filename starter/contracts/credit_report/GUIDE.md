# Contract: `credit_report`: bureau report (⚠️ APPROXIMATION)

**What it is:** a consumer credit report, CIBIL-style, showing score, identities, loans and cards with their repayment history, and recent credit enquiries.

**Source format:** **not official.** TransUnion CIBIL's JSON specification is only available to members. This contract follows the public layout of the CIBIL report (CIR) and widely documented code conventions. Its JSON key names are a best approximation.

**Confidence:** medium for sections and codes, low for exact key names. **Replace this contract** when you get aggregator or bureau sandbox access. The tests will tell you what changed.

## Key fields and what a lender reads from them
| Field | Meaning | What a credit analyst looks for |
|---|---|---|
| `scores[].score` | 300–900, zero-padded (e.g. `"00718"`); `-1` means no history | Cut-offs; the reason codes explain what pulls the score down |
| `accounts[].accountType` | 2-digit code: 01 auto, 02 housing, 05 personal, 06 consumer, 07 gold, 10 credit card, 13 two-wheeler | Product mix |
| `ownershipIndicator` | 1 individual, 2 authorised user, 3 guarantor, 4 joint | Guarantees given for other borrowers are hidden liabilities |
| `highCreditAmount` / `currentBalance` / `creditLimit` | Sanctioned amount or limit, and outstanding balance | Card utilisation = balance ÷ limit |
| `amountOverdue` | Overdue now | Any overdue amount is a hard negative |
| `paymentHistory` | One 3-character cell per month, newest first: `000`–`999` = days past due; `STD`/`SMA`/`SUB`/`DBT`/`LSS` = asset class; `XXX` = not reported | Days-past-due patterns; SMA/SUB = stress |
| `dateOpened` | Account opening date (DDMMYYYY) | New loans opened during a stress period = borrowing to repay |
| `enquiries[]` | Lenders that pulled the report, with purpose and amount | **A burst of recent enquiries means the borrower is credit-hungry** |
| `writtenOffAndSettled`, `suitFiled` | Settlement, write-off or legal action | Severe negatives |

## Realism rules when generating
- **Dates** are `DDMMYYYY` strings. **Amounts** are numbers in rupees.
- **Payment history:**
  - length = 3 × months reported, up to 36 months
  - it must agree with `amountOverdue`: if the latest cell is `000`, there is no overdue
- **Score and history must agree:** a 780 score with recent 90-day overdue cells is unrealistic.
- **Plant signals deliberately:**
  - several enquiries in 60 days
  - a fresh personal loan
  - card utilisation over 90%
  - a guarantor account (ownership 3)

## Privacy
Never use or upload a real person's credit report, including your own. Generate from the format only.
