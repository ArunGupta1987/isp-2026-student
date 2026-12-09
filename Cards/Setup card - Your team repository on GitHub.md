# Setup card: your team's repository on GitHub

**Session 1 afternoon · With your teammate · About 45 minutes**

This card gives your team its own copy of the course starter project, puts it on both laptops, checks that it runs,
and saves your first change online. At the end you will have done, once and slowly, the routine you repeat every
afternoon: **get the latest version, change something, save it, send it to GitHub.**

**Before you start**, each teammate must have finished the *Setup card: start here, from zero*. Run its "Final
check" table now. If any line fails, fix that first.

**Words used on this card**

| Word | Meaning |
|---|---|
| Repository (repo) | A project folder whose every saved version is kept by Git. Yours lives in two places: on GitHub (online) and on each laptop |
| Starter | The small working project the course gives every team to build its product from. It is the `starter` folder in the course repository |
| `gh` | GitHub's own tool for the terminal (the GitHub CLI), which you installed and signed in to on the first setup card |
| Clone | To copy a repository from GitHub onto your laptop, the first time |
| Commit | One saved version of your files, with a short message saying what changed |
| Push | To send your commits from your laptop up to GitHub |
| Pull | To bring your teammate's commits from GitHub down to your laptop |
| Test | A small automatic check that the code does what it should. "Running the tests" runs them all and reports how many passed |

As on the first card, each block says whether it goes in **the browser**, **the terminal** (a line starting `PS` on
Windows or ending `%` on a Mac) or **Claude Code** (the box with a `>`, after you type `claude`).

