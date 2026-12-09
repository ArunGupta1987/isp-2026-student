# Afternoon assignments: one a day, building to a finished product

**For every team · Sessions 1–13 · Submitted on Google Classroom**

Every afternoon ends with one team assignment. Each one applies that morning's topic to **your own product**, and
each builds on the one before. Keep up with all thirteen and, by the end of Session 13, your team has a finished,
tested, secured and deployed agentic application (an app where AI plans and takes steps on its own), ready to show
at the ISP Expo.

| Rule | Detail |
|---|---|
| **When it is due** | Before **9:30 AM on the next class day**, when the next morning starts. The Session 13 assignment is due before the Expo begins |
| **Who submits** | **Both teammates** turn in the same submission on Google Classroom, so each of you shows as "Turned in" |
| **Where** | The course's Google Classroom: `https://classroom.google.com/c/ODk0MDczMzEwOTU4` |
| **What you submit** | A **one-page reflection sheet**, written by your team **without using AI**, saying what you accomplished in the lab; plus a link to your team's **public GitHub repository** at today's tag, and any screenshots the session asks for |
| **Your repository** | Every team has its **own public GitHub repository** for its chosen project, created from the course starter in Session 1. All of your project's work lives there |
| **Help** | The instructor is in the office all afternoon. Bring your laptop and what you tried |

**Words used on this page**

| Word | Meaning |
|---|---|
| Google Classroom | Google's website for class assignments. You open an assignment, attach your work, and click **Turn in** |
| Reflection sheet | One page, written by your team in your own words, **without AI**: what you set out to do in the lab, what you accomplished, what did not work and why, what you learned, and what comes next. AI helps you build the product; it never writes this page |
| Public repository | A repository anyone on the internet can see (but only your team can change). So it must never contain a key, a password or real customer data |
| Repository | Your team's project folder on GitHub, where every saved version is kept. You made it in Session 1, as a public repository |
| Commit, push | Commit: save a version of your files. Push: send your saved versions to GitHub |
| Tag | A label on one saved version, such as `session-03`, so the instructor sees your work exactly as it was when you submitted |
| Spec | A plain written description of what a feature must do, with numbered requirements, each proved by a test (from Session 3) |
| Test | A small automatic check that the code does what it should. "Tests pass" means every check succeeded |

---

## How to submit (the same every day)

**Why:** the reflection sheet shows what *you* understood and did today, in your own words; the tag shows the
instructor exactly what is in your repository at the moment you submitted.

Both teammates write Step 1 together. The teammate who did the typing that day does Steps 2 to 4. Both teammates do
Steps 5 to 7.

**Step 1. Write your one-page reflection sheet, together, without AI** (in the browser, in Google Docs).
1. Go to `https://docs.google.com` and sign in with your university Google account. Click **Blank document**.
2. Name it (top left): `Session 03 reflection - [team name]`, with your session number and team name.
3. Copy these headings into it, then write under each in your own words. Short sentences and bullet points are fine.
   ```text
   Session 03 reflection - [team name] - [both names] - [date]
   1. What we set out to do in today's lab
   2. What we accomplished (with links to the files or pull requests on GitHub)
   3. What did not work, or is not finished, and why
   4. What we learned today (one or two things each)
   5. What we will do next
   6. Who did what
   We wrote this reflection ourselves, without using AI.
   ```
4. Cover each point in today's list below (**"Your reflection sheet must cover"**). Do not use Claude, ChatGPT,
   Gemini or any other AI to write or polish it: the instructor wants your own understanding, mistakes included.
5. Keep it to **one page**. Then click **File**, **Download**, **PDF Document (.pdf)**. It goes to your **Downloads**
   folder.

**Step 2. Save, send and label it** (in Claude Code). Replace `03` with today's session number:
```text
Commit all of today's changes with a clear message, push them to GitHub, then create the
tag session-03 and push the tag. Tell me when each step has succeeded.
```
Approve each command (**Yes**). **You should see** Claude Code confirm the push and the tag.

**From Session 7 onward, `main` is protected** (only approved pull requests can change it), so use this version of
Step 2 instead. Replace `07` with today's session number:
```text
Make sure all of today's changes are committed on a branch
(create one called submission-07 if I am on main). Push the branch and open a pull request
into main with a clear title and description. Give me its web address.
```
Your teammate opens the address, reads the **Files changed** tab, clicks **Review changes**, **Approve**, **Submit
review**, and, once the checks show a green tick, **Merge pull request**, **Confirm merge** and **Delete branch**.
Then, back in Claude Code:
```text
Switch to main, pull the latest changes, create the tag session-07 on main and push the tag.
```
**You should see** Claude Code confirm the tag. (Tags can still be pushed; only changes to `main` need a pull request.)

