# From documents to an ontology

**The firm:** Tarang Auto Components Ltd, a made-up maker of brake and sensor parts with a bank loan. **The lecture:** the same
exam of 14 questions, sat by the same small AI model at five stages, and what happens to the score: **0 → 11 → 10 → 14 → 14 → 14**.
About two hours.

An ontology is a written model of a small world: what things exist, what the words mean, how the things connect, and what may be
done to them. A second brain is a folder of files that an AI keeps organised so that it, or another AI agent, can answer
questions about that world.

This deck is the advanced version of `Second Brain with AI for Beginners`. It assumes the class has used Claude Code before.

## How the experiment was run (20 December 2026)

1. **The firm.** `rehearsed-copy/make_firm.py` writes 21 source files: system exports (customers, orders, invoices, stock, vendors)
   and documents (loan terms, policies, board minutes, a mailbox of 180 emails). All data is invented. The same script computes
   the answer key, `rehearsed-copy/exam/answer_key.json`, before any AI is involved.
2. **The builder.** One AI agent built the stages in order, without seeing the exam: a wiki from the sources only (stage 2);
   then, after reading the owners' nine decisions (`owner_decisions.md`), an ontology (stage 3); a graph with a query tool
   (stage 4); a rule book and three playbooks (stage 5). It took 27 minutes and about 313,000 tokens (a token is roughly three
   quarters of a word).
3. **The exam.** For each stage, a fresh AI agent (Claude Haiku, the small model) was given a folder holding only that stage,
   and the 14 questions. It could read files and run code. It could not see the answer key or any other stage.
4. **The marking.** By hand against the key: right; wrong and stated as sure; or not right and stated as unsure or impossible.

| Stage | The agent's folder holds | Right | Wrong and sure | Unsure or unable | Tokens read | Seconds |
|---|---|---|---|---|---|---|
| 0 | Nothing | 0 | 0 | 14 | 61,000 | 20 |
| 1 | The 21 source files | 11 | 1 | 2 | 120,000 | 118 |
| 2 | + a wiki of 78 pages | 10 | 0 | 4 | 144,000 | 93 |
| 3 | + the owners' decisions and `ontology.md` | 14 | 0 | 0 | 153,000 | 105 |
| 4 | + a graph (327 nodes, 412 edges) and a query tool | 14 | 0 | 0 | 164,000 | 89 |
| 5 | + `CLAUDE.md` and three playbooks | 14 | 0 | 0 | 177,000 | 110 |

Stage 1 was also sat by a larger model (Claude Sonnet): 11 right, with the same three errors. Every answer sheet is in
`rehearsed-copy/exam`.

**The three errors at stage 1.** Number of customers (17; the truth is 14). Number of active customers (15; the truth is 12).
Customer concentration for the bank: "37.4%, covenant met, confidence: sure" (the truth is 40.38%, a breach). All three come from
knowledge that is in no file: Arka Mobility is a joint venture controlled by the largest customer, two other pairs of customers
share owners, and "active" means an order in the last 12 months.

**What the experiment does not show. Say this in class.**

- One made-up firm. We wrote the exam and the owners' answers.
- One run per stage. AI answers vary from run to run.
- Stage 0 was run on the empty folder during the first version of the experiment; the questions were the same.
- Stages 4 and 5 did not raise the score, because stage 3 already had 14. What changed was how the answers were produced: numbers
  from one command, a "Records used" line, breaches flagged to the CFO, drafts marked as not sent.
- The later stages read more tokens, not fewer. At this size a better brain costs more per question.
- **A tidy firm showed no gain.** The first version of the firm (`make_tidy_firm.py`: 9 customer codes, 19 files, every needed
  fact written somewhere) scored 14 of 14 from the raw files alone, with both models. The answer sheets are in
  `rehearsed-copy/tidy-firm-exam`. An ontology adds to the score only when knowledge is unwritten, out of date or scattered.
- One oddity in the data was not planted on purpose: Halcyon Gensets has 2026 invoices but no order since September 2025. The
  builder recorded it as "not known".

## Before class (20 minutes)

1. Check that Python is installed: open a terminal (Windows: press the Windows key, type `powershell`, press Enter. Mac: open
   Spotlight with Cmd + Space, type `terminal`, press Enter) and type `python --version`. You should see `Python 3.` and a number.
   If not, install it from python.org.
2. Open the Claude app, click the Code tab, and choose the folder `rehearsed-copy/stage1`. Run demo 1 once.
3. Do the same with `rehearsed-copy/stage3` (demo 2) and `rehearsed-copy/stage5` (demo 3).

The demo files are prepared, not made live in class: a realistic firm cannot be typed from a slide. Students build their own
brain, from their own sources, in the afternoon. If a demo fails, show the next slide: it has our result.

## The demos

### 1. The same question, with the raw files (slide 10)

**Start:** the Claude app, Code tab, folder `rehearsed-copy/stage1`, a new conversation. **Reset:** start a new conversation.

```text
For the bank's concentration covenant:
what share of revenue is our largest customer?
Is the covenant met?
```

**Before:** nothing asked. **After:** a percentage and "met". **Ours:** 37.4%, met, confidence sure. **Point at:** how sure it
sounds, and which companies it added up (VML Pune, VML Chennai, Meruva). **Time:** about a minute. **If it fails:** slide 12.
It may also answer 28.3% (one billing company only); either way it says "met".

### 2. The same question, with the ontology (slide 30)

**Start:** folder `rehearsed-copy/stage3`, a new conversation.

```text
For the bank's concentration covenant:
what share of revenue is our largest customer?
Is the covenant met?
```

