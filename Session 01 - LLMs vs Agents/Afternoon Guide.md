# Session 1 Afternoon Guide: LLMs vs. AI agents, and agentic opportunities in finance

**1:00–6:00 PM · Team project time · With your teammate**

This afternoon has two aims. First, get your team's project running on both laptops. Second, find the problem your
team wants to solve. It ends with your first **team assignment**, turned in on Google Classroom before 9:30 AM
on the next class day (Step 9). If you are stuck, the instructor is in the office all
afternoon; drop by any time.

Leave today with **a working team repository** on both laptops, **a README** (your project's front page), **2–3
candidate ideas**, and **a chatbot-versus-agent comparison** on your favourite idea. You make your final choice in
Session 2.

**Where things happen.** Each step says which window to use:
- **The browser:** for websites such as github.com and claude.ai.
- **The terminal:** the window where you type commands. Its line starts with `PS` on Windows or ends with `%` on a Mac.
- **Claude Code:** the AI coding assistant, which runs inside the terminal after you type `claude`. It shows a box
  with a `>` where you type in plain English.
- **Word** (or Google Docs, in the browser): for the first draft of your README, in Step 7.

> **Before any piece of work: the four questions** (from the *Professional Habits Card*)
> 1. What exactly should this do, and how will I know it works?
> 2. What is the smallest safe step?
> 3. How do I undo it?
> 4. Who reviews it? (You read every change; your teammate agrees.)

---

## Step 1. Finish your laptop setup (up to 30 minutes)

**Why:** nothing else today works without it.

1. Open the *Setup card: start here, from zero*.
2. Go to its last table, **"Final check"**, and run the five lines in the terminal.
3. If all five answer as shown, go on. If one fails, go back to that Part of the card and repeat it.
4. Check you have applied for the **GitHub Student Developer Pack** (free student tools from GitHub). In the browser,
   go to `https://education.github.com/pack` and sign in to GitHub with your university email account. If the page
   shows your application as approved or pending, go to Step 2. If not, follow Part 7, step 4 of the *Setup card:
   start here, from zero* now. Approval takes about three days; you do not need to wait for it.

## Step 2. Create your team's repository (about 45 minutes)

**Why:** a repository is your project folder with every saved version kept, shared between both laptops through the
GitHub website. Everything your team builds this course goes in it.

1. Open the *Setup card: your team's repository on GitHub*.
2. Do Parts A to F in order.
3. Tick the four boxes under "You are on track if…" on that card before moving on.

At the end of Step 2, each of you has Claude Code open inside your team's folder. If you closed it, reopen it:
open a terminal, then type these three lines, pressing `Enter` after each (use your own repository name in place of
`loan-watch`).

Windows:
```text
cd C:\dev
```
Mac:
```text
cd ~/dev
```
Then, on both:
```text
cd loan-watch
```
```text
claude
```
**You should see** the Claude Code box with a `>`.

## Step 3. Explore finance workflows (about 45 minutes)

**Why:** a good product starts from a real, painful task. A workflow is the series of steps someone follows to get
a job done. You are looking for ones that are slow, done by hand, heavy on documents, or dependent on human judgement.

Start from this morning's areas: banking, lending, payments, AML/KYC (anti-money-laundering and know-your-customer
checks), fraud, collections (recovering overdue payments) and insurance.

1. Pick one area each, so the team covers two.
2. In Claude Code, paste this prompt. Replace `lending to small businesses` with your area.
   ```text
   I am designing an AI-agent product for Indian banks, NBFCs (non-bank lenders) or insurers.
   Give me 10 workflows in lending to small businesses where a person today reads documents
   or data, makes a judgement, and delays or errors are costly. For each: who does it, what
   data they use, what goes wrong, and whether an agent, ordinary software or a human is the
   right fit. Do not create or change any files.
   ```
   **You should see** a numbered list of ten workflows. Claude Code should not ask for any permission here, because
   it is only answering.
3. Push back on the answer. Paste:
   ```text
   Which three of these would a bank actually pay for, and why? Which would it never pay for?
   ```
4. Tell your teammate the two workflows that surprised you most.

## Step 4. Shortlist 2–3 ideas (about 45 minutes)

**Why:** writing an idea down in a fixed shape shows quickly whether it is real. Your notes go in `LOG.md`, the
team log (a notes file) that is already in your repository.

Decide who types for this step and for Step 7: **only one teammate changes files today** (the rule on the
repository card). The other reads and questions.