Decide now who is **Teammate A** (creates the team's repository) and who is **Teammate B**.

---

## Part A. Get the course repository (both teammates, in the terminal)

**Why:** the course keeps everything it gives you in one public repository, `isp-2026-student`: each day's
Afternoon Guide and slides, the cards, the **starter** project your team builds from, and the Detective Agent (the
course's running example). You copy it to your laptop once; after that, one command each morning brings that day's
new materials.

1. Open a terminal and go to your course folder.
   Windows:
   ```text
   cd C:\dev
   ```
   Mac:
   ```text
   cd ~/dev
   ```
   **You should see** the line end in `dev>` (Windows) or `dev %` (Mac).
2. Copy the course repository to your laptop (clone it). Same line on Windows and Mac:
   ```text
   gh repo clone ArunGupta1987/isp-2026-student
   ```
   **You should see** `Cloning into 'isp-2026-student'...` and, after a few seconds, your normal line again. A new
   folder, `isp-2026-student`, is now inside your course folder. Inside it is the `starter` folder.

**Every morning from now on**, bring in the new day's materials. In the terminal, Windows: `cd C:\dev\isp-2026-student`
(Mac: `cd ~/dev/isp-2026-student`), then:
```text
git pull
```
**You should see** a list of new files, or `Already up to date.` This is always safe to run: you never change this
folder yourself, so there is nothing of yours it could overwrite.

## Part B. Create your team's repository (Teammate A only, in Claude Code)

**Why:** your team needs its own repository for its product: a copy of the starter, public, that both of you can
change. Every team's repository is **public**: anyone can see it (the instructor, investors, the Expo audience), but
only your team can change it. Because anyone can see it, it must never contain a key, a password or real customer data.

One prompt does all of it: Claude Code copies the starter into a new folder, saves it as your first version (a
commit), creates the repository on GitHub, uploads it (a push) and invites your teammate.

1. Agree two things with your teammate and write them down:
   - **Your repository's name:** a short name for your product, in small letters with hyphens instead of spaces, for
     example `loan-watch`. You can rename it later.
   - **Teammate B's GitHub username**, exactly as on their GitHub page, for example `ravi-shah`.
2. In the terminal, still in your course folder (the line ends in `dev>` or `dev %`), start Claude Code:
   ```text
   claude
   ```
   If it asks whether you trust the files in this folder, choose **Yes** (it is your own course folder).
3. Paste this prompt. In its **first two sentences only**, replace `loan-watch` with your repository's name and
   `ravi-shah` with Teammate B's username. Leave everything else exactly as it is.
   ```text
   Our repository name is loan-watch. My teammate's GitHub username is ravi-shah. Make our team's repository from the course starter, in these steps, in order. Before each step, tell me in one plain sentence what it does. Do not change the contents of any file.
   1. Copy the folder isp-2026-student/starter, including all its hidden files and folders (the names that start with a dot), to a new folder in this folder, named with our repository name.
   2. In that new folder, run: git init -b main
   3. Then: git add -A
   4. Then: git commit -m "Start from the course starter"
   5. Then create our public repository on GitHub and upload the folder: gh repo create (our repository name) --public --source . --remote origin --push
   6. Then invite my teammate: gh api -X PUT "repos/{owner}/{repo}/collaborators/(my teammate's username)"
   7. Finally, tell me our repository's web address and how many files it has.
   ```
4. Claude Code stops before each command to ask permission. Read its one-sentence explanation, check it uses your
   repository's name, then choose **Yes**.
5. **You should see** Claude Code finish with your repository's web address, made of your username and the name,
   for example `https://github.com/asha-patel/loan-watch`, and about 175 files. Write the `username/name` part
   down (here `asha-patel/loan-watch`): it is your repository's address.
6. Check it in the browser. Open that web address. **You should see** your repository with the word **Public** next
   to its name, the starter's files (`README.md`, `app`, `docs` and more) and one commit, "Start from the course
   starter".
7. Type `/exit` to leave Claude Code.

**Teammate B:** open your university email, find the invitation from GitHub and click **View invitation**, then
**Accept invitation**. **You should see** the repository page. (No email after 5 minutes? Open
`https://github.com/notifications` in the browser while signed in, or ask Teammate A to check **Settings →
Collaborators** on the repository page.)

## Part C. Put it on both laptops (both teammates, in the terminal)

**Why:** you work on the copy on your laptop. Teammate A already has it: Claude Code made the folder in Part B.
Teammate B copies it from GitHub (clones it).

**Teammate A:**
1. Go into your repository's folder (use your own repository's name). Windows:
   ```text
   cd C:\dev\loan-watch
   ```
   Mac:
   ```text
   cd ~/dev/loan-watch
   ```

**Teammate B:**
1. Go to your course folder: `cd C:\dev` (Windows) or `cd ~/dev` (Mac).
2. Clone your team's repository. Replace `asha-patel/loan-watch` with the address Teammate A wrote down in Part B,
   step 5:
   ```text
   gh repo clone asha-patel/loan-watch
   ```
   **You should see** `Cloning into 'loan-watch'...` and, after a few seconds, your normal line again.
3. Go into the new folder (use your own repository's name):
   ```text
   cd loan-watch
   ```

**Both teammates:**
1. **You should see** the line end in `loan-watch>` (Windows) or `loan-watch %` (Mac).
2. Start Claude Code in this folder:
   ```text
   claude
   ```
3. If it asks whether you trust the files in this folder, choose **Yes**. They come from the course starter.

From now on, this is how you start work every day: open a terminal, `cd` into your course folder, `cd` into your
repository, type `claude`.

## Part D. Set the project up and run it (both teammates, in Claude Code)

**Why:** before you change anything, check that the starter works on your laptop. Claude Code does the setting up;
your job is to read what it asks and approve it.

1. In Claude Code, paste this prompt and press `Enter`:
   ```text
   Set up this project by following the Quick start section of README.md: create the Python
   virtual environment, install the requirements, copy .env.example to .env, run the example
   agent, and then run the tests. Before each command, tell me in one plain sentence what it
   does. At the end, tell me how many tests passed and whether anything failed.
   ```
2. Claude Code will stop several times to ask permission to run a command. Each time, read its one-sentence
   explanation, then choose **Yes**. Installing the libraries takes **10 to 15 minutes** on a typical laptop and
   may print nothing for a long time. That is normal: do not close the window.

   What it is doing, in plain words:
   - **Virtual environment:** a private box inside your project where Python keeps this project's add-ons, so they
     do not mix with anything else on your laptop.
   - **Requirements:** the list of add-ons (libraries, ready-made code written by others) the starter needs.
   - **`.env`:** a private settings file. It stays on your laptop and is never sent to GitHub. It starts in "mock"
     mode, which uses pretend AI answers, so nothing costs money yet.
   - **Run the example agent:** the starter's sample agent reviews a fictional borrower.
   - **Run the tests:** the automatic checks.
3. **You should see**, at the end, Claude Code report that the tests passed and none failed. In the command output
   above its answer there is a line ending in `passed`, like this (your number may differ):
   ```text
   56 passed in 2.06s
   ```
   If it reports a failure or an error, type: `Explain what failed and fix the setup, not the tests.` If it still
   fails, see "If you get stuck".

## Part E. Make your first change and save it online (Teammate A only, in Claude Code)

**Why:** this is the save routine. A change is not safe until it is committed (saved as a version) and pushed
(sent to GitHub). Only one of you does this part, so that you do not both change the same file at once.

1. In Claude Code, paste this prompt, replacing the example team name and member names with your own:
   ```text
   In LOG.md, add a line under the title that says: Team: Loan Watch. Members: Asha Patel
   and Ravi Shah. Show me the change before you save it.
   ```
2. Claude Code shows the change: new lines are marked with `+` and usually coloured green. This view is called a
   diff (the lines that differ). Read it, then choose **Yes**.
3. Save it and send it to GitHub. Paste this prompt:
   ```text
   Commit this change with a clear message and push it to GitHub. Tell me the commit message
   you used.
   ```
4. Approve each command it asks to run (**Yes**). **You should see** it report that the push succeeded.
5. Check for yourself, in the browser. Open your repository page (`https://github.com/` followed by your address,
   for example `https://github.com/asha-patel/loan-watch`) and refresh it. **You should see** your commit message
   just above the list of files, with "now" or "1 minute ago" beside it. Click `LOG.md` to see your team's names.

## Part F. Get your teammate's change (Teammate B only, in Claude Code)

**Why:** Teammate B's laptop still has the old version. Pulling brings it up to date.

1. In Claude Code, paste this prompt:
   ```text
   Pull the latest changes from GitHub and tell me what changed.
   ```
2. Approve the command (**Yes**). **You should see** Claude Code say that `LOG.md` changed and show your team's line.

## The rule until Session 5

Branches, which let two people work at the same time, are taught in Session 5. Until then:

1. **Start of every work session:** pull (the Part F prompt).
2. **One person changes files at a time.** Agree who it is.
3. **When a piece of work is finished:** commit and push (the Part E, step 3 prompt), then tell your teammate to pull.

## You are on track if…

- [ ] Both laptops have `isp-2026-student` and your team's repository in the course folder, and `claude` starts inside your team's repository.
- [ ] Both laptops report the tests passed.
- [ ] The repository page on GitHub shows your team's names in `LOG.md`.
- [ ] The repository page shows **Public** next to its name, and your teammate appears under **Settings → Collaborators**.

## If you get stuck

| What you see | Try this |
|---|---|
| `gh repo clone ArunGupta1987/isp-2026-student` says "already exists" | You cloned it before. That is fine: go to Part B |
| Claude Code says it cannot find `isp-2026-student/starter` | You started `claude` in the wrong folder. Type `/exit`, then `cd C:\dev` (Mac `cd ~/dev`), type `claude` and paste the prompt again. If `isp-2026-student` is not in that folder, do Part A first |
| `gh repo create` says the name already exists on your account | You (or an earlier try) already made it. In Claude Code type: `Show me the repositories on my GitHub account.` If the team's is there and has the starter's files, carry on from Part B, step 6; if not, pick another name and paste the prompt again |
| The invitation step fails ("Not Found" or "Validation Failed") | The teammate's username is misspelled. Invite them in the browser instead: on your repository page click **Settings**, then **Collaborators**, then **Add people**, type their username and click **Add to this repository** |
| `gh repo clone asha-patel/...` says "Could not resolve to a Repository" | Check the address is `username/name` exactly as on the GitHub page. Teammate B: accept the invitation first |
| `gh` says you are not logged in | In the terminal, run `gh auth login` and follow Part 8 of the first setup card |
| Claude Code says it cannot find `README.md` | You started `claude` in the wrong folder. Type `/exit`, `cd` into your repository folder, and type `claude` again |
| Setup fails with "The filename or extension is too long" (Windows) | Your repository is not in `C:\dev`. Repeat Parts A to C, starting in `C:\dev` |
| Setup says Python was not found | In Claude Code type: `Python is not being found on this laptop. Diagnose why and tell me the steps to fix it, but do not change anything yet.` Read the steps, then follow the first setup card, Part 9 |
| The push is rejected ("fetch first" or "non-fast-forward") | Your teammate pushed before you. In Claude Code type: `Pull the latest changes from GitHub, then push my commit.` |
| Claude Code asks to change or delete a test so that it passes | Choose **No**. Type: `Do not change the tests. Fix the cause instead.` |
| Still stuck after about 20 minutes | Come to the instructor's office with your laptop and what you tried |
