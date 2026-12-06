---
name: git-solve-issues
description: Work through open GitHub issues one by one - read each with its comments, reproduce, fix with a regression test, and ship each on its own kind/short-text branch through git-ship (PR that closes the issue, green CI, merge to main), ending with only main. Use for "solve the issues", "fix the open issues", "work on issue #N", or after git-create-issues.
---

# Solve issues

## Ask, don't guess

Ask (multiple-choice question tool if available, otherwise a short numbered list; recommendation first, one line of evidence, consequence of each option) when:
- an issue is ambiguous, contradicts another issue, or is a question rather than a task;
- the fix needs a product, API, schema, dependency-major or security trade-off decision;
- the issue is assigned to someone else or has an open PR from someone else;
- you can't reproduce it and the report is too thin to guess the intent.

Skip that issue, keep going with the others, and put every question in one batch. Don't ask what the code, tests or issue thread already answer.

## 1. Pick and order

1. Issues: the ones the owner named, otherwise `gh issue list --state open --json number,title,labels,assignees,body --limit 100`.
2. Read each fully: `gh issue view <n> --comments`. Check for linked PRs (`gh pr list --search "<n>" --state all`).
3. Order by priority labels, then dependencies ("Depends on #N"), then smallest risk first when equal. Dependent issues wait for their dependency to be merged.

## 2. For each issue

1. Branch from fresh main per `git-ship` (`fix/…` for bugs, `feat/…` for features, and so on).
2. Reproduce first: a failing test when the stack allows it, otherwise exact manual steps you ran. Bugs: grep every caller of what you touch and fix the root cause once.
3. Make the smallest complete change that meets every acceptance criterion. Follow the repository's guidelines and existing patterns.
4. Regression test that fails before and passes after.
5. Run the checks (`repo-check` skill if available). For UI issues, also check the behaviour in a browser.
6. Ship with `git-ship`: Conventional Commit, PR body with `Closes #<n>` and how it was verified, green CI, merge, main green.
7. The issue closes through the PR. If it didn't (different base, or the keyword was missing), close it with a one-line comment pointing to the PR.

Never merge a red PR to keep going. If an issue turns out bigger than it looked, stop, comment the findings on the issue, and ask whether to split it.

## 3. Finish

Run the branch cleanup from `git-ship` step 6.

## Report

Per issue: number, title, branch, PR, merge commit, CI result, or why it was skipped. Questions waiting for the owner at the end, in one list.
