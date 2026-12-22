"""How Claude Code remembers: short-term memory, long-term memory and Supermemory. For beginners (about 60 minutes).
Build with: python tools/slides/build_deck.py "Course Materials/Claude Code Memory for Beginners"

One rule runs through the hour: the model sees only the context window, and every kind of memory is a way of putting
text back into it. One job: a loan desk checking Asha's Bakery. One test, asked again and again: does a new session know?

Every "Ours" answer and number on the slides is from a rehearsal on 21 December 2026 (see Demos.md and rehearsed-copy),
with Claude Code 2.1.348 and the Sonnet 5.5 model. The facts about how memory works are from the Claude Code
documentation at code.claude.com, read the same day. Supermemory was read about, not run.
"""
SESSION = None
TITLE = "How Claude Code remembers"

WHERE = "Type this in the Claude app, Code tab"
NEW = "Click New session. Then type this"

# ---- the rehearsal's real numbers (21 December 2026), in thousands of tokens
START = [["Claude Code's own instructions", "3.4k"], ["Its tools", "28.7k"], ["Connectors (MCP)", "3.7k"],
         ["Skills: names and one line each", "9k"], ["Messages", "12.1k"], ["Free space", "910k"]]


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


def pic(title, parts, notes, caption=None, **k):
    return {"kind": "canvas", "title": title, "parts": parts, "notes": notes, **({"caption": caption} if caption else {}), **k}


def ask(title, subtitle, notes):
    return {"kind": "ask", "title": title, "subtitle": subtitle, "notes": notes}


def try_it(n, title, prompt, see, notes, watch="Click Allow if Claude asks", where=WHERE, **k):
    return {"kind": "demo", "chip": f"Try it  ·  {n}", "title": title, "where": where, "type": prompt, "watch": [watch],
            "expect": [see], "type_size": 22, "notes": f"Try it {n} in Demos.md. {notes}", **k}


def ba(title, bh, before, ah, after, change, so_what, notes):
    return {"kind": "before_after", "title": title, "before_head": bh, "after_head": ah, "before": before, "after": after,
            "change": change, "so_what": so_what, "notes": notes}


MEMS = [("Context window", "this session"), ("CLAUDE.md", "you write it"), ("Auto memory", "Claude writes it"),
        ("Session records", "the full history"), ("Supermemory", "an outside service")]


def road(done):
    """The hour's five memories. They turn amber one at a time."""
    parts = []
    for i, (big, small) in enumerate(MEMS):
        x, on, now = 0.6 + i * 2.47, i < done, i == done - 1
        parts += [B(x, 2.3, 2.25, 1.8, fill="amber" if now else "amber_tint" if on else "tint", line="amber" if on else "line", radius=0.08),
                  T(x, 2.45, 2.25, 0.9, big, size=21, font="head", align="c", anchor="middle", color="ink" if on else "mist"),
                  T(x, 3.3, 2.25, 0.6, small, size=17, align="c", anchor="middle", color="slate" if on else "mist")]
    return parts


def window(x, y, w, rows, head="The context window"):
    """The window drawn as a frame with labelled layers inside. rows = [(text, fill, line)]."""
    h = 0.62 * len(rows) + 0.75
    parts = [B(x, y, w, h, fill="white", line="ink", radius=0.03, width=2.5),
             T(x + 0.25, y + 0.12, w - 0.5, 0.4, head.upper(), size=13, bold=True, color="slate")]
    for i, (text, fill, line) in enumerate(rows):
        yy = y + 0.6 + i * 0.62
        parts += [B(x + 0.2, yy, w - 0.4, 0.52, fill=fill, line=line, radius=0.12),
                  T(x + 0.4, yy, w - 0.8, 0.52, text, size=18, anchor="middle")]
    return parts


