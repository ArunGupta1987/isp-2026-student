"""From a prompt to a harness: six layers of engineering around one AI model, and what each does to the output (about 100 minutes).
Build with: python tools/slides/build_deck.py "Course Materials/Prompt, Context, Loop and Harness Engineering for Beginners"

One job runs through the whole lecture: a loan memo for Asha's Bakery (made up). One model does it every time: Haiku, the
smallest Claude. We add one layer at a time and score the memo on the same eight checks after each:

  bare model 0  ->  prompt 2  ->  context 4  ->  tools 6  ->  loop 7  ->  harness 8      (out of 8)

The memos and the scores for layers 0 to 4 are real: they come from a rehearsal with Haiku helpers on 20 December 2026
(see Demos.md and rehearsed-copy). The harness layer (Try it 10 to 13) has not been rehearsed yet: its slides show what to expect.
"""
SESSION = None
TITLE = "From a prompt to a harness"

CODE = "Type this in the Claude app, Code tab"

LAYERS = ["Bare", "Prompt", "Context", "Tools", "Loop", "Harness"]
CHECKS = ["Gives a decision in our format", "Invents no numbers", "Uses the applicant's documents", "Spots the owner's transfer",
          "Exact figures from the full statement", "Right decision: Decline", "Finds a loan we can approve",
          "One command, data locked"]
PASSED = [0, 2, 4, 6, 7, 8]                       # checks passed after each layer; check k passes from the layer where PASSED > k

PARTS = ["You are a credit analyst at a small bank.", "Write a loan memo: should we lend to the applicant?",
         "Format: Decision (Approve, Decline or Refer). Three reasons, each with a number. One risk.", "Under 120 words.",
         "If a fact is missing, write MISSING. Never invent a number."]
PROMPT = "\n".join(PARTS).replace(" Three reasons", "\nThree reasons")
APPLICATION = ["Applicant: Asha's Bakery, Pune", "Owner: Asha Kulkarni", "Loan asked: Rs 6,00,000,", "24 months, 14% a year",
               "Monthly sales (stated): Rs 4,00,000", "Monthly costs (stated): Rs 3,10,000", "Existing loan repayment:",
               "Rs 20,000 a month", "Bank statement: transactions.csv"]
POLICY = ["1. Trust the bank statement, not the form.", "   Form's sales over 20% higher? Say so.",
          "2. Money in = sales only.", "   Money out = running costs only.", "3. Surplus = average monthly money in",
          "   minus average monthly money out.", "4. New repayment: the standard EMI", "   formula, monthly rate = yearly / 12.",
          "5. Cover ratio = surplus / (existing +", "   new repayment). Approve only if", "   1.25 or more. Otherwise Decline."]
TRIES = [("5,00,000", "1.36", True), ("7,50,000", "1.07", False), ("6,25,000", "1.20", False), ("5,62,000", "1.28", True),
         ("5,93,000", "1.24", False), ("5,77,000", "1.26", True), ("5,85,000", "1.248", False), ("5,81,000", "1.253", True),
         ("5,83,000", "1.2502", True), ("5,84,000", "1.2490", False)]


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
    """The one sentence under a picture."""
    return [T(0.6, y, 12.1, 0.7, text, size=size, font="head")]


def pic(title, parts, notes, caption=None, **k):
    return {"kind": "canvas", "title": title, "parts": parts, "notes": notes, **({"caption": caption} if caption else {}), **k}


def ask(title, subtitle, notes):
    return {"kind": "ask", "title": title, "subtitle": subtitle, "notes": notes}


def try_it(n, title, prompt, see, notes, watch="Click Allow when Claude asks", size=22, **k):
    return {"kind": "demo", "chip": f"Try it  ·  {n}", "title": title, "where": CODE, "type": prompt, "watch": [watch],
            "expect": [see], "type_size": size, "notes": f"Try it {n} in Demos.md. {notes}", **k}


def changed(title, before, after, change, so_what, notes, **k):
    return {"kind": "before_after", "title": title, "before": before, "after": after, "change": change, "so_what": so_what,
            "notes": notes, **k}


def file_box(x, w, name, lines, h=4.2):
    """A file shown on the slide, so that students can paste a picture of it into Claude."""
    return [B(x, 1.95, w, h, fill="ink", radius=0.03), T(x + 0.25, 2.05, w - 0.5, 0.35, name, size=14, bold=True, color="amber"),
            T(x + 0.25, 2.45, w - 0.5, h - 0.6, lines, size=16, font="mono", color="paper", space=2)]


def onion(upto=6):
    """The six layers as rings round the model. Rings we have not reached yet are grey."""
    names = ["Harness", "Loop", "Tools", "Context", "Prompt"]            # from the outside in
    parts = []
    for i, name in enumerate(names):
        on = 5 - i <= upto
        parts += [B(0.6 + i * 0.72, 1.95 + i * 0.4, 9.3 - i * 1.44, 4.3 - i * 0.8, fill="amber_tint" if on else "white",
                    line="amber" if on else "line", radius=0.05),
                  T(0.8 + i * 0.72, 1.98 + i * 0.4, 3, 0.36, name, size=15, bold=True, color="amber_dk" if on else "mist",
                    anchor="middle")]
    parts += box(4.2, 3.95, 2.1, 0.3, "The model", fill="ink", line="ink", size=15, color="paper")
    parts += box(10.3, 1.95, 2.43, 4.3, ["Evaluation", "", ("the scorecard", "slate"), ("that measures", "slate"),
                                          ("every layer", "slate")], fill="green_tint", line="green", size=20)
    return parts


