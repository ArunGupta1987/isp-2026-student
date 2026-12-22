# How Claude Code remembers

**The one rule:** the model (the AI itself) sees only the context window (the block of text it is handed on each turn). Every
kind of memory is a way of putting text back into that window. **The job:** a loan desk checking Asha's Bakery.
**The test, asked again and again:** does a new session (a new, empty conversation) know? About 60 minutes, 13 short prompts.

| Part | Memory | What students do | What they see |
|---|---|---|---|
| 1 | Context window (short-term) | Tell Claude a fact, ask in a new session, fill and compact the window | The new session does not know; `/context` grows, then shrinks |
| 2 | `CLAUDE.md` (you write it) | Write one rule in a file | Every new session knows the rule |
| 3 | Auto memory (Claude writes it) | Say "Remember…", open the notebook, make it forget | A note appears, is used, and is removed |
| 4 | Session records (the full history) | Find the records, go back to the first session | The old conversation comes back |
| 5 | Supermemory (an outside service) | Nothing: shown on slides only | How it works, and what it sends off the laptop |

## Before class (20 minutes)

1. Open the file explorer. In `C:\dev`, make a new folder called `memory-demo`. (Mac: Finder, your home folder, `dev`.)
   **It must be new and empty.** Claude Code keeps memory for each folder, and an old folder may already have some.
2. Open the Claude app, click the **Code** tab, click the folder name under the message box and choose `memory-demo`.
3. Do steps 1 to 13 once yourself, and write down your own numbers from `/context`. They will differ from ours.
4. Then make a second new folder, for example `memory-demo-2`, for the class. Your rehearsal left memory in the first one.

**To reset:** use a new empty folder with a new name. That is always safe, and nothing needs deleting.

Type everything in the Claude app, Code tab. When Claude asks for permission (it asks before it writes a file), click **Allow**.
Every step is safe to repeat. If a step fails in class, show the next slide: it has our result.

## The steps

### Part 1: short-term memory, the context window

### 1. Tell it, then ask it (slide 9)

Send these as two messages: the first line, wait for the answer, then the second.

```text
Today's applicant is Asha's Bakery. She wants Rs 6,00,000.
```

```text
How much does today's applicant want?
```

**You should see:** Rs 6,00,000. **Ours:** "Asha's Bakery wants Rs 6,00,000." Claude answered the first message with a list of
questions about the loan; ignore them.

### 2. A new session, the same question (slide 10)

Click **New session** (top of the list of sessions on the left). Check the folder is still `memory-demo`. Then type:

```text
How much does today's applicant want?
```

**You should see:** it does not know. **Ours (slide 11):** "I can't tell who today's applicant is or what they're asking for."
**Point at:** the same question, the same folder, a different answer. **If it does know:** Claude saved a note by itself; see
"What we tried" below, and use it as the lead-in to Part 3.

### 3. Look inside the window (slide 13)

In that same new session:

```text
/context
```

**You should see:** a table of what is in the window and how many tokens (pieces of words) each part uses. Write down the
total and the row called Messages. **Ours (slide 14):** 56.8k of 1 million; Messages 12.1k. `/context` is a command to Claude
Code itself; nothing is sent to the model.

### 4. Fill it up a little (slide 15)

Send the two lines together as one message. Wait for the essay (about a minute). Then send `/context` on its own.

```text
Today's applicant is Asha's Bakery. She wants Rs 6,00,000.
Write a 1,500-word history of banking in India.
```

```text
/context
```

**You should see:** Messages has grown. **Ours (slide 16):** total 56.8k to 79.4k; Messages 12.1k to 33.9k.

### 5. Compact, then check (slide 18)

Three messages, one at a time. `/compact` replaces the conversation with a summary of it; it takes about half a minute.

```text
/compact
```

```text
/context
```

```text
How much does today's applicant want?
```

**You should see:** Messages is smaller, and Claude still knows the amount. **Ours (slide 19):** total 79.4k to 59.1k; Messages
33.9k to 14.3k; "Today's applicant, Asha's Bakery, wants Rs 6,00,000." **Say:** the gist survived; nobody can promise which
detail a summary keeps.

