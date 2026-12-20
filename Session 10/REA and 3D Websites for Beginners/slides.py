"""REA and 3D websites: study a 3D website you admire, inside the law, then make your own. For beginners (about 75 minutes).
Build with: python tools/slides/build_deck.py "Course Materials/REA and 3D Websites for Beginners"

REA is "Reverse Engineer Anything" (github.com/morluto/rea, MIT, version 7.2.0 on 20 December 2026). The study target is Bruno
Simon's 2019 portfolio (github.com/brunosimon/folio-2019, MIT, live at 2019.bruno-simon.com). igloo.inc is shown in the browser
only: its code is not published, so no REA on it. The product we build for is the Scam Spotter from the last two lectures.

One paper trail runs through the lecture and fills up one step at a time: permission, evidence, recipe, our build, record.
The legal statements were checked against the statutes and cases on 20 December 2026 (see the Sources slide and Demos.md). They
are the class rule, not legal advice: ask the university's legal office to read the slides of part 2 once.
The first version of this deck (18 December) is in Archive.
"""
SESSION = None
TITLE = "REA and 3D websites: study it, inside the law, make it yours"

WHERE = "Type this in the Claude app, Code tab"
TERMINAL = "Type this in a terminal, not in Claude"

# ---- what the rehearsal produced (20 December 2026); filled in from the real run
LIBS = [("three.js", "draws the 3D picture"), ("cannon", "physics: gravity, wheels, bumps"), ("GSAP", "smooth movement"),
        ("Howler", "sound"), ("Vite", "packs the site into small files")]
RECIPE = ["Two worlds: one moves things, the other only draws them.",
          "Keys only flip switches. The car reads the switches later.",
          "The car is an invisible box on four springs.",
          "The camera follows lazily: 15% of the gap, each frame.",
          "No real lights: colour comes from a picture of a lit ball.",
          "No real shadows: a soft dark patch under each object."]
MATCH = 0                # lines of scene.html that also appear in folio-2019/src
OUR_LINES, THEIR_LINES = 175, 6800


def T(x, y, w, h, text, **k):
    return {"t": "text", "x": x, "y": y, "w": w, "h": h, "text": text, **k}


def B(x, y, w, h, **k):
    return {"t": "box", "x": x, "y": y, "w": w, "h": h, **k}


def L(x1, y1, x2, y2, **k):
    return {"t": "line", "x1": x1, "y1": y1, "x2": x2, "y2": y2, **{"color": "amber_dk", "width": 3.5, "arrow": True, **k}}


def box(x, y, w, h, text, fill="tint", line="line", size=24, color="ink", **k):
    return [B(x, y, w, h, fill=fill, line=line, radius=0.08),
            T(x + 0.12, y, w - 0.24, h, text, size=size, color=color, align="c", anchor="middle", space=4, **k)]


def shot(x, y, w, file, ratio=0.5625):
    """A picture from the rehearsal, in a thin frame. ratio = height / width."""
    return [B(x - 0.04, y - 0.04, w + 0.08, w * ratio + 0.08, fill="line", radius=0.01), {"t": "pic", "x": x, "y": y, "w": w, "file": file}]


def say(text, y=4.9, size=24):
    return [T(0.6, y, 12.1, 0.7, text, size=size, font="head")]


def quote(y, h, lines, who):
    """Somebody else's exact words, on a dark panel."""
    return [B(0.6, y, 12.13, h, fill="ink", radius=0.04),
            T(1.0, y + 0.1, 11.3, h - 0.75, lines, size=23, font="head", color="paper", anchor="middle", space=8),
            T(1.0, y + h - 0.6, 11.3, 0.4, who, size=15, color="amber")]


def pic(title, parts, notes, caption=None, **k):
    return {"kind": "canvas", "title": title, "parts": parts, "notes": notes, **({"caption": caption} if caption else {}), **k}


def ask(title, subtitle, notes):
    return {"kind": "ask", "title": title, "subtitle": subtitle, "notes": notes}


def try_it(n, title, prompt, see, notes, watch="Click Allow when Claude asks", **k):
    return {"kind": "demo", "chip": f"Try it  ·  {n}", "title": title, "where": WHERE, "type": prompt, "watch": [watch],
            "expect": [see], "type_size": 23, "notes": f"Try it {n} in Demos.md. {notes}", **k}


def trail(done):
    """The paper trail: five steps that turn green one at a time."""
    steps = [("Permission", "the licence, read"), ("Evidence", "facts, with file and line"), ("Recipe", "ideas, in our words"),
             ("Our build", "our code, our art"), ("Record", "one dated note")]
    parts = []
    for i, (big, small) in enumerate(steps):
        x, on, now = 0.6 + i * 2.47, i < done, i == done - 1
        parts += [B(x, 2.3, 2.25, 2.0, fill="green_tint" if on else "tint", line="green" if on else "line", radius=0.08, width=3 if now else 1.5),
                  T(x, 2.4, 2.25, 0.6, "✓" if on else str(i + 1), size=26, bold=True, align="c", anchor="middle", color="green" if on else "mist"),
                  T(x, 2.95, 2.25, 0.6, big, size=22, font="head", align="c", anchor="middle", color="ink" if on else "mist"),
                  T(x + 0.1, 3.5, 2.05, 0.7, small, size=15, align="c", anchor="middle", color="slate" if on else "mist")]
    return parts


def flow():
    """The class rule: three questions. Any yes opens the door; three noes mean look only."""
    qs = ["Is its code published with a licence that allows this?", "Is it your own code?", "Did the owner say yes, in writing?"]
    parts = []
    for i, q in enumerate(qs):
        y = 1.95 + i * 1.12
        parts += box(0.6, y, 6.6, 0.86, q, size=19)
        parts += [L(7.25, y + 0.43, 7.95, y + 0.43, color="green", width=3), T(7.3, y + 0.02, 0.7, 0.35, "yes", size=14, bold=True, color="green")]
        parts += [L(3.9, y + 0.88, 3.9, y + 1.1, color="red", width=2.5), T(4.05, y + 0.82, 0.6, 0.3, "no", size=14, bold=True, color="red")]
    parts += box(8.05, 1.95, 4.68, 3.1, ["Study it with REA", ("Keep the licence notice.", "slate"), ("Write your own code.", "slate")],
                 fill="green_tint", line="green", size=23)
    parts += box(0.6, 5.31, 6.6, 0.7, "Look in the browser only. No REA.", fill="red_tint", line="red", size=20)
    return parts


