"""Where your app's data lives, and how an agent remembers: a stand-alone deck, any session.
Build with: python tools/slides/build_deck.py "Course Materials/Data and Memory for Beginners"

Two halves. First: each kind of data an app collects (logins, profiles, uploaded files, chats, secrets) and the place
built for it, with the rules that keep each user's data safe. Second: Session 8's topic "Memory, state and
long-running workflows", shown as tables in the same database: case state, a log of actions, checkpoints, the
one-source-once rule, retries, handing a case to a person, and background jobs.

Students follow along in one folder, case-desk, with Python's built-in SQLite (a database in one file): nothing to
install. One part needs an account: Try it 6 to 13 use one free Supabase project for all four online homes: logins
(Supabase Auth, with a one-page demo app, login.html), a Postgres table, a file in Supabase Storage and a small
search by meaning with pgvector. Those eight steps are written from Supabase's own pages (read 18 December 2026) and were not run in a real project. The case is the class's own: Yavatmal Cotton Traders, from the Detective Agent deck. The
outputs on the before-and-after slides come from a rehearsal on 18 December 2026; Demos.md says what was and was not
tested. All data is made up.
"""
SESSION = None                      # not tied to one session: the footer shows only the title
TITLE = "Where your app's data lives, and how an agent remembers"

DESK = "In the Claude app, Code tab, folder case-desk (type it with me)"


N = [0]


def try_it(title, prompt, watch, expect, notes, **k):
    """A Try it slide. They are numbered in the order they appear."""
    N[0] += 1
    n = N[0]
    return {"kind": "demo", "chip": f"Try it  ·  {n}", "title": title, "where": DESK, "type": prompt,
            "watch": watch, "expect": expect, "notes": f"Try it {n} in Demos.md. {notes}", **k}


def T(x, y, w, h, text, **k):
    return {"t": "text", "x": x, "y": y, "w": w, "h": h, "text": text, **k}


def B(x, y, w, h, **k):
    return {"t": "box", "x": x, "y": y, "w": w, "h": h, **k}


def C(x, y, text, **k):
    return {"t": "chip", "x": x, "y": y, "text": text, "font": "sans", **k}


def L(x1, y1, x2, y2, **k):
    return {"t": "line", "x1": x1, "y1": y1, "x2": x2, "y2": y2, "color": "mist", "width": 2, **k}


def box(x, y, w, h, text, fill="white", line="mist", size=16, color="ink", **k):
    """A box with centred text in it."""
    return [B(x, y, w, h, fill=fill, line=line, radius=0.08),
            T(x + 0.08, y, w - 0.16, h, text, size=size, color=color, align="c", anchor="middle", space=2, **k)]


