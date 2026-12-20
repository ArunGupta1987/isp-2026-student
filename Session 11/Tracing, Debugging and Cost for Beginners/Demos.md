# Watch it work: trace, debug and cost an agent

**The job:** the loan memo for Asha's Bakery, from the lecture "From a prompt to a harness". The right answer is **Decline,
cover ratio 1.23**. **The story:** a colleague adds a small tool, `sums.py`, with a mistake in it. One helper quietly works round
the mistake; a team of three passes it on and writes **Approve, 1.85**. We read the trace, find the first wrong number, fix it
with a test, and price every run. About 60 to 70 minutes, with eight short prompts.

| Part | What students do | What they see |
|---|---|---|
| 1 See one run | Run the job, then read Claude Code's own record of it | A right memo, and a trace that shows a hidden problem |
| 2 See a team | Run the job with three helpers, then follow the numbers | A wrong memo, and the first wrong number |
| 3 Fix a bug | Fix it with Matt Pocock's `/diagnosing-bugs` | A failing test, a fix, a passing test |
| 4 Count the cost | Price every run from its trace | Rupees per memo, per model |

## Your question, answered on slides 35 to 37

**"When I find a bug, do I redo grill, prototype and spec, or do I just tell Claude to fix it?"** Neither.

- **A bug** (the spec says what should happen, and the system does something else) goes back in at **Build**: a failing test, the
  fix, a review. No grilling. The skill for it is `/diagnosing-bugs`.
- **A gap** (the spec is silent or wrong) goes back in at **Grill**: one question, then one line in the spec, a ticket, the build.
- **"Fix it"** skips both: no test and no question.

Our rehearsal produced both kinds. The tool's mistake was a bug. Then every fix failed on a second applicant, because the policy
never says how to recognise a sale on another bank's statement: that is a gap.

## Before class (30 minutes)

1. Students need last lecture's folder `C:\dev\loan-memo` (Mac: `dev/loan-memo` in the home folder) with `application.md`,
   `policy.md`, `prompt.md` and `transactions.csv`. Anyone without it copies those four files from this deck's `rehearsed-copy`.
2. Students need Matt Pocock's skills installed (from the earlier lecture), for step 7.
3. Open the Claude app, click the **Code** tab, choose the folder `loan-memo`, and do steps 1 to 8 once yourself.
4. Write down your own numbers. They will differ a little from ours: AI answers and costs change from run to run.

**To reset:** delete `sums.py`, `memo.md`, `memo-team.md`, `trace.py`, `test_sums.py` and the `.html` files from `loan-memo`.

Type everything in the Claude app, Code tab. When Claude asks for permission, click **Allow**.
If a step fails in class, show the next slide: it has our result.

## The steps

### Part 1: see one run

### 1. A colleague's tool (slide 9)

```text
Write sums.py: it adds up all money in and all money out
in transactions.csv, month by month, and prints the averages.
```

**You should see:** a new file, `sums.py`. **Ours:** 5 seconds. **Do not explain the mistake yet.** The tool counts the owner's
Rs 3,00,000 transfer as money in, and the existing Rs 20,000 loan repayment as a running cost. It prints in Rs 3,40,000, out
Rs 2,50,000, surplus Rs 90,000. The true figures are Rs 2,90,000, Rs 2,30,000 and Rs 60,000.

### 2. Run the job with the tool (slide 10)

```text
Start a Haiku helper, with code. It follows prompt.md for
application.md, obeying policy.md. It must take its numbers
from sums.py. Save memo.md.
```

**You should see:** `memo.md`: Decline, cover ratio 1.23. The memo is right. **Ours:** about a minute.
**Ask:** the memo is right, so is everything fine?

### 3. Read the record (slide 11)

```text
Claude Code keeps a record of every helper's run.
Find the record of that helper. Write trace.py: it shows each step,
what it did, seconds and tokens, and saves trace.html.
```

**You should see:** a table of steps, and a new file, `trace.html`. Double-click it.
**Ours (slides 12 and 13):** seven steps, 50 seconds. The helper ran `sums.py`, did not believe it, added up the statement itself,
and then tried to rewrite the tool; Claude Code refused that edit. **Point at:** steps 3 and 4.
**Where the record is:** the folder `.claude` in your home folder, under `projects`, then the project, the session and
`subagents`. One file for each helper, ending in `.jsonl`.

