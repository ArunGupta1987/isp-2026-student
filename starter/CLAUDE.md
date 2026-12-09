# Project rules for Claude Code

This is a student team's agentic AI product for Indian financial services, built in the course
"Reimagining Finance with Agentic AI". The team members start from zero: they may never have written
code, opened a terminal or used Git. So:
- Explain every change in plain English, and define each technical word in the same sentence the first time you use it.
- Say where each command is typed: in the terminal (Windows PowerShell or the Mac Terminal) or in Claude Code.
- Before each command you run, say in one plain sentence what it does; give Windows and Mac versions where they differ.
- Keep code simple and prefer small steps.
- Never ask anyone to paste a key, token or password into the chat: they type keys into `.env` themselves.

This repository is **public** (anyone can read it): never write a key, a password or real customer data into any
file. The README's "What's already working" table says which course session uses each part of the project.

## Product
- What we are building: [one sentence: user, workflow, what the agent does]
- Target user: [e.g. credit analyst at an NBFC]
- What a human must always decide: [e.g. approving any credit action]

## Non-negotiable rules
1. **The LLM reasons; code enforces; humans decide.** Rules, limits, maths and permissions live in
   Python code, never only in a prompt.
2. **All LLM calls go through `app/llm.py` `chat()`.** Never call a provider SDK directly. That is
   where the budget cap and cost ledger live. `chat()` calls each company directly (its `PROVIDERS` table: Gemini in
   Google AI Studio, build.nvidia.com, Hugging Face, or `MODEL=mock`); never add a go-between library or service.
3. **All data goes through `kit/providers.py`.** Tools never read files or APIs directly, so a real
   sandbox can replace synthetic data later. Media files in `data/media/` are the one exception: only
   `app/multimodal.py` reads them, and what an AI hears or sees in them is SOFT evidence. Web pages are read
   only by `app/web_research.py`, only from sites on `data/web/allowlist.json` (add one only after reading its
   terms); never log in, never get past a captcha, never research a real private person.
4. **Every LLM output is validated** against a Pydantic model in `app/models.py` before use.
5. **The agent may only call tools registered in `app/tools.py` `TOOLS`.**
6. **Synthetic or public data only.** Never add real customer data, real PANs or credit reports.
   New synthetic data must pass `python -m kit.validate data/<case>`.
7. **Never weaken or delete a test to make it pass.** Fix the code, or explain why the test is wrong
   and ask first.
8. **Never put secrets in code or commit `.env`.** Read keys from environment variables.
9. **Pin dependency versions exactly** in `requirements.txt` and GitHub Actions to commit hashes.
10. **Self-improvement stays governed.** Never activate a prompt by editing `prompts/ACTIVE` by hand;
    use `python -m app.improve` so the evaluation gate, human approval and audit log apply. Never
    weaken `REQUIRED_PHRASES` or the frozen-core check in `app/improve.py`.
11. **Spec before code.** Build every feature with the Spec Kit commands (see "Spec-driven workflow" below) and a
    spec your team has approved. Never build something no spec asks for. If the code must differ from the spec,
    update the spec first and ask the team. GitHub Spec Kit is the only spec-driven method in this course: never
    suggest or install another one.

## How to work
- Follow `docs/HABITS.md`: before any work, make sure the four questions have answers; if not, ask the team.
- Use Plan Mode for anything bigger than a small fix; wait for approval.
- After each change: run `pytest -q`, then summarise what changed and why in 2–3 lines.
- Keep functions short and add a one-line docstring saying what each does, in plain English.
- Prefer the standard library and the libraries already in `requirements.txt`; ask before adding one.
- Saving work follows `docs/HABITS.md`: commit and push (Sessions 1 to 4), one branch per feature (from Session 5),
  a pull request into protected `main` (from Session 7). At the end of each afternoon, help the team update
  `LOG.md` and tag that day's version `session-NN` (for example `session-03`), then push the tag.

