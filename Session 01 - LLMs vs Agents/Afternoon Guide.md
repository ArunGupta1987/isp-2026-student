# Session 1 afternoon: your team's project, and your first ideas

**1:00–6:00 PM · With your teammate** · The instructor is in the office all afternoon.

By 6:00 you will have your team's repository (your project folder on GitHub) on both laptops, a README, two or three
ideas, and a chatbot-versus-agent comparison. Each step says where to type: the **terminal**, **Claude Code** (type
`claude` in the terminal; it shows a `>` box) or the **browser**.

Decide now who is **Teammate A** (creates the repository) and **Teammate B**.

## Part 1. Set up (about 1 hour 30 minutes)

### Step 1. Check your laptop (both)
In the terminal, run the six lines of the "Final check" slide in this morning's *Set up your laptop* slides
(`Set up your laptop and Git.pdf`, in this folder). If one fails, redo that step of the slides first.

### Step 2. Get the course repository (both)
1. In the terminal: `cd C:\dev` (Mac: `cd ~/dev`).
2. Then:
   ```text
   gh repo clone ArunGupta1987/isp-2026-student
   ```
   **You should see** `Cloning into 'isp-2026-student'...`. Skip this step if you already have it.

### Step 3. Create your team's repository (Teammate A only)
Agree a name for your repository (small letters and hyphens, for example `loan-watch`) and get Teammate B's GitHub
username (for example `ravi-shah`).

1. In the terminal, still in `C:\dev` (Mac `~/dev`), type `claude`. If it asks whether to trust the folder, choose **Yes**.
2. Paste this prompt. Change **only** `loan-watch` and `ravi-shah` in the first line:
   ```text
   Our repository name is loan-watch. My teammate's GitHub username is ravi-shah. Make our team's repository from the course starter, in these steps, in order. Before each step, tell me in one plain sentence what it does. Do not change the contents of any file.
   1. Make a new folder in this folder, named with our repository name, and unzip isp-2026-student/starter.zip into it.
   2. In that new folder, run: git init -b main
   3. Then: git add -A
   4. Then: git commit -m "Start from the course starter"
   5. Then create our public repository on GitHub and upload the folder: gh repo create (our repository name) --public --source . --remote origin --push
   6. Then invite my teammate: gh api -X PUT "repos/{owner}/{repo}/collaborators/(my teammate's username)"
   7. Finally, tell me our repository's web address and how many files it has.
   ```
3. Claude Code asks permission before each command. Check it uses your name, then choose **Yes**.
   **You should see** your address, such as `https://github.com/asha-patel/loan-watch`, and about 175 files.
   Send the address to Teammate B.
4. Type `/exit`.

Your repository is **public**: anyone can see it, only your team can change it. Never put a key, a password or real
customer data in it.

### Step 4. Open it on both laptops
- **Teammate B:** accept the invitation in your university email (**View invitation → Accept invitation**). Then in
  the terminal, in `C:\dev` (Mac `~/dev`), clone it with Teammate A's address:
  ```text
  gh repo clone asha-patel/loan-watch
  ```
- **Both:** go into the folder and start Claude Code (use your own name):
  ```text
  cd loan-watch
  ```
  ```text
  claude
  ```
  This is how you start work every day from now on.

### Step 5. Set the project up and run its tests (both)
1. In Claude Code, paste:
   ```text
   Set up this project by following the Quick start section of README.md: create the Python virtual environment, install the requirements, copy .env.example to .env, run the example agent, then run the tests. Before each command, tell me in one plain sentence what it does. At the end, tell me how many tests passed.
   ```
2. Choose **Yes** at each permission. Installing takes 10–15 minutes and may print nothing for a while: do not close
   the window. **You should see** a line like `56 passed`. Note it for today's assignment.

## Part 2. Find your problem (about 2 hours 30 minutes)

Only **one teammate types** in Claude Code today; the other reads and questions.

### Step 6. Explore finance workflows
1. Pick one area each: banking, lending, payments, AML/KYC (customer checks), fraud, collections or insurance.
2. In Claude Code, paste (with your area in place of `lending to small businesses`):
   ```text
   I am designing an AI-agent product for Indian banks, NBFCs or insurers. Give me 10 workflows in lending to small businesses where a person reads documents or data, makes a judgement, and delays or errors are costly. For each: who does it, what data they use, what goes wrong, and whether an agent, ordinary software or a human is the right fit. Do not change any files.
   ```
3. Then: `Which three of these would a bank actually pay for, and why?`

### Step 7. Write down 2–3 ideas
For each idea, paste this with your own words, then read the change and choose **Yes**:
```text
Add an idea card to LOG.md under the heading "Session 1 idea cards", with these five labels and my words.
Idea name: Early-warning check for small-business loans
Target user: credit analyst at an NBFC
Pain today: warning signs sit in separate reports and are noticed months late
What the agent does: reads GST and bank data, lists possible explanations, checks each one
What a human must still decide: whether to call the borrower or change the credit limit
Data: made-up GST returns and bank statements
Show me the change before you save it.
```

