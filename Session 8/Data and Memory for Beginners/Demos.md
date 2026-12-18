# Where your app's data lives, and how an agent remembers: the live demos

**Left projector: the slides** (`Slides.pptx` in this folder, built from `slides.py`). **Right projector: the Claude
app, Code tab**, on the folder `case-desk`, with the file explorer beside it. Each card matches a **Try it** slide.
**Students follow along on their own laptops**: nineteen short steps.

**Time:** about two hours. **The 80-minute route (laptop only):** skip Part 3, Supabase (slides 24 to 43). **The
45-minute route:** also skip Try it 4 (the hash) and Try it 19 (the worker), and show their before-and-after
slides (16 and 63) instead.

**Needs:** Python 3.11 or higher; nothing to install. Part 3 also needs a free Supabase account, which each
student makes in class with their GitHub account. All data is made up.

**What was rehearsed, and how (18 December 2026, Windows, Python 3.13).** The programs in `rehearsed-copy` were
written from the Try it prompts and run in the order below, in an empty folder (Parts 1, 2, 4 and 5). The outputs on the before-and-after
slides are from that run. **Not tested:** the prompts typed into the Claude app itself, its permission questions,
everything on a Mac, and all of Part 3 in a real Supabase project (see Part 3). Go through it once yourself before class. Claude writes each program afresh, so its words
will differ from the slides: check the rows, not the words.

---

## Before class (10 minutes, once)

1. In the file explorer, make an empty folder `C:\dev\case-desk` (Mac: `dev/case-desk` in your home folder).
2. In the Claude app, Code tab, open that folder. Mode: **Manual**, so the room sees each permission question.
3. Do Try it 1 to check Python.
4. Share this page's grey boxes where students can copy them, and the `rehearsed-copy` folder as a back-up.

**To reset between runs:** delete the folder `case-desk` and make it again. Deleting only `case-desk.db` and the
`uploads` folder also works: every table is made again by its Try it.

**If a student's Claude writes something that will not run:** copy the matching file from `rehearsed-copy` into
their folder and run the command shown on the card.

---

## Try it 1: Check that Python is ready (1 min · everyone · slide 5)

```text
Run python --version (on a Mac: python3 --version) and tell me the version in one sentence. Do not install or change anything.
```
- **You should see** Python 3.11 or higher. In rehearsal: 3.13.

## Try it 2: Make a database with one table (3 min · everyone · slide 9)

```text
With Python's built-in sqlite3 (install nothing), write make_db.py: it makes the database file case-desk.db with a table borrowers (id, name, town, joined) and three made-up rows: SME-7291 Yavatmal Cotton Traders, Yavatmal; SME-7304 Wardha Steel Works, Wardha; SME-7318 Sabarmati Agro Traders, Ahmedabad. Also write show.py, which prints any table as a neat text table. Run both and show me borrowers.
```
- BEFORE: an empty folder. AFTER: `make_db.py`, `show.py`, `case-desk.db`, and a table with three rows.
- **Point at** `case-desk.db` in the file explorer: that one file is the whole database.
- **So what:** close everything, reopen tomorrow, and the rows are still there. Back-up: `python make_db.py`, then
  `python show.py borrowers`. Fallback: slide 10.

## Try it 3: Upload a file: watch it land in two places (4 min · everyone · slide 12)

```text
Write upload.py: given a borrower id and a file, it copies the file into uploads/<borrower id>/ and adds one row to a table files (id, borrower_id, stored_at, filename, size, uploaded_at). Make two small made-up bank statements as text files, one for SME-7291 and one for SME-7304. Upload both, then show me the files table and what is inside uploads.
```
- BEFORE: no `uploads` folder, no `files` table. AFTER: two files in `uploads`, two rows in `files`.
- **Point at** the `uploads` folder in the file explorer, then at the `borrower_id` column.
- **So what:** the file is in storage; the row says whose it is and where. Back-up:
  `python upload.py SME-7291 statement-SME-7291.txt`. Fallback: slide 13.

## Try it 4: See what a login service really stores (3 min · everyone · slide 15)

```text
Write hash_demo.py with Python's built-in hashlib.scrypt and a random salt: hash the made-up password mango-train-42 and print the first 48 characters of the hash. Then try to sign in with mango-train-42 and with mango-train-43, and print let in or refused for each. Run it.
```
- BEFORE: `mango-train-42`. AFTER: a long string of letters and digits; the right password is let in, one
  character wrong is refused. Everyone's string differs (the salt is random).
