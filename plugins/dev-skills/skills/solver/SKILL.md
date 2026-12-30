---
name: solver
description: The one execution command - implements approved GitHub issues, grouped in epics (one branch and PR with a commit per issue) or alone, and handles open pull requests, through the repository's real checks, then integrates them per the saved config (batch merged in dependency order with fresh checks on each merge candidate, per-issue, or PR-only), verifies the default branch after every merge and cleans up only its own merged branches. Covers bug fixes, features, refactors, tooling, dependency updates, docs, UX and security fixes, release workflows, bot and contributor PRs, and resuming an interrupted run. Use for "solve issue 42", "do epic 12", "fix the open issues", "handle the PRs", "merge the batch", "resume". Not for unplanned work with no issue (use plan) or read-only questions (use status).
argument-hint: "epic N | issue N | issues N M | issues all | pr N | prs all | all | resume | merge | review"
---

# Solver

Execution only: decisions come from issues. Read first: [references/rules.md](references/rules.md), [references/config.md](references/config.md), [references/specialists.md](references/specialists.md), [references/ask.md](references/ask.md). Procedures: [references/checks.md](references/checks.md), [references/delivery.md](references/delivery.md), [references/state.md](references/state.md), [references/prs.md](references/prs.md), [references/refactor.md](references/refactor.md), [references/kinds.md](references/kinds.md), [references/issues.md](references/issues.md), [references/writing.md](references/writing.md), [references/epics.md](references/epics.md), [references/code.md](references/code.md).

**Reads** the repo, config, issues, PRs, CI. **Changes** branches, commits, PRs, merges, issue state, its run file; only after showing the scope. **Never** deploys, tags, publishes or changes repo settings itself; with config `releases: on-main` the repository's CI releases an approved merge.

## 1. Scope

Arguments: `$ARGUMENTS`. Accepted forms (natural language works too):

| Form | Means |
|------|-------|
| `epic 12` | that epic: all its open sub-issues in one PR |
| `issue 42` · `issues 42 57` · `issues all` | those issues; `all` = every open issue that is ready |
| `pr 18` · `prs all` | those open PRs |
| `all` | open PRs plus ready issues, deduplicated |
| `resume` | continue the latest unfinished run (state.md) |
| `merge` | run the merge gate on an existing approved batch |
| `review` | review and check only; no commits, no merges |

Nothing given → show the effective config (`devskills.py config show`) and ask the scope in one question. A request with no issue behind it ("add dark mode") → stop and route to `/dev-skills:plan`; tiny fixes go through plan's lightweight path.

## 2. Inventory and preflight

Run `devskills.py version` first. Outdated → stop and ask: update, or go on with this version. Never mix this skill with files of another version.

For `review`, inspect only and return findings without changing state, branches, issues or PRs.

1. For an explicitly approved local bootstrap issue on an unborn branch, Solver alone may create the minimal initial commit before normal branches. Otherwise use delivery preflight (delivery.md §0): identity, repo, policy, CI, local changes. Record base SHA. No GitHub remote or `gh` → local-only: items come from `.dev-skills/backlog/`, work happens on local branches with local checks, and the run stops before push, PR or merge, reporting the branches.
2. Fetch the items: `gh issue view <n> --json number,title,body,labels,assignees,state,comments` and linked PRs; PR inventory per prs.md. Paginate; never truncate silently.
3. Readiness: approved decision, scope and acceptance criteria present; not assigned to someone else; not `needs-decision`. Unready items are listed with what's missing, not implemented.
4. Deduplicate: an open PR that already implements an issue → process the PR instead.
5. Order: dependency graph (native blocked-by, `Blocked by #N`), then priority, risk, effort. Report cycles; dependents of an unmerged prerequisite wait for the next batch.
6. Freeze the batch: at most config `batch_size` independent ready epics or issues. An issue that belongs to an epic is solved through it. Re-read each epic and issue against the current base: drop what is already fixed and close it with the commit that fixed it, report approved decisions that no longer fit. New issues arriving later are not added.
7. Show one table (item, kind, branch, depends on, plan) plus the integration mode, and ask all material questions at once. Then `devskills.py state new …`.

## 3. Each item, sequentially

One writer, one item at a time; no parallel implementation.

1. Baseline checks for the area (checks.md). Reproduce bugs first, ideally as a failing test; characterization tests before risky refactors (refactor.md).
2. Branch from the fresh base (delivery.md §1).
3. Follow code.md. Smallest complete change that meets every acceptance criterion, following the issue's decision and the repo's patterns; kind rules in kinds.md. Docs and tests in the same change. Scope grows → stop, comment findings on the issue, ask to split.
4. Map each acceptance criterion to a result, run verify checks and inspect the complete diff. Apply the review gate in delivery.md before committing.
5. Commit, push, open exactly one PR (delivery.md §2–3). Update the run state at each stage.
   **Epic** or economy group: repeat steps 1, 3 and 4 per issue in order, with targeted checks and one commit each (`Refs #N`), recording `done_issues`. Then once for the whole epic: full checks, complete diff review, one version bump at the highest level needed, one PR. An issue that blocks leaves the epic, stays open with a comment, and the PR says so.
6. Watch PR checks for that head; repair within config `retries` (delivery.md §4).
7. `per-issue` mode: merge gate now (delivery.md §5) before the next item. `batch`/`pr-only`: next item.

Failure: config `failure_policy` `stop` halts the batch; `skip-independent` marks the item `failed` with evidence and continues with items that don't depend on it. Integration or security failures always stop.

**Economy**: only when the owner asks to save tokens or time, or `research_depth` is `quick`. It saves reading and repetition, never checks.

- Join ready epics and single issues into few PRs: security alone, then one PR for each group that shares files or checks. Each PR lists every issue it closes. The limit `epic_max_issues` does not apply.
- Read each file once and use targeted checks per issue. Full checks and the diff review run once per PR, a browser pass once per PR that changes the UI.
- No repeated research: the issue is the decision. Report in one table.
- Run state, one branch at a time from the fresh base, required checks and the merge gate stay as they are.

## 4. Integrate

`pr-only` → stop with the PR list. `batch` → after all items have PRs with green checks, ask once (config `merge_approval`), then merge one by one in dependency order through the gate in delivery.md §5: fresh base, PR current with base or merge-queue candidate, required checks green on that exact head, `--match-head-commit`, then wait for the base's run on the merge commit before the next. Any red on the base stops everything.

Then issue closure (delivery.md §6) and cleanup (delivery.md §7).

## 5. Report

Per item: issue, branch, PR, local/PR/base checks, merge SHA, issue closed?, branch cleaned?, risks. Then blocked/failed items with reason and next action, decisions taken without explicit guidance, and the exact next command (`/dev-skills:solver resume`, `/dev-skills:solver merge`, `/dev-skills:status`). Unfinished work is never reported as done.
