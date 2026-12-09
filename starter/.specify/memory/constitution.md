# [Your Product Name] Constitution

<!-- Starting point from the course. In Session 3, run /speckit-constitution to adapt it to your product: replace the
     bracketed parts, keep the principles unless you have a strong reason and a named approver. -->

## Core Principles

### I. The LLM Reasons, Code Enforces, Humans Decide
Every rule that protects a customer or the institution lives in code and is tested. Prompts may describe rules but never
enforce them. The model proposes; code applies the rules; a named person makes every consequential decision.

### II. Spec Before Code
No feature is built without an approved `spec.md`, `plan.md` and `tasks.md`, made with the Spec Kit commands
(`/speckit-specify`, `/speckit-plan`, `/speckit-tasks`) and approved by a person. Code that no spec asks for is removed.
If the code must differ from the spec, the spec is updated first.

### III. Every Requirement Is Proven by a Test
Each functional requirement in a spec names the test(s) that prove it, and a reviewer checks the names before approving a
spec or a pull request.

### IV. Tests Are Never Weakened to Pass
If a test fails, fix the code or change the spec, with approval. Never delete, skip or loosen a test to make it pass.

### V. Fail Safe, Never Silent
When data, the model, the budget or the rules block progress, the case goes to a person with a reason. The agent never
guesses.

### VI. Nothing Is Overwritten
Decisions and reviews are appended and attributed.

### VII. Synthetic Data Only
Real customer data is not used until a contract and a regulated partner allow it.

### VIII. Every Change Is Reversible
Tag versions, keep prompts versioned, and be able to roll back.

### IX. [Your Product's Own Principle]
[For example: "A human approves every message sent to a customer."]

## Additional Constraints
- Secrets live in `.env`, which is never committed.
- Dependency versions are pinned exactly in `requirements.txt`, and GitHub Actions are pinned to commit hashes.

## Development Workflow
- Features follow the Spec Kit loop: `/speckit-specify`, `/speckit-plan`, `/speckit-tasks`, `/speckit-implement`, then
  `/speckit-converge` until it reports `Converged`. A person reviews each artefact before the next step.
- Write the failing tests first, then the code. Run `pytest -q` before every commit.
- The project documents in `docs/` (Products, Design, Planning, decisions) are kept in step with every feature through
  the `speckit-docs-sync` hook. Every significant decision has a decision record; records are superseded, never deleted.

## Governance
This constitution supersedes other practices. A plan that breaks a principle is rejected before any code is written.
Amending it needs a named approver and a version bump.

**Version**: 1.0.0 | **Ratified**: [DATE] | **Last Amended**: [DATE]
