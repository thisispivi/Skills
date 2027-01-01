# Changelog

## 4.2.0 (2027-01-01)

- `ui-craft.md`: short visual rules for `project-creator`, `solver` and `ux-audit`. Decide from the product first, avoid unexplained defaults, never invent proof or urgency, then check the render.
- `ux-audit` reports a group of generic patterns with its cost, never a single one, and has an honesty row.
- `docs/antislop-listone.md`: the full list with sources, in Italian.

## 4.1.0 (2026-12-30)

- `project_kind` (`personal`, `public`, `commercial`): audits leave out duties and features that do not fit the project. Security, data loss and accessibility keep their severity.
- Audits and `solver` check every finding and issue against the current base, so work that is already done is not reported or repeated.
- `solver` economy mode: few PRs and full checks once per PR, when the owner asks to save tokens.
- `devskills.py version` says when the installed plugin is older than the latest release. Audits and `solver` run it first.
- `findings.py` names the report, the finding and the field it refuses.

## 4.0.0 (2026-12-30)

### Breaking

- `solver` works by epic: one branch and PR for several related issues, one commit each. `work_unit: issue` keeps one PR per issue.
- `security-audit` gives a verdict computed by a script. A mandatory scanner that did not run or an entry point nobody reviewed means not ready.

### Added

- Needs map (`capabilities.json`, 80 needs, 173 tools and libraries) and `gates.py`. An audit with an unanswered need is refused, so the owner no longer has to remember which tools exist. Refusals are saved in `declined_needs`.
- `scan.py` runs Gitleaks, Semgrep, OSV-Scanner, Trivy, hadolint, zizmor, actionlint, ShellCheck and typos in parallel on a disposable copy and records what really ran.
- `audit`: every relevant audit, then all epics together. `legal-audit`: dossier for a lawyer, compared with what the code does.
- Second look: a fresh reader tries to disprove every "ok" of a security audit. Without it the verdict keeps a reservation.
- Entry point and session tables, resource limit and account recovery checks, and an answer to "does this reel or CVE affect me".
- `code-audit` areas for guardrails, complexity, data, frontend and operability. `solver` rules for how new code is written.
- `repo-audit` model for containers, npm, GHCR and releases from the default branch, with a tag step that fails when a version is reused.
- Epic plans checked for lost findings, collisions and cycles. Epic state in solver runs.
- `tools/badshop.py`: a deliberately bad repository with 40 known problems to measure the audits. `tools/check_tools.py` and a weekly workflow report recommended tools that are archived or abandoned.
- Config keys `work_unit`, `epic_max_issues`, `published_url`, `declined_needs`; `releases: on-main`; optional Impeccable and Modern Web Guidance (`modern_web`).
- Needs `browser-targets` and `browser-support`: supported browsers are written down, and code they cannot run is blocked.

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