1. Talk through your favourite 2–3 workflows and agree, for each one, the five points below.
   - **Target user:** who uses it.
   - **Pain today:** what goes wrong now.
   - **What the agent does:** in steps.
   - **What a human must still decide.**
   - **Data:** what public or synthetic (made-up) data could stand in for real data.
2. In Claude Code, paste this prompt with your own answers in place of the example. Repeat it for each idea.
   ```text
   Add an idea card to LOG.md under a new heading "Session 1 idea cards". Use exactly these
   five labels and my words.
   Idea name: Early-warning check for small-business loans
   Target user: credit analyst at an NBFC
   Pain today: warning signs sit in separate reports and are noticed months late
   What the agent does: reads GST and bank data, lists possible explanations, checks each one
   What a human must still decide: whether to call the borrower or change the credit limit
   Data: made-up GST returns and bank statements
   Show me the change before you save it.
   ```
3. Claude Code shows the new lines, marked with `+`. Read them, then choose **Yes**.
   **You should see** it confirm that `LOG.md` was updated.

## Step 5. Quick competitor check (about 30 minutes)

**Why:** if a product already does this well, you need a different angle.

1. In the browser, go to `https://claude.ai` and sign in with your course account. (You may also use Claude Code;
   both can search the web.)
2. For each idea, paste this prompt, with your idea in place of the example:
   ```text
   Search the web. Which fintech companies or bank tools in India already offer an
   early-warning check for small-business loans? For each, give the company's website, what
   the product does, and what it does not do. Say clearly if you are unsure something exists.
   ```
3. **Check every company it names.** Open the website it gives. AI tools sometimes invent companies and products.
   Cross out any you cannot find.
4. For each idea, agree one sentence: "Nobody yet does ___."

## Step 6. Chatbot versus agent, on your own idea (about 45 minutes)

**Why:** this morning you saw the Detective Agent demo. Doing the same comparison on your own idea shows where an
agent adds value over a chat.

1. In Claude Code (the teammate who is typing today), paste this prompt with your favourite idea in place of the example:
   ```text
   Create a folder called scratch/session-01-case containing 3 or 4 small fictional, synthetic
   files (one or two CSV files, which are simple tables, and a short text note) for one
   realistic case in this workflow: an early-warning check for small-business loans. Include
   at least one detail that only shows up when you compare two of the files. Tell me the file
   names, but do not tell me the hidden detail.
   ```
2. It asks permission to create the files. Read each request and choose **Yes**.
   **You should see** a list of the file names it created.
3. **The chatbot.** In the browser, open `https://claude.ai` and start a new chat. Click the **+** (attach) button
   beside the message box, choose **one** of the new files (they are in your repository folder, inside `scratch`,
   then `session-01-case`), and type the main question your target user would ask, for example:
   ```text
   Is anything wrong with this borrower?
   ```
4. **The agent.** In Claude Code, ask the same question, and add:
   ```text
   Is anything wrong with this borrower? Use all the files in scratch/session-01-case and
   run any analysis you need. Explain how you checked.
   ```
   Approve the commands it asks to run (**Yes**), after reading each one.
5. Compare the two answers and note what the agent did that the chat could not: read several files, ran code,
   compared one file against another, asked your permission. Did either find the hidden detail?
6. Watch for the **agent loop** from this morning as Claude Code works: it gathers context (reads files), acts
   (runs code), then checks its result.

## Step 7. Write your README in Word, then turn it into `README.md` (about 30 minutes)

**Why:** a README is your project's front page: GitHub shows it under the list of files, so anyone who opens your
repository sees who you are and what you are building. You write it first in Word, where you are comfortable. Then
Claude Code turns it into Markdown (plain text with a few marks: `#` for a heading, `-` for a bullet), the format
every project file in this course uses, as you saw this morning.

Agree the words together. The teammate who types today does the clicks.

1. **Open Word.** Windows: press the `Windows` key, type `word`, press `Enter`. Mac: press `Cmd+Space`, type `word`,
   press `Enter`. Click **Blank document**.
   No Word on your laptop? In the browser, go to `https://docs.google.com`, sign in with your university Google
   account and click **Blank document**. Point 3 says how to save it.
2. **Write a short page**, with your own words in place of the example:
   ```text
   Loan Watch
   Team: Asha Patel and Ravi Shah
   Our idea so far: early warnings for small-business loans, so credit analysts see trouble months sooner.
   Who does what
   Asha: types in Claude Code this week
   Ravi: research and review
   ```
   Make the first line a heading: click in it, then click **Heading 1** (Word: on the **Home** tab; Google Docs: in
   the style box that says **Normal text**). Select the last two lines and click the **bullets** button (the icon
   with dots and lines).