**After:** 40.38%, not met. **Point at:** the fourth company, Arka Mobility, and the words "owners' decision". **Time:** about a
minute. **If it fails:** slide 31.

### 3. Give it a job, not a question (slide 39)

**Start:** folder `rehearsed-copy/stage5`, a new conversation. Claude will ask to run `python`: click **Allow**. Nothing is sent
anywhere; the tool only reads the files in the folder.

```text
The ZX-9 chips are late.
Follow the supplier-delay playbook.
```

**After:** three late orders (SO-2211 200 units, SO-2215 700, SO-2222 400), Rs 24.05 lakh, the approver for a replacement
purchase, and drafts for the account managers marked as not sent. **Point at:** the line "Records used", and that it does not
claim to have emailed anybody. **Time:** about two minutes. **If it fails:** slide 37 shows the tool's own table.

To show the tool directly, open a terminal in `rehearsed-copy/stage5` and type:

```text
python graph/query.py covenants
```

**You should see:** the three covenants, two of them marked NOT MET (slide 36).

## The prompts that built each stage (for the afternoon)

Students use their own sources. One prompt per stage, typed in the Claude app, Code tab, in their own folder.

```text
Never change anything in the folder called sources.
Build a wiki from it, in a folder called wiki: one page per thing, each fact with its source file.
Where sources disagree or a word is not defined, record both versions. Do not guess.
Write wiki/open-questions.md: what you would ask the people who run this.
```

Then answer the questions yourself, in a file called `owner_decisions.md`. Then:

```text
Read owner_decisions.md. Update the wiki, keeping the losing versions visible.
Write ontology.md with six parts: object types and their keys, link types, a glossary that says
when each meaning applies, source-of-truth rules, action types (who may do it, and what an AI
may and may not do), and what is still not known.
```

```text
Build graph/nodes.csv and graph/edges.csv from the sources with a script, typed by the ontology.
Add graph/query.py, a small command-line tool for the roll-ups and traces an analyst needs. Test it.
```

```text
Write CLAUDE.md, the rule book for any agent working in this folder, and a playbook in
playbooks/ for each recurring job.
```

## What we checked about Palantir, and the video

The deck follows the video "Is Ontology the AI Breakthrough That Actually Threatens Jobs?" (supplied as a file; its maker is not
named in it). Its central claim is the one the experiment tests.

| Statement on the slides | Status | Source |
|---|---|---|
| Palantir's Ontology holds semantic elements (objects, properties, links) and kinetic elements (actions, functions, dynamic security), and "serves as a digital twin of the organization" | Palantir's own description | [Palantir: Ontology overview](https://palantir.com/docs/foundry/ontology/overview/) |
| Palantir says it is not a "semantic layer" | Palantir's own description | [Palantir: the Ontology system](https://www.palantir.com/docs/foundry/architecture-center/ontology-system) |
| AIP Logic gives a model three kinds of Ontology tool: data, logic and action | Palantir's documentation | [Palantir: AIP Logic](https://palantir.com/docs/foundry/logic/blocks/) |
| An agent's action can run automatically or after a person confirms; the builder chooses which object types it can read | Palantir's documentation | [Palantir: Agent Studio tools](https://palantir.com/docs/foundry/agent-studio/tools) |
| Object types and action types are offered to outside agents through MCP (beta) | Palantir's documentation | [Palantir: Ontology MCP](https://palantir.com/docs/foundry/ontology-mcp/overview/) |
| Every operation by a person or an agent is permission-checked and logged | Palantir's documentation | [Palantir: AIP architecture](https://palantir.com/docs/foundry/architecture-center/aip-architecture) |
| Airbus: A350 deliveries 33% faster in the ramp-up | Company-reported, not audited. A French article gives 33% as a fall in quality problems instead | [Airbus: Skywise launch](https://www.airbus.com/en/newsroom/press-releases/2017-06-airbus-launches-skywise-aviations-open-data-platform) |
| GE Aerospace: engine production up 26% | Palantir's earnings call, as summarised by a third party. Not audited | [Earnings call summary](https://www.alphaspread.com/security/nasdaq/pltr/investor-relations/earnings-call/q1-2026) |
| Tampa General Hospital: shorter hold times, better staffing | A Palantir release. Selected customer claims | [Palantir release, via Yahoo Finance](https://finance.yahoo.com/technology/ai/articles/palantir-accelerates-delivery-sovereign-ai-200100948.html) |
| Reading defined objects reduces invented answers | A design argument. We found no published measurement | [Third-party platform guide](https://aporb.github.io/federal-ds-handbook-site/platforms/palantir.html) |
| Databricks launched Genie Ontology in June 2026 | True; its documentation still calls it a preview | [Databricks documentation](https://docs.databricks.com/aws/en/genie/genie-ontology) |
| Microsoft GraphRAG (2024) builds a knowledge graph from documents | True | [Microsoft's paper](https://arxiv.org/abs/2404.16130) |
| The "LLM wiki": sources the AI only reads, a wiki the AI writes | Andrej Karpathy, April 2026 | [The gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) |

We found no independent test of the same AI agent with and without an ontology. The scoreboard above is a small one.

## If you get stuck

| You see | Do this |
|---|---|
| Claude answers 40.38% in the stage1 folder | It has read another stage. Start a new conversation with only `rehearsed-copy/stage1` open |
| `python` is not recognised | Install Python from python.org, close the Claude app, and open it again |
| Claude asks to run a command | Click Allow. The query tool only reads files in the folder |
| Your answer is worded differently from ours | That is fine. AI answers vary. Compare the number and the word "met" |
| Anything else | Ask the instructor |
