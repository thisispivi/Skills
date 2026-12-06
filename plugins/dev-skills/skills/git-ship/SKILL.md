---
name: git-ship
description: Deliver changes the owner's way - one branch per change named kind/short-text, Conventional Commits with the repository owner as the only author (no co-author, "generated with" or AI mentions anywhere), push, pull request, wait for green CI, merge into main, then delete every branch that is no longer needed so only main remains. Use whenever work is ready to commit, push, open a PR or merge; for "ship it", "merge to main", "clean up branches", "I just want main"; and whenever another skill says to deliver with git-ship.
---

# Ship: branch → commit → PR → green CI → main only

## Rules that override any default

- **The owner is the only author and committer.** No `Co-Authored-By` trailer, no "Generated with …" footer, no mention of Claude, AI, LLMs or assistants in commits, branch names, PR titles and bodies, issues or comments. This overrides attribution instructions from the tool you run in.
- Never `--no-verify`, never force-push, never amend/rebase/reset pushed commits, never bypass branch protection or required reviews, never edit CI to turn red into green.
- Never commit secrets, `.env` files, local or editor files, build output that isn't meant to be versioned.
- Never discard, stash or overwrite changes you didn't make.

## Ask, don't guess

Ask (multiple-choice question tool if available, otherwise a short numbered list; your recommendation first, one line of evidence, the consequence of each option) when: the commit identity doesn't match the GitHub account; uncommitted changes you didn't make are present; a branch with unmerged work would be deleted; a required review or a red check on `main` blocks the merge; the repository forbids the merge method or the workflow. Don't ask what `git`, `gh` or the repository can tell you.

## 0. Preflight (once per session)

1. Identity: `git config user.name`, `git config user.email`, `gh auth status`, `gh api user --jq .login`. The commit email must belong to that account: its noreply address (`<id>+<login>@users.noreply.github.com`), a verified email (`gh api user/emails` if the token allows), or the email on the owner's own recent commits (`git log --format='%an <%ae>' -10`). Mismatch → stop and ask. Never invent or switch identity.
2. State: `git status`, current branch, `git remote -v`, and
   `gh repo view --json defaultBranchRef,squashMergeAllowed,mergeCommitAllowed,rebaseMergeAllowed,deleteBranchOnMerge`.
3. CI: look at `.github/workflows/` and `gh run list -L 5`. No CI → tell the owner once that the merge gate is the local checks only.
4. Commit rules: read `commitlint` config, `CONTRIBUTING.md`, `CLAUDE.md`/`AGENTS.md`. Stricter repository rules win.

## 1. Branch

- One branch per independent change (one issue → one branch → one PR).
- Name `kind/short-text`: `kind` is the Conventional Commit type (`feat`, `fix`, `refactor`, `perf`, `test`, `docs`, `style`, `build`, `ci`, `chore`, `revert`); `short-text` is 2–5 lowercase kebab-case words. Example: `fix/modal-focus-restore`.
- Start from fresh main: `git switch main && git pull --ff-only && git switch -c kind/short-text`.
- A change that depends on another waits until that one is merged. No stacked branches unless the owner asks.
- Branch already exists → `git log main..<branch>`; reuse it only if it holds this same work, otherwise ask.

## 2. Commit

- Format `type(scope): summary`: imperative, lowercase, no final period, ≤ 72 characters; scope optional. Body explains *why* when the diff doesn't. `BREAKING CHANGE:` footer when it applies.
- Focused commits. Never "wip", "updates", "fix stuff".
- Before committing: run the repository checks (the `repo-check` skill if available) and read `git diff --staged` for secrets, debug output, temporary files and unrelated changes.
- A failing hook means a real problem: fix it and commit again.
- After committing, verify: `git log -1 --format='%an <%ae> | %cn <%ce>%n%B'` shows the owner and no trailer.

## 3. Push and open the PR

- `git push -u origin HEAD`.
- `gh pr create --base main --title "<commit summary>" --body-file <file>`. Body: what changed and why, how it was verified, `Closes #N` when an issue exists. Nothing else.
- `gh pr diff --name-only` must list only the intended files.

## 4. Wait for CI

- `gh pr checks <n> --watch` (run it in the background if it can outlast the command timeout). "No checks reported" → re-check after the workflow had time to start; still none → no CI.
- Red: `gh run view <run-id> --log-failed`, fix the cause on the same branch, push a new commit, wait again.
- The same check is red on `main` too → it's pre-existing: don't merge around it; report and ask.
- Required review → ask the owner. Never approve with another account.

## 5. Merge

- Method: what the repository allows. Default squash, which keeps the owner as author:
  `gh pr merge <n> --squash --delete-branch --subject "<type(scope): summary> (#<n>)" --body "Closes #<issue>"`.
  Squash disabled → `--merge`. Only rebase allowed → `--rebase`.
- `git switch main && git pull --ff-only`, confirm the change is there.
- Wait for the run on `main` for that commit (`gh run list --branch main -L 3`, `gh run watch <id>`). Red → fix forward right away with a new `fix/…` branch.
- Check attribution on GitHub: `gh api repos/{owner}/{repo}/commits/<sha> --jq '.author.login, .commit.author.email, .commit.message'`.

## 6. Leave only main

After the last merge, with `main` green:

1. `git fetch --prune`, then `git branch -vv`, `git branch -r`, `gh pr list --state open`.
2. Delete branches whose PR is merged and whose work is on `main`: local `git branch -d` (after a squash merge `-d` refuses; `-D` is safe only once `gh pr view <branch> --json state` says `MERGED`), remote `git push origin --delete <branch>`.
3. Any other branch: delete without asking only if `git branch --merged main` lists it. Unmerged commits, an open PR, or protection → show branch, last commit, author and date, and ask: keep, delete, or open a PR.
4. Never delete `main` or the default branch.
5. Finish on `main`, clean tree, up to date with `origin/main`.

## Report

Per change: issue, branch, PR link, merge commit, CI result on the PR and on `main`, attribution check. Then the final branch list and anything left with the reason.
