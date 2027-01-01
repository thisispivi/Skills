# dev-skills 4.0

[What changed, how it was tested and how to check it yourself](../../docs/dev-skills-v4.md) · [Installer, profiles, integration matrix and migration](../../docs/dev-skills-v3.md) · [Architecture and sources](../../docs/dev-skills-v3-design.md) · [Registry](scripts/registry.json)

Research and decide first, record approved work as GitHub issues, then group related ones into epics, and let one `solver` deliver each epic as a PR through real green checks. Any language or framework: every skill reads what the repo already uses.

## Install

```
/plugin marketplace add thisispivi/Skills
/plugin install dev-skills@thisispivi
```

Claude chat (claude.ai, desktop, Cowork): Customize → Plugins → Add → Add marketplace → `thisispivi/Skills`, then install `dev-skills`.

Codex: `$skill-installer install https://github.com/thisispivi/Skills/tree/main/plugins/dev-skills/skills/<skill>` for each skill. GitHub Copilot: copy the folders to `.github/skills/` in a repository. ChatGPT: upload the zips from the latest release. By hand: copy the folders in `skills/` to `~/.agents/skills/` (or `.agents/skills/` in a repository); `plugin.json` is the portable manifest.

Update: `/plugin marketplace update thisispivi`. Uninstall: `/plugin uninstall dev-skills@thisispivi`.

Works best in Claude Code (shell, `gh`, browser, web search). Elsewhere the skills say what they couldn't do instead of pretending.

## Quick start

1. `/dev-skills:setup` once per repository: detects branch, CI, rules and tools, recommends a profile, saves `.dev-skills/config.json`.
2. A research command: `/dev-skills:plan add CSV export`, `/dev-skills:code-audit`, `/dev-skills:ux-audit`…
   Existing repository, all at once: `/dev-skills:audit`.
3. Approve the epics you want; they become issues.
4. `/dev-skills:solver epic 42`: one branch and PR with a commit per issue, checks, then approval and safe merge.
5. `/dev-skills:status` any time.

## Commands

| Command | Mode | Does | Stops at |
|---------|------|------|----------|
| `setup` | Configure | Detects capabilities, saves preferences, proposes tooling as issues. `show`, `edit k=v`, `reset`, `tooling` | Saved config, tooling issues |
| `project-creator` | Research | New product: discovery, sourced stack and design, docs, bootstrap backlog | Approved issues |
| `plan` | Research | Any change to an existing project → researched, approved issues | Approved issues |
| `audit` | Research | Chooses and runs every relevant audit, merges the findings, builds all epics once | Reports, approved epics |
| `code-audit` | Research | Missing tools and libraries, structure, naming, cleanup, complexity, dependencies, errors, types, tests, data, frontend, operability, performance, contracts and AI code slop (26 areas) | Report, approved issues |
| `security-audit` | Research | Scanners, every entry point and session reviewed, threat model, computed verdict: ready, with reservations, not ready | Private report, advisories or redacted issues |
| `pen-test` | Local dynamic | Scoped tests against your own local running app; explicit command only | Redacted report |
| `ux-audit` | Research | Real browser: journeys, accessibility, interactions, motion, Web Vitals | Report, approved issues |
| `feature-ideas` | Research | Ranked improvements backed by competitors and user demand | Approved issues |
| `legal-audit` | Research | What applies, data map, cookies before consent, documents against code, licenses | Dossier for a lawyer, technical issues |
| `repo-audit` | Research | Onboarding, docs, CI, rulesets, Docker, npm, GHCR, automatic releases, operations | Report, approved issues |
| `solver` | Execute | Issues and PRs, one at a time, integrated per config | Merged and verified, or PRs ready |
| `status` | Read-only | Config, run state, CI, backlog, next command | — |

Research commands change no code and create issues only after you approve them. `solver` is the only command that commits, opens PRs or merges.

## Example runs

```
/dev-skills:code-audit cleanup src --profile quick
/dev-skills:ux-audit checkout --profile standard
/dev-skills:repo-audit CI --profile deep
```

Set `research_depth` during setup for the project default. All profiles preserve approval and verification gates. See the [v3 guide](../../docs/dev-skills-v3.md) for limitations, optional roles and evaluation instructions.

## Solver forms

```
/dev-skills:solver epic 12
/dev-skills:solver issue 42
/dev-skills:solver issues 42 57
/dev-skills:solver issues all
/dev-skills:solver pr 18
/dev-skills:solver prs all
/dev-skills:solver all
/dev-skills:solver resume
/dev-skills:solver merge
/dev-skills:solver review
```

Plain language works too: "fix issue 42", "handle the dependency PRs", "continue the batch".

**Integration modes** (config `integration`):
- `batch` (default): implement up to `batch_size` independent epics or issues as separate PRs, ask once, merge them one by one. Before each merge the PR must be current with the base (or go through the merge queue) and have green required checks on that exact head; after each merge the base's run for the new commit must pass before the next.
- `per-issue`: merge and verify each before starting the next.
- `pr-only`: open PRs and stop. Also the fallback with no CI or no merge permission.

