"""Where did the tokens go? Track an agent team's token usage with PostHog. For beginners (about 60 minutes).
Build with: python tools/slides/build_deck.py "Course Materials/PostHog Token Tracking for Beginners"

The sequel to "Watch it work: trace, debug and cost an agent". There, trace.py read Claude Code's own records for one
run on one laptop. Here the same records are sent, as numbers only, to PostHog (a hosted analytics service with an AI
Observability product), so that every run and every agent reports to one place.

One job runs through it: a loan memo for Asha's Bakery, written by a coordinator and three Haiku helpers. One number
to watch: the tokens one memo takes, and which agent took them.

WHAT IS REAL AND WHAT IS NOT (23 December 2026). The prompts on the "Try it" slides 1 to 5 were run once with
`claude -p`, and every token figure is from that run (see Demos.md and rehearsed-copy). The events were sent to a
stand-in on the rehearsal laptop, NOT to PostHog: no PostHog account or key was available. So nothing on PostHog's
own screens has been seen, PostHog's cost figures are not on the slides, and the sign-up steps are from PostHog's
documents. The hook in "Try it 6" was proposed by Claude but never installed. Facts about PostHog and Claude Code were
read in their documents on the same day (see the Sources slide).
"""
SESSION = None
TITLE = "Where did the tokens go? Tracking usage with PostHog"

WHERE = "Type this in the Claude app, Code tab"
INR = 92                                           # rupees to the US dollar, as in the tracing deck

# ---- the rehearsal's real results (23 December 2026). Tokens read = new input + cache write + cache read.
#        agent,                         model,    calls, read,    written
TEAM = [("main (the coordinator)",       "Sonnet", 5, 287_640, 1_876),
        ("Extract application numbers",  "Haiku",  3, 156_686, 1_048),
        ("Check numbers against policy", "Haiku",  3, 157_366, 1_643),
        ("Write loan memo",              "Haiku",  3, 158_859, 1_233)]
ONE = [("main (the coordinator)", "Sonnet", 3, 223_523, 822), ("One-shot loan memo", "Haiku", 3, 158_554, 1_934)]
NEW_IN, CACHE_WRITE, CACHE_READ = 28, 143_502, 617_021          # the team run's 760,551 tokens read, by kind
SCRIPT = (6, 394_550, 6_184)                                     # calls, read, written: Claude writing report.py
USD_SONNET, USD_HAIKU = 0.1732, 0.0195                           # Claude Code's own estimate for the team run


def tot(run, i):
    return sum(r[i] for r in run)


def n(x):
    return format(x, ",")


def T(x, y, w, h, text, **k):
    return {"t": "text", "x": x, "y": y, "w": w, "h": h, "text": text, **k}


def B(x, y, w, h, **k):
    return {"t": "box", "x": x, "y": y, "w": w, "h": h, **k}


def L(x1, y1, x2, y2, **k):
    return {"t": "line", "x1": x1, "y1": y1, "x2": x2, "y2": y2, **{"color": "amber_dk", "width": 3.5, "arrow": True, **k}}


def box(x, y, w, h, text, fill="tint", line="line", size=24, color="ink", **k):
    return [B(x, y, w, h, fill=fill, line=line, radius=0.08),
            T(x + 0.12, y, w - 0.24, h, text, size=size, color=color, align="c", anchor="middle", space=4, **k)]


def say(text, y=4.9, size=24):
    return [T(0.6, y, 12.1, 0.7, text, size=size, font="head")]


def dark(y, h, head, lines, size=20):
    """A dark card in a mono font: something to photograph, or the exact text of a file."""
    return [B(1.4, y, 10.5, h, fill="ink", radius=0.03),
            T(1.8, y + 0.15, 9.7, 0.4, head, size=14, bold=True, color="amber"),
            T(1.8, y + 0.62, 9.7, h - 0.75, lines, size=size, color="paper", font="mono", space=5)]


def pic(title, parts, notes, caption=None, **k):
    return {"kind": "canvas", "title": title, "parts": parts, "notes": notes, **({"caption": caption} if caption else {}), **k}


def ask(title, subtitle, notes):
    return {"kind": "ask", "title": title, "subtitle": subtitle, "notes": notes}


def try_it(num, title, prompt, see, notes, watch="Click Allow when Claude asks", **k):
    return {"kind": "demo", "chip": f"Try it  ·  {num}", "title": title, "where": WHERE, "type": prompt, "watch": [watch],
            "expect": [see], "type_size": 22, "notes": f"Try it {num} in Demos.md. {notes}", **k}


def ba(title, bh, before, ah, after, change, so_what, notes):
    return {"kind": "before_after", "title": title, "before_head": bh, "after_head": ah, "before": before, "after": after,
            "change": change, "so_what": so_what, "notes": notes}


