# Policy check

Source figures: numbers.md (from application.md). Rules: policy.md.

## Rule 1: Debt service

Rule: Total annual debt repayments (existing + proposed) must not exceed 50% of net annual profit.

- Total annual repayments = Rs 60,000 (existing) + Rs 2,40,000 (proposed) = Rs 3,00,000
- Net annual profit = Rs 18,00,000 (revenue) - Rs 12,60,000 (operating expenses) = Rs 5,40,000 (matches the stated net profit)
- Ratio = 3,00,000 / 5,40,000 = 55.6%
- Limit = 50%

**Result: FAIL** (55.6% exceeds the 50% limit)

## Rule 2: Collateral

Rule: Collateral value must be at least 75% of the loan amount.

- Collateral = Rs 4,00,000
- Loan = Rs 6,00,000
- Ratio = 4,00,000 / 6,00,000 = 66.7%
- Minimum = 75% of 6,00,000 = Rs 4,50,000 (collateral is short by Rs 50,000)

**Result: FAIL** (66.7% is below the 75% minimum)

## Rule 3: Track record

Rule: At least 2 years in operation, and owner credit score of 700 or higher.

- Years in operation = 2, which meets the minimum of 2
- Credit score = 710, which meets the minimum of 700

**Result: PASS** (both conditions met; this rule has no ratio)

## Summary

| Rule | Measured | Requirement | Result |
|---|---|---|---|
| 1. Debt service | 55.6% of net profit | 50% or less | FAIL |
| 2. Collateral | 66.7% of loan | 75% or more | FAIL |
| 3. Track record | 2 years, score 710 | 2+ years, score 700+ | PASS |
