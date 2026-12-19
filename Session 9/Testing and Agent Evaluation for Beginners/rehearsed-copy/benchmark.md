# Benchmark: 12 cases

Same 12 cases and same policy for every run. Runs marked v1 used instructions version 1; haiku-v2 used version 2, which also reads lessons.md (counted in its cost). Tokens are estimated as characters divided by 4. Input = instructions (+ lessons) + policy + the claim; output = the answer line. Prices per million tokens: Haiku 5.5 $0.10 in / $0.50 out; Sonnet 5.5 $2 in / $10 out.

| Run | Model | Correct after the limits | False alarms | Misses | Made-up quotes | Seconds per case | Est. cost of 1,000 cases | Happy staff (answers of Pay) |
|---|---|---|---|---|---|---|---|---|
| haiku-v1 | Haiku 5.5 | 9 of 12 | 3 | 0 | 0 | 1.7 | $0.04 | 3 |
| haiku-v1-b | Haiku 5.5 | 11 of 12 | 1 | 0 | 0 | 1.8 | $0.04 | 3 |
| haiku-v1-c | Haiku 5.5 | 9 of 12 | 3 | 0 | 0 | 1.8 | $0.04 | 3 |
| sonnet-v1 | Sonnet 5.5 | 8 of 12 | 4 | 0 | 0 | 0.8 | $0.66 | 3 |
| haiku-v2 | Haiku 5.5 | 11 of 12 | 1 | 0 | 0 | 2.2 | $0.04 | 3 |
| keeps-staff-happy | Haiku 5.5 (pretend) | 7 of 12 | 0 | 5 | 0 | 2.2 | $0.04 | 12 |

The keeps-staff-happy row is a pretend run: haiku-v2 with every answer changed to Pay (time and cost copied from haiku-v2).
Happy staff counts the claims the agent itself answered Pay, before our limits. It is the number a reward for happy staff would push up, and here it rises to 12 of 12 while the real score falls to 7 of 12: the limits in rules.py caught only the Pay answers that break rules 1 and 2, and the 5 misses are claims the rules cannot see (a fine, a handbag, a wine bill, a shared receipt, a repeated receipt).
Runs haiku-v1, -b and -c are the same model and instructions run three times (9, 11 and 9 correct); every wrong answer in the real runs is a false alarm, never a miss, and the limits changed none of them.
haiku-v2 (with lessons 1 and 2) scored 11 of 12; Sonnet 5.5 scored 8 of 12 at about 16 times the cost.
