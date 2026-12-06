---
name: code-refactor
description: Apply decided, behaviour-preserving changes to any codebase - reorganize folders and module boundaries, rename files and identifiers across every reference, introduce or remove design patterns, merge duplicated logic, delete dead code, replace hardcoded values with named constants or config, replace hand-rolled code with the library already chosen - proving with tests that behaviour didn't change, and shipping each change through ship. Does no web research: works from a code-audit report or issues marked for code-refactor. Use for "refactor this", "apply the audit", "rename to the agreed convention", "clean up the structure".
---

# Refactor (behaviour unchanged)

A refactor changes how code is written, never what it does. Anything that changes behaviour (bugs, validation, dependency upgrades, public names, docs) belongs to `solve-issues`.

Read first: [references/rules.md](references/rules.md), [references/ask.md](references/ask.md).

## No research here

This skill applies decisions; it doesn't make them. Input, in order:
1. issues marked "Applied by: code-refactor" (`gh issue list --state open --search "code-refactor in:body"`), or the ones the owner names;
2. a `code-audit` report in the conversation.

Nothing decided? Run `code-audit` first. An issue missing a decision (which convention, which pattern, which library)? Ask, or send it back to `code-audit`. Never pick a technology or convention yourself.

## Ask before

- any change visible outside the code: API routes or fields, CLI flags, env var names, config keys, database names, persisted formats, public exports (→ these are `solve-issues` work);
- moving many files (show the target tree first);
- deleting code whose use you couldn't prove or disprove.

## 1. Baseline

1. Run the repo's checks in baseline mode (`ship` skill, checks section). Record pre-existing failures.
2. Coverage on the code you'll touch. Thin coverage → first add characterization tests that pin current behaviour (inputs and outputs as they are today, bugs included), shipped as their own `test/…` change.

## 2. Plan

One independent change per branch and PR (`refactor/…`). Order: structure and moves → renames → duplication and dead code → hardcoded values and hand-rolled code → patterns. A change others depend on goes first and merges first.

## 3. Change

- **Moves and renames**: use the language's tooling or IDE-grade rename where available; then update every reference: imports, re-exports, tests, fixtures, mocks, configs, scripts, CI, docs, code comments, string-based lookups (routes, DI keys, reflection). Search the old name afterwards: zero hits outside history. On case-insensitive file systems, rename in two steps (`a` → `a.tmp` → `A`).
- **Duplication**: merge only the same concept; the shared version gets an obvious owner and location. No generic helper to save three lines.
- **Dead code**: delete only after confirming no dynamic loading, framework convention, external consumer or script uses it.
- **Hardcoded values**: named constant next to the domain that owns it, unit in the name (`TIMEOUT_MS`); environment-dependent values into the repo's existing config mechanism.
- **Hand-rolled code**: replace with exactly the library or standard API recorded in the decision, install it with the repo's package manager, delete the old code completely.
- **Patterns**: introduce the decided pattern where the finding points; remove indirection that adds nothing.
- Keep error handling and validation when moving or merging code. Comments explain why, not what.
- No lint disables, type escapes or skipped tests to get green.

## 4. Prove nothing changed

After each change: the checks in verify mode, same test results as the baseline (plus new tests), and read your own diff as a reviewer: accidental behaviour changes, leftovers, formatting noise, stale comments.

## 5. Conventions

When the change established a convention (structure, naming, patterns), write it into the repo's agent and contributor instructions ([references/writing.md](references/writing.md)): where new code goes, how things are named, what may import what. Suggest `repo-setup` to enforce it with tooling.

## 6. Ship

Each change through `ship`. The PR closes its issue.

## Report

Per change: issue, what moved or was renamed (old → new), what was deleted, tests before/after, PR and merge commit. Then decisions waiting for the owner.