def road(done):
    """The hour in four steps. They turn amber one at a time."""
    steps = [("One event", "one model call"), ("A whole run", "every call"), ("The team", "who used what"), ("Every run", "by itself")]
    parts = []
    for i, (big, small) in enumerate(steps):
        x, on, now = 0.6 + i * 3.11, i < done, i == done - 1
        if i:
            parts.append(L(x - 0.42, 3.2, x - 0.08, 3.2, color="amber_dk" if on else "line"))
        parts += [B(x, 2.3, 2.6, 1.8, fill="amber" if now else "amber_tint" if on else "tint", line="amber" if on else "line", radius=0.08),
                  T(x, 2.45, 2.6, 0.9, big, size=25, font="head", align="c", anchor="middle", color="ink" if on else "mist"),
                  T(x, 3.3, 2.6, 0.6, small, size=19, align="c", anchor="middle", color="slate" if on else "mist")]
    return parts


def tree():
    """One trace: the coordinator on top, three helpers under it."""
    return (box(4.4, 1.9, 4.5, 1.0, ["main: the coordinator"], fill="amber", line="amber", size=21) +
            [L(5.3, 2.95, 2.5, 3.7, width=2.5), L(6.65, 2.95, 6.65, 3.7, width=2.5), L(8.0, 2.95, 10.8, 3.7, width=2.5)] +
            box(0.6, 3.75, 3.85, 1.3, ["Extract numbers"], size=21) + box(4.74, 3.75, 3.85, 1.3, ["Check policy"], size=21) +
            box(8.88, 3.75, 3.85, 1.3, ["Write memo"], size=21))


CARD = ["Send to:        POSTHOG_HOST + /i/v0/e/   (a POST, as JSON)", "api_key:        POSTHOG_KEY, from the file .env",
        "event:          $ai_generation", "distinct_id:    asha-loan-desk", "$ai_trace_id:   which run",
        "$ai_span_name:  which agent", "$ai_model, $ai_provider", "$ai_input_tokens, $ai_output_tokens"]

CACHE = {"title": "Our memo run reported 28 “input tokens”. How many tokens did the models really read?",
         "options": ["28", "About 760,000"], "prompt": "Hands up for A. Hands up for B."}
WHO = {"title": "Three helpers share one model. Which field tells PostHog which helper used the tokens?",
       "options": ["$ai_model", "$ai_span_name"], "prompt": "Hands up for A. Hands up for B."}