### Step 8. Check the competition
In the browser, at `https://claude.ai`, paste for each idea:
```text
Search the web. Which companies in India already offer an early-warning check for small-business loans? Give each one's website and what it does not do. Say if you are unsure something exists.
```
Open every website it names: AI sometimes invents companies. Agree one sentence per idea: "Nobody yet does ___."

### Step 9. Chatbot versus agent, on your favourite idea
1. In Claude Code, paste (choose **Yes** when it asks to create the files):
   ```text
   Create a folder scratch/session-01-case with 3 or 4 small fictional files (one or two CSV tables and a short note) for one case in this workflow: an early-warning check for small-business loans. Hide one detail that only shows when you compare two files. Tell me the file names, not the detail.
   ```
2. **The chatbot:** at `https://claude.ai`, start a new chat, attach **one** of the files (click **+**; they are in
   your repository folder, under `scratch`), and ask: `Is anything wrong with this borrower?`
3. **The agent:** in Claude Code, ask:
   ```text
   Is anything wrong with this borrower? Use all the files in scratch/session-01-case and run any analysis you need. Explain how you checked.
   ```
4. Note what the agent did that the chat could not (read several files, ran code, compared them), and whether
   either found the hidden detail.

## Part 3. Save and submit (about 1 hour)

### Step 10. Write your README in Word, then put it on GitHub
1. In Word (or Google Docs), write a short page: your product's name as a **Heading 1**, the team, your idea so far,
   and who does what as bullets.
2. Save it as `readme-draft.docx` in `C:\dev` (Mac `~/dev`), **next to** your repository folder, not inside it.
   (Google Docs: **File → Download → Microsoft Word**, then move it there.)
3. In Claude Code, paste (Mac: `~/dev/readme-draft.docx`):
   ```text
   Read C:\dev\readme-draft.docx (only read it). Turn its text into Markdown and put it at the very top of README.md, above everything already there: the first line as a # heading, the list as - bullets. If you cannot open a Word file directly, read it with Python's built-in zipfile module and install nothing. Show me the change first.
   ```
4. Choose **Yes**, then paste: `Commit this change with a clear message and push it to GitHub.`
5. In the browser, refresh your repository page. **You should see** your README as a heading with bullets. Take a
   screenshot (Windows `Windows+PrtScn`; Mac `Cmd+Shift+3`).
6. The other teammate, in Claude Code: `Pull the latest changes from GitHub.` **You should see** the README arrive.

### Step 11. Fill in today's log
In Claude Code (your own words), then choose **Yes**:
```text
In LOG.md, fill in the "Session 1" entry. Built: team repository, README, idea cards. Stuck on: [...]. Decided: [...]. Show me the change first.
```
Type `/usage` and note the figure for your reflection. Press `Esc`.

### Step 12. Submit today's assignment
Follow **"Submitting each afternoon's assignment"** in the course README (the front page of `isp-2026-student`),
with `01` as the session number. Due before 9:30 AM on the next class day.

## Today's assignment: Your team's project, and three ideas

**Why:** everything you build lives in your repository, and a good product starts from a real, painful task.
**Build:**
1. The team repository, created from the course starter, on both laptops, with the tests passing (Steps 2 to 5).
2. A `README.md`: team name, members, who does what, your ideas so far.
3. Two or three idea cards in `LOG.md` (target user, pain today, what the agent does, what a human must decide, data).
4. The chatbot-versus-agent comparison on your favourite idea (Step 9).

**Your reflection sheet must cover** (with links where asked):
- [ ] Link to your team's public repository
- [ ] The test result line ("... passed") from **both** laptops
- [ ] The 2–3 idea cards
- [ ] Chatbot versus agent: the question asked, what each answered, what the agent did that the chat could not
- [ ] Screenshot: the repository page on github.com showing `README.md`

## If you get stuck

| What you see | Try this |
|---|---|
| "is not recognized" or "command not found" after typing a prompt | You typed it in the terminal. Type `claude` first |
| Claude Code cannot find `isp-2026-student/starter.zip` or `README.md` | Wrong folder. Type `/exit`, `cd` into the right folder (Step 3: `C:\dev`; afterwards your repository), then `claude` |
| `gh repo create` says the name already exists | Pick another name and paste the Step 3 prompt again |
| The invitation step fails ("Not Found") | The username is misspelled. On your repository page: **Settings → Collaborators → Add people** |
| The push is rejected ("fetch first") | In Claude Code: `Pull the latest changes from GitHub, then push my commit.` |
| Still stuck after about 20 minutes | Come to the instructor's office with your laptop and what you tried |
