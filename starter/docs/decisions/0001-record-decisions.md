# ADR 0001: Record every significant decision

**Date:** Session 1 · **Status:** accepted · **From:** the course starter

## Context
A team makes many choices while building: which data to use, what the AI may decide, which model, how to price.
Months later nobody remembers why, and a bank's reviewer will ask.

## Decision
We record each significant decision as a numbered file in `docs/decisions/`, using `0000-template.md`. GitHub
Spec Kit proposes new or changed records after each `/speckit-*` step (the `speckit-docs-sync` step), and a person
approves each one. Records are never deleted; a changed decision gets a new record and the old one is marked
"superseded".

## Consequences
- Anyone can see why the product is the way it is.
- It takes a minute per decision to read and approve the record.
- Undo: a new record that supersedes this one.
