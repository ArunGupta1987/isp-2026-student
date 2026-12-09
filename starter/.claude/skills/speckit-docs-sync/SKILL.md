---
name: "speckit-docs-sync"
description: "Keep the project documents in docs/ (Products, Design, Planning, decisions) in step with the current Spec Kit feature. Runs automatically after /speckit-specify, -clarify, -plan, -tasks and -converge (see .specify/extensions.yml), and can be run by hand."
argument-hint: "Optional: which step just ran (specify, clarify, plan, tasks, converge)"
user-invocable: true
disable-model-invocation: false
---

## What this does

The project's documents live in four folders under `docs/` (see `docs/README.md`):

| Folder | Files | Updated from |
|---|---|---|
| `Products/` | `vision.md`, `requirements.md`, `scope.md` | `spec.md` (after specify and clarify) |
| `Design/` | `architecture.md`, `data-model.md`, `ux.md` | `plan.md`, `research.md`, `data-model.md`, `contracts/` (after plan) |
| `Planning/` | `roadmap.md`, `backlog.md`, `risks.md` | `tasks.md` (after tasks); progress and risks (after converge) |
| `decisions/` | `NNNN-short-title.md` | every significant choice in the spec, the clarifications and the plan |

You bring these files up to date with the current feature. The people on the team decide; you propose.

## Steps

1. Find the current feature: read `.specify/feature.json` (`feature_directory`). Read every file in that folder
   that exists: `spec.md`, `plan.md`, `research.md`, `data-model.md`, `tasks.md`, and anything in `contracts/`.
   Read `.specify/memory/constitution.md` and all of `docs/` too. If `$ARGUMENTS` names the step that just ran,
   focus on the files that step changes (see the table); otherwise check them all.
2. Work out the changes, file by file:
   - **Products:** every functional and non-functional requirement in the spec appears in `requirements.md`, with
     its ID and the spec it comes from. Items the spec marks "out of scope" go to the cut line in `scope.md`; open
     questions (`[NEEDS CLARIFICATION]`) go to its "Open questions". Change `vision.md` only if the spec changes who
     the users are or what success means.
   - **Design:** the plan's parts, flows and controls go into `architecture.md`; its records, fields and rules
     into `data-model.md`; screens and journeys into `ux.md`.
   - **Planning:** each task group in `tasks.md` becomes a backlog line pointing to the spec folder, with its
     status; finished features move forward on `roadmap.md`; any risk the plan or the clarifications name goes into
     `risks.md`.
   - **Decisions:** a decision is significant if it would be costly to reverse or a reviewer would ask "why?"
     (a library or model chosen, a rule enforced in code, a data source, how something is stored, who may decide).
     For each new one, write `docs/decisions/NNNN-short-title.md` from `docs/decisions/0000-template.md`, with the
     next free number, status **proposed**, and "From:" the spec folder. If a clarification or plan **changes** an
     earlier decision, never edit or delete the old record's decision: write a new record and set the old one's
     status to "superseded by ADR NNNN". The new decision then **overrides** the old one everywhere: update every
     part of `Products/`, `Design/` and `Planning/` that the change affects, and list those files under
     "Consequences" in the new record ("Changed: Design/architecture.md, Planning/roadmap.md"). After
     `/speckit-converge` reports Converged, set the records that this feature's tests now prove to **accepted**.
3. Show the person a short list of every change, file by file, in plain words, then the changes themselves.
   Ask: "Shall I save these changes to docs/?" Save only what they approve. Never put a key, a password or real
   customer data in these files.
4. Keep every file short and in plain English, defining any technical word in the same sentence. Do not create
   other files in `docs/` (pictures go in a `pictures/` folder inside the right folder).
5. Write the current date and time to `.specify/docs-sync-stamp` (create it if needed; it is not committed), even if
   the person approved no changes, so the Claude Code stop hook knows the documents were checked.
6. Finish with one line: which files changed, and which decision records were added, superseded or accepted.

If nothing needs to change, say so in one line and stop.
