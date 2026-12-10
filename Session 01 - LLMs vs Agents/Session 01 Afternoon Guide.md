# Session 1 afternoon: your team's project, and your first ideas

**1:00–6:00 PM · With your teammate**

By 6:00 you will have your team's repository (your project folder on GitHub) on both laptops, a README, two or three ideas for your agentic project, and a reflections note. Each step says where to type: the **terminal**, **Claude Code** (type `claude` in the terminal; it shows a `>` box) or the **browser**.

Decide now who is **Teammate A** (creates the repository) and **Teammate B**.

## Part 1. Set up

### Step 1. Get the course repository (both)

1. In the terminal: `cd C:\dev` (Mac: `cd ~/dev`).
2. Then:

```text
gh repo clone ArunGupta1987/isp-2026-student
```

**You should see** `Cloning into 'isp-2026-student'...`. Skip this step if you already have it.

### Step 2. Create your team's repository (Teammate A only)

### Step 3. Open it on both laptops

- **Teammate B:** accept the invitation in your university email (**View invitation → Accept invitation**). Then in the terminal, in `C:\dev` (Mac `~/dev`), clone it with Teammate A's address:

```text
gh repo clone asha-patel/loan-watch
```

- **Both:** go into the folder and start Claude Code (use your own name):

```text
cd loan-watch
claude
```

This is how you start work every day from now on.

## Part 2. Find your problem

### Step 3. Explore finance workflows

1. Pick one area each: banking, lending, payments, AML/KYC (customer checks), fraud, collections or insurance.
2. In Claude Code, paste (with your area in place of `lending to small businesses`):

```text
I am designing an AI-agent product for Indian banks, NBFCs or insurers. Give me 10 workflows in lending to small businesses where a person reads documents or data, makes a judgement, and delays or errors are costly. For each: who does it, what data they use, what goes wrong, and whether an agent, ordinary software or a human is the right fit. Do not change any files.
```

3. Then: `Which three of these would a bank actually pay for, and why?`

### Step 4. Write down 2–3 ideas for your agentic project that appeal to you

### Step 5. Check the competition

In the browser, at `https://claude.ai`, paste for each idea:

```text
Search the web. Which companies in India already offer [your idea]? Give each one's website and what it does not do. Say if you are unsure something exists.
```

Open every website it names: AI sometimes invents companies. Agree one sentence per idea: "Nobody yet does ___."

## Part 3. Save and submit

### Step 6. Write your README in Word, then put it on GitHub

1. In Word (or Google Docs), write a short page: your product's name as a **Heading 1**, the team, your idea so far, and who does what as bullets.
2. Save it as `readme-draft.docx` in `C:\dev` (Mac `~/dev`), **next to** your repository folder, not inside it. (Google Docs: **File → Download → Microsoft Word**, then move it there.)
3. In Claude Code, paste (Mac: `~/dev/readme-draft.docx`):

```text
Read C:\dev\readme-draft.docx (only read it). Turn its text into Markdown and put it at the very top of README.md, above everything already there: the first line as a # heading, the list as - bullets. If you cannot open a Word file directly, read it with Python's built-in zipfile module and install nothing. Show me the change first.
```

4. Choose **Yes**, then paste: `Commit this change with a clear message and push it to GitHub.`
5. In the browser, refresh your repository page. **You should see** your README as a heading with bullets. Take a screenshot (Windows `Windows+PrtScn`; Mac `Cmd+Shift+3`).
6. The other teammate, in Claude Code: `Pull the latest changes from GitHub.` **You should see** the README arrive.

### Step 7. Fill in today's log

### Step 8. Submit today's assignment

## Today's assignment: Your team's project, and three ideas

**Why:** everything you build lives in your repository, and a good product starts from a real, painful task. **Build:**

1. The team repository, created from the course starter, on both laptops.
2. A `README.md`: team name, members, who does what, your ideas so far.
3. Two or three agentic project ideas in `ideas.md` (target user, pain today, what the agent does, what a human must decide, data).
