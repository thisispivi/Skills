---
name: quality-guardrails
description: Make the project's rules enforce themselves - formatter, linter, strict type checking, import and architecture boundary rules, commit message checks, fast pre-commit hooks, fuller pre-push hooks and matching CI jobs with least-privilege permissions - using the tools the project already has, and verifying the hooks actually fire after a normal install. Use for "add pre-commit hooks", "enforce the guidelines", "set up lint/CI", "husky", "lefthook", "pre-commit", "commitlint", "stop bad code from being pushed".
---

# Guardrails: rules that run by themselves

## Ask, don't guess

Ask (multiple-choice question tool if available, otherwise a short numbered list; recommendation first, one line of evidence, consequence of each option) when:
- a new tool would duplicate one already configured (two linters, two hook managers);
- a stricter rule produces many existing violations: fix them all now, or enable it as a warning with a follow-up issue;
- adding commit message enforcement (commitlint) or any rule that changes how the owner works;
- a CI change needs secrets, paid runners or repository settings.

## 1. Inventory

Read formatter, linter and type configs, hook managers (`.husky/`, `lefthook.yml`, `.pre-commit-config.yaml`, `simple-git-hooks`), CI workflows, and the rules written in `CLAUDE.md`/`AGENTS.md`/`CONTRIBUTING.md`. Run the baseline with `repo-check`.

For each written rule, mark: enforced by a tool / could be enforced / judgement only.

## 2. Pick tools (reuse first)

| Need | JS/TS | Python |
|------|-------|--------|
| Format | existing Prettier or Biome | ruff format (or existing black) |
| Lint | existing ESLint (flat config) or Biome | ruff |
| Types | `tsc --noEmit` with `strict` | mypy or pyright, whichever exists |
| Boundaries | `eslint-plugin-boundaries`, `no-restricted-imports`, or `dependency-cruiser` | `import-linter` |
| Hooks | existing manager; else husky + lint-staged (or lefthook) | pre-commit |
| Commits | commitlint with `@commitlint/config-conventional` (ask first) | commitizen check or the pre-commit commitlint hook |

Other stacks: the ecosystem's standard tools (`gofmt`/`golangci-lint`, `cargo fmt`/`clippy`…).

## 3. Hooks

- **pre-commit** (seconds): format and lint only staged files, plus quick checks (no secrets in staged files if a scanner is already available, no merge markers, no large files).
- **commit-msg**: Conventional Commits, if the owner agreed.
- **pre-push** (under ~1–2 minutes): full lint, type check, unit tests; build only if fast.
- Hooks must install themselves after a normal install (`"prepare": "husky"` or the manager's equivalent; `pre-commit install` documented in setup for Python). No undocumented manual steps.
- Prove they fire: run `git hook run pre-commit` (git ≥ 2.36) or the manager's run command, and make one throwaway commit on a scratch branch with a deliberate lint error, then delete the branch.

## 4. CI

- The same checks as pre-push, plus build and the slower suites. Hooks are a convenience; CI is the gate.
- `permissions:` at the least needed (`contents: read` by default), pinned action versions (major tag at least; full SHA for third-party actions), dependency caching, `concurrency` to cancel superseded runs, no secrets exposed to `pull_request` from forks.
- Make the checks required on `main` only with the owner's OK (repository settings).

## 5. Ship

Never weaken an existing rule to get green. `repo-check` in verify mode, then `git-ship` (`ci/…` or `chore/…`). Document the commands in the contributor guide in two or three lines.

## Report

Rules now enforced and by what, hooks and what each runs (with measured durations), CI jobs, rules still judgement-only, decisions for the owner.
