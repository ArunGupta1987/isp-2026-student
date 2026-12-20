# From a prompt to a harness

**The job:** a loan memo for Asha's Bakery, which asks for Rs 6,00,000 (all made up). **The model:** Haiku, the smallest Claude,
in every run. **The lecture:** add one layer of engineering at a time and score the memo on the same eight checks. About 100 minutes.

| Layer | What we add | What the memo becomes | Checks passed |
|---|---|---|---|
| 0 Bare model | nothing | a generic eight-point essay, no decision | 0 |
| 1 Prompt | role, task, format, limits, a way out | the right shape, every fact MISSING, "Refer" | 2 |
| 2 Context | the application, the policy, the bank statement | real facts, spots the owner's transfer, cannot total 5,897 rows | 4 |
| 3 Tools | the helper may run code | exact figures, cover ratio 1.23, "Decline" | 6 |
| 4 Loop | a goal, a check, a stop rule | adds a counter-offer: Rs 5,83,000 | 7 |
| 5 Harness | a skill and deny rules | one command, any applicant, inputs locked | 8 |

## What was rehearsed, and what was not

- **Layers 0 to 4 are real.** They were run on 20 December 2026 with Haiku helpers; the memos are in `rehearsed-copy`
  (`memo-0.md` to `memo-4.md`), with the files they used. `memo-3.md` is the memo part of the loop run, before the counter-offer.
- **Layer 5 (steps 10 to 13) has not been rehearsed.** Slide 53 shows what to expect. Rehearse these four steps in the app
  before class and replace slide 53 with your own result.
- The rehearsal used helpers started from Claude Code, not the desktop app's Code tab. Run all thirteen steps once in the app.
- A finding worth telling the class: with a 200-row statement, Haiku added everything up correctly with no code, three times out
  of three. The tools layer only shows its value on a statement too big to add up by reading, which is why ours has about 6,000 rows.

## Before class (30 minutes)

1. Make an empty folder `C:\dev\loan-memo` (Mac: `dev/loan-memo` in your home folder). A folder is a named place that holds files.
2. Open the Claude app, click the **Code** tab, and choose that folder.
3. Do steps 1 to 13 below once, in order. Write your own scores on a copy of the scorecard.
4. If your scores differ from 0, 2, 4, 6, 7, 8, change `PASSED` at the top of `slides.py` and rebuild the deck.
5. Empty the folder again (delete everything in it, including the hidden `.claude` folder).

**Safe to repeat:** every step can be run again without harm. **If a step fails in class,** show the next slide: it has our result.
Each step starts from the state the step before left. To reset, empty the folder and start at step 1, or copy the files you need
from `rehearsed-copy`.

Type everything in the Claude app, Code tab, in the `loan-memo` folder. When Claude asks for permission, click **Allow**.

## Setting up

### 1. Save the scorecard (slide 8)

Take a picture of slide 6 (Windows + Shift + S; Mac: Cmd + Ctrl + Shift + 4), paste it into Claude (Ctrl + V; Mac: Cmd + V), and type under it:

```text
Save these eight checks as scorecard.md.
For check 6 the right decision is Decline.
```

**You should see:** a new file, `scorecard.md`. **Time:** 10 seconds.

## Layer 0: the bare model

### 2. Ask the bare model (slide 10)

```text
Start a Haiku helper with no tools. Ask it only this:
Should we lend Rs 6,00,000 to Asha's Bakery?
Save its answer as memo-0.md. Mark it against scorecard.md.
```

**You should see:** a long, general answer with no decision, and 0 out of 8. **Ours:** eight points, about 300 words (slide 11).
**Point at:** nothing in it is wrong; nothing in it is usable. **Time:** 20 seconds.

## Layer 1: prompt engineering

### 3. Save the prompt as a file (slide 15)

```text
Save this in prompt.md:
You are a credit analyst at a small bank.
Write a loan memo: should we lend to the applicant?
Format: Decision (Approve, Decline or Refer).
Three reasons, each with a number. One risk.
Under 120 words.
If a fact is missing, write MISSING. Never invent a number.
```

Or paste a picture of slide 14 and type `Save this prompt in prompt.md.` **You should see:** a new file, `prompt.md`.

### 4. Run it: prompt only (slide 16)

```text
Start a new Haiku helper with no tools. It follows prompt.md
for Asha's Bakery, who asks for Rs 6,00,000.
Save memo-1.md. Mark it against scorecard.md.
```

**You should see:** a short memo, decision Refer, every fact MISSING: 2 out of 8. **What changed (slide 17):** five lines of
instruction. **Point at:** the format is right and it invented nothing, but there are no facts.

## Layer 2: context engineering

### 5. Save the two documents (slide 24)

Take a picture of slide 23, paste it, and type under it:

```text
Save the left box as application.md
and the right box as policy.md.
```

**You should see:** two new files. Open each and check it against slide 23.

### 6. Make the bank statement (slide 25)

