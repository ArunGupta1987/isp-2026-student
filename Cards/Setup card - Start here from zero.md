# Setup card: start here, from zero

**Do this before Session 1 · On your own laptop · About 90 minutes · Nothing here needs any experience**

This card takes you from a laptop with nothing installed to a working AI coding assistant. You do not need to have
written code, opened a terminal or used GitHub before. Follow the steps in order and do not skip any, even if one
looks small. Each step tells you **where** to do it, **what** to type or click, and **what you should see**. If you
see something else, go to "If you get stuck" at the end. A setup clinic (a help session) runs in the first week.

**You need:**
- A laptop with Windows 10 or 11, or a Mac with macOS 13 or newer, and at least 4 GB of memory.
- Internet access.
- Your university email address.
- The Claude account the course gave you (your email and password for claude.ai).

**What you will have at the end:**

| Part | What you set up | What it is for |
|---|---|---|
| 1 | The terminal | The window where you type commands to your computer |
| 2 | A course folder | One short, tidy place for all your course work |
| 3 | Git | A program that saves versions of your files, so you can always go back |
| 4–6 | Claude Code | The AI coding assistant you will use every day |
| 7–8 | GitHub | A website that keeps your project online, so your teammate and instructor can see it |
| 9 | Python | The programming language the course uses (Claude Code writes it; you do not have to) |

## The three windows you will use

Every step names one of these. Check you are in the right one before you type.

| Window | What it is | How to recognise it |
|---|---|---|
| **The browser** | Chrome, Edge or Safari, for websites | You already know this one |
| **The terminal** | A window where you type a command (one line of instruction) and press Enter to run it | Windows: a line starting with `PS C:\`. Mac: a line ending in `%` |
| **Claude Code** | The AI assistant. It runs *inside* the terminal window after you type `claude` | A box with a `>` where you type in plain English, and the words "Claude Code" above it |

The terminal and Claude Code share one window, so they are easy to mix up. A **command** (such as `git --version`)
goes in the terminal. A **prompt** (a request in plain English, such as "Create a file called hello.txt") goes in
Claude Code. Each block below is labelled.

**How to paste.** Copy the text from this card, click inside the terminal, then paste: on Windows press `Ctrl+V`
(or right-click), on a Mac press `Cmd+V`. Then press `Enter`. Paste one line at a time.

**Is it safe?** Every command on this card is safe to run twice. If you are not sure whether a step worked, run its
check again.

---

## Part 1. Open the terminal (5 minutes)

**Why:** almost every tool in this course is started by typing a command, so this is the first skill.

**On Windows**
1. Press the `Windows` key on your keyboard (or click the Start button).
2. Type `powershell`.
3. Click **Windows PowerShell** in the list. Do not choose the ones that say "(x86)" or "ISE".
4. A dark blue or black window opens. **You should see** a line like this, with your own name in it:
   ```text
   PS C:\Users\asha>
   ```

**On a Mac**
1. Press `Cmd+Space`. A search bar appears.
2. Type `terminal` and press `Enter`.
3. A white or black window opens. **You should see** a line ending in `%`, like this:
   ```text
   asha@Ashas-MacBook ~ %
   ```

**Try your first command (Windows and Mac).** Type this in the terminal and press `Enter`:
```text
echo hello
```
**You should see** the word `hello` on the next line. That is all a command is: you type a line, the computer answers.

Keep this window open.

## Part 2. Make your course folder (5 minutes)

**Why:** some tools fail when a project sits deep inside other folders (Windows shows "The filename or extension is
too long"). One short folder avoids this. You will keep every course project in it.

**On Windows**, type each line in the terminal and press `Enter` after each:
```text
mkdir C:\dev
```
```text
cd C:\dev
```
**You should see** the line change to `PS C:\dev>`.

**On a Mac:**
```text
mkdir ~/dev
```
```text
cd ~/dev
```
**You should see** the line change to end in `dev %`.

`mkdir` means "make a folder" (a directory). `cd` means "go into this folder" (change directory). The terminal is
always "in" one folder, and the line you see tells you which. If `mkdir` says the folder already exists, that is fine.

> **Remember:** every time you open a new terminal window it starts in your home folder, not in `dev`. Type the
> `cd` line again to come back.

## Part 3. Install Git (15 minutes)

**Why:** Git saves a history of your files. Each saved version is called a commit, and you can return to any of them.
Claude Code also uses Git to show you what it changed.

**On Windows**
1. In the browser, go to `https://git-scm.com/downloads/win`.
2. Click the first download link at the top of the page (it mentions "64-bit Git for Windows Setup"). A file ending
   in `.exe` downloads.
