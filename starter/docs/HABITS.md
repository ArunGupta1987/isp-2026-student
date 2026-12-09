# Professional Habits Card: building software with AI

**Keep this card open beside you every afternoon.** It is a reminder of the routine, not a lesson: each session's
Afternoon Guide walks you through every step in full. If a word here is new, its meaning is in the table below.

**You are the product owner and the tech lead. Claude Code is your fast junior engineer.**
The **product owner** is the person who decides *what* gets built and why. The **tech lead** is the person who decides
*how* it is built and checks the work before it is accepted. That is you, both times. Claude Code (the AI coding
assistant that runs inside your terminal) writes the code quickly, but your job is judgement: decide, check and approve.

**Words on this card**

| Word | Meaning |
|---|---|
| Terminal | The window where you type commands. Its line starts with `PS` on Windows or ends with `%` on a Mac |
| Claude Code | The AI coding assistant that runs inside the terminal after you type `claude`. It shows a box with a `>` where you type requests in plain English |
| Repository | Your project's folder, with its full saved history, kept on your laptop and on GitHub (the website that stores it online). Your team's repository is **public**: anyone can see it, only your team can change it, so it never holds a key, a password or real customer data |
| Spec Kit | GitHub's free set of commands for planning and building a feature, step by step. Each command starts with `/speckit-` |
| Spec (specification) | A plain written description of one feature: what it must do and what it will not do |
| Requirement | One numbered thing a feature must do, such as `FR-001`, written so it can be checked yes or no |
| Project documents | The files in your repository's `docs` folder that describe your product, in four folders: `Products` (why it exists, what it must do), `Design` (how it is built), `Planning` (what ships when, the work, the risks) and `decisions` |
| Decision record (ADR) | A short numbered file in `docs/decisions/` that records one important choice: the situation, what was decided, and what it costs. It is never deleted: a changed choice gets a new record that supersedes the old one |
| Test | A small program that checks another program does what a requirement says. "Green" or "passing" means every check succeeded |
| Pull | Download the latest saved work from GitHub to your laptop |
| Commit | Save a version of your files in Git (the program that keeps your project's history), with a short message saying what changed |
| Push | Send your commits from your laptop to GitHub |
| Branch | A separate copy of the project to work on. Your changes stay on your branch until they are joined into `main`, so `main` keeps working (from Session 5) |
| `main` | The trusted main version of your project. From Session 7 it is protected: only an approved pull request can change it |
| Pull request | A request on GitHub to join your branch into `main`. Your teammate reads it and approves it first (from Session 7) |
| Tag | A label on one saved version, such as `session-08`, so anyone can find exactly what you had at the end of that session |
| Diff | A list of exactly what changed in your files: lines added in green, lines removed in red |
| `/rewind` | A Claude Code command that takes the conversation, and the files Claude Code edited, back to an earlier point. It cannot undo anything already pushed to GitHub |
| `/clear` | A Claude Code command that starts a fresh conversation, so old instructions do not get mixed into a new task |
| `LOG.md` | Your team's diary in the repository: what you built, what broke, what you decided, and what it cost |
| API key | A secret code that lets a program use a paid or free AI service. It goes only in the file `.env`, never in a chat |

---

## The four questions: ask them before every piece of work

1. **What exactly should this do, and how will I know it works?** Write a spec with numbered requirements, each naming
   the test that proves it.
2. **What is the smallest safe step?** One task at a time, with the tests passing after each.
3. **How do I undo it?** Commit and push often; tag every session (`session-01`, `session-02` …); never change `main`
   directly once you use branches (from Session 5).
4. **Who reviews it?** You read every change Claude Code makes; your teammate approves the pull request.

## Your afternoon routine

Each step below says where it happens. Text in a box is what you type or paste. Replace the parts shown in the
filled-in examples (`loan-watch`, `warning-signals`, `08`) with your own.

**1. Start: open your project and get the latest version**

1. Open the terminal. Windows: press the `Windows` key, type `powershell`, click **Windows PowerShell**. Mac: press
   `Cmd+Space`, type `terminal`, press `Enter`.
2. In the terminal, go to your course folder. Windows: `cd C:\dev` · Mac: `cd ~/dev`
3. In the terminal, go into your repository folder (your own folder name in place of `loan-watch`):
   ```text
   cd loan-watch
   ```
4. In the terminal, start Claude Code:
   ```text
   claude
   ```
5. In Claude Code, get the latest work:
   ```text
   Switch to main, pull the latest changes from GitHub, and tell me what changed.
   ```
   Choose **Yes** when it asks to run each command. **You should see** "Already up to date" or a list of changes.
6. When you start a new task later in the day, type `/clear` in Claude Code first. Then re-read your spec.

**2. New piece of work: make a branch** (from Session 5; before that, skip this)

In Claude Code, with your own short name for the work (lowercase words joined by `-`):
```text
Create a new branch called warning-signals from main and switch to it.
```
**You should see** Claude Code confirm you are on the new branch.

**3. New feature: spec, plan, tasks** (in Claude Code; read and approve each before the next)

1. `/speckit-specify` followed by the feature in plain words, for example:
   ```text
   /speckit-specify A data model for a warning signal: borrower ID, type, value, source and date. Code rejects any signal with no source or date.
   ```
2. Read the spec. Check every requirement names its test. Then type `/speckit-plan` and read the plan.
3. Type `/speckit-tasks` and read the task list.
4. After each of these steps (and after `/speckit-clarify`), Spec Kit runs `/speckit-docs-sync` by itself: it lists the
   changes it proposes to your project documents in `docs/`, file by file, and asks "Shall I save these changes to
   docs/?". Read them and type `yes`, or say what to change. If it does not run, type `/speckit-docs-sync`.
5. Optional extra checks, any time: `/speckit-clarify` (it asks you questions about anything unclear),
   `/speckit-checklist` (a checklist for this feature) and `/speckit-analyze` (checks spec, plan and tasks agree).

**4. Building** (in Claude Code)

1. Type `/speckit-implement`. Approve each step only after reading it.
2. At every pause, ask:
   ```text
   Explain this change in plain English.
   ```
3. If it asks to change or delete a test, choose **No** and type: `Do not change the tests. Fix the code instead.`

**5. Finish a feature** (in Claude Code)

1. Type `/speckit-converge`. If it adds tasks, type `/speckit-implement` again, then `/speckit-converge` again,
   until it says **Converged**. Approve the docs-sync changes that follow: the decision records your tests now prove
   become "accepted".
2. Run the tests:
   ```text
   Run all the tests and tell me how many passed and how many failed.
   ```
   **You should see** a line ending in `passed`, with no failures.
3. Save and send your work:
   ```text
   Commit all of this with a clear message and push the branch warning-signals to GitHub.
   ```
   (Before Session 5 there is no branch: `Commit all of this with a clear message and push it to GitHub.`)

**6. Pull request** (from Session 7, when `main` is protected)

1. In Claude Code:
   ```text
   Open a pull request from my branch into main with a clear title and a plain-words description. Give me its web address.
   ```
2. Your teammate, in the browser, opens that address and waits for the green tick (the automatic tests passed).
3. Your teammate clicks **Files changed** and reads every change.
4. Your teammate clicks **Review changes**, then **Approve**, then **Submit review**.
5. Your teammate clicks **Merge pull request**, then **Confirm merge**, then **Delete branch**.
6. Both of you, in Claude Code: `Switch to main and pull the latest changes from GitHub.`

In Sessions 5 and 6, before `main` is protected, there is no pull request yet: your Afternoon Guide gives the prompt
that joins (merges) your branch into `main`.

**7. End of day: log and tag** (in Claude Code; the full steps are in *Afternoon Assignments*, "How to submit")

1. Update the log, in your own words:
   ```text
   In LOG.md, add a "Session 8" entry. Built: [...]. Decision records: [numbers and titles]. Broke / stuck on: [...]. Decisions and why: [...]. Cost: [the figure from /usage]. Show me the change first.
   ```
2. Before Session 7, save, send and label it in one go (`08` is the session number):
   ```text
   Commit all of today's changes with a clear message, push them to GitHub, then create the tag session-08 and push the tag.
   ```
3. From Session 7, the log goes through a pull request (step 6 above). After it is merged:
   ```text
   Switch to main, pull the latest changes, create the tag session-08 on main and push the tag.
   ```
   **You should see** Claude Code confirm the tag was pushed.

## Match the ceremony to the risk

| Change | What is needed |
|---|---|
| Touches money, credit rules, customer data, permissions or prompts | **Full spec**, then plan, then tasks, then tests, then teammate review |
| New screen or report | Short spec with 2 or 3 requirements |
| Wording, colours, a typo | A one-line commit message is enough |

## Never

- Paste real customer data, PANs (Permanent Account Numbers), credit reports, passwords or API keys into Claude Code or
  into the repository. Keys go only in `.env`, which you open yourself (`notepad .env` on Windows, `open -e .env` on a
  Mac), never through Claude Code.
- Accept a change you cannot explain. Ask Claude Code to explain it first.
- Weaken, skip or delete a test to make it pass.
- Let the AI decide what a person must decide (credit actions, messages to customers).
- Build something no spec asks for.
- Delete or rewrite a decision record in `docs/decisions/`. Supersede it with a new one instead.
- Approve a request from Claude Code you do not understand. Choose **No** and type: `Explain in plain words what you want to do and why.`

## When stuck (try these in order)

1. **Undo the last change.** In Claude Code, type `/rewind` and choose the point just before the change. Or see
   exactly what changed: in Claude Code, `Show me the diff of my changes since the last commit and explain it.`
   (In the terminal, `git diff` shows the same thing; press `q` to get your line back.)
2. **Start fresh.** Type `/clear`, then state the task again in two or three sentences.
3. **Ask for causes, not a fix.** In Claude Code:
   ```text
   What are three possible causes, and how would we test each?
   ```
4. **After 20 minutes,** come to the instructor's office with your laptop and what you tried.

## If you get stuck

| What you see | Try this |
|---|---|
| `/speckit-specify` says "unknown command" | Claude Code was started in the wrong folder. Type `/exit`, `cd` into your repository folder, and type `claude` again |
| The docs-sync step did not run after a Spec Kit step | In Claude Code, type `/speckit-docs-sync` and press `Enter` |
| The push is refused because `main` is protected | That is correct from Session 7. Make a branch (routine step 2), push it, and open a pull request (step 6) |
| "Tag already exists" | In Claude Code: `Move the tag session-08 to my latest commit and push it again, replacing the old tag.` |
| The terminal shows a long list and no line to type on after `git diff` | Press `q` |
| The push is rejected ("fetch first" or "non-fast-forward") | Your teammate pushed first. In Claude Code: `Pull the latest changes from GitHub, then push my commit.` |
| "Merge pull request" is greyed out | The checks are still running or failed, or the approval is missing. Read the message above the button |
| A pull request shows a red cross | Click **Details** next to it to read the failing step. On that branch, in Claude Code: `The GitHub check failed with this message: [paste it]. Explain and fix the code, not the test.` Then push again |
| Claude Code made a change you do not want | Type `/rewind` and choose the point just before the change |
| Still stuck after about 20 minutes | Come to the instructor's office with your laptop and what you tried |

## The promise, honestly

You can build and prove a **pilot-ready** product (ready for a small, supervised trial) without an engineer. To run it
inside a bank's production systems (the live systems real customers use), you will need one, and you will know
exactly what to ask of them.
