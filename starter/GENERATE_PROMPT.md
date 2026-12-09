# Prompt: generate synthetic data from a contract

**When:** Session 5 (data contracts and synthetic data), and any time after.

**What this is for:** your agent needs realistic practice data (for example six months of a borrower's GST returns),
but you must never use real customers' data. This prompt has Claude Code write a small program that makes
**synthetic** (made-up, fictional) data in exactly the format the real source uses, and then checks it.

## Words used on this page

| Word | Meaning |
|---|---|
| Contract (data contract) | The exact shape of one kind of real-world record, kept in the `contracts/` folder. Each contract has its own folder, such as `contracts/gst_gstr3b/`, holding `schema.json` (the exact format), `example.json` (one valid record) and `GUIDE.md` (what each field means, and the "Realism rules" for making believable data) |
| Schema | A file that describes the exact format of a record: the names of the fields, the type of each (text, number, date) and the allowed values. An "enum" is a fixed list of allowed values |
| Case | One fictional customer and their data, saved in its own folder under `data/`, such as `data/shree-textiles/` |
| Script | A small program (here in Python) that Claude writes and runs to make the data, so the numbers add up |
| Validator | The checker `kit/validate.py`. Code, not the AI, decides whether your data matches its contract |
| GSTIN, PAN | India's GST registration number (15 characters) and Permanent Account Number (the tax ID, 10 characters). Both have fixed formats; a GSTIN ends in a check character (a checksum) calculated from the others |
| Random seed | A fixed starting number for the program's random choices, so running it again gives exactly the same data |
| Planted signal | A warning sign you put into the data on purpose, so you can see whether your agent finds it |
| Noise | Normal, harmless ups and downs, so the data looks real and the agent must tell a real signal from ordinary change |
| Plan Mode | A Claude Code mode in which it reads and plans but changes nothing until you approve the plan |

## Where to run it: "the kit folder"

"The kit folder" is the folder that contains the `kit/`, `contracts/` and `data/` folders.

- **In your team's repository** (the usual case): the kit is already inside it, so the kit folder is simply your
  repository folder, for example `C:\dev\loan-watch` (Windows) or `~/dev/loan-watch` (Mac).
- **In the stand-alone Synthetic Data Kit** (only if you are using it on its own): its own folder, for example
  `C:\dev\synthetic-data-kit` or `~/dev/synthetic-data-kit`.

## Step by step

1. Open a terminal. Windows: press the `Windows` key, type `powershell`, click **Windows PowerShell**. Mac: press
   `Cmd+Space`, type `terminal`, press `Enter`.
2. Go into the kit folder (replace `loan-watch` with your own repository's name). Windows:
   ```text
   cd C:\dev\loan-watch
   ```
   Mac:
   ```text
   cd ~/dev/loan-watch
   ```
3. Start Claude Code:
   ```text
   claude
   ```
4. Choose the contract your product needs. In Claude Code:
   ```text
   List the data contracts in contracts/ and explain each one in one plain sentence.
   ```
5. Turn on **Plan Mode**: press `Shift+Tab` (hold `Shift`, press `Tab`) until the bottom line of Claude Code says
   **plan mode** (usually twice). In Plan Mode, Claude reads files and writes a plan but changes nothing yet.
6. Copy the prompt below (the template), paste it into Claude Code, and replace **every** part in square brackets
   with your own details, using the table and the filled-in example that follow. Then press `Enter`.
7. Read the plan. If Claude Code asks whether to go ahead, choose the **Yes** option that lets you approve each edit
   yourself. (Or press `Shift+Tab` until plan mode is off, then type `Go ahead with the plan.`)
8. Approve each file and command (**Yes**) after reading Claude's one-line explanation. Claude writes the script,
   runs it, and runs the validator.
9. **You should see** the validator mark every file `OK` and end with a line such as `6/6 files valid` (the two
   numbers must be equal), followed by Claude's summary of the planted signals.

## The template

```
Read contracts/[contract_name]/schema.json, example.json and GUIDE.md.

Write a small Python script (do not hand-type the data) that generates synthetic data
for this case and saves it to data/[case_name]/ as [contract_name]__[file_name].json:

CASE: [one paragraph: who the borrower/customer is, business type, city, size]
PERIOD: [e.g. Jun-Nov 2026]
SIGNALS TO PLANT: [e.g. "GST turnover drops 40% from September while bank credits stay flat;
a new payer registered two months ago becomes 40% of credits"]
NOISE: [e.g. "normal month-to-month variation of 5-10%, a few Sunday-free weeks"]

Rules:
- Follow the schema exactly: same field names, types and enums. Monetary strings stay strings.
- Follow every "Realism rules" point in GUIDE.md.
- Build GSTINs with kit.formats.make_gstin; all names and companies must be fictional.
- Add "_meta": {"synthetic": true, "scenario": "[case_name]"} to every file.
- Make different sources agree where they should (same PAN, same GSTIN, consistent dates),
  and disagree only where I asked for a planted signal.
- Use a fixed random seed so the data is reproducible.

When done, run:  python -m kit.validate data/[case_name]
and fix the script until every file is valid. Then summarise the planted signals and
where each one appears in the files.
```

## What to put in each bracket

| Bracket | What it means | Rules | Example |
|---|---|---|---|
| `[contract_name]` | The contract's folder name in `contracts/` | Copy it exactly. The six are `aa_deposit`, `gst_gstr3b`, `gstin_verification`, `pan_verification`, `credit_report`, `payment_razorpay` | `gst_gstr3b` |
| `[case_name]` | The name of your case's folder under `data/` | Small letters and hyphens, no spaces; name it after your fictional customer | `shree-textiles` |
| `[file_name]` | The second half of each file's name, after the two underscores | One file per record: for monthly data, the month; otherwise a short description | `2026-06` (giving `gst_gstr3b__2026-06.json`); for a bank account, `current-account` |
| `CASE:` | Who the fictional customer is | One paragraph: name, type of business, city, size, and who is lending to them | See the filled-in example |
| `PERIOD:` | Which months the data covers | Month names and year | `Jun-Nov 2026` |
| `SIGNALS TO PLANT:` | The warning signs your agent should find | Name the size and the month, so you can check the agent's answer | `GST sales fall 35% from September 2026` |
| `NOISE:` | Ordinary variation | A percentage range | `normal month-to-month changes of 5-10%` |

Replace the square brackets themselves too, and remove the "e.g." examples: in the finished prompt there should be
no `[` or `]` left.

## The same template, fully filled in (an example to copy and adapt)

This makes six months of GST returns for a fictional cloth wholesaler. Paste it as it is to try the prompt, or change
the details to your own product's customer.

```text
Read contracts/gst_gstr3b/schema.json, example.json and GUIDE.md.

Write a small Python script (do not hand-type the data) that generates synthetic data
for this case and saves it to data/shree-textiles/ as gst_gstr3b__2026-06.json,
gst_gstr3b__2026-07.json and so on, one file per month up to gst_gstr3b__2026-11.json:

CASE: Shree Textiles, a fictional small cloth wholesaler in Surat, Gujarat, run by one
owner, with about INR 2 crore of sales a year and 12 staff. It has a working-capital loan
from a fictional NBFC called Tapi Finance.
PERIOD: Jun-Nov 2026
SIGNALS TO PLANT: GST sales (outward taxable supplies) fall 35% from September 2026 and
stay low in October and November, while tax paid in cash falls by the same share.
NOISE: normal month-to-month changes of 5-10% in sales and purchases.

Rules:
- Follow the schema exactly: same field names, types and enums. Monetary strings stay strings.
- Follow every "Realism rules" point in GUIDE.md.
- Build GSTINs with kit.formats.make_gstin; all names and companies must be fictional.
- Add "_meta": {"synthetic": true, "scenario": "shree-textiles"} to every file.
- Make different sources agree where they should (same PAN, same GSTIN, consistent dates),
  and disagree only where I asked for a planted signal.
- Use a fixed random seed so the data is reproducible.

When done, run:  python -m kit.validate data/shree-textiles
and fix the script until every file is valid. Then summarise the planted signals and
where each one appears in the files.
```

**Using two or more contracts for one case** (for example GST returns and a bank account): change the first line to
name each one, and keep the same case name, so the sources agree with each other:
```text
Read contracts/gst_gstr3b/ and contracts/aa_deposit/ (schema.json, example.json and GUIDE.md in each).
```
and add the cross-source signal to `SIGNALS TO PLANT`, for example
`GST sales fall 35% from September while money coming into the bank account stays flat.`

## After it finishes

1. Check it yourself. In Claude Code (use your own case name):
   ```text
   Run python -m kit.validate data/shree-textiles and explain the result.
   ```
   **You should see** every file marked `OK` and a last line such as `6/6 files valid`.
2. Make a healthy case too (see the tips), for example:
   ```text
   Make a second, healthy case called shree-textiles-clean with the same contract and the
   same rules, but no warning signs, and validate it.
   ```
3. Save your work as in `docs/HABITS.md`: on your branch (from Session 5), then joined into `main`, through a pull
   request from Session 7. In Claude Code, on your branch:
   ```text
   Commit the new data and its script with a clear message and push them to GitHub.
   ```

It is safe to run the script again: with the fixed seed it writes exactly the same files.

## Tips
- **Generate from code, not from chat text.** A script keeps running balances, tax maths and dates consistent.
  Numbers typed by an LLM (the AI) drift and stop adding up.
- **Plant signals that need cross-checking between sources,** for example bank vs. GST, or GSTIN registration date
  vs. payer pattern. That is where an agent beats a chatbot.
- **Generate a "clean" case too.** A healthy borrower is your control (the case where nothing is wrong): your agent
  should *not* raise alarms on it (useful in Session 7 testing).
- **Never paste real customer data, or your own credit report, as an "example".**

## If you get stuck

| What you see | Try this |
|---|---|
| Claude Code cannot find `contracts/` or `kit/` | You started `claude` outside the kit folder. Type `/exit`, go into the kit folder (step 2), and type `claude` again |
| The bottom line never says **plan mode** | Keep pressing `Shift+Tab` slowly; it cycles through several modes. Make sure you click inside the Claude Code window first |
| The validator marks a file `FAIL`, or the two numbers in `files valid` differ | Ask: `Explain each problem the validator found and fix the generating script, not the contract.` Then run the validator again |
| `No files named <contract>__<name>.json found` | The files are named wrongly or saved elsewhere. Ask: `Save the files in data/shree-textiles/ named contract__name.json, with two underscores.` (Use your case name) |
| Claude starts typing the data out by hand in the chat | Choose **No**, then type: `Do not hand-type the data. Write a Python script that generates it.` |
| `No module named jsonschema` | The project's libraries are not installed. Ask: `Set up the virtual environment and install requirements.txt, then run the validator again.` |
| Claude Code asks to do something you do not understand | Choose **No**, then type: `Explain in plain words what you want to do and why.` |
| Still stuck after about 20 minutes | Come to the instructor's office with your laptop and what you tried |
