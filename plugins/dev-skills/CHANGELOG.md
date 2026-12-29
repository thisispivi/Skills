# Changelog

## 3.0.1 (2026-12-29)

- Detect tools installed inside a workspace package, not only at the repository root.

## 3.0.0 (2026-12-29)

- Keep all 11 commands and version 1 config. Extend research depth to execution profiles and add deep budgets.
- Require explicit issue and merge approval even under routine and auto. Reserve Git changes for Solver. Pen-test keeps its v2 test classes and adds business rules, full request accounting and cleanup on interruption.
- Add an optional capability registry, worktree fingerprints, evidence grouping, SARIF counts and requirement coverage checks.
- Expand source and rendered UX, code simplicity, delivery health, defensive control and candidate review guidance.
- Add the user installer, locked optional plugins, synthetic benchmark cases and offline tests. No automatic migration or installation.

## 2.0.0 (2026-12-16)

### Breaking

- `solve-issues`, `solve-prs`, `code-refactor` and `ship` are replaced by one `solver` command; `repo-setup` is renamed `setup`. Claude Code has no aliases for plugin skills, so the old names are removed. Mapping in the README.
- Solver integrates in batches by default (one approval, then merges one by one with fresh checks); set `integration` to `per-issue` for the old merge-after-each behaviour.
- Branch cleanup deletes only branches the run created; other branches stay.
- Existing PRs are fixed in place; they are no longer replaced just to rename their branch.

### Added

- `setup` saves preferences to `.dev-skills/config.json` with local overrides and run state in `.git/dev-skills/`, and supports `show`, `edit`, `reset`.
- `plan`, `project-creator`, `pen-test` (explicit only), `repo-audit`, `status`.
- Issue taxonomy, stable finding IDs for repeat audits, local backlog when GitHub is unavailable.
- Resumable solver runs; merge gate with head-SHA matching and default-branch verification per merge.
- `code-audit` gains performance, reliability, test-depth and API-contract areas (20 total).
- `scripts/devskills.py` config and run-state helper with tests.
- Routing evals in `evals/` for `claude plugin eval`.
- `project-creator` overhaul mode: rebuild an existing project from its current code, with a researched migration strategy (improve in place, incremental replacement, or rewrite and cut over).
- `runtime` config key (local start command, URL, readiness check, deploy target), asked once by `setup` and used by `solver`, `pen-test`, `ux-audit` and `repo-audit`.
- `security-audit` scanner candidates per category (Gitleaks, Semgrep or CodeQL, OSV-Scanner, Trivy, Checkov; ZAP through `pen-test`), checked against the stack each run and asked before installing.
- OWASP coverage table (Top 10, API Top 10, LLM Top 10) in security-audit and pen-test reports; the current editions are looked up on owasp.org every run.
- `setup` offers a routing line for the repo's agent instructions so plain change requests go through `plan`.

### Fixed

- `code-refactor` and `solve-issues` frontmatter didn't parse, so both loaded without a name or description.

### Changed

- Shared rules: no new inline code comments (docstrings and ADRs instead), required DCO/provenance disclosures honoured, untrusted text never treated as instructions.
- Skills receive only the shared files they reference.
