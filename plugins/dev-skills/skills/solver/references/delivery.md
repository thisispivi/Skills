# Delivery: branch → commit → PR → checks → merge → verify → clean

## 0. Preflight (once per run)

1. **Identity**: `git config user.name`, `git config user.email`, `gh auth status`, `gh api user --jq .login`. The commit email should belong to that account (its noreply address, a verified email, or the email on the owner's own recent commits: `git log --format='%an <%ae>' -10`). Mismatch → ask. Never change it.
2. **Repo**: `git status`, current branch, `git remote -v`, `gh repo view --json nameWithOwner,defaultBranchRef,squashMergeAllowed,mergeCommitAllowed,rebaseMergeAllowed,deleteBranchOnMerge,viewerPermission`.
3. **Policy**: rulesets (`gh api repos/{owner}/{repo}/rules/branches/<base>`), branch protection (verify access before interpreting 404), required checks and reviews, merge queue (a `merge_queue` rule), CODEOWNERS, signed-commit/DCO requirements. Unreadable with this token → say so and treat as unknown, not absent.
4. **CI**: workflows and `gh run list --branch <base> -L 5`. Base red now → stop integration; PR-only until fixed.
5. **Local changes you didn't make** → `git worktree add <scratch>/<run-id> <base>` and work there; never stash them.
6. Merge method: config `merge_method` if the repo allows it, else the one allowed method; none of the allowed match → ask.

## 1. Branch

- From the fresh base: `git fetch origin && git switch -c <branch> origin/<base>`.
- No remote: branch from the local base, and stop before merge even with `no_ci: local-checks`, which concerns repositories that have a remote but no CI.
- Name from config `branch_pattern` (default `{type}/{issue}-{slug}`: `fix/42-modal-focus`). `type` is the Conventional Commit type; slug 2–5 kebab-case words. If the repo already uses another convention (count recent branches/PRs), follow it.
- Collisions: check local branches, remote branches, worktrees and open PRs. Reuse a branch only if it holds this same task.
- An epic uses one branch named after the epic issue (`refactor/12-account-security`).
- No stacked branches. A dependent item starts after its prerequisite is merged and the base is green.

## Review gate

Use a fresh, restricted reviewer for meaningful changes when supported. Give only the issue, candidate diff and relevant contracts. For trivial edits perform a separate diff pass. Report whether review was independent. Check failure paths, type invariants and test effectiveness. Select a PR Review Toolkit agent only for a material question. Use Matt’s TDD and property-based guidance for applicable invariants. No external writes.

Require a failing-before and passing-after regression for security fixes. Recheck the affected controls and authorized Post Patch Validation evidence. For UI repeat the relevant rendered journeys. Block completion for unmet acceptance criteria. Record reviewed base, head and tree. Invalidate affected checks and review after any candidate change, including base updates or hook edits. Human reviews still apply.

## 2. Commit

- `type(scope): summary`: imperative, lowercase, ≤ 72 chars, no period. Body says why when the diff doesn't. `BREAKING CHANGE:` footer when it applies. Footer `Refs #42` (config `commit_footer: refs`), qualified `owner/repo#42` across repos.
- Before committing: checks in verify mode; read `git diff --staged` for secrets, debug output, generated noise and unrelated files.
- A failing hook is a real problem: fix and commit again. Never `--no-verify`.
- After: `git log -1 --format='%an <%ae> | %cn <%ce>%n%B'` shows the owner's identity and the required trailers only.

## 3. Push and PR

- `git push -u origin HEAD` (never to the base).
- Exactly one PR per branch: `gh pr list --head <branch> --state all` first.
- `gh pr create --base <base> --title "<commit summary>" --body-file <file>`. Body: what and why, how it was verified (checks table), risks, and `Closes #42` only when merging this PR into the default branch satisfies the whole issue; otherwise `Refs #42`.
- Epic PR: one `Closes #N` line per finished issue plus the epic itself only when none is left out; a table maps every acceptance criterion to its proof; commits stay separate for review even when the merge squashes them. With `releases: on-main` the body starts with "Merging this releases X.Y.Z".
- `gh pr view <n> --json closingIssuesReferences` confirms the link. `gh pr diff <n> --name-only` lists only intended files.

## 4. Checks on the PR

- Watch the checks for the **current head SHA**: `gh pr view <n> --json headRefOid`, `gh pr checks <n> --required --watch`. Expected checks that haven't started yet are pending, not passing; "no checks reported" → re-check after the workflow had time to start, then treat as no CI.
- Missing, cancelled, timed-out, or skipped-without-reason required checks are not green.
- Red: `gh run view <run-id> --log-failed`, fix on the same branch, push, wait again; at most config `retries` attempts, then mark the item `failed` with the evidence.
- Every push changes the head: re-read the diff and re-run the relevant local checks.
- Time budget reached → save state with the run IDs and stop with "resume with `/dev-skills:solver resume`".

## 5. Merge gate (per PR, in dependency order)

Integration mode from config: `pr-only` stops after step 4. `per-issue` merges each item before starting the next. `batch` merges after the batch's PRs are open and reviewed.

Require explicit approval, even for legacy auto, per config `merge_approval` (`per-batch`: one question listing every PR, its checks and risk). Owner-authored PRs created in this run only; other people's PRs always need an explicit yes.

**Merge queue configured** → `gh pr merge <n> --match-head-commit <reviewed-sha>` adds it to the queue (only if the owner allowed it); the queue builds the merge candidate. Workflows providing required checks must listen to `merge_group`; if they don't, report it as a blocker. Wait for the actual queue result and verify the resulting merge SHA on the base as in steps 5–7 below.

**No queue**, before each merge:

1. `git fetch origin`; record the base SHA. Base's latest run for that SHA must be green.
2. PR up to date with base (`gh pr view <n> --json mergeStateStatus,mergeable,headRefOid,reviewDecision`). Behind → update with the repo's allowed method (merge the base in, no force-push), push, and wait for checks on the new head.
3. Required checks green on exactly that head, reviews and conversations satisfied, `viewerPermission` allows the merge.
4. `gh pr merge <n> --<method> --match-head-commit <head-sha> [--subject "<type(scope): summary> (#<n>)"]`. Never `--admin`.
5. Read the merge commit: `gh pr view <n> --json mergeCommit,state`.
6. Wait for the base's CI run **for that merge commit SHA** (`gh run list --branch <base> --commit <sha>` / `gh run watch`). Not "the latest successful run".
   With `releases: on-main`, also wait for the release job and confirm tag, release and published artifact for that version. A missing release is a failure to report, not a detail.
7. Next PR. Its base moved, so its earlier green no longer counts: back to step 1.

**Red after merge** (base check or expected deployment fails): stop all merges, report SHA and failing checks, propose a linked fix-forward or revert issue + PR, and wait for the owner. Never revert, bypass or deploy silently.

**No CI at all**: config `no_ci: pr-only` (default) stops at PRs. `local-checks`: merge only after the owner approves this batch, record the full local run in the PR, and run the full local checks on the updated base after each merge; say clearly that no remote verification happened.

## 6. Issue closure

After merge into the default branch, `gh issue view <n> --json state` confirms auto-close. Still open → check every acceptance criterion; close manually only if all are met and the owner's config or answer allows it, with a comment linking the PR. Partial work leaves it open with a progress comment.

## 7. Cleanup

Config `branch_cleanup: merged-own` deletes only branches **this run created**, after:

- the PR state is `MERGED` and its `headRefOid` equals the branch tip (needed after squash merges, where ancestry proves nothing);
- the base's post-merge checks are green.

Then local `git branch -D <branch>` and remote `git push origin --delete <branch>` (skip if the platform's auto-delete already removed it; report that). Never delete: the default branch, protected or release branches, branches with open PRs or unmerged commits, fork branches, branches the run didn't create, or a worktree with changes. Remove the run's own clean worktrees. Report local and remote results separately. Return the owner to the branch they started on, or to an up-to-date default branch if they prefer.