- **Say:** a made-up password only; never type a real one into any chat.
- **So what:** the password itself is stored nowhere. In your product, Supabase Auth does this (Session 10); you
  never write a password table. Back-up: `python hash_demo.py`. Fallback: slide 16.

## Try it 5: One tool that returns only your files (3 min · everyone · slide 21)

```text
First show me every row of files with show.py. Then write tools.py with one function, my_files(user_id), that returns only that borrower's filename, size and upload time. Run it for SME-7291, then for SME-7304.
```
- BEFORE: the whole table, both borrowers. AFTER: each borrower gets only its own statement.
- **So what:** the AI may ask; your code decides whose rows come back. Back-up: `python tools.py SME-7291`.
  Fallback: slide 22.

---

## Part 3: Online, for real users: Supabase (Try it 6 to 13 · about 40 min · slides 24 to 43)

One free Supabase project holds all four online homes: logins, tables, files and search by meaning.

**Not rehearsed in a real project.** These eight steps were written from Supabase's own pages (read 18 December
2026). What was checked: `login.html` loads on a local address, makes its Supabase client and shows a clean
"Refused" message. **Before class, do all eight once in your own free project**, correct any button name that has
changed, and capture the six screenshots named on slides 32, 35 and 38 into a folder `demo-shots` here (hide your
email); then build the deck again. Button names to check: **Start your project**, **Connect**, **Sign In /
Providers**, **Confirm email**, **New bucket**, **Upload files**. Also check that `login.html` works when opened by
double-click.

**Students sign up themselves**, with their GitHub account from Session 1. Claude makes no accounts and is given no
keys. The Free plan should not ask for a payment card: a student who is asked for one stops and tells you.

**To reset:** in Supabase, **Project Settings**, **General**, **Delete project**. A free account may have 2 projects.

### Try it 6: Make your free Supabase project (5 min · everyone · in the browser · slide 27)

1. In the browser, open `https://supabase.com` and click **Start your project**.
2. Click **Continue with GitHub** and approve. If asked to make an organization (Supabase's word for the owner of
   projects): any name, plan **Free**.
3. **New project**: name `case-desk`; click **Generate a password** (the database password: not needed today, and
   never pasted into a chat); region **Mumbai**; plan **Free**.
4. Click **Create new project** and wait about two minutes.
- **You should see** a project page called case-desk, with a **Connect** button at the top.

### Try it 7: Ask Claude for a one-page demo app (3 min · everyone · slide 29)

In the Claude app, Code tab, folder `case-desk`:
```text
Write login.html, one web page with no build step: boxes for an email and a password, and three buttons: Sign up, Sign in, Sign out. Load supabase-js from the jsDelivr CDN. At the top of the script put two lines, PROJECT_URL and PUBLISHABLE_KEY, each set to PASTE-HERE, for me to fill in myself in Notepad. Under the buttons show the result: the user's id on success, or Refused and the reason. Do not ask me for any key.
```
- In the file explorer, double-click `login.html`. **You should see** two boxes, three buttons and "Not connected
  yet". Back-up: `login.html` in `rehearsed-copy`.

### Try it 8: Connect the page: paste two values yourself (4 min · everyone · not in Claude · slide 30)

1. In Supabase, click **Connect** at the top and copy the **Project URL** (it ends `.supabase.co`).
2. In the file explorer, right-click `login.html`, **Open with**, **Notepad** (Mac: TextEdit).
3. Paste it over the first `PASTE-HERE`, keeping the quotation marks.
4. Copy the **publishable key** (it starts `sb_publishable_`) the same way, over the second `PASTE-HERE`. Save.
5. In the browser, reload `login.html` (the round arrow, or F5).
- **You should see** "Not connected yet" gone. **Never** copy a key that starts `sb_secret_`.
- Publishable key not in Connect? **Settings** (the cog), **API Keys**.

### Try it 9: Sign up, then find yourself in Supabase (5 min · everyone · in the browser · slide 31)

1. In Supabase: **Authentication**, **Sign In / Providers**, **Email**: switch off **Confirm email**, click **Save**.
   (For this practice only, so that no email has to arrive. A real product keeps it on.)
