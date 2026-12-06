---
name: quality-refactor
description: Fix what a code quality audit found - reorganize folders and module boundaries, remove duplication and dead code, replace hardcoded values and hand-rolled code with config, standard library or well-maintained packages, simplify complex code, fix confirmed bugs with regression tests, and write down the conventions for future code - preserving behaviour and shipping each independent change through git-ship. Use for "refactor the codebase", "clean up the code", "apply the audit", "fix the findings", "make it maintainable".
---

# Refactor and clean up

Priorities, in order: correctness, security, maintainability, readability, simplicity, consistency. Optimise for the long-term state of the code, not the smallest diff, but never rewrite working code just to make it look different.

## Ask, don't guess

Ask (multiple-choice question tool if available, otherwise a short numbered list; recommendation first, one line of evidence, consequence of each option) before:
- any change to external behaviour: API routes or response shapes, CLI flags, database schemas, persisted formats, environment variable names, public package exports;
- moving many files to a new structure (show the target tree first);
- deleting code whose use you couldn't prove or disprove;
- major dependency upgrades or replacing a library the project already uses;
- adopting a new convention that contradicts an existing documented rule.

Everything `SAFE` from the audit you can do without asking.

## 1. Start from evidence

1. If there's no audit report in the conversation, run the `quality-audit` skill first.
2. Baseline with `repo-check`. Record pre-existing failures so they're not blamed on this work.
3. Plan independent changes: each one is a branch and a PR via `git-ship` (`refactor/…`, `fix/…`, `chore/…`, `test/…`, `docs/…`). Order: bugs and security → structure → duplication and dead code → hardcoding and reinvented code → readability → conventions and docs.

## 2. Rules while changing code

- Smallest complete change per item, but finish it: callers, tests, fixtures, configs, docs, exports.
- Duplication: merge only code that represents the same concept; the shared version gets an obvious owner and location. No generic helper to save three lines.
- Dead code: delete only after confirming no dynamic import, framework convention, external consumer or script uses it.
- Hardcoding: environment-dependent values → the validated config (`quality-validation`); repeated literals → one named constant next to the domain that owns it; magic numbers → named constants with the unit in the name (`TIMEOUT_MS`).
- Reinvented code: standard library first, then an installed dependency, then a new well-maintained package (criteria and approval rules in `quality-deps`).
- Patterns: introduce one only for a problem visible in the code; remove abstractions that add indirection without value.
- Keep error handling and validation when moving or merging code.
- Fixed bug → regression test that fails before the fix.
- Comments explain why, constraints or edge cases. No narration.
- No `any`, `@ts-ignore`, lint disables, skipped tests or weaker compiler settings to get green. A real exception gets a one-line reason.

## 3. Write the conventions down

Update the single source of truth for contributors (prefer `AGENTS.md` with `CLAUDE.md` importing it via `@AGENTS.md`, or whatever the repository already uses). Short, concrete rules:
- where new features, shared components, domain logic, API code, schemas, types, config and tests go;
- what may import what, and the barrel-file policy;
- naming rules;
- the validation policy (from `quality-validation`);
- the commands to run before pushing.

Make the rules enforceable where reasonable with the `quality-guardrails` skill. Text goes through the `docs-review` writing rules: short, specific, no filler.

## 4. Verify and ship

After each change: `repo-check` in verify mode (no regressions against the baseline), read your own diff as a reviewer (accidental behaviour changes, leftovers, formatting noise, secrets, stale comments), then ship with `git-ship`.

## Report

Grouped by architecture, code quality, bugs, security, tests, tooling, docs: what changed and where; removed code and dependencies; conventions added; check results before and after; PRs and merge commits; `RISKY` items left for the owner with evidence.
