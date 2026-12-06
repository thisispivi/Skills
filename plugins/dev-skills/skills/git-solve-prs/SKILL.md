---
name: git-solve-prs
description: Get every open pull request to a decided state - review it, fix failing CI, resolve conflicts and review comments, then merge it to main through git-ship (or close it as superseded or stale with the owner's OK), ending with only main. Handles the owner's PRs, dependency-bot PRs and contributor PRs differently. Use for "solve the PRs", "merge the open PRs", "fix the failing PR", "handle dependabot".
---

# Solve pull requests

## Ask, don't guess

Ask (multiple-choice question tool if available, otherwise a short numbered list; recommendation first, one line of evidence, consequence of each option) before:
- merging a PR written by another person;
- closing any PR without merging it;
- a major dependency upgrade that needs code changes or changes behaviour;
- resolving a conflict where both sides changed the same logic and the right result isn't obvious;
- dismissing or overriding a reviewer's request.

Batch the questions; keep working on the PRs that don't need an answer.

## 1. Inventory

`gh pr list --state open --json number,title,author,headRefName,isDraft,mergeable,reviewDecision,statusCheckRollup,createdAt`. For each: `gh pr view <n> --comments`, `gh pr diff <n>`, `gh pr checks <n>`.

Classify: owner's PR · bot PR (Dependabot, Renovate) · contributor PR · draft · stale (no activity, superseded, or already on `main`).

Merge order: PRs others depend on first, then by risk (smallest first). Run the identity preflight from `git-ship` once.

## 2. Work each PR

**Review first, every PR.** Correctness, security, tests, scope. Use the `quality-audit` checklist mindset on the diff. A real problem means fix it or ask, never merge it.

**Owner's PR, branch already `kind/short-text`:** check it out (`gh pr checkout <n>`), address review comments, fix CI, resolve conflicts by merging `origin/main` into the branch (no rebase, no force-push), push, then continue from `git-ship` step 4.

**Owner's PR with a non-conforming branch name:** create `kind/short-text` from its head, push, open a new PR with "Supersedes #<old>", close the old one with a one-line comment, delete its branch. Then same as above.

**Bot PR:**
- Read the release notes or changelog between the two versions (`gh pr view` body usually links them). Patch/minor with green CI and no breaking note → merge with `git-ship` step 5.
- Needs code changes → branch `build/bump-<package>` from the PR head, fix, ship it through `git-ship`, close the bot PR as superseded.
- Major with breaking changes → list what breaks for this code base and ask.

**Contributor PR:** review, fix CI or conflicts only if they allowed maintainer edits and the owner agrees, keep their authorship of their commits (your own commits on top are the owner's). Merge only on the owner's yes.

**Draft or stale:** report, don't touch, unless the owner said to close stale PRs.

## 3. Merge and clean

Every merge goes through `git-ship` steps 4–5 (green checks, permitted method, main green after). When all PRs are decided, run `git-ship` step 6 so only `main` remains.

## Report

Per PR: number, title, author type, what you did (merged / superseded by #N / closed / waiting), CI result, merge commit. Open questions at the end.
