# Before the course: set up your laptop, from zero

**Do this before Session 1 · On your own laptop · About 2 hours, plus the Claude Code 101 course · No experience needed**

You need: a laptop with Windows 10 or 11, or a Mac with macOS 13 or newer; internet; your university email; and the
Claude account the course gave you. Do the steps in order; every command is safe to run twice. If a step goes wrong,
see "If you get stuck" at the end.

**Two windows, do not mix them up.** The **terminal** is where you type a command (one line of instruction) and press
`Enter`; its line starts with `PS C:\` (Windows) or ends in `%` (Mac). **Claude Code** runs inside the terminal after
you type `claude`; it shows a box with `>` where you type in plain English. To paste into either, press `Ctrl+V`
(Windows) or `Cmd+V` (Mac), then `Enter`.

## 1. Open the terminal

- **Windows:** press the `Windows` key, type `powershell`, click **Windows PowerShell** (not "x86" or "ISE").
  **You should see** a line like `PS C:\Users\asha>`.
- **Mac:** press `Cmd+Space`, type `terminal`, press `Enter`. **You should see** a line like `asha@Ashas-MacBook ~ %`.

After installing anything, **close the terminal and open a new one**: only a fresh one finds new programs.

## 2. Make your course folder

One short folder keeps long file names from breaking tools. In the terminal, one line at a time:

| Windows | Mac |
|---|---|
| `mkdir C:\dev` | `mkdir ~/dev` |
| `cd C:\dev` | `cd ~/dev` |

`mkdir` makes a folder; `cd` goes into it. **You should see** the line now shows `dev`. ("Already exists" is fine.)
A new terminal always starts in your home folder, so type the `cd` line again whenever you need it.

## 3. Install Git and tell it who you are

Git saves versions of your files (each saved version is a commit), so you can always go back.

- **Windows:** in the browser, go to `https://git-scm.com/downloads/win` and click the "64-bit Git for Windows Setup"
  link. Open the downloaded file, click **Yes** if Windows asks, then **Next** on every screen (change nothing),
  **Install**, **Finish**. Open a new terminal.
- **Mac:** in the terminal, type `git --version`. If a window offers the "command line developer tools", click
  **Install**, then **Agree**, wait (5 to 15 minutes), then **Done**.

Check: in the terminal, type `git --version`. **You should see** `git version 2.` and more numbers.

Now put your name and email on your commits. Type each line, replacing the example name and email with yours (keep
the quotation marks):
```text
git config --global user.name "Asha Patel"
git config --global user.email "asha.patel@ahduni.edu.in"
```
**You should see** nothing; that means it worked. `git config --global user.name` shows your name back.

## 4. Install Claude Code

Claude Code is the AI coding assistant you use every day. In the terminal, paste the line for your computer. It
downloads the official installer from claude.ai and runs it (about a minute):

- **Windows:** `irm https://claude.ai/install.ps1 | iex`
- **Mac:** `curl -fsSL https://claude.ai/install.sh | bash`

Open a new terminal and type `claude --version`. **You should see** numbers and `(Claude Code)`.

## 5. Sign in to Claude Code

1. In the terminal, go to your course folder: `cd C:\dev` (Mac: `cd ~/dev`).
2. Start Claude Code: type `claude` and press `Enter`.
3. Answer the first questions with the arrow keys and `Enter`: accept the first colour theme; to sign in, choose
   **Claude account with subscription** (not "API" or "Console").
4. In the browser page that opens, sign in with **the Claude account the course gave you** and click **Authorize**.
5. Back in the terminal, if asked whether you trust this folder, choose **Yes** (it is your own folder).
   **You should see** the Claude Code box with `>`.
6. Type `/model` and press `Enter`. **You should see** a list of models. Press `Esc`.
7. Type `/usage` and press `Enter`. **You should see** how much of your plan you have used. Press `Esc`.
8. Type `/exit` to go back to the plain terminal.

When Claude Code asks permission to do something, read it, then choose **Yes** only if you understand it. Never type a
password, an API key (a secret code that unlocks a paid service) or real customer data into Claude Code or any AI chat.

## 6. Create your GitHub account and apply for the Student Pack

GitHub is the website where your team's project will live, so your teammate and the instructor can see it.

1. In the browser, go to `https://github.com` and click **Sign up**.
2. Use your **university email**. Choose a password and a username you would put on a CV (for example `asha-patel`).
   Write the username down.
3. Type in the code GitHub emails you. **You should see** your GitHub home page with your username at the top right.
4. Go to `https://education.github.com/pack` and apply as a student with your university email. Approval takes
   about three days; you do not need to wait for it. It includes Codespaces (a computer in the cloud), the back-up if
   your laptop cannot run Docker (step 10).

You create your team's repository (the project folder on GitHub) in Session 1's Afternoon Guide, not now.

## 7. Connect your terminal to GitHub