IGLOO = {"title": "A founder loves the ice effect on igloo.inc. Which is safe?",
         "options": ["Run REA on igloo.inc, then change the colours", "Save the effect's file and use it in our site",
                     "Learn the technique from an open-source site, and write our own", "It is public, so anything goes"]}
NOLIC = {"title": "A 3D project on GitHub has 7,000 stars and no licence file. You may…",
         "options": ["Use it: it is public and popular", "Copy it, if you thank the author", "Read it for ideas, and ask the author before using it",
                     "Have Claude rewrite it, then use that"]}

SLIDES = [
    {"kind": "title", "title": "How was that 3D website built?", "subtitle": "Study it with REA, stay inside the law,\nthen make your own",
     "notes": "About 80 minutes. Left screen: slides. Right screen: the Claude app, Code tab, and a browser. One open-source website is "
              "studied all morning, and one paper trail fills up step by step. Read Demos.md first: it says what was and was not "
              "rehearsed, and that REA's first download is slow."},

    ask("You see a 3D website you love. How do you find out how it was made?", "And what may you do with the answer?",
        "Let two people answer. Most say: look at its code. The second question is the real subject of today."),

    pic("Two famous 3D websites. Open them with me",
        box(0.6, 2.2, 5.9, 1.9, ["igloo.inc", ("a company's website", "slate")], size=28) +
        box(6.83, 2.2, 5.9, 1.9, ["2019.bruno-simon.com", ("a designer's portfolio: drive a small car", "slate")], size=28) +
        say("We may take only one of them apart. Which one, and why?", y=4.6),
        "Open both in the browser on the right screen. Collect guesses and hold the answer: it comes in part 2. Both sites send their "
        "files to every visitor's browser, so “I can see it” does not decide it."),

    pic("By the end, you have two things",
        box(0.6, 2.2, 5.9, 2.2, ["A 3D scene", ("for your own agent", "slate")], fill="amber_tint", line="amber", size=30) +
        box(6.83, 2.2, 5.9, 2.2, ["A paper trail", ("that shows it is yours", "slate")], fill="green_tint", line="green", size=30) +
        say("Some of you will sell what you build. The second thing protects the first."),
        "Say it plainly: nothing learned today should come back to hurt a student when an investor or a lawyer looks closely."),

    pic("Five steps, in this order", trail(0) + say("Permission comes first. Always."),
        "This picture returns after each part, with one more step in green. The name for the whole trail is provenance: a record of "
        "where each part of your product came from."),

    # ------------------------------------------------------------------ 1
    {"kind": "section", "thread": "Tools", "title": "What REA can do", "minutes": 12, "subtitle": "Part 1 of 4: more than you may use"},

    pic("REA lets Claude look inside software",
        box(0.6, 2.3, 2.7, 1.7, ["You", ("ask a question", "slate")], size=22) + [L(3.4, 3.15, 3.9, 3.15)] +
        box(4.0, 2.3, 2.7, 1.7, ["Claude", ("plans, explains", "slate")], fill="amber_tint", line="amber", size=22) + [L(6.8, 3.15, 7.3, 3.15)] +
        box(7.4, 2.3, 2.7, 1.7, ["REA", ("looks inside", "slate")], fill="amber", line="amber", size=22) + [L(10.2, 3.15, 10.7, 3.15)] +
        box(10.8, 2.3, 1.93, 1.7, ["Evidence", ("file, line", "slate")], fill="green_tint", line="green", size=22) +
        say("Reverse engineering: working out how something was made, by examining it."),
        "REA is short for Reverse Engineer Anything. It is free, with an MIT licence. It connects to Claude through MCP, the standard "
        "plug for tools from the MCP lecture. Claude decides what to look at; REA does the looking."),

    {"kind": "table", "title": "What REA can open",
     "header": ["Kind of software", "For example"], "widths": [5.2, 6.9], "row_h": 0.6, "size": 20,
     "rows": [["Websites", "the scripts a site sends to your browser"], ["Desktop apps written in JavaScript", "a notes app, a chat app"],
              ["Android apps", "an .apk file"], ["Windows and Mac programs", "an .exe file, down to the processor's instructions"],
              ["Recorded network traffic", "what an app sent and received"]],
     "caption": "It can open far more than you are allowed to open.",
     "notes": "From REA's own list of supported targets. Programs for Windows and Mac need an extra tool such as Ghidra. Today we use "
              "the first row only, on one website whose owner has given permission in writing. Say the caption twice."},

    pic("Three ways REA can study a website",
        box(0.6, 2.2, 3.85, 2.3, ["Read a folder", "of its code", ("It runs nothing.", "green")], fill="green_tint", line="green", size=23) +
        box(4.74, 2.2, 3.85, 2.3, ["Read the scripts", "the site ships", ("squeezed, hard to read", "slate")], size=23) +
        box(8.88, 2.2, 3.85, 2.3, ["Watch the live site", "in Chrome", ("and save its scripts", "slate")], size=23) +
        say("Today: the first way only, on code the owner has published."),
        "The second and third ways are how REA studies a site whose code is not published: it captures the scripts and the network "
        "traffic from a real browser and can save them to disk. That is exactly the power you may only use with permission."),

    pic("An answer comes with evidence, and with gaps",
        box(0.6, 2.2, 5.9, 2.2, ["Evidence", ("“This file, this line.”", "slate")], fill="green_tint", line="green", size=28) +
        box(6.83, 2.2, 5.9, 2.2, ["Limits", ("“This is what I could not check.”", "slate")], fill="amber_tint", line="amber", size=28) +
        say("An answer without a file and a line is a guess."),
        "In our rehearsal, REA's report on the website's code listed 18 limits, and said plainly: “unavailable facts remain explicit "
        "and must not be read as absence.” That honesty is the useful part: you know what to check yourself."),

    pic("Three things REA does not do",
        box(0.6, 2.2, 3.85, 2.3, ["Check that you", "have permission"], fill="red_tint", line="red", size=24) +
        box(4.74, 2.2, 3.85, 2.3, ["Remove copy", "protection"], fill="red_tint", line="red", size=24) +
        box(8.88, 2.2, 3.85, 2.3, ["Make what it", "finds yours"], fill="red_tint", line="red", size=24) +
        say("The tool does not know the law. You must."),
        "REA's own questions page says: Can REA crack apps or remove copy protection? No. Permission and ownership are the subject of "
        "part 2."),

    pic("Where does your data go?",
        box(0.6, 2.2, 5.9, 2.2, ["REA", ("works on your own laptop", "slate"), ("uploads nothing", "green")], fill="green_tint", line="green", size=26) +
        box(6.83, 2.2, 5.9, 2.2, ["Claude", ("sends what it reads", "slate"), ("to Anthropic", "amber_dk")], fill="amber_tint", line="amber", size=26) +
        say("So never point it at confidential files."),
        "REA's questions page: “Does REA upload my app? No ... Your agent does send your questions, and what it reads to answer "
        "them, to the AI company that runs it.” A bank's internal code or a client's data must never be opened this way."),

    pic("Who makes REA?",
        box(0.6, 2.2, 3.85, 2.3, ["One developer", ("known only as “morluto”", "slate")], size=23) +
        box(4.74, 2.2, 3.85, 2.3, ["Free, MIT licence", ("first released in April 2026", "slate")], size=23) +
        box(8.88, 2.2, 3.85, 2.3, ["Three official sources", ("its GitHub page, rea.tools,", "slate"), ("the npm package rea-agents", "slate")], size=23) +
        say("An unknown maker: so we look before we install."),
        "Be honest about this. REA is very popular (about 500,000 stars on GitHub on 20 December 2026), but no company or named "
        "person stands behind it. Its own site says there is no REA .exe to download, and that any other download or a similarly "
        "named copy is unofficial. In part 3 we ask it to show its plan before it changes anything."),

    ask("REA's website shows it taking apart Notion's app. So may you?", "Hands up for yes. Hands up for no.",
        "No. An example on a tool's website is not permission. Three of REA's own showcases examine other companies' software "
        "(Notion's desktop app and two old games), and the pages state no permission. The next slide is what REA itself says."),

    pic("What REA's own disclaimer says",
        quote(1.95, 4.0, ["“Public availability of software ... does not by itself establish permission.”", "",
                           "“Obtaining ... an analysis report does not grant rights to the original program.”"],
              "REA, DISCLAIMER.md, read on 20 December 2026"),
        "Two sentences from the tool's own disclaimer. It also says: “You are responsible for obtaining any required authorization "
        "and for complying with applicable laws, license agreements and terms of service.” The maker passes the responsibility to "
        "you. So we need to know the rules."),

    # ------------------------------------------------------------------ 2
    {"kind": "section", "thread": "Concept", "title": "What the law allows", "minutes": 22, "subtitle": "Part 2 of 4: permission first"},

    pic("Why this matters to you, not only to lawyers",
        box(0.6, 2.2, 3.85, 2.2, ["Today", ("you copy a few files", "slate"), ("“just to try it”", "slate")], size=24) +
        box(4.74, 2.2, 3.85, 2.2, ["Expo week", ("an email arrives:", "slate"), ("your site is taken down", "red")], fill="amber_tint", line="amber", size=24) +
        box(8.88, 2.2, 3.85, 2.2, ["Next year", ("an investor asks where", "slate"), ("your code came from", "red")], fill="red_tint", line="red", size=24) +
        say("It costs two minutes to get right today."),
        "The check an investor or a buyer makes before putting money in is called due diligence. A copied file found then can cost the "
        "deal. Keep the tone calm: the aim is good habits, not fear.",
        caption="This is our class rule, not legal advice."),

    pic("A real case: the Wordle copies, 2024",
        box(0.6, 2.2, 3.6, 2.0, ["The New York Times", ("owns the game Wordle", "slate")], size=22) + [L(4.3, 3.2, 4.9, 3.2)] +
        box(5.0, 2.2, 3.6, 2.0, ["One notice", ("sent to GitHub", "slate")], fill="amber_tint", line="amber", size=22) + [L(8.7, 3.2, 9.3, 3.2)] +
        box(9.4, 2.2, 3.33, 2.0, ["One copy and about", "1,900 copies of it", ("taken down", "red")], fill="red_tint", line="red", size=22) +
        say("No court. The likeliest trouble is your work disappearing."),
        "A takedown notice is a letter from an owner to the company that hosts your code or site. Under American law the host keeps "
        "its own protection only if it removes the material quickly, so it does. GitHub disables the repository; Vercel disables the "
        "site. An Indian example: Himalaya Drug Company v. Sumit (Delhi High Court, 2005), where copying a website's content cost "
        "about Rs 16 lakh."),

    pic("Ideas are free. Expression is owned",
        box(0.6, 2.0, 5.9, 2.9, ["Free to learn", ("how it works", "slate"), ("the technique", "slate"), ("which free libraries it uses", "slate")],
            fill="green_tint", line="green", size=24) +
        box(6.83, 2.0, 5.9, 2.9, ["Owned by somebody", ("the code", "slate"), ("the 3D models, pictures, sounds, fonts", "slate"),
                                  ("the name, the logo, the distinctive look", "slate")], fill="red_tint", line="red", size=24),
        "Copyright is the law that protects creative work, including code. Indian law treats a computer program as a literary work, "
        "and the Supreme Court said in R.G. Anand v. Delux Films (1978) that there is no copyright in an idea. Careful: patents, trade "
        "marks and contracts can protect other things, and a near-identical look can still infringe. A bank may learn from a rival's "
        "loan product; it may not photocopy the rival's brochure.",
        caption="Copyright protects how something is written or made, not the idea behind it."),

    pic("Public is not the same as free",
        box(0.6, 2.2, 5.9, 2.2, ["A public website", ("Its files reach your browser", "slate"), ("so that you can view it. No more.", "slate")], size=24) +
        box(6.83, 2.2, 5.9, 2.2, ["Open source", ("public code, plus a licence", "slate"), ("that says what you may do", "slate")],
            fill="green_tint", line="green", size=24) +
        say("No licence file means: look, but do not use."),
        "A licence is the owner's written permission, with its conditions. GitHub's own guide: without a licence, “no one may "
        "reproduce, distribute, or create derivative works from your work.”"),

    {"kind": "table", "title": "Five ways to get into trouble",
     "header": ["What you do", "The law", "What can happen"], "widths": [4.6, 3.5, 4.0], "row_h": 0.66, "size": 18,
     "rows": [["Copy their code or their art", "Copyright", "Takedown, damages"],
              ["Break terms that you agreed to", "Contract", "A claim against you"],
              ["Break a digital lock in order to copy", "Copyright Act, s.65A", "Prison up to 2 years, and a fine"],
              ["Take files from a system without permission", "IT Act, s.43 and s.66", "Compensation; prison if dishonest"],
              ["Copy their name, logo or look", "Trade marks, passing off", "A court order, damages"]],
     "notes": "Row 1: copying knowingly is also a crime (Copyright Act s.63). Row 2: whether a website's “no reverse engineering” "
              "terms are binding has not been tested in Indian courts; American courts have enforced such terms when the user clicked "
              "“I agree” (Davidson v. Jung, 2005). Row 3: a digital lock is a login, a paywall or encryption; the offence needs the "
              "intention to infringe. Row 4: s.43 covers anyone who “downloads, copies or extracts any data” from a computer system "
              "“without permission of the owner”; whether that reaches saving a public website's files to reuse them is untested, so "
              "we do not do it. Row 5: passing off means dressing your product up as somebody else's.",
     "caption": "This is our class rule, not legal advice."},

    pic("What Indian law does allow",
        box(0.6, 2.2, 5.9, 2.2, ["You may", ("watch and test a running program", "slate"), ("to learn its ideas", "slate")],
            fill="green_tint", line="green", size=24) +
        box(6.83, 2.2, 5.9, 2.2, ["You may not", ("reuse its code, or its models,", "slate"), ("pictures, text or music", "slate")],
            fill="red_tint", line="red", size=24) +
        say("The law is greyer than our class rule. Our rule is stricter, on purpose."),
        "Copyright Act s.52(1)(ac): a lawful user may observe, study or test how a program functions “to determine the ideas and "
        "principles” behind it, while using it for the purpose it was supplied for. This covers programs only: there is no such "
        "exception for a site's 3D models, pictures, text, fonts or music. Students do not need to walk the grey area; the class rule "
        "keeps them well away from it."),

    pic("“Claude rewrote it, so it is mine.” No",
        box(0.6, 2.3, 3.6, 1.9, ["Their code"], size=26) + [L(4.3, 3.25, 4.9, 3.25)] +
        box(5.0, 2.3, 3.6, 1.9, ["An AI rewrites it"], fill="amber_tint", line="amber", size=26) + [L(8.7, 3.25, 9.3, 3.25)] +
        box(9.4, 2.3, 3.33, 1.9, ["Still an adaptation", "of their code"], fill="red_tint", line="red", size=24) +
        say("Changing the words, the language or the colours does not change the owner."),
        "The owner's rights include making any translation or adaptation of the work (Copyright Act s.14). No law or guidance says "
        "that an AI rewrite is free of the original's copyright. This is the newest wrong idea, and the most tempting one."),

    {"kind": "table", "title": "Licences in one table",
     "header": ["Licence", "You may", "You must"], "widths": [3.2, 4.0, 4.9], "row_h": 0.6, "size": 18,
     "rows": [["MIT, BSD", "Use, change and sell it", "Keep the copyright notice"],
              ["Apache 2.0", "Use, change and sell it", "Keep the notice; say what you changed"],
              ["GPL", "Use and change it", "Share your code if you share your app"],
              ["AGPL", "Use and change it", "Share your code, even for a website"],
              ["CC BY-NC (often on art)", "Use it, but not for business", "Credit the author"],
              ["No licence", "Look at it", "Ask the author before using it"]],
     "caption": "Check every model, picture, font and sound separately.",
     "notes": "MIT, BSD and Apache are called permissive licences: prefer them for a product you will sell. GPL and AGPL are called "
              "copyleft: they pass their conditions on to your own code. CC BY-NC is a Creative Commons licence that forbids commercial "
              "use; it appears on some 3D models inside projects whose code is MIT."},

    pic("Our class rule: three questions", flow(),
        "Walk it twice. igloo.inc: its code is not published, it is not ours, and nobody has written yes, so: the browser only. "
        "Bruno Simon's 2019 site: published under the MIT licence, so yes. “It is in my browser” is not permission.",
        caption="Not sure? Then the answer is no, until you have asked."),

    {"kind": "before_after", "title": "igloo.inc and Bruno Simon's site",
     "before_head": "igloo.inc: look only", "after_head": "folio-2019: study it",
     "before": ["Owner:    Igloo, Inc.", "Code:     not published", "Licence:  none", "Terms:    none found", "          “Rights Reserved”"],
     "after": ["Owner:    Bruno Simon", "Code:     on GitHub", "Licence:  MIT", "", "Keep his notice."],
     "change": "A published licence.", "so_what": "The same curiosity, with no legal question.",
     "notes": "Checked on 20 December 2026. igloo.inc is the website of the company behind Pudgy Penguins; we found no terms page and "
              "no published code, only the words “Rights Reserved”. No terms does not mean permission: it means the ordinary law "
              "applies. Both sites are built with the same free libraries, three.js and GSAP, so the techniques can be learned from the "
              "open one."},

    pic("You love a site that is not open. Three things you may do",
        box(0.6, 2.1, 3.85, 2.3, ["Look", ("as any visitor does.", "slate"), ("Write the ideas down", "slate"), ("in your own words", "slate")],
            fill="green_tint", line="green", size=23) +
        box(4.74, 2.1, 3.85, 2.3, ["Learn", ("the same technique", "slate"), ("from an open-source site", "slate")],
            fill="green_tint", line="green", size=23) +
        box(8.88, 2.1, 3.85, 2.3, ["Ask", ("the owner, by email.", "slate"), ("Keep the reply", "slate")], fill="green_tint", line="green", size=23) +
        box(0.6, 4.75, 12.13, 0.8, "Not: REA on it, saving its files, or using its pictures.", fill="red_tint", line="red", size=22),
        "This is the honest answer to “but I want my site to feel like igloo.inc”. Mood, pacing and structure are ideas: note them, "
        "then build them from techniques you learned legally. Many owners do answer a polite email."),

    pic("Even an open licence has traps",
        box(0.6, 2.2, 3.85, 2.2, ["Brands inside", ("a Tesla Cybertruck,", "slate"), ("award trophies", "slate")], size=23) +
        box(4.74, 2.2, 3.85, 2.2, ["Art with other terms", ("a model marked", "slate"), ("“non-commercial”", "slate")], size=23) +
        box(8.88, 2.2, 3.85, 2.2, ["Things not theirs to give", ("an anime wallpaper,", "slate"), ("music from YouTube", "slate")], size=23) +
        say("Take the technique. Replace every model, picture and sound."),
        "All real, found on 20 December 2026. The Cybertruck and the trophies are inside folio-2019, which is MIT: Bruno Simon can "
        "license his code, but not Tesla's design or an award's logo. A name or logo that a company owns is a trade mark. The "
        "non-commercial model is in the three.js examples; the wallpaper and the music are in another MIT portfolio."),

    {"kind": "table", "title": "Famous, public, and not yours to use",
     "header": ["Project on GitHub", "What we found"], "widths": [5.6, 6.5], "row_h": 0.6, "size": 19,
     "rows": [["My Room in 3D (4,500 stars)", "No licence file"],
              ["The ramen shop portfolio (1,000 stars)", "No licence file"],
              ["A 3D developer portfolio (7,100 stars)", "No licence file"],
              ["basement.studio's website", "No licence file; marked private"],
              ["igloo.inc, Lusion, Active Theory", "Site code not published"]],
     "caption": "Stars are not a licence. Open the licence file and read its first line.",
     "notes": "Checked on 20 December 2026: brunosimon/my-room-in-3d, enderh3art/Ramen-Shop, "
              "adrianhajdin/project_3D_developer_portfolio and basementstudio/website-2k25. Thousands of people have copied these. "
              "That does not make it allowed."},

    {"kind": "mcq", **IGLOO, "notes": "Ten seconds, then hands up."},
    {"kind": "mcq", **IGLOO, "reveal": True, "answer": 2,
     "why": "the technique is free to learn. Their files are not, and new colours on their effect are still their effect.",
     "notes": "If somebody argues for D, ask: would you say that to an investor's lawyer?"},
    {"kind": "mcq", **NOLIC, "notes": "Ten seconds, then hands up."},
    {"kind": "mcq", **NOLIC, "reveal": True, "answer": 2,
     "why": "no licence means all rights are kept. Thanks are polite, not permission, and an AI rewrite is still their work.",
     "notes": "A short email to the author, kept with your notes, can turn no into yes, in writing."},

    {"kind": "bullets", "title": "Ask a person before you…",
     "bullets": ["Launch, charge money or pitch to investors", "Use anything with GPL, AGPL or no licence",
                 "Answer any letter or email about copying", "Study anything behind a login or a paywall"], "size": 24,
     "callout": ("Who to ask", "Your instructor first. Then the university's legal office."),
     "notes": "Asking early is free. Asking after a letter arrives is expensive. Write the question down, with the link."},

    # ------------------------------------------------------------------ 3
    {"kind": "section", "thread": "Claude Code", "title": "Study an open site with REA", "minutes": 22, "subtitle": "Part 3 of 4: evidence"},

    {"kind": "steps", "title": "Get ready: open a terminal",
     "steps": [("Windows", "Start menu. Type PowerShell. Press Enter."), ("Mac", "Cmd + Space. Type Terminal. Press Enter."),
               ("Check", "Type node -v and press Enter. You should see v22 or higher.")],
     "caption": "A terminal is the window where you type commands. We install REA there, once.",
     "notes": "REA is installed from an ordinary terminal, not from inside the Claude app: on Windows, the Store version of the app "
              "keeps downloads in its own private storage, and REA then refuses to set itself up. If node -v shows an error, install "
              "Node.js from nodejs.org first. See Demos.md: do this before class, because the first download is slow."},

    try_it(1, "Look before you install",
           "npx -y rea-agents@latest setup --client claude_code --dry-run",
           "A plan. Nothing has changed yet", "A dry run is a rehearsal: show, but do not do. The first time, REA has to download "
           "itself, and that took about six minutes on our laptop. The plan is long: look only for the two names on the next slide.",
           watch="The first download is slow: wait", where=TERMINAL, type_size=21),

    pic("The plan: two changes, and a backup",
        box(0.6, 2.2, 3.85, 2.2, ["A tool connection", ("called rea", "slate")], size=24) +
        box(4.74, 2.2, 3.85, 2.2, ["An instructions folder", ("reverse-engineer-anything", "slate")], size=24) +
        box(8.88, 2.2, 3.85, 2.2, ["A backup", ("of your old settings", "slate")], fill="green_tint", line="green", size=24) +
        say("If the plan wants to install anything else, stop and ask."),
        "From REA's installation guide: setup writes the entry mcpServers.rea in the file .claude.json in your home folder, installs a "
        "skill folder called reverse-engineer-anything, and keeps a backup. The plan also lists tools such as Ghidra as missing: that "
        "is fine, they are for other kinds of program. On a Mac it may offer a tool called Hopper: say no."),

    try_it(2, "Install REA",
           "npx -y rea-agents@latest setup --client claude_code --yes",
           "The same two changes, done", "About a minute. Then close the Claude app fully and open it again, so that it loads the new "
           "tool. To remove REA later: npx -y rea-agents@latest uninstall.", watch="Then close and reopen the Claude app",
           where=TERMINAL, type_size=21),

    {"kind": "steps", "title": "Now open an empty folder in Claude",
     "steps": [("Open", "the Claude app"), ("Click", "the Code tab"), ("Choose", "a new, empty folder: practice-rea")],
     "caption": "Windows: C:\\dev\\practice-rea      Mac: dev/practice-rea in your home folder",
     "notes": "Slowly, on the right screen. Wait until every hand is up for done."},

    try_it(3, "Get the website's code, and read its licence",
           "Copy github.com/brunosimon/folio-2019 into this folder.\nShow me the first three lines of its licence file.",
           "“MIT License. Copyright (c) 2019 Bruno SIMON”", "About a minute: 389 files, 138 MB. Point at the licence before anything "
           "else: permission before curiosity.", watch="Read the licence aloud"),

    pic("Step 1 is done: permission", trail(1) + say("We read the licence ourselves. We did not take anybody's word for it."),
        "MIT lets us use, change and sell his code, if we keep his copyright notice. We will not even need that: we take only the ideas."),

    pic("Ask small questions",
        box(0.6, 2.2, 5.9, 2.2, ["One big question", ("“Explain this whole website.”", "slate"), ("slow, long, unchecked", "red")], size=24) +
        box(6.83, 2.2, 5.9, 2.2, ["Three small questions", ("“How does the car move?”", "slate"), ("quick, short, checkable", "green")],
            fill="green_tint", line="green", size=24) +
        say("A narrow question is faster, cheaper and easier to check."),
        "The site has about 6,800 lines of its own code in 45 files. We point REA at that folder only, called src, and not at the big "
        "library files beside it: in rehearsal that made the first answer much faster."),

    try_it(4, "Question 1: what is it built with?",
           "Use REA to study folio-2019/src. Only read it.\nWhat is this website built with?\n"
           "One line for each library, with the file that shows it.",
           "Five libraries, one line each", "The first question is the slowest, because REA reads the whole folder once.",
           watch="Claude asks to use REA: click Allow"),

    pic("Built from five free libraries",
        [p for i, (name, job) in enumerate(LIBS)
         for p in (B(0.6, 1.95 + i * 0.78, 12.13, 0.68, fill="tint", line="line", radius=0.08),
                   T(0.9, 1.95 + i * 0.78, 3.2, 0.68, name, size=22, font="head", anchor="middle"),
                   T(4.2, 1.95 + i * 0.78, 8.3, 0.68, job, size=20, color="slate", anchor="middle"))],
        "From the file package.json, which lists what a project is built with. A library is code that somebody else wrote and shares. "
        "three.js, cannon and Howler are MIT. GSAP is free to use, also in business, under its own licence, but it is not open source. "
        "igloo.inc is built with three.js and GSAP too.",
        caption="A mystery became five named libraries that you may use too."),

    try_it(5, "Question 2: how does the car move?",
           "How does the car move, and how does the camera follow it?\nName the files and the lines. Under 10 lines.",
           "Keys, then physics, then the picture", "The same session. Faster now: REA has already read the folder.",
           watch="Each fact has a file and a line"),

    pic("An invisible car does the driving",
        box(0.6, 2.3, 2.8, 1.8, ["Your keys", ("Controls.js", "slate")], size=22) + [L(3.5, 3.2, 3.95, 3.2)] +
        box(4.05, 2.3, 2.8, 1.8, ["Physics", ("an invisible car", "slate")], fill="amber_tint", line="amber", size=22) + [L(6.95, 3.2, 7.4, 3.2)] +
        box(7.5, 2.3, 2.5, 1.8, ["The picture", ("copies its place", "slate")], size=22) + [L(10.1, 3.2, 10.55, 3.2)] +
        box(10.65, 2.3, 2.08, 1.8, ["Camera", ("follows softly", "slate")], fill="green_tint", line="green", size=22) +
        say("Each frame, the camera moves 15% of the way to the car."),
        "Read from the code: Controls.js reads the arrow keys; Physics.js builds an invisible vehicle with gravity and four wheels; "
        "Car.js copies that vehicle's position onto the 3D model every frame; Camera.js moves part of the way each frame (easing "
        "0.15). Moving part of the way each frame is called easing: it is why the camera feels smooth."),

    ask("Guess: how many lights and shadows does this scene use?", "It looks softly lit, with a shadow under everything. Write a number.",
        "Take a few guesses: 3? 10? The answer is zero, and zero."),

    try_it(6, "Question 3: why does it look so soft?",
           "How many real lights and real shadows does the scene use?\nHow does it fake the look? Under 10 lines.",
           "No lights. No real shadows", "The same session.", watch="Look for the word matcap"),

    pic("Zero lights. Zero real shadows",
        box(0.6, 2.2, 5.9, 2.2, ["Colour", ("from a small picture", "slate"), ("of a lit ball", "slate")], fill="amber_tint", line="amber", size=26) +
        box(6.83, 2.2, 5.9, 2.2, ["Shadows", ("a soft dark shape,", "slate"), ("drawn under each object", "slate")], fill="amber_tint", line="amber", size=26) +
        say("Faking the light is why it runs on an ordinary phone."),
        "The small picture is called a matcap, short for material capture: the computer looks up each surface's colour in it by the way "
        "the surface faces. Read from the code: no lights anywhere in src; Materials.js loads one matcap for each colour; Shadows.js "
        "draws the dark shapes. This is the biggest idea of the hour, and it is an idea, so it is free."),

    pic("Who did what? An honest count",
        box(0.6, 2.1, 5.9, 2.5, ["REA", ("read 46 files in under a minute", "slate"), ("listed every outside library", "slate"),
                                 ("said what it could not prove", "slate")], fill="amber_tint", line="amber", size=23) +
        box(6.83, 2.1, 5.9, 2.5, ["Claude", ("opened the files", "slate"), ("found the lines", "slate"), ("explained how it works", "slate")],
            size=23) +
        say("On published code, Claude can do much of this alone."),
        "From our rehearsal, told straight. REA gave the map: which files, which outside libraries, what it could not prove. The "
        "answers to questions 2 and 3 came from Claude reading the files that the map pointed to. REA matters most on code that is "
        "squeezed or hidden, and that is usually the code you may not open. So the legal part of this lecture matters more than "
        "the tool."),

    pic("Step 2 is done: evidence", trail(2) + say("Three answers, each with a file and a line."),
        "Ask one student to repeat one fact and where it came from."),

    # ------------------------------------------------------------------ 4
    {"kind": "section", "thread": "Claude Code", "title": "Make it yours", "minutes": 20, "subtitle": "Part 4 of 4: your agent, your code, your record"},

    pic("A clean room",
        box(0.6, 2.2, 5.3, 2.3, ["Session 1", ("reads their code", "slate"), ("writes down ideas only", "slate")], size=24) +
        [B(6.42, 1.95, 0.5, 2.8, fill="ink", radius=0.02), T(6.02, 4.8, 1.3, 0.4, "the wall", size=15, color="slate", align="c")] +
        box(7.43, 2.2, 5.3, 2.3, ["Session 2", ("never sees their code", "slate"), ("builds from the ideas", "slate")],
            fill="green_tint", line="green", size=24) +
        say("Strong evidence that you did not copy. Not a guarantee.", y=5.2),
        "Clean-room design is how Compaq and Phoenix lawfully built computers compatible with IBM's in 1984: one team wrote down what "
        "the original did, and a second team that had never seen its code wrote new code. An AI that has read the original is not a "
        "clean team, which is why we start a new session. With an MIT site we are allowed to reuse the code anyway; we practise the "
        "habit for the day the licence is stricter."),

    try_it(7, "Write the recipe",
           "Write blueprint.md: the ideas we learned, in our own words.\nNo code and no file names from the site.\n"
           "At the top: the site, its licence and today's date.",
           "A short page of plain English", "About 20 seconds. Read it aloud: it must contain no code.", watch="No code in it. That is the point"),

    pic("Our recipe: six ideas, no code",
        [B(0.6, 1.9, 12.13, 4.15, fill="ink", radius=0.04)] +
        [p for i, line in enumerate(RECIPE)
         for p in (T(0.95, 2.03 + i * 0.65, 0.6, 0.62, str(i + 1), size=24, font="head", color="amber", anchor="middle"),
                   T(1.6, 2.03 + i * 0.65, 10.8, 0.62, line, size=21, font="head", color="paper", anchor="middle"))],
        "Shortened from the rehearsal's blueprint.md. Six ideas, and not one line of Bruno Simon's code. This page is what crosses the "
        "wall. The helper also wrote two looser ideas that it had not checked in the code; we cut them. Check your recipe the same "
        "way."),

    pic("Step 3 is done: the recipe", trail(3) + say("Ideas only. This is the page that crosses the wall."),
        "Next: a new session that has never seen the website's code."),

    {"kind": "steps", "title": "Build the wall: a new folder, a new session",
     "steps": [("Type", "Make a folder mine.\nCopy blueprint.md into it.".split("\n")), ("New session", "Click + for a new session"),
               ("Choose", "the folder mine, inside practice-rea")],
     "caption": "The new session can see blueprint.md. It cannot see folio-2019.",
     "notes": "The first step is typed in the old session. The new session opens the folder mine only, so the website's code is on the "
              "other side of the wall."},

    try_it(8, "Build our own scene",
           "Read blueprint.md. Build scene.html with three.js: our own code.\n"
           "Text messages float over a dark floor. I steer a lens with arrow keys.\n"
           "Under the lens, scams turn red and safe messages turn green.",
           "A new file: scene.html. Double-click it", "About two minutes. Every student's scene looks different. If it is blank, type: The "
           "page is blank. Find out why and fix it.", watch="Steer with the arrow keys", type_size=20),

    {"kind": "before_after", "title": "Same ideas. Nothing else in common", "after_img": "shots/ours.png",
     "before": ["2019.bruno-simon.com", "", "a small car on an", "orange floor,", "toys and trophies,", "his own projects"],
     "before_head": "Theirs: a car", "after_head": "Ours: a lens over text messages",
     "change": "Everything you can see.", "so_what": "Only the ideas are shared.",
     "notes": "Right: the rehearsal's real scene.html for the Scam Spotter, with the lens over a safe message. Open "
              "2019.bruno-simon.com and ours side by side on the right screen. Ours used five of the six ideas: no physics, because "
              "a lens does not need wheels."},

    ask("Your agent: what floats, and what does the visitor steer?", "One minute with your team. Then tell the room.",
        "A loan checker: applications float, a stamp is steered. A fraud agent: payments float, a torch is steered. The recipe stays "
        "the same; the subject is theirs. This is the afternoon's work."),

    pic("Step 4 is done: our build", trail(4) + say("Now prove it."),
        "A claim that the code is ours is worth more with a check behind it."),

    try_it(9, "Prove it: compare the two",
           "Compare mine/scene.html with the code in folio-2019/src.\nList every line that matches, and count them.",
           "A count of matching lines", "Typed in the FIRST session, in practice-rea, which can see both. A similarity check is evidence, "
           "not a legal clearance.", watch="Type this in the first session"),

    pic("Our result: 15 matches, none of them real",
        box(0.6, 2.2, 3.85, 2.2, ["9", ("page tags, such as", "slate"), ("<body> and </html>", "slate")], size=24) +
        box(4.74, 2.2, 3.85, 2.2, ["6", ("lines that are only", "slate"), ("a closing bracket: }", "slate")], size=24) +
        box(8.88, 2.2, 3.85, 2.2, ["0", ("matching lines longer", "slate"), ("than 20 letters", "slate")], fill="green_tint", line="green", size=24) +
        say("It finds copied lines. It cannot find copied ideas, or reworded code."),
        "The rehearsal's real result: 165 lines of ours were compared with every code file of the site. The 15 matches are lines that "
        "every web page has. None of the site's own numbers or effect code appeared in ours. Be exact about what this proves: it "
        "supports that the work is ours; it is not a legal clearance."),

    try_it(10, "Write the record",
           "Write mine/docs/decisions/0001-3d-scene.md:\nthe source, its licence, what we learned,\nwhat is ours, and today's date.",
           "One short, dated note", "About 15 seconds. A decision record is a short dated note about one choice. One record for each "
           "outside source, kept with the project. We copied no code, so there is no licence notice to carry; if you ever do copy "
           "MIT code, its copyright notice must travel with it.", watch="Two minutes now, weeks saved later"),

    pic("The paper trail is complete", trail(5) + say("When an investor asks where it came from, you open one folder."),
        "Licence read, facts with evidence, a recipe with no code, our own build, a comparison and a dated record."),

    {"kind": "stats", "title": "Theirs and ours, in numbers",
     "stats": [("6", "ideas learned, each written down"), (str(MATCH), "real lines of their code in ours"), (str(OUR_LINES), f"lines of our own code; theirs has about {THEIR_LINES:,}")],
     "big": 54, "caption": "Learn the idea. Write your own. Keep the record.",
     "notes": "From the rehearsal. Our scene is one file of 175 lines (8 KB) that we wrote, plus the free library three.js. A line "
              "count is not a legal test; the point is that nothing was carried across."},

    pic("One target is always allowed: your own site",
        box(0.6, 2.2, 3.6, 2.0, ["Your website", ("as visitors receive it", "slate")], size=23) + [L(4.3, 3.2, 4.9, 3.2)] +
        box(5.0, 2.2, 3.6, 2.0, ["REA", ("looks inside", "slate")], fill="amber", line="amber", size=23) + [L(8.7, 3.2, 9.3, 3.2)] +
        box(9.4, 2.2, 3.33, 2.0, ["What does it", "give away?"], fill="green_tint", line="green", size=23) +
        say("A stranger can do this to your site. Do it first."),
        "Not tried in our rehearsal: a pointer for teams that want more. REA has a command for exactly this, called "
        "audit-release-exposure. Look for secret keys, private addresses and comments that you did not mean to publish. Everything "
        "you ship to a browser can be read by anybody."),

    {"kind": "table", "title": "A menu: open 3D sites that you may study",
     "header": ["Site", "Licence", "Take care"], "widths": [4.6, 2.3, 5.2], "row_h": 0.6, "size": 18,
     "rows": [["pmndrs racing game", "MIT", "The cleanest: its art is free too"],
              ["Bruno Simon's 2019 portfolio", "MIT", "Replace the car, trophies and logos"],
              ["The three.js examples", "MIT", "Check each model's own licence"],
              ["Codrops: Breaking Glass", "MIT", "Small: one effect on a web page"],
              ["Codrops: Cinema Seat Preview", "MIT", "Credit the film it uses"],
              ["Henry Heffernan's 3D desk", "MIT", "Code only; the inner screen is unlicensed"]],
     "caption": "Read the licence file yourself before you start. Things change.",
     "notes": "Checked on 20 December 2026: pmndrs/racing-game, brunosimon/folio-2019, mrdoob/three.js, "
              "codrops/BreakingGlassTransitions, codrops/CinemaSeatPreview and henryjeff/portfolio-website. Every one of them still "
              "needs the three questions and a record."},

    {"kind": "table", "title": "This afternoon: do it for your own agent",
     "header": ["Step", "Do this"], "widths": [1.2, 9.5], "row_h": 0.64, "size": 21,
     "rows": [["1", "Pick one site from the menu. Read its licence file"], ["2", "Ask REA three small questions"],
              ["3", "Write the recipe: ideas only, no code"], ["4", "In a new session, build the scene for your agent"],
              ["5", "Compare, write the record, and put the scene on your website"]],
     "notes": "Teams hand in the scene, blueprint.md and the decision record. A site that is not on the menu needs the instructor's "
              "yes first."},

    {"kind": "table", "title": "If you get stuck",
     "header": ["You see", "Type or do this"], "widths": [4.9, 7.2], "row_h": 0.48, "size": 17,
     "rows": [["An answer takes more than 5 minutes", "Press Esc. Ask a smaller question"],
              ["Setup says “needs human”", "Run it in a terminal, not inside Claude"],
              ["REA will not install today", "Leave out “Use REA to”. Claude reads the files"],
              ["Claude wants to run the website's code", "Click Deny. Type: Only read the files."],
              ["Your scene is blank", "The page is blank. Find out why and fix it."],
              ["The compare finds matching lines", "Rewrite those lines in your own way."],
              ["You are not sure that you may study a site", "Do not open it. Ask your instructor"],
              ["Anything else", "Raise your hand"]],
     "notes": "To remove REA later: npx -y rea-agents@latest uninstall, then start a new session."},

    {"kind": "bullets", "title": "You can now say…",
     "bullets": ["“We learned the technique from an open-source site.”", "“We read its licence first.”",
                 "“Our code and our art are our own.”", "“Here is the record.”"], "size": 28,
     "notes": "These four sentences are what an investor's lawyer wants to hear. Ask two students to say them about their own project."},

    {"kind": "table", "title": "Sources",
     "header": ["What", "Where"], "widths": [5.0, 7.1], "row_h": 0.46, "size": 14,
     "rows": [["REA, its disclaimer and its guides", "github.com/morluto/rea, rea.tools"],
              ["The study site (MIT)", "github.com/brunosimon/folio-2019"],
              ["Copyright Act 1957: s.14, s.52(1), s.63, s.65A", "copyright.gov.in"],
              ["Information Technology Act 2000: s.43, s.66", "indiacode.nic.in"],
              ["R.G. Anand v. Delux Films; Himalaya Drug Co. v. Sumit", "indiankanoon.org"],
              ["The Wordle takedown notice, 2024", "github.com/github/dmca"],
              ["No licence means no permission", "docs.github.com, choosealicense.com"],
              ["Reverse engineering, in plain words", "eff.org/issues/coders/reverse-engineering-faq"]],
     "caption": "Checked on 20 December 2026. Not legal advice.",
     "notes": "Ask the university's legal office to read part 2 once before the class."},
]

for d in SLIDES:                                  # no topic labels on the slides: less to read
    if d["kind"] != "section":
        d["thread"] = None
