---
name: setup
description: First-run and ongoing configuration of a repository for dev-skills - detects the repository, default branch, hosting, permissions, rulesets, CI, stack, project rules and installed agent plugins, reports missing capabilities, recommends a profile (integration mode, batch size, merge and cleanup policy, research depth, UI checks, optional Ponytail, Taste and Impeccable), asks once, and saves the approved preferences to .dev-skills/config.json with local overrides outside Git. Can show, edit or reset settings without a full interview, and proposes baseline tooling (formatter, linter, types, hooks, CI, project check skill, agent instructions) as issues for solver. Use for "set up dev-skills", "configure this repo", "change my merge settings", "show my config", "make this repo agent-ready", "add hooks/lint/CI". Not for auditing repo health (use repo-audit).
argument-hint: "[show | edit <key>=<value> | reset | tooling]"
---

# Setup

Read first: [references/rules.md](references/rules.md), [references/config.md](references/config.md), [references/specialists.md](references/specialists.md), [references/ask.md](references/ask.md), [references/research.md](references/research.md), [references/issues.md](references/issues.md), [references/tooling.md](references/tooling.md), [references/needs.md](references/needs.md), [references/epics.md](references/epics.md).

**Reads** the repo, `gh`, agent settings. **Writes** `.dev-skills/config.json` and/or the local override after approval. **Creates** issues for tooling changes after approval. **Never** changes rulesets, branch protection, secrets, Git identity or repository settings.

Arguments: `$ARGUMENTS`

## Shortcuts

- `show` → the effective config with sources (`python3 scripts/devskills.py config show`), then stop.
- `edit key=value …` → validate (`config show --set …`), show the diff, ask, write to the shared or local file as the owner chooses.
- `reset` → show what would revert to defaults; ask whether to delete the local override, the shared file, or both (the shared file through a PR).
- `tooling` → skip to step 5.

## 1. Discover (read-only)

| Area | How |
|------|-----|
| Repository | `git rev-parse`, commits exist?, default branch (`gh repo view --json defaultBranchRef` or `git symbolic-ref refs/remotes/origin/HEAD`), remotes, host (GitHub or other), working tree state |
| Access | `gh auth status`, `viewerPermission`, Git identity (report only) |
| Policy | rulesets, branch protection, required checks/reviews, merge queue, allowed merge methods, auto-delete branches, issue types, labels, CODEOWNERS |
| CI | workflows, triggers (`pull_request`, `merge_group`, `push` on base), latest base runs |
| Stack | runtimes and versions, package manager and lockfiles, monorepo layout, scripts, test/lint/type/format tools, hooks |
| Runtime | how the app starts locally (dev scripts, `Dockerfile`, compose files, Procfile), its local URL and health route, deploy hints (platform config files, IaC, deploy workflows) |
| Rules | `AGENTS.md`, `CLAUDE.md`, `CONTRIBUTING.md`, existing `.dev-skills/` |
| Agent | enabled plugins and skills at user and project scope (`~/.claude/settings.json`, `.claude/settings.json`, `.claude/skills/`), host capabilities: shell, browser, web, subagents |

Report missing capabilities plainly ("no `gh` auth: issues, PRs and CI gate unavailable, solver will run local-only").

**Not GitHub**: say which features degrade (no `gh` issues/PRs/checks); backlog goes to `.dev-skills/backlog/` (issues.md §7). Never create a remote or publish code without consent.

**Empty repository** (no commits or no default branch): draft a local issue for Solver and ask for approval for a minimal bootstrap with an initial commit on the default branch with only `README.md`, `.gitignore` and the config, and (if wanted) creating the remote. Everything else goes through issues and solver.

## 2. Recommend a profile

Offer quick, standard or deep via `research_depth`, with token, request and runtime caps for deep. Reuse existing choices. Start from config.md defaults, adjusted by what was found: no CI → `no_ci: pr-only` and a CI-setup issue; required reviews → `merge_approval` can't skip them; squash disabled → the allowed method; existing branch convention → `branch_pattern` matching it; existing labels → `labels` mapping; UI present → `ui_viewports` for the real breakpoints; solo repo vs team. Private repository without CI quota → `no_ci: local-checks`. A repository that publishes something → offer `releases: on-main` and explain that merging a version bump then releases it. A public site → offer to save `published_url`.

