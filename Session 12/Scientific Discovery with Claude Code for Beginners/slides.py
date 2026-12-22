"""Agents that discover: Claude Code for scientific discovery. For beginners (about 60 to 70 minutes).
Build with: python tools/slides/build_deck.py "Course Materials/Scientific Discovery with Claude Code for Beginners"

One loop runs through the hour: guess many, test with a judge, keep and vary, check on new data, ask whether it is new.
Demo 1: a Haiku helper works out a law from six rows of disguised data and predicts two rows it has never seen (the rows
are planets; the law is Kepler's third). Demo 2: an open problem, where to put five bank branches in a made-up district,
scored at every stage; then the rules are changed, the result is repeated on a second district, and the web is searched to
see whether the idea is new.

Every number on the slides is from a rehearsal on 21 December 2026 (see Demos.md and rehearsed-copy). The facts about
real discoveries were checked on the same day (see the Sources slide); several of the newest claims are still being checked
by other scientists, and the notes say so.
"""
SESSION = None
TITLE = "Agents that discover: Claude Code for science"

WHERE = "Type this in the Claude app, Code tab"

# ---- the rehearsal's real results (21 December 2026)
MYSTERY = [("A", "2.83", "9.9"), ("B", "5.28", "25.2"), ("C", "7.30", "41.0"), ("D", "11.13", "77.1"), ("E", "37.98", "486.3"),
           ("F", "69.62", "1207.7")]
FITS = [["A straight line", "y = 17.86x - 91.4", "513%"], ["A square curve", "y = 0.139x² + 7.96x - 21.2", "75%"],
        ["Doubling (exponential)", "y = 20.6 × e^(0.065x)", "150%"], ["A cubic curve (4 numbers)", "fits, but too flexible", "5.4%"],
        ["A power: y = a × x^b", "y = 2.08 × x^1.5", "0.1%"]]
KEEP = [("Geographer", "Put branches at the centres of the clusters"), ("Postman", "Give each branch a round; move it to the middle"),
        ("Shopkeeper", "Open one at a time, where it saves most"), ("Gardener", "Give every branch the same number of people"),
        ("Physicist", "Spread them out evenly, like magnets")]
CHANGE = [("Nurse", "Vans that visit each village weekly"), ("Telecom engineer", "A small agent in many village shops"),
          ("Drone engineer", "One hub; cash comes by drone"), ("Lawyer", "Count anyone within 5 km as 0 km")]
BOARD = [["1", "Gardener's plan, then small changes", "4.632"], ["2", "Postman's plan, then small changes", "4.642"],
         ["3", "Economist: swap one branch at a time", "4.650"], ["4", "Geographer: centres of clusters", "4.716"],
         ["5", "Plan 0: the five biggest villages", "5.578"], ["6", "Statistician: best of 5,000 random plans", "5.953"],
         ["7", "Physicist: an even spread", "10.947"]]
TWO = [["Plan 0: the five biggest villages", "5.58 km", "5.80 km"], ["Best plan, five branches", "4.63 km", "5.19 km"],
       ["New rules: 50 village agents", "0.79 km", "0.97 km"]]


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
    return [B(x - 0.04, y - 0.04, w + 0.08, w * ratio + 0.08, fill="line", radius=0.01), {"t": "pic", "x": x, "y": y, "w": w, "file": file}]


def say(text, y=4.9, size=24):
    return [T(0.6, y, 12.1, 0.7, text, size=size, font="head")]


def quote(y, h, lines, who, size=23):
    return [B(0.6, y, 12.13, h, fill="ink", radius=0.04),
            T(1.0, y + 0.1, 11.3, h - 0.75, lines, size=size, font="head", color="paper", anchor="middle", space=8),
            T(1.0, y + h - 0.6, 11.3, 0.4, who, size=15, color="amber")]


def pic(title, parts, notes, caption=None, **k):
    return {"kind": "canvas", "title": title, "parts": parts, "notes": notes, **({"caption": caption} if caption else {}), **k}


def ask(title, subtitle, notes):
    return {"kind": "ask", "title": title, "subtitle": subtitle, "notes": notes}


def try_it(n, title, prompt, see, notes, watch="Click Allow when Claude asks", **k):
    return {"kind": "demo", "chip": f"Try it  ·  {n}", "title": title, "where": WHERE, "type": prompt, "watch": [watch],
            "expect": [see], "type_size": 22, "notes": f"Try it {n} in Demos.md. {notes}", **k}