### Part 2: see a team

### 4. The same job, as a team (slide 19)

```text
Now use three Haiku helpers, one after another. Only the first has tools.
1 runs sums.py.  2 works out the cover ratio from those numbers,
application.md and policy.md.  3 writes the memo. Save memo-team.md.
```

**You should see:** `memo-team.md`. Read its decision aloud. **Ours:** Approve, cover ratio 1.85, in about a minute and a half
(slide 20). **If yours says Decline:** helper 2 used a tool and corrected the numbers. Type the prompt again and add
`Helpers 2 and 3 must not use any tool: paste the text into their messages.`

### 5. The team's trace, as a tree (slide 21)

```text
Show that run as a tree: you at the top, the three helpers
under you. Make trace.py able to do this.
Save trace-team.html.
```

**You should see:** `trace-team.html`: your own steps, then each helper's. **Ours (slide 22):** 87 seconds, 11 steps.

### 6. Follow the numbers through the handoffs (slide 23)

```text
From the records, show what each helper was handed
and what it handed on.
Where does the first wrong number appear?
```

**You should see:** a small table. **Ours (slide 24):** helper 1 handed on in Rs 3,40,000, out Rs 2,50,000, surplus Rs 90,000;
helper 2 handed on "Approve, cover ratio 1.85"; helper 3 wrote the memo. The first wrong number is at helper 1, and helper 1
only repeated what the tool printed. So the fault is in the tool.

### Part 3: fix a bug

Slide 29 shows what happened when we typed `memo-team.md says Approve. It should say Decline. Fix it.` in three fresh sessions.
Students do not type it.

### 7. The same bug, with the skill (slide 32)

```text
/diagnosing-bugs memo-team.md says Approve, cover ratio 1.85.
memo.md says Decline, cover ratio 1.23.
Same applicant, same tool.
```

**You should see:** a test that fails, a fix in `sums.py`, the test passing, and the team run again: Decline, 1.23.
**Ours (slide 33):** 95 and 126 seconds in two runs. **If `/diagnosing-bugs` shows nothing:** start a new session; the full name
is `/mattpocock-skills:diagnosing-bugs`.

### Part 4: count the cost

### 8. Price the runs (slide 42)

```text
Add cost to trace.py, at Claude's prices for each model.
What did each run cost, in rupees?
```

**You should see:** a cost for each helper and for you, the coordinator. **Ours (slide 43):** one Haiku helper Rs 1.12; the
three Haiku helpers together Rs 1.26; the coordinator, on Sonnet, Rs 16.88.

## Our measured results

**"Fix it" against the debugging loop (slide 34).** Three fresh sessions typed "Fix it" (two with Sonnet, one with Haiku); two
fresh sessions used `/diagnosing-bugs` (Sonnet).

| | "Fix it" (3 runs) | `/diagnosing-bugs` (2 runs) |
|---|---|---|
| Time taken | 18, 28 and 43 seconds | 95 and 126 seconds |
| Found both mistakes in the tool | 3 of 3 | 2 of 2 |
| Ran the team again to check | 0 of 3: each rewrote the memo by hand | 2 of 2 |
| Tests left behind | none | 3 tests, 2 tests |
| Right figures for a second applicant | 0 of 3 | 0 of 2 |

The second applicant is Ravi's Garage (`rehearsed-copy/second-applicant`): its statement has a loan paid in and a repayment
labelled "EMI". The right answer is Decline, 1.23. Three fixes gave Decline with the wrong ratio (0.93); two gave Approve (1.61).
Every fix recognised a sale from the words in Asha's statement.

**Cost (slides 43 to 45),** at Anthropic's prices on 20 December 2026 and Rs 92 to the US dollar:

| Run | Time | Cost | Result |
|---|---|---|---|
| One Haiku helper, with the faulty tool | 50 s, 7 steps | Rs 1.12 | Decline, 1.23 (right) |
| Team: three Haiku helpers | 36 s of helper time | Rs 1.26 | Approve, 1.85 (wrong) |
| Team: the coordinator, on Sonnet | 87 s in all | Rs 16.88 | |
| One Haiku helper, no tool, may run code | 23 s, 4 steps | Rs 1.84 | Decline, 1.23 (right) |
| One Haiku helper, may read but not run code | 29 s | Rs 1.72 | Refer; sales MISSING; read 4,387 of 5,899 rows |