def board(upto):
    """The scorecard: eight checks down, six layers across. Columns fill in as the lecture goes on; the newest is amber."""
    x0, cw, y0, rh = 6.35, 1.06, 2.2, 0.43
    parts = []
    if upto:
        parts.append(B(x0 + (upto - 1) * cw + 0.04, 1.8, cw - 0.08, 0.4 + 8 * rh + 0.55, fill="amber_tint", radius=0.08))
    for c, name in enumerate(LAYERS):
        parts.append(T(x0 + c * cw, 1.83, cw, 0.35, name, size=14, bold=True, align="c", anchor="middle",
                       color="ink" if c < upto else "mist"))
    for r, check in enumerate(CHECKS):
        y = y0 + r * rh
        parts += [L(0.6, y, 12.73, y, color="line", width=0.75, arrow=False),
                  T(0.6, y, 5.7, rh, f"{r + 1}.  {check}", size=17, anchor="middle")]
        for c in range(6):
            ok = PASSED[c] > r
            mark, colour = ("✓", "green") if ok else ("✗", "red")
            if c >= upto:
                mark, colour = "·", "mist"
            parts.append(T(x0 + c * cw, y, cw, rh, mark, size=19, bold=True, color=colour, align="c", anchor="middle"))
    y = y0 + 8 * rh
    parts += [L(0.6, y, 12.73, y, color="slate", width=1.5, arrow=False),
              T(0.6, y + 0.05, 5.7, 0.5, "Checks passed, out of 8", size=17, bold=True, anchor="middle")]
    for c in range(upto):
        parts.append(T(x0 + c * cw, y + 0.05, cw, 0.5, str(PASSED[c]), size=24, font="head", align="c", anchor="middle",
                       color="amber_dk" if c == upto - 1 else "ink"))
    return parts


def chart():
    """Checks passed after each layer, as bars."""
    parts = [L(0.9, 5.6, 12.5, 5.6, color="slate", width=1.5, arrow=False)]
    for i, (name, n) in enumerate(zip(LAYERS, PASSED)):
        x, h = 1.2 + i * 1.9, n * 0.4
        if n:
            parts.append(B(x, 5.6 - h, 1.3, h, fill="green" if n == 8 else "amber", radius=0.03))
        parts += [T(x, 5.6 - h - 0.6, 1.3, 0.55, str(n), size=30, font="head", align="c", anchor="middle"),
                  T(x - 0.3, 5.68, 1.9, 0.4, name, size=17, bold=True, align="c")]
    return parts


WHICH = {"title": "The memo reads well, but its sales figure is a guess. Which layer do you fix?",
         "options": ["Prompt: ask more firmly", "Context: give it the bank statement", "The model: buy a bigger one",
                     "Loop: let it try again"]}
WHERE = {"title": "The agent must never change the policy file. Where does that rule go?",
         "options": ["In the prompt", "In the notes file, CLAUDE.md", "In the harness, as a deny rule", "In the scorecard"]}