3. Open the downloaded file (click it in your browser's downloads list).
4. Windows asks "Do you want to allow this app to make changes to your device?" Click **Yes**.
5. The installer shows about a dozen screens of options. **Change nothing.** Click **Next** on each one, then
   **Install**, then **Finish**.
6. Close the terminal window (click the X). Open a new one, as in Part 1. A terminal only notices newly installed
   programs when it is opened fresh.

**On a Mac**
1. In the terminal, type this and press `Enter`:
   ```text
   git --version
   ```
2. If a small window appears saying the command "requires the command line developer tools", click **Install**,
   then **Agree**. Wait until it says the software was installed (5 to 15 minutes), then click **Done**.
3. If no window appears and you see a version number, Git is already installed.

**Check (Windows and Mac).** In the terminal:
```text
git --version
```
**You should see** something like `git version 2.47.1` (your numbers may differ).

**Tell Git who you are.** Git writes your name on every version you save. Type these two lines in the terminal, one
at a time, replacing the example name and email with your own. Keep the quotation marks.
```text
git config --global user.name "Asha Patel"
```
```text
git config --global user.email "asha.patel@ahduni.edu.in"
```
**You should see** nothing at all after each line. In a terminal, no message usually means it worked. To check, type
`git config --global user.name` and you should see your name.

## Part 4. Install Claude Code (10 minutes)

**Why:** Claude Code is the AI coding assistant for this course. You describe what you want in plain English, and it
reads files, writes code and runs it, asking your permission first.

**On Windows**, in the terminal (the window from Part 1, showing `PS`):
```text
irm https://claude.ai/install.ps1 | iex
```

**On a Mac**, in the terminal:
```text
curl -fsSL https://claude.ai/install.sh | bash
```

This line downloads the official installer from claude.ai and runs it. Wait until text stops appearing and you see
your normal line again (about a minute). You do not need to be an administrator.

Then:
1. Close the terminal window.
2. Open a new terminal (Part 1).
3. Type this and press `Enter`:
   ```text
   claude --version
   ```
   **You should see** a version number followed by "(Claude Code)", for example `2.1.211 (Claude Code)`.

## Part 5. Start Claude Code and sign in (10 minutes)

**Why:** Claude Code works inside one folder at a time and can only see the files in that folder. So you first make
a practice folder, go into it, and start Claude Code there.

1. In the terminal, go to your course folder.
   Windows:
   ```text
   cd C:\dev
   ```
   Mac:
   ```text
   cd ~/dev
   ```
2. Make a practice folder and go into it (same on Windows and Mac, one line at a time):
   ```text
   mkdir practice
   ```
   ```text
   cd practice
   ```
   **You should see** the line now ends in `practice>` (Windows) or `practice %` (Mac).
3. Start Claude Code:
   ```text
   claude
   ```
4. The first time, Claude Code asks a few set-up questions. The exact wording changes between versions, so read each
   screen. Use the arrow keys to move and `Enter` to choose.
   - If it asks you to pick a colour theme, press `Enter` to accept the first one.
   - If it asks how you want to sign in, choose the option for a **Claude account with a subscription** (not the
     "API" or "Console" option).
5. Your browser opens on a claude.ai page. Sign in with **the Claude account the course gave you**, then click the
   button that allows Claude Code to connect (**Authorize**).
6. Go back to the terminal window.
7. If it asks whether you trust the files in this folder, choose **Yes**. You made this folder yourself and it is
   empty, so it is safe.

**You should see** the Claude Code screen: a box with a `>` where you can type, and the folder name `practice` shown
near it. You are now "in Claude Code", not in the plain terminal.

**Two quick checks.** Type each of these in Claude Code and press `Enter`. Lines starting with `/` are Claude Code's
own commands.
```text
/model
```
**You should see** a list of AI models, with one marked as current. Press `Esc` to close the list without changing it.
```text
/usage
```
**You should see** how much of your plan's allowance you have used. Press `Esc` to close it.

## Part 6. Your first conversation with Claude Code (10 minutes)

**Why:** this is the loop you will repeat all course: you ask, Claude proposes, you read and approve, Claude acts.

1. In Claude Code, type this prompt and press `Enter`:
   ```text
   Create a file called hello.txt that says: Hello from my first agent.
   ```
2. Claude Code stops and shows what it wants to do, with a question such as "Do you want to create hello.txt?" and
   a short list of answers. **Read it.** Then choose **Yes** (arrow keys, then `Enter`).
   **You should see** a message that the file was created.
3. Check it yourself. Open File Explorer (Windows) and go to `C:\dev\practice`, or open Finder (Mac), choose
   **Go → Home** and open `dev`, then `practice`. **You should see** `hello.txt`. Double-click it to read it.
4. Back in Claude Code, ask a question:
   ```text
   What files are in this folder, and what does each one contain?
   ```
   **You should see** it mention `hello.txt` and its sentence.
5. Leave Claude Code:
   ```text
   /exit
   ```
   **You should see** the plain terminal line again (`PS C:\dev\practice>` or `practice %`). To come back any time,
   type `claude`.

**How to answer permission questions, from now on**

| Answer | When to use it |
|---|---|
| **Yes** | You have read the request and understand it. It allows this one action only |
| **Yes, and don't ask again…** | Not yet. Leave this until Session 2, when permissions are taught |
| **No** | You do not understand what it wants to do. Then type: `Explain in plain words what you want to do and why` |

Never type a password, a bank detail or any real customer data into Claude Code or any AI chat.

## Part 7. Create your GitHub account (10 minutes, plus a wait)

**Why:** GitHub is a website that stores projects saved with Git. Your team's project will live there, so both
teammates and the instructor can see every version.

1. In the browser, go to `https://github.com` and click **Sign up**.
2. Enter your **university email**, and choose a password and a username. Pick a username you would put on a CV,
   for example `asha-patel`. Write the username down; you need it in Session 1.
3. GitHub emails you a code. Open your university inbox, copy the code, and type it into the GitHub page.
   **You should see** your GitHub home page, with your username at the top right.
4. Apply for the free student tools. Go to `https://education.github.com/pack`, click the sign-up button for
   students, and follow the form. Approval takes about three days, so do it now. You do not need to wait for it.

## Part 8. Connect your terminal to GitHub (10 minutes)

**Why:** your laptop must prove to GitHub that it is you before it can send your work there. A small free program
from GitHub, called the GitHub CLI (CLI means a tool you use from the terminal; its command is `gh`), does this once.

1. In the browser, go to `https://cli.github.com` and click the download button for your computer (Windows or Mac).
2. Open the downloaded file and click **Next** / **Continue** on each screen, then **Install**, then **Finish** or
   **Close**. On Windows, click **Yes** if it asks to make changes to your device.
3. Close the terminal and open a new one (Part 1).
4. Check it installed. In the terminal:
   ```text
   gh --version
   ```
   **You should see** a line starting `gh version`.
5. Sign in. In the terminal:
   ```text
   gh auth login
   ```
6. It asks several questions. Use the arrow keys and `Enter`, and choose these answers:

   | Question | Choose |
   |---|---|
   | Where do you use GitHub? | **GitHub.com** |
   | Preferred protocol for Git operations? | **HTTPS** |
   | Authenticate Git with your GitHub credentials? | **Yes** (type `Y`, then `Enter`) |
   | How would you like to authenticate? | **Login with a web browser** |

7. The terminal shows a one-time code such as `AB12-CD34`. Note it, then press `Enter`. Your browser opens.
8. In the browser, type the code, click **Continue**, then **Authorize github**. Enter your GitHub password if asked.
9. Return to the terminal. **You should see** `Logged in as` followed by your username.

## Part 9. Install Python (10 minutes)

**Why:** the course's starter project is written in Python, a programming language. Your laptop needs Python
installed to run it. You will not be writing Python by hand.

**On Windows**
1. In the browser, go to `https://www.python.org/downloads/` and click the large **Download Python** button.
2. Open the downloaded file.
3. If the first screen has a tick-box that says **Add python.exe to PATH**, tick it. (PATH is the list of places
   where the terminal looks for programs. Without it, the terminal cannot find Python.)
4. Click **Install Now**, wait, then click **Close**.
5. Close the terminal and open a new one.
6. In the terminal:
   ```text
   python --version
   ```
   **You should see** `Python 3.` followed by more numbers, for example `Python 3.13.1`.

**On a Mac**
1. In the browser, go to `https://www.python.org/downloads/` and click the large **Download Python** button.
2. Open the downloaded file and click **Continue** on each screen, then **Install**. Type your Mac password if asked.
3. Close the terminal and open a new one.
4. In the terminal (note the `3` on a Mac):
   ```text
   python3 --version
   ```
   **You should see** `Python 3.` followed by more numbers.

---

## Final check: you are ready for Session 1 if…

Open a new terminal and run each line. All five must answer as shown.

| Type in the terminal | You should see |
|---|---|
| `git --version` | `git version` and numbers |
| `claude --version` | numbers and `(Claude Code)` |
| `gh auth status` | `Logged in to github.com` and your username |
| `python --version` (Mac: `python3 --version`) | `Python 3.` and numbers |
| `cd C:\dev` (Mac: `cd ~/dev`) | the line changes to show `dev` |

## The rest of the pre-course checklist (also before Session 1)

This card covers the hardest parts. The course's setup checklist has five more items, also to finish **before
Session 1**. Each one happens on a website or with an installer; if one gives you trouble, bring it to the setup
clinic in the first week.

| Item | What to do | Why |
|---|---|---|
| Free back-up AI accounts | In the browser, make a free account on each of: Google AI Studio (`https://aistudio.google.com`, for Gemini; you must be 18 or over), `https://build.nvidia.com` and `https://huggingface.co` | Your Claude plan has usage limits. When the limit runs out, you switch to one of these. You first use them in Session 2. Use made-up data only: Gemini's free tier may use what you type to train its AI |
| Claude Code 101 | In the browser, go to `https://anthropic.skilljar.com/claude-code-101` and complete Anthropic Academy's free course (about 1.5 to 3 hours, with a certificate) | So everyone starts with the same basics |
| Node.js | In the browser, go to `https://nodejs.org`, click the **LTS** download (long-term support: the steady version), open the file and click **Next** (Windows) or **Continue** (Mac) on each screen, then **Install**. Close the terminal, open a new one, and type `node --version`. **You should see** `v` followed by numbers | Node.js lets your laptop run web tools. You need it for a testing tool (Session 7) and for your product's screens (Session 9) |
| Docker Desktop | In the browser, go to `https://www.docker.com/products/docker-desktop`, download it for your computer and install it. Then, in a new terminal, type `docker run hello-world`. **You should see** `Hello from Docker!` | Docker runs an app in a sealed box, so it works the same on any computer (Session 10). On Windows it needs WSL 2 (a Linux layer inside Windows) and virtualization switched on in the BIOS (start-up settings). If your laptop cannot run it, GitHub Codespaces (a computer in the cloud, from the Student Pack in Part 7) is the back-up |
| Free hosted accounts | In the browser, make a free account on Supabase (`https://supabase.com`: a database and login service) and Langfuse Cloud (`https://cloud.langfuse.com`: shows what your AI did and what it cost) | You use them later in the course. Supabase pauses a free project after a week of no use; you can restore it from its dashboard |

## If you get stuck

| What you see | Try this |
|---|---|
| `claude`, `git`, `gh`, `python`, `node` or `docker` "is not recognized" (Windows) or "command not found" (Mac), just after installing | Close the terminal, open a new one and try again. A terminal only finds new programs when opened fresh |
| `docker run hello-world` fails, or Docker Desktop says WSL 2 or virtualization is missing (Windows) | Leave it for the setup clinic: switching on virtualization means changing a start-up (BIOS) setting, which is best done with help. You can use GitHub Codespaces instead until then |
| Still "not recognized" for `claude` on Windows | Run the Part 4 install line again, then open a new terminal |
| `irm is not recognized` (Windows) | You are in Command Prompt, not PowerShell. Close it and open **Windows PowerShell** as in Part 1 |
| On Windows, `python --version` opens the Microsoft Store or prints nothing | Python is not installed properly. Repeat Part 9 and make sure you tick **Add python.exe to PATH** if the box is shown |
| The sign-in page does not open (Part 5 or 8) | The terminal shows a web address. Copy it and paste it into your browser's address bar |
| Claude Code says your plan does not include Claude Code | You signed in with a personal free account. In Claude Code type `/login` and sign in with the account the course gave you |
| You typed a prompt into the terminal, or a command into Claude Code | No harm done. Look at the line: `PS` or `%` means terminal; a box with `>` means Claude Code. Type `claude` to enter Claude Code and `/exit` to leave it |
| The terminal seems frozen in the middle of something | Press `Ctrl+C` once (Windows and Mac). This stops the current command and gives you the line back |
| Your university network blocks a download | Try a phone hotspot or home internet for that one step |
| Still stuck after about 20 minutes | Stop. Write down which Part and step, and what the screen says (a photo is fine). Bring it to the setup clinic or the instructor's office |