### Part 2: long-term memory you write, CLAUDE.md

### 6. Write the rule down (slide 24)

Click **New session**. Two messages:

```text
What is our minimum cover ratio?
```

```text
Create CLAUDE.md with one line:
Our bank's minimum cover ratio is 1.25.
```

**You should see:** first, it does not know. Then Claude asks to create a file: click **Allow**. A new file, `CLAUDE.md`,
appears in `memory-demo`. **Ours:** "I don't know it: I found no mention of a cover ratio in my saved memory or in the files."
(The cover ratio is a business's monthly surplus divided by its monthly loan repayments.)

### 7. A new session, the same question (slide 25)

Click **New session**. Type:

```text
What is our minimum cover ratio?
```

**You should see:** 1.25. **Ours (slide 26):** "Our bank's minimum cover ratio is 1.25, as stated in the project's CLAUDE.md."
**Point at:** Claude names the file. In `/context` the file shows as a row called Memory files (27 tokens in ours).

### Part 3: long-term memory Claude writes, auto memory

### 8. Tell it what you like (slide 32)

Click **New session**. Two messages:

```text
Asha's Bakery wants Rs 600000. Say that in one short line.
```

```text
Remember: I like amounts in lakhs.
```

**You should see:** first "Rs 600000"; then Claude says it saved a note. **Ours:** "Asha's Bakery is asking for Rs 600000.",
then "I'll show amounts in lakhs from now on (1 lakh = 1,00,000), and I've saved that to memory for future sessions."

### 9. A new session, the same request (slide 33)

Click **New session**. Type:

```text
Asha's Bakery wants Rs 600000. Say that in one short line.
```

**You should see:** Rs 6 lakh. **Ours (slide 34):** "Asha's Bakery wants Rs 6 lakh."

### 10. Open the notebook (slide 35)

```text
What do you remember about me?
Show the files and where they are saved.
```

**You should see:** a folder name and two files: `MEMORY.md` (the index, one line for each note) and one note.
**Ours (slide 36):** the folder `C:\Users\<your name>\.claude\projects\C--dev-memory-demo\memory\`. On a Mac it is
`/Users/<your name>/.claude/projects/`, then the project's name, then `memory`. Copies of our files are in `rehearsed-copy`.
In `/context`, Memory files went from 27 tokens to 72.

### 11. Make it forget (slide 39)

```text
Forget that I like amounts in lakhs.
```

**You should see:** Claude removes the note and its line in `MEMORY.md`. If it asks to delete a file, click **Allow**.
**Ours (slide 40):** it emptied both files and left the empty note file behind, because our rehearsal could not approve the
delete. **Say:** memory is plain text; never ask Claude to remember a password or an API key (a secret code that lets a
program use a paid service).

### Part 4: the full history, session records

### 12. Find the records (slide 44)

```text
Where on this computer are my past conversations
in this folder saved? How many are there?
```

**You should see:** a folder name and a count; one file for each session, each ending in `.jsonl`.
**Ours:** `C:\Users\<your name>\.claude\projects\C--dev-memory-demo\`, 13 files. A student will have about eight.

### 13. Go back to the first session (slide 45)

In the list of sessions on the left, click the very first one (from step 1). Its conversation is on the screen again. Type:

```text
How much does today's applicant want?
```

**You should see:** Rs 6,00,000, or Rs 6 lakh. **Ours (slide 46):** "Asha's Bakery wants Rs 6 lakh." It wrote lakh because the
note from step 8 still existed when we resumed: a resumed session reads the memory files again.

### Part 5: Supermemory (slides 48 to 52). Shown, not run

Students type nothing. The slides explain what it is, how it works, and what it sends off the laptop.

- **What it is:** a memory service from Supermemory, a start-up in San Francisco (supermemory.ai). Its code is open source. It
  has a plugin (an add-on) for Claude Code. It is not part of Claude and not made by Anthropic.
- **What its plugin does (from its own documents):** after each answer it uploads the session's conversation, including what
  Claude read and ran, to the company's servers in the USA. On each new prompt it searches those memories by meaning and puts
  the matches into the context window.
- **Why we do not install it in class:** it needs an account, and it sends the conversation off the laptop. Its README says its
  filter for passwords cannot catch every secret. That is each student's own decision to make at home, and never on an
  employer's data without permission.
- **To try it at home (not rehearsed by us):** in the Claude Code prompt, type `/plugin marketplace add supermemoryai/claude-supermemory`,
  then `/plugin install supermemory`. The first session opens the browser to sign in. Use a practice folder with nothing private in it.

## If you get stuck

| You see | Type or do this |
|---|---|
| The new session in step 2 knows the applicant | Claude saved a note by itself. Do step 10 to see it, then carry on |
| `/context` shows nothing, or an error | Type it alone, with nothing else in the message |
| No New session button | Look at the top of the list of sessions on the left |
| Claude asks for permission | Read what it wants to do. Today, click Allow |
| It still says Rs 600000 in step 9 | Check the new session is in the same folder, `memory-demo` |
| Your numbers differ from ours | That is normal: every laptop has different tools switched on |
| You cannot see the `.claude` folder | It is hidden. Ask Claude: `Show me what is in your memory folder.` |
| Anything else | Raise your hand |

**On track if** you can show your `CLAUDE.md`, find Claude's note about you, and say why the new session in step 2 did not know.
**Saving your work:** `memory-demo` is a practice folder, not your team's repository (the shared folder that holds your
project), so there is nothing to commit or push. Leave it, or delete it.

## What we tried, and what we did not (for the instructor)

- **Rehearsed on 21 December 2026** on Windows 10, Claude Code 2.1.348, Sonnet 5.5, in a new empty folder `C:\dev\memory-demo`.
  Every "Ours" line and every number on the slides is from those runs.
- **How it was rehearsed:** each step was sent from the command line (`claude -p`), one fresh session for each "New session".
  **Nobody typed these in the Claude app's Code tab.** The buttons (New session, the list of sessions, Allow) and the look of
  `/context` in the app were not checked: do the 20-minute rehearsal above before class.
- **A finding to tell the class (slide 38):** in a first try we said "Our bank's minimum cover ratio is 1.25." in chat and
  never said remember. Claude saved a note by itself, and a new session answered "1.25, going by what you told me on
  21 December 2026." It did not save "Today's applicant is Asha's Bakery", a passing detail. That is why step 1 uses the
  applicant. It can vary from run to run.
- **Our `/context` is fuller than a student's:** this laptop has extra connectors switched on. Slide 14 adds two of its rows
  into one ("Connectors") and leaves out the rows for tools that are listed but not loaded.
- **Step 4 and step 5** ran exactly as written. The amount survived the compaction; a detail deep in a long session may not.
- **Step 11:** Claude emptied the note and the index but could not delete the file without approval. In the app, students
  will be asked, and can click Allow.
- **Step 12's count (13)** includes our extra rehearsal sessions.
- **A new session can also search the records if asked.** We typed "Search the saved conversation records and tell me how much
  she wants" in a new session, and it found Rs 6,00,000. It is not on a slide; use it if a student asks.
- **Facts about how memory works** (what loads at the start, the 200 lines or 25 kilobytes of `MEMORY.md`, what survives a
  compaction, 30 days of records, the three `CLAUDE.md` places) are from the Claude Code documentation at code.claude.com,
  read on 21 December 2026. They change between versions.
- **Supermemory was not installed or run.** Slides 48 to 52 are from its website, documents and plugin README, and a TechCrunch
  article, read on 21 December 2026. Not checked: the company's legal name, its security audit report, and whether its free
  plan still includes the Claude Code plugin on the day you teach.
- **Not tried:** a Mac; the Claude app's own memory panel; memory for helper agents; and the `/memory` command, which the
  documents describe for the terminal version.