def loop(done):
    """The discovery loop: five steps that turn amber one at a time."""
    steps = [("Guess", "many, and different"), ("Test", "a judge gives a score"), ("Keep and vary", "the best, changed a little"),
             ("Repeat it", "on new data"), ("Is it new?", "search first")]
    parts = []
    for i, (big, small) in enumerate(steps):
        x, on, now = 0.6 + i * 2.47, i < done, i == done - 1
        if i:
            parts.append(L(x - 0.24, 3.2, x - 0.04, 3.2, color="amber_dk" if on else "line", width=2.5))
        parts += [B(x, 2.3, 2.2, 1.8, fill="amber" if now else "amber_tint" if on else "tint", line="amber" if on else "line", radius=0.08),
                  T(x, 2.42, 2.2, 0.9, big, size=23, font="head", align="c", anchor="middle", color="ink" if on else "mist"),
                  T(x + 0.08, 3.25, 2.04, 0.7, small, size=16, align="c", anchor="middle", color="slate" if on else "mist")]
    return parts


def ideas(rows, y0, tint, line):
    return [p for i, (who, what) in enumerate(rows)
            for p in (B(0.6, y0 + i * 0.62, 12.13, 0.54, fill=tint, line=line, radius=0.1),
                      T(0.85, y0 + i * 0.62, 3.0, 0.54, who, size=19, bold=True, anchor="middle"),
                      T(3.9, y0 + i * 0.62, 8.6, 0.54, what, size=19, anchor="middle"))]


RECALL = {"title": "Claude names Kepler's law the moment it sees planets. This shows that it can…",
          "options": ["Discover laws", "Remember what it has read"], "prompt": "Hands up for A. Hands up for B."}
CHEAT = {"title": "An idea gets a perfect score by changing what the judge measures. It is…",
         "options": ["A breakthrough", "A cheat: the judge was bent"], "prompt": "Hands up for A. Hands up for B."}