2. On your page: type your own email and the made-up password `mango-train-42`. Click **Sign up**.
3. Change the password to `mango-train-43` and click **Sign in**.
4. In Supabase: **Authentication**, **Users**.
- BEFORE: no users. AFTER: step 2 shows "Signed up" and a long user id; step 3 shows "Refused"; the Users list
  shows your email with the same user id, and no password anywhere.
- **So what:** Supabase holds the login; your own tables store only that id. Fallback: slide 32.

### Try it 10: Put the borrowers table online (4 min · everyone · slide 34)

In the Claude app, Code tab, folder `case-desk`:
```text
Write supabase_borrowers.sql for Supabase's SQL Editor, safe to run again: make a table borrowers (id as the key, name, town, joined), switch on row level security for it, add the same three made-up borrowers as make_db.py, then select every row.
```
Then, yourself: open `supabase_borrowers.sql` in Notepad, copy all of it (`Ctrl+A`, `Ctrl+C`; Mac `Cmd+A`,
`Cmd+C`), and in Supabase click **SQL Editor** on the left, paste, and click **Run**.
- BEFORE: no tables. AFTER: three rows under the editor, and the same rows in **Table Editor**, **borrowers**.
- **So what:** the same table, now where the app and the whole team can reach it, locked until a rule says who may
  read it. Back-up: `supabase_borrowers.sql` in `rehearsed-copy`. Fallback: slide 35.

### Try it 11: Upload a statement to a private bucket (3 min · everyone · in the browser · slide 37)

1. In Supabase, click **Storage** on the left, then **New bucket**.
2. Name it `statements`. Leave **Public bucket** switched off. Click **Create**.
3. Open the bucket and click **Upload files**.
4. Choose the made-up statement for SME-7291 from your `case-desk` folder (it was made in Try it 3).
- BEFORE: no buckets. AFTER: the file listed inside `statements`, with its size and time.
- **So what:** the file survives a broken laptop, and only allowed people can open it. Fallback: slide 38.

### Try it 12: Store three passages with their numbers (4 min · everyone · slide 40)

In the Claude app, Code tab, folder `case-desk`:
```text
Write supabase_search.sql for Supabase's SQL Editor, safe to run again: switch on the vector extension (in the extensions schema); make a table passages (id, passage, embedding vector(3)) with row level security on; add three rows: 'Customers paid 20 days late this year' [0.9, 0.1, 0.0]; 'Sales grew by a third since last year' [0.1, 0.9, 0.0]; 'The owner has run the firm for 15 years' [0.0, 0.1, 0.9]; then select every row.
```
Then, yourself: clear the SQL Editor, paste the whole file and click **Run**.
- **You should see** three rows, each with a passage and three numbers. Back-up: `supabase_search.sql` in
  `rehearsed-copy`.
- **Say:** the three numbers are hand-made (how much the passage is about paying late, sales growing, the owner).
  In a real app an AI model makes hundreds of numbers for each passage: Session 6.

### Try it 13: Ask the same question two ways (3 min · everyone · in the browser · slide 41)

In Supabase's SQL Editor, clear the box, paste the first line and click **Run**; then do the same with the second.
```text
select passage from passages where passage ilike '%delays in collections%';
```
```text
select passage from passages order by embedding <=> '[0.8, 0.2, 0.1]' limit 1;
```
- BEFORE (by words): no rows; no passage contains those words. AFTER (by meaning): "Customers paid 20 days late
  this year".
- **So what:** this is how an agent finds the right page of a 200-page file. Fallback: slide 42.

---

## Part 4 and 5: Memory, and work that takes days

## Try it 14: Case state: where does the case stand? (4 min · everyone · slide 47)

```text
Write case.py: 'open' starts a case for a borrower in a table cases (id, borrower_id, status, assigned_to, updated_at); 'move' changes its status, and refuses any status except open, waiting_for_evidence, needs_human, closed. Open a case for SME-7291 and show cases. Move it to waiting_for_evidence and show cases again. Then try to move it to finished.
```
- BEFORE: status `open`. AFTER: status `waiting_for_evidence`; the move to `finished` is refused (meant to fail).
- **So what:** one column answers "where is this case?". Back-up: `python case.py open SME-7291`, then
  `python case.py move 1 waiting_for_evidence`. Fallback: slide 48.

## Try it 15: Crash it, then carry on from the saved step (5 min · everyone · slide 52)