SLIDES = [
    {"kind": "title", "title": "Where did the tokens go?", "subtitle": "Track an agent team's token usage with PostHog",
     "notes": "About an hour. Left screen: slides. Right screen: the Claude app, Code tab, in a new empty folder called usage, "
              "and a browser with PostHog open. Six short prompts. One job: a loan memo for Asha's Bakery, written by a team. "
              "One number to watch: the tokens one memo takes."},

    ask("A team of four agents writes one short loan memo. How many tokens do they read?", "Hands up: 5,000. Hands up: 50,000. Hands up: 500,000.",
        "A token is a piece of a word: the unit that AI models count text in, and the unit you are billed in. Collect the "
        "hands and write the three counts on the board. Do not answer: slide 25 has our real figure, 760,551."),

    {"kind": "compare", "title": "Last lecture, and today",
     "left": ("trace.py, last lecture", ["One run", "On one laptop", "You must ask for it", "Gone when the folder goes"], "plain"),
     "right_col": ("A usage dashboard, today", ["Every run", "Every agent, in one place", "It reports by itself", "Kept, and drawn as charts"], "good"),
     "caption": "The same numbers. Today they leave the laptop.",
     "notes": "In “Watch it work” we read Claude Code's own record of a run with a small program, trace.py. That answers a "
              "question about one run. A founder needs the same numbers for every run, every day: a dashboard (one screen of "
              "charts that updates by itself)."},

    pic("Three questions a usage dashboard answers",
        box(0.6, 2.2, 3.85, 2.2, ["How many tokens?", ("per memo, per day", "slate")], size=26) +
        box(4.74, 2.2, 3.85, 2.2, ["Which agent?", ("the manager, or a helper", "slate")], fill="amber_tint", line="amber", size=26) +
        box(8.88, 2.2, 3.85, 2.2, ["Is it rising?", ("this week against last", "slate")], fill="green_tint", line="green", size=26) +
        say("Tracking usage means recording these numbers for every run, as it happens."),
        "Usage here means tokens: what the models read and wrote. Cost follows from it: tokens multiplied by the model's "
        "price. An agent is an AI model that works in steps with tools; a multi-agent system is a team of them."),

    pic("PostHog: a place to send the numbers",
        box(0.6, 2.1, 3.85, 2.4, ["What", ("a website that stores events", "slate"), ("and draws charts of them", "slate")], size=22) +
        box(4.74, 2.1, 3.85, 2.4, ["Who", ("PostHog, San Francisco.", "slate"), ("Founded 2020. Open source", "slate")], size=22) +
        box(8.88, 2.1, 3.85, 2.4, ["Price", ("100,000 AI events a month", "slate"), ("free. No card", "slate")], fill="green_tint", line="green", size=22) +
        say("Its product for agents is called AI Observability.", y=4.9),
        "An event is one row of data that says: this happened, at this time, with these details. PostHog began as a tool for "
        "counting clicks on websites; AI Observability (called LLM analytics until 2026) counts model calls the same way. "
        "Observability: you can understand a system from the records it leaves. The free allowance is 100,000 AI events a "
        "month with one project and one year of history; after that about $0.00035 an event.",
        caption="You choose where the data is kept: the United States (Virginia) or the EU (Frankfurt)."),

    {"kind": "table", "title": "Is it safe for your laptop? Our check",
     "header": ["We checked", "We found"], "widths": [3.6, 8.5], "row_h": 0.62, "size": 19,
     "rows": [["The maker", "A known US company; the code is open (MIT licence)"],
              ["Where data is kept", "Amazon's data centres in Virginia or Frankfurt. Your choice"],
              ["November 2025", "Its JavaScript packages were poisoned for about 5 hours"],
              ["December 2026", "Attackers took 329 AI keys that customers had sent inside traces"],
              ["So, today", "Nothing is installed. Numbers only. Made-up data"]],
     "caption": "A reputable maker, with two serious incidents. So we send it as little as possible.",
     "notes": "The course rule: tools from known, reputable makers, not Chinese-hosted or of unknown origin. PostHog passes "
              "that, with a caution your instructor decided to state openly. November 2025: a worm called Shai-Hulud 2.0 "
              "published bad versions of PostHog's npm packages; PostHog says only its JavaScript packages were affected. "
              "December 2026: a break-in through PostHog's own MCP server copied 329 keys for AI providers that customers had "
              "left in the text of their traces, and the names and emails of 321 customers. Both are from PostHog's own "
              "published reports. Today we install no PostHog package, plugin or MCP server, and we send no text."},

    pic("The hour in four steps", road(0) + say("And one job: a loan memo for Asha's Bakery."), "This picture returns after each part."),

    # ------------------------------------------------------------------ 1
    {"kind": "section", "thread": "Concept", "title": "One call, one event", "minutes": 15, "subtitle": "Part 1 of 4: send a single row"},

    pic("Every model call becomes one row",
        box(0.6, 2.3, 3.3, 1.7, ["A model call", ("Claude reads, then writes", "slate")], size=23) + [L(4.0, 3.15, 4.9, 3.15)] +
        box(5.0, 2.3, 3.3, 1.7, ["An event", ("who, which model,", "slate"), ("tokens in, tokens out", "slate")], fill="amber_tint", line="amber", size=23) +
        [L(8.4, 3.15, 9.3, 3.15)] +
        box(9.4, 2.3, 3.33, 1.7, ["PostHog", ("stores it, adds it up", "slate")], fill="green_tint", line="green", size=23) +
        say("PostHog's name for this event is $ai_generation.", y=4.6),
        "A model call is one round trip to the AI: everything it is given goes in, one reply comes out. An agent makes many "
        "calls for one job. A generation is PostHog's word for one model call. PostHog works out a cost for each event by "
        "itself, from the model's name and the token counts."),

    {"kind": "steps", "title": "Get ready 1: a free PostHog account",
     "steps": [("Open", "posthog.com in your browser. Click Get started"), ("Sign up", "with your email. No card. Choose US or EU"),
               ("Copy", "Settings, Project: the Project token. It starts phc_")],
     "caption": "Leave the PostHog tab open. Do not paste the token into Claude.",
     "notes": "NOT REHEARSED: no account was made while this deck was built; the steps are from PostHog's documents. Do them "
              "yourself before class and correct the button names. The project token is the key that lets a program write "
              "events into your project. PostHog's documents call it write-only: it cannot read your data. Treat it as a key "
              "all the same. Students who choose EU change one line in the next step."},

    {"kind": "steps", "title": "Get ready 2: an empty folder",
     "steps": [("Open", "the Claude app. Click the Code tab"), ("Choose", "a new empty folder called usage"),
               ("Check", "the folder name shows above the prompt box")],
     "caption": "Windows: C:\\dev\\usage      Mac: dev/usage in your home folder",
     "notes": "Slowly, on the right screen. Wait until every hand is up. A folder is a place on the computer that holds "
              "files. The folder must be new: Claude Code keeps its records for each folder separately, and today we read them."},

    try_it(1, "Make the job, and run a team",
           "Make application.md: Asha's Bakery asks for a loan of Rs 6,00,000,\nwith made-up figures. Make policy.md: three short lending rules.\n"
           "Then use three Haiku helpers, one after another: 1 pulls out the\nnumbers, 2 checks them against the policy, 3 writes memo.md.",
           "memo.md, and three helpers in Claude's answer",
           "About a minute; ours took 65 seconds. A Haiku helper is a second Claude on the smallest model, started for one "
           "job. Claude itself is the coordinator: the agent that hands out the work. Every student's bakery has different "
           "figures, so every student's token counts will differ from ours.", watch="Three helpers start, one by one", type_size=19),

    {"kind": "stats", "title": "Ours: one memo took 14 model calls",
     "stats": [(str(tot(TEAM, 2)), "model calls for one memo"), ("5", "by the coordinator, on Sonnet"), ("9", "by three Haiku helpers, 3 each")],
     "big": 60, "caption": "Each call is one row we could send. So far, none has left the laptop.",
     "notes": "Real, from the rehearsal. Our memo declined the loan as asked and offered Rs 5,25,000. Nobody asked for 14 calls: "
              "an agent decides how many steps to take, and each step is a call. That is why usage must be measured, not guessed."},

    try_it(2, "A safe place for the key",
           "Make a file .env with these two lines:\nPOSTHOG_KEY=paste-here\nPOSTHOG_HOST=https://us.i.posthog.com\n"
           "Add .env to .gitignore. Then open .env in a text editor for me.",
           ".env opens. Replace paste-here with your token. Save",
           "Ours took 12 seconds. A .env file is a small text file that holds keys, kept out of the project's shared history "
           "by a list called .gitignore. The student pastes the token into the editor, never into the chat. EU accounts: "
           "change us to eu in the second line. Not rehearsed: the last sentence, which opens the editor.",
           watch="Paste the token in the editor, not in Claude", type_size=20),

    pic("Take a picture of this card", dark(1.9, 3.75, "ONE MODEL CALL = ONE EVENT", CARD, size=18),
        "Students take a picture of the dark card: Windows + Shift + S (Mac: Cmd + Ctrl + Shift + 4), then paste it into "
        "Claude with Ctrl + V (Mac: Cmd + V). It is PostHog's own recipe for sending one event with no extra software, from "
        "its page on manual capture. A POST is a web request that sends data. JSON is a plain-text way to write data as "
        "names and values. distinct_id says whose usage this is; we use one name for the whole loan desk.",
        caption="Windows + Shift + S   (Mac: Cmd + Ctrl + Shift + 4). Then paste it into Claude."),

    try_it(3, "Send one event, by hand",
           "Write hello.py: it sends this one event to PostHog, for a made-up call:\nHaiku, 1,000 tokens in, 200 out. "
           "Only Python's standard library.\nRead the key from .env. Run it.",
           "200 {\"status\": 1}: PostHog accepted it",
           "Typed under the pasted picture. Ours took 21 seconds. “Only Python's standard library” means nothing is "
           "downloaded or installed: the program uses what Python already has. 200 is the web's code for OK. In the "
           "rehearsal the card was typed as text, not pasted as a picture.", watch="The picture is above your words", type_size=20),

    ba("Ours: one row left the laptop",
       "Before", ["hello.py:  no such file", "", "Events sent:  0"],
       "After", ["event:  $ai_generation", "distinct_id:  asha-loan-desk", "$ai_span_name:  extract-numbers",
                 "$ai_model:  claude-haiku-5-5", "$ai_provider:  anthropic", "$ai_input_tokens:  1000", "$ai_output_tokens:  200", "",
                 "Answer:  200 {\"status\": 1}"],
       "One POST to /i/v0/e/", "One model call, described in seven fields",
       "The right-hand side is word for word what hello.py sent in the rehearsal. It went to a stand-in on our own laptop, "
       "not to PostHog, because we had no PostHog key: so the answer shown is the stand-in's. Notice what Claude chose: the "
       "full model name, and a helper's name for the span."),

    {"kind": "steps", "title": "Now look in PostHog",
     "steps": [("Go to", "the PostHog tab in your browser"), ("Click", "AI Observability, then Traces"),
               ("Find", "one trace: Haiku, 1,000 in, 200 out, and a cost")],
     "caption": "Nothing there? Wait a minute and reload the page.",
     "notes": "NOT REHEARSED: we have not seen this screen. PostHog accepts any token without an error, so a wrong token "
              "shows up only as an empty screen. The path is from PostHog's documents: AI Observability, then "
              "Traces. A trace is the record of one run; it holds one or more generations. The cost is PostHog's own sum, from "
              "the model's name and the tokens; if it does not know the model's name, the cost is blank."},

    pic("Where we are", road(1) + say("One made-up call, sent by hand."), "Next: the real calls, all of them."),

    # ------------------------------------------------------------------ 2
    {"kind": "section", "thread": "Concept", "title": "A whole run", "minutes": 15, "subtitle": "Part 2 of 4: one event for every call"},

    pic("Claude Code has already written everything down",
        box(0.6, 2.3, 3.6, 1.8, ["Claude Code's records", ("every call, on your laptop", "slate")], size=22) + [L(4.3, 3.2, 4.9, 3.2)] +
        box(5.0, 2.3, 3.6, 1.8, ["report.py", ("reads the numbers,", "slate"), ("sends one event a call", "slate")], fill="amber", line="amber", size=22) +
        [L(8.7, 3.2, 9.3, 3.2)] +
        box(9.4, 2.3, 3.33, 1.8, ["PostHog", ("a trace for each run", "slate")], fill="green_tint", line="green", size=22) +
        say("We do not measure anything new. We forward what is recorded."),
        "From last lecture: Claude Code saves a record of every session and every helper in a folder called .claude in your "
        "home folder, with each call's model and token counts. Today's program, report.py, reads those files and sends one "
        "event for each call. The layout of the records is not documented and may change."),

    {"kind": "compare", "title": "Numbers only",
     "left": ("Sent to PostHog", ["The model's name", "Token counts", "The agent's name", "The time"], "good"),
     "right_col": ("Stays on the laptop", ["Your prompts", "The agents' answers", "The customer's documents", "Any key or password"], "bad"),
     "caption": "The 329 stolen keys had been sent as text inside traces.",
     "notes": "PostHog can store the full text of every prompt and answer, and by default its own tools send it. That is "
              "useful for debugging and it is also customer data in someone else's data centre. The December 2026 break-in is "
              "the lesson: the attackers found keys because customers' prompts contained them. PostHog's own switch for this "
              "is called privacy mode. We go further and never read the text at all."},

    try_it(4, "Send the whole run",
           "Claude Code keeps a record of every model call, yours and each helper's.\nWrite report.py: it sends one event per call to PostHog, like hello.py.\n"
           "One trace per prompt I typed; each helper is a span under it, with its name.\nNumbers only: no prompts, no answers. Never send a call twice. Run it.",
           "A list of calls sent, and a total",
           "About a minute; ours took 69 seconds. A span is one part of a trace: here, one agent's share of the run. “Never "
           "send a call twice” matters: a call sent twice is counted twice. Ours keeps a list of what it has sent in a file, "
           "sent.json.", watch="Claude looks in its own .claude folder", type_size=17),

    {"kind": "stats", "title": "Ours: 22 events sent. Run again: 0",
     "stats": [("22", "events: one for every call so far"), ("0", "sent when we ran it again"), ("3", "traces: one for each prompt we typed")],
     "big": 60, "caption": "The memo run is one trace of 14 calls. The other two traces are us, building the reporter.",
     "notes": "Real. 13 calls by the main session and 9 by helpers. The three traces: the memo, hello.py, and writing report.py "
              "itself. Sent to our stand-in, not to PostHog. report.py runs in under a second and makes no model call."},

    {"kind": "table", "title": "The surprise: one memo, 760,551 tokens read",
     "header": ["Kind of token", "In our memo run", "What it is"], "widths": [3.3, 3.0, 5.8], "row_h": 0.66, "size": 20,
     "rows": [["New input", n(NEW_IN), "Text the model had not seen before"],
              ["Cache write", n(CACHE_WRITE), "Text read once and kept for re-use"],
              ["Cache read", n(CACHE_READ), "Kept text, read again at about a tenth of the price"],
              ["Written (output)", n(tot(TEAM, 4)), "The models' replies"]],
     "caption": "Send only “input tokens” and you report 28 of 760,551.",
     "notes": "The answer to the opening question. Each call re-reads everything so far: Claude Code's own instructions, its "
              "list of tools, the files. That was about 50,000 tokens a call, 14 times. Text the model reads again within a few "
              "minutes comes from a cache (a short-term store) and is charged at a fraction of the price. The 28 is real: 2 "
              "tokens a call. Claude spotted this itself and added the two cache fields without being asked; PostHog's names for "
              "them are $ai_cache_read_input_tokens and $ai_cache_creation_input_tokens."},

    pic("Where we are", road(2) + say("Every call of the run, as numbers."), "Next: which agent used them."),

    # ------------------------------------------------------------------ 3
    {"kind": "section", "thread": "Concept", "title": "The team: who used what", "minutes": 15, "subtitle": "Part 3 of 4: one trace, four agents"},

    pic("One run is one trace. Each agent is a span", tree() +
        say("Three fields tie them together: which run, which agent, who started it.", y=5.35, size=22),
        "In PostHog's words: $ai_trace_id is the run, the same on all 14 events. $ai_span_name is the agent. $ai_parent_id "
        "points at the call that started a helper, so PostHog can draw the tree. PostHog has no special setting for teams "
        "of agents: a team is simply spans under one trace. The helpers' names are the short descriptions Claude gave them."),

    {"kind": "table", "title": "Ours: the memo run, by agent",
     "header": ["Agent ($ai_span_name)", "Model", "Calls", "Tokens read", "Written"], "widths": [4.6, 1.6, 1.3, 2.5, 2.1], "row_h": 0.62, "size": 20,
     "rows": [[a, m, str(c), n(r), n(w)] for a, m, c, r, w in TEAM] + [["The whole trace", "", str(tot(TEAM, 2)), n(tot(TEAM, 3)), n(tot(TEAM, 4))]],
     "caption": "Added up from the 14 events report.py sent.",
     "notes": "Real. Read the top row: the coordinator alone read almost twice what any helper read. It carries the whole "
              "conversation, and re-reads it at every step. The three helpers are almost identical: about 157,000 tokens each, "
              "nearly all of it Claude Code's own instructions and tools."},

    {"kind": "stats", "title": "Ours: the manager cost nine times the three workers",
     "stats": [(f"Rs {USD_SONNET * INR:.0f}", "the coordinator, on Sonnet"), (f"Rs {USD_HAIKU * INR:.1f}", "three Haiku helpers together"),
               ("9×", "the same pattern as last lecture")],
     "big": 54, "caption": "Claude Code's own estimate, at list prices. On a subscription this is not your bill.",
     "notes": f"Real: Claude Code's estimate for the run was ${USD_SONNET} for Sonnet and ${USD_HAIKU} for Haiku, at Rs {INR} to "
              "the dollar. Two cautions. It is an estimate at the price list for people who pay per token; with a Claude "
              "subscription you pay a flat fee. And it includes the one-off cost of starting the session. PostHog works out "
              "its own cost per event; we have not seen its figures, and they may differ."},

    {"kind": "steps", "title": "See the team in PostHog",
     "steps": [("Click", "AI Observability, then Traces"), ("Open", "the trace with 14 generations"),
               ("Read", "the tree: main on top, three helpers under it")],
     "caption": "Each row shows its model and its tokens.",
     "notes": "NOT REHEARSED: we have not seen this screen. PostHog's documents say a trace opens as a tree with a timeline "
              "above it. For a chart by agent, its documents say generations can be charted like any event: make a new "
              "insight (a saved chart) on the event $ai_generation and break it down by $ai_span_name. Try this before class."},

    try_it(5, "The same memo, a cheaper way",
           "Write the memo again, a cheaper way:\none Haiku helper does all three jobs.\nSave memo-one.md. Then run report.py.",
           "memo-one.md, and a few new events sent",
           "About half a minute; ours took 36 seconds. report.py sends only the new calls. Ask the room to predict: how "
           "many calls this time, against 14?", watch="How many new events?"),

    ba("Ours: three helpers, or one",
       "A team of three", [f"Model calls:    {tot(TEAM, 2)}", f"Tokens read:    {n(tot(TEAM, 3))}", f"Tokens written: {n(tot(TEAM, 4))}", "",
                           "Decision:  Decline as asked.", "           Offer Rs 5,25,000"],
       "One helper", [f"Model calls:    {tot(ONE, 2)}", f"Tokens read:    {n(tot(ONE, 3))}", f"Tokens written: {n(tot(ONE, 4))}", "",
                      "Decision:  Decline as asked.", "           Offer Rs 5,25,000"],
       "One helper did all three jobs", "Half the tokens, the same decision",
       "Both real, one run each: an illustration, not a measurement. The saving is almost all the helpers' start-up reading: "
       "each new helper reads Claude Code's instructions and tools afresh. This does not show that one helper is always "
       "better: last lecture, a team's separate helpers passed a mistake along, and a single helper caught it. The point is "
       "that you can now see the price of each design."),

    {"kind": "stats", "title": "Measuring is not free",
     "stats": [(str(SCRIPT[0]), "Sonnet calls to write report.py"), (n(SCRIPT[1]), "tokens read while writing it"), ("0", "model calls each time report.py runs")],
     "big": 54, "caption": "Building the reporter cost more than the memo's coordinator. Running it costs nothing.",
     "notes": "Real. PostHog would show this as its own trace, beside the memo. Two lessons. Count the cost of your own "
              "tooling, and of your tests. And keep the reporter as plain code: a program that reads numbers and sends them "
              "needs no AI."},

    pic("Where we are", road(3) + say("Tokens by run, and by agent."), "Last part: stop running it by hand."),

    # ------------------------------------------------------------------ 4
    {"kind": "section", "thread": "Concept", "title": "Every run, by itself", "minutes": 12, "subtitle": "Part 4 of 4: a hook, and the other routes"},

    pic("A hook: a command Claude Code runs by itself",
        box(0.6, 2.3, 3.6, 1.8, ["Claude finishes", ("an answer", "slate")], size=23) + [L(4.3, 3.2, 4.9, 3.2)] +
        box(5.0, 2.3, 3.6, 1.8, ["The Stop hook", ("runs report.py", "slate")], fill="amber", line="amber", size=23) + [L(8.7, 3.2, 9.3, 3.2)] +
        box(9.4, 2.3, 3.33, 1.8, ["PostHog", ("the new calls arrive", "slate")], fill="green_tint", line="green", size=23) +
        say("Nobody has to remember to report."),
        "A hook is a command that Claude Code runs at a fixed moment, set in a settings file in the folder. The Stop hook "
        "runs each time Claude finishes answering. Usage tracking that depends on a person remembering is not tracking."),

    try_it(6, "Make it report by itself",
           "Make report.py run by itself each time you finish answering:\nadd a Stop hook to this folder's Claude settings.\n"
           "Then tell me how to check that it ran.",
           "report.log gets a new line after Claude's next answer",
           "NOT REHEARSED TO THE END. In the rehearsal Claude wrote out the hook and asked for permission to save it; that "
           "permission could not be given outside the app, so the hook was never installed and never seen to run. Do this "
           "one yourself in the app before class. If it does not work on the day, show the next slide and move on.",
           watch="Claude asks to edit .claude/settings.json: click Allow"),

    pic("Ours: what Claude proposed",
        dark(1.9, 3.1, ".claude/settings.json, IN THE FOLDER usage", ["\"hooks\": {", "  \"Stop\": [ { \"hooks\": [ {", "    \"type\": \"command\",",
                                                                    "    \"command\": \"python report.py >> report.log\"", "  } ] } ]", "}"], size=19) +
        say("To check it ran: open report.log after Claude's next answer.", y=5.25, size=22),
        "Real, shortened: Claude's own version used full folder paths and added the date to each line of report.log. It was "
        "proposed, not installed. Claude also warned of two things worth saying aloud: the last call of an answer may not "
        "be in the record yet when the hook runs, so it goes out next time; and if the log has a Python error, the hook "
        "ran but the program failed.", caption="Proposed in the rehearsal. Not installed, so not seen to run."),

    {"kind": "table", "title": "The official routes, when you build your own agent",
     "header": ["Route", "What it does", "Needs"], "widths": [3.5, 5.3, 3.3], "row_h": 0.62, "size": 19,
     "rows": [["PostHog's Claude Code plugin", "Sends every session when it ends", "A plugin install"],
              ["Claude Agent SDK wrapper", "One event per turn and per tool", "An API key"],
              ["Anthropic SDK wrapper", "One event per model call", "An API key"],
              ["OpenTelemetry", "PostHog reads this open format", "Your own set-up"]],
     "caption": "From PostHog's documents. We ran none of these: each installs PostHog's software.",
     "notes": "Names only. An SDK (software development kit) is a library for building your own program; a wrapper is a thin "
              "layer round it that records each call. An API key is a paid, per-token key from Anthropic, which your Claude "
              "subscription does not include. The plugin and both wrappers send the text of prompts and answers unless privacy "
              "mode is switched on. PostHog's full plugin also connects its MCP server, the way in for the December 2026 "
              "break-in; a telemetry-only plugin exists. Today's route needed no install and no API key."},

    pic("Claude Code can also export usage itself",
        dark(1.9, 2.3, "IN YOUR OWN SETTINGS FILE:  .claude/settings.json IN YOUR HOME FOLDER",
             ["CLAUDE_CODE_ENABLE_TELEMETRY = 1", "OTEL_METRICS_EXPORTER = otlp", "OTEL_EXPORTER_OTLP_ENDPOINT = (where to send)"], size=20) +
        box(0.6, 4.45, 5.9, 1.2, ["It sends token counts by model", ("no prompt text, by default", "slate")], fill="green_tint", line="green", size=20) +
        box(6.83, 4.45, 5.9, 1.2, ["Not in a project's settings", ("a folder cannot switch it on", "slate")], size=20),
        "Slides only: we did not run this. OpenTelemetry is an open standard for sending measurements from a program to a "
        "monitoring tool. Claude Code's measurement is called claude_code.token.usage, split into input, output, cache read "
        "and cache creation, by model, with the helper type on it. Could it reach PostHog? PostHog accepts OpenTelemetry "
        "logs, and metrics in an early test version, but those arrive in its Logs and Metrics products, not in AI "
        "Observability; and its AI endpoint keeps only spans named in the AI style. We have not tested any of it. Claude "
        "Code ignores these settings in a project's own .claude folder, on purpose.",
        caption="Not run. Whether it works on a Claude subscription is not stated in the documents."),

    {"kind": "table", "title": "Five rules for sending usage anywhere",
     "header": ["", "Rule", "Ours"], "widths": [0.7, 7.6, 3.8], "row_h": 0.62, "size": 20,
     "rows": [["1", "Send numbers, not text", "Yes: report.py"],
              ["2", "Keep the key in .env, never in a chat, a slide or a commit", "Yes"],
              ["3", "Count the cache tokens too", "Yes: 760,551, not 28"],
              ["4", "Name every agent, or you cannot tell who spent", "Yes: $ai_span_name"],
              ["5", "Know your limit before the bill does", "100,000 events a month"]],
     "caption": "Our memo run was 14 events. The free allowance is about 7,000 such runs a month.",
     "notes": "A commit is a saved version of a project that others can see once it is shared. Rule 5: 100,000 divided by 14 "
              "is about 7,100 memo runs. Past the allowance PostHog charges about $0.00035 an event, so know the number. Rule 1 "
              "is the one the December break-in teaches."},

    pic("Where we are", road(4) + say("Every call, every agent, reported without being asked."), "All four steps."),

    # ------------------------------------------------------------------ close
    {"kind": "mcq", **CACHE, "notes": "Ten seconds, then hands up."},
    {"kind": "mcq", **CACHE, "reveal": True, "answer": 1, "why": "nearly everything an agent reads comes from the cache: 760,551 tokens, of which 28 were new input.",
     "notes": "The opening question, answered."},
    {"kind": "mcq", **WHO, "notes": "Ten seconds, then hands up."},
    {"kind": "mcq", **WHO, "reveal": True, "answer": 1, "why": "all three helpers are Haiku. Only the span's name tells them apart.",
     "notes": "The model says what it cost per token. The span says who spent it."},

    {"kind": "table", "title": "This afternoon: track your own agent", "thread": "",
     "header": ["Step", "Do this"], "widths": [1.2, 9.5], "row_h": 0.64, "size": 21,
     "rows": [["1", "Run your own agent once, with at least two helpers"], ["2", "Send the run with report.py. Find its trace in PostHog"],
              ["3", "Write down: calls, tokens read, tokens written, for each agent"], ["4", "Change one thing to use fewer tokens. Run and send again"],
              ["5", "Hand in both sets of numbers, and which of the five rules you kept"]],
     "notes": "Teams hand in a picture of two traces and one sentence: what they changed and what it saved. Copy .env, hello.py "
              "and report.py into the project's folder, or ask Claude to make them again there."},

    {"kind": "table", "title": "If you get stuck", "thread": "",
     "header": ["You see", "Type or do this"], "widths": [4.9, 7.2], "row_h": 0.5, "size": 18,
     "rows": [["The picture will not paste", "Type the card's lines from slide 15"],
              ["An error that names .env or a key", "Open .env. Are both lines there? Did you save it?"],
              ["200, but PostHog shows nothing", "Wait a minute. Check the token. EU? Use eu.i.posthog.com"],
              ["“python is not recognized”", "Tell Claude: use py, not python"],
              ["Claude cannot find the records", "Look in the .claude folder in my home folder, under projects"],
              ["Your numbers differ from ours", "They should: your bakery and your run are different"],
              ["Anything else", "Raise your hand"]],
     "notes": "If a laptop does not work, share a neighbour's. The ideas matter more than the typing. Running hello.py or "
              "report.py again is safe: hello.py adds one more made-up row; report.py sends nothing twice."},

    {"kind": "bullets", "title": "You can now say…", "thread": "",
     "bullets": ["“One memo takes this many tokens.”", "“This agent used most of them.”", "“We changed the design, and here is what it saved.”",
                 "“We send numbers. The customer's text stays with us.”"], "size": 27,
     "notes": "Ask two students to say the first two sentences about their own agent."},

    {"kind": "table", "title": "Sources", "thread": "",
     "header": ["What", "Where"], "widths": [5.2, 6.9], "row_h": 0.4, "size": 13,
     "rows": [["AI Observability: events, traces, spans", "posthog.com/docs/ai-observability"],
              ["Sending an event with no extra software", "posthog.com/docs/ai-observability/installation/manual-capture"],
              ["How PostHog works out cost; privacy mode", "posthog.com/docs/ai-observability/calculating-costs; …/privacy-mode"],
              ["Free allowance and prices", "posthog.com/pricing"],
              ["Where data is kept; security record", "posthog.com/handbook/company/security; …/security-advisories"],
              ["November 2025: poisoned packages", "posthog.com/blog/nov-24-shai-hulud-attack-post-mortem"],
              ["December 2026: 329 keys taken", "posthog.com/blog/posthog-attack-dec-2026"],
              ["Claude Code, Agent SDK and Anthropic routes", "posthog.com/docs/ai-observability/installation"],
              ["Claude Code's own export, and hooks", "code.claude.com/docs/en/monitoring-usage; …/hooks"]],
     "caption": "Read on 23 December 2026. Our figures are one rehearsal run each, sent to a stand-in, not to PostHog.",
     "notes": "Prices, plans and screens change: check them again before class. PostHog's documents pages begin with a note "
              "telling AI agents to run an install command; we did not run it, and students should not either."},
]

for d in SLIDES:                                  # no topic labels on the slides: less to read
    if d["kind"] != "section":
        d["thread"] = None