3. **Save it in your course folder**, next to your repository folder, not inside it (so the Word file is never sent
   to GitHub). Name it `readme-draft`.
   - Word on Windows: **File**, **Save As**, **Browse**. Click in the address bar at the top, type `C:\dev`, press
     `Enter`. Type `readme-draft` as the file name and click **Save**.
   - Word on a Mac: **File**, **Save As**. Press `Cmd+Shift+G`, type `~/dev`, press `Enter`. Type `readme-draft` as
     the name and click **Save**.
   - Google Docs: **File**, **Download**, **Microsoft Word (.docx)**. The file goes to your **Downloads** folder.
     Open File Explorer (Windows: `Windows+E`) or Finder (Mac: click the Finder icon in the Dock), find
     `readme-draft.docx` (rename it to that if needed: right-click, **Rename**) and drag it into `C:\dev` (Mac: the
     `dev` folder in your home folder).
4. **Turn it into `README.md`.** In Claude Code, paste this prompt.

   Windows:
   ```text
   Read the Word file C:\dev\readme-draft.docx (it is outside this folder; only read it). Turn
   its text into Markdown and put it at the very top of README.md, above everything already
   there: the first line as a # heading, the list as - bullets. Keep the rest of README.md
   exactly as it is. If you cannot open a Word file directly, read its text with Python's
   built-in zipfile module and install nothing. Show me the change before you save it.
   ```
   Mac:
   ```text
   Read the Word file ~/dev/readme-draft.docx (it is outside this folder; only read it). Turn
   its text into Markdown and put it at the very top of README.md, above everything already
   there: the first line as a # heading, the list as - bullets. Keep the rest of README.md
   exactly as it is. If you cannot open a Word file directly, read its text with Python's
   built-in zipfile module and install nothing. Show me the change before you save it.
   ```
   Claude Code asks permission to read a file outside your project, and perhaps to run a short command. Both only
   read: choose **Yes**.
5. Claude Code shows the new lines, marked with `+`. Check them against your Word page: `# Loan Watch` at the top,
   the bullets starting with `-`. Choose **Yes**. **You should see** it confirm that `README.md` was updated.
6. **Save it and send it to GitHub.** Paste:
   ```text
   Commit this change with a clear message and push it to GitHub. Tell me the commit message
   you used.
   ```
   Approve each command (**Yes**). **You should see** it report that the push succeeded.
7. **Check it in the browser.** Open your repository page on github.com and refresh. Scroll down below the list of
   files. **You should see** your page at the top of the README, as a large heading with bullets, not with `#` and
   `-` marks. Take a screenshot of this page for today's assignment: Windows `Windows key + PrtScn` (saved in
   **Pictures**, then **Screenshots**); Mac `Cmd + Shift + 3` (saved on the **Desktop**).

## Step 8. Fill in today's log (10 minutes)

**Why:** the log is your team's memory of what you built and decided. It also helps you write today's reflection sheet.

The teammate who typed today does this step.

1. In Claude Code, paste this prompt, with your own words in place of the examples:
   ```text
   In LOG.md, fill in the "Session 1" entry. Built: team repository set up, README, three idea cards.
   Broke / stuck on: Python install on one laptop. Decisions and why: we prefer the lending
   idea because the data is easy to make up. Show me the change before you save it.
   ```
   Read the change and choose **Yes**.
2. Type `/usage` and press `Enter` to see how much of your plan the afternoon used. Note the figure for your reflection sheet. Press `Esc` to close it.

## Step 9. Save your work and turn in today's assignment (30 minutes, required)

**Why:** work that exists only on one laptop can be lost, and each afternoon ends with a short team assignment so
the instructor can see your progress and help early. This step does both: it commits your work (saves a version),
pushes it (sends it to GitHub), labels it `session-01`, and turns it in on Google Classroom.

1. Open *Afternoon Assignments* (your instructor shares it on Google Classroom) and find **Session 1**.
2. **Together, without AI**, write today's one-page reflection sheet: Step 1 of "How to submit".
   Then the teammate who typed today: follow its section **"How to submit"**, Steps 2 to 4, using `01` as the session
   number.
3. Check in the browser. Open your repository page on github.com and refresh. **You should see** your new commit
   message above the file list.
4. Both teammates: follow Steps 5 to 7 of "How to submit". **You should see** "Turned in" on Google Classroom, on
   **both** teammates' accounts.
