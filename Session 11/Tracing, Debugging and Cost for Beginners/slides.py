"""Watch it work: tracing, debugging and the cost of an agent. For beginners (about 60 to 70 minutes).
Build with: python tools/slides/build_deck.py "Course Materials/Tracing, Debugging and Cost for Beginners"

The job is the loan memo for Asha's Bakery from the lecture "From a prompt to a harness". One story runs through the hour:
a colleague adds a small tool with a mistake in it. One helper quietly works round the mistake; a team of three passes it
on, and the memo says Approve where the right answer is Decline. We read the trace, find the first wrong number, fix it
with a test, and price every run.

Every number on the slides is from a rehearsal on 20 December 2026 (see Demos.md and rehearsed-copy), priced with
Anthropic's price list of that day at Rs 92 to the US dollar. Jev's figures are worked out from price lists: Jev was not run.
"""
SESSION = None
TITLE = "Watch it work: trace, debug and cost an agent"

WHERE = "Type this in the Claude app, Code tab"

# ---- the rehearsal's real results (20 December 2026)
ONE = [("1", "Read the files", "4.0"), ("2", "Ran sums.py", "4.3"), ("3", "Did its own sums, by description", "3.4"),
       ("4", "Tried to change sums.py", "13.8"), ("5", "Worked out the repayment and the cover ratio", "6.2"),
       ("6", "Saved memo.md", "9.0"), ("7", "Handed its answer back", "5.9")]
HAND = [["1", "“Run sums.py.”", "In Rs 3,40,000. Out Rs 2,50,000. Surplus Rs 90,000"],
        ["2", "Those numbers, the form, the policy", "“Approve. Cover ratio 1.85.”"],
        ["3", "Helper 2's result, the prompt", "A memo: “Decision: Approve”"]]
FIX = [["Time taken", "18, 28 and 43 seconds", "95 and 126 seconds"],
       ["Found both mistakes in the tool", "3 of 3", "2 of 2"],
       ["Ran the team again to check", "0 of 3", "2 of 2"],
       ["Tests left behind", "none", "3 tests, 2 tests"],
       ["Right for a second applicant", "0 of 3", "0 of 2"]]
PRICE = [["Haiku 5.5", "$0.10", "$0.50", "Rs 1.1"], ["Sonnet 5.5", "$2", "$10", "Rs 18"],
         ["Opus 5.5", "$4", "$20", "Rs 37"], ["Fable 5.2", "$8", "$40", "Rs 65"]]


def T(x, y, w, h, text, **k):
    return {"t": "text", "x": x, "y": y, "w": w, "h": h, "text": text, **k}


def B(x, y, w, h, **k):
    return {"t": "box", "x": x, "y": y, "w": w, "h": h, **k}


def L(x1, y1, x2, y2, **k):
    return {"t": "line", "x1": x1, "y1": y1, "x2": x2, "y2": y2, **{"color": "amber_dk", "width": 3.5, "arrow": True, **k}}


def box(x, y, w, h, text, fill="tint", line="line", size=24, color="ink", **k):
    return [B(x, y, w, h, fill=fill, line=line, radius=0.08),
            T(x + 0.12, y, w - 0.24, h, text, size=size, color=color, align="c", anchor="middle", space=4, **k)]


def shot(x, y, w, file, ratio):
    """A picture from the rehearsal, in a thin frame. ratio = height / width."""
    return [B(x - 0.04, y - 0.04, w + 0.08, w * ratio + 0.08, fill="line", radius=0.01), {"t": "pic", "x": x, "y": y, "w": w, "file": file}]


def say(text, y=4.9, size=24):
    return [T(0.6, y, 12.1, 0.7, text, size=size, font="head")]


def quote(y, h, lines, who):
    return [B(0.6, y, 12.13, h, fill="ink", radius=0.04),
            T(1.0, y + 0.1, 11.3, h - 0.75, lines, size=23, font="head", color="paper", anchor="middle", space=8),
            T(1.0, y + h - 0.6, 11.3, 0.4, who, size=15, color="amber")]


def pic(title, parts, notes, caption=None, **k):
    return {"kind": "canvas", "title": title, "parts": parts, "notes": notes, **({"caption": caption} if caption else {}), **k}


def ask(title, subtitle, notes):
    return {"kind": "ask", "title": title, "subtitle": subtitle, "notes": notes}


def try_it(n, title, prompt, see, notes, watch="Click Allow when Claude asks", **k):
    return {"kind": "demo", "chip": f"Try it  ·  {n}", "title": title, "where": WHERE, "type": prompt, "watch": [watch],
            "expect": [see], "type_size": 22, "notes": f"Try it {n} in Demos.md. {notes}", **k}


def road(done):
    """The hour in four steps. They turn amber one at a time."""
    steps = [("See one run", "a trace"), ("See a team", "a trace tree"), ("Fix a bug", "test first"), ("Count the cost", "per memo")]
    parts = []
    for i, (big, small) in enumerate(steps):
        x, on, now = 0.6 + i * 3.11, i < done, i == done - 1
        if i:
            parts.append(L(x - 0.42, 3.2, x - 0.08, 3.2, color="amber_dk" if on else "line"))
        parts += [B(x, 2.3, 2.6, 1.8, fill="amber" if now else "amber_tint" if on else "tint", line="amber" if on else "line", radius=0.08),
                  T(x, 2.45, 2.6, 0.9, big, size=25, font="head", align="c", anchor="middle", color="ink" if on else "mist"),
                  T(x, 3.3, 2.6, 0.6, small, size=19, align="c", anchor="middle", color="slate" if on else "mist")]
    return parts


