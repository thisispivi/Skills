---
name: status
description: Read-only snapshot of where a repository's dev-skills work stands - effective configuration and where each value comes from, current branch and working tree, default-branch CI health, open PRs and their checks, ready versus blocked issues, the latest solver run with each item's stage, blockers, and the exact next command to run. Changes nothing and never creates config. Use for "status", "where are we", "what's next", "is the batch done", "what's blocking". Not for doing the work (use solver) or saving settings (use setup).
---

# Status (read-only)

Read first: [references/rules.md](references/rules.md), [references/config.md](references/config.md).

**Reads** git, config, run files, `gh`. **Changes** nothing: no fetch that rewrites anything beyond remote-tracking refs, no config creation, no issue or PR edits.

## Gather

1. Repo: `git rev-parse --show-toplevel`, current branch, `git status --short` (counts only for untracked/ignored), ahead/behind the base.
2. Config: `python3 scripts/devskills.py config show` (this skill's folder) or the manual merge from config.md. Missing shared config → "defaults; run `/dev-skills:setup` to save".
3. GitHub (if `gh` works): base branch latest runs (`gh run list --branch <base> -L 3`), open PRs with checks and review state, open issues grouped by `status:ready` / `needs-decision` / `blocked` / unlabelled, PRs and branches created by dev-skills runs.
4. Epics: open parent issues with finished and remaining sub-issues. Latest saved audit reports with their revision; quote the last security verdict only with its commit and say when HEAD has moved since.
5. Latest run: `python3 scripts/devskills.py state show`. For items in flight, compare the recorded stage with GitHub and flag drift ("run says pr-open, GitHub says merged → `resume` will reconcile").

No GitHub access → say which parts are unknown.

## Report

Short sections: **Config** (non-default values and their source), **Repository** (branch, tree, base CI), **Run** (table: item, stage, PR, checks, next), **Backlog** (ready / needs decision / blocked counts with top items), **Blockers**, **Next** (one to three exact commands, most useful first, e.g. `/dev-skills:solver resume`).
