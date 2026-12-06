---
name: solve-prs
description: Get every open pull request to a decided state in any repository - review it, fix failing CI, resolve conflicts and review comments, then merge it to main through ship (or close it as superseded or stale with the owner's OK), ending with only main. Handles the owner's PRs, dependency-bot PRs and contributor PRs differently. Does no web research beyond the release notes of a bumped dependency. Use for "solve the PRs", "merge the open PRs", "fix the failing PR", "handle the dependency bot".
---

# Solve pull requests

Read first: [references/rules.md](references/rules.md), [references/ask.md](references/ask.md).

## Ask before

- merging a PR written by another person;
- closing any PR without merging;
- a major dependency upgrade that needs code changes or changes behaviour;
- resolving a conflict where both sides changed the same logic and the right result isn't obvious;
- dismissing or overriding a reviewer's request.

Batch the questions; keep working on PRs that don't need an answer.

## 1. Inventory

`gh pr list --state open --json number,title,author,headRefName,isDraft,mergeable,reviewDecision,statusCheckRollup,createdAt`. For each: `gh pr view <n> --comments`, `gh pr diff <n>`, `gh pr checks <n>`.

Classify: owner's PR · bot PR · contributor PR · draft · stale (no activity, superseded, already on `main`).

Order: PRs others depend on first, then smallest risk. Run the `ship` preflight once.

## 2. Work each PR

**Review first, every PR**: correctness, security, tests, scope, the repo's conventions. A real problem means fix it or ask, never merge it.

**Owner's PR, branch already `kind/short-text`**: `gh pr checkout <n>`, address review comments, fix CI, resolve conflicts by merging `origin/main` into the branch (no rebase, no force-push), push, then continue from `ship` "Wait for CI".

**Owner's PR with a non-conforming branch name**: create `kind/short-text` from its head, push, open a new PR with "Supersedes #<old>", close the old one with a one-line comment, delete its branch. Then as above.

**Bot PR** (dependency updates):
- Read the release notes or changelog between the two versions.
- Patch/minor, green CI, no breaking note → merge per `ship`.
- Needs code changes → branch `build/bump-<package>` from the PR head, fix, ship it, close the bot PR as superseded.
- Major with breaking changes → list what breaks in this code and ask.

**Contributor PR**: review; fix CI or conflicts only if they allowed maintainer edits and the owner agrees; keep their authorship of their commits (your commits on top are the owner's). Merge only on the owner's yes.

**Draft or stale**: report, don't touch, unless the owner said to close stale PRs.

## 3. Merge and clean

Every merge through `ship` (green checks, permitted method, `main` green after). When all PRs are decided, `ship` branch cleanup so only `main` remains.

## Report

Per PR: number, title, author type, outcome (merged / superseded by #N / closed / waiting), CI result, merge commit. Open questions at the end.