The GitHub CLI (a GitHub tool you use from the terminal; its command is `gh`) proves to GitHub that your laptop is you.

1. In the browser, go to `https://cli.github.com`, download it for your computer, open the file and click
   **Next** / **Continue** on every screen, then **Install** and **Finish**. Open a new terminal.
2. Type `gh --version`. **You should see** `gh version` and numbers.
3. Type `gh auth login` and press `Enter`.
4. Choose: **GitHub.com**, then **HTTPS**, then **Yes** (authenticate Git), then **Login with a web browser**.
5. Note the one-time code it shows (such as `AB12-CD34`) and press `Enter`. In the browser, type the code, click
   **Continue**, then **Authorize github**.
6. Back in the terminal, **you should see** `Logged in as` and your username.

## 8. Install Python

Python is the programming language of the course's starter project (Claude Code writes it; you do not).

1. In the browser, go to `https://www.python.org/downloads/` and click **Download Python**. Open the file.
2. **Windows:** if the first screen has a tick-box **Add python.exe to PATH**, tick it (it lets the terminal find
   Python). Click **Install Now**, then **Close**. **Mac:** click **Continue** on each screen, then **Install**.
3. Open a new terminal and type `python --version` (Mac: `python3 --version`). **You should see** `Python 3.` and
   numbers.

## 9. Install Node.js

Node.js lets your laptop run web tools; you need it from Session 7.

1. In the browser, go to `https://nodejs.org` and click the **LTS** download (the long-term, steady version).
2. Open the file, click **Next** (Windows) or **Continue** (Mac) on each screen, then **Install**.
3. Open a new terminal and type `node --version`. **You should see** `v` and numbers.

## 10. Install Docker Desktop

Docker runs an app in a sealed box so it works the same on any computer; you need it in Session 10.

1. In the browser, go to `https://www.docker.com/products/docker-desktop` and download it for your computer (on a
   Mac, pick **Apple Silicon** if Apple menu → **About This Mac** shows an "Apple M" chip, otherwise **Intel**).
2. Open the file and install it, accepting the suggested options. Restart the laptop if it asks.
3. Open **Docker Desktop** and wait until it says the engine is running.
4. In a new terminal, type `docker run hello-world`. **You should see** `Hello from Docker!`. On Windows, if it asks for WSL 2 or virtualization, see the stuck table.

## 11. Create the free website accounts

In the browser, sign up for a free account on each site (use your university email). Use only made-up data in them:
Gemini's free tier may use what you type to train its AI.

| Site | What it is for |
|---|---|
| `https://aistudio.google.com` (you must be 18 or over) | Gemini, a back-up AI for when your Claude limit runs out (Session 2) |
| `https://build.nvidia.com` | another free back-up AI |
| `https://huggingface.co` | another free back-up AI, and a place to share AI apps |
| `https://supabase.com` | a database and login service for your product (a free project pauses after a week unused; restore it from its dashboard) |
| `https://cloud.langfuse.com` | shows what your AI did and what it cost |

## 12. Do the Claude Code 101 course

In the browser, go to `https://anthropic.skilljar.com/claude-code-101` and complete Anthropic Academy's free course
(about 1.5 to 3 hours, with a certificate), so everyone starts Session 1 with the same basics.

## Final check

Open a new terminal and type each line. All must answer as shown.

| Type | You should see |
|---|---|
| `cd C:\dev` (Mac: `cd ~/dev`) | the line shows `dev` |
| `git config --global user.name` | your name |
| `claude --version` | numbers and `(Claude Code)` |
| `gh auth status` | `Logged in to github.com` and your username |
| `python --version` (Mac: `python3 --version`) | `Python 3.` and numbers |
| `node --version` | `v` and numbers |
| `docker run hello-world` | `Hello from Docker!` |

Then get the course files: follow "Get it on your laptop" in the course README.

## If you get stuck

| What you see | Try this |
|---|---|
| "is not recognized" (Windows) or "command not found" (Mac) just after installing | Close the terminal, open a new one, try again. For `claude`, run the step 4 line again first |
| `irm is not recognized` (Windows) | You are in Command Prompt. Open **Windows PowerShell** as in step 1 |
| `python --version` opens the Microsoft Store or prints nothing (Windows) | Repeat step 8 and tick **Add python.exe to PATH** |
| The sign-in page does not open (step 5 or 7) | Copy the web address the terminal shows into your browser |
| Claude Code says your plan does not include Claude Code | In Claude Code type `/login` and sign in with the account the course gave you |
| Docker says WSL 2 or virtualization is missing (Windows) | Bring it to the setup clinic (the first week's help session; it needs a start-up setting changed); use Codespaces until then |
| The terminal seems frozen | Press `Ctrl+C` once to stop the current command |
| Still stuck after about 20 minutes | Come to the instructor's office with your laptop and what you tried |