```text
Write investigate.py for a case: four steps (read the bank statement, check days to pay, ask the credit bureau, write the report). Each finished step is saved at once as a row in a table actions (id, case_id, step, what, result, done_at); a step already saved is skipped. An option --crash-at 3 stops the program at step 3. Run it for case 1 with --crash-at 3 and show actions. Then run it again without the option.
```
- BEFORE (first run): steps 1 and 2 done and saved, then the planted crash at step 3; `actions` has two rows.
- AFTER (second run): steps 1 and 2 skipped, 3 and 4 done; `actions` has four rows.
- **So what:** a crash costs one step, not the whole case. Back-up: `python investigate.py 1 --crash-at 3`, then
  `python investigate.py 1`. Fallback: slide 53.

## Try it 16: Make the mistake first: the same evidence, twice (3 min · everyone · slide 55)

```text
Write add_evidence.py: it adds one row to a table evidence (id, case_id, source, says). Run it twice with the same evidence: case 1, source "bank statement", says "Paid late in 3 of 12 months". Then show evidence.
```
- AFTER: two rows that say the same thing. This is the "before" picture: leave the rows in place.
- **If Claude adds a rule against repeats by itself:** good; say so, and go straight to slide 57.
- Note: the `add_evidence.py` in `rehearsed-copy` is the finished one, from Try it 17.

## Try it 17: Add the rule: one source counts once (3 min · everyone · slide 56)

```text
Add a rule to the database: one source counts once per case (a unique index on case_id and source in evidence; remove the repeated rows first). Change add_evidence.py so that it prints Already recorded when the rule refuses a row. Run it again with the same bank statement evidence, then show evidence.
```
- BEFORE: two rows. AFTER: `Already recorded: nothing added`, and one row, however often it is run.
- **So what:** retries and restarts become safe. Back-up: `python once_rule.py`, then
  `python add_evidence.py 1 "bank statement" "Paid late in 3 of 12 months"`. Fallback: slide 57.

## Try it 18: Three tries, then hand the case to a person (4 min · everyone · slide 59)

```text
Open a second case, for SME-7304. Write bureau.py for a case: it asks the credit bureau, which is down today (make it always time out). It tries 3 times, saving each failed try as a row in actions, then gives up: it sets the case's status to needs_human and assigned_to to Meera (credit officer). Run it for case 2, then show cases and actions.
```
- BEFORE: case 2 is `open`. AFTER: three failed tries, then `needs_human`, assigned to Meera (credit officer);
  `actions` holds the three tries and the hand-over, each with its time.
- **So what:** nothing is lost: the person sees every step the agent took. Back-up: `python case.py open SME-7304`,
  then `python bureau.py 2`. Fallback: slide 60.

## Try it 19: Leave a job on the list; let a worker do it (3 min · everyone · slide 62)

```text
Write worker.py with a table jobs (id, case_id, what, status, finished_at): 'add' puts a job on the list as waiting; 'run' does every waiting job, marks it done, then stops. Add a job for case 1: re-check the case: new evidence arrived. Show jobs, run the worker, then show jobs again.
```
- BEFORE: one job, `waiting`. AFTER: `done`, with the time it finished. Run the worker again: 0 jobs done.
- **So what:** work can queue up overnight and nothing is forgotten. Back-up:
  `python worker.py add 1 "re-check the case: new evidence arrived"`, then `python worker.py run`. Fallback: slide 63.

---

## If a demo goes wrong

| You see | What to do |
|---|---|
| `python` is not recognized, or not found | Install Python from python.org, close and reopen the Claude app, do Try it 1 again. On a Mac, say `python3` |
| Claude asks for permission | Read what it wants to do. Every step today is safe: click **Allow** |
| `There is no table called …` | A step was skipped: do the Try it that makes that table |
| Six borrowers, or other repeated rows | Delete `case-desk.db` in the file explorer, then redo the Try its from 2 |
| Claude's program differs from the slide, but the rows are right | Carry on: the rows are what matter |
| Claude's program will not run | Copy the matching file from `rehearsed-copy` and use the card's back-up command |
| The page says "Not connected yet" | Paste the Project URL and publishable key into `login.html` (Try it 8), save, reload |
| "Refused: Email not confirmed" | Switch off **Confirm email** (Try it 9, step 1), then sign up again |
| A Supabase button is not where the card says | Supabase moves things: use the search box at the top of its dashboard, and correct the card |
| Supabase asks for a payment card | Stop: the Free plan should not need one. Carry on with the before-and-after slides |
| Anything else | Show the before-and-after slide and carry on; the room can finish the step in the afternoon |