## Commands
- Run the agent: `python -m app.agent "your task"`
- Run the web app: `python -m app.api` (http://localhost:8000; after `cd web && npm install && npm run build`)
- Change the interface live: `python -m app.api` + `cd web && npm run dev` (http://localhost:5173)
- Front-end tests: `cd web && npm test`
- Interface rules: React components in `web/src/`, styled with Tailwind; the interface only talks to `app/api.py`,
  never to the model or data directly; every new endpoint gets a test in `tests/test_api.py`.
- Multimodal evidence: `python -m app.multimodal data/media` · Contradictions: `python -m app.contradictions`
- Contradictions rule: the AI finds them; `app/contradictions.py` `check()` verifies every quote in code; a named
  person confirms. Never let a contradiction change a decision without that confirmation.
- Web research: `python -m app.web_research "your query"` (offline by default; `WEB_MODE=live` reads the real web)
- MCP tool descriptions: never write an instruction into one; read the descriptions of any outside MCP server before adding it
- Product website: `cd site && npm install && npm run dev`; words in `site/src/content.ts`; follow `brand/BRAND.md`
  and `brand/tokens.css`. Every claim on the site must be true and checkable; synthetic results are labelled.
- Tests: `pytest -q` · Data check: `python -m kit.validate data`
- Evaluations: `npx promptfoo@latest eval -c evals/promptfooconfig.yaml`

## Spec-driven workflow (every feature, every time)
This project uses GitHub Spec Kit (installed in `.specify/` and `.claude/skills/`). One feature at a time:
1. **Constitution first:** read `.specify/memory/constitution.md`. Nothing may break it. Adapt it once with
   `/speckit-constitution`.
2. **Specify:** `/speckit-specify <the feature in plain English>` writes `specs/NNN-feature/spec.md`: user stories,
   Given/When/Then scenarios, numbered requirements. Name the test that proves each requirement. Get it approved.
3. **Plan:** `/speckit-plan` writes `plan.md` and checks it against the constitution.
4. **Tasks:** `/speckit-tasks` writes `tasks.md`: small, ordered, failing tests first.
5. **Implement:** `/speckit-implement` does the tasks in order; run `pytest -q` as you go.
6. **Converge:** `/speckit-converge` compares the code with the spec and adds any missing work as tasks. Repeat steps 5
   and 6 until it reports `Converged`.
Optional helpers: `/speckit-clarify` (before the plan), `/speckit-checklist` and `/speckit-analyze` (before implementing).
Never write code that no spec asks for. If the code must differ from the spec, update the spec first.
**Project documents live in `docs/`, in four folders** (see `docs/README.md`): `Products/` (vision, requirements,
scope), `Design/` (architecture, data model, user experience), `Planning/` (roadmap, backlog, risks) and `decisions/`
(one numbered decision record per significant choice). After `/speckit-specify`, `-clarify`, `-plan`, `-tasks` and
`-converge`, run `/speckit-docs-sync` (it is registered in `.specify/extensions.yml`, so Spec Kit asks for it) and
let a person approve its changes. Never delete or rewrite a decision record: supersede it with a new one, and update
the other folders it overrides. Before writing a spec or any code, read the latest decision record on that topic
(the newest record that is not superseded) and the matching files in `docs/`, and keep the work consistent with them.
**Decisions made in conversation get a record too.** Whenever the team agrees a significant choice in chat, outside a
Spec Kit command (a data source, a rule, a model, a price, who decides what, something left out of version 1), stop and
propose a decision record in `docs/decisions/` from `0000-template.md`, plus any update to the other folders it changes.
Show it, and save it only when a person approves. Two automatic checks back this up: a Claude Code stop hook
(`.claude/settings.json`) reminds you to run `/speckit-docs-sync` when a spec changed after `docs/` was last synced, and
`python .claude/hooks/check_docs.py` (run on every push by GitHub's automatic checks) fails if a requirement is missing
from `docs/Products/requirements.md` or a decision record has no valid status.
**On Windows, run Spec Kit's scripts with `python`, not `python3`.** The Spec Kit instructions say `python3`, but on Windows
that name opens the Microsoft Store message "Python was not found". Use `python .specify/scripts/python/<script>.py` instead.