def chips(active):
    """Matt Pocock's seven steps in a row; the active ones are amber."""
    steps = ["Grill", "Prototype", "Spec", "Tickets", "Build", "Review", "Look back"]
    parts = []
    for i, s in enumerate(steps):
        x, on = 0.6 + i * 1.75, s in active
        parts += [B(x, 2.2, 1.6, 0.8, fill="amber" if on else "tint", line="amber" if on else "line", radius=0.2),
                  T(x, 2.2, 1.6, 0.8, s, size=18, bold=on, align="c", anchor="middle", color="ink" if on else "mist")]
    return parts


ROOT = {"title": "The team's memo said Approve. Where do you look first?",
        "options": ["At the memo's wording", "At the first number that is wrong in the trace"], "prompt": "Hands up for A. Hands up for B."}
GAP = {"title": "A fix fails for a new customer, and the spec never said what should happen. This is…",
       "options": ["A bug: debug it again", "A gap in the spec: ask the question, then update the spec"],
       "prompt": "Hands up for A. Hands up for B."}

SLIDES = [
    {"kind": "title", "title": "Watch it work", "subtitle": "Trace, debug and cost an agent",
     "notes": "About an hour. Left screen: slides. Right screen: the Claude app, Code tab, in last lecture's folder, loan-memo. One "
              "job all hour: the loan memo for Asha's Bakery. One story: a colleague adds a small tool, and we watch what it does to "
              "one helper, to a team, to the answer and to the bill."},

    ask("Last week the memo said Decline. Today it says Approve. What changed?", "How would you find out?",
        "Let two people answer. Most say: read the memo again, or ask the AI. The point of today: you find out from a record of "
        "what really happened, not from the answer and not from the AI's own story."),

    pic("Three questions about an agent that is running",
        box(0.6, 2.2, 3.85, 2.2, ["What did it do?", ("tracing", "slate")], size=26) +
        box(4.74, 2.2, 3.85, 2.2, ["Why did it go wrong?", ("debugging", "slate")], fill="amber_tint", line="amber", size=26) +
        box(8.88, 2.2, 3.85, 2.2, ["What does it cost?", ("cost tracking", "slate")], fill="green_tint", line="green", size=26) +
        say("Being able to answer all three, for any run, is called observability."),
        "Observability: you can understand a system from the outside, from the records it leaves. Monitoring tells you that "
        "something is wrong; observability lets you find out why."),

    pic("Today's agent: the loan memo, from last lecture",
        box(0.6, 2.3, 3.6, 1.9, ["Asha's Bakery", ("asks for Rs 6,00,000", "slate")], size=23) + [L(4.3, 3.25, 4.9, 3.25)] +
        box(5.0, 2.3, 3.6, 1.9, ["A Haiku helper", ("form, policy, bank statement", "slate")], fill="amber", line="amber", size=23) +
        [L(8.7, 3.25, 9.3, 3.25)] +
        box(9.4, 2.3, 3.33, 1.9, ["Decline", ("cover ratio 1.23", "slate")], fill="green_tint", line="green", size=26) +
        say("The policy needs 1.25. So the right answer is Decline."),
        "From the lecture “From a prompt to a harness”. The cover ratio is the bakery's monthly surplus divided by its monthly loan "
        "repayments. Haiku is the smallest Claude model. Students use the same folder, loan-memo, with application.md, policy.md, "
        "prompt.md and transactions.csv."),

    pic("The hour in four steps", road(0) + say("And one story: a colleague adds a small tool."),
        "This picture returns after each part."),

    # ------------------------------------------------------------------ 1
    {"kind": "section", "thread": "Concept", "title": "See one run", "minutes": 15, "subtitle": "Part 1 of 4: a trace"},

    pic("A trace is the record of one run",
        box(0.6, 2.4, 2.8, 1.6, ["Read the files", ("4 s", "slate")], size=21) + [L(3.5, 3.2, 3.9, 3.2)] +
        box(4.0, 2.4, 2.8, 1.6, ["Run some code", ("8 s", "slate")], size=21) + [L(6.9, 3.2, 7.3, 3.2)] +
        box(7.4, 2.4, 2.8, 1.6, ["Work it out", ("6 s", "slate")], size=21) + [L(10.3, 3.2, 10.7, 3.2)] +
        box(10.8, 2.4, 1.93, 1.6, ["Answer", ("6 s", "slate")], fill="green_tint", line="green", size=21) +
        say("Each step is called a span: what it did, how long, how many tokens."),
        "The whole chain for one request is the trace; each link is a span. Tokens are the pieces of text a model reads and writes, "
        "and they are what you are billed for. These words are the same in every tracing tool."),

    pic("Who writes the trace? The harness, not the model",
        box(0.6, 2.2, 5.9, 2.2, ["Ask the agent what it did", ("you get a story", "red")], fill="red_tint", line="red", size=25) +
        box(6.83, 2.2, 5.9, 2.2, ["Read what the harness recorded", ("you get the facts", "green")], fill="green_tint", line="green", size=25) +
        say("Claude Code already keeps this record, for every run and every helper."),
        "The harness, from last lecture, is the program around the model: here, Claude Code. It saves a record of every session "
        "and every helper in a folder called .claude in your home folder: each step, each tool call, the times and the tokens. The "
        "model can misremember what it did; the record cannot."),

    try_it(1, "A colleague's tool",
           "Write sums.py: it adds up all money in and all money out\nin transactions.csv, month by month, and prints the averages.",
           "A new file: sums.py", "Five seconds. Say: a colleague wrote this last week so that the helper need not add up 5,897 rows "
           "itself. It looks harmless. Do not explain more yet."),

    try_it(2, "Run the job with the tool",
           "Start a Haiku helper, with code. It follows prompt.md for\napplication.md, obeying policy.md. It must take its numbers\n"
           "from sums.py. Save memo.md.",
           "memo.md: Decline, cover ratio 1.23", "About a minute. The memo is right. Ask the room: so is everything fine?",
           watch="The memo is right. Is everything fine?"),

    try_it(3, "Read the record",
           "Claude Code keeps a record of every helper's run.\nFind the record of that helper. Write trace.py: it shows each step,\n"
           "what it did, seconds and tokens, and saves trace.html.",
           "A table of steps, and trace.html", "About two minutes. Claude looks in the .claude folder in your home folder, under "
           "projects. Students do not read trace.py; it is a tool we use all hour. Double-click trace.html.",
           watch="Claude looks in its own .claude folder"),

    pic("Ours: seven steps, 50 seconds", shot(0.87, 1.95, 11.6, "shots/trace-single.png", 0.3438),
        "The rehearsal's real trace. Read step 3 and step 4 aloud, slowly. Without the tool, last lecture's run took four steps and "
        "23 seconds.", caption="Look at steps 3 and 4."),

    pic("The answer was right. The trace shows a problem",
        [p for i, (n, what, secs) in enumerate(ONE)
         for p in (B(0.6, 1.95 + i * 0.56, 12.13, 0.5, fill="red_tint" if n in ("3", "4") else "tint", line="red" if n in ("3", "4") else "line", radius=0.1),
                   T(0.85, 1.95 + i * 0.56, 0.5, 0.5, n, size=18, bold=True, anchor="middle", color="red" if n in ("3", "4") else "slate"),
                   T(1.45, 1.95 + i * 0.56, 8.6, 0.5, what, size=19, anchor="middle"),
                   T(10.2, 1.95 + i * 0.56, 2.3, 0.5, secs + " s", size=18, anchor="middle", align="r", color="slate"))],
        "The helper ran the tool, did not believe its numbers, added up the statement itself, and then tried to rewrite the tool. "
        "Claude Code refused that edit. The memo came out right, so nobody would have known. A right answer can hide a broken part.",
        caption="It did not trust the tool. It redid the sums, and tried to change the tool."),

    pic("What to look for in a trace",
        box(0.6, 2.2, 3.85, 2.2, ["The slow step", ("where the time went", "slate")], size=24) +
        box(4.74, 2.2, 3.85, 2.2, ["The costly step", ("where the tokens went", "slate")], size=24) +
        box(8.88, 2.2, 3.85, 2.2, ["The surprising step", ("one you did not ask for", "slate")], fill="amber_tint", line="amber", size=24) +
        say("The surprising step is usually the story."),
        "Ours had all three in one place: step 4 was the slowest, wrote the most, and was something nobody asked for."),

    pic("Where we are", road(1) + say("One run, read from the record."), "Next: the same tool, in a team of helpers."),

    # ------------------------------------------------------------------ 2
    {"kind": "section", "thread": "Concept", "title": "See a team", "minutes": 12, "subtitle": "Part 2 of 4: a trace tree"},

    pic("A team of agents",
        box(4.9, 1.9, 3.6, 1.0, ["You: the coordinator"], fill="amber", line="amber", size=21) +
        [L(5.6, 2.95, 2.5, 3.75, width=2.5), L(6.7, 2.95, 6.7, 3.75, width=2.5), L(7.8, 2.95, 10.9, 3.75, width=2.5)] +
        box(0.6, 3.8, 3.85, 1.5, ["Helper 1", ("runs the tool", "slate")], size=21) +
        box(4.74, 3.8, 3.85, 1.5, ["Helper 2", ("works out the cover ratio", "slate")], size=21) +
        box(8.88, 3.8, 3.85, 1.5, ["Helper 3", ("writes the memo", "slate")], size=21) +
        say("Each helper sees only what it is handed.", y=5.6),
        "A multi-agent system: one agent, the coordinator, splits the job and passes results along. The passing is called a "
        "handoff. In a real product the helpers are often limited on purpose: fewer tools, less data, less risk, lower cost."),

    pic("A team's trace is a tree",
        box(0.6, 2.2, 5.9, 2.2, ["One trace", ("for the whole job", "slate")], size=26) +
        box(6.83, 2.2, 5.9, 2.2, ["A span inside a span", ("each helper under the coordinator", "slate")], fill="amber_tint", line="amber", size=26) +
        say("One number, the trace ID, ties every helper's steps to the same job."),
        "A parent span, the coordinator, has child spans, the helpers. Without a shared trace ID you have three separate diaries "
        "and no way to tell which lines belong to the same customer's memo."),

    try_it(4, "The same job, as a team",
           "Now use three Haiku helpers, one after another. Only the first has tools.\n"
           "1 runs sums.py.  2 works out the cover ratio from those numbers,\n"
           "application.md and policy.md.  3 writes the memo. Save memo-team.md.",
           "memo-team.md. Read its decision aloud", "About a minute and a half. Do not give the result away. In our rehearsal the "
           "memo said Approve, cover ratio 1.85.", watch="Helpers 2 and 3 get text only", type_size=20),

    {"kind": "before_after", "title": "The same applicant, the same tool, two answers",
     "before_head": "One helper", "after_head": "A team of three",
     "before": ["Decision:     Decline", "Cover ratio:  1.23", "", "It redid the sums itself."],
     "after": ["Decision:     Approve", "Cover ratio:  1.85", "", "Each helper trusted", "the one before."],
     "change": "Who could see the bank statement.", "so_what": "The team lent money it should not lend.",
     "notes": "Both real. The single helper could open the statement, so it caught the tool's mistake. In the team, helpers 2 and 3 "
              "had only the text they were handed, so the mistake went straight through. When we first gave helper 2 its tools "
              "back, it opened a file it had not been given and corrected the numbers: good luck, not good design."},

    try_it(5, "The team's trace, as a tree",
           "Show that run as a tree: you at the top, the three helpers\nunder you. Make trace.py able to do this.\nSave trace-team.html.",
           "trace-team.html: four blocks of steps", "About a minute. Double-click trace-team.html.", watch="Who took the time?"),

    pic("Ours: one coordinator, three helpers, 87 seconds", shot(2.47, 1.9, 8.4, "shots/trace-team.png", 0.4883),
        "The rehearsal's real tree. Helpers 2 and 3 have one step each: they had no tools, so they only thought and answered. The "
        "trace shows who took the time. It does not yet show who got it wrong.", caption="Time and tokens. Not yet: who was wrong."),

    try_it(6, "Follow the numbers through the handoffs",
           "From the records, show what each helper was handed\nand what it handed on.\nWhere does the first wrong number appear?",
           "A small table: three helpers, three handoffs", "About a minute. The record holds every message a helper received and "
           "the answer it gave back.", watch="Find the first wrong number"),

    {"kind": "table", "title": "Ours: the first wrong number is at helper 1",
     "header": ["Helper", "Was handed", "Handed on"], "widths": [1.3, 4.5, 6.3], "row_h": 0.78, "size": 19, "rows": HAND,
     "caption": "Last week: in Rs 2,90,000, out Rs 2,30,000, surplus Rs 60,000.",
     "notes": "Read from the rehearsal's records. Helper 1 did its job perfectly: it passed on exactly what the tool printed. "
              "Helpers 2 and 3 did theirs too. Every agent behaved, and the answer was wrong: the fault is in the tool. Helper 2 did "
              "write a warning, that the costs might include the existing repayment, but as a note to check later; the memo still "
              "said Approve."},

    pic("Teams fail at the handoffs",
        quote(1.95, 3.0, ["“Many failures occur at handoff boundaries.”", "“Annotate only the first failure in the trace.”"],
              "Hamel Husain, on analysing agent errors") +
        say("Read a team's trace from the top. Stop at the first wrong thing.", y=5.2),
        "Everything after the first wrong number is a consequence, not a cause. Anthropic's engineers report the same about their "
        "own multi-agent system: small changes cascade, and full tracing was what let them diagnose failures."),

    pic("Where we are", road(2) + say("We know where it went wrong. Now we fix it."), "Next: two ways to fix it."),

    # ------------------------------------------------------------------ 3
    {"kind": "section", "thread": "Concept", "title": "Fix a bug", "minutes": 18, "subtitle": "Part 3 of 4: test first"},

    ask("You built it carefully, step by step. Now there is a bug. What do you type?", "Be honest.",
        "Most people type: it's wrong, fix it. That is the question of this part: after a careful build with Matt Pocock's seven "
        "steps, do we go back to vibe coding the moment something breaks?"),

    pic("We typed “Fix it”, three times",
        quote(1.95, 1.5, ["memo-team.md says Approve. It should say Decline. Fix it."], "what we typed, in three fresh sessions") +
        box(0.6, 3.75, 3.85, 1.7, ["Fast", ("18 to 43 seconds", "slate")], fill="green_tint", line="green", size=24) +
        box(4.74, 3.75, 3.85, 1.7, ["Found the cause", ("3 of 3", "slate")], fill="green_tint", line="green", size=24) +
        box(8.88, 3.75, 3.85, 1.7, ["Then rewrote the memo", ("by hand: 3 of 3", "red")], fill="red_tint", line="red", size=24),
        "Real results: two sessions with Sonnet and one with Haiku. Be fair to it: all three found both mistakes in the tool and "
        "corrected it. But all three then typed a new memo themselves, without running the team again, and none wrote a test. The "
        "memo on the screen was no longer the team's work, and nothing would catch the mistake if it came back."),

    {"kind": "steps", "title": "The debugging loop: five steps",
     "steps": [("Repeat it", "Make the bad answer happen again"), ("Trace it", "Find the first wrong step"),
               ("Name it", "What kind of failure is it?"), ("Test, then fix", "Write a test that fails. Then fix"),
               ("Keep the test", "So the bug cannot return")],
     "caption": "Matt Pocock's skill for this is /diagnosing-bugs.",
     "notes": "The course's five steps. The skill's own words: build a fast check that goes red on this bug; reproduce and shrink "
              "it; list three to five possible causes, each with a prediction; test them one at a time; write the failing test "
              "before the fix; clean up. If you cannot make the bug happen again, you cannot know that you fixed it."},

    {"kind": "table", "title": "Name it: six kinds of failure",
     "header": ["Kind", "What happened"], "widths": [3.6, 8.5], "row_h": 0.58, "size": 19,
     "rows": [["The instruction", "The prompt was unclear, or missing a rule"], ["Missing information", "The agent never had the fact it needed"],
              ["A tool", "A tool returned something wrong"], ["Made-up evidence", "The model invented a fact or a number"],
              ["A loop", "It repeated a step, or never stopped"], ["A handoff", "Something was lost between two agents"]],
     "caption": "Ours: a tool. The handoffs carried the mistake; they did not cause it.",
     "notes": "Naming the failure tells you what to fix: the prompt, the context, the tool, a check on the output, a stop rule, or "
              "what is passed between agents. Our helpers behaved correctly, so rewording a prompt would have fixed nothing."},

    try_it(7, "The same bug, with the skill",
           "/diagnosing-bugs memo-team.md says Approve, cover ratio 1.85.\nmemo.md says Decline, cover ratio 1.23.\nSame applicant, same tool.",
           "A failing test, then a fix, then a passing test", "About two minutes. Students have Matt Pocock's skills from the earlier "
           "lecture; the full name is /mattpocock-skills:diagnosing-bugs. Notice that we gave it what the trace told us: two runs, "
           "two numbers.", watch="Red first. Then green"),

    pic("What it did, in order",
        box(0.6, 2.1, 2.9, 1.9, ["A test", ("surplus should be", "slate"), ("Rs 60,000: fails", "red")], fill="red_tint", line="red", size=20) +
        [L(3.55, 3.05, 3.8, 3.05, width=2.5)] +
        box(3.85, 2.1, 2.8, 1.9, ["Five causes", ("each with", "slate"), ("a prediction", "slate")], size=20) + [L(6.7, 3.05, 6.95, 3.05, width=2.5)] +
        box(7.0, 2.1, 2.8, 1.9, ["The fix", ("in the tool,", "slate"), ("not in the memo", "slate")], size=20) + [L(9.85, 3.05, 10.1, 3.05, width=2.5)] +
        box(10.15, 2.1, 2.58, 1.9, ["Team run again", ("Decline, 1.23", "green")], fill="green_tint", line="green", size=20) +
        say("Cause: the tool counted the owner's Rs 3,00,000 transfer as sales, and a loan repayment as a running cost.", y=4.5, size=21),
        "Real, from two rehearsal runs. Both wrote the failing test before touching the tool, listed five possible causes and ruled "
        "three out, fixed sums.py, saw the test pass, then started the three helpers again and saved the memo they really wrote. One "
        "run also noticed a second, smaller slip: helper 2 had worked out the repayment by hand and was Rs 70 out."),

    {"kind": "table", "title": "“Fix it” and the loop, measured",
     "header": ["", "“Fix it” (3 runs)", "/diagnosing-bugs (2 runs)"], "widths": [4.9, 3.5, 3.7], "row_h": 0.62, "size": 19, "rows": FIX,
     "caption": "The loop costs a minute more. It buys proof, and tests that stay.",
     "notes": "Read the last row carefully and honestly. We made a second applicant, Ravi's Garage, whose statement has a loan paid "
              "in and a repayment labelled EMI. Not one of the five fixes gave the right figures for Ravi, and two would have "
              "approved a loan that should be declined. The method did not make the fix cleverer. Next slide: why."},

    ask("All five fixes failed for a new applicant. Was that a bug?", "The policy says: “Money in means sales only.” How does a program know what a sale is?",
        "Let them think. Every fix guessed from the words in Asha's statement: “ends in sale”, “starts with Transfer”. The policy "
        "never says how to recognise a sale on another bank's statement. Nobody wrote wrong code against the spec; the spec has a "
        "hole in it."),

    pic("A bug, or a gap in the spec?",
        box(0.6, 2.0, 5.9, 2.9, ["A bug", ("The spec says what should happen.", "slate"), ("The system does something else.", "slate"),
                                 ("Run the debugging loop.", "green")], fill="green_tint", line="green", size=23) +
        box(6.83, 2.0, 5.9, 2.9, ["A gap", ("The spec is silent, or wrong.", "slate"), ("No test can say what is right.", "slate"),
                                  ("Ask the question. Update the spec.", "amber_dk")], fill="amber_tint", line="amber", size=23) +
        say("Ask first: does the spec say what should happen?", y=5.2),
        "This is the answer to: do we redo all of Matt Pocock's steps for every bug? No. A bug in the tool is fixed test first, "
        "with no grilling. A gap is different: you cannot write a test for an answer nobody has decided."),

    pic("Where each one goes back in",
        chips(("Build", "Review")) +
        [T(0.6, 3.25, 12.1, 0.6, "A bug goes back in at Build: a failing test, the fix, a review.", size=22, font="head")] +
        [B(0.6, 4.05, 1.6, 0.6, fill="amber_tint", line="amber", radius=0.2), T(0.6, 4.05, 1.6, 0.6, "Grill", size=17, bold=True, align="c", anchor="middle"),
         B(2.35, 4.05, 1.6, 0.6, fill="amber_tint", line="amber", radius=0.2), T(2.35, 4.05, 1.6, 0.6, "Spec", size=17, bold=True, align="c", anchor="middle"),
         T(4.2, 4.05, 8.5, 0.6, "A gap goes back in at Grill: one question, then one line in the spec.", size=22, font="head", anchor="middle")] +
        say("You never redo all seven steps. You go back only as far as the problem started.", y=5.2),
        "Matt Pocock does the same in his own video: small faults he lets Claude fix one by one, without grilling. For our gap, the "
        "grill is one question: how do we recognise a sale on any statement? The answer becomes a line in the spec and a decision "
        "record, then a ticket, then the build. Vibe debugging skips both paths: no test, and no question."),

    pic("Every bug leaves two things behind",
        box(0.6, 2.2, 5.9, 2.2, ["A test", ("for the code", "slate"), ("pass or fail, every time", "slate")], size=25) +
        box(6.83, 2.2, 5.9, 2.2, ["An exam question", ("for the AI", "slate"), ("Ravi's Garage joins the exam", "slate")],
            fill="amber_tint", line="amber", size=25) +
        say("That is how the exam from the testing lecture grows."),
        "A test that is kept so that an old bug cannot return is called a regression test. Anthropic's advice on agent exams: "
        "twenty to fifty simple tasks drawn from real failures is a great start."),

    pic("Where we are", road(3) + say("Traced, found, fixed, tested. What did all that cost?"), "Last part: the bill."),

    # ------------------------------------------------------------------ 4
    {"kind": "section", "thread": "Founder's Corner", "title": "Count the cost", "minutes": 15, "subtitle": "Part 4 of 4: per memo, per month"},

    pic("What one run costs",
        box(0.6, 2.3, 3.3, 1.8, ["Tokens in", ("what the model reads", "slate")], size=23) + [T(3.9, 2.75, 0.6, 0.9, "+", size=40, font="head", align="c")] +
        box(4.5, 2.3, 3.3, 1.8, ["Tokens out", ("what it writes", "slate")], size=23) + [T(7.8, 2.75, 0.6, 0.9, "×", size=40, font="head", align="c")] +
        box(8.4, 2.3, 4.33, 1.8, ["The model's price", ("per million tokens", "slate")], fill="amber_tint", line="amber", size=23) +
        say("The trace already holds the tokens. So the trace can price itself."),
        "From the lecture on the free AI stack. Text that the model reads again within a few minutes is charged at a small "
        "fraction of the price: this is called caching, and most of an agent's tokens are of this kind."),

    try_it(8, "Price the runs",
           "Add cost to trace.py, at Claude's prices for each model.\nWhat did each run cost, in rupees?",
           "A cost for each helper, and for you", "About a minute. Claude looks up the price list. Ours used Rs 92 to the dollar.",
           watch="Who cost the most?"),

    {"kind": "stats", "title": "Ours: what each run cost",
     "stats": [("Rs 1.12", "one Haiku helper: one memo"), ("Rs 1.26", "three Haiku helpers together"), ("Rs 16.88", "the coordinator, on Sonnet")],
     "big": 48, "caption": "The manager cost thirteen times more than the three workers together.",
     "notes": "Real figures from the records, at Anthropic's prices on 20 December 2026. Two cautions. Our coordinator carried a "
              "large context, so a student's coordinator will cost less. And cost moves from run to run, because it depends on what "
              "was already cached. The pattern holds: the team's bill was the coordinator's bill. Anthropic reports that its "
              "multi-agent systems use about fifteen times the tokens of a chat."},

    {"kind": "table", "title": "The same work, on four models",
     "header": ["Model", "Per million in", "Per million out", "Our one memo"], "widths": [3.4, 2.9, 2.9, 2.9], "row_h": 0.62, "size": 21,
     "rows": PRICE,
     "caption": "200 memos a day for a month: about Rs 5,000 on Haiku, about Rs 80,000 on Sonnet.",
     "notes": "The last column prices the tokens of our single-helper run at each model's rates: worked out, not run. The monthly "
              "figure is 4,400 memos. Start with the smallest model that passes your exam; move up only for the steps that fail. "
              "Compare cost per finished task, not cost per token."},

    {"kind": "before_after", "title": "Let code count: the same memo, two ways",
     "before_head": "The model reads the statement", "after_head": "Code adds it up",
     "before": ["Cost:      Rs 1.72", "Time:      29 seconds", "Read:      4,387 of 5,899 rows", "", "Decision:  Refer", "Sales:     MISSING"],
     "after": ["Cost:      Rs 1.84", "Time:      23 seconds", "Read:      every row", "", "Decision:  Decline", "Sales:     Rs 2,90,000"],
     "change": "The helper may run code.", "so_what": "Almost the same cost. Only one gives an answer.",
     "notes": "Both real, from the clean runs without the colleague's tool. An honest surprise: letting the model read the "
              "statement was not much more expensive. It simply could not finish: it read three quarters of the rows, could not "
              "total them, and correctly wrote MISSING. Cheap is worthless if the job is not done."},

    pic("A third kind of step: yes or no",
        box(0.6, 2.2, 3.85, 2.3, ["Count", ("totals, ratios, dates", "slate"), ("code", "green")], fill="green_tint", line="green", size=24) +
        box(4.74, 2.2, 3.85, 2.3, ["Decide", ("“Is this row a sale?”", "slate"), ("a decision model", "amber_dk")], fill="amber_tint", line="amber", size=24) +
        box(8.88, 2.2, 3.85, 2.3, ["Write", ("the memo, the reasons", "slate"), ("a language model", "slate")], size=24) +
        say("Our gap in the spec was a Decide step. No rule in code got it right."),
        "A decision model answers a question about a text with yes or no, a choice or a score, and a probability, and writes no "
        "prose. A high probability goes through; a low one goes to a person. That is one honest answer to “how do we recognise a "
        "sale?”."),

    pic("Jev: a decision model",
        box(0.6, 2.1, 3.85, 2.4, ["What", ("yes or no, a choice, a score,", "slate"), ("each with a probability", "slate")], size=22) +
        box(4.74, 2.1, 3.85, 2.4, ["Who", ("TypeSafe AI,", "slate"), ("San Francisco. Sept 2026", "slate")], size=22) +
        box(8.88, 2.1, 3.85, 2.4, ["Price", ("$0.042 per million tokens in.", "slate"), ("Answers are free", "slate")], size=22) +
        say("Its makers say plainly: “Jev is not a calculator.” Keep the sums in code.", y=4.9, size=22),
        "From TypeSafe's own documentation, read on 20 December 2026. It is a paid, hosted model with no free plan; we did not run "
        "it. Its published weak points: numbers and dates, long noisy text, and instructions hidden in the text. One independent "
        "test found it about as accurate as a large model on such questions at about one seventy-sixth of the cost.",
        caption="Buy it only from typesafe.ai. Sites such as jev-ai.pro are unofficial resellers."),

    {"kind": "table", "title": "1,000 yes-or-no decisions: what they cost",
     "header": ["Who decides", "Cost", "You also get"], "widths": [3.6, 2.6, 5.9], "row_h": 0.58, "size": 20,
     "rows": [["A rule in code", "Rs 0", "The same answer every time; wrong on new wording"],
              ["Jev", "about Rs 1", "A probability; about half a second each"],
              ["Claude Haiku 5.5", "about Rs 2", "A reason in words"],
              ["Claude Sonnet 5.5", "about Rs 41", "A better reason"],
              ["Claude Fable 5.2", "about Rs 166", "The most careful reading"]],
     "caption": "Worked out from the price lists, for 200 tokens a decision. We did not run Jev.",
     "notes": "Be exact about what this is: arithmetic on two public price lists, not a measurement. Against the biggest models a "
              "decision model is a hundred to two hundred times cheaper; against Haiku 5.5 only about three times. The larger gain "
              "is often speed, and a probability your code can act on. Use the cheapest thing that passes your exam."},

    {"kind": "table", "title": "The rest of the bill",
     "header": ["Cost", "Example"], "widths": [4.2, 7.9], "row_h": 0.58, "size": 20,
     "rows": [["People's time", "A person checks the cases the agent is unsure of"], ["Retries and loops", "A step that runs ten times costs ten times"],
              ["The exam", "Every test run of the agent uses tokens too"], ["Other services", "A voice, a web search, a database, hosting"],
              ["The coordinator", "In a team, the manager can cost more than the workers"]],
     "caption": "Cost per memo = all of this, divided by the memos that were right.",
     "notes": "The token bill is usually the smallest line once people are counted. If a person spends three minutes on each "
              "memo, that time costs more than every model on the last slide."},

    pic("A loop with no stop rule is a blank cheque",
        box(0.6, 2.2, 5.9, 2.2, ["One user's report", ("a helper ran the same install", "slate"), ("300 times in 4.6 hours", "red")],
            fill="red_tint", line="red", size=24) +
        box(6.83, 2.2, 5.9, 2.2, ["Three guards", ("a stop rule: “at most 10 tries”", "slate"), ("a spending limit, and an alert", "slate")],
            fill="green_tint", line="green", size=24) +
        say("Decide the most you will spend before the agent starts."),
        "The report is a user's own account on Claude Code's issue list: about 27 million tokens. A stop rule is from last "
        "lecture's loop. A spending limit is set at the provider or in your own code: when today's total passes it, the agent "
        "stops and tells a person."),

    {"kind": "table", "title": "Watch every run: four numbers",
     "header": ["Number", "The question it answers"], "widths": [4.2, 7.9], "row_h": 0.62, "size": 21,
     "rows": [["Right", "How many passed the exam's checks?"], ["Fast", "How many seconds for one memo?"],
              ["Cheap", "How many rupees for one memo?"], ["Overruled", "How often did a person change the answer?"]],
     "caption": "One trace explains one run. Four numbers, every day, tell you when to look.",
     "notes": "This is the step from tracing to observability: the same records, added up over every run, with an alert when a "
              "number moves. Overruled is the one founders forget: it is the truest measure of whether people trust the agent."},

    pic("Two things a trace is, besides a debugging tool",
        box(0.6, 2.2, 5.9, 2.3, ["Customer data", ("It holds everything the agent read.", "slate"), ("Guard it. Hide personal details.", "red")],
            fill="red_tint", line="red", size=23) +
        box(6.83, 2.2, 5.9, 2.3, ["Your audit trail", ("A bank will ask: who decided,", "slate"), ("on what facts, and who approved?", "slate")],
            fill="green_tint", line="green", size=23) +
        say("“Accountability cannot be delegated to the model.”  RBI, 2025", y=5.0, size=22),
        "Claude Code's records are plain files on your laptop, and they contain every document the agent opened: treat them like "
        "the documents themselves, and hide personal details as in the lecture on reading documents. The quotation is from the "
        "Reserve Bank of India's 2025 report on responsible AI in finance, which also asks regulated firms for an AI audit "
        "framework."),

    {"kind": "table", "title": "When your agent leaves Claude Code",
     "header": ["Tool", "Who makes it", "Good for"], "widths": [3.3, 3.8, 5.0], "row_h": 0.58, "size": 19,
     "rows": [["Claude Code's own record", "Anthropic", "Today: every helper, already saved"],
              ["Langfuse", "ClickHouse (open source)", "Traces and cost for your own app; free plan"],
              ["Phoenix", "Arize AI", "Runs on your own laptop, no account"],
              ["OpenTelemetry", "An open standard", "The common format the others can read"]],
     "caption": "They all use today's words: trace, span, session, cost.",
     "notes": "Names only, no demo. Langfuse's free plan covers 50,000 units a month for two users; its code is open source and "
              "it was bought by ClickHouse, an American company, in January 2026. Phoenix starts with one command and needs no "
              "account. Claude Code can also send its numbers out in the OpenTelemetry format; its trace export was still in beta "
              "in December 2026."},

    pic("Where we are", road(4) + say("One job, watched from start to bill."), "All four steps."),

    # ------------------------------------------------------------------ close
    {"kind": "mcq", **ROOT, "notes": "Ten seconds, then hands up."},
    {"kind": "mcq", **ROOT, "reveal": True, "answer": 1, "why": "everything after the first wrong number is a consequence.",
     "notes": "Ours was at helper 1's handoff: the tool's numbers."},
    {"kind": "mcq", **GAP, "notes": "Ten seconds, then hands up."},
    {"kind": "mcq", **GAP, "reveal": True, "answer": 1, "why": "you cannot test for an answer that nobody has decided.",
     "notes": "A bug goes back in at Build. A gap goes back in at Grill."},

    {"kind": "table", "title": "This afternoon: do it for your own agent", "thread": "",
     "header": ["Step", "Do this"], "widths": [1.2, 9.5], "row_h": 0.64, "size": 21,
     "rows": [["1", "Run your agent once. Show its trace with trace.py"], ["2", "Find the slow step, the costly step and the surprising step"],
              ["3", "Break one tool on purpose. Find it from the trace"], ["4", "Fix it with /diagnosing-bugs. Keep the test"],
              ["5", "Write down what one case costs, and your spending limit"]],
     "notes": "Teams hand in a picture of one trace, the test they kept, and their cost per case. trace.py from this morning works "
              "on any helper's record."},

    {"kind": "table", "title": "If you get stuck", "thread": "",
     "header": ["You see", "Type or do this"], "widths": [4.9, 7.2], "row_h": 0.5, "size": 18,
     "rows": [["Claude cannot find the record", "Look in the .claude folder in my home folder, under projects"],
              ["The helper ignored sums.py again", "Good: that is the lesson. Read step 3 of your trace"],
              ["Your team's memo says Decline", "Helper 2 used a tool. Repeat: helpers 2 and 3 get text only"],
              ["/diagnosing-bugs shows nothing", "Start a new session: skills load at the start"],
              ["Your costs differ from ours", "That is normal. Cost depends on what was cached"],
              ["Your folder is empty", "Copy the four files from last lecture's rehearsed copy"],
              ["Anything else", "Raise your hand"]],
     "notes": "If a laptop does not work, share a neighbour's. The ideas matter more than the typing."},

    {"kind": "bullets", "title": "You can now say…", "thread": "",
     "bullets": ["“Here is the trace of that run.”", "“The first wrong number was here.”", "“We fixed it, and this test proves it.”",
                 "“One case costs us this much.”"], "size": 28,
     "notes": "These four sentences are what a bank's risk team and an investor both want to hear. Ask two students to say them "
              "about their own project."},

    {"kind": "table", "title": "Sources", "thread": "",
     "header": ["What", "Where"], "widths": [5.0, 7.1], "row_h": 0.46, "size": 14,
     "rows": [["Claude's prices", "platform.claude.com/docs/en/about-claude/pricing"],
              ["Where Claude Code keeps its records", "code.claude.com/docs/en/claude-directory"],
              ["The diagnosing-bugs skill", "Matt Pocock's skills, in the Claude plugin list"],
              ["Analysing agent errors", "hamel.dev/blog/posts/evals-faq"],
              ["Multi-agent systems and their token use", "anthropic.com/engineering/multi-agent-research-system"],
              ["Jev, its price and its limits", "typesafe.ai, docs.typesafe.ai"],
              ["Unofficial Jev resellers", "labs.eye.security/rise-of-the-jev-clones"],
              ["RBI's report on responsible AI in finance", "rbi.org.in (FREE-AI report, August 2025)"]],
     "caption": "Checked on 20 December 2026.",
     "notes": "Prices and plans change: check them again before you quote them to a customer."},
]

for d in SLIDES:                                  # no topic labels on the slides: less to read
    if d["kind"] != "section":
        d["thread"] = None