Project kind: ask who it is for and save `project_kind` (config.md), pre-filled from the README. Audits use it to leave out what does not fit.

Runtime: reuse verified existing preferences. Only for missing or changed facts ask **one** question, pre-filled from what was found: "The app runs locally with `<dev>` via `<start>` at `<url>` (ready when `<ready>`), and deploys to `<deploy>`. Correct?" Options: confirm, edit, or "not an app" (library or CLI → `runtime: null`). Start the app once to prove `start`, `url` and `ready` work, if the owner agrees; stop it afterwards.

## 3. Optional skills

Use specialists.md for installed capability detection. Recommend a single scoped role only for an observed need. The separate installer handles user scope. Setup never adds plugins, hooks or permissions.

Detect whether Ponytail, Taste, Impeccable or, for web projects, Modern Web Guidance are already installed (user or project scope). If not and they'd fit, offer them once, with the facts verified today from their upstream repositories: publisher, license, latest release or commit, install command, hooks and scripts they add, network use, requirements, overlap with installed plugins. Current candidates (re-verify): Ponytail `/plugin marketplace add DietrichGebert/ponytail` then `/plugin install ponytail@ponytail` (session-wide hooks, simplicity guidance; its marker comments are replaced by issue/PR notes under rules.md). Taste `/plugin marketplace add Leonxlnx/taste-skill` then `/plugin install taste-skill@taste-skill` (Node 22+, Chrome; a Stop-hook finish gate; built for marketing and company sites, so use it for visual exploration and critique, not as a rule for dashboards or tools). Impeccable `/plugin marketplace add pbakaus/impeccable` then `/plugin install impeccable@impeccable` (design review and refinement for apps and dashboards). Enable Taste or Impeccable for a project, not both. Prefer project scope (`.claude/settings.json` `enabledPlugins`) and say a new session is needed. Hosts that can't install plugins → give the manual instructions and continue without. Record the choice in `optional_skills`.

Modern Web Guidance (Google Chrome, Apache-2.0, Node 22+): `/plugin marketplace add GoogleChrome/modern-web-guidance` then `/plugin install modern-web-guidance@googlechrome`. Tell the owner that its commands download the latest version and send anonymous usage data, including search text, to Google. Recommend `"telemetry": false` in `~/.mwgrc` before the first use. Save the choice as `optional_skills.modern_web`.

## 4. Approve and save

Show the full proposed config and the diff against the current effective one (`config diff`). Ask in one batch: the profile, any advanced overrides, shared vs local. Then write:

- shared → `.dev-skills/config.json`, validated (`config validate`); hand it to Solver for a small PR on a `chore/<issue>-dev-skills-config` branch linked to a setup issue (recommended), or leave it uncommitted for review;
- local → `<git-common-dir>/dev-skills/config.local.json`.

Also offer (recommended) one routing line in the repo's agent instructions, in the same PR: "Route requested code changes through `/dev-skills:plan`, or `/dev-skills:solver` when an issue exists, before editing code." Without it, a plain "add X" request is often implemented directly instead of planned.

Re-running setup with nothing new changes nothing.

## 5. Baseline tooling (as issues)

Answer every need with `gates.py scan` and `check` (needs.md) and show the one table: all, base only, or pick. Save refusals in `declined_needs`. Turn approved rows into one tooling epic per [references/tooling.md](references/tooling.md) (`type:chore`, `area:dx`/`area:ci`) for solver. Don't install or commit project tooling directly. Machine scanners used by `security-audit` are different: offer the missing ones once with version, publisher and command, and install them after a yes.

## Report

Detected capabilities and gaps, saved config (path and diff), optional skills decided, issues created, and next: `/dev-skills:repo-audit` for a health check, an audit, or `/dev-skills:plan`.
