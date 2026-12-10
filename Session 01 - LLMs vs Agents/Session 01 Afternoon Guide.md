# Session 1 afternoon: your team's project, and your first ideas

**1:00–6:00 PM · With your teammate**

By 6:00 you will have your team's repository (your project folder on GitHub) on both laptops, a README, two or three
ideas for your agentic project, and a reflections note. Today **Claude Code does the GitHub work for you**: you type
what you want in plain English, it shows each command, and you approve it. Each step says where to type: **Claude
Code** (the **Code** tab in the Claude app), the **terminal** (the window where you type commands) or the **browser**.
To paste, press `Ctrl+V` (Windows) or `Cmd+V` (Mac).

Decide now who is **Teammate A** (creates the repository) and **Teammate B**.

## Part 0. Get your laptop ready (both)

**You need:** a laptop with Windows 10 or later, or macOS 13 or later; the **Claude account the course gave you**;
your university email; and Word or Google Docs (free in the browser). You will install four free programs: **Git**
(saves versions of your files), the **GitHub CLI** (lets your laptop talk to GitHub), the **Claude app** (where
Claude Code runs) and **Python** (a programming language Claude Code sometimes uses to read files).

**Already did this in the morning?** Open a terminal (step 0.1) and type each line below. If every line answers as
shown and the Claude app has a **Code** tab, skip to "Claude Code in five steps". Otherwise do only the steps for the
line that failed. Every step is safe to do twice.

| Type in the terminal | You should see |
|---|---|
| `git --version` | `git version 2.` and numbers |
| `git config --global user.name` | your name |
| `gh auth status` | `Logged in to github.com` and your username |
| `python --version` (Mac: `python3 --version`) | `Python 3.` and numbers |

**0.1 Open a terminal.** Windows: press the Windows key, type `powershell`, click **Windows PowerShell**. Mac: press
`Cmd+Space`, type `terminal`, press `Enter`. After installing anything, close the terminal and open a new one, so it
finds the new program.

**0.2 Make your course folder** (terminal): `mkdir C:\dev` (Mac: `mkdir ~/dev`). "Already exists" is fine.

**0.3 Install Git.**
- Windows: in the browser go to `git-scm.com/downloads/win`, click **Click here to download** (64-bit Git for
  Windows Setup), open the file, click **Next** on every screen, then **Install** and **Finish**.
- Mac: in the terminal type `git --version`. If a window offers the "command line developer tools", click
  **Install**, then **Agree**, and wait 5 to 15 minutes.
- Check, in a new terminal: `git --version`. **You should see** `git version 2.` and numbers.

**0.4 Tell Git who you are** (terminal), one line at a time, with your own name and university email:

```text
git config --global user.name "Asha Patel"
git config --global user.email "asha.patel@ahduni.edu.in"
git config --global init.defaultBranch main
```

**You should see** nothing: that means it worked.

**0.5 Make a GitHub account** (browser): go to `github.com`, click **Sign up**, use your university email and a
username you would put on a CV (for example `asha-patel`). Type the code GitHub emails you.

**0.6 Install the GitHub CLI and sign in.**
1. In the browser, go to `cli.github.com` and click **Download for Windows** (or **Download for Mac**).
2. Open the downloaded file. Windows: click **Next** on every screen, then **Install** and **Finish**. Mac: click
   **Continue** on each screen, then **Install**, and type your Mac password when asked.
3. In a new terminal type `gh --version`. **You should see** `gh version 2.` and numbers.
4. Type `gh auth login` (do this in the terminal, not in Claude Code, because it asks you questions). Use the arrow
   keys and `Enter` to choose **GitHub.com**, **HTTPS**, **Yes**, **Login with a web browser**.
5. Copy the one-time code it shows, press `Enter`, paste the code in the browser page that opens, and click
   **Authorize github**. **You should see** `Logged in as` and your username in the terminal.

**0.7 Install the Claude app and sign in.**
1. In the browser, go to `claude.ai/download` and click **Download for Windows** (or **Download for macOS**).
2. Open the downloaded file. Windows: follow the installer to the end. Mac: if a window shows the Claude icon and an
   Applications folder, drag the icon onto the folder.
3. Open **Claude** (Windows: Start menu; Mac: **Applications** folder). Sign in with the **Claude account the course
   gave you**, not a personal free account.
4. Click the **Code** tab at the top of the left sidebar (if you see only icons, hover over them to see the names).
   **You should see** a message box with a row of small controls under it. If it asks you to upgrade, you are signed
   in with the wrong account: click your name, sign out, and sign in with the course account.

You do not need to change any setting in the app today.

