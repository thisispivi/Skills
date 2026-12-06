---
name: ship
description: Run the repository's real checks and deliver changes the owner's way - find the definition of done (CI, scripts, task runners, contributing docs) and run it with a baseline to compare against, then one branch per change named kind/short-text, Conventional Commits with the owner as the only author (no co-author, "generated with" or AI mentions anywhere), push, pull request, wait for green CI, merge into main, and delete every branch no longer needed so only main remains. Works with any language. Use for "ship it", "commit and push", "open a PR", "merge to main", "run the checks", "does it pass", "clean up branches", "I just want main", and whenever another skill delivers work.
---

# Ship: checks → branch → commit → PR → green CI → main only

Read first: [references/rules.md](references/rules.md), [references/ask.md](references/ask.md).

## Ask before

- the commit identity doesn't match the GitHub account;
- uncommitted changes you didn't make are present;
- deleting a branch with unmerged work;
- a required review or a red check on `main` blocks the merge, or the repo forbids the merge method;
- a check needs credentials, paid or external services, a non-local database, or could migrate, seed, deploy or publish;
- a required tool or runtime is missing and installing it would change the machine.

## 0. Preflight (once per session)

1. Identity: `git config user.name`, `git config user.email`, `gh auth status`, `gh api user --jq .login`. The commit email must belong to that account: its noreply address (`<id>+<login>@users.noreply.github.com`), a verified email (`gh api user/emails` if the token allows), or the email on the owner's own recent commits (`git log --format='%an <%ae>' -10`). Mismatch → stop and ask. Never invent or switch identity.
2. State: `git status`, current branch, `git remote -v`, and `gh repo view --json defaultBranchRef,squashMergeAllowed,mergeCommitAllowed,rebaseMergeAllowed,deleteBranchOnMerge`.
3. CI: `.github/workflows/` (or other CI config) and `gh run list -L 5`. No CI → tell the owner once that the merge gate is the local checks.
4. Commit rules: commit-message linter config, `CONTRIBUTING.md`, `CLAUDE.md`/`AGENTS.md`. Stricter repo rules win.

## 1. Checks

Two modes: **baseline** (before changing anything: record, don't fix) and **verify** (after changes: compare, fix what you broke).

**Find the definition of done**, in this order of authority: CI workflows → `CLAUDE.md`/`AGENTS.md`/`CONTRIBUTING.md` → manifests and task runners (package scripts, Makefile, justfile, project config files) → git hooks. Use the commands they prescribe, with the package manager the lockfile implies. Never invent a replacement.

**Run in dependency order**: install without changing the lockfile (the package manager's frozen/CI mode) → format check (check mode, not write) → lint → type check → unit tests → integration tests (local or disposable services only) → build → local end-to-end tests → dependency audit (informational). Long commands in the background. Record command, exit code, duration, test counts, new warnings.

**Classify failures**:
- code failure: yours → fix; pre-existing (same in baseline) → report, don't hide;
- environment failure (missing service, port, network, binary, OS quirks such as line endings, path separators, shell syntax, case-insensitive file systems): report what's missing and the command that would provide it;
- not run: say why. Skipped means "not verified", never "passed".

```text
| Check | Command | Baseline | Now | Status |
|-------|---------|----------|-----|--------|
| Tests | <cmd>   | 212 passed, 3 skipped | 215 passed, 3 skipped | pass (+3 new) |
```

Regressions must be zero before shipping.

## 2. Branch

- One branch per independent change (one issue → one branch → one PR).
- `kind/short-text`: `kind` is the Conventional Commit type (`feat`, `fix`, `refactor`, `perf`, `test`, `docs`, `style`, `build`, `ci`, `chore`, `revert`); `short-text` is 2–5 lowercase kebab-case words. Example: `fix/modal-focus-restore`.
- From fresh main: `git switch main && git pull --ff-only && git switch -c kind/short-text`.
- A change that depends on another waits until that one is merged. No stacked branches unless the owner asks.
- Branch already exists → `git log main..<branch>`; reuse only if it holds this same work, otherwise ask.

## 3. Commit

- `type(scope): summary`: imperative, lowercase, no final period, ≤ 72 characters. Body explains why when the diff doesn't. `BREAKING CHANGE:` footer when it applies.
- Focused commits; never "wip", "updates", "fix stuff".
- Before committing: checks in verify mode, and read `git diff --staged` for secrets, debug output, temporary and unrelated files.
- A failing hook is a real problem: fix it and commit again.
- After committing: `git log -1 --format='%an <%ae> | %cn <%ce>%n%B'` shows the owner and no trailer.

## 4. Push and open the PR

- `git push -u origin HEAD`.
- `gh pr create --base main --title "<commit summary>" --body-file <file>`. Body: what changed and why, how it was verified, `Closes #N` when an issue exists. Nothing else.
- `gh pr diff --name-only` lists only the intended files.

## 5. Wait for CI

- `gh pr checks <n> --watch` (in the background if it can outlast the timeout). "No checks reported" → re-check after the workflow had time to start; still none → no CI.
- Red: `gh run view <run-id> --log-failed`, fix on the same branch, push, wait again.
- Same check red on `main` → pre-existing: don't merge around it; report and ask.
- Required review → ask the owner. Never approve with another account.

## 6. Merge

- Method the repo allows; default squash, which keeps the owner as author: `gh pr merge <n> --squash --delete-branch --subject "<type(scope): summary> (#<n>)"`. Squash disabled → `--merge`; only rebase → `--rebase`.
- `git switch main && git pull --ff-only`; confirm the change is there.
- Wait for the run on `main` for that commit (`gh run list --branch main -L 3`, `gh run watch <id>`). Red → fix forward with a new `fix/…` branch.
- Attribution on GitHub: `gh api repos/{owner}/{repo}/commits/<sha> --jq '.author.login, .commit.author.email, .commit.message'`.

## 7. Leave only main

After the last merge, with `main` green:
1. `git fetch --prune`, `git branch -vv`, `git branch -r`, `gh pr list --state open`.
2. Delete branches whose PR is merged: local `git branch -d` (after a squash merge `-D` is safe only once `gh pr view <branch> --json state` says `MERGED`), remote `git push origin --delete <branch>`.
3. Other branches: delete without asking only if `git branch --merged main` lists them. Unmerged commits, an open PR or protection → show branch, last commit, author, date; ask: keep, delete, or open a PR.
4. Never delete `main` or the default branch. Finish on `main`, clean tree, up to date with `origin/main`.

## Report

Checks table. Per change: issue, branch, PR, merge commit, CI on the PR and on `main`, attribution check. Final branch list and anything left, with the reason.