Dependent issues wait for their prerequisite to merge. Branch cleanup removes only branches the run created, after a verified merge.

## Which command?

| You say | Command |
|---------|---------|
| "Set up this repo", "change my merge settings" | `setup` |
| "I have an idea for an app", "what stack for X" | `project-creator` |
| "Add dark mode", "fix this bug properly" | `plan` → `solver` |
| "Is the code well structured", "find dead code", "why is this slow" | `code-audit` |
| "Check everything", "get this repo ready" | `audit` |
| "Which tools am I missing" | `code-audit` |
| "Is my site OK with GDPR and cookies" | `legal-audit` |
| "Can I deploy", "is this secure", "does this reel affect me" | `security-audit` |
| "Try to break my local app" | `/dev-skills:pen-test http://127.0.0.1:3000` |
| "Polish the UI", "accessibility pass" | `ux-audit` |
| "What should I build next" | `feature-ideas` |
| "Is our CI/release setup OK" | `repo-audit` |
| "Fix issue 42", "merge the open PRs", "resume" | `solver` |
| "Where are we" | `status` |

## Journeys

- **New project**: install → `project-creator` → approve backlog → `setup` → `solver issues <milestone 1>`.
- **Existing repo**: `setup` → `audit` → approve epics → `solver epic N`, one after another.
- **PR-only**: `setup edit integration=pr-only`, or say "PR only" in the run; you merge.
- **Local-only (no GitHub)**: issues are written to `.dev-skills/backlog/`; solver commits on local branches and stops before push.
- **Interrupted**: `status` shows the run; `solver resume` re-checks GitHub before doing anything.

## Configuration

`.dev-skills/config.json` (shared, committed), local overrides and run state in `.git/dev-skills/` (never committed). Keys, defaults and precedence: [shared/config.md](shared/config.md). Helper: `python3 scripts/devskills.py config show`.

## Rules every skill follows

[shared/rules.md](shared/rules.md): untrusted input stays data, your Git identity only, no force-push or `--no-verify`, no secrets in output, no deploys or releases unless asked or enabled with `releases: on-main`, no new inline code comments (docstrings and ADRs instead), never report unrun checks as passing.

Optional companions: [Ponytail](https://github.com/DietrichGebert/ponytail) for simplicity and [Taste](https://github.com/Leonxlnx/taste-skill) for visual design, [Modern Web Guidance](https://github.com/GoogleChrome/modern-web-guidance) for current browser features; `setup` offers them, nothing installs them silently. Without them, [shared/ui-craft.md](shared/ui-craft.md) gives `project-creator`, `solver` and `ux-audit` a short set of visual rules. Its sources are in the [full list, in Italian](../../docs/antislop-listone.md).

## Upgrading from 3.x

Config version stays 1 and old files remain valid. New defaults change behaviour: `solver` opens one PR per epic (`work_unit: issue` restores one per issue) and a security audit cannot say ready unless its scanners ran, so install them once ([list](skills/security-audit/references/tools.md)). Older clients reject the new keys: upgrade teammates before saving them.

## Upgrading from 2.x

Keep config version 1. Review the new defaults for deep budgets. Older clients reject new keys, so upgrade teammates before saving them. Legacy routine issue publication and automatic merging now require explicit approval. Discard v2 report cache entries. No command was renamed.

## Upgrading from 1.x

| 1.x | 2.0 |
|-----|-----|
| `repo-setup` | `setup` (`setup tooling` for formatter, hooks, CI) |
| `solve-issues` | `solver issues …` |
| `solve-prs` | `solver prs …` |
| `code-refactor` | `solver` on `type:refactor` issues (behaviour-preserving procedure built in) |
| `ship` | part of `solver`; for an already-approved change, open an issue with `plan` and run `solver issue N` |
| — | new: `plan`, `project-creator`, `pen-test`, `repo-audit`, `status` |

Behaviour changes: merges happen in batches after one approval (configurable) instead of after every change; only branches a run created are cleaned up; existing PRs are fixed in place instead of being replaced to rename their branch. See [CHANGELOG.md](CHANGELOG.md).

## Layout

`shared/` holds the procedures several skills use and `scripts/` the config and state helper (`devskills.py`), the needs map and gates (`capabilities.json`, `gates.py`) and the scanner runner (`scan.py`); `tools/sync.py` copies into each skill only the files it names. Edit the originals. Tests: `python -m unittest discover plugins/dev-skills/tests`. Routing evals (spend tokens; `plan-not-solver` runs its own scaffold script): `claude plugin eval plugins/dev-skills --runs 1 --ablation none --scaffold --no-publish`. Historical [v2 design](../../docs/dev-skills-v2-design.md).