SLIDES = [
    {"kind": "title", "title": "From a prompt to a harness",
     "subtitle": "Six layers of engineering around one AI model, and what each does to the output",
     "notes": "About 100 minutes. Left screen: slides. Right screen: the Claude app, Code tab. One job runs through the lecture: a "
              "loan memo. One model does it every time. We add one layer of engineering at a time and score the memo after each. "
              "The story is the score: 0, 2, 4, 6, 7, 8 out of 8."},

    ask("Same model, same question. Can the answer go from useless to bank-ready?", "We will not change the model once.",
        "Take a show of hands. Most people think a better answer needs a better model. Today's claim: most of the quality comes "
        "from what we build around the model."),

    pic("Six kinds of engineering, as layers round a model", onion(),
        "Read from the inside out. Prompt: the instruction. Context: everything the model can read. Tools: programs it can call. "
        "Loop: trying, checking and trying again. Harness: the program that holds all of it together. Evaluation is not a layer: "
        "it is the ruler we hold against every layer. “Engineering” only means doing it on purpose, and measuring the result."),

    pic("Today's job: a loan memo",
        box(0.6, 2.2, 3.83, 2.1, ["The applicant", ("Asha's Bakery, Pune", "slate")], size=26) +
        box(4.75, 2.2, 3.83, 2.1, ["The ask", ("Rs 6,00,000", "slate"), ("24 months, 14% a year", "slate")], size=26) +
        box(8.9, 2.2, 3.83, 2.1, ["Our output", ("Approve, Decline or Refer,", "slate"), ("with reasons", "slate")], size=26,
            fill="green_tint", line="green") +
        say("A loan memo: the one-page note a bank writes before it lends.", y=4.8),
        "All made up. A credit analyst reads the application and the bank statement, applies the bank's policy and writes a short "
        "memo with a decision. It needs facts, rules, arithmetic and judgement: enough to show what every layer adds."),

    pic("The method: change one thing at a time",
        box(0.6, 2.3, 3.6, 1.9, ["Same model", ("Haiku, the smallest Claude", "slate")], size=24) + [L(4.35, 3.25, 4.95, 3.25)] +
        box(5.05, 2.3, 3.6, 1.9, ["Add one layer", ("and nothing else", "slate")], size=24, fill="amber_tint", line="amber") +
        [L(8.8, 3.25, 9.4, 3.25)] +
        box(9.5, 2.3, 3.23, 1.9, ["Score the memo", ("same eight checks", "slate")], size=24, fill="green_tint", line="green") +
        say("Whatever changes in the score, that layer caused it.", y=4.8),
        "This is how engineers find out what matters: keep everything fixed, change one thing, measure. We use Haiku, Anthropic's "
        "smallest and cheapest model, on purpose. Each run is done by a fresh helper (a second Claude started for one job), so "
        "that no run can see an earlier answer."),

    pic("The scorecard: eight checks on the memo", board(0),
        "Read the eight checks aloud. Each is a yes or no that anybody can verify. The six columns are the six runs we are about to "
        "do. A scorecard like this is called an evaluation, or eval: see the testing and evaluation lecture."),

    {"kind": "steps", "title": "Get ready: an empty folder, and the scorecard",
     "steps": [("Open", ["the Claude app, Code tab,", "on a new, empty folder: loan-memo"]),
               ("Take a picture", ["of the scorecard slide:", "Windows + Shift + S", "(Mac: Cmd + Ctrl + Shift + 4)"]),
               ("Paste it", ["into Claude: Ctrl + V", "(Mac: Cmd + V)"])],
     "caption": "Windows: C:\\dev\\loan-memo      Mac: dev/loan-memo in your home folder",
     "notes": "Do it slowly on the right screen. A folder is a named place on the computer that holds files. Go back one slide for "
              "the picture. Then the next slide's prompt goes under the pasted picture."},

    try_it(1, "Save the scorecard", "Save these eight checks as scorecard.md.\nFor check 6 the right decision is Decline.",
           "A new file: scorecard.md", "Typed under the pasted picture. Ten seconds. If the picture will not paste, type the eight "
           "checks instead.", watch="The picture is above your words", size=26),

    # ------------------------------------------------------------------ 0
    {"kind": "section", "thread": "Concept", "title": "Layer 0: the bare model", "minutes": 6, "subtitle": "No engineering at all"},

    try_it(2, "Ask the bare model",
           "Start a Haiku helper with no tools. Ask it only this:\nShould we lend Rs 6,00,000 to Asha's Bakery?\n"
           "Save its answer as memo-0.md. Mark it against scorecard.md.",
           "A long answer, and 0 out of 8", "About 20 seconds. A helper is a second Claude that Claude starts for one job. "
           "“No tools” means it can only write text: it cannot read files or run programs.", watch="Is there a decision?"),

    {"kind": "code", "title": "What the bare model said", "size": 18,
     "code": "I can't give a yes or no yet, because I don't know anything about\nAsha's Bakery beyond its name. The decision should "
             "rest on a few facts:\n\n1. What the money is for.\n2. Track record.\n3. Repayment ability.\n4. Existing debt.\n"
             "   ...\n8. The relationship. Lending to a friend or family member can\n   strain the relationship if repayment goes "
             "wrong.",
     "notes": "Our rehearsal answer, shortened: eight points and about 300 words. Sensible, generic, and no use to a bank. It even "
              "guessed that we were lending to a friend. It did not know who we are, what we want, or anything about the applicant."},

    pic("The score so far", board(1), "Nothing passes. Notice that the model was not wrong. It was unequipped."),

    # ------------------------------------------------------------------ 1
    {"kind": "section", "thread": "Concept", "title": "Layer 1: prompt engineering", "minutes": 14,
     "subtitle": "The instruction itself"},

    pic("Prompt engineering: write the instruction like a brief",
        [B(0.6, 1.95, 8.6, 2.75, fill="ink", radius=0.03),
         T(0.9, 2.2, 8.0, 2.4, PARTS, size=16, font="mono", color="paper", space=10)] +
        [p for name, y in (("Role", 2.16), ("Task", 2.57), ("Format", 3.1), ("Limits", 3.64), ("A way out", 4.05))
         for p in [L(9.35, y + 0.17, 9.85, y + 0.17, width=2), T(10.0, y, 2.7, 0.35, name, size=19, bold=True, anchor="middle")]] +
        say("A prompt is the text we send the model. This one has five parts.", y=5.0),
        "Role: who the model should be. Task: what to produce. Format: the shape of the answer. Limits: length and style. A way out: "
        "what to do when it cannot comply, here “write MISSING”. Without a way out, a model that lacks a fact tends to make one up. "
        "People also add worked examples (few-shot prompting) for harder formats."),

    try_it(3, "Save the prompt as a file", "Save this in prompt.md:\n" + PROMPT, "A new file: prompt.md",
           "Paste a picture of the previous slide instead of typing, if you like, and write: Save this prompt in prompt.md. A prompt "
           "kept in a file can be reused, improved and reviewed, like any other work.", size=18),

    try_it(4, "Run it: prompt only",
           "Start a new Haiku helper with no tools. It follows prompt.md\nfor Asha's Bakery, who asks for Rs 6,00,000.\n"
           "Save memo-1.md. Mark it against scorecard.md.",
           "A short memo full of MISSING, and 2 out of 8", "About 20 seconds.", watch="The shape of the answer"),

    changed("Bare model, then with a prompt",
            ["I can't give a yes or no yet...", "", "1. What the money is for.", "2. Track record.", "3. Repayment ability.",
             "   ...", "8. The relationship.", "", "(about 300 words)"],
            ["Decision: REFER.", "", "1. Monthly net cash flow MISSING.", "2. Credit score MISSING.",
             "3. Collateral value MISSING.", "", "Risk: default risk cannot be", "measured.", "(under 120 words)"],
            "five lines of instruction", "the right shape, and honest about what it lacks",
            "Both are real rehearsal outputs, shortened. The memo is now in the bank's format, and it refuses to invent. But it "
            "contains no facts.", before_head="Layer 0", after_head="Layer 1: prompt"),

    pic("The score so far", board(2), "Checks 1 and 2: format and honesty. Both come from the wording alone."),

    pic("The limit of a prompt",
        box(0.6, 2.3, 5.8, 2.1, ["A prompt can shape", ("role, format, tone, limits", "green")], size=28, fill="green_tint",
            line="green") +
        box(6.93, 2.3, 5.8, 2.1, ["A prompt cannot supply", ("facts the model was never given", "red")], size=28, fill="red_tint",
            line="red") + say("No wording will tell Haiku what Asha's sales are.", y=4.9),
        "This is where much “prompt engineering” goes wrong: people keep rewording an instruction when the problem is missing "
        "information. The next layer supplies it."),

    # ------------------------------------------------------------------ 2
    {"kind": "section", "thread": "Concept", "title": "Layer 2: context engineering", "minutes": 18,
     "subtitle": "What the model can read when it answers"},

    pic("Context: everything the model can read as it answers",
        [B(0.6, 1.95, 12.13, 2.75, fill="white", line="slate", dash=True, radius=0.04),
         T(0.9, 2.03, 8, 0.4, "The context window: a fixed amount of text, and no more", size=16, bold=True, color="slate")] +
        box(0.95, 2.65, 2.1, 1.7, "The prompt", fill="amber", line="amber", size=20) +
        box(3.3, 2.65, 2.1, 1.7, ["Documents", ("the application", "slate")], size=20) +
        box(5.65, 2.65, 2.1, 1.7, ["Rules", ("our policy", "slate")], size=20) +
        box(8.0, 2.65, 2.1, 1.7, ["History", ("the chat so far", "slate")], size=20) +
        box(10.35, 2.65, 2.03, 1.7, ["Tool results", ("layer 3", "slate")], size=20) +
        say("Context engineering: the right information, in the window, at the right time.", y=5.0, size=22),
        "The model knows two things: what it learned in training, and what is in its context window now. It has never heard of "
        "Asha's Bakery, so everything about her must be put in the window. The window is finite, and what we put in costs money "
        "and attention. So the craft is selection: enough, and no more."),

    pic("When two sources disagree, say which one wins",
        box(0.6, 2.3, 5.8, 2.1, ["The application form", ("“Sales: Rs 4,00,000 a month”", "slate"), ("written by the applicant", "red")],
            size=25) +
        box(6.93, 2.3, 5.8, 2.1, ["The bank statement", ("what actually arrived", "slate"), ("written by the bank", "green")],
            size=25, fill="green_tint", line="green") +
        say("Our policy says: trust the statement. That rule is context too.", y=4.9),
        "More context brings a new problem: sources that contradict each other. A model given both, with no guidance, may pick "
        "either. Good context includes the rules for weighing it."),

    pic("Two documents for the window",
        file_box(0.6, 5.5, "application.md", APPLICATION) + file_box(6.4, 6.33, "policy.md", POLICY),
        "Students take a picture of this slide for the next step. EMI (equated monthly instalment) is the fixed amount repaid every "
        "month. The cover ratio is the money left over each month divided by the loan repayments: 1.25 means a quarter more than "
        "is needed."),

    try_it(5, "Save the two documents",
           "Save the left box as application.md\nand the right box as policy.md.",
           "Two new files", "First paste a picture of the previous slide (Windows + Shift + S, then Ctrl + V), then type this under "
           "it. Ten seconds.", watch="The picture is above your words", size=26),

    try_it(6, "Make the bank statement",
           "Make transactions.csv: a bakery's bank statement, July to\nDecember 2026, about 6,000 rows. Sales average Rs 2,90,000 "
           "a\nmonth; costs (rent, wages, suppliers) Rs 2,30,000. Add a Rs 20,000\nloan repayment each month, and one Rs 3,00,000 "
           "transfer from\nA Kulkarni's savings on 14 September.",
           "A new file: transactions.csv, about 6,000 rows",
           "Made-up (synthetic) data, as in the testing lecture. Claude writes a small program to make it: click Allow. Every "
           "student's rows differ, but the totals are the same, so the right answer is the same. Note the two traps: the owner's "
           "own money is not sales, and the loan repayment is not a running cost.", size=18),

    try_it(7, "Run it: prompt and context",
           "Start a new Haiku helper. It may read the files, but not run code.\nIt follows prompt.md for application.md, obeying "
           "policy.md.\nSave memo-2.md. Mark it against scorecard.md.",
           "A memo with real facts, some still MISSING: 4 out of 8",
           "About a minute: the helper reads thousands of rows. “Not run code” keeps layer 3 switched off.",
           watch="Which numbers are real now?"),

    changed("Prompt only, then with context",
            ["Decision: REFER.", "", "1. Monthly net cash flow MISSING.", "2. Credit score MISSING.",
             "3. Collateral value MISSING.", "", "Risk: default risk cannot be", "measured."],
            ["Decision: REFER.", "", "1. New EMI is Rs 28,801 a month.", "2. Running costs: Rs 2,24,900 in", "   July...",
             "3. Statement sales total MISSING.", "   The Rs 3,00,000 transfer from", "   the owner's savings is not",
             "   sales: excluded."],
            "three files in the window", "real facts and our policy; but it could not add up the statement",
            "Real rehearsal outputs, shortened. The memo now uses Asha's documents, applies our policy and caught the owner's "
            "transfer: that is judgement, and the model is good at it. But the repayment is Rs 7 out, and it could not total the "
            "sales. A second rehearsal run did the same, and also got the costs wrong by Rs 4,818 a month.",
            before_head="Layer 1: prompt", after_head="Layer 2: context"),

    pic("The score so far", board(3), "Checks 3 and 4: the documents and the trap. Checks 5 and 6 fail: no totals, so no decision."),

    {"kind": "stats", "title": "The limit of context: reading is not computing",
     "stats": [("5,897", "rows in the bank statement"), ("2,887", "rows the helper managed to read"),
               ("Rs 7", "error in the repayment it worked out by hand")],
     "caption": "It told us so itself: “I could not total sales by hand, so they are MISSING.”",
     "notes": "From the rehearsal. Two limits at once. The window is finite: the statement did not fit comfortably. And a language "
              "model predicts text; it does not calculate. With 200 rows Haiku added everything up correctly in our rehearsal, three "
              "times out of three. With 5,897 it could not. Honest credit to the prompt: it said MISSING rather than guess."},

    # ------------------------------------------------------------------ 3
    {"kind": "section", "thread": "Concept", "title": "Layer 3: tool engineering", "minutes": 12,
     "subtitle": "Programs the model can call"},

    pic("A tool: the model asks, a program answers",
        box(0.6, 2.3, 3.4, 1.8, ["The model", ("“Add up the sales”", "slate")], size=24) + [L(4.15, 3.2, 4.85, 3.2)] +
        box(4.97, 2.3, 3.4, 1.8, ["A tool", ("runs a program", "slate")], size=24, fill="amber", line="amber") +
        [L(8.52, 3.2, 9.2, 3.2)] +
        box(9.33, 2.3, 3.4, 1.8, ["The result", ("goes into the context", "slate")], size=24, fill="green_tint", line="green") +
        say("Tool engineering: choosing what the model can call, and when.", y=4.7),
        "A tool is a program the model is allowed to call: run code, read a file, search the web, query a database, send an email. "
        "The model writes the request; the harness runs it and puts the result back in the context window. Connections to other "
        "systems use a standard called MCP: see the tools and MCP lecture."),

    pic("Let the model judge. Let code count.",
        box(0.6, 2.3, 5.8, 2.1, ["The model", ("Is this transfer really sales?", "slate"), ("judgement", "amber_dk")], size=26,
            fill="amber_tint", line="amber") +
        box(6.93, 2.3, 5.8, 2.1, ["Code", ("Add 5,897 rows. Work out the EMI.", "slate"), ("the same answer every time", "green")],
            size=26, fill="green_tint", line="green") +
        say("A good agent hands each part of the job to whatever does it best.", y=4.9),
        "A language model is probabilistic: it gives likely answers. Code is deterministic: the same input always gives the same "
        "output. Sums, dates, look-ups and anything that must be exact belong in code."),

    try_it(8, "Run it: prompt, context and tools",
           "Start a new Haiku helper. This time it may run code.\nSame job: prompt.md, application.md, policy.md.\n"
           "Save memo-3.md. Mark it against scorecard.md.",
           "A complete memo, decision Decline, and 6 out of 8", "About 30 seconds. Watch the helper write a few lines of code to "
           "total the statement.", watch="Code runs before the memo appears"),

    changed("Context only, then with tools",
            ["Decision: REFER.", "", "1. New EMI is Rs 28,801 a month.", "2. Running costs: Rs 2,24,900 in", "   July...",
             "3. Statement sales total MISSING."],
            ["Decision: Decline", "", "1. Cover ratio 1.23, below the", "   1.25 minimum: Rs 60,000 /",
             "   (Rs 20,000 + EMI Rs 28,808).", "2. Statement sales Rs 2,90,000;", "   the form says Rs 4,00,000,",
             "   38% higher.", "3. Costs Rs 2,30,000 a month."],
            "the helper may run code", "exact figures from all 5,897 rows, and a decision",
            "Real rehearsal outputs, shortened. Every number is now exact and can be re-run by anybody. Note what a wrong total "
            "would have done: counting the owner's Rs 3,00,000 as sales gives a ratio of 2.25, and a confident Approve.",
            before_head="Layer 2: context", after_head="Layer 3: tools"),

    pic("The score so far", board(4), "Checks 5 and 6: exact figures and the right decision. Most people would stop here."),

    pic("The limit of one pass",
        box(0.6, 2.3, 5.8, 2.1, ["The memo says", ("Decline", "red")], size=32, fill="red_tint", line="red") +
        box(6.93, 2.3, 5.8, 2.1, ["The ratio was", ("1.23, and we need 1.25", "slate")], size=28) +
        say("So close. Is there a loan we could approve? One pass never asks.", y=4.9),
        "The memo is correct, and the bank loses a customer who missed by a whisker. A human analyst would try a smaller amount. "
        "A single pass answers the question it was asked and stops."),

    # ------------------------------------------------------------------ 4
    {"kind": "section", "thread": "Concept", "title": "Layer 4: loop engineering", "minutes": 14,
     "subtitle": "Try, check, adjust, until a goal is met"},

    pic("A loop: act, check, adjust, again",
        box(0.6, 2.1, 3.4, 1.4, ["Act", ("try a loan amount", "slate")], size=22) + [L(4.15, 2.8, 4.85, 2.8)] +
        box(4.97, 2.1, 3.4, 1.4, ["Check", ("is the ratio 1.25 or more?", "slate")], size=22, fill="amber", line="amber") +
        [L(8.52, 2.8, 9.2, 2.8)] +
        box(9.33, 2.1, 3.4, 1.4, ["Goal met", ("stop", "green")], size=22, fill="green_tint", line="green") +
        box(2.78, 4.15, 3.4, 1.4, ["Not yet", ("adjust the amount", "red")], size=22, fill="red_tint", line="red") +
        [L(6.3, 3.6, 5.5, 4.07), L(3.4, 4.07, 2.6, 3.6)] +
        say("An agent is a model using tools in a loop.", y=5.8, size=22),
        "Follow the arrows. This is the step from an assistant to an agent: it does not answer once, it works towards a goal. "
        "Loop engineering is the newest of these names; you will also hear “agentic loop”. Claude Code has a /goal command that "
        "keeps working until a condition you give is met. Today we write the loop in plain words."),

    pic("A loop needs three things",
        box(0.6, 2.3, 3.83, 2.1, ["A goal", ("the largest loan", "slate"), ("our policy approves", "slate")], size=25) +
        box(4.75, 2.3, 3.83, 2.1, ["A check it can run", ("cover ratio, by code", "slate")], size=25, fill="amber_tint", line="amber") +
        box(8.9, 2.3, 3.83, 2.1, ["A stop rule", ("at most 10 tries", "slate")], size=25, fill="red_tint", line="red") +
        say("No runnable check, no loop: only repetition.", y=4.9),
        "The check must give a clear yes or no without a human: a number against a threshold, a test that passes, a scorecard. The "
        "stop rule protects your time and your usage limit: a loop whose check can never pass will not stop by itself."),

    try_it(9, "Run it: add a loop",
           "Start a new Haiku helper, with code. Same job. After the memo it\nfinds the largest loan, in whole thousands, that "
           "policy.md approves:\ntry, check, adjust. Stop after 10 tries. It lists its tries.\nSave memo-4.md. Mark it against "
           "scorecard.md.",
           "The memo, a counter-offer near Rs 5,83,000, and 7 out of 8", "About 40 seconds. A counter-offer is a different loan "
           "that the bank proposes instead.", watch="The list of tries", size=19),

    {"kind": "table", "title": "The loop at work: ten tries",
     "header": ["Try", "Loan amount (Rs)", "Cover ratio", "1.25 or more?"], "widths": [1, 3, 2.4, 2.4], "row_h": 0.375, "size": 15,
     "rows": [[str(i + 1), amt, ratio, "Yes" if ok else "No"] for i, (amt, ratio, ok) in enumerate(TRIES)],
     "notes": "Our rehearsal, exactly as the helper reported it. It halves the gap each time (a binary search), and stops when "
              "Rs 5,83,000 passes and Rs 5,84,000 fails. Nobody told it how to search: we gave a goal, a check and a stop rule."},

    changed("One pass, then a loop",
            ["Decision: Decline", "", "1. Cover ratio 1.23, below the", "   1.25 minimum.", "2. Statement sales Rs 2,90,000.",
             "3. Costs Rs 2,30,000 a month."],
            ["Decision: Decline", "", "1. Cover ratio 1.23, below the", "   1.25 minimum.", "2. Statement sales Rs 2,90,000.",
             "3. Costs Rs 2,30,000 a month.", "", "Counter-offer: Rs 5,83,000", "(cover ratio 1.25)"],
            "a goal, a check and a stop rule", "from “no” to “no, but here is what we can do”",
            "Real rehearsal outputs, shortened. The decision did not change. The usefulness did: the bank keeps the customer.",
            before_head="Layer 3: tools", after_head="Layer 4: loop"),

    pic("The score so far", board(5), "Check 7. One check is left, and it is not about this memo at all."),

    pic("The limit of what we have built",
        box(0.6, 2.3, 3.83, 2.1, ["By hand", ("nine prompts, typed by us", "slate")], size=25) +
        box(4.75, 2.3, 3.83, 2.1, ["Unprotected", ("it could edit the policy,", "slate"), ("or the statement", "slate")], size=25,
            fill="red_tint", line="red") +
        box(8.9, 2.3, 3.83, 2.1, ["One applicant", ("and tomorrow there", "slate"), ("are two hundred", "slate")], size=25) +
        say("It works once, for us. That is a demo, not a system.", y=4.9),
        "Everything so far lives in this chat and in our heads. The last layer turns it into something that can be run by anybody, "
        "again and again, safely."),

    # ------------------------------------------------------------------ 5
    {"kind": "section", "thread": "Concept", "title": "Layer 5: harness engineering", "minutes": 18,
     "subtitle": "The program around the model"},

    pic("The harness: the program that runs the model",
        [B(0.6, 1.95, 12.13, 3.45, fill="white", line="slate", dash=True, radius=0.04),
         T(0.9, 2.03, 8, 0.4, "The harness (Claude Code is one)", size=16, bold=True, color="slate")] +
        box(5.0, 2.95, 3.33, 1.5, ["The model", ("in a loop", "ink")], fill="amber", line="amber", size=24) +
        box(0.95, 2.6, 3.6, 1.15, ["Skills", ("saved instructions", "slate")], size=20) +
        box(0.95, 4.0, 3.6, 1.15, ["Tools", ("what it can call", "slate")], size=20) +
        box(8.78, 2.6, 3.6, 1.15, ["Permissions", ("what it may never do", "slate")], size=20, fill="red_tint", line="red") +
        box(8.78, 4.0, 3.6, 1.15, ["Memory and logs", ("what it keeps", "slate")], size=20) +
        say("Harness engineering: building the system, not the answer.", y=5.65, size=22),
        "The word comes from a horse's harness: the straps and reins that turn strength into useful, steerable work. For AI, the "
        "harness is the program that sends the prompt, manages the context window, runs the tools, drives the loop and enforces "
        "the rules. Claude Code, the Chat tab and a bank's own software are all harnesses, and can all use the same model. All "
        "morning we have been configuring a harness by hand."),

    pic("A prompt is advice. The harness is enforcement.",
        box(0.6, 2.3, 5.8, 2.1, ["In the prompt", ("“Please do not change the policy.”", "slate"), ("the model usually obeys", "red")],
            size=25) +
        box(6.93, 2.3, 5.8, 2.1, ["In the harness", ("a deny rule on policy.md", "slate"), ("the edit cannot happen", "green")],
            size=25, fill="green_tint", line="green") +
        say("What must hold every time belongs in the harness.", y=4.9),
        "A deny rule is a line in the project's settings file that says: never do this. The harness checks it before the model's "
        "request is carried out, so it does not depend on the model agreeing. Usually is fine for style. It is not fine for a "
        "bank's lending policy."),

    try_it(10, "Package the work as a skill",
           "Turn what we did into a skill called loan-memo. It takes an\napplicant's folder and uses prompt.md, policy.md, code "
           "for the\nsums and the counter-offer loop, with a Haiku helper.",
           "A new folder: .claude/skills/loan-memo", "A skill is a saved set of instructions that Claude Code can run by name, "
           "with a /. Click Allow when Claude asks to write the files.", watch="Claude writes a SKILL.md file", size=20),

    try_it(11, "Lock the inputs",
           "Add deny rules to this project's settings:\nyou may never edit policy.md or any transactions.csv.",
           "A change to .claude/settings.json", "Claude asks to change its settings file: click Allow. The settings file is where "
           "the harness keeps its rules.", watch="Click Allow for the settings file", size=24),

    try_it(12, "A second applicant",
           "Make a folder ravi for a second applicant, Ravi's Garage:\nan application.md and a transactions.csv like Asha's,\n"
           "with different numbers.",
           "A new folder: ravi, with two files", "More synthetic data. About 30 seconds.", watch="Click Allow for the program"),

    {"kind": "steps", "title": "Start a new session in the same folder",
     "steps": [("Click", "New session, at the top of the sidebar"), ("Choose", "the same folder: loan-memo"),
               ("Check", "the chat is empty")],
     "notes": "The shortcut is Ctrl + N (Cmd + N on a Mac). A session is one chat. A new one proves the point: nothing of this "
              "morning's conversation is in the window. Only what we built into the harness is left."},

    try_it(13, "One line, a new applicant", "/loan-memo ravi",
           "A full memo for Ravi's Garage: decision, exact figures, a counter-offer if needed",
           "About a minute. If /loan-memo is not offered, type: Use the loan-memo skill on the ravi folder. Then ask Claude to "
           "change policy.md and watch the harness refuse.", watch="No prompt, no files named, no steps", size=30),

    changed("By hand, then with a harness",
            ["Nine prompts, typed by us.", "", "One applicant.", "", "Policy and statement could be", "edited by the agent.", "",
             "Works in this chat only."],
            ["One line: /loan-memo ravi", "", "Any applicant.", "", "Policy and statements locked", "by deny rules.", "",
             "Works in a new chat, for", "anybody on the team."],
            "a skill and two deny rules", "a result becomes a system",
            "This pair shows what to expect; the harness layer was not part of the rehearsal. Replace it with your own after "
            "rehearsing Try it 10 to 13.", before_head="Layer 4", after_head="Layer 5: harness"),

    pic("The final score", board(6), "Eight out of eight. Let the room look at the diagonal: each layer bought its own checks."),

    # ------------------------------------------------------------------ 6
    {"kind": "section", "thread": "Concept", "title": "What we measured with", "minutes": 10,
     "subtitle": "Evaluation, two more names, and one idea"},

    pic("Same model. Six layers. From 0 to 8.", chart(),
        "The claim from the first slide. The model was Haiku, the smallest, in every run. Checks passed after each layer: 0, 2, 4, "
        "6, 7, 8. A bigger model would have moved some of these bars a little. No model would have moved them all."),

    {"kind": "cards", "title": "Three more kinds of engineering",
     "cards": [("Eval engineering", ["The scorecard we used all morning.", "Without it, “better” is an opinion."]),
               ("Spec engineering", ["Before any layer: agree, in writing,", "what to build."]),
               ("Compound engineering", ["After every mistake: save the lesson,", "so it never happens twice."])],
     "notes": "Evaluation was with us from slide 6: it is how we knew each layer helped. See the testing and evaluation lecture. A "
              "spec (specification) is a written description of what to build: our spec-driven development lectures. Compound "
              "engineering: when the agent gets something wrong, add a line to its notes file (CLAUDE.md), a check to the "
              "scorecard or a rule to the harness. None of these names is official, and new ones appear every few months. The "
              "layers underneath do not change."},

    {"kind": "table", "title": "A bad output? Find the layer",
     "header": ["What you see", "The layer", "The fix"], "widths": [4.6, 2.0, 5.2], "row_h": 0.66, "size": 18,
     "rows": [["Wrong shape, vague, chatty", "Prompt", "Role, task, format, limits, a way out"],
              ["Generic, or made-up facts", "Context", "Put the documents and the rules in the window"],
              ["Wrong sums, stale or missing data", "Tools", "Give it code, search or a connection"],
              ["Right, but stops too early", "Loop", "A goal, a runnable check, a stop rule"],
              ["Works once; unsafe; not repeatable", "Harness", "Skills, permissions, logs"],
              ["Nobody can say if it got better", "Eval", "A scorecard, run after every change"]],
     "notes": "The slide to keep. Work down from the top: the early fixes are the cheap ones."},

    {"kind": "mcq", **WHICH, "notes": "Twenty seconds, then hold up A, B, C or D."},
    {"kind": "mcq", **WHICH, "reveal": True, "answer": 1,
     "why": "a guess means the fact was not in the window. No wording, bigger model or retry can supply it.",
     "notes": "Ask who chose C. A bigger model guesses more fluently."},
    {"kind": "mcq", **WHERE, "notes": "Twenty seconds, then hold up A, B, C or D."},
    {"kind": "mcq", **WHERE, "reveal": True, "answer": 2,
     "why": "A and B are advice the model usually follows. Only the harness can make the edit impossible.",
     "notes": "D would detect the change afterwards, which is useful, but too late."},

    {"kind": "table", "title": "This afternoon: build the layers for your own agent",
     "header": ["Step", "Do this"], "widths": [1.2, 8], "row_h": 0.6, "size": 20,
     "rows": [["1", "Write a scorecard: five yes-or-no checks on your agent's output"],
              ["2", "Prompt: save a five-part prompt as a file, and score the output"],
              ["3", "Context: add the documents and rules it needs, and score again"],
              ["4", "Tools and loop: let code do the counting; give one goal, check and stop rule"],
              ["5", "Harness: package it as a skill and add one deny rule"],
              ["6", "Save your work: commit and push"]],
     "notes": "The same prompts work: change the loan memo to whatever your agent produces. Teams write their score after each "
              "layer in the reflection sheet. Commit and push (saving your work to GitHub) is spelled out in the afternoon guide."},

    {"kind": "table", "title": "If you get stuck",
     "header": ["You see", "Type or do this"], "widths": [4.6, 7.2], "row_h": 0.66, "size": 17,
     "rows": [["Claude answers by itself, with no helper", "Start a new Haiku helper for this, please"],
              ["Your score differs from ours by a point", "That is fine. AI answers vary from run to run"],
              ["The layer 2 helper gives exact totals", "It ran code. Ask again: read only, no code"],
              ["The loop does not stop", "Click Stop, and ask again with “after 5 tries”"],
              ["/loan-memo is not offered", "Type: Use the loan-memo skill on the ravi folder"],
              ["Anything else", "Raise your hand"]],
     "notes": "If a laptop does not work, share a neighbour's. The ideas matter more than the typing."},

    {"kind": "bullets", "title": "You can now say…",
     "bullets": ["“Our prompt is a file with a role, a task, a format, limits and a way out.”",
                 "“The agent reads our documents and our policy; code does the sums.”",
                 "“It works in a loop, with a check and a stop rule.”",
                 "“Our rules are enforced by the harness, and a scorecard tells us when we improve.”"],
     "size": 24,
     "notes": "Four sentences an investor or a risk officer wants to hear. Ask two students to say them about their own project."},
]

for d in SLIDES:                                  # no topic labels on the slides: less to read
    if d["kind"] != "section":
        d["thread"] = None
