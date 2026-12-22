# Scoreboard

Score = average km a person travels to the nearest branch (lower is better), from score.py on villages.csv. 5 branches, fixed places.

| Rank | Plan | Score (km) |
|---|---|---|
| 1 | Idea 8 Gardener plan + small-change hill climb (59 improving moves) - the same climb tried on every start; this start reached the lowest | 4.632 |
| 2 | Best plan (Idea 2 Postman: cluster medians) + small-change hill climb (14 improving moves) | 4.642 |
| 3 | Idea 2 Postman: cluster medians | 4.645 |
| 4 | Idea 7 Economist: swap to better village | 4.650 |
| 5 | Idea 4 Shopkeeper: greedy one at a time | 4.659 |
| 6 | Idea 1 Geographer: weighted k-means | 4.716 |
| 7 | Idea 3 Ant biologist: reinforced scouts | 4.770 |
| 8 | Idea 8 Gardener: equal people per branch | 5.444 |
| 9 | Plan 0: 5 biggest villages | 5.578 |
| 10 | Idea 6 Statistician: best of 5000 random | 5.953 |
| 11 | Idea 5 Physicist: even spread | 10.947 |

## New rules (marked "new rules"; NOT a fair like-for-like on distance, see assumptions)

Budget assumptions (also at the top of score2.py): 5 branches = 5.0 units; agent = 0.1 unit (50 agents); van = 0.2 unit (25 vans, 125 weekly stops). Agents do only small cash/deposits/transfers, no loans. Vans are at a stop only 1 day in 5. Straight-line distance, no roads, no waiting. Costs are guesses.

| Plan | Score (km) | Caveat |
|---|---|---|
| New rules: 50 bank agents in village shops (score2.py agents) | 0.788 | small services only, no loans or large cash |
| New rules: 25 mobile vans, 125 weekly stops (score2.py vans) | 0.123 | open 1 day in 5; distance flatters vans, a fair measure would be "days a week the service is within X km" |
