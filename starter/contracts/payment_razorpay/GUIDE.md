# Contract: `payment_razorpay`: a payment record

**What it is:** one payment collected through Razorpay, for example a loan EMI, an insurance premium or a fee. It records the amount, method (UPI, card, netbanking…), status and failure details.

**Source format:** Razorpay's Payment entity. The field list and enums are confirmed from Razorpay's API docs.

**Confidence:** high for fields and enums. A few method-specific fields are lightly verified (`card_id`, `wallet`, `customer_id`, `token_id`).

## Key fields and what a lender reads from them
| Field | Meaning | What an analyst looks for |
|---|---|---|
| `amount` | Amount in **paise**, so ₹2,10,000 = `21000000` | Expected EMI vs. what was actually collected |
| `status` | created → authorized → captured → (refunded). `failed` can happen at created or authorized | Failed or partial collections |
| `method` | card, netbanking, wallet, emi, upi | A change of method can indicate a change of account or payer |
| `error_code`, `error_reason` | Why a payment failed (e.g. `BAD_REQUEST_ERROR`, `incorrect_otp`) | Insufficient funds vs. a technical failure |
| `created_at` | UNIX timestamp in seconds | Paid on time vs. late |
| `notes` | Free-form tags you add, e.g. a loan account number | How payments are linked back to the loan |

## Realism rules when generating
- **IDs:** `pay_` + 14 letters/digits. Orders use `order_…`.
- **Amounts are integers in paise.** Never use decimals.
- **`captured` must agree with `status`:** it is `true` only for `captured` or `refunded`.
- On `failed`, fill in the `error_*` fields. On success, leave them `null`.

## Swapping to the live format later
- **Razorpay Test Mode:** gives test keys (`rzp_test_…`) instantly with no KYC. Fetch real test payments with `GET /v1/payments/:id` and run the contract tests against them.
- **Production:** needs merchant KYC with a registered business.
