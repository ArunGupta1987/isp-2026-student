# Session 1 afternoon: your team's project, and your first ideas

**1:00–6:00 PM · With your teammate**

By 6:00 you will have your team's repository (your project folder on GitHub) on both laptops, a README, two or three
ideas for your agentic project, and a reflections note. Each step says where to type: the **terminal** (the window
where you type commands), **Claude Code** (type `claude` in the terminal; it shows a `>` box where you type in plain
English) or the **browser**. To paste, press `Ctrl+V` (Windows) or `Cmd+V` (Mac), then `Enter`.

Decide now who is **Teammate A** (creates the repository) and **Teammate B**.

## Before you start: is your laptop ready? (both)

You set up your laptop this morning. Open a **new** terminal (Windows: press the Windows key, type `powershell`,
click **Windows PowerShell**. Mac: press `Cmd+Space`, type `terminal`, press `Enter`) and type each line:

| Type | You should see |
|---|---|
| `cd C:\dev` (Mac: `cd ~/dev`) | the line now shows `dev` |
| `git config --global user.name` | your name |
| `claude --version` | numbers and `(Claude Code)` |
| `gh auth status` | `Logged in to github.com` and your username |
| `python --version` (Mac: `python3 --version`) | `Python 3.` and numbers |

All five answered as shown? Go to Step 1. If one did not, do that part of the set-up below, then check again.
Every set-up step is safe to do twice. After installing anything, close the terminal and open a new one.

<details>
<summary><b>Set-up steps (open only if a line above failed)</b></summary>

1. **Course folder** (terminal): `mkdir C:\dev`, then `cd C:\dev` (Mac: `mkdir ~/dev`, then `cd ~/dev`). "Already
   exists" is fine.
2. **Git**, the tool that saves versions of your files.
   Windows: in the browser go to `git-scm.com/downloads/win`, click "64-bit Git for Windows Setup", open the file,
   click **Next** on every screen, then **Install** and **Finish**.
   Mac: in the terminal type `git --version`; if a window offers the "command line developer tools", click
   **Install**, then **Agree**, and wait 5 to 15 minutes.
3. **Tell Git who you are** (terminal), one line at a time, with your own name and university email:
   ```text
   git config --global user.name "Asha Patel"
   git config --global user.email "asha.patel@ahduni.edu.in"
   git config --global init.defaultBranch main
   ```
   **You should see** nothing: that means it worked.
4. **Claude Code** (terminal). Windows: `irm https://claude.ai/install.ps1 | iex`. Mac:
   `curl -fsSL https://claude.ai/install.sh | bash`. Then, in a new terminal: `cd C:\dev` (Mac `cd ~/dev`), type
   `claude`, choose **Claude account with subscription**, sign in in the browser with the course's Claude account and
   click **Authorize**. If asked whether you trust the folder, choose **Yes**. Type `/exit` when you see the `>` box.
5. **Python** (browser): go to `python.org/downloads`, click **Download Python**, open the file. Windows: tick
   **Add python.exe to PATH** (it lets the terminal find Python), then **Install Now**. Mac: **Continue** on each screen, then **Install**.
6. **GitHub account** (browser): go to `github.com`, click **Sign up**, use your university email and a username you
   would put on a CV (for example `asha-patel`). Type the code GitHub emails you.
7. **Connect the terminal to GitHub**: in the browser, go to `cli.github.com`, download and install it. In a new
   terminal type `gh auth login`; choose **GitHub.com**, **HTTPS**, **Yes**, **Login with a web browser**; type the
   one-time code in the browser and click **Authorize github**. **You should see** `Logged in as` and your username.

</details>

**Two safety rules.** When Claude Code asks permission to do something, read it and choose **Yes** only if you
understand it. Never type a password, an API key (a secret code that unlocks a paid service) or real customer data
into Claude Code or any AI chat.

## Four Git words you will use today

- **Repository** (repo): your project folder plus every saved version of it. On GitHub, it lives online too.
- **Commit**: one save point, a snapshot of every file with a short message saying what changed.
- **Push**: send your commits from your laptop up to GitHub. **Pull**: bring your teammate's commits down.
- **Clone**: copy a repository from GitHub onto your laptop, the first time.