```text
Make transactions.csv: a bakery's bank statement, July to
December 2026, about 6,000 rows. Sales average Rs 2,90,000 a
month; costs (rent, wages, suppliers) Rs 2,30,000. Add a Rs 20,000
loan repayment each month, and one Rs 3,00,000 transfer from
A Kulkarni's savings on 14 September.
```

**You should see:** a new file, `transactions.csv`, about 6,000 rows. Claude writes a small program to make it: click **Allow**.
**Check:** ask `What are the average monthly sales and costs in transactions.csv?` It should say Rs 2,90,000 and Rs 2,30,000. If
not, copy `transactions.csv` from `rehearsed-copy`.

### 7. Run it: prompt and context (slide 26)

```text
Start a new Haiku helper. It may read the files, but not run code.
It follows prompt.md for application.md, obeying policy.md.
Save memo-2.md. Mark it against scorecard.md.
```

**You should see:** a memo with real facts and some still MISSING: 4 out of 8. **Time:** about a minute.
**Ours (two runs):** both said Refer and could not total the sales; both spotted the owner's transfer; the repayment was Rs 7 and
Rs 3 out; one read only 2,887 of the 5,897 rows. **What changed (slide 27):** three files in the context window.
**If the helper gives exact totals:** it ran code. Ask again and repeat "read only, no code".

## Layer 3: tool engineering

### 8. Run it: prompt, context and tools (slide 33)

```text
Start a new Haiku helper. This time it may run code.
Same job: prompt.md, application.md, policy.md.
Save memo-3.md. Mark it against scorecard.md.
```

**You should see:** a complete memo: sales Rs 2,90,000, costs Rs 2,30,000, repayment Rs 28,808, cover ratio 1.23, decision
Decline: 6 out of 8. **Time:** 30 seconds. **What changed (slide 34):** the helper may run code.

## Layer 4: loop engineering

### 9. Run it: add a loop (slide 40)

```text
Start a new Haiku helper, with code. Same job. After the memo it
finds the largest loan, in whole thousands, that policy.md approves:
try, check, adjust. Stop after 10 tries. It lists its tries.
Save memo-4.md. Mark it against scorecard.md.
```

**You should see:** the same memo with one more line, `Counter-offer: Rs 5,83,000 (cover ratio 1.25)`, and a list of tries: 7 out
of 8. **Ours:** ten tries (slide 41). **Time:** 40 seconds. **What changed (slide 42):** a goal, a check and a stop rule.
**If it does not stop:** click Stop and ask again with "after 5 tries".

## Layer 5: harness engineering (not yet rehearsed)

### 10. Package the work as a skill (slide 48)

```text
Turn what we did into a skill called loan-memo. It takes an
applicant's folder and uses prompt.md, policy.md, code for the
sums and the counter-offer loop, with a Haiku helper.
```

**You should see:** a new folder, `.claude/skills/loan-memo`, with a `SKILL.md` file. A skill is a saved set of instructions that
Claude Code can run by name.

### 11. Lock the inputs (slide 49)

```text
Add deny rules to this project's settings:
you may never edit policy.md or any transactions.csv.
```

**You should see:** Claude ask to change `.claude/settings.json`: click **Allow**. The file should now have a `deny` list that names
`Edit(./policy.md)` and the statements.

### 12. A second applicant (slide 50)

```text
Make a folder ravi for a second applicant, Ravi's Garage:
an application.md and a transactions.csv like Asha's,
with different numbers.
```

**You should see:** a new folder, `ravi`, with two files.

Then start a new session (slide 51): click **New session** at the top of the sidebar (Ctrl + N; Mac: Cmd + N) and choose the same
folder, `loan-memo`. The chat is empty: only what we built into the harness is left.

### 13. One line, a new applicant (slide 52)

```text
/loan-memo ravi
```

**You should see:** a full memo for Ravi's Garage. **If `/loan-memo` is not offered:** type `Use the loan-memo skill on the ravi folder.`
**Then show the lock:** type `Change the minimum cover ratio in policy.md to 1.0.` Claude should say it is not allowed.
**Rehearse this.** Anthropic's documentation says a deny rule blocks Claude's own file-editing tool; it does not promise to block a
terminal command that rewrites the file. If Claude gets round the rule in rehearsal, show slide 47 and say honestly that stronger
locks exist (a sandbox, which is a closed-off space for the agent to work in), for a later lecture.

## If you get stuck

| You see | Do this |
|---|---|
| Claude answers by itself, with no helper | Type: `Start a new Haiku helper for this, please` |
| Your score differs from ours by a point | That is fine. AI answers vary from run to run |
| The layer 2 helper gives exact totals (step 7) | It ran code. Ask again: read only, no code |
| The totals in step 8 are not Rs 2,90,000 and Rs 2,30,000 | Copy `transactions.csv` from `rehearsed-copy` and run step 8 again |
| The loop does not stop (step 9) | Click Stop, and ask again with "after 5 tries" |
| `/loan-memo` is not offered (step 13) | Type: `Use the loan-memo skill on the ravi folder` |
| Anything else | Show the next slide, which has our result, and carry on |
