# Where did the tokens go? Track an agent team's token usage with PostHog

**The job:** a loan memo for Asha's Bakery, written by a coordinator (Claude itself) and three Haiku helpers (second Claudes on
the smallest model). **The thread:** the tokens (pieces of words, the unit AI models count and bill in) that one memo takes, and
which agent took them. We send those numbers to PostHog, a website that stores events (rows of data) and draws charts of them.
About 60 minutes, six short prompts. It follows "Watch it work: trace, debug and cost an agent".

| Part | What students do | What they see |
|---|---|---|
| 1 One call, one event | Run a team, then send one made-up event by hand | `200 {"status": 1}`, and one row in PostHog |
| 2 A whole run | Send every real model call, as numbers only | 22 events, and 760,551 tokens read for one memo |
| 3 The team | Read the run by agent; run it a cheaper way | The coordinator read the most; one helper took half the tokens |
| 4 Every run, by itself | Add a hook so that Claude Code reports each answer | A new line in `report.log` |

## Read this first: what was rehearsed, and what was not

Rehearsed once on 23 December 2026 with `claude -p` in `C:\dev\usage-rehearsal` (not typed in the app's Code tab).

- **Run, and real:** prompts 1 to 5. Every token figure on the slides comes from that run. Files are in `rehearsed-copy`.
- **Not sent to PostHog.** No PostHog account or key was available. The events went to a stand-in program on the rehearsal
  laptop that accepts anything and answers `{"status": 1}`. `rehearsed-copy/events-sent.jsonl` holds exactly what was sent.
- **Not seen at all:** every PostHog screen (slides 10, 18 and 31), PostHog's own cost figures, and the sign-up steps. These are
  from PostHog's documents. **Do them yourself before class and correct the button names.**
- **Not installed:** the hook in prompt 6. Claude wrote it and asked for permission to save it; that could not be given outside
  the app. It has never been seen to run.
- **Not run:** PostHog's plugin, its two SDK wrappers, OpenTelemetry, and Claude Code's own export (slides 40 and 41).
- In the rehearsal the event card was typed as text. In class it is pasted as a picture.

## Is PostHog safe for students' laptops? The check against the course rule

The rule: known, reputable makers; not Chinese-hosted or of unknown origin.

- **Passes on origin.** PostHog is a US company (San Francisco, founded 2020, backed by Y Combinator, GV and Stripe). Its code
  is open source (MIT licence). Data is kept in Amazon's data centres in Virginia or Frankfurt; the student chooses at sign-up.
- **Two serious incidents, from PostHog's own reports.** November 2025: its JavaScript (npm) packages were poisoned for about
  five hours by the Shai-Hulud 2.0 worm. December 2026: a break-in through PostHog's MCP server copied 329 AI provider keys that
  customers had left in the text of their traces, and the names and emails of 321 customers.
- **So this lecture installs nothing from PostHog** (no package, plugin or MCP server), **sends numbers only**, and uses made-up
  data. The only thing a student gives PostHog is an email address and token counts.
- This is a judgement call for the course lead. The course removed LiteLLM and Trivy after supply-chain incidents.

## Before class (45 minutes)

1. In a browser, open `posthog.com`, make a free account with your email (no card), and choose **US** or **EU**.
2. In PostHog, open **Settings**, then **Project**, and find the **Project token**. It starts `phc_`. This is the key that lets a
   program write events into your project. Keep the tab open. Never paste the token into Claude, a slide or a chat.
3. Open the Claude app, click the **Code** tab, and choose a new empty folder: `C:\dev\usage` (Mac: `dev/usage` in your home
   folder). It must be new: Claude Code keeps its records for each folder.
4. Do prompts 1 to 6 once. Write down your own numbers; they will differ from ours.
5. In PostHog, click **AI Observability**, then **Traces**. Take pictures of what you see for slides 18 and 31.

**To reset:** use a new empty folder (for example `usage2`). Old events in PostHog do no harm.

Type everything in the Claude app, Code tab. When Claude asks for permission, click **Allow**.
If a step fails in class, show the next slide: it has our result.

## The steps

### 1. Make the job, and run a team (slide 12)

```text
Make application.md: Asha's Bakery asks for a loan of Rs 6,00,000,
with made-up figures. Make policy.md: three short lending rules.
Then use three Haiku helpers, one after another: 1 pulls out the
numbers, 2 checks them against the policy, 3 writes memo.md.
```

**You should see:** `application.md`, `policy.md` and `memo.md`, and three helpers named in Claude's answer.
**Ours:** 65 seconds; 14 model calls (5 by the coordinator on Sonnet, 3 by each helper). The memo declined the loan as asked and
offered Rs 5,25,000.

### 2. A safe place for the key (slide 14)

```text
Make a file .env with these two lines:
POSTHOG_KEY=paste-here
POSTHOG_HOST=https://us.i.posthog.com
Add .env to .gitignore. Then open .env in a text editor for me.
```

**You should see:** the file `.env` open in a text editor. Replace `paste-here` with your project token, and save.
**Ours:** 12 seconds for the first four lines. The last sentence (opening the editor) was not rehearsed; if nothing opens, open
`.env` from the folder yourself (Windows: right-click, Open with, Notepad).
**EU accounts:** change `us` to `eu` in the second line. **Point at:** the token goes into the editor, not into Claude.

### 3. Send one event, by hand (slides 15 and 16)

First take a picture of the dark card on slide 15: Windows + Shift + S (Mac: Cmd + Ctrl + Shift + 4). Paste it into Claude with
Ctrl + V (Mac: Cmd + V). Then type under it:

```text
Write hello.py: it sends this one event to PostHog, for a made-up call:
Haiku, 1,000 tokens in, 200 out. Only Python's standard library.
Read the key from .env. Run it.
```

**You should see:** `200 {"status": 1}`. **Ours:** 21 seconds. Then, in PostHog: **AI Observability**, **Traces**: one trace
(not rehearsed). **Before and after:** slide 17 shows the seven fields that left the laptop.
**Safe to repeat:** each run adds one more made-up row.

### 4. Send the whole run (slide 23)

```text
Claude Code keeps a record of every model call, yours and each helper's.
Write report.py: it sends one event per call to PostHog, like hello.py.
One trace per prompt I typed; each helper is a span under it, with its name.
Numbers only: no prompts, no answers. Never send a call twice. Run it.
```

**You should see:** a list of calls sent, and a total. **Ours:** 69 seconds; 22 events, then 0 on a second run.
**Point at:** slide 25. The memo run read 760,551 tokens, of which 28 were "new input"; the rest came from the cache (text the
model reads again at about a tenth of the price). Claude added the two cache fields without being asked.
**Safe to repeat:** `report.py` keeps a list of what it has sent in `sent.json`. Do not delete that file.

### 5. The same memo, a cheaper way (slide 32)

```text
Write the memo again, a cheaper way:
one Haiku helper does all three jobs.
Save memo-one.md. Then run report.py.
```

**You should see:** `memo-one.md`, and a few new events sent. **Ours:** 36 seconds; 6 calls against 14, 382,077 tokens read
against 760,551, and the same decision. One run each: an illustration, not a measurement.

### 6. Make it report by itself (slide 38). Not rehearsed to the end

```text
Make report.py run by itself each time you finish answering:
add a Stop hook to this folder's Claude settings.
Then tell me how to check that it ran.
```

**You should see:** Claude asks to edit `.claude/settings.json`. Click **Allow**. After Claude's next answer, `report.log` has a
new line. **Ours:** Claude proposed the hook on slide 39 and stopped at the permission step.
**If it does not work:** show slide 39 and move on. To undo it, delete `.claude/settings.json` from the folder.

## Our numbers (one run each)

| Run | Agent | Model | Calls | Tokens read | Tokens written |
|---|---|---|---|---|---|
| Team of three | main (the coordinator) | Sonnet | 5 | 287,640 | 1,876 |
| | Extract application numbers | Haiku | 3 | 156,686 | 1,048 |
| | Check numbers against policy | Haiku | 3 | 157,366 | 1,643 |
| | Write loan memo | Haiku | 3 | 158,859 | 1,233 |
| | **Whole trace** | | **14** | **760,551** | **5,800** |
| One helper | main (the coordinator) | Sonnet | 3 | 223,523 | 822 |
| | One-shot loan memo | Haiku | 3 | 158,554 | 1,934 |
| | **Whole trace** | | **6** | **382,077** | **2,756** |
| Writing `report.py` | main | Sonnet | 6 | 394,550 | 6,184 |

Tokens read = new input (28 in the team run) + cache write (143,502) + cache read (617,021).
Claude Code's own cost estimate for the team run: $0.1732 for Sonnet and $0.0195 for Haiku, at list prices (Rs 16 and Rs 1.8 at
Rs 92 to the dollar). On a subscription this is not a bill. PostHog's cost figures were not seen.

## If you get stuck

| You see | Do this |
|---|---|
| The picture will not paste | Type the card's lines from slide 15 |
| An error that names `.env` or a key | Open `.env`. Are both lines there? Did you save it? |
| `200`, but PostHog shows nothing | Wait a minute and reload. Check the token. EU account: use `https://eu.i.posthog.com` |
| "python is not recognized" | Tell Claude: use `py`, not `python` |
| Claude cannot find the records | Tell Claude: look in the `.claude` folder in my home folder, under `projects` |
| The same calls appear twice in PostHog | `sent.json` was deleted. Leave it; use a new folder next time |
| Anything else | Ask the instructor |
