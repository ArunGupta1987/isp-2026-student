This is my reflection.

Arun

# Reimagining Finance with Agentic AI

Ahmedabad University · Independent Study Period, December 2026 · Professor Arun Gupta

Everything you need for the course is here. Each session's folder appears **on the morning of that session**.

| When | Open |
|---|---|
| Before the course | [Course Outline](Course%20Outline.md) |
| Session 1 | [1_CourseKickoff.pptx](Session%2001%20-%20LLMs%20vs%20Agents/1_CourseKickoff.pptx?raw=1) · [2_HowLLMsWork.pptx](Session%2001%20-%20LLMs%20vs%20Agents/2_HowLLMsWork.pptx?raw=1) · [3_AgenticAI.pptx](Session%2001%20-%20LLMs%20vs%20Agents/3_AgenticAI.pptx?raw=1) · [4_Agentic opportunities in finance I.pptx](Session%2001%20-%20LLMs%20vs%20Agents/4_Agentic%20opportunities%20in%20finance%20I.pptx?raw=1) · [5_Git+GitHub.pptx](Session%2001%20-%20LLMs%20vs%20Agents/5_Git+GitHub.pptx?raw=1) · [6_MarkdownFiles.pptx](Session%2001%20-%20LLMs%20vs%20Agents/6_MarkdownFiles.pptx?raw=1) · [Session 01 Afternoon Guide.md](Session%2001%20-%20LLMs%20vs%20Agents/Session%2001%20Afternoon%20Guide.md) · [Reserve Projects.md](Session%2001%20-%20LLMs%20vs%20Agents/Reserve%20Projects.md) |
| Session 2 | [1_Git+GitHub.pptx](Session%2002%20-%20Coding%20Agents,%20Costs%20and%20Project%20Selection/1_Git+GitHub.pptx?raw=1) · [2_MarkdownFiles.pptx](Session%2002%20-%20Coding%20Agents,%20Costs%20and%20Project%20Selection/2_MarkdownFiles.pptx?raw=1) · [3_Agentic opportunities in finance.pptx](Session%2002%20-%20Coding%20Agents,%20Costs%20and%20Project%20Selection/3_Agentic%20opportunities%20in%20finance.pptx?raw=1) · [4_Claude Code.pptx](Session%2002%20-%20Coding%20Agents,%20Costs%20and%20Project%20Selection/4_Claude%20Code.pptx?raw=1) · [5_Researching your idea with AI.pptx](Session%2002%20-%20Coding%20Agents,%20Costs%20and%20Project%20Selection/5_Researching%20your%20idea%20with%20AI.pptx?raw=1) · [6_The free AI stack.pptx](Session%2002%20-%20Coding%20Agents,%20Costs%20and%20Project%20Selection/6_The%20free%20AI%20stack.pptx?raw=1) |
| Session 3 | [1_What is ML.pdf](Session%203/1_What%20is%20ML.pdf?raw=1) · [2_Future of AI.pdf](Session%203/2_Future%20of%20AI.pdf?raw=1) · [3_Ponytail.pdf](Session%203/3_Ponytail.pdf?raw=1) · [4_SDD.pdf](Session%203/4_SDD.pdf?raw=1) · [claude-practice (practice files)](Session%203/claude-practice) |
| Session 4 | [1_Claude Usage Limits.pdf](Session%204/1_Claude%20Usage%20Limits.pdf?raw=1) · [2_SDD_Theory.pdf](Session%204/2_SDD_Theory.pdf?raw=1) · [3_MattPocock_SDD.pdf](Session%204/3_MattPocock_SDD.pdf?raw=1) · [thread_tokens.py](Session%204/thread_tokens.py?raw=1) · [Matt Pocock's skills (GitHub)](https://github.com/mattpocock/skills) |

## Get it on your laptop

In the terminal, in your course folder (`cd C:\dev` on Windows, `cd ~/dev` on a Mac):

- **First time:** `gh repo clone ArunGupta1987/isp-2026-student`
- **Every morning after that:** `cd isp-2026-student`, then `git pull`

## Your daily routine

In Claude Code, inside your team's repository. Type each prompt as shown:

1. **Start:** `Pull the latest changes from GitHub.`
2. **New piece of work (from Session 5):** `Create a branch called feature/short-name and switch to it.`
3. **Build:** plan first (press `Shift+Tab` for Plan Mode), read every change before you choose **Yes**, and never let
   Claude Code weaken a test to make it pass.
4. **Check:** `Run the tests and tell me the result.`
5. **Save:** `Commit this with a clear message and push it to GitHub.`
6. **From Session 7:** `Open a pull request into main.` Your teammate reads it and merges it on GitHub.
7. **End of the afternoon:** fill in today's entry in `LOG.md`, then submit today's assignment (below).

Never put a password, an API key or real customer data in your repository: it is public. Keys go only in `.env`.

## Submitting each afternoon's assignment

Due **before 9:30 AM on the next class day** (Session 13: before the Expo). Both teammates turn it in. What to build
and what to write about are in **Today's assignment**, at the end of that session's Afternoon Guide.

1. **Together, without AI**, write a one-page reflection sheet in Google Docs: what you set out to do, what you did,
   what did not work and why, what you learned, what comes next, and who did what. Cover every point in today's
   assignment. Then click **File → Download → PDF Document**.
2. In Claude Code (replace `03` with today's session number):
   `Commit and push all of today's changes, create the tag session-03 and push it, then give me our repository's web address at that tag.`
   **From Session 7**, `main` is protected, so instead: `Put today's changes on a branch, push it and open a pull request into main.`
   When your teammate has merged it: `Switch to main, pull, create the tag session-07, push it, and give me our repository's web address at that tag.`
3. Screenshots, if today's assignment asks for them: Windows `Windows+PrtScn` (saved in **Pictures → Screenshots**);
   Mac `Cmd+Shift+3` (saved on the **Desktop**).
4. In the browser, open `https://classroom.google.com/c/ODk0MDczMzEwOTU4` with your **university** account, click
   **Classwork**, then today's assignment. Use **Add or create → File** for the PDF and screenshots, and **Add or
   create → Link** for the web address. Click **Turn in**. **You should see** "Turned in".

## If you get stuck

| What you see | Try this |
|---|---|
| `git pull` says "not a git repository" | You are in the wrong folder. Type `cd C:\dev\isp-2026-student` (Mac `cd ~/dev/isp-2026-student`) |
| The push is rejected ("fetch first") | In Claude Code: `Pull the latest changes from GitHub, then push my commit.` |
| "Tag already exists" | In Claude Code: `Move the tag session-03 to my latest commit and push it again.` |
| You cannot see the class in Google Classroom | Switch to your university Google account (your picture, top right) |
| Something is not finished by the deadline | Submit what you have and say what is missing in your reflection sheet |
| Still stuck after about 20 minutes | Come to the instructor's office with your laptop and what you tried |