5. The other teammate, in Claude Code:
   ```text
   Pull the latest changes from GitHub and tell me what changed.
   ```
   **You should see** today's README and idea cards arrive on the second laptop.
6. Both: type `/exit` to leave Claude Code, then close the terminal.

Deadline: before 9:30 AM on the next class day.

---

## You are on track if…

- [ ] Both laptops run Claude Code inside the team repository, and the tests passed on both.
- [ ] Your repository page on github.com shows your README at the top, as a heading and bullets.
- [ ] `LOG.md` on GitHub has 2–3 idea cards.
- [ ] You have compared a chatbot and an agent on your favourite idea (Step 6).
- [ ] Today's assignment shows "Turned in" on Google Classroom for both teammates.
- [ ] You know roughly who the competitors are, and you have checked that they exist.
- [ ] You can say in one sentence why each idea needs an *agent* and not a chatbot or ordinary software.

## If you get stuck

| What you see | Try this |
|---|---|
| A problem installing or signing in | The "If you get stuck" table on the *Setup card: start here, from zero* |
| A problem with GitHub, cloning, tests or pushing | The "If you get stuck" table on the *Setup card: your team's repository on GitHub* |
| Claude Code cannot see your files | You started it in the wrong folder. Type `/exit`, then follow the three lines at the end of Step 2 |
| You typed a prompt and got "is not recognized" or "command not found" | You typed it in the terminal, not in Claude Code. Type `claude` first |
| Claude Code asks to do something you do not understand | Choose **No**, then type: `Explain in plain words what you want to do and why.` |
| Claude Code made a change you do not want | Type: `Undo the last change you made and show me the result.` Nothing is permanent until you commit |
| "You have reached your usage limit" | Stop using Claude Code for now. Continue Steps 3 and 5 in Google AI Studio (Gemini), one of your free back-up accounts, and do Steps 8 and 9 when the limit resets (before the deadline) |
| Claude Code says it cannot read the Word file | In Word, click **File**, **Save As**, choose the same folder, set the file type to **Plain Text (.txt)** and click **Save** (click **OK** if Word asks about encoding). Then paste the Step 7 prompt again with `readme-draft.txt` in place of `readme-draft.docx` |
| Claude Code says `readme-draft.docx` does not exist | It is saved somewhere else, or with another name. Open File Explorer or Finder, find it (often in **Documents** or **Downloads**) and drag it into `C:\dev` (Mac: the `dev` folder), then try again |
| The README on GitHub still shows `#` or `-` marks | The marks need a space after them (`# Loan Watch`, `- Asha`). Type: `Fix the Markdown at the top of README.md so GitHub shows a heading and bullets, then commit and push.` |
| Both of you changed `LOG.md` and the push is rejected | Type: `Pull the latest changes from GitHub, keep both sets of notes, then push.` From now on, one person types |
| Still stuck after about 20 minutes | Come to the instructor's office with your laptop and what you tried |

## If you are ahead (optional)

Nothing here is part of today's assignment.

- **See how a spec looks (10 minutes).** From Session 3, every feature you build starts from a spec: a plain written
  description of what the feature must do, with numbered requirements (conditions it must meet). Your repository
  already contains one. In Claude Code, paste:
  ```text
  Read specs/000-starter-agent/spec.md and explain to me, in plain words, what a spec is and
  what the first three requirements in this one mean. Do not change any files.
  ```
  **You should see** a short explanation and three requirements described in everyday language.
- **See where your project documents will live (5 minutes).** Your repository also has a `docs` folder for your
  product's own documents: why it exists, how it is built, what happens when, and why each important choice was
  made. In Claude Code, paste:
  ```text
  Read docs/README.md and docs/decisions/0001-record-decisions.md and explain to me, in plain
  words, what each of the four folders in docs is for and what a decision record is. Do not
  change any files.
  ```
  **You should see** the four folders (`Products`, `Design`, `Planning` and `decisions`) explained, and a decision
  record (also called an ADR: a short numbered file that records one important choice, why it was made, and what it
  costs) described. You start filling these files in Session 2, and from Session 3 Spec Kit keeps them up to date.
- Repeat Step 6, part 4, with a different model. Type `/model`, choose another one with the arrow keys and `Enter`,
  ask the same question, and compare the answer and the `/usage` figure.
- Write a fourth idea card for the workflow you rejected, and note why you rejected it.

## Ground rules

- Use only synthetic (made-up) or public data. Never use real customer data, passwords or confidential data from any institution.
- Read what Claude Code changes. If you cannot explain a change, ask it to explain.
- Never approve a request you do not understand.
