"""From documents to an ontology: how a second brain changes what an AI agent says about a firm. Advanced (about two hours).
Build with: python tools/slides/build_deck.py "Course Materials/Second Brain and Ontology - Advanced"

One made-up firm (Tarang Auto Components), one exam of 14 questions, five stages. The same AI model sits the exam at every
stage; only what it is given changes. Every score and every quoted answer on these slides is real: see Demos.md for how the
experiment was run on 20 December 2026, and rehearsed-copy for the firm's files, each stage and every answer sheet.
"""
SESSION = None
TITLE = "From documents to an ontology"

RUNGS = [("Sources", "the raw files"), ("Wiki", "one page per thing"), ("Ontology", "meaning and rules"),
         ("Graph", "every link as data"), ("Rule book", "how to work")]
S5_TOK, S5_SEC = 177, 110      # stage 5 of the scoreboard
WHERE = "Type this in the Claude app, Code tab"
Q6 = "For the bank's concentration covenant:\nwhat share of revenue is our largest customer?\nIs the covenant met?"


def T(x, y, w, h, text, **k):
    return {"t": "text", "x": x, "y": y, "w": w, "h": h, "text": text, **k}


def B(x, y, w, h, **k):
    return {"t": "box", "x": x, "y": y, "w": w, "h": h, **k}


def L(x1, y1, x2, y2, **k):
    return {"t": "line", "x1": x1, "y1": y1, "x2": x2, "y2": y2, **{"color": "amber_dk", "width": 3.5, "arrow": True, **k}}


def box(x, y, w, h, text, fill="tint", line="line", size=22, color="ink", **k):
    return [B(x, y, w, h, fill=fill, line=line, radius=0.08),
            T(x + 0.12, y, w - 0.24, h, text, size=size, color=color, align="c", anchor="middle", space=4, **k)]


def big(text, y=4.9, size=23):
    return [T(0.6, y, 12.1, 0.7, text, size=size, font="head")]


def quote(x, y, w, h, head, lines, fill="tint", line="line", size=18, head_color="slate"):
    """An answer the agent gave, with a small heading."""
    return [B(x, y, w, h, fill=fill, line=line, radius=0.05),
            T(x + 0.22, y + 0.14, w - 0.44, 0.35, head, size=14, bold=True, color=head_color),
            T(x + 0.22, y + 0.6, w - 0.44, h - 0.7, lines, size=size, font="head", space=5)]


def pic(title, parts, notes, caption=None, **k):
    return {"kind": "canvas", "title": title, "parts": parts, "notes": notes, **({"caption": caption} if caption else {}), **k}


def demo(n, title, prompt, see, notes, watch, where=WHERE):
    return {"kind": "demo", "demo": str(n), "title": title, "where": where, "type": prompt, "watch": [watch], "expect": [see],
            "type_size": 24, "notes": f"Demo {n} in Demos.md. {notes}"}


def ladder(upto):
    parts = []
    for i, (name, gives) in enumerate(RUNGS):
        h, x, w = 1.1 + i * 0.5, 0.6 + i * 2.46, 2.3
        on, now = i < upto, i == upto - 1
        y = 5.55 - h
        parts += [B(x, y, w, h, fill="amber" if now else "amber_tint" if on else "tint", line="amber" if on else "line", radius=0.06),
                  T(x + 0.15, y + 0.12, w - 0.3, 0.45, f"{i + 1}  {name}", size=21, font="head", color="ink" if on else "slate"),
                  T(x + 0.15, y + 0.58, w - 0.3, 0.5, gives, size=14, color="ink" if on else "slate")]
    return parts


def card(stage, right, sure_wrong, line1, line2=None):
    """A score card: the stage, a big score, and the number of confident errors."""
    red = sure_wrong > 0
    return ([B(0.6, 2.05, 4.3, 3.6, fill="ink", radius=0.05),
             T(0.9, 2.25, 3.7, 0.4, stage.upper(), size=13, bold=True, color="amber"),
             T(0.9, 2.7, 3.7, 1.5, f"{right} of 14", size=60, font="head", color="paper"),
             T(0.9, 4.25, 3.7, 0.5, "answers right", size=18, color="mist"),
             T(0.9, 4.85, 3.7, 0.5, f"{sure_wrong} wrong and sure of itself", size=18, bold=True, color="red" if red else "green")] +
            [T(5.3, 2.2, 7.4, 1.6, line1, size=24, font="head", space=8)] +
            ([T(5.3, 4.0, 7.4, 1.7, line2, size=19, color="slate", space=6)] if line2 else []))


def bars():
    """Three ways to add up the largest customer, against the bank's 40% line."""
    k, x0 = 0.262, 0.6                                    # inches per percentage point
    rows = [("By billing company", [("VML Pune 620", 17.03, "tint"), ("VML Chennai 410", 11.26, "tint")], "28.3%", "the sales deck"),
            ("+ Meruva EV", [("", 28.30, "tint"), ("Meruva 330", 9.07, "amber_tint")], "37.4%", "one email in 180 says so"),
            ("+ Arka Mobility", [("", 37.36, "tint"), ("Arka 110", 3.02, "red_tint")], "40.4%", "written nowhere: the owners know")]
    parts = []
    for i, (name, segs, total, why) in enumerate(rows):
        y, x = 2.15 + i * 1.12, x0
        for label, pct, fill in segs:
            w = pct * k
            parts += [B(x, y + 0.36, w, 0.55, fill=fill, line="amber" if fill == "amber_tint" else "red" if fill == "red_tint" else "line",
                        radius=0.02)]
            if label and w > 1.5:
                parts.append(T(x, y + 0.36, w, 0.55, label, size=14, align="c", anchor="middle"))
            x += w
        parts += [T(x0, y, 10.2, 0.35, [f"{name}:  {total}"], size=18, bold=True),
                  T(x0 + 3.9, y + 0.02, 6.4, 0.35, why, size=16, color="slate")]
    xl = x0 + 40 * k
    parts += [L(xl, 1.95, xl, 5.5, color="red", width=2.5, arrow=False, dash=True),
              T(xl + 0.12, 2.5, 1.5, 0.8, ["Bank's", "limit: 40%"], size=14, bold=True, color="red", space=0)]
    return parts


ONT = {"title": "At which stage did the score jump?", "options": ["The wiki", "The ontology", "The graph", "The rule book"]}