SLIDES = [
    {"kind": "title", "title": "How Claude Code remembers", "subtitle": "Short-term memory, long-term memory, and what the model really sees",
     "notes": "About an hour. Left screen: slides. Right screen: the Claude app, Code tab, in an empty folder called memory-demo. "
              "One job all hour: a loan desk checking Asha's Bakery. One test, asked again and again: does a new session know?"},

    ask("Yesterday you told Claude about your applicant. Today it asks: which applicant?", "Did it forget? Was it ever going to remember?",
        "Take two answers. Most people think the AI learns from them as they chat. It does not. Today we open the box and see "
        "exactly what it keeps, where, and for how long."),

    pic("The model itself remembers nothing",
        box(0.6, 2.2, 5.9, 2.2, ["The model", ("trained once, then frozen", "slate")], size=26) +
        box(6.83, 2.2, 5.9, 2.2, ["Your chat", ("changes nothing inside it", "red")], fill="red_tint", line="red", size=26) +
        say("Each time you press Enter, it starts from zero and reads what it is handed."),
        "The model is the AI itself, for example Claude Sonnet. What it learned in training is fixed. Nothing you type is "
        "stored inside it. So where does memory come from? From Claude Code, the program around the model, which decides "
        "what text to hand it."),

    pic("Today's one rule",
        box(0.6, 2.3, 3.3, 1.9, ["Files on your laptop", ("the memories", "slate")], size=22) + [L(4.0, 3.25, 4.7, 3.25)] +
        box(4.8, 2.3, 3.7, 1.9, ["The context window", ("the text handed over", "slate")], fill="amber", line="amber", size=22) +
        [L(8.6, 3.25, 9.3, 3.25)] +
        box(9.4, 2.3, 3.33, 1.9, ["The model", ("reads it, answers", "slate")], size=22) +
        say("The model sees only the context window. Every memory is a way to put text back into it."),
        "This is the whole lecture in one picture. The context window is the block of text the model is given on each turn. "
        "For every kind of memory today, ask two questions: where is it kept, and how does it get into the window?"),

    pic("Five memories, one hour", road(0) + say("For each one: what is inside, where it lives, how the model reaches it."),
        "This picture returns after each part. The first is short-term memory. The next three are Claude Code's own long-term "
        "memory. The last is an add-on from another company."),

    {"kind": "steps", "title": "Before we start: one empty folder", "thread": "",
     "steps": [("Make the folder", "File explorer: in C:\\dev, make a new folder, memory-demo. "
                                   "Mac: Finder, home folder, dev, the same."),
               ("Open it in Claude", "Claude app, Code tab: click the folder name under the message box, choose memory-demo."),
               ("Say yes to Claude", "Claude asks before it writes a file. Today every one is safe: click Allow.")],
     "caption": "Use a new, empty folder, so that Claude starts with no memory of it.",
     "notes": "A folder is a named place for files. C:\\dev is the short folder students made in Session 1. The folder must be "
              "new: Claude Code keeps its memory per project folder, and an old folder may already have some."},

    # ------------------------------------------------------------------ 1
    {"kind": "section", "thread": "Concept", "title": "Short-term memory", "minutes": 17, "subtitle": "Part 1 of 5: the context window"},

    pic("The context window is the short-term memory",
        box(0.6, 2.2, 5.9, 2.2, ["Everything in this session", ("sent to the model again, every turn", "slate")], fill="amber_tint", line="amber", size=25) +
        box(6.83, 2.2, 5.9, 2.2, ["It has a size", ("1 million tokens on most models", "slate")], size=25) +
        say("A session is one conversation. A token is a piece of a word."),
        "Short-term memory lasts as long as the session. The window is measured in tokens: about three-quarters of an English "
        "word each. The Claude Code docs say most current Claude models have a 1 million token window. Students saw the window "
        "in the Claude Code lecture; today we look inside it."),

    try_it(1, "Tell it, then ask it",
           "Today's applicant is Asha's Bakery. She wants Rs 6,00,000.\n\nHow much does today's applicant want?",
           "Rs 6,00,000", "Two messages: send the first line, wait, then send the second. Claude may answer the first with "
           "questions about the loan: ignore them.", watch="Send the two lines one at a time"),

    try_it(2, "A new session, the same question", "How much does today's applicant want?",
           "It does not know", "A new session is a new, empty conversation in the same folder. Find the New session button "
           "at the top of the list of sessions on the left.", watch="Same folder, new conversation", where=NEW),

    ba("The same question, two sessions", "Same session", ["How much does today's", "applicant want?", "", "“Asha's Bakery wants", " Rs 6,00,000.”"],
       "New session", ["How much does today's", "applicant want?", "", "“I can't tell who today's", " applicant is.”"],
       "A new session starts with an empty window.", "What you say in chat lives only in that chat.",
       "Both answers are real. The fact was never in the model: it was in the first session's window. The new window does not "
       "have it. The docs: each new session starts with a fresh context window, without the conversation history from "
       "previous sessions."),

    pic("What sits inside the window",
        window(0.6, 1.95, 7.0, [("Claude Code's own instructions", "tint", "line"), ("Its tools: read, write, search, run", "tint", "line"),
                                ("Skills: only their names", "tint", "line"), ("Memory files: CLAUDE.md, MEMORY.md", "amber_tint", "amber"),
                                ("Messages: yours, Claude's, files it read", "green_tint", "green")]) +
        [T(8.0, 3.17, 4.7, 0.52, "Loaded before you type a word", size=20, color="slate", anchor="middle"), L(7.95, 3.43, 7.7, 3.43, width=2.5, color="slate"),
         T(8.0, 4.41, 4.7, 0.52, "From files on disk: parts 2 and 3", size=20, color="amber_dk", anchor="middle"), L(7.95, 4.67, 7.7, 4.67, width=2.5),
         T(8.0, 5.03, 4.7, 0.52, "Grows as you work, and fills up", size=20, color="green", anchor="middle"), L(7.95, 5.29, 7.7, 5.29, width=2.5, color="green")],
        "Read from top to bottom. The system prompt is Claude Code's own instructions to the model. Tools are the actions it "
        "can take. Skills load only a name and a one-line description until one is used. Then the memory files. Then the "
        "conversation: every message, every file Claude opened and every command result stay in the window."),

    try_it(3, "Look inside the window", "/context", "A table: each part, and its tokens",
           "Type it in the new session from Try it 2. /context is a command to Claude Code itself: nothing is sent to the "
           "model. Write down two numbers: the total and Messages.", watch="Write down the total, and Messages"),

    {"kind": "table", "title": "Ours: 56.8k of 1 million, before a real question",
     "header": ["What", "Tokens"], "widths": [8.5, 3.6], "row_h": 0.56, "size": 19, "rows": START,
     "caption": "Your numbers will differ. Ours has extra connectors switched on.",
     "notes": "The rehearsal's real /context, tidied: the Connectors row adds two of its rows together. Before any real "
              "question, about 6 per cent of the window is already used. Messages is not zero in a new session, because Claude "
              "Code adds small notes of its own. A connector, or MCP server, is a plug that lets Claude use another program."},

    try_it(4, "Fill it up a little",
           "Today's applicant is Asha's Bakery. She wants Rs 6,00,000.\nWrite a 1,500-word history of banking in India.\n\n/context",
           "Messages has grown", "Send the first two lines together as one message. Wait for the essay, about a minute. Then "
           "send /context on its own.", watch="First message: two lines. Then /context"),

    ba("One long answer later", "Before", ["Total     56.8k", "Messages  12.1k", "", "Free      910k"],
       "After", ["Total     79.4k", "Messages  33.9k", "", "Free      888k"],
       "The essay is in the window now, and stays.", "Long sessions fill the window. A full window costs more and gets vaguer.",
       "Real numbers. One essay added about 22,000 tokens, and it is sent to the model again on every later turn. Students "
       "who took the limits lecture will remember: this is why long sessions use up the plan faster."),

    pic("When the window fills: compaction",
        box(0.6, 2.2, 5.0, 2.2, ["A long conversation", ("every message, word for word", "slate")], size=24) + [L(5.75, 3.3, 6.65, 3.3)] +
        box(6.8, 2.5, 3.0, 1.6, ["A summary", ("the gist", "slate")], fill="amber", line="amber", size=24) +
        [T(10.1, 2.5, 2.7, 1.6, ["Claude Code does", "this by itself", "near the limit."], size=19, color="slate", anchor="middle")] +
        say("/compact does it now. You can steer it: /compact keep the figures."),
        "Compaction: the conversation so far is replaced by a summary of it, to free space. Claude Code compacts "
        "automatically as the window nears its limit; on the 1 million token models that is at about 367,000 tokens. "
        "/compact does it when you choose, and words after it say what to keep."),

    try_it(5, "Compact, then check",
           "/compact\n\n/context\n\nHow much does today's applicant want?",
           "Messages is smaller. Does it still know?", "Three messages, one at a time. /compact takes about half a minute.",
           watch="Three messages, one at a time"),

    ba("After /compact", "Before", ["Total     79.4k", "Messages  33.9k", "", "The whole essay"],
       "After", ["Total     59.1k", "Messages  14.3k", "", "“Asha's Bakery wants", " Rs 6,00,000.”"],
       "A summary replaced the conversation.", "The gist survives. Fine detail may not.",
       "Real numbers. The summary kept the applicant and the amount, because they looked important. It did not keep the essay "
       "word for word. Nobody can promise which detail a summary keeps: that is the weakness of short-term memory."),

    pic("What survives compaction",
        box(0.6, 2.2, 3.85, 2.2, ["Memory files", ("read again from disk", "green")], fill="green_tint", line="green", size=24) +
        box(4.74, 2.2, 3.85, 2.2, ["The conversation", ("as a summary only", "slate")], fill="amber_tint", line="amber", size=24) +
        box(8.88, 2.2, 3.85, 2.2, ["A rule said in chat", ("may be lost", "red")], fill="red_tint", line="red", size=24) +
        say("If it must survive, put it in a file."),
        "From the docs' table of what survives: the project's CLAUDE.md and auto memory are reloaded from disk after a "
        "compaction. An instruction given only in the conversation is not protected; the docs say to add it to CLAUDE.md to "
        "make it persist. That is the bridge to long-term memory."),

    pic("Where we are", road(1) + say("Short-term memory: one session, one window, and it fades."), "Next: memory that lasts between sessions."),

    # ------------------------------------------------------------------ 2
    {"kind": "section", "thread": "Concept", "title": "Long-term memory you write", "minutes": 10, "subtitle": "Part 2 of 5: CLAUDE.md"},

    pic("CLAUDE.md: your instructions, loaded at every start",
        box(0.6, 2.3, 3.6, 1.9, ["CLAUDE.md", ("a text file in your folder", "slate")], fill="amber_tint", line="amber", size=24) +
        [L(4.3, 3.25, 5.0, 3.25)] +
        box(5.1, 2.3, 3.6, 1.9, ["Every new session", ("the whole file goes in", "slate")], fill="amber", line="amber", size=24) +
        [L(8.8, 3.25, 9.5, 3.25)] +
        box(9.6, 2.3, 3.13, 1.9, ["The model", ("reads it first", "slate")], size=24) +
        say("You write it once. Claude reads it every time."),
        "CLAUDE.md is a plain text file in the project folder. Claude Code reads it at the start of every session and puts "
        "the whole file into the window. Students made one in the Claude Code lecture; today the point is how it reaches the model."),

    try_it(6, "Write the rule down",
           "What is our minimum cover ratio?\n\nCreate CLAUDE.md with one line:\nOur bank's minimum cover ratio is 1.25.",
           "First: it does not know. Then: a new file, CLAUDE.md", "Two messages in a new session. The cover ratio is a "
           "business's monthly surplus divided by its monthly loan repayments; a bank sets a floor for it. Click Allow when "
           "Claude asks to create the file.", watch="Two messages. Click Allow for the file", where=NEW),

    try_it(7, "A new session, the same question", "What is our minimum cover ratio?", "1.25",
           "Nobody told this session anything. Ask the room: how does it know?", watch="Nobody told this session", where=NEW),

    ba("The same question, before and after the file", "No CLAUDE.md", ["What is our minimum", "cover ratio?", "", "“I don't know it.”"],
       "With CLAUDE.md", ["What is our minimum", "cover ratio?", "", "“1.25, as stated in the", " project's CLAUDE.md.”"],
       "One line in one file.", "A rule in a file reaches every future session.",
       "Both answers are real. Note that Claude says where it got the number. In /context the file shows as a row called "
       "Memory files: 27 tokens in our rehearsal."),

    {"kind": "table", "title": "There can be more than one CLAUDE.md",
     "header": ["Whose rules", "Where the file is", "Who gets them"], "widths": [3.0, 5.6, 3.5], "row_h": 0.62, "size": 18,
     "rows": [["Yours, everywhere", ".claude folder in your home folder", "You, in every project"],
              ["The project's", "The project folder", "Everyone on the project"],
              ["Yours, this project", "CLAUDE.local.md in the project folder", "Only you"]],
     "caption": "All of them are loaded and joined together. None replaces another.",
     "notes": "Your home folder is C:\\Users\\your-name on Windows and /Users/your-name on a Mac. The project's file is "
              "shared through Git, so the whole team gets the same rules. An employer can add a fourth, for every user. "
              "The docs: files are concatenated into context rather than overriding each other."},

    pic("How the model gets it, and two limits",
        box(0.6, 2.2, 3.85, 2.2, ["Loaded whole", ("every session, every token", "slate")], size=24) +
        box(4.74, 2.2, 3.85, 2.2, ["Keep it short", ("under 200 lines", "slate")], fill="amber_tint", line="amber", size=24) +
        box(8.88, 2.2, 3.85, 2.2, ["Advice, not a lock", ("followed nearly always", "slate")], fill="red_tint", line="red", size=24) +
        say("It is text the model reads. It is not a setting the computer enforces."),
        "Every line of CLAUDE.md is in the window all the time, so a long file costs tokens on every turn and weakens each "
        "rule; the docs suggest under 200 lines. And the docs are plain: Claude treats CLAUDE.md and auto memory as context, "
        "not enforced configuration. For a rule that must never be broken, Claude Code has hooks, from the Claude Code lecture."),

    pic("Where we are", road(2) + say("CLAUDE.md: you write it, and all of it is loaded, every time."), "Next: the notes Claude writes for itself."),

    # ------------------------------------------------------------------ 3
    {"kind": "section", "thread": "Concept", "title": "Long-term memory Claude writes", "minutes": 13, "subtitle": "Part 3 of 5: auto memory"},

    {"kind": "compare", "title": "Two kinds of long-term memory",
     "left": ("CLAUDE.md", ["You write it", "Rules for the project", "In the project folder"], "plain"),
     "right_col": ("Auto memory", ["Claude writes it, as you work", "What it learned about you and the project", "In Claude's own folder on your laptop"], "good"),
     "caption": "Auto memory is switched on from the start.",
     "notes": "Auto memory is Claude's own notebook. The docs name four kinds of note: about the user, feedback you gave, "
              "the project, and where to find things. It is on by default. It is kept per project, on this computer only."},

    try_it(8, "Tell it what you like",
           "Asha's Bakery wants Rs 600000. Say that in one short line.\n\nRemember: I like amounts in lakhs.",
           "First: Rs 600000. Then: it says it saved a note", "Two messages in a new session. A lakh is 1,00,000. Watch for "
           "Claude writing a file in its memory folder.", watch="Two messages. Watch it write a note", where=NEW),

    try_it(9, "A new session, the same request", "Asha's Bakery wants Rs 600000. Say that in one short line.",
           "Rs 6 lakh", "Nobody told this session how you like amounts.", watch="Nobody told this session", where=NEW),

    ba("The same request, before and after one note", "Before", ["“Asha's Bakery is asking", " for Rs 600000.”"],
       "After", ["“Asha's Bakery wants", " Rs 6 lakh.”"],
       "Claude saved one note about you.", "It learns how you work, without a rule file.",
       "Both answers are real, from two sessions a minute apart. The only thing that changed between them is one small "
       "file in Claude's memory folder."),

    try_it(10, "Open the notebook", "What do you remember about me?\nShow the files and where they are saved.",
           "Two files: MEMORY.md and one note", "Claude prints the folder and the files. Read them aloud.",
           watch="Two files, and a folder name"),

    {"kind": "code", "title": "Ours: an index, and one note", "size": 18,
     "code": "C:\\Users\\you\\.claude\\projects\\C--dev-memory-demo\\memory\\\n\n"
             "MEMORY.md\n  - [Amounts in lakhs](amounts-in-lakhs.md)\n      user likes money figures in lakhs\n\n"
             "amounts-in-lakhs.md\n  type: user\n  The user likes amounts in lakhs (1 lakh = 100,000).\n  Present money figures that way.",
     "notes": "The rehearsal's real files, shortened. MEMORY.md is the index: one line for each note. Each note is its own "
              "small file. They are plain text: you can open them in Notepad. On a Mac the folder is "
              "/Users/your-name/.claude/projects, then the project's name, then memory."},

    pic("How the model reads auto memory",
        box(0.6, 2.2, 3.5, 1.5, ["MEMORY.md", ("the index", "slate")], fill="amber_tint", line="amber", size=23) +
        [L(4.2, 2.95, 5.2, 2.95)] +
        box(0.6, 4.0, 3.5, 1.5, ["The notes", ("one file each", "slate")], size=23) +
        [L(4.2, 4.75, 5.2, 4.75, dash=True, color="slate")] +
        window(5.3, 2.2, 3.6, [("Index: at every start", "amber_tint", "amber"), ("A note: when needed", "tint", "line")], head="The window") +
        [T(9.2, 2.3, 3.6, 3.2, ["The index is always loaded.", "", "Claude opens a note only when the index says it is relevant."], size=20, color="slate")],
        "The docs: the first 200 lines or 25 kilobytes of MEMORY.md load at session start; topic files are not loaded at "
        "startup, and Claude reads them on demand with its ordinary file-reading tool. So the index must say enough for "
        "Claude to know when to open a note. In our /context, memory files went from 27 tokens to 72 when the index arrived.",
        caption="An index always. The pages on demand."),

    pic("It also saves without being asked",
        box(0.6, 2.2, 5.9, 2.2, ["We said, once, in chat:", ("“Our bank's minimum cover", "slate"), ("ratio is 1.25.”", "slate")], size=22) +
        [L(6.55, 3.3, 6.8, 3.3, width=2.5)] +
        box(6.83, 2.2, 5.9, 2.2, ["A new session answered:", ("“1.25, going by what you told", "green"), ("me on 21 December 2026.”", "green")], fill="green_tint", line="green", size=22) +
        say("Claude decides what is worth keeping. So look at what it kept."),
        "A real surprise from the rehearsal, in a different empty folder. We never said remember. Claude judged that a bank's "
        "standing rule is worth keeping and saved a note. It did not save today's applicant in Try it 1: a passing detail. "
        "This varies from run to run, which is why you should read the notebook now and then."),

    try_it(11, "Make it forget", "Forget that I like amounts in lakhs.", "The note is gone from MEMORY.md",
           "You are in charge of the notebook: you can ask Claude to forget, or edit and delete the files yourself.",
           watch="Click Allow if it asks to delete"),

    ba("You are in charge of the notebook", "Before", ["MEMORY.md", " - Amounts in lakhs", "", "amounts-in-lakhs.md", " The user likes amounts", " in lakhs."],
       "After", ["MEMORY.md", " (empty)", "", "amounts-in-lakhs.md", " (empty)"],
       "Claude removed the note and its index line.", "Memory is plain text. Read it, edit it, delete it.",
       "Real. In our run Claude emptied both files; it left the empty note file behind because deleting needed a permission "
       "it was not given. Safety: never ask Claude to remember a password or an API key (a secret code that lets a program "
       "use a paid service). Memory files are ordinary text that anyone using your laptop can open."),

    pic("Where we are", road(3) + say("Auto memory: Claude writes it. An index is loaded; notes are opened when needed."), "Next: the full history."),

    # ------------------------------------------------------------------ 4
    {"kind": "section", "thread": "Concept", "title": "The full history", "minutes": 7, "subtitle": "Part 4 of 5: session records"},

    pic("Every session is saved. None is read",
        box(0.6, 2.2, 5.9, 2.2, ["Saved, word for word", ("one file for each session", "slate")], fill="green_tint", line="green", size=25) +
        box(6.83, 2.2, 5.9, 2.2, ["A new session", ("does not open them", "red")], fill="red_tint", line="red", size=25) +
        say("A record comes back only if you resume it, or ask Claude to search."),
        "A session record, or transcript, is the full text of one conversation: every message, every file read, every tool "
        "result. Claude Code saves one for each session in the .claude folder in your home folder, under projects. They are "
        "kept for 30 days unless you change the setting. They are not memory until something puts them back in a window."),

    try_it(12, "Find the records", "Where on this computer are my past conversations\nin this folder saved? How many are there?",
           "A folder name, and a count", "Claude looks in its own folder and counts the files. Each ends in .jsonl.",
           watch="One file for each session"),

    try_it(13, "Go back to the first session", "How much does today's applicant want?", "Rs 6,00,000, or Rs 6 lakh",
           "In the list of sessions on the left, click the very first one from Try it 1. Its whole conversation is put back in "
           "the window. Then type the question.", watch="The old conversation is back", where="Click your first session in the list. Then type this"),

    ba("The same question, a new session and a resumed one", "New session", ["How much does today's", "applicant want?", "", "“I can't tell who today's", " applicant is.”"],
       "The first session, resumed", ["How much does today's", "applicant want?", "", "“Asha's Bakery wants", " Rs 6 lakh.”"],
       "The old conversation was loaded again.", "Nothing is lost. It is only not loaded.",
       "Real. Notice the answer says Rs 6 lakh: when we resumed, the note about lakhs still existed, and a resumed session "
       "reads the memory files again from disk. A new session, asked to search the saved records, also found Rs 6,00,000: "
       "Claude can read the records as files when you ask."),

    pic("Where we are", road(4) + say("Session records: everything is kept, and loaded only when you go back."), "Next: an add-on from outside."),

    # ------------------------------------------------------------------ 5
    {"kind": "section", "thread": "Tools", "title": "Supermemory", "minutes": 8, "subtitle": "Part 5 of 5: a memory service from another company"},

    pic("Supermemory: memory kept outside Claude Code",
        box(0.6, 2.2, 3.85, 2.2, ["Who makes it", ("Supermemory, San Francisco", "slate")], size=23) +
        box(4.74, 2.2, 3.85, 2.2, ["What it is", ("an add-on and an online service", "slate")], fill="amber_tint", line="amber", size=23) +
        box(8.88, 2.2, 3.85, 2.2, ["Why people use it", ("one memory on every laptop and tool", "slate")], size=23) +
        say("It is not part of Claude and not made by Anthropic."),
        "Supermemory is a start-up founded by Dhravya Shah in 2025, backed by known investors; its code is open source. It "
        "offers a plugin, an add-on, for Claude Code. Claude Code's own memory stays on one laptop and in one project. A "
        "service like this keeps memory on its servers, so the same memory follows you to another laptop or another AI tool."),

    {"kind": "steps", "title": "How it works: store, sort, search, insert",
     "steps": [("Store", "After each answer, the conversation is sent to its servers"),
               ("Sort", "Facts are pulled out. A new fact replaces an old one"),
               ("Search", "Each new prompt is matched to memories by meaning"),
               ("Insert", "The matches are put into the context window")],
     "caption": "The last step is today's rule again: text put back into the window.",
     "notes": "From Supermemory's documents. Sorting happens in the background: short facts are extracted from the raw "
              "conversations and linked, so that a new fact updates or extends an old one, and temporary facts expire. "
              "Search by meaning uses embeddings, numbers that stand for the sense of a text, from the data and memory "
              "lecture. At the start of a session it also loads a short profile of you."},

    {"kind": "table", "title": "Built in, or Supermemory",
     "header": ["", "Claude Code's own memory", "Supermemory"], "widths": [3.2, 4.4, 4.5], "row_h": 0.62, "size": 18,
     "rows": [["Where it is kept", "Text files on your laptop", "The company's servers, in the USA"],
              ["How a memory is found", "An index is loaded; Claude opens notes", "A search by meaning, at each prompt"],
              ["Other laptops and tools", "No", "Yes"],
              ["Cost", "Included", "A free plan with limits, then paid"]],
     "caption": "For one person and one project, the built-in memory is enough.",
     "notes": "Supermemory's free plan included the Claude Code plugin when we checked on 21 December 2026; prices change. "
              "It also has a mode that runs only on your own computer, which we did not try."},

    pic("Before you install it: what leaves your laptop",
        box(0.6, 2.2, 5.9, 2.2, ["Sent to its servers", ("your conversation, and", "red"), ("what Claude read and ran", "red")], fill="red_tint", line="red", size=23) +
        box(6.83, 2.2, 5.9, 2.2, ["Its filter for secrets", ("its makers say it", "slate"), ("cannot catch everything", "slate")], size=23) +
        say("In this course we show it and do not install it. Never use it on an employer's data without permission."),
        "The plugin uploads the session's transcript, including tool calls and their results, after each response. A local "
        "filter removes things that look like passwords, and the plugin's own README says it cannot catch every secret. "
        "That is a decision for each student and each employer, not a reason to call the product unsafe. We did not run it: "
        "this part is from its documents. See Demos.md for how to try it at home."),

    pic("Where we are", road(5) + say("Five memories. One rule: text put back into the window."), "Now the two summary tables."),

    # ------------------------------------------------------------------ wrap
    {"kind": "table", "thread": "Concept", "title": "How the model reaches each memory",
     "header": ["Memory", "What is inside", "When it enters the window"], "widths": [2.8, 4.8, 4.5], "row_h": 0.6, "size": 18,
     "rows": [["Context window", "This session: messages, files, results", "It is the window"],
              ["CLAUDE.md", "Rules you wrote", "All of it, at every start"],
              ["Auto memory", "Notes Claude wrote", "The index at start; a note when needed"],
              ["Session records", "Every past conversation, in full", "Only if you resume, or ask"],
              ["Supermemory", "Facts drawn from your conversations", "A search at each prompt"]],
     "notes": "Students can photograph this slide. It answers the three questions for each memory: what is inside, where it "
              "is, and how the model gets to it."},

    {"kind": "table", "thread": "Concept", "title": "Which memory for which thing",
     "header": ["You have…", "Put it…"], "widths": [5.6, 6.5], "row_h": 0.6, "size": 19,
     "rows": [["A detail for today's task", "In the chat. Nothing more"],
              ["A rule for this project", "In CLAUDE.md"],
              ["How you like to work", "Say: Remember…"],
              ["Yesterday's unfinished work", "Resume that session"],
              ["A password or an API key", "Nowhere in any memory"]],
     "notes": "The last row is the safety rule. An API key is a secret code that lets a program use a paid service. Memory "
              "files, CLAUDE.md and session records are all plain text on the laptop."},

    {"kind": "table", "thread": "", "title": "If you get stuck", "header": ["You see", "What to do"], "widths": [5, 7], "row_h": 0.5, "size": 15,
     "rows": [["The new session in Try it 2 knows the applicant", "Claude saved a note by itself. Do Try it 10 to see it, then carry on"],
              ["/context shows nothing, or an error", "Type it alone, with nothing else in the message"],
              ["No New session button", "Look at the top of the list of sessions on the left"],
              ["Claude asks for permission", "Read what it wants to do. Today, click Allow"],
              ["It answers Rs 600000 after you said Remember", "Check you opened a new session in the same folder, memory-demo"],
              ["Your numbers differ from the slide", "Normal: every laptop has different tools switched on"],
              ["You cannot see the .claude folder", "It is hidden. Ask Claude: show me what is in your memory folder"],
              ["Anything else", "Copy the message and show your instructor"]],
     "notes": "Every Try it today is safe to repeat. To start again, make a new empty folder with a new name: a new folder has no memory."},

    ask("Check yourself: you told Claude a rule on Monday. On Tuesday it breaks the rule. Name three places to look.", "And which one would you fix?",
        "Answers: was it only said in chat, so that the new session never had it? Is it in CLAUDE.md? Did Claude save a "
        "note in auto memory? The fix: write the rule in CLAUDE.md, because all of it is loaded at every start."),

    {"kind": "bullets", "title": "On track if you can…", "thread": "",
     "bullets": ["Say what the context window is, and show yours with /context",
                 "Explain why a new session did not know the applicant",
                 "Show the CLAUDE.md you made, and say when it is loaded",
                 "Find Claude's note about you, and make Claude forget it",
                 "Go back to an old session and carry on",
                 "Say what Supermemory sends off your laptop"],
     "notes": "To keep today's work: memory-demo is a practice folder, not your team's repository, so there is nothing to "
              "commit (save to Git) or push (send to GitHub). Leave the folder where it is, or delete it."},
]