You never have to type Git commands yourself: say this to Claude Code and it runs them, asking first.

| You want to… | Say this to Claude Code |
|---|---|
| See what changed | `What has changed since the last commit?` |
| Save your work | `Commit these changes with a clear message.` |
| Share with your teammate | `Push my commits to GitHub.` |
| Get your teammate's work | `Pull the latest changes from GitHub.` |

## Part 1. Set up

### Step 1. Get the course repository (both)

The course repository holds every session's materials; you copy it to your laptop once.

1. In the terminal: `cd C:\dev` (Mac: `cd ~/dev`).
2. Then:

```text
gh repo clone ArunGupta1987/isp-2026-student
```

**You should see** `Cloning into 'isp-2026-student'...`. Skip this step if you already have it. Each morning after
this, get the new session's files with `cd isp-2026-student`, then `git pull`.

### Step 2. Create your team's repository (Teammate A only)

Your team's product will live in its own public repository on GitHub. Agree a name (small letters and hyphens, for
example `loan-watch`) and get Teammate B's GitHub username (for example `ravi-shah`).

1. In the terminal, in `C:\dev` (Mac `~/dev`), type `claude`. If it asks whether to trust the folder, choose **Yes**.
2. Paste this prompt. Change **only** `loan-watch` and `ravi-shah` in the first line:

```text
Our repository name is loan-watch. My teammate's GitHub username is ravi-shah. Make our team's repository, in these steps, in order. Before each step, tell me in one plain sentence what it does.
1. Make a new folder in this folder, named with our repository name, and go into it.
2. Create README.md with one line: # loan-watch
3. Run: git init
4. Then: git add -A
5. Then: git commit -m "Start our project"
6. Then create our public repository on GitHub and upload the folder: gh repo create (our repository name) --public --source . --remote origin --push
7. Then invite my teammate: gh api -X PUT "repos/{owner}/{repo}/collaborators/(my teammate's username)"
8. Finally, tell me our repository's web address.
```

3. Claude Code asks permission before each command. Check it uses your names, then choose **Yes**.
   **You should see** your address, such as `https://github.com/asha-patel/loan-watch`. Send it to Teammate B.
4. Type `/exit`.

Your repository is **public**: anyone can see it, only your team can change it. Never put a key, a password or real
customer data in it.

### Step 3. Open it on both laptops

- **Teammate B:** accept the invitation in your university email (**View invitation → Accept invitation**). Then in
  the terminal, in `C:\dev` (Mac `~/dev`), clone it with Teammate A's address:

```text
gh repo clone asha-patel/loan-watch
```

- **Both:** go into the folder and start Claude Code (use your own repository name):

```text
cd loan-watch
claude
```

This is how you start work every day from now on. **You should see** the Claude Code box with `>`.

## Part 2. Find your problem

Only **one teammate types** in Claude Code from here; the other reads and asks questions.

### Step 4. Explore finance workflows

1. Pick one area each: banking, lending, payments, AML/KYC (customer checks), fraud, collections or insurance.
2. In Claude Code, paste (with your area in place of `lending to small businesses`):

```text
I am designing an AI-agent product for Indian banks, NBFCs or insurers. Give me 10 workflows in lending to small businesses where a person reads documents or data, makes a judgement, and delays or errors are costly. For each: who does it, what data they use, what goes wrong, and whether an agent, ordinary software or a human is the right fit. Do not change any files.
```

3. Then: `Which three of these would a bank actually pay for, and why?` **You should see** three workflows, each with
   a reason. Nothing in your folder changes.

### Step 5. Write down 2–3 ideas for your agentic project that appeal to you

For each idea, paste this into Claude Code with your own words after each label, then read the change and choose
**Yes**:

```text
Add an idea card to ideas.md (create the file if it does not exist) under the heading "Session 1 ideas", with these labels and my words.
Idea name: Early-warning check for small-business loans
Target user: credit analyst at an NBFC
Pain today: warning signs sit in separate reports and are noticed months late
What the agent does: reads GST and bank data, lists possible explanations, checks each one
What a human must still decide: whether to call the borrower or change the credit limit
Data: made-up GST returns and bank statements
Show me the change before you save it.
```