**0.8 Install Python** (browser): go to `python.org/downloads`, click **Download Python**, open the file. Windows:
tick **Add python.exe to PATH** (it lets the terminal find Python), then **Install Now**. Mac: **Continue** on each
screen, then **Install**. Check in a new terminal: `python --version` (Mac: `python3 --version`).

## Claude Code in five steps (all you need today)

Claude Code is an AI assistant that works on the files on your laptop. You will learn it properly in Session 2;
today you need only this.

1. **Open it:** in the Claude app, click the **Code** tab at the top of the left sidebar.
2. **Choose where it works**, in the row under the message box:
   - environment: choose **Local** (your own laptop; "Cloud" cannot see your files);
   - folder: click the folder control, choose **Open folder…** and pick `C:\dev` (Mac: the `dev` folder in your
     home folder). Each step below says which folder to pick.
3. **Check the mode says Manual** (the default), also in that row, so Claude Code asks you before every action. Leave
   the worktree switch off and the model as it is.
4. **Talk to it:** paste the step's prompt into the message box and press `Enter`.
5. **Approve or decline:** when Claude Code asks to run a command, read it. Approve it only if it matches the step
   (your own repository name and usernames); decline anything you do not recognise. To stop it at any time, click
   the stop button or press `Esc`.

**Safety rule:** never type a password, an API key (a secret code that unlocks a paid service) or real customer data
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

1. In Claude Code, folder `C:\dev` (Mac `~/dev`), paste:

```text
Clone https://github.com/ArunGupta1987/isp-2026-student into this folder.
```

2. Approve the command (`gh repo clone ...` or `git clone ...`). **You should see** a new folder
   `isp-2026-student`. Skip this step if you already have it.

Each morning after this, open Claude Code on the folder `isp-2026-student` and type
`Pull the latest changes from GitHub.` to get the new session's files.

### Step 2. Create your team's repository (Teammate A only)

Your team's product will live in its own public repository on GitHub. Agree a name (small letters and hyphens, for
example `loan-watch`) and get Teammate B's GitHub username (for example `ravi-shah`).

1. In Claude Code, folder `C:\dev` (Mac `~/dev`), mode **Manual**.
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

3. Claude Code asks permission before each command. Check it uses your names, then approve.
   **You should see** your address, such as `https://github.com/asha-patel/loan-watch`. Send it to Teammate B.

Your repository is **public**: anyone can see it, only your team can change it. Never put a key, a password or real
customer data in it.

### Step 3. Open it on both laptops

1. **Teammate B:** accept the invitation in your university email (**View invitation → Accept invitation**). Then, in
   Claude Code, folder `C:\dev` (Mac `~/dev`), paste with Teammate A's address:

```text
Clone https://github.com/asha-patel/loan-watch into this folder.
```

2. **Both:** start a new session in the Code tab and choose **Open folder…** → your team's folder, for example
   `C:\dev\loan-watch` (Mac `~/dev/loan-watch`).

This is how you start work every day from now on: Code tab, your team's folder, mode Manual. **You should see**
`README.md` when you ask Claude Code `What files are in this folder?`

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

Then click the small usage ring in the row under the message box and note how much of your plan you used today, for your reflection.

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
- You can open Claude Code on your team's folder, in Manual mode, and approve a command after reading it.
- You can say what a commit, a push and a pull do.

## If you get stuck

| What you see | Try this |
|---|---|
| "is not recognized" or "command not found" | Close the terminal (or the Claude app), open it again, try again. Still failing? Do that step of Part 0 again |
| The Claude app asks you to upgrade, or has no **Code** tab | Sign out and sign in with the course's Claude account (step 0.7) |
| `gh` says you are not logged in | In a normal terminal (not Claude Code), run `gh auth login` (step 0.6) |
| A prompt does nothing useful, or Claude Code cannot find your files | Wrong folder: in the Code tab, start a new session and choose **Open folder…** → your team's folder |
| Claude Code changed nothing, or is waiting | It is asking permission: read the request and approve or decline it |
| `gh repo create` says the name already exists | Pick another name and paste the Step 2 prompt again |
| The invitation step fails ("Not Found") | The username is misspelled. On your repository page: **Settings → Collaborators → Add people** |
| `not a git repository` | Claude Code is on the wrong folder: start a new session on your team's folder (Step 3) |
| `Author identity unknown` | Do step 0.4 (tell Git who you are), then ask Claude Code to commit again |
| The push is rejected ("fetch first") | In Claude Code: `Pull the latest changes from GitHub, then push my commit.` |
| "Tag already exists" | In Claude Code: `Move the tag session-01 to my latest commit and push it again.` |
| You cannot see the class in Google Classroom | Switch to your university Google account (your picture, top right) |
| Still stuck after about 20 minutes | Come to the instructor's office with your laptop and what you tried |
