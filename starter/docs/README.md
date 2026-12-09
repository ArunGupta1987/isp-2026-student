# Project documents

Everything about **what** this product is, **how** it is built, **when** things happen and **why** each choice was
made lives in these four folders. Each file answers one question. GitHub Spec Kit keeps them up to date: after each
`/speckit-*` step, the `speckit-docs-sync` step (it runs by itself) proposes changes here, and you approve them.

| Folder | Files | The question each answers |
|---|---|---|
| `Products/` | `vision.md`, `requirements.md`, `scope.md` | Why does it exist? What must it do? What is it **not** doing in version 1? |
| `Design/` | `architecture.md`, `data-model.md`, `ux.md` | What are the system's parts? What do we store? How do users move through it? |
| `Planning/` | `roadmap.md`, `backlog.md`, `risks.md` | What ships when? What is the work? What could go wrong? |
| `decisions/` | `0001-...md`, `0002-...md`, ... | One decision record (ADR) per significant choice: what we decided, why, and what it costs us |

**Words used here.** A **decision record** (also called an ADR, architecture decision record) is a short numbered
file that records one important choice: the situation, the decision, and its consequences. Records are never
deleted: when a choice changes, a new record replaces the old one, the old one is marked "superseded", and every
file in the other folders that the change affects is updated to match. Claude Code reads the latest record on a topic
before it builds anything, so it does not have to re-read every document.

## Why four folders, and not just code?

Think of a bank's loan file: the application (why), the appraisal (how), the disbursement plan (when) and the credit
committee's minutes (what was decided, and why). These four folders are the same for your product.

| Question | A typical code-only project | This project |
|---|---|---|
| "Why did we choose this?" | Lost in chats and memories | `decisions/`, one record per choice |
| A new teammate, auditor or investor wants the facts | Days of asking around | Four folders, read in an hour |
| We change our mind | The old reason disappears | The old record stays, marked "superseded" |
| Keeping documents current | They go out of date | Spec Kit proposes updates after every step |
| Claude Code helps you build | It re-reads all the code: slower and costlier | It reads the right file and the latest decision |

Pictures (diagrams, screenshots) go in a `pictures/` folder inside the folder they belong to, for example
`Design/pictures/architecture.png`.

`HABITS.md` in this folder is the course's Professional Habits Card, not a project document.