**You should see** a new file `ideas.md` with one card per idea. Stuck for ideas? Open `Reserve Projects.md` in this
folder for five ready-made ones.

### Step 6. Check the competition

In the browser, at `https://claude.ai`, paste for each idea:

```text
Search the web. Which companies in India already offer [your idea]? Give each one's website and what it does not do. Say if you are unsure something exists.
```

Open every website it names: AI sometimes invents companies. Agree one sentence per idea: "Nobody yet does ___."

## Part 3. Save and submit

### Step 7. Write your README in Word, then put it on GitHub

The README is the front page of your repository; GitHub shows it under your list of files.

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
   screenshot (Windows `Windows+PrtScn`, saved in **Pictures → Screenshots**; Mac `Cmd+Shift+3`, saved on the
   **Desktop**).
6. The other teammate, in Claude Code: `Pull the latest changes from GitHub.` **You should see** the README arrive.

### Step 8. Fill in today's log

The log is your team's diary: one short entry per session. In Claude Code, paste with your own words in the
brackets, then choose **Yes**:

```text
Create LOG.md if it does not exist, and add a "Session 1" entry. Built: team repository, README, ideas. Stuck on: [...]. Decided: [...]. Show me the change first.
```

Then type `/usage`, note the figure for your reflection, and press `Esc`.

### Step 9. Submit today's assignment (both teammates)

Due **before 9:30 AM on the next class day**.

1. **Together, without AI**, write a one-page reflection sheet in Google Docs: what you set out to do, what you did,
   what did not work and why, what you learned, what comes next, and who did what. Cover every point in today's
   assignment, below. Then click **File → Download → PDF Document**.
2. In Claude Code, paste this. A tag is a name for today's save point, so the instructor sees exactly today's version:

```text
Commit and push all of today's changes, create the tag session-01 and push it, then give me our repository's web address at that tag.
```

3. In the browser, open `https://classroom.google.com/c/ODk0MDczMzEwOTU4` with your **university** account. Click
   **Classwork**, then today's assignment. Use **Add or create → File** for the PDF and the screenshot, and **Add or
   create → Link** for the web address. Click **Turn in**. **You should see** "Turned in".

## Today's assignment: Your team's project, and three ideas

**Why:** everything you build lives in your repository, and a good product starts from a real, painful task.

**Build:**

1. The team repository, created on GitHub, on both laptops.
2. A `README.md`: team name, members, who does what, your ideas so far.
3. Two or three agentic project ideas in `ideas.md` (target user, pain today, what the agent does, what a human must
   decide, data).

## On track if…

- Both laptops have your repository, and `Pull the latest changes from GitHub.` works on each.
- Your README shows on GitHub as a heading with bullets.
- `ideas.md` has two or three idea cards, and you can say which one you like best and why.
- You can say what a commit, a push and a pull do.

## If you get stuck

| What you see | Try this |
|---|---|
| "is not recognized" or "command not found" | Close the terminal, open a new one, try again. Still failing? Do that part of the set-up steps above |
| A command or prompt does nothing useful | Wrong window: prompts go in Claude Code (type `claude` first); commands like `cd` go in the plain terminal |
| `gh repo create` says the name already exists | Pick another name and paste the Step 2 prompt again |
| The invitation step fails ("Not Found") | The username is misspelled. On your repository page: **Settings → Collaborators → Add people** |
| `not a git repository` | You are in the wrong folder: `/exit`, then `cd C:\dev\loan-watch` (your name), then `claude` |
| `Author identity unknown` | Do set-up step 3 (tell Git who you are), then ask Claude Code to commit again |
| The push is rejected ("fetch first") | In Claude Code: `Pull the latest changes from GitHub, then push my commit.` |
| "Tag already exists" | In Claude Code: `Move the tag session-01 to my latest commit and push it again.` |
| You cannot see the class in Google Classroom | Switch to your university Google account (your picture, top right) |
| Still stuck after about 20 minutes | Come to the instructor's office with your laptop and what you tried |