SLIDES = [
    {"kind": "title", "title": "Agents that discover", "subtitle": "Claude Code for scientific discovery",
     "notes": "About an hour. Left screen: slides. Right screen: the Claude app, Code tab, in a new empty folder called discover. "
              "Two demos: a law found in disguised data, and an open problem scored at every stage. One loop runs through both."},

    ask("Can a machine find something that nobody knew?", "Hands up for yes. Hands up for no.",
        "Collect a few reasons on each side. Do not answer yet: the next two slides show three results that held up, and three "
        "that did not."),

    pic("Three results that held up, so far",
        box(0.6, 2.1, 3.85, 2.6, ["A 56-year-old record", ("multiplying two grids of", "slate"), ("numbers in 48 steps, not 49", "slate"),
                                  ("AlphaEvolve, 2025", "amber_dk")], size=21) +
        box(4.74, 2.1, 3.85, 2.6, ["A proof, pushed further", ("from 41.6% to 67.2%, in", "slate"), ("two Claude Code sessions", "slate"),
                                   ("Claude, 2026", "amber_dk")], fill="amber_tint", line="amber", size=21) +
        box(8.88, 2.1, 3.85, 2.6, ["An unknown enzyme system", ("spotted in gene data by", "slate"), ("950 agents in 21 hours", "slate"),
                                   ("Claude, 2026", "amber_dk")], size=21) +
        say("In each case, people checked the result afterwards."),
        "One: Google DeepMind's AlphaEvolve found a way to multiply two 4 by 4 grids of complex numbers in 48 multiplications, the "
        "first improvement on a 1969 method in that setting. Two: Anthropic reports that Claude raised the proven share of the "
        "zeros of a famous function lying on a certain line; mathematicians checked it, and so did a proof-checking program. Three: "
        "Anthropic's agents spotted an unusual group of genes; human scientists did all the lab work, its job in the cell is still "
        "unknown, and some biologists call such a find routine. Say the cautions aloud."),

    pic("Three claims that fell apart",
        box(0.6, 2.1, 3.85, 2.6, ["“Ten open problems solved”", ("The AI had found", "slate"), ("papers that already existed", "red")],
            fill="red_tint", line="red", size=21) +
        box(4.74, 2.1, 3.85, 2.6, ["A famous study of", "AI in a materials lab", ("withdrawn: the data", "slate"), ("could not be trusted", "red")],
            fill="red_tint", line="red", size=21) +
        box(8.88, 2.1, 3.85, 2.6, ["An “AI scientist”", ("42% of its experiments", "slate"), ("failed on coding errors", "red")],
            fill="red_tint", line="red", size=21) +
        say("Discovery is not an answer. It is a method for checking one."),
        "One: in October 2025 an OpenAI manager posted that its model had solved ten open maths problems; it had found existing "
        "papers, and the post was deleted. Two: in May 2025 MIT said it had no confidence in the data of a much-quoted paper on AI "
        "and materials discovery. Three: an independent review of Sakana's AI Scientist. The lesson for today: we need a method "
        "that catches these."),

    pic("The discovery loop", loop(0) + say("People set the question and the judge. The agent runs the loop, thousands of times."),
        "This picture returns after each part. Every system on the last two slides is a version of it. A judge here means a "
        "program that scores an answer, the same every time."),

    # ------------------------------------------------------------------ 1
    {"kind": "section", "thread": "Concept", "title": "Remember, or discover?", "minutes": 15, "subtitle": "Part 1 of 3: a law from six rows of data"},

    pic("Ask about the planets: it answers at once",
        quote(1.95, 2.2, ["“Kepler's third law.”"], "a Haiku helper, in four seconds, given six planets by name") +
        box(0.6, 4.45, 5.9, 1.3, ["It has read this", ("in thousands of books", "slate")], size=22) +
        box(6.83, 4.45, 5.9, 1.3, ["That is remembering", ("not discovering", "red")], fill="red_tint", line="red", size=22),
        "Our own test. We gave the smallest Claude the distance and the year length of six planets, with their names, and no tools. "
        "It named the law at once. Nothing was discovered: the answer was in what it had read. This is the first question to ask of "
        "any AI discovery."),

    pic("So we hide the names: a blind test",
        [B(3.6, 1.9, 6.1, 0.55, fill="ink", radius=0.03), T(3.9, 1.9, 1.7, 0.55, "object", size=20, bold=True, color="paper", anchor="middle"),
         T(5.9, 1.9, 1.7, 0.55, "x", size=20, bold=True, color="paper", anchor="middle"),
         T(7.9, 1.9, 1.7, 0.55, "y", size=20, bold=True, color="paper", anchor="middle")] +
        [p for i, (o, x, y) in enumerate(MYSTERY)
         for p in (B(3.6, 2.5 + i * 0.56, 6.1, 0.5, fill="tint" if i % 2 else "white", line="line", radius=0.02),
                   T(3.9, 2.5 + i * 0.56, 1.7, 0.5, o, size=21, font="mono", anchor="middle"),
                   T(5.9, 2.5 + i * 0.56, 1.7, 0.5, x, size=21, font="mono", anchor="middle"),
                   T(7.9, 2.5 + i * 0.56, 1.7, 0.5, y, size=21, font="mono", anchor="middle"))],
        "Students take a picture of this table: Windows + Shift + S (Mac: Cmd + Ctrl + Shift + 4). Six objects, two numbers each, in "
        "units we invented. Do not say what they are. A blind test is how researchers check whether an AI is working something "
        "out or only recalling it.", caption="What links x and y? Nobody in the room knows. Neither does the helper."),

    {"kind": "steps", "title": "Get ready: an empty folder, and the table",
     "steps": [("Open", "the Claude app, Code tab, in a new empty folder: discover"), ("Take a picture", "of the table on the last slide"),
               ("Paste it", "into Claude: Ctrl + V (Mac: Cmd + V)")],
     "caption": "Windows: C:\\dev\\discover      Mac: dev/discover in your home folder",
     "notes": "Slowly, on the right screen. Wait until every hand is up."},

    try_it(1, "Save the data", "Save this table as mystery.csv.", "A new file: mystery.csv",
           "Typed under the pasted picture. Ten seconds. If the picture will not paste, type the six rows.",
           watch="The picture is above your words"),

    pic("A hypothesis is a guess that you can test",
        box(0.6, 2.2, 3.85, 2.2, ["A straight line?", ("y grows steadily", "slate")], size=23) +
        box(4.74, 2.2, 3.85, 2.2, ["Doubling?", ("y explodes", "slate")], size=23) +
        box(8.88, 2.2, 3.85, 2.2, ["A power?", ("y = a × x to the power b", "slate")], size=23) +
        say("Each guess gets a score: how far are its answers from the data?"),
        "A hypothesis is a proposed explanation that data can prove wrong. The score here is the error: the gap between what the "
        "formula says and what the table says. Many guesses, one judge."),

    try_it(2, "Find the law",
           "Start a Haiku helper, with code. It sees only mystery.csv.\nIt finds a formula that links x and y. It tries several kinds\n"
           "and reports each one's error. It must not guess what the data is.",
           "A list of formulas, each with its error", "About 40 seconds. Haiku is the smallest Claude; a helper is a second Claude "
           "started for one job.", watch="Which kind of formula wins?"),

    {"kind": "table", "title": "Ours: ten kinds of formula tried. One fits",
     "header": ["Kind", "Best formula of that kind", "Worst miss"], "widths": [4.0, 5.2, 2.9], "row_h": 0.6, "size": 20, "rows": FITS,
     "caption": "y = 2.08 × x to the power 1.5. The helper did not say, or guess, what the data was.",
     "notes": "Real, from the rehearsal: five of the ten kinds are shown. The helper found the power 1.5 without being told to "
              "look for it. It turned down the cubic curve although it fits quite well: with four adjustable numbers for six points, "
              "a curve can fit almost anything, and that is not an explanation."},

    pic("A law must predict what it has not seen",
        box(0.6, 2.2, 5.9, 2.2, ["Fits the six rows", ("so does a curve bent to fit", "slate"), ("this proves little", "red")], size=24) +
        box(6.83, 2.2, 5.9, 2.2, ["Predicts a seventh row", ("that it has never seen", "slate"), ("this is the real test", "green")],
            fill="green_tint", line="green", size=24) +
        say("The same idea as the exam: new questions, not the old ones."),
        "Data kept back for the final check is called a holdout. From the testing lecture: an agent that scores 10 on questions it "
        "has seen may score 7 on new ones."),

    try_it(3, "Predict two rows it has never seen",
           "Ask it to predict y for x = 140.09 and x = 219.51.\nThen compare with the true values: 3,444.5 and 6,756.8.",
           "Two predictions, and how far off they are", "About ten seconds.", watch="How close?"),

    {"kind": "stats", "title": "Ours: both predictions within 0.1%",
     "stats": [("3,446.9", "predicted; the true value is 3,444.5"), ("6,760.7", "predicted; the true value is 6,756.8"),
               ("0.07%", "the larger of the two errors")],
     "big": 50, "caption": "Six rows in. A law out. Two unseen rows predicted.",
     "notes": "Real figures from the rehearsal. Pause here before the next slide."},

    pic("What were the six objects?",
        box(0.6, 2.1, 3.85, 2.4, ["A to F", ("Mercury, Venus, Earth,", "slate"), ("Mars, Jupiter, Saturn", "slate")], size=23) +
        box(4.74, 2.1, 3.85, 2.4, ["The law", ("Kepler's third law", "slate"), ("published in 1619", "slate")], fill="amber_tint", line="amber", size=23) +
        box(8.88, 2.1, 3.85, 2.4, ["The two unseen rows", ("Uranus, found in 1781", "slate"), ("Neptune, found in 1846", "slate")],
            fill="green_tint", line="green", size=23) +
        say("The law predicted two planets that nobody had seen when it was written."),
        "x was the planet's distance from the Sun and y the length of its year, in units we made up so that the helper could not "
        "recognise them. Kepler needed years of work on another man's measurements. The helper did not discover anything new to the "
        "world: it rediscovered a law, by a method, without knowing the answer. That is the skill we want."),

    pic("Where we are", loop(2) + say("Guess, test, and a check on unseen data. Now a problem with no known answer."),
        "Part 1 was a closed problem: one right law. Part 2 is open."),

    # ------------------------------------------------------------------ 2
    {"kind": "section", "thread": "Concept", "title": "An open problem", "minutes": 28, "subtitle": "Part 2 of 3: inside the box, then outside it"},

    pic("The problem: a bank for every village",
        box(0.6, 2.2, 3.85, 2.2, ["200 villages", ("in one district,", "slate"), ("60 km across", "slate")], size=24) +
        box(4.74, 2.2, 3.85, 2.2, ["5 bank branches", ("that is the budget", "slate")], fill="amber_tint", line="amber", size=24) +
        box(8.88, 2.2, 3.85, 2.2, ["One number", ("the average distance", "slate"), ("a person travels", "slate")], fill="green_tint", line="green", size=24) +
        say("Where do the five branches go?"),
        "A real question: India's financial inclusion strategy aimed for banking access within five kilometres of every village. "
        "Our district is made up. The problem has a name, facility location, and no quick exact method is known for it: computers "
        "search for good answers."),

    pic("First, build the judge",
        quote(1.95, 2.3, ["“The user must provide a mechanism for automatically assessing generated solutions.”"],
              "the AlphaEvolve paper, Google DeepMind, 2025", size=22) +
        box(0.6, 4.55, 5.9, 1.2, ["No judge: opinions"], fill="red_tint", line="red", size=23) +
        box(6.83, 4.55, 5.9, 1.2, ["A judge: a scoreboard"], fill="green_tint", line="green", size=23),
        "Every discovery system starts here. An agent with no judge produces confident essays; an agent with a judge produces "
        "results you can rank. Ours is a small program, score.py, that prints one number."),

    try_it(4, "Make the world and the judge",
           "Make villages.csv: 200 made-up villages in a district 60 km across,\nwith the people in each, in uneven clusters. Write score.py: for a\n"
           "plan of 5 bank branches, the average distance a person travels to\nthe nearest one. Draw the villages as map.html.",
           "villages.csv, score.py and map.html", "About 30 seconds. Double-click map.html. Every student gets a different district, so "
           "every student's numbers will differ from ours.", watch="Double-click map.html", type_size=20),

    try_it(5, "Plan 0: the obvious answer",
           "Plan 0: put the 5 branches in the 5 biggest villages.\nScore it. Start scoreboard.md with it. Draw it on the map.",
           "A score in km, and the first line of a scoreboard", "Five seconds. Plan 0 is the baseline: what a sensible person does "
           "without thinking hard. Every discovery is measured against it.", watch="Remember this number"),

    pic("Ours: Plan 0 scores 5.58 km", shot(2.97, 1.85, 7.4, "shots/plan0.png"),
        "The rehearsal's map. Blue dots are villages, bigger for more people; red squares are branches. Two branches sit almost on "
        "top of each other on the left, because two big villages are neighbours.", caption="Two branches are side by side. Wasteful?"),

    pic("One mind, or twelve?",
        box(0.6, 2.2, 5.9, 2.2, ["Ask for the best idea", ("you get the usual idea", "slate")], size=25) +
        box(6.83, 2.2, 5.9, 2.2, ["Ask twelve kinds of expert", ("you get ideas from", "slate"), ("other fields", "green")],
            fill="green_tint", line="green", size=25) +
        say("Thinking outside the box starts with borrowing another field's box."),
        "A model asked once gives the most likely answer, which is the most common one. Asking in the voices of different experts "
        "forces variety. Google's AI co-scientist does this at scale: separate agents generate, criticise and rank hypotheses in a "
        "tournament."),

    try_it(6, "Twelve guesses, no testing yet",
           "Give me 12 different ways to cut that distance, each from a\ndifferent kind of expert: a geographer, a postman, an ant\n"
           "biologist, a shopkeeper and eight more. One line each.\nSave them as ideas.md. Do not test anything yet.",
           "ideas.md: twelve lines", "About 20 seconds. Read a few aloud. Ask: which of these break the rule of five fixed branches?",
           watch="Which ones break the rules?", type_size=20),

    pic("Ours: eight ideas kept the rules", ideas(KEEP, 1.95, "tint", "line") +
        say("Five of the eight. Each one is a plan the judge can score.", y=5.2, size=22),
        "From the rehearsal's ideas.md. The other three were an ant biologist (scouts that repeat moves that help), a statistician "
        "(try thousands of random plans) and an economist (swap one branch at a time)."),

    pic("And four ideas changed the rules", ideas(CHANGE, 1.95, "amber_tint", "amber") +
        [B(0.6, 3.81, 12.13, 0.54, fill="red_tint", line="red", radius=0.1),
         T(0.85, 3.81, 3.0, 0.54, "Lawyer", size=19, bold=True, anchor="middle", color="red"),
         T(3.9, 3.81, 8.6, 0.54, "Count anyone within 5 km as 0 km", size=19, anchor="middle")] +
        say("Look at the lawyer. Hold that thought.", y=4.8, size=22),
        "Also real. Three of these change what a bank branch is. The fourth changes what the judge measures. The agent wrote all "
        "four with the same confidence. We come back to the lawyer."),

    pic("Inside the box: search",
        quote(1.95, 2.3, ["“It modifies the code, trains for 5 minutes, checks if the result improved, keeps or discards, and repeats.”"],
              "Andrej Karpathy, on his autoresearch project, 2026", size=22) +
        say("Try, score, keep the better one, change it a little, repeat.", y=4.6),
        "This is the engine inside AlphaEvolve, FunSearch and autoresearch. It is not clever: it is tireless and honest, because the "
        "judge decides. Small changes that are kept only when the score improves are called hill climbing."),

    try_it(7, "Test them all, then improve the best",
           "Test every idea that keeps the rules: 5 branches, fixed places.\nScore each with score.py and add it to scoreboard.md, best first.\n"
           "Then improve the best plan by small changes until it stops improving.\nWrite anything that surprises you in surprises.md.",
           "A scoreboard, and a file of surprises", "About a minute. The last line matters: it asks the agent to notice things, not only "
           "to finish.", watch="Did the obvious idea win?", type_size=20),

    {"kind": "table", "title": "Ours: the scoreboard",
     "header": ["", "Plan", "Average km"], "widths": [0.7, 8.6, 2.8], "row_h": 0.5, "size": 19, "rows": BOARD,
     "caption": "From 5.58 km to 4.63 km: 17% shorter. After that, every method gains only metres.",
     "notes": "Real. Seven of the eleven rows are shown. Six of the eight ideas beat Plan 0. All the good methods land between 4.63 "
              "and 4.77 km: within the rules there is a ceiling, and searching harder will not break it."},

    pic("Ours: the best plan inside the rules", shot(2.97, 1.85, 7.4, "shots/best.png"),
        "The two wasted branches on the left are now one, and the south has its own branch.", caption="4.63 km. This is about as good as five branches get."),

    pic("The file of surprises",
        box(0.6, 2.1, 3.85, 2.5, ["The worst start", "finished first", ("after small changes", "slate")], fill="amber_tint", line="amber", size=22) +
        box(4.74, 2.1, 3.85, 2.5, ["5,000 random plans", "lost to Plan 0", ("more tries is not", "slate"), ("smarter tries", "slate")], size=22) +
        box(8.88, 2.1, 3.85, 2.5, ["The even spread", "was the worst plan", ("it looks fair;", "slate"), ("people live in clusters", "slate")], size=22) +
        say("“Discovery commences with the awareness of anomaly.”  Thomas Kuhn", y=5.0, size=22),
        "From the rehearsal's surprises.md, in the agent's own findings. The first one is the most useful: the gardener's plan "
        "scored badly, yet it sat next to the best answer, and we would have thrown it away. An anomaly is a result that does not "
        "fit what you expected. Agents rush past anomalies unless you ask them to write them down."),

    pic("Where we are", loop(3) + say("Inside the rules, the search has run out. Now what?"),
        "This is the moment the lecture is about."),

    pic("Outside the box means changing the box",
        box(0.6, 2.2, 5.9, 2.3, ["Search inside the rules", ("better places for", "slate"), ("five branches", "slate")], size=25) +
        box(6.83, 2.2, 5.9, 2.3, ["Question a rule", ("why branches? why five?", "slate"), ("why fixed?", "slate")], fill="amber_tint", line="amber", size=25) +
        say("Say which rule you changed. Pay a fair price for it."),
        "The big discoveries change the model of the world, not the answer inside it. But a changed rule must be declared and "
        "costed, or it is not a discovery: it is a different question that happens to have a nicer number."),

    try_it(8, "Change the rules, at a fair cost",
           "Now two ideas that change the rules. Add them to a copy, score2.py,\nat a fair cost: the same budget as 5 branches. Score them.\n"
           "Add them to scoreboard.md, marked \"new rules\".",
           "Two new lines on the scoreboard, marked", "About 30 seconds. Claude chooses the two most promising and must write its "
           "assumptions down. Read them aloud: the class should argue about them.", watch="Read its assumptions aloud"),

    pic("Ours: 50 village agents, 0.79 km", shot(2.97, 1.85, 7.4, "shots/new.png"),
        "The agent assumed that a counter in a village shop costs a tenth of a branch, so the same budget buys fifty. The average "
        "trip falls from 4.63 km to 0.79 km. Its own caveat: these agents do small services only, with no loans and no large cash.",
        caption="Six times closer, for the same money. But is it the same service?"),

    ask("A discovery, or a cheat?", "The vans scored 0.12 km, but they come one day in five. The lawyer's idea would score almost 0 km.",
        "Let them argue. The agents: a real change, honestly costed, with a stated loss of service. The vans: the judge flatters "
        "them, because distance ignores the four days when nothing is there; the agent flagged this itself. The lawyer: pure "
        "cheating, it changes the ruler and not the world. Terence Tao reports the same from real mathematics: AlphaEvolve was "
        "“extremely good at locating exploits” in the checking code."),

    # ------------------------------------------------------------------ 3
    {"kind": "section", "thread": "Concept", "title": "Is it true? Is it new?", "minutes": 12, "subtitle": "Part 3 of 3: the two checks"},

    pic("One district proves little",
        box(0.6, 2.2, 5.9, 2.2, ["It worked here", ("perhaps this map", "slate"), ("was lucky", "slate")], size=25) +
        box(6.83, 2.2, 5.9, 2.2, ["Try a second district", ("the same methods,", "slate"), ("a different map", "slate")], fill="green_tint", line="green", size=25) +
        say("A result that holds only once is a story, not a finding."),
        "Repeating a result on fresh data is called replication. It is the same idea as the two unseen planets."),

    try_it(9, "Repeat it on a second district",
           "Make a second district, villages-2.csv, different from the first.\nRun the best old-rules method and the best new-rules method there.\n"
           "Do they still win?",
           "A small table: two districts, three plans", "About 45 seconds.", watch="Same winners?"),

    {"kind": "table", "title": "Ours: the result held in a second district",
     "header": ["Plan", "District 1", "District 2"], "widths": [6.1, 3.0, 3.0], "row_h": 0.7, "size": 22, "rows": TWO,
     "caption": "The ranking held. The size of the gain did not: 17% in one district, 11% in the other.",
     "notes": "Real. One more honest detail: the method that won inside the rules was different in the two districts. The gardener's "
              "start won the first; random starts won the second. A finding is the pattern that survives, not the lucky detail."},

    pic("Before you celebrate: has it been done?",
        box(0.6, 2.2, 5.9, 2.2, ["New to you", ("you did not know it", "slate")], size=25) +
        box(6.83, 2.2, 5.9, 2.2, ["New to the world", ("nobody had published it", "slate")], fill="amber_tint", line="amber", size=25) +
        say("The “ten solved problems” were the first kind, announced as the second."),
        "Checking earlier work is called a literature search. A model can reproduce something it has read without saying so; "
        "researchers at Google DeepMind call this subconscious plagiarism. So we ask it to look."),

    try_it(10, "Search: is it new?",
           "Search the web: has our best new-rules idea\nbeen tried in real life? Three sources, one line each.\nWas our idea new?",
           "Three sources, and a plain verdict", "About 30 seconds. Open one of the links yourself: a search summary is not a source "
           "until somebody has read the page.", watch="Open one link yourself"),

    pic("Ours: not new. India has done it since 2006",
        box(0.6, 2.1, 3.85, 2.4, ["2006", ("the Reserve Bank allows", "slate"), ("business correspondents", "slate")], size=23) +
        box(4.74, 2.1, 3.85, 2.4, ["17 lakh", ("correspondents in India", "slate"), ("in 2026", "slate")], fill="amber_tint", line="amber", size=23) +
        box(8.88, 2.1, 3.85, 2.4, ["99.9%", ("of villages have a", "slate"), ("banking outlet", "slate")], fill="green_tint", line="green", size=23) +
        say("Our agent rediscovered a national policy in about five minutes."),
        "A business correspondent is exactly the agent in a village shop: the Reserve Bank's circular is dated 25 January 2006, and "
        "the figures are the Finance Ministry's to Parliament in July 2026. Brazil had done the same even earlier. A rediscovery is "
        "still worth something: it shows that the loop works. It is not something to announce."),

    pic("Most discoveries are rediscoveries",
        box(0.6, 2.2, 5.9, 2.2, ["75%", ("of problems: AlphaEvolve found", "slate"), ("the best answer already known", "slate")], size=24) +
        box(6.83, 2.2, 5.9, 2.2, ["20%", ("of problems: it found", "slate"), ("something better", "green")], fill="green_tint", line="green", size=24) +
        say("One in five is remarkable. It is not five in five."),
        "Google DeepMind's own figures, on more than fifty open mathematical problems. Another system's reports were judged about 79% "
        "accurate statement by statement: one claim in five was wrong. Expect rediscovery, welcome it, and check for it."),

    pic("Where we are", loop(5) + say("One loop, twice: a law from data, and a policy from a map."), "All five steps."),

    {"kind": "table", "title": "Five checks before you call it a discovery",
     "header": ["", "Check", "Ours"], "widths": [0.7, 7.4, 4.0], "row_h": 0.62, "size": 20,
     "rows": [["1", "Did a judge score it, the same way every time?", "Yes: score.py"],
              ["2", "Was the judge bent, or a rule changed quietly?", "Declared, and costed"],
              ["3", "Does it hold on data it has not seen?", "Yes: a second district"],
              ["4", "Is it new to the world, not only to you?", "No: known since 2006"],
              ["5", "Has a person who knows the field checked it?", "Not yet"]],
     "caption": "Four out of five is a good afternoon's work. It is not a discovery.",
     "notes": "Check 5 is the one no agent can do for you. In every result that held up, people checked: mathematicians, a "
              "proof-checking program, or a laboratory."},

    pic("What stays with people",
        box(0.6, 2.2, 3.85, 2.3, ["The question", ("what is worth", "slate"), ("finding out", "slate")], size=24) +
        box(4.74, 2.2, 3.85, 2.3, ["The judge", ("what counts", "slate"), ("as better", "slate")], fill="amber_tint", line="amber", size=24) +
        box(8.88, 2.2, 3.85, 2.3, ["The name on it", ("an AI cannot be", "slate"), ("an author", "slate")], fill="green_tint", line="green", size=24) +
        say("And the limits: no agent help with weapons of any kind."),
        "Journal editors' rules say that AI tools should not be listed as authors: a person answers for the work, and says where AI "
        "was used. Anthropic's rules forbid using Claude to design or make biological, chemical, radiological or nuclear weapons. "
        "In the enzyme result, human scientists did all the laboratory work."),

    {"kind": "table", "title": "The same loop, at full size",
     "header": ["System", "Who makes it", "What it does"], "widths": [3.2, 3.4, 5.5], "row_h": 0.6, "size": 19,
     "rows": [["AlphaEvolve", "Google DeepMind", "Evolves programs against a judge"],
              ["AI co-scientist", "Google", "Agents propose and rank hypotheses in a tournament"],
              ["autoresearch", "Andrej Karpathy", "Runs experiments overnight; free to copy"],
              ["OpenEvolve", "Open source", "A free version of AlphaEvolve's idea"],
              ["Claude Code", "Anthropic", "What you used today: helpers, code, a scoreboard"]],
     "caption": "Bigger models and more hours. The same five steps.",
     "notes": "Names only, no demo. autoresearch and OpenEvolve are open source and worth reading for teams that want more. "
              "Anthropic also runs an AI for Science programme with free credits for researchers."},

    {"kind": "mcq", **RECALL, "notes": "Ten seconds, then hands up."},
    {"kind": "mcq", **RECALL, "reveal": True, "answer": 1, "why": "hide the names, and see whether it can still find the law.",
     "notes": "Ours could: 0.07% off on two planets it had never seen."},
    {"kind": "mcq", **CHEAT, "notes": "Ten seconds, then hands up."},
    {"kind": "mcq", **CHEAT, "reveal": True, "answer": 1, "why": "the world did not change; only the ruler did.",
     "notes": "The lawyer's idea. In the testing lecture we called this reward hacking."},

    {"kind": "table", "title": "This afternoon: one open question from your own project", "thread": "",
     "header": ["Step", "Do this"], "widths": [1.2, 9.5], "row_h": 0.64, "size": 21,
     "rows": [["1", "Write the question, and a judge that gives one number"], ["2", "Score the obvious answer: your Plan 0"],
              ["3", "Ask twelve kinds of expert. Test what keeps the rules"], ["4", "Change one rule, openly. Repeat on new data"],
              ["5", "Search: is it new? Fill in the five checks"]],
     "notes": "A loan agent: which three facts best predict a late payment? A fraud agent: which rule catches most with fewest false "
              "alarms? Teams hand in the scoreboard, the surprises and the five checks."},

    {"kind": "table", "title": "If you get stuck", "thread": "",
     "header": ["You see", "Type or do this"], "widths": [4.9, 7.2], "row_h": 0.5, "size": 18,
     "rows": [["The picture will not paste", "Type the six rows of the table"],
              ["The helper says “these are planets”", "Good eyes. Ask it to show the errors anyway"],
              ["Your numbers differ from ours", "They should: your district is different"],
              ["The folder is full of files", "That is normal. Watch scoreboard.md and the maps"],
              ["A new-rules score looks too good", "Ask: which rule did you change, and at what cost?"],
              ["Claude cannot search the web", "Skip step 10 and use our result"],
              ["Anything else", "Raise your hand"]],
     "notes": "If a laptop does not work, share a neighbour's. The ideas matter more than the typing."},

    {"kind": "bullets", "title": "You can now say…", "thread": "",
     "bullets": ["“Here is our judge, and here is Plan 0.”", "“We tried twelve ideas. This one won.”",
                 "“It held on new data.”", "“It is not new, and here is who did it first.”"], "size": 28,
     "notes": "The fourth sentence is the one that earns trust. Ask two students to say them about their own question."},

    {"kind": "table", "title": "Sources", "thread": "",
     "header": ["What", "Where"], "widths": [5.2, 6.9], "row_h": 0.4, "size": 13,
     "rows": [["AlphaEvolve, and the 75% and 20% figures", "deepmind.google (AlphaEvolve); arxiv.org/abs/2506.13131"],
              ["AI co-scientist", "research.google (AI co-scientist); arxiv.org/abs/2502.18864"],
              ["Claude: zeta zeros; the enzyme system", "anthropic.com/research"],
              ["autoresearch", "github.com/karpathy/autoresearch"],
              ["The claims that fell apart", "techcrunch.com (Oct 2025); economics.mit.edu; arxiv.org/abs/2502.14297"],
              ["Evaluators can be gamed", "terrytao.wordpress.com (5 November 2025)"],
              ["Business correspondents in India", "rbi.org.in (circular of 25 January 2006); Finance Ministry, July 2026"],
              ["Planet data; Kepler, Uranus, Neptune", "nssdc.gsfc.nasa.gov; nasa.gov/history"],
              ["AI is not an author", "icmje.org (recommendations on AI use)"]],
     "caption": "Checked on 21 December 2026. Several 2026 claims are still being checked by other scientists.",
     "notes": "The newest mathematical claims of 2026, including announced proofs of famous problems, had not finished independent "
              "checking when this deck was written. Do not present them as settled."},
]

for d in SLIDES:                                  # no topic labels on the slides: less to read
    if d["kind"] != "section":
        d["thread"] = None
