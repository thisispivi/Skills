---
name: solve-issues
description: Work through GitHub issues one by one in any codebase - optionally turn a list of problems or requests into well-formed issues first - then reproduce, apply the decision recorded in the issue (bug fixes, features, runtime validation, dependency changes, docs, UX, security), add regression tests, and ship each on its own kind/short-text branch through ship (PR that closes the issue, green CI, merge to main), ending with only main. Does no web research: decisions come from the issue or from an audit skill. Use for "solve the issues", "fix issue #N", "create an issue for each thing and fix them", "implement the audit findings".
---

# Solve issues

Read first: [references/rules.md](references/rules.md), [references/ask.md](references/ask.md).

## No research here

Apply what the issue decided. When an issue needs a choice nobody made (which library, which convention, which behaviour), ask, or point to the audit that decides it (`code-audit`, `security-audit`, `ux-audit`, `feature-ideas`). Never pick a technology yourself. Look up the docs of an already-chosen library only to use its API correctly at the installed version.

Issues marked "Applied by: code-refactor" belong to `code-refactor`.

## Ask when

- an issue is ambiguous, contradicts another, or is a question rather than a task;
- the fix needs a product, API, schema, major-upgrade or security trade-off decision;
- the issue is assigned to someone else or has someone else's open PR;
- you can't reproduce it and the report is too thin to guess the intent.

Skip that issue, keep going with the others, ask everything in one batch.

## 0. Create issues (when given a list)

From the owner's message, an audit report or the conversation: follow [references/issues.md](references/issues.md). Ask whether to only create them or also solve them.

## 1. Pick and order

1. The issues the owner named, otherwise `gh issue list --state open --json number,title,labels,assignees,body --limit 100`.
2. Read each fully: `gh issue view <n> --comments`; linked PRs: `gh pr list --search "<n>" --state all`.
3. Order by priority, then dependencies, then lowest risk. Dependent issues wait for their dependency to be merged.

## 2. For each issue

1. Branch from fresh main per `ship` (`fix/…`, `feat/…`, `build/…`, `docs/…`…).
2. Reproduce first: a failing test when possible, otherwise exact manual steps you ran. Bugs: find every caller of what you touch and fix the root cause once.
3. Smallest complete change that meets every acceptance criterion, following the repo's existing patterns. Kind-specific rules below.
4. Regression test that fails before and passes after.
5. Checks in verify mode (`ship`); UI issues also in a browser.
6. Ship: PR with `Closes #<n>` and how it was verified, green CI, merge, `main` green. If the issue didn't close, close it with a one-line comment pointing to the PR.

Never merge red to keep going. Issue bigger than it looked → comment the findings on it and ask whether to split.

## Kind-specific rules

**Runtime validation** (with the validator the issue names, or the one the repo already uses)
- One schema per data contract, next to the domain that owns it; types derived from it where the language allows; delete hand-written duplicates.
- Validate once at the edge, pass the typed result inward.
- Strict where it matters: public and security-sensitive inputs reject unknown fields; create/update inputs list exactly the writable fields (never spread a request into a database write).
- Coerce only text-by-nature input (query, params, env, forms). Constraints state the real rule (lengths, ranges, enums, formats, max sizes).
- Environment and config: parsed once at startup, fail fast with a readable list of problems (never printing secret values), typed object exported; the example env file matches the schema exactly with fake values.
- External responses: parse safely; on failure log the path of the mismatch (not personal data) and return a controlled error.
- One error format for every endpoint, built by one shared helper. Validation is not authorization: keep permission checks.
- Tests: valid, invalid, boundaries, defaults, unknown fields, fields that must not be writable, env loader failing fast.

**Dependencies** (the change the issue decided)
- Install, upgrade or remove with the repo's package manager so the lockfile updates correctly; respect the pinning style.
- Upgrades: read the changelog and migration guide between versions, one major at a time, run the checks.
- Removals: one group at a time, checks after each.
- PR body carries the evidence from the issue.

**Docs**
- Fix every mismatch the issue lists; check commands, paths, env vars, defaults, versions and links you touch. Rules in [references/writing.md](references/writing.md).

**Public names** (routes, fields, env vars, config keys, database names)
- Follow the migration path in the issue (aliases, deprecation period, data migration); never rename silently.

**Security**
- Fix the root cause, add the regression test that the finding suggested; never put exploit details in public PRs for a private advisory.

**UX**
- Fix the shared component, not each usage; verify keyboard, focus, reduced motion and screen-reader behaviour in a browser.

## 3. Finish

Branch cleanup from `ship` (only `main` left).

## Report

Per issue: number, title, branch, PR, merge commit, CI result, or why it was skipped. Questions for the owner in one list.