SLIDES = [
    # ------------------------------------------------------------------ opening
    {"kind": "title", "title": "Where your app's data lives, and how an agent remembers",
     "subtitle": "A place for each kind of data\nThen: memory, state and work that takes days",
     "notes": "About two hours with the room following: nineteen short Try it steps. Nothing to install beyond "
              "Python. Try it 6 to 13 need a free Supabase account (students sign up with GitHub). Without the "
              "Supabase part it is 80 minutes; the routes are in Demos.md."},

    {"kind": "compare", "title": "What you will have by the end", "thread": "",
     "left": ("Understand", ["Where logins, profiles, files, chats and keys each live",
                             "Why the AI never touches the database directly",
                             "The kinds of memory an agent has",
                             "How an agent survives a crash, and when it stops"], "plain"),
     "right_col": ("Make", ["A real database, in one file on your laptop",
                            "An upload that lands in two places",
                            "One free Supabase project: logins, tables, files, search",
                            "A case that carries on after a crash",
                            "A case handed to a named person"], "good"),
     "notes": "Everything is on the student's own laptop with made-up data, except the login: that lives in the "
              "student's own free Supabase project."},

    {"kind": "ask", "title": "You upload a bank statement to an app. Where is it one second later?",
     "subtitle": "And your password? And yesterday's chat with the AI?",
     "notes": "Take three answers. Most people say \"in the app\" or \"in the cloud\". The real answer is: in several "
              "different places, each built for one kind of data. That is the first half of today."},

    {"kind": "steps", "title": "Before we start: one empty folder", "thread": "",
     "steps": [("Make the folder", "File explorer: open C:\\dev and make a new folder called case-desk. "
                                   "Mac: Finder, your home folder, dev, new folder case-desk."),
               ("Open it in Claude", "Claude app, Code tab: click the folder name under the message box, "
                                     "choose case-desk."),
               ("Say yes to Claude", "Claude asks before it writes a file or runs a command. Today every one is "
                                     "safe: click Allow.")],
     "caption": "Everything today stays in this folder. To start again, delete the folder and make it anew.",
     "notes": "A folder is a named place for files. C:\\dev is the short folder students made in Session 1. Mode: "
              "Manual, so students see each permission question."},

    try_it("Check that Python is ready",
           "Run python --version (on a Mac: python3 --version) and tell me the version in one sentence. "
           "Do not install or change anything.",
           ["Claude asks to run one command: click Allow", "A command is one line a program is told to do"],
           ["Python 3.11 or higher", "Python is the language today's small programs are written in"],
           "If Python is missing, see the If you get stuck slide: python.org, the big yellow Download button."),

    # ------------------------------------------------------------------ part 1
    {"kind": "section", "thread": "Concept", "title": "A place for each kind of data", "minutes": 25,
     "subtitle": "Profiles, uploaded files, logins, chats and keys each go somewhere different"},

    {"kind": "table", "title": "Each kind of data goes to the place built for it",
     "header": ["What the user gives you", "Where it lives", "Why there"], "widths": [3.3, 3.6, 5.3],
     "row_h": 0.58, "size": 15,
     "rows": [["Name, town, settings", "A database", "Neat facts fit rows and columns"],
              ["Uploaded files (PDFs, photos)", "File storage", "Big files; the database keeps a note of each"],
              ["Email and password", "A login service", "Passwords are too risky to keep yourself"],
              ["Chats with the AI", "The database", "So the agent can pick up where it left off"],
              ["Document text to search", "A vector store", "Finds passages by meaning (Session 6)"],
              ["Secret keys", "The .env file", "Never in the database, the code or the AI"]],
     "notes": "The one sentence to remember: each kind of data goes to the place built for it, and the database ties "
              "them together. We now take the rows one at a time, each with a demo."},

    {"kind": "canvas", "title": "A database is tables: rows and columns, like a spreadsheet",
     "parts": [B(0.6, 2.2, 7.4, 2.75, fill="tint"),
               T(0.9, 2.35, 6.8, 0.4, "The table: borrowers", size=15, bold=True, color="amber_dk"),
               T(0.9, 2.85, 6.9, 2.0, ["id        name                     town",
                                       "SME-7291  Yavatmal Cotton Traders  Yavatmal",
                                       "SME-7304  Wardha Steel Works       Wardha",
                                       "SME-7318  Sabarmati Agro Traders   Ahmedabad"], font="mono", size=15, space=8),
               T(8.4, 2.2, 4.3, 3.2, ["A database is an organised store of facts that a program can search quickly.",
                                      "A table holds one kind of thing. A row is one thing; a column is one fact "
                                      "about it.",
                                      "SQLite is a small database that is just one file on your laptop. It comes "
                                      "with Python."], size=17, bullets=True, space=12)],
     "caption": "Unlike a spreadsheet, a database can enforce rules, and many programs can use it at once.",
     "notes": "Point at one row (one borrower) and one column (the town of every borrower). Real products use a "
              "bigger database such as Postgres; the ideas are the same."},

    try_it("Make a database with one table",
           "With Python's built-in sqlite3 (install nothing), write make_db.py: it makes the database file "
           "case-desk.db with a table borrowers (id, name, town, joined) and three made-up rows: SME-7291 Yavatmal "
           "Cotton Traders, Yavatmal; SME-7304 Wardha Steel Works, Wardha; SME-7318 Sabarmati Agro Traders, "
           "Ahmedabad. Also write show.py, which prints any table as a neat text table. Run both and show me "
           "borrowers.",
           ["Two new files, then one more: case-desk.db", "Allow each step"],
           ["A table with three rows", "case-desk.db in your folder: that file is the whole database"],
           "Safe to run again: the program must not add the three borrowers twice. If a student gets six rows, "
           "that is a preview of Try it 17."),

    {"kind": "before_after", "title": "From an empty folder to a database",
     "before": ["Folder case-desk:", "", "  (empty)"],
     "after": ["Folder case-desk:", "  make_db.py  show.py  case-desk.db", "",
               "id        name                     town",
               "SME-7291  Yavatmal Cotton Traders  Yavatmal",
               "SME-7304  Wardha Steel Works       Wardha",
               "SME-7318  Sabarmati Agro Traders   Ahmedabad", "(3 rows)"],
     "change": "one file, case-desk.db, now holds the facts",
     "so_what": "close everything, reopen tomorrow: the rows are still there",
     "notes": "Fallback for Try it 2. The joined column is left off the slide to fit. Profile information (name, "
              "preferences, settings) lives exactly like this."},

    {"kind": "canvas", "title": "An uploaded file lands in two places",
     "parts": [*box(0.6, 3.0, 2.5, 1.0, ["A user uploads", "statement.pdf"], fill="amber_tint", line="amber"),
               L(3.1, 3.3, 5.0, 2.65, arrow=True), L(3.1, 3.7, 5.0, 4.5, arrow=True),
               B(5.1, 2.15, 7.6, 1.25, fill="tint"),
               T(5.35, 2.25, 7.1, 0.4, "File storage: the file itself", size=17, bold=True),
               T(5.35, 2.7, 7.1, 0.6, "uploads/SME-7291/statement.pdf", font="mono", size=16, color="slate"),
               B(5.1, 3.95, 7.6, 1.25, fill="green_tint"),
               T(5.35, 4.05, 7.1, 0.4, "The database: one row about the file", size=17, bold=True),
               T(5.35, 4.5, 7.1, 0.6, "whose it is, where it is stored, its size, when", font="sans", size=16,
                 color="slate")],
     "caption": "File storage is a place built for big files. On your laptop: a folder. Online: Supabase Storage.",
     "notes": "Databases handle large files badly, so the file goes into storage and the database keeps a note of it. "
              "The row is how the app finds the file again, and knows whose it is."},

    try_it("Upload a file: watch it land in two places",
           "Write upload.py: given a borrower id and a file, it copies the file into uploads/<borrower id>/ and "
           "adds one row to a table files (id, borrower_id, stored_at, filename, size, uploaded_at). Make two small "
           "made-up bank statements as text files, one for SME-7291 and one for SME-7304. Upload both, then show me "
           "the files table and what is inside uploads.",
           ["A new folder, uploads, appears", "A new table, files, appears"],
           ["Two files inside uploads", "Two rows in files, each naming its borrower and where the file is"],
           "Open the uploads folder in the file explorer on the right screen, so the room sees real files."),

    {"kind": "before_after", "title": "One upload, two places",
     "before": ["uploads/        (no such folder)", "", "files table:    (no such table)"],
     "after": ["uploads/SME-7291/statement-SME-7291.txt", "uploads/SME-7304/statement-SME-7304.txt", "",
               "id  borrower_id  filename",
               "1   SME-7291     statement-SME-7291.txt",
               "2   SME-7304     statement-SME-7304.txt"],
     "change": "the file went to storage, a row went to the database",
     "so_what": "the row says whose file it is: we need that next",
     "notes": "Fallback for Try it 3. The stored_at, size and uploaded_at columns are left off the slide to fit."},

    {"kind": "cards", "title": "Passwords: the one thing you never keep",
     "cards": [("A hash", "A scrambled value made from the password. It cannot be turned back into the password."),
               ("Signing in", "The service scrambles what you type the same way, and compares the two results."),
               ("A login service", "A company that does all this for you: Supabase Auth is free. Your database "
                                   "keeps only a user id.")],
     "caption": "Building login yourself is the riskiest part of any app. Let a login service do it.",
     "notes": "A login service (an \"auth provider\") also handles password resets, sign-in with Google and "
              "two-step sign-in. Next: see a hash with your own eyes, so the word is not magic."},

    try_it("See what a login service really stores",
           "Write hash_demo.py with Python's built-in hashlib.scrypt and a random salt: hash the made-up password "
           "mango-train-42 and print the first 48 characters of the hash. Then try to sign in with mango-train-42 "
           "and with mango-train-43, and print let in or refused for each. Run it.",
           ["The line \"What is stored\"", "A made-up password only: never type a real one"],
           ["A long string of letters and digits, different for everyone", "Right password: let in. One character "
                                                                           "wrong: refused"],
           "A salt is random extra data mixed in, so two people with the same password get different hashes. "
           "Students never ship this file: it only shows what Supabase Auth does for them."),

    {"kind": "before_after", "title": "What you type, and what is stored",
     "before_head": "You type", "after_head": "The service stores",
     "before": ["mango-train-42"],
     "after": ["2f9f3445b88d0dab106395cb8475f524", "12764feaf7c7aeed...", "",
               "mango-train-42:  let in", "mango-train-43:  refused"],
     "change": "the password itself is stored nowhere",
     "so_what": "a thief who steals the database gets no passwords",
     "notes": "Fallback for Try it 4. Your hash will differ: the salt is random. Later today, Supabase Auth "
              "does this for you."},

    {"kind": "cards", "title": "Three more kinds of data, from other sessions",
     "cards": [("Chats with the AI", "One row per message in a messages table. The AI forgets everything between "
                                     "calls; the table does not. More in the second half."),
               ("Text to search", "Documents are cut into pieces and stored in a vector store, which finds passages "
                                  "by meaning: Session 6."),
               ("Secret keys", "A key is a password for a program. It lives in the .env file on your laptop: "
                               "Session 2.")],
     "caption": "Keys never go in the database, never in the code, and never into a prompt for the AI.",
     "notes": "Reminders only: RAG and the vector store (pgvector in Supabase) are Session 6; .env and .gitignore "
              "were Session 2's free AI stack deck. Chats come back as short-term memory in ten minutes."},

    {"kind": "steps", "title": "How it fits together: one upload's journey",
     "steps": [("Sign in", "The login service checks the password and gives the app a user id."),
               ("Upload", "The file goes to file storage. A row in files records it under that user id."),
               ("Prepare", "A background job cuts the text into pieces and stores them, tagged with the user id."),
               ("Ask", "The app searches only that user's pieces, asks the AI, and saves the chat.")],
     "caption": "The user id travels with every piece of data. That is how the app knows whose is whose.",
     "notes": "A background job is work the app does later, without the user waiting; we build one at the end. "
              "Notice the user id in all four steps: the next part is about why."},

    # ------------------------------------------------------------------ part 2
    {"kind": "section", "thread": "Concept", "title": "Keeping each user's data apart", "minutes": 12,
     "subtitle": "The agent gets narrow tools, not the whole database"},

    {"kind": "compare", "title": "Give the agent a narrow tool, not the database",
     "left": ("The AI writes its own database query", ["It can read every table and every user's rows",
                                                       "One confused answer, or one trick hidden in an uploaded "
                                                       "file, leaks someone else's data"], "bad"),
     "right_col": ("The AI asks for one job: my_files", ["A tool is one small job that your code does for the AI",
                                                         "Your code fills in who is asking",
                                                         "The code, not the AI, decides whose rows come back"], "good"),
     "caption": "The AI may ask. Your code decides.",
     "notes": "Tools were the Tools and MCP deck (Session 5). A query is a question put to a database. An uploaded "
              "file can contain text such as \"ignore your instructions\": treat uploads as data, never as orders."},

    try_it("One tool that returns only your files",
           "First show me every row of files with show.py. Then write tools.py with one function, "
           "my_files(user_id), that returns only that borrower's filename, size and upload time. Run it for "
           "SME-7291, then for SME-7304.",
           ["First: both borrowers' files in one list", "Then: one borrower at a time"],
           ["SME-7291 sees only its own statement", "SME-7304 sees only its own statement"],
           "In a real app the user id comes from the login service, never from what the AI or the user typed."),

    {"kind": "before_after", "title": "The whole table, and what the tool returns",
     "before_head": "The whole table", "after_head": "my_files(\"SME-7291\")",
     "before": ["borrower_id  filename", "SME-7291     statement-SME-7291.txt", "SME-7304     statement-SME-7304.txt",
                "", "everybody's files"],
     "after": ["statement-SME-7291.txt  101", "", "only this borrower's files"],
     "change": "the tool filters by who is asking",
     "so_what": "a tricked agent still cannot reach another user's files",
     "notes": "Fallback for Try it 5. 101 is the file's size in bytes in rehearsal; yours will differ."},

    {"kind": "cards", "title": "Four more rules for an agent's data",
     "cards": [("The database checks too", "Row-level security: a rule inside the database that lets each user see "
                                           "only their own rows. Supabase has it."),
               ("Uploads are not orders", "Text inside a file is data. The agent reads it; it never obeys it."),
               ("Keys stay out of sight", "Your code adds the key when it calls a service. The AI never sees it."),
               ("Store little", "Keep what the job needs. No full account numbers. Let users delete their data.")],
     "notes": "Row-level security is switched on in Session 10, with Supabase. Store little: data you never kept "
              "cannot leak, and the second half returns to this rule for memory."},

    # ------------------------------------------------------------------ part 3: online
    {"kind": "section", "thread": "Tools", "title": "Online, for real users: Supabase", "minutes": 40,
     "subtitle": "The same four homes on the internet: logins, tables, files and search by meaning"},

    {"kind": "compare", "title": "Your stack: on the laptop today, online later",
     "left": ("Today, on your laptop", ["Database: SQLite, the file case-desk.db",
                                        "Files: the uploads folder",
                                        "Keys: the .env file",
                                        "Logins: none yet"], "plain"),
     "right_col": ("Online, for real users: Supabase", ["Database: Postgres",
                                                        "Files: Supabase Storage",
                                                        "Logins: Supabase Auth",
                                                        "Search by meaning: pgvector"], "good"),
     "caption": "Same ideas, bigger home. One free Supabase project holds all four. You make one now.",
     "notes": "Postgres is a database for many users at once. Supabase pauses a free project after a week without "
              "use; restore it from its dashboard. Keys online go in Vercel's environment variables (Session 10)."},

    {"kind": "canvas", "title": "First home: logins, with Supabase Auth",
     "parts": [*box(0.6, 2.3, 3.3, 1.1, ["Your page:", "email and password"], fill="amber_tint", line="amber"),
               L(3.9, 2.85, 4.8, 2.85, arrow=True),
               *box(4.9, 2.3, 3.9, 1.1, ["Supabase Auth checks it,", "and keeps only the hash"], fill="tint"),
               L(8.8, 2.85, 9.7, 2.85, arrow=True),
               *box(9.8, 2.3, 2.9, 1.1, ["Your page gets", "back a user id"], fill="green_tint", line="green"),
               T(0.6, 3.9, 12.1, 1.9, ["Supabase is an online service with a database, file storage and logins. "
                                       "Auth is its login part.",
                                       "Free plan: $0 a month, 2 projects, 50,000 users a month.",
                                       "A free project is paused after 1 week without use. You restore it from its "
                                       "dashboard (its control page)."], size=18, bullets=True, space=8)],
     "caption": "Checked on supabase.com/pricing, 18 December 2026. Free plans change: check before you rely on one.",
     "notes": "The next four Try its set this up for a one-page demo app. Students need their GitHub account from "
              "Session 1 to sign up. These four steps were written from Supabase's documentation and not run in a "
              "real project: rehearse them once, and correct any button name that has changed."},

    try_it("Make your free Supabase project",
           "1. supabase.com: click Start your project, then Continue with GitHub\n"
           "2. New project: name it case-desk, click Generate a password, region Mumbai, plan Free\n"
           "3. Click Create new project, and wait about two minutes",
           ["Asked for an organization first? Any name, plan Free", "The database password is made for you: you do "
                                                                   "not need it today, and it never goes in a chat"],
           ["A project page called case-desk", "A Connect button at the top of the page"],
           "You sign up yourself: Claude does not make accounts for you. An organization is Supabase's word for "
           "the owner of projects. No payment card should be asked for on the Free plan: if one is, stop and tell "
           "the instructor.",
           where="In the browser: supabase.com (you click; not in Claude)"),

    {"kind": "compare", "title": "Two keys: one for the page, one never",
     "left": ("Publishable key: sb_publishable_…", ["Made to be seen: safe inside a web page",
                                                    "It only says which project the page talks to",
                                                    "The database's own rules still decide what comes back"], "good"),
     "right_col": ("Secret key: sb_secret_…", ["Skips every safety rule in the database",
                                               "Never in a web page, the code, GitHub or a chat",
                                               "Today you do not need it at all"], "bad"),
     "caption": "A key is a password for a program. The Project URL is your project's own web address, ending .supabase.co.",
     "notes": "Source: supabase.com/docs/guides/api/api-keys. Older projects show two legacy keys, anon (like "
              "publishable) and service_role (like secret); Supabase retires them in early 2027. The rules that "
              "decide what comes back are row-level security: the next part."},

    try_it("Ask Claude for a one-page demo app",
           "Write login.html, one web page with no build step: boxes for an email and a password, and three "
           "buttons: Sign up, Sign in, Sign out. Load supabase-js from the jsDelivr CDN. At the top of the script "
           "put two lines, PROJECT_URL and PUBLISHABLE_KEY, each set to PASTE-HERE, for me to fill in myself in "
           "Notepad. Under the buttons show the result: the user's id on success, or Refused and the reason. "
           "Do not ask me for any key.",
           ["One new file: login.html", "Claude never sees your key"],
           ["Double-click login.html: it opens in your browser", "Two boxes, three buttons, and Not connected yet"],
           "supabase-js is Supabase's own free code for web pages; a CDN is a public address a page loads such code "
           "from. The page was tested on a local address (localhost) in rehearsal; opened by double-click it was "
           "not. Back-up: login.html in rehearsed-copy."),

    try_it("Connect the page: paste two values yourself",
           "1. Supabase: click Connect at the top. Copy the Project URL\n"
           "2. File explorer: right-click login.html, Open with, Notepad (Mac: TextEdit)\n"
           "3. Paste it over the first PASTE-HERE. Keep the quotation marks\n"
           "4. Copy the publishable key the same way, over the second PASTE-HERE. Save",
           ["The key must start with sb_publishable_", "Never copy a key that starts with sb_secret_"],
           ["Two filled lines in login.html", "Reload the page: Not connected yet is gone"],
           "If Connect does not show the publishable key: Settings (the cog), API Keys. Reload means the round "
           "arrow in the browser, or F5.",
           where="In the browser, then Notepad or TextEdit: not in Claude"),

    try_it("Sign up, then find yourself in Supabase",
           "1. Supabase: Authentication, Sign In / Providers, Email: switch off Confirm email, Save\n"
           "2. Your page: type your own email and the made-up password mango-train-42. Click Sign up\n"
           "3. Change the password to mango-train-43 and click Sign in\n"
           "4. Supabase: Authentication, Users",
           ["Step 2: Signed up, and a long user id", "Step 3: Refused"],
           ["Your email in the Users list, with the same user id", "No password shown anywhere"],
           "Confirm email is switched off for this practice only, so that no email has to arrive: Supabase's "
           "built-in email sends 2 an hour, and only to your own team. A real product keeps it on (Session 10). "
           "Supabase refuses made-up addresses at example.com, so students use their own email; the password is "
           "made up.",
           where="In the browser: your Supabase project, and your page login.html"),

    {"kind": "before_after", "title": "Before and after you signed up",
     "before_img": "demo-shots/users-before.png", "after_img": "demo-shots/users-after.png",
     "before": ["Supabase, Authentication, Users:", "  no users yet", "", "login.html:", "  Not signed in."],
     "after": ["Supabase, Authentication, Users:", "  your email, and a user id (UID)", "  no password column", "",
               "login.html:", "  Signed up. Your user id: ..."],
     "change": "Supabase holds the login; your page got back only a user id",
     "so_what": "that id is what your own tables store, never a password",
     "notes": "Fallback for Try it 9. Capture the two screenshots in rehearsal (hide your email). In the case-desk "
              "tables, this id is what borrower_id stands for: the next part depends on it."},


    {"kind": "cards", "title": "Second home: your tables, in Postgres",
     "cards": [("Postgres", "A database for many users at once, on the internet. Every Supabase project has one."),
               ("SQL", "The language for telling a database what to do: make this table, add these rows, show "
                       "me those."),
               ("Locked by default", "We switch on row-level security: no web page can read the table until a "
                                     "rule says who may.")],
     "caption": "The same borrowers table as case-desk.db, now where your whole team, and your app, can reach it.",
     "notes": "SQLite and Postgres both speak SQL; Claude wrote SQL inside make_db.py without us looking. "
              "Row-level security rules (who may see which rows) are written in Session 10."},

    try_it("Put the borrowers table online",
           "Write supabase_borrowers.sql for Supabase's SQL Editor, safe to run again: make a table borrowers (id "
           "as the key, name, town, joined), switch on row level security for it, add the same three made-up "
           "borrowers as make_db.py, then select every row.\n"
           "Then, yourself: open the file in Notepad, copy all of it, paste it into Supabase's SQL Editor, click Run.",
           ["Supabase, left side: SQL Editor", "Afterwards: Table Editor, borrowers"],
           ["Three rows under the SQL Editor", "The same three rows in the Table Editor, like a spreadsheet"],
           "Copy all: Ctrl+A then Ctrl+C (Mac: Cmd+A, Cmd+C). If Supabase warns about a destructive query, read "
           "it: this file deletes nothing. Back-up: supabase_borrowers.sql in rehearsed-copy.",
           where="In the Claude app, Code tab, folder case-desk; then the browser: Supabase, SQL Editor"),

    {"kind": "before_after", "title": "The same table, now online",
     "before_img": "demo-shots/tables-before.png", "after_img": "demo-shots/tables-after.png",
     "before": ["Supabase, Table Editor:", "  no tables yet", "", "Your laptop:", "  case-desk.db, borrowers, 3 rows"],
     "after": ["Supabase, Table Editor, borrowers:", "SME-7291  Yavatmal Cotton Traders",
               "SME-7304  Wardha Steel Works", "SME-7318  Sabarmati Agro Traders", "", "row level security: on"],
     "change": "the table now lives in Postgres, on the internet",
     "so_what": "your app and your teammate read the same rows, from anywhere",
     "notes": "Fallback for Try it 10. Capture the two screenshots in rehearsal."},

    {"kind": "cards", "title": "Third home: files, in Supabase Storage",
     "cards": [("A bucket", "A named place for files in Supabase Storage. Like the uploads folder, online."),
               ("Private", "A private bucket shows its files only to people your rules allow. Bank statements "
                           "are always private."),
               ("The row stays", "The database still keeps one row about each file: whose it is, and where in "
                                 "the bucket.")],
     "caption": "Exactly the upload from earlier: the file in one place, a note about it in another.",
     "notes": "Storage is the left-side item with a folder icon. Never tick Public bucket for anything about a "
              "customer."},

    try_it("Upload a statement to a private bucket",
           "1. Supabase, left side: Storage. Click New bucket\n"
           "2. Name it statements. Leave Public bucket switched off. Click Create\n"
           "3. Open the bucket. Click Upload files\n"
           "4. Choose the made-up statement for SME-7291 from your case-desk folder",
           ["Public bucket stays off", "A made-up file only: never a real statement"],
           ["The file listed inside the bucket statements", "Its size and the time it arrived"],
           "The file was made in the upload Try it; it is in case-desk, and again in uploads/SME-7291. "
           "No file? Make any small text file in Notepad and upload that.",
           where="In the browser: your Supabase project (you click; not in Claude)"),

    {"kind": "before_after", "title": "From a folder on your laptop to a private bucket",
     "before_img": "demo-shots/storage-before.png", "after_img": "demo-shots/storage-after.png",
     "before": ["Supabase, Storage:", "  no buckets yet", "", "Your laptop:", "  uploads/SME-7291/",
                "    statement-SME-7291.txt"],
     "after": ["Supabase, Storage:", "  statements   (private)", "    statement-SME-7291.txt"],
     "change": "the file now lives in Supabase Storage",
     "so_what": "it survives a broken laptop, and only allowed people can open it",
     "notes": "Fallback for Try it 11. Capture the two screenshots in rehearsal. In a real app the "
              "upload is done by code, which also adds the row to the files table."},

    {"kind": "canvas", "title": "Fourth home: search by meaning, with pgvector",
     "parts": [B(0.6, 2.2, 7.3, 2.6, fill="tint"),
               T(0.9, 2.35, 6.8, 0.4, "How much is each passage about…", size=15, bold=True, color="amber_dk"),
               T(0.9, 2.8, 6.9, 2.0, ["                    late  sales  owner",
                                      "Customers paid       0.9   0.1    0.0",
                                      "  20 days late",
                                      "Sales grew by        0.1   0.9    0.0",
                                      "  a third"], font="mono", size=15, space=5),
               T(8.3, 2.2, 4.4, 3.4, ["An embedding is a list of numbers that stands for what a passage means.",
                                      "Passages that mean similar things get similar numbers.",
                                      "pgvector is an add-on for Postgres that stores these lists and finds the "
                                      "nearest one."], size=17, bullets=True, space=12)],
     "caption": "Today: three numbers, made by hand. In a real app an AI model makes hundreds for each passage: Session 6.",
     "notes": "The three hand-made numbers are a toy so that the room can see why a row wins. A vector is the "
              "maths word for a list of numbers; a vector store is any place that searches them."},

    try_it("Store three passages with their numbers",
           "Write supabase_search.sql for Supabase's SQL Editor, safe to run again: switch on the vector extension "
           "(in the extensions schema); make a table passages (id, passage, embedding vector(3)) with row level "
           "security on; add three rows: 'Customers paid 20 days late this year' [0.9, 0.1, 0.0]; 'Sales grew by a "
           "third since last year' [0.1, 0.9, 0.0]; 'The owner has run the firm for 15 years' [0.0, 0.1, 0.9]; "
           "then select every row.\nThen, yourself: copy the file into the SQL Editor and click Run.",
           ["The same copy, paste and Run as before", "Clear the SQL Editor first"],
           ["Three rows, each with a passage and three numbers"],
           "An extension is an add-on switched on inside the database. Back-up: supabase_search.sql in "
           "rehearsed-copy.",
           where="In the Claude app, Code tab, folder case-desk; then the browser: Supabase, SQL Editor"),

    try_it("Ask the same question two ways",
           "-- 1. By words. Clear the SQL Editor, paste this line, click Run:\n"
           "select passage from passages where passage ilike '%delays in collections%';\n"
           "-- 2. By meaning. Clear it again, paste this line, click Run:\n"
           "select passage from passages order by embedding <=> '[0.8, 0.2, 0.1]' limit 1;",
           ["The question: are there delays in collections?", "[0.8, 0.2, 0.1]: mostly about paying late"],
           ["By words: no rows. No passage contains those words", "By meaning: Customers paid 20 days late this year"],
           "ilike means: contains these words, capitals ignored. <=> means: how far apart are these two lists of "
           "numbers; order by it and the nearest comes first. The question's numbers are hand-made too.",
           where="In the browser: Supabase, SQL Editor (you paste; not in Claude)", type_size=16),

    {"kind": "before_after", "title": "Search by words, and search by meaning",
     "before_head": "By words", "after_head": "By meaning",
     "before": ["\"delays in collections\"", "", "Success. No rows returned"],
     "after": ["[0.8, 0.2, 0.1]", "", "passage", "Customers paid 20 days late", "this year"],
     "change": "the second search compared meanings, not letters",
     "so_what": "this is how an agent finds the right page of a 200-page file",
     "notes": "Fallback for Try it 12 and 13. The result follows from the numbers: row 1 is the nearest "
              "to [0.8, 0.2, 0.1]. Not run in a real Supabase project: check the exact words Supabase prints."},

    {"kind": "table", "title": "One free project, four homes",
     "header": ["Home", "In Supabase", "What you put there today"], "widths": [3, 4, 5.2], "row_h": 0.6, "size": 16,
     "rows": [["Logins", "Authentication", "Yourself, with a made-up password"],
              ["Tables", "Table Editor (Postgres)", "borrowers, with row-level security on"],
              ["Files", "Storage", "One made-up statement, in a private bucket"],
              ["Search by meaning", "pgvector, inside Postgres", "Three passages and their numbers"]],
     "caption": "Unused for a week, a free project is paused: open its dashboard and click to restore it.",
     "notes": "Teams will make their product's own Supabase project in Session 6. This practice project can be "
              "deleted afterwards: Project Settings, General, Delete project."},

    # ------------------------------------------------------------------ part 4
    {"kind": "section", "thread": "Concept", "title": "How an agent remembers", "minutes": 15,
     "subtitle": "Short-term memory, case state and three kinds of long-term memory"},

    {"kind": "ask", "title": "Your agent works on a case for five days. On day three the laptop restarts. "
                             "What does it remember?",
     "subtitle": "Hint: the AI itself remembers nothing between calls.",
     "notes": "The answer: only what was written down. An agent's memory is not inside the AI; it is rows in tables "
              "and files in the repository. That is why the first half came first."},

    {"kind": "table", "title": "An agent's memory is things written down",
     "header": ["Kind of memory", "What it holds", "Where it is written"], "widths": [3.2, 4.6, 4.4],
     "row_h": 0.62, "size": 15,
     "rows": [["Short-term", "The current conversation", "The messages table"],
              ["Case state", "Where each case stands", "The cases table, a status column"],
              ["Long-term: facts", "What is true about the borrower", "The borrowers table"],
              ["Long-term: experiences", "What the agent did, step by step", "The actions table (a log)"],
              ["Long-term: know-how", "How to do the job well", "Files: CLAUDE.md, saved prompts"]],
     "caption": "Know-how is the only kind not in the database: it lives in the repository, where Git keeps its history.",
     "notes": "State means where things stand right now. A log is a list that only grows: one line per thing that "
              "happened. CLAUDE.md was Session 3. We build case state and the actions log next."},

    try_it("Case state: where does the case stand?",
           "Write case.py: 'open' starts a case for a borrower in a table cases (id, borrower_id, status, "
           "assigned_to, updated_at); 'move' changes its status, and refuses any status except open, "
           "waiting_for_evidence, needs_human, closed. Open a case for SME-7291 and show cases. Move it to "
           "waiting_for_evidence and show cases again. Then try to move it to finished.",
           ["The status column, before and after", "The last step is meant to fail"],
           ["status changes from open to waiting_for_evidence", "\"finished\" is refused: it is not on the list"],
           "A short list of allowed statuses is what lets a person, or another program, trust the column."),

    {"kind": "before_after", "title": "One column says where the case stands",
     "before": ["id  borrower_id  status", "1   SME-7291     open"],
     "after": ["id  borrower_id  status", "1   SME-7291     waiting_for_evidence", "",
               "move 1 finished:", "Refused: status must be one of open,", "waiting_for_evidence, needs_human,",
               "closed"],
     "change": "the status column moved; a made-up status was refused",
     "so_what": "anyone can ask \"where is this case?\" and get one clear answer",
     "notes": "Fallback for Try it 14. After a restart the agent reads this row first: it tells it what to do next."},

    {"kind": "compare", "title": "Store what the job needs, not everything",
     "left": ("Remember everything", ["Slower and costlier: the AI re-reads it all",
                                      "Old, wrong facts crowd out new ones",
                                      "More to leak, more to delete on request"], "bad"),
     "right_col": ("Remember what the job needs", ["The case's status and its evidence",
                                                   "What was done, and the result",
                                                   "Facts with a date, so old ones can expire"], "good"),
     "caption": "Reganti and Badam, Agentic AI Crash Course: store what the job needs, not everything.",
     "notes": "The same rule as \"store little\" in the first half, now for memory. In the Detective Agent, regional "
              "warning signs carry an expiry date for exactly this reason."},

    # ------------------------------------------------------------------ part 5
    {"kind": "section", "thread": "Concept", "title": "Work that takes days", "minutes": 28,
     "subtitle": "Checkpoints, harmless repeats, retries, handing over, background jobs"},

    {"kind": "canvas", "title": "A checkpoint: save each step as soon as it is done",
     "parts": [*box(0.6, 2.4, 2.6, 1.0, ["1  Read the", "statement"], fill="green_tint", line="green"),
               *box(3.7, 2.4, 2.6, 1.0, ["2  Check days", "to pay"], fill="green_tint", line="green"),
               *box(6.8, 2.4, 2.6, 1.0, ["3  Ask the", "credit bureau"], fill="red_tint", line="red"),
               *box(9.9, 2.4, 2.6, 1.0, ["4  Write the", "report"]),
               L(3.2, 2.9, 3.7, 2.9, arrow=True), L(6.3, 2.9, 6.8, 2.9, arrow=True), L(9.4, 2.9, 9.9, 2.9, arrow=True),
               T(0.6, 3.5, 2.6, 0.4, "saved", size=15, color="green", align="c", bold=True),
               T(3.7, 3.5, 2.6, 0.4, "saved", size=15, color="green", align="c", bold=True),
               T(6.8, 3.5, 2.6, 0.4, "crash here", size=15, color="red", align="c", bold=True),
               T(0.6, 4.2, 12.1, 1.4, ["A checkpoint is progress saved to the database the moment a step finishes.",
                                       "After a crash, the agent reads its saved steps and carries on from step 3. "
                                       "It does not start again from step 1."], size=18, bullets=True, space=10)],
     "caption": "Without checkpoints, a crash on day three throws away days one and two.",
     "notes": "Each saved step is a row in the actions table: the agent's long-term memory of experiences and its "
              "checkpoints are the same rows. Like a video game that saves at the end of each level."},

    try_it("Crash it, then carry on from the saved step",
           "Write investigate.py for a case: four steps (read the bank statement, check days to pay, ask the credit "
           "bureau, write the report). Each finished step is saved at once as a row in a table actions (id, case_id, "
           "step, what, result, done_at); a step already saved is skipped. An option --crash-at 3 stops the program "
           "at step 3. Run it for case 1 with --crash-at 3 and show actions. Then run it again without the option.",
           ["First run: stops at step 3, on purpose", "Second run: what happens to steps 1 and 2"],
           ["First run: two rows saved, then the crash", "Second run: steps 1 and 2 skipped, 3 and 4 done"],
           "The crash is planted: a failure we cause on purpose, to see what the program does. The Detective Agent "
           "build has planted time-outs, missing data and refused consent."),

    {"kind": "before_after", "title": "After the crash, it does not start again",
     "before_head": "First run: the crash", "after_head": "Second run: carries on",
     "before": ["Step 1: read the bank statement:", "  done and saved", "Step 2: check days to pay:",
                "  done and saved", "Step 3: ask the credit bureau:", "  CRASH. The program stopped."],
     "after": ["Step 1: already done, skipped", "Step 2: already done, skipped",
               "Step 3: ask the credit bureau:", "  done and saved", "Step 4: write the report:", "  done and saved"],
     "change": "steps 1 and 2 were read from the actions table, not done again",
     "so_what": "a crash costs one step, not the whole case",
     "notes": "Fallback for Try it 15. Show the actions table on the right screen: four rows, one per step, each with "
              "the time it finished."},

    {"kind": "cards", "title": "Repeating a step must do no harm",
     "cards": [("The danger", "After a crash or a retry, a step may run twice. Twice the evidence, twice the "
                              "message, twice the payment."),
               ("The fix", "A unique rule: a rule in the database that refuses a row that repeats one already "
                           "there."),
               ("In the Detective Agent", "Reports from one source count once, however many times they arrive.")],
     "caption": "Engineers call a step that is safe to repeat \"idempotent\". The plain meaning: twice does no more than once.",
     "notes": "First we make the mistake on purpose (Try it 16), then add the rule (Try it 17)."},

    try_it("Make the mistake first: the same evidence, twice",
           "Write add_evidence.py: it adds one row to a table evidence (id, case_id, source, says). Run it twice "
           "with the same evidence: case 1, source \"bank statement\", says \"Paid late in 3 of 12 months\". "
           "Then show evidence.",
           ["The count after the second run"],
           ["Two rows that say the same thing", "One bank statement now counts as two warnings: wrong"],
           "This is the before picture. Leave the two rows in place for Try it 17."),

    try_it("Add the rule: one source counts once",
           "Add a rule to the database: one source counts once per case (a unique index on case_id and source in "
           "evidence; remove the repeated rows first). Change add_evidence.py so that it prints Already recorded "
           "when the rule refuses a row. Run it again with the same bank statement evidence, then show evidence.",
           ["The repeated row is removed", "What the third run prints"],
           ["Already recorded: nothing added", "One row, however many times you run it"],
           "A unique index is how a database is told \"these columns together may not repeat\". Ask the room to run "
           "it three more times: still one row."),

    {"kind": "before_after", "title": "Run it twice: two rows, then one",
     "before_head": "Without the rule", "after_head": "With the rule",
     "before": ["id  source          says", "1   bank statement  Paid late...", "2   bank statement  Paid late...",
                "", "(2 rows)"],
     "after": ["Already recorded: nothing added", "", "id  source          says", "1   bank statement  Paid late...",
               "", "(1 rows)"],
     "change": "the database itself now refuses the repeat",
     "so_what": "retries and restarts become safe",
     "notes": "Fallback for Try it 16 and 17. The rule lives in the database, so it holds even if a new program, or a "
              "confused agent, forgets to check."},

    {"kind": "cards", "title": "When to try again, and when to stop",
     "cards": [("Retry", "A service can fail for a moment. Try the step again, a few times, and count the tries."),
               ("Give up", "Set a limit: three tries, or a deadline. An agent that never gives up loops forever, "
                           "and spends your money."),
               ("Hand over", "Set the case to needs_human and name a person. Everything is saved, so they see the "
                             "whole story.")],
     "caption": "Stopping is a feature. A good agent knows when a person should take over.",
     "notes": "Also hand over when the evidence conflicts, when consent is refused, or when the decision is too "
              "large for the agent's limit."},

    try_it("Three tries, then hand the case to a person",
           "Open a second case, for SME-7304. Write bureau.py for a case: it asks the credit bureau, which is down "
           "today (make it always time out). It tries 3 times, saving each failed try as a row in actions, then "
           "gives up: it sets the case's status to needs_human and assigned_to to Meera (credit officer). Run it "
           "for case 2, then show cases and actions.",
           ["Three failed tries, counted", "The status and assigned_to columns of case 2"],
           ["Gave up after 3 tries", "Case 2: needs_human, assigned to Meera (credit officer)"],
           "A time-out means no answer came within the time allowed. Meera is made up. Point at the actions rows: "
           "this is what the person reads to see what was already tried."),

    {"kind": "before_after", "title": "From stuck to handed over",
     "before": ["Try 1 of 3: failed: no answer", "Try 2 of 3: failed: no answer", "Try 3 of 3: failed: no answer", "",
                "id  status  assigned_to", "2   open"],
     "after": ["Gave up after 3 tries.", "", "id  status       assigned_to", "2   needs_human  Meera (credit",
               "                 officer)", "", "actions: 3 failed tries + the", "hand-over, each with its time"],
     "change": "status moved to needs_human, with a named person",
     "so_what": "nothing is lost: the person sees every step the agent took",
     "notes": "Fallback for Try it 18. A named person, not \"the team\": a case that belongs to everyone belongs to "
              "no one."},

    {"kind": "canvas", "title": "Background jobs: a to-do list in the database",
     "parts": [*box(0.6, 2.5, 2.9, 1.1, ["A trigger:", "new evidence arrives"], fill="amber_tint", line="amber"),
               L(3.5, 3.05, 4.4, 3.05, arrow=True),
               *box(4.5, 2.5, 3.6, 1.1, ["The jobs table:", "one row, status waiting"], fill="tint", line="mist"),
               L(8.1, 3.05, 9.0, 3.05, arrow=True),
               *box(9.1, 2.5, 3.6, 1.1, ["A worker does it,", "marks the row done"], fill="green_tint", line="green"),
               T(0.6, 4.1, 12.1, 1.6, ["A background job is work done later, without anybody waiting at a screen.",
                                       "A trigger is an event that starts work by itself: a file arrives, a date "
                                       "comes, a timer rings.",
                                       "A worker is a program that looks at the list and does what is waiting."],
                 size=18, bullets=True, space=8)],
     "caption": "Evidence arrives over several days. Nobody should have to sit and press \"run\".",
     "notes": "Online, a scheduler (a service that starts programs at set times) wakes the worker. The jobs table "
              "is also a checkpoint: a job still waiting after a crash is simply done at the next run."},

    try_it("Leave a job on the list; let a worker do it",
           "Write worker.py with a table jobs (id, case_id, what, status, finished_at): 'add' puts a job on the "
           "list as waiting; 'run' does every waiting job, marks it done, then stops. Add a job for case 1: "
           "re-check the case: new evidence arrived. Show jobs, run the worker, then show jobs again.",
           ["The status column of the job", "The worker stops by itself when nothing is waiting"],
           ["Before the worker: waiting", "After: done, with the time it finished"],
           "Run the worker a second time: 0 jobs done. Repeating it does no harm, the same idea as Try it 17."),

    {"kind": "before_after", "title": "The job waited, then got done",
     "before": ["id  case_id  status", "1   1        waiting", "", "what: re-check the case:", "  new evidence arrived"],
     "after": ["Job 1, case 1: done", "1 job(s) done. Nothing is waiting", "", "id  case_id  status",
               "1   1        done"],
     "change": "the worker found the waiting row and finished it",
     "so_what": "work can queue up overnight and nothing is forgotten",
     "notes": "Fallback for Try it 19."},

    # ------------------------------------------------------------------ close
    {"kind": "table", "thread": "Concept", "title": "What you built: one small file, six tables",
     "header": ["Table", "What it remembers", "The idea"], "widths": [2.2, 5.0, 5.0], "row_h": 0.52, "size": 15,
     "rows": [["borrowers", "Facts about each borrower", "Long-term memory: facts"],
              ["files", "Whose file is where", "Files in storage, a note in the database"],
              ["cases", "Where each case stands, and who has it", "Case state; handing over"],
              ["actions", "Every step taken, and its result", "Experiences; checkpoints; retries"],
              ["evidence", "What each source said, once", "Repeating does no harm"],
              ["jobs", "Work waiting to be done", "Background jobs and triggers"]],
     "caption": "A real agent adds a seventh, messages, for the chat. Your product needs the same tables, with its own names.",
     "notes": "Ask each team: which of these tables does your product need first? That is this afternoon's work."},

    {"kind": "table", "title": "If you get stuck", "header": ["You see", "What to do"], "widths": [5, 7],
     "row_h": 0.45, "size": 14,
     "rows": [["python is not recognized, or not found", "Install Python from python.org (the yellow Download "
                                                         "button), then close and reopen the Claude app"],
              ["Claude asks for permission", "Read what it wants to do. Today, click Allow"],
              ["There is no table called …", "You skipped a step: go back and do the Try it that makes that table"],
              ["Six borrowers, or other repeated rows", "Delete case-desk.db in the file explorer and do the Try its "
                                                        "again from 2"],
              ["The page says: Not connected yet", "Open login.html in Notepad and paste your Project URL and "
                                                   "publishable key (Try it 8), then save and reload"],
              ["Refused: Email not confirmed", "Supabase: Authentication, Sign In / Providers, Email: switch off "
                                               "Confirm email, Save. Then sign up again"],
              ["Your words differ from the slide", "Normal: Claude writes it afresh each time. Check the rows, not "
                                                   "the words"],
              ["Anything else", "Copy the message and show your instructor"]],
     "notes": "Deleting case-desk.db is always safe today: every table is made again by its Try it."},

    {"kind": "ask", "title": "Check yourself: the laptop restarts on day three. How does the agent carry on?",
     "subtitle": "And why does the AI ask for my_files instead of reading the files table itself?",
     "notes": "Answers: it reads the case's status and its saved steps in the actions table, and carries on from "
              "the first step not saved. And: so that the code, not the AI, decides whose rows come back."},

    {"kind": "bullets", "title": "On track if you can…", "thread": "",
     "bullets": ["Say where a password, a profile, an uploaded file and a key each live",
                 "Show case-desk.db in your folder, and print a table from it",
                 "Find yourself in your Supabase project's Users list, and say what is not shown there",
                 "Explain why your crashed investigation skipped steps 1 and 2",
                 "Run add_evidence.py twice and still have one row",
                 "Name the three things a hand-over needs: a status, a named person, the saved history"],
     "notes": "To keep today's work: this folder is practice, not your team's repository, so there is nothing to "
              "commit. Students who want to keep it can leave the folder where it is."},
]