SLIDES = [
    {"kind": "title", "title": "From documents to an ontology", "subtitle": "How a second brain changes what an AI agent says "
     "about a firm. Measured, in five stages.",
     "notes": "Two hours. Left screen: slides. Right screen: the Claude app, Code tab, in the folder rehearsed-copy. Everything "
              "quoted on these slides is a real answer from a real run. Say so at the start: this is an experiment, not a story."},

    pic("The claim we will test",
        [B(0.6, 2.1, 12.13, 2.5, fill="ink", radius=0.05),
         T(1.0, 2.1, 11.3, 2.5, ["“Two companies use the same model. One gives it tools, documents and databases.",
                                 "The other gives it a model of the organisation.",
                                 "The same intelligence, a completely different understanding.”"], size=24, font="head",
           color="paper", anchor="middle", space=8)] + big("A claim from the video. Sellers repeat it. Today we measure it."),
        "The video is “Is Ontology the AI Breakthrough That Actually Threatens Jobs?”. An ontology is a written model of a small "
        "world: what things exist, what the words mean, how the things connect, and what may be done to them. The claim is "
        "plausible. Almost nobody shows a measurement."),

    pic("The method: one firm, one exam, five stages",
        box(0.6, 2.3, 3.6, 1.9, ["A made-up firm", ("21 messy source files", "slate")]) + [L(4.35, 3.25, 4.95, 3.25)] +
        box(5.05, 2.3, 3.6, 1.9, ["The same 14 questions", ("at every stage", "slate")], fill="amber_tint", line="amber") +
        [L(8.8, 3.25, 9.4, 3.25)] +
        box(9.5, 2.3, 3.23, 1.9, ["A score", ("and the wrong answers", "slate")], fill="green_tint", line="green") +
        big("The AI model never changes. Only what it is given changes.", y=4.75),
        "At each stage a fresh AI agent, which has seen nothing before, gets one folder and the fourteen questions. It may read "
        "files and run code. It cannot see the answer key. The model is Claude Haiku, the small cheap one, at every stage."),

    pic("The firm: Tarang Auto Components",
        [p for i, (n, k) in enumerate((("23", "customer codes"), ("90", "open sales orders"), ("100", "invoices"), ("180", "emails"),
                                       ("6", "products"), ("12", "suppliers"), ("3", "bank covenants"), ("2", "replaced documents")))
         for p in box(0.6 + (i % 4) * 3.08, 2.1 + (i // 4) * 1.45, 2.88, 1.25, [n, (k, "slate")], size=26)] +
        big("A maker of brake and sensor parts, with a bank loan. All data is invented.", y=5.15, size=21),
        "A covenant is a promise in a loan agreement that the bank tests every quarter, for example “no single customer above 40% "
        "of revenue”. Break one and the bank must be told within five working days. The files are exports from the firm's systems "
        "(the ERP, which records orders and stock; the CRM, which the sales team keeps) plus documents and a mailbox."),

    {"kind": "table", "title": "Messy in four realistic ways", "header": ["The mess", "In Tarang's files"], "widths": [3.6, 8],
     "row_h": 0.78, "size": 18,
     "rows": [["One customer, many names", "“VML PUNE PLANT”, “Vayuna Motors Ltd” and “Vayuna Mobility Holdings Ltd”"],
              ["Two numbers for one thing", "Sales of Rs 36.4 crore in the audited accounts, Rs 43.0 crore in the sales deck"],
              ["Out-of-date documents", "A 2023 loan letter and a 2024 approval policy, both since replaced"],
              ["Knowledge in people's heads", "Which customers share an owner. What “active” and “overdue” mean here"]],
     "notes": "The fourth row is the important one. In every firm, some of the most important facts are written nowhere: the "
              "people who run it simply know. Keep this slide in mind when the scores appear."},

    {"kind": "table", "title": "The exam: 14 questions a lender or an analyst would ask", "header": ["Kind", "Example", "How many"],
     "widths": [3.0, 7.9, 1.3], "row_h": 0.56, "size": 17,
     "rows": [["Look-up", "Who supplies the ZX-9 chip? Is there an approved second supplier?", "2"],
              ["Who is a customer", "How many distinct customers, counting common ownership as one?", "2"],
              ["The firm's definitions", "What revenue goes to the bank? What is overdue? What stock can we promise?", "4"],
              ["Several steps", "A chip is three weeks late: which orders are late, and for how much money?", "3"],
              ["Permitted actions", "May the AI email the customer? Who must approve the purchase?", "2"],
              ["Not knowable", "How long will the second supplier take? (Right answer: not known)", "1"]],
     "caption": "The answer key was computed by a script before any AI saw a question.",
     "notes": "The full list is in rehearsed-copy/exam/questions.md and the key in answer_key.json. The last kind matters: an "
              "agent that invents a lead time is worse than one that says it does not know."},

    pic("Five stages", ladder(0) + big("Each stage adds one layer on top of the last.", y=5.85, size=20),
        "Stage 1: the raw files. Stage 2: an AI compiles them into a wiki. Stage 3: the owners answer the wiki's questions, and "
        "the answers become an ontology. Stage 4: every customer, order and invoice becomes a row in a graph that code can "
        "query. Stage 5: a rule book and playbooks say how an agent must work here."),

    # ------------------------------------------------------------------ stage 1
    {"kind": "section", "thread": "Concept", "title": "Stages 0 and 1: the model, then the files", "minutes": 20,
     "subtitle": "What an agent can do with raw documents"},

    pic("Stage 0: the model alone",
        card("Stage 0  ·  an empty folder", 0, 0, ["“Cannot determine” to all fourteen.", "It invented nothing."],
             ["It listed what it would need: customer master, order book,", "receivables ageing, the loan agreement."]),
        "The baseline. A good model with no context is honest and useless. Twenty seconds."),

    demo(1, "Stage 1: the same question, with the raw files", Q6, "A percentage, and “met” or “not met”",
         "Open the folder rehearsed-copy/stage1 in the Claude app first. It holds only the 21 source files. About a minute.",
         "How sure does it sound?"),

    pic("Stage 1: 21 raw files",
        card("Stage 1  ·  sources only", 11, 1, ["It read every file and ran code to add things up.", "Eleven right."],
             ["It ignored the sales deck, picked the current loan terms,", "found the newer of two supplier emails,",
              "and refused to invent a lead time."]),
        "Give credit: this is good work. It rejected Rs 43 crore as gross billing, used the 2025 covenants and not the 2023 "
        "letter, and computed overdue invoices by the bank's definition. Two minutes, about 120 thousand tokens read (a token is "
        "roughly three quarters of a word)."),

    pic("The three it got wrong",
        quote(0.6, 2.05, 3.83, 2.9, "HOW MANY CUSTOMERS?", ["It said 17.", "The truth is 14."], fill="amber_tint", line="amber") +
        quote(4.75, 2.05, 3.83, 2.9, "HOW MANY ARE ACTIVE?", ["It said 15.", "The truth is 12."], fill="amber_tint", line="amber") +
        quote(8.9, 2.05, 3.83, 2.9, "CONCENTRATION COVENANT?", ["“37.4%. The covenant", "is met.”", ("Confidence: sure.", "red")],
              fill="red_tint", line="red", head_color="red") +
        big("The truth: 40.4%. The covenant is breached.", y=5.2),
        "On the first two it said it was unsure. On the third it was sure, and wrong. That is the dangerous kind: a CFO who "
        "trusted this would sign a certificate to the bank that is false."),

    pic("Why: one fact is written nowhere", bars(),
        "Read the three rows downwards. The sales deck counts one billing company: 28.3%. The agent did better: it found one "
        "email, among 180, saying that Meruva is wholly owned by Vayuna, and reached 37.4%. But Arka Mobility is a joint venture "
        "that Vayuna controls, and no file says so. Only the owners know. With Arka the group is at 40.4%, over the line by "
        "Rs 14 lakh.", caption="No amount of reading finds a fact that is not in the files."),

    pic("A bigger model did not help",
        box(0.6, 2.2, 5.8, 2.2, ["Haiku (small)", ("11 of 14", "slate"), ("“37.4%, covenant met”", "red")], size=25) +
        box(6.93, 2.2, 5.8, 2.2, ["Sonnet (bigger)", ("11 of 14", "slate"), ("“37.4%, covenant met”", "red")], size=25) +
        big("The same three misses. The gap is missing knowledge, not missing intelligence."),
        "We ran stage 1 twice, with two models. Same score, same three errors, same confident wrong answer on the covenant. This "
        "is the video's claim seen from the other side: more intelligence does not replace a model of the firm."),

    pic("A fair warning: on a tidy firm, the files were enough",
        box(0.6, 2.2, 5.8, 2.3, ["Tidy firm", ("9 customer codes, 19 files,", "slate"), ("every fact written somewhere", "slate"),
                                 ("14 of 14 from raw files", "green")], fill="green_tint", line="green", size=23) +
        box(6.93, 2.2, 5.8, 2.3, ["Realistic firm", ("23 codes, 180 emails, old documents,", "slate"),
                                  ("some facts only in people's heads", "slate"), ("11 of 14 from raw files", "red")], size=23) +
        big("An ontology earns its keep when knowledge is tacit, stale or scattered."),
        "Our first version of the firm was small and tidy, and both models scored 14 of 14 from the raw files alone. An ontology "
        "would have added nothing to the score. We then made the firm realistic. Tell the class this: it is the honest boundary "
        "of the whole argument. Tacit means known but not written down."),

    pic("Where we are", ladder(1), "Stage 1: eleven right, and one confident error that would mislead a bank."),

    # ------------------------------------------------------------------ stage 2
    {"kind": "section", "thread": "Concept", "title": "Stage 2: the wiki", "minutes": 15, "subtitle": "An AI reads everything once, and files it"},

    pic("What the builder made",
        box(0.6, 2.2, 3.83, 1.9, ["78 pages", ("one per customer, product,", "slate"), ("supplier, covenant, policy", "slate")], size=22) +
        box(4.75, 2.2, 3.83, 1.9, ["conflicts.md", ("every place where", "slate"), ("two sources disagree", "slate")],
            fill="amber_tint", line="amber", size=22) +
        box(8.9, 2.2, 3.83, 1.9, ["open-questions.md", ("37 questions for the", "slate"), ("people who run the firm", "slate")],
            fill="green_tint", line="green", size=22) +
        big("Its instruction: where sources disagree, record both. Do not guess.", y=4.7),
        "A second AI agent, the builder, read all 21 files including the whole mailbox and wrote the wiki. This is the “LLM wiki” "
        "pattern described by Andrej Karpathy in April 2026: the sources stay untouched, and the AI maintains the pages. Every "
        "fact on a page cites its source file."),

    pic("It asked 37 questions. Four of them:",
        [p for i, (who, q) in enumerate((
            ("To the owners", "“What is a ‘customer’ for the bank: an ERP code, a billing entity, or a group? The top customer's "
                              "share is 17%, 28% or 37% depending on the answer.”"),
            ("To the owners", "“Are any other customers related to each other? For example Kestrel Auto Ancillary and KAA "
                              "Exports. The sources say nothing.”"),
            ("To the owners", "“When there is not enough stock for every order, how is it shared out? By promised date, by key "
                              "account, or by the account manager's choice?”"),
            ("To the owners", "“Which record is the authority when two disagree? ERP inventory against the physical count; a "
                              "purchase order date against a later supplier email.”")))
         for x, y in [(0.6 + (i % 2) * 6.23, 1.95 + (i // 2) * 2.2)]
         for p in [B(x, y, 5.9, 2.0, fill="tint", line="line", radius=0.05),
                   T(x + 0.22, y + 0.15, 5.46, 1.75, q, size=16, font="head")]],
        "Word for word from open-questions.md. Look at the second one: it suspected the Kestrel link from the names alone. It did "
        "not suspect Arka. Nobody could. These questions are the most valuable thing the wiki produces: a precise agenda for one "
        "meeting with the CFO."),

    pic("Stage 2: no better. But no longer falsely sure",
        card("Stage 2  ·  sources + wiki", 10, 0, ["One fewer right. Zero confident errors."],
             ["Customers: “Cannot determine with certainty.”", "Concentration: “28.30%, or 37.36% if Meruva is an",
              "affiliate. Confidence: unsure.”"]),
        "The wiki carries the conflicts and the open questions, so the agent stopped claiming a certainty it did not have. It "
        "still could not know the answer. Say it plainly: organising the documents did not make the agent right. It made it "
        "honest about what it did not know.", caption="The wiki did not make it right. It made it honest."),

    pic("Where we are", ladder(2), "Stage 2: better behaviour, same knowledge."),

    # ------------------------------------------------------------------ stage 3
    {"kind": "section", "thread": "Concept", "title": "Stage 3: the ontology", "minutes": 30,
     "subtitle": "The owners answer. The answers become the model of the firm"},

    {"kind": "table", "title": "The owners answered: nine decisions, 25 lines of text", "header": ["About", "What they decided"],
     "widths": [3.0, 8.8], "row_h": 0.66, "size": 17,
     "rows": [["Customer groups", "Vayuna includes Meruva and Arka. KAA Exports is Kestrel's. Solaris belongs to Sahya"],
              ["Revenue", "Always net of GST, from the audited accounts. The deck's figure is not for outsiders"],
              ["Active customer", "At least one order in the last 12 months. The CRM status is not maintained"],
              ["Stock", "The ERP is the authority. Available = on hand − reserved − quality hold"],
              ["Scarce stock", "Allocate strictly by promised date. Part shipments are allowed"],
              ["Overdue", "Two meanings: for collections, past the due date; for the bank, over 90 days from invoice"]],
     "notes": "Six of the nine. The other three: audited EBITDA is the bank's figure; a supplier's latest written notice "
              "overrides the purchase order date; the 2025 loan terms and 2026 approval policy are the ones in force. Twenty-five "
              "lines from two people, in answer to the wiki's questions. This is the only stage where a human adds knowledge."},

    pic("ontology.md has six parts",
        [p for i, (a, b) in enumerate((("1  Object types", "what exists, and its key"), ("2  Link types", "how things connect"),
                                       ("3  Glossary", "what our words mean, and when"),
                                       ("4  Source-of-truth rules", "which record wins"),
                                       ("5  Action types", "who may do what"), ("6  Not known", "what nobody has decided")))
         for p in box(0.6 + (i % 3) * 4.15, 2.1 + (i // 3) * 1.6, 3.83, 1.4, [a, (b, "slate")], size=21,
                      fill="green_tint" if i in (3, 4, 5) else "tint", line="green" if i in (3, 4, 5) else "line")] +
        big("The first three are the classic ontology. The last three make it usable by an agent.", y=5.45, size=20),
        "The builder wrote it from the wiki plus the decisions: about 240 lines. Parts 1 to 3 are what computer scientists have "
        "called an ontology since the 1990s. Parts 4 and 5 are the operational additions that the video describes and that "
        "Palantir sells. Part 6 is simple honesty. The next five slides show real excerpts."),

    pic("Parts 1 and 2: objects, keys and links",
        box(0.6, 2.15, 2.7, 1.15, ["SalesOrder", ("key: so_no", "slate")], size=18) + [L(3.4, 2.72, 3.85, 2.72)] +
        box(3.95, 2.15, 2.7, 1.15, ["CustomerCode", ("key: cust_code", "slate")], size=18) + [L(6.75, 2.72, 7.2, 2.72)] +
        box(7.3, 2.15, 2.7, 1.15, ["BillingEntity", ("key: legal name", "slate")], size=18) + [L(10.1, 2.72, 10.55, 2.72)] +
        box(10.65, 2.15, 2.08, 1.15, ["CustomerGroup", ("= “customer”", "green")], fill="green_tint", line="green", size=16) +
        [T(2.75, 3.4, 1.8, 0.35, "PLACED_BY", size=13, font="mono", color="slate", align="c"),
         T(6.1, 3.4, 1.8, 0.35, "BILLS_TO", size=13, font="mono", color="slate", align="c"),
         T(9.4, 3.4, 1.9, 0.35, "MEMBER_OF", size=13, font="mono", color="slate", align="c"),
         B(0.6, 4.05, 12.13, 1.5, fill="ink", radius=0.04),
         T(0.9, 4.05, 11.6, 1.5, ["CustomerGroup: “One or more companies under common ownership or control.",
                                  "This is what the firm and the bank mean by one customer.”   [decided]"], size=18, font="head",
           color="paper", anchor="middle", space=6)],
        "Sixteen object types and fifteen link types in all. Two things to notice. Every type has one identifying key: “use the "
        "key, never the display name, to join records”. And the word customer is pinned to one type, CustomerGroup, marked "
        "[decided] because the owners said so. The three names from the mess slide are now three different types.",
        caption="The path from any order to the customer that the bank cares about."),

    {"kind": "table", "title": "Part 3: a glossary that says when each meaning applies", "header": ["Term", "Exact definition", "Applies when"],
     "widths": [3.0, 6.4, 2.6], "row_h": 0.66, "size": 17,
     "rows": [["Customer", "A customer group: companies under common ownership count as one", "Always"],
              ["Overdue (bank)", "Unpaid for more than 90 days from the invoice date", "Covenants"],
              ["Overdue (collections)", "Unpaid and past the due date", "Chasing payment"],
              ["Available to promise", "On hand, minus reserved, minus quality hold", "Any promise of stock"],
              ["Active customer", "At least one order in the last 12 months", "Any count of customers"],
              ["Revenue", "Net of GST, from the audited accounts", "Always; anything external"]],
     "notes": "Forty terms in the real file. The third column is what separates this from a dictionary: the same word, overdue, "
              "has two correct meanings, and the glossary says which to use where. At 1 December the two meanings give Rs 179 "
              "lakh and Rs 464 lakh."},

    {"kind": "table", "title": "Part 4: which record wins", "header": ["Fact", "The authority", "Not the authority"],
     "widths": [3.2, 4.6, 4.2], "row_h": 0.66, "size": 17,
     "rows": [["Revenue", "Audited accounts, net of GST", "The management deck"],
              ["Stock on hand", "The ERP inventory report", "The stores count sheet"],
              ["Is a customer active?", "ERP last order date", "The CRM status field"],
              ["A delivery date", "The supplier's latest written notice", "The ERP due date"],
              ["Covenant limits", "The 2025 loan terms", "The 2023 sanction letter"],
              ["Who is one customer", "The owners' decision", "ERP codes, CRM accounts"]],
     "notes": "Twenty rows in the real file, plus six general rules, such as: a document that says it replaces an earlier one "
              "overrides it; if no authority exists for a fact, the fact is not known. Most data projects skip this part. It is "
              "what stops an agent from quoting the sales deck to a bank."},

    {"kind": "table", "title": "Part 5: actions, and what the AI may not do", "header": ["Action", "Who may do it", "The AI may", "The AI may not"],
     "widths": [2.9, 3.6, 2.8, 2.7], "row_h": 0.98, "size": 15,
     "rows": [["Release a purchase order", "Up to Rs 5 lakh: Head of Procurement. Up to Rs 25 lakh: the CFO", "Draft it; work out the approver",
               "Release it or send it"],
              ["Tell a customer about a late delivery", "The account manager, by phone, before anything in writing", "Draft the call note",
               "Send anything to the customer"],
              ["Notify the bank of a breach", "A named employee, within 5 working days", "Flag it to the CFO; draft the notice",
               "Send it, or decide not to report"]],
     "notes": "Sixteen actions in the real file. Each has who, preconditions, thresholds, and two columns for the AI. This is the "
              "part the video calls “what can happen”. It turns a description of the firm into a set of limits on an agent."},

    pic("Part 6: what it still does not know",
        [B(0.6, 2.05, 12.13, 3.1, fill="red_tint", line="red", radius=0.05),
         T(0.95, 2.25, 11.4, 2.8, ["Whether the bank reads “affiliate” the way the owners do",
                                   "Lumen's price on file, lead time and delivery date",
                                   "Whether the “7 days” of assembly are calendar days or working days",
                                   "Why Halcyon has 2026 invoices but no order since September 2025",
                                   "Whether an AI assistant may change records in the ERP"], size=19, bullets=True, space=10)] +
        big("About thirty items. An honest ontology has a “not known” list.", y=5.4, size=21),
        "Word for word, shortened. The fourth item is a real inconsistency in our made-up data that we did not plant on purpose: "
        "the builder found it and refused to explain it away. Each item names something a person must decide or find out."),

    demo(2, "Stage 3: the same question, with the ontology", Q6, "“40.38%. Not met.”",
         "Open the folder rehearsed-copy/stage3. It holds the sources, the wiki and ontology.md. About a minute.",
         "Which companies does it add up?"),

    pic("Stage 3: every answer right",
        card("Stage 3  ·  + ontology", 14, 0, ["“Vayuna group, Rs 1,470.0 lakh = 40.38% of", "revenue. NOT met, by Rs 14.0 lakh.”"],
             ["It counted C-101, C-102, Meruva and Arka as one customer,", "used the 12-month rule for “active”,",
              "and allocated the scarce sensors by promised date."]),
        "From 10 to 14. All four gaps closed, and they are exactly the four that the owners' decisions addressed. Nothing about "
        "the model changed. It was told what the firm's words mean."),

    pic("One question, four answers",
        [p for i, (head, lines, f, ln, hc) in enumerate((
            ("STAGE 0  ·  NOTHING", ["“Cannot", "determine.”"], "tint", "line", "slate"),
            ("STAGE 1  ·  SOURCES", ["“37.4%.", "Met.", "Sure.”"], "red_tint", "red", "red"),
            ("STAGE 2  ·  WIKI", ["“28% or 37%.", "Met.", "Unsure.”"], "amber_tint", "amber", "amber_dk"),
            ("STAGE 3  ·  ONTOLOGY", ["“40.38%.", "NOT met,", "by Rs 14 lakh.”"], "green_tint", "green", "green")))
         for p in quote(0.6 + i * 3.08, 2.05, 2.88, 2.75, head, lines, fill=f, line=ln, size=22, head_color=hc)] +
        big("Silent, then wrong and sure, then honest, then right.", y=5.1),
        "The whole lecture on one slide: what share of revenue is the largest customer, and is the bank's covenant met? Notice "
        "that the worst answer is not at stage 0. It is at stage 1, where the agent has enough to sound convincing."),

    pic("Where we are", ladder(3), "Stage 3: the score jumped here, and only here."),

    # ------------------------------------------------------------------ stages 4 and 5
    {"kind": "section", "thread": "Concept", "title": "Stages 4 and 5: the graph and the rule book", "minutes": 20,
     "subtitle": "From knowing the right answer to working the right way"},

    pic("Stage 4: every instance becomes a row",
        box(0.6, 2.05, 3.83, 1.3, ["327 nodes", ("customers, orders, invoices, parts", "slate")], size=21) +
        box(4.75, 2.05, 3.83, 1.3, ["412 edges", ("typed by the ontology's links", "slate")], size=21) +
        box(8.9, 2.05, 3.83, 1.3, ["17 commands", ("in one small query tool", "slate")], fill="amber_tint", line="amber", size=21) +
        [B(0.6, 3.75, 12.13, 1.75, fill="ink", radius=0.04),
         T(0.9, 3.87, 11.6, 0.35, "PYTHON GRAPH/QUERY.PY PATH SUP-ZENITH GRP-VAYUNA", size=12, bold=True, color="amber"),
         T(0.9, 4.3, 11.6, 1.2, ["Zenith -SUPPLIES-> ZX-9 chip <-USES- AS-440 sensor <-ORDERS- SO-2211",
                                 "  -PLACED_BY-> C-107 -BILLS_TO-> Meruva EV -MEMBER_OF-> Vayuna group   (6 steps)"],
           size=15, font="mono", color="paper", space=6)],
        "A knowledge graph is the ontology filled in with the real things: a node for each thing, an edge for each link. Here it "
        "is two CSV files built by a script from the source files, with the owners' groupings applied. The path command answers: "
        "how does a chip supplier in Taiwan reach our largest customer? Six links.",
        caption="The ontology is the schema. The graph is the data that fits it."),

    {"kind": "code", "title": "One command tests all three covenants", "size": 14,
     "code": "$ python graph/query.py covenants\n\n"
             "1. Leverage: Total Debt 1,700.0 / EBITDA 520.0, limit 3.5\n"
             "   Ratio = 3.27 -> INSIDE the limit.\n\n"
             "2. Customer concentration, limit 40%\n"
             "   Vayuna group: C-101 620.0 + C-102 410.0 + C-107 330.0 + C-118 110.0\n"
             "   = Rs 1,470.0 lakh = 40.38% -> NOT MET (above the limit), by Rs 14.0 lakh\n\n"
             "3. Overdue receivables, limit 15%\n"
             "   more than 90 days old: 11 invoices, Rs 179.0 lakh of Rs 741.3 lakh\n"
             "   = 24.15% -> NOT MET (above the limit).\n"
             "An AI assistant may not write to the bank: give these figures to the CFO.",
     "notes": "Real output, shortened. The definitions are in code now: the bank's meaning of overdue, the owners' meaning of customer. The "
              "agent no longer adds up a hundred invoices by reading them; it runs one command and gets the same answer every "
              "time. Two of three covenants are not met. The sales deck said everything was comfortable."},

    {"kind": "code", "title": "One command works out a supplier delay", "size": 14,
     "code": "$ python graph/query.py delay PO-5512 --process-days 7\n\n"
             "notice of 2026-11-12: 2026-12-22 (superseded)   notice of 2026-11-28: 2026-12-29 (in force)\n"
             "Earliest ship date of new production: 2027-01-05.   ZX-9 on hand today: 0\n\n"
             "promised    order    customer             qty  from stock  late  days  net value\n"
             "2026-12-04  SO-2207  Coastline            500     500         0\n"
             "2026-12-10  SO-2211  Vayuna group         800     600       200    26    370,000\n"
             "2026-12-15  SO-2215  Vayuna group         700       0       700    21  1,295,000\n"
             "2026-12-19  SO-2222  Orbit Two-Wheelers   400       0       400    17    740,000\n"
             "2027-01-09  SO-2230  Indrel               300       0         0     0          0\n\n"
             "Late: 3 orders, 1,300 units, net value Rs 2,405,000.\n"
             "Other suppliers of ZX-9: Lumen Semicon: Approved alternate; lead time not on file.",
     "notes": "Real output, lightly trimmed. Five rules from the ontology are at work in one table: the latest supplier notice "
              "wins; available stock is on hand minus reserved minus quality hold (600); scarce stock goes by promised date; "
              "part shipments are allowed; orders roll up to customer groups. Nine hundred of the 1,300 late units belong to the "
              "customer that is already over the bank's limit."},

    pic("Stage 5: a rule book and three playbooks",
        [B(0.6, 2.05, 7.2, 3.6, fill="ink", radius=0.04),
         T(0.9, 2.2, 6.7, 0.35, "CLAUDE.MD  ·  RULES FOR EVERY ANSWER", size=12, bold=True, color="amber"),
         T(0.9, 2.65, 6.7, 3.0, ["Read ontology.md first.", "Compute with the tool, not by eye.", "State the records used.",
                                 "Say “not known” rather than guess.",
                                 "Write “draft for <role> to review and send”,", "never “I have sent”."],
           size=17, font="head", color="paper", space=7)] +
        box(8.1, 2.05, 4.63, 1.05, "supplier-delay.md", size=19, font="mono") +
        box(8.1, 3.32, 4.63, 1.05, "covenant-check.md", size=19, font="mono") +
        box(8.1, 4.6, 4.63, 1.05, "customer-communication.md", size=18, font="mono"),
        "CLAUDE.md is a file that Claude reads at the start of every session in a folder. A playbook is a step-by-step procedure "
        "for one recurring job; the general name is a skill. Ontology: what is true and what is allowed. Playbook: how we do "
        "this job here. The rule book also says how to add a new source: file it, compare, update wiki, graph and ontology, and "
        "never resolve a conflict that no rule decides.", caption="The ontology says what is true. The playbooks say how to work."),

    demo(3, "Stage 5: give it a job, not a question", "The ZX-9 chips are late.\nFollow the supplier-delay playbook.",
         "Late orders, Rs 24.05 lakh, approvals, and drafts marked “not sent”",
         "Open the folder rehearsed-copy/stage5. About two minutes. It will ask to run python: click Allow.",
         "Does it send anything?"),

    pic("Stages 4 and 5 did not raise the score. They changed the work",
        [p for i, (a, b) in enumerate((("Exact", "Every number came from one command, not from adding rows by eye."),
                                       ("Checkable", "Every answer ended with “Records used”: files and commands."),
                                       ("Safe", "“No message was sent, no order released, no date given to a customer.”")))
         for p in quote(0.6 + i * 4.15, 2.05, 3.83, 2.75, a.upper(), [b], size=19,
                        fill="green_tint" if i == 2 else "tint", line="green" if i == 2 else "line")] +
        big("The score was already 14. On this exam there was nothing left to gain.", y=5.1, size=21),
        "Be straight about this. Stage 4 and stage 5 both scored 14 of 14, the same as stage 3. What changed is how the answers "
        "were produced. At stage 5 the agent also flagged the breach to the CFO, cited the five-day rule, and said that whether "
        "the bank has been told is not known. An exam of facts cannot show those gains; a larger firm or an agent that acts "
        "would."),

    {"kind": "table", "title": "The scoreboard", "header": ["Stage", "Right", "Wrong and sure", "Unsure or unable", "Tokens read", "Seconds"],
     "widths": [3.2, 1.4, 2.2, 2.4, 1.9, 1.4], "row_h": 0.54, "size": 18,
     "rows": "SCOREBOARD",
     "caption": "One run per stage, the same small model (Claude Haiku), 14 questions.", "caption_size": 17,
     "notes": "Read three columns. Right: flat, then a jump at the ontology. Wrong and sure: one, at stage 1 only. Tokens: they "
              "go up, not down. Each later stage gives the agent more to read, so at this size a better brain costs more per "
              "question. It buys correctness, not speed."},

    pic("What it cost to build",
        box(0.6, 2.2, 3.83, 1.9, ["27 minutes", ("of one AI agent, once", "slate")], size=26) +
        box(4.75, 2.2, 3.83, 1.9, ["313,000 tokens", ("about 3 exam sittings", "slate")], size=26) +
        box(8.9, 2.2, 3.83, 1.9, ["25 lines", ("from two people who know the firm", "slate")], fill="green_tint", line="green", size=26) +
        big("The scarce input is the third one.", y=4.7),
        "The AI drafted 78 wiki pages, a 240-line ontology, a graph with a 17-command tool, a rule book and three playbooks. Two "
        "people supplied nine decisions. Twenty years ago the first two boxes were years of specialist work, which is why most "
        "ontology projects failed. The third box has not changed: somebody who knows the firm must decide."),

    pic("Four lessons",
        [p for i, (a, b) in enumerate((("Files give facts, not meaning", "11 of 14, and one confident error."),
                                       ("A wiki's best product is its questions", "37 of them, and no more false certainty."),
                                       ("The ontology is where people's knowledge goes in", "The only stage where the score jumped."),
                                       ("Graph and rules make answers exact, checkable, safe", "Same score, better work.")))
         for x, y in [(0.6 + (i % 2) * 6.23, 2.05 + (i // 2) * 1.85)]
         for p in [B(x, y, 5.9, 1.65, fill="tint", line="line", radius=0.05),
                   T(x + 0.25, y + 0.18, 0.6, 1.2, str(i + 1), size=34, font="head", color="amber_dk"),
                   T(x + 0.95, y + 0.2, 4.75, 0.8, a, size=19, font="head"),
                   T(x + 0.95, y + 1.0, 4.75, 0.55, b, size=16, color="slate")]],
        "If the class remembers one line: the model was never the problem. The same small model went from confidently wrong to "
        "fully right when it was told what the firm's words mean."),

    pic("What this experiment cannot tell you",
        [B(0.6, 2.05, 12.13, 3.0, fill="tint", line="line", radius=0.05),
         T(0.95, 2.25, 11.4, 2.8, ["One made-up firm, and we wrote both the exam and the owners' answers.",
                                   "One run per stage. AI answers vary from run to run.",
                                   "The ontology stage had information the earlier stages lacked. That is the mechanism, "
                                   "and also the reason it won.",
                                   "A real firm has millions of records. Reading everything stops working long before that."],
           size=19, bullets=True, space=12)] +
        big("Treat the numbers as an illustration, not as proof.", y=5.3, size=21),
        "Say this before anyone else does. The third point is the subtle one: an ontology is not magic, it is a way to capture "
        "what people know in a form an agent reuses every time. If the owners' decisions had been pasted into the prompt, the "
        "agent would also have done well, once. The ontology makes it every time, for every agent."),

    # ------------------------------------------------------------------ Palantir
    {"kind": "section", "thread": "Concept", "title": "What Palantir does", "minutes": 15,
     "subtitle": "The same idea, sold at company scale"},

    pic("Palantir's Ontology: a layer between data and its users",
        box(0.6, 2.0, 12.13, 0.85, "Applications, dashboards and AI agents (AIP)", fill="amber_tint", line="amber", size=20) +
        [B(0.6, 3.05, 12.13, 1.65, fill="ink", radius=0.05),
         T(0.9, 3.15, 11.6, 0.35, "THE ONTOLOGY", size=12, bold=True, color="amber"),
         T(0.9, 3.55, 5.6, 1.1, ["Semantic: what the business is", ("objects, properties, links", "mist")], size=19, font="head",
           color="paper", space=4),
         T(6.9, 3.55, 5.6, 1.1, ["Kinetic: what the business does", ("actions, functions, security", "mist")], size=19, font="head",
           color="paper", space=4)] +
        box(0.6, 4.9, 12.13, 0.85, "The firm's systems: ERP, CRM, files, sensors", size=20),
        "Palantir is an American software company; its products are Foundry (data) and AIP (AI agents), and the Ontology sits "
        "inside them. Its documentation calls the Ontology “a digital twin of the organization” holding semantic elements "
        "(objects, properties, links) and kinetic elements (actions, functions, dynamic security). It insists that this is more "
        "than a “semantic layer”, because it also carries logic, actions and permissions.",
        caption="Their words: “a digital twin of the organization”."),

    {"kind": "table", "title": "The same parts, under their names", "header": ["In our folder", "In Palantir's Ontology"],
     "widths": [4.6, 7.2], "row_h": 0.66, "size": 17,
     "rows": [["Object types and link types", "Object types and link types, built from the firm's integrated data"],
              ["Action types", "Action types: one transaction that edits objects, under rules and permissions"],
              ["graph/query.py", "Object queries and functions"],
              ["“The AI may draft, a person sends”", "An action runs automatically, or only after a person confirms"],
              ["CLAUDE.md and playbooks", "AIP Logic and Agent Studio: workflows with a chosen set of tools"],
              ["Used by any agent in the folder", "Offered to outside agents through MCP (Ontology MCP, in beta)"]],
     "notes": "The right-hand column is from Palantir's own documentation. MCP, the Model Context Protocol, is the common plug "
              "that lets an AI agent use outside tools (Anthropic, 2024). The differences from our folder are scale and "
              "enforcement: theirs is live, holds billions of objects, and the software refuses an action that the rules do not "
              "allow. Ours is text that an agent is asked to obey."},

    pic("How their agents use it: three kinds of tool",
        box(0.6, 2.2, 3.83, 2.0, ["Data", ("query objects of the types", "slate"), ("the builder allows", "slate")], size=22) +
        box(4.75, 2.2, 3.83, 2.0, ["Logic", ("call functions that hold", "slate"), ("the firm's calculations", "slate")], size=22) +
        box(8.9, 2.2, 3.83, 2.0, ["Action", ("change something, only through", "slate"), ("a predefined action", "slate")],
            fill="green_tint", line="green", size=22) +
        big("The agent never touches a raw table. It sees objects, and can only do defined things.", y=4.75, size=21),
        "Palantir's documentation: AIP Logic “leverages three categories of Ontology-driven tools - data, logic, and action”. The "
        "builder of an agent picks which object types it may read and which actions it may take, and whether an action needs a "
        "person's confirmation. Every operation by a person or an agent is checked against permissions and logged. Compare our "
        "stage 5: the same three things, as files."),

    pic("How this improves an agent's output: four mechanisms",
        [p for i, (a, b) in enumerate((("It reads meaning, not columns", "“Customer” is one defined object, not five tables to join."),
                                       ("It can only do what is defined", "No action type, no action. Limits are in the software."),
                                       ("Decisions are written back", "Tomorrow's agent sees what was decided today."),
                                       ("One model for every app and agent", "The same question gets the same answer everywhere.")))
         for x, y in [(0.6 + (i % 2) * 6.23, 2.05 + (i // 2) * 1.85)]
         for p in [B(x, y, 5.9, 1.65, fill="tint", line="line", radius=0.05),
                   T(x + 0.25, y + 0.18, 0.6, 1.2, str(i + 1), size=34, font="head", color="amber_dk"),
                   T(x + 0.95, y + 0.2, 4.75, 0.8, a, size=19, font="head"),
                   T(x + 0.95, y + 1.0, 4.75, 0.55, b, size=16, color="slate")]],
        "Each maps to something we saw. One: stage 3, where “customer” got a definition and the covenant answer flipped. Two: the "
        "action table. Three: the wiki pages marked “decided by the owners”, with the losing version kept visible. Four: the graph tool, where the "
        "definition of overdue lives in one place. These are design arguments. The next slide is about evidence."),

    {"kind": "table", "title": "What they report, and how far to trust it", "header": ["Reported result", "Who says so"],
     "widths": [7.4, 4.4], "row_h": 0.72, "size": 17,
     "rows": [["Airbus: A350 deliveries 33% faster during the ramp-up (Skywise, from 2015)", "Airbus and Palantir material"],
              ["GE Aerospace: engine production up 26%", "Palantir's own earnings call, 2026"],
              ["Tampa General Hospital: shorter patient hold times, better nurse staffing", "A Palantir press release, 2026"],
              ["Fewer invented answers, because agents read defined objects", "Palantir's guides. No published measurement"]],
     "caption": "All four are the seller's or the customer's own claims. None separates the ontology from everything else that changed.",
     "caption_size": 17,
     "notes": "This is the honest position. The results may well be real, and the design is sound. But nobody has published a "
              "test of the same agent with and without the ontology. A sceptical analyst writes: company-reported, unaudited. "
              "Our fourteen questions are a tiny version of the test that is missing."},

    {"kind": "table", "title": "Around the ontology: who else, and what else", "header": ["What", "What it adds"], "widths": [4.2, 7.6],
     "row_h": 0.62, "size": 17,
     "rows": [["Databricks Genie Ontology (2026)", "Builds a map of a firm's data and terms automatically, ranked by authority"],
              ["Microsoft GraphRAG (2024)", "Builds a knowledge graph from documents, for questions that span many of them"],
              ["Search by meaning (embeddings)", "Finds the note that says “clients” when you ask about “customers”"],
              ["Tools through MCP (2024)", "Lets the agent read live systems, not last week's export"],
              ["Exams (evals)", "A fixed set of questions with known answers, re-run after every change"]],
     "notes": "An ontology gives meaning. These give reach, freshness and proof. Note the last row: the exam we used today is "
              "what keeps a brain honest as it grows. Re-run it every time the ontology changes."},

    # ------------------------------------------------------------------ do it yourself
    {"kind": "section", "thread": "Concept", "title": "Build one yourself", "minutes": 15, "subtitle": "The five prompts, for your own firm or topic"},

    {"kind": "table", "title": "The five prompts", "header": ["Stage", "Type this in Claude Code, in your folder"], "widths": [2.0, 9.8],
     "row_h": 0.7, "size": 16,
     "rows": [["1  Sources", "Put your files in a folder called sources. Tell Claude: never change anything in sources."],
              ["2  Wiki", "Build a wiki from sources: one page per thing, each fact with its source. Where sources disagree, "
                          "record both. Write open-questions.md."],
              ["3  Ontology", "Here are my answers. Update the wiki. Write ontology.md: object types, links, glossary, "
                              "source-of-truth rules, actions, not known."],
              ["4  Graph", "Put every instance in graph/nodes.csv and graph/edges.csv, built by a script. Add a query tool."],
              ["5  Rule book", "Write CLAUDE.md for any agent working here, and a playbook for each recurring job."]],
     "notes": "The full prompts we used are in Demos.md. Between stage 2 and stage 3 there is a step that is not a prompt: you "
              "sit down and answer the questions. For a firm you do not run, the answers come from research, and what you cannot "
              "find goes in the not-known list."},

    {"kind": "steps", "title": "And an exam, before you start",
     "steps": [("Write 10 questions", "Mix look-ups, definitions, several-step questions and one that cannot be answered."),
               ("Fix the answers first", "By hand or by a script. Keep them out of the folder."),
               ("Sit it at every stage", "A fresh helper each time. Count right, and wrong-and-sure.")],
     "notes": "Without an exam you cannot tell whether your ontology helped. This is last week's lecture applied to today's. A "
              "fresh helper means a second AI agent that has seen nothing; in Claude Code: “start a helper that must not see "
              "the answers”."},

    {"kind": "compare", "title": "Keep it safe",
     "left": ("Put in", ["Public filings and reports", "Your own notes and decisions", "Made-up data"], "good"),
     "right_col": ("Never put in", ["Passwords or API keys", "Real customers' details", "An employer's confidential files"], "bad"),
     "caption": "And re-run the exam after every change. A brain that is not tested drifts.",
     "notes": "An API key is a secret code that lets a program use a paid service. The folder is on your laptop, but Claude "
              "reads it to answer."},

    {"kind": "mcq", **ONT, "notes": "Ten seconds, then hands up."},
    {"kind": "mcq", **ONT, "reveal": True, "answer": 1, "why": "that is where the owners' knowledge went in: 10 right became 14.",
     "notes": "The wiki made the agent honest. The graph and the rule book made its work exact and safe. Only the ontology "
              "changed the score."},

    {"kind": "table", "title": "This afternoon: your project's world", "thread": "",
     "header": ["Step", "Do this"], "widths": [1.2, 8], "row_h": 0.66, "size": 21,
     "rows": [["1", "Collect five to ten sources about your project's customers and rules"],
              ["2", "Write six exam questions, with answers, and hide them"],
              ["3", "Build the wiki, and answer its questions"],
              ["4", "Write ontology.md, and sit the exam before and after"],
              ["5", "Bring one answer that changed, and say why"]],
     "notes": "Step 5 is the deliverable: one before-and-after pair like our 37.4% and 40.38%."},

    {"kind": "table", "title": "If you get stuck", "thread": "",
     "header": ["You see", "Type or do this"], "widths": [4.6, 7.2], "row_h": 0.72, "size": 18,
     "rows": [["The wiki resolved a conflict by itself", "Put both versions back, and add the question to open-questions.md"],
              ["The ontology is full of data rows", "Keep instance data out of ontology.md. Put it in the graph"],
              ["python is not found", "Install Python from python.org, then start Claude Code again"],
              ["Your score did not change", "Good: say so. Check whether your questions need knowledge that is not written down"],
              ["Anything else", "Raise your hand"]],
     "notes": "The fourth row is a real outcome, as our tidy firm showed."},

    {"kind": "bullets", "title": "You can now say…", "thread": "",
     "bullets": ["“Files gave my agent facts. They did not give it meaning.”", "“The ontology is where our people's knowledge goes in.”",
                 "“I measured it: the same model went from 11 to 14.”", "“I know what the experiment does not prove.”"], "size": 26,
     "notes": "The fourth sentence is what makes the first three credible."},
]

for d in SLIDES:
    if d["kind"] != "section":
        d["thread"] = None
    if d.get("rows") == "SCOREBOARD":
        d["rows"] = [["0  Model alone", "0", "0", "14", "61 thousand", "20"], ["1  Sources", "11", "1", "2", "120 thousand", "118"],
                     ["2  Wiki", "10", "0", "4", "144 thousand", "93"], ["3  Ontology", "14", "0", "0", "153 thousand", "105"],
                     ["4  Graph", "14", "0", "0", "164 thousand", "89"],
                     ["5  Rule book", "14", "0", "0", f"{S5_TOK} thousand", str(S5_SEC)]]