**Step 3. Get the link to your repository at today's tag** (in Claude Code):
```text
Give me the GitHub web address of our repository at the tag session-03.
```
**You should see** an address like `https://github.com/asha-patel/loan-watch/tree/session-03`. Copy it: select it
with the mouse, then press `Ctrl+C` (Windows) or `Cmd+C` (Mac). Send it to your teammate in your team chat.

**Step 4. Take any screenshots today's list asks for.** Put the window you want to show on screen, then:
- **Windows:** press `Windows key + PrtScn`. The screen dims for a moment. The picture is saved in your
  **Pictures** folder, inside **Screenshots**.
- **Mac:** press `Cmd + Shift + 3`. The picture is saved on your **Desktop**.

**Step 5. Open the assignment** (in the browser).
1. Go to `https://classroom.google.com/c/ODk0MDczMzEwOTU4`. Sign in with your **university** Google account if asked.
   (The first time, accept the class invitation the instructor sent to your university email, or enter the class code.)
2. Click **Classwork** at the top of the page.
3. Click the assignment called **Session 03 assignment** (with your session number), then **View assignment**.

**Step 6. Attach your work.** In the **Your work** box on the right:
1. Click **Add or create**, then **File**, then **Upload**, then **Browse**. Choose your reflection sheet PDF from
   **Downloads** and click **Upload**.
2. Click **Add or create**, then **Link**. Paste the address from Step 3 (`Ctrl+V` or `Cmd+V`) and click **Add link**.
3. For each screenshot or other file: click **Add or create**, then **File**, then **Upload**, then **Browse**. Find the file
   (see Step 4 for where screenshots are saved), choose it, and click **Upload**.

**Step 7. Turn it in.** Click **Turn in**, then **Turn in** again in the box that appears.
**You should see** the word **Turned in** in the **Your work** box. If you need to change something before the
deadline, click **Unsubmit**, change it, and turn it in again.

### If you get stuck submitting

| What you see | Try this |
|---|---|
| The push or tag fails | See the "If you get stuck" table on the *Setup card: your team's repository on GitHub* |
| "Tag already exists" | You already tagged today. In Claude Code: `Move the tag session-03 to my latest commit and push it again, replacing the old tag.` |
| The instructor says the link shows "404" | The repository is not public, or the address is wrong. On GitHub: **Settings**, then **General**, scroll to **Danger Zone**, **Change visibility**, **Make public** (after checking no key or real data is in it). Then copy the address again |
| You cannot see the class in Google Classroom | You are signed in with a personal Google account. Click your picture at the top right and switch to your university account |
| No **Classwork** assignment for today | It may not be posted yet. Check again after 1:00 PM, or ask the instructor |
| Something is not finished by the deadline | Submit what you have. Say what is missing under point 3 of your reflection. An honest partial submission is better than none |
| The reflection runs over one page | Cut it to the most important points. Bullet points are fine |
| Still stuck after about 20 minutes | Come to the instructor's office |

---

## The thirteen assignments

Each one says why it matters, what to build, and what your reflection sheet must cover. The session's Afternoon Guide
has the click-by-click steps for the building.

### Session 1: Your team's project, and three ideas
**Morning:** LLMs versus agents; agentic opportunities in finance; your first hour in Claude Code; Git and GitHub;
Markdown files.
**Why:** everything you build lives in your repository, and a good product starts from a real, painful task.
**Build:**
1. The team repository, created from the course starter, on both laptops, with the tests passing (the *Setup card: your team's repository on GitHub*).
2. A `README.md`: team name, members, who does what, your ideas so far.
3. Two or three idea cards in `LOG.md` (target user, pain today, what the agent does, what a human must decide, data).
4. The chatbot-versus-agent comparison on your favourite idea (Afternoon Guide, Step 6).

**Your reflection sheet must cover** (with links where asked):
- [ ] Link to your team's public repository
- [ ] The test result line ("... passed") from **both** laptops
- [ ] The 2–3 idea cards
- [ ] Chatbot versus agent: the question asked, what each answered, what the agent did that the chat could not
- [ ] Screenshot: the repository page on github.com showing `README.md`


*Each session's assignment is added here on the morning of that session.*