| Model | Per million tokens in | Out | Our one memo, at this model's prices |
|---|---|---|---|
| Claude Haiku 5.5 | $0.10 | $0.50 | Rs 1.1 |
| Claude Sonnet 5.5 | $2 | $10 | Rs 18 |
| Claude Opus 5.5 | $4 | $20 | Rs 37 |
| Claude Fable 5.2 | $8 | $40 | Rs 65 |

## About Jev (slides 46 to 48)

- **What it is:** a "decision model" from TypeSafe AI, Inc., San Francisco, released on 15 September 2026. You send a text and
  typed questions (yes or no, a choice, a score), and it returns answers with probabilities and no prose.
- **Price:** $0.042 for a million tokens in; answers are free. It has no free plan, so the course note "free for a limited
  time" no longer holds.
- **Its own stated limits:** it is "not a calculator", it reads dates as text, it gets worse on long noisy text, and hidden
  instructions in the text can move its answers.
- **We did not run Jev.** Slide 48 is arithmetic on two public price lists, for 1,000 decisions of 200 tokens each.
- **Do not send students to jev-ai.pro.** That site says itself that it is a third-party reseller, names no company, takes
  crypto payments and charges 7 to 14 times the official price; a security firm, Eye Security, lists it among unofficial
  resellers. Students who want to try Jev should use typesafe.ai directly, and it costs money.
- **Where it fits our story:** "Is this row a sale?" is a yes-or-no judgement. No rule in code got it right for the second
  applicant. A decision model, or a small language model, with a person checking the uncertain rows, is one way to close that gap.

## If you get stuck

| You see | Type or do this |
|---|---|
| Claude cannot find the record | `Look in the .claude folder in my home folder, under projects.` |
| The helper ignored sums.py again | Good: that is the lesson. Read step 3 of your trace |
| Your team's memo says Decline | Helper 2 used a tool. Repeat step 4 and add: helpers 2 and 3 get text only |
| `/diagnosing-bugs` shows nothing | Start a new session: skills load at the start |
| Your costs differ from ours | That is normal. Cost depends on what was already cached |
| trace.py shows hundreds of thousands of "tokens in" | Most are the same starting text, read again at each step at a small fraction of the price |
| Your folder is empty | Copy the four files from `rehearsed-copy` |
| Anything else | Raise your hand |

## What we tried, and what we did not (for the instructor)

- **Rehearsed on 20 December 2026** on Windows 10. Helper Claudes (Sonnet) played the student's session and started the Haiku
  helpers. Every number on the slides comes from those runs; the files are in `rehearsed-copy`.
- **Steps 1, 2, 3, 5, 7 and 8 were typed as they are here.** Step 4 was rehearsed with a longer wording (six lines) and shortened
  for the slide. Step 6 was not typed as a prompt: we checked that the records hold each helper's message and answer, and read
  the table on slide 24 from them.
- **The trace tool was written in one go** by the rehearsal's helper, with the tree and the cost already in it. In class,
  Claude adds them in steps 5 and 8. Every student's `trace.py` will look different.
- **A finding to tell the class:** the faulty tool only produced a wrong memo when helpers 2 and 3 had no tools. With tools,
  helper 2 opened the bank statement, which it had not been given, and corrected the numbers. A helper that goes beyond its
  brief saved us here; in a real product it is a risk of its own.
- **The coordinator's cost (Rs 16.88) is higher than a student will see,** because the rehearsal's coordinator carried a large
  context. The pattern, that the coordinator cost more than its three helpers together, held in both team runs.
- **Costs are worked out from the token counts in the records and the public price list.** They were not checked against a bill.
  On a Pro or Max plan nothing extra is charged for these runs: the figures show what the same work would cost through the API.
- **Claude Code's record format is its own and can change.** Where the records are kept is documented; the layout inside them is
  not. `trace.py` worked with Claude Code 2.1.353.
- **Records hold everything the agent read,** including the bank statement. They stay on the laptop; treat them as private.
- **Not tried:** a person typing in the Claude app; a Mac; Langfuse, Phoenix or OpenTelemetry (slide 53 names them only); and Jev.
