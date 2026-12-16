# Baseline tooling and agent setup

Proposed as issues; `solver` implements them. Reuse what's there; never add a second tool for a job one already does; never weaken an existing rule.

## Inventory

For each written rule in the project's guidelines: enforced by a tool / could be / judgement only. For each guardrail below: present, missing, misconfigured.

## Candidates (research the stack's current standard; examples, not defaults)

| Concern | What to check |
|---------|---------------|
| Formatter + linter | one per language (e.g. Biome or ESLint+Prettier for JS/TS, Ruff for Python) |
| Types | strict mode for new code (`strict` in tsconfig, mypy/Pyright for typed Python) |
| Dead code and deps | Knip, Vulture or the ecosystem equivalent, as a CI check if noise is low |
| Boundaries | import/architecture rules only when the code already has clear layers |
| Hooks | one hook manager (Husky+lint-staged, Lefthook, pre-commit or native) |
| Commit messages | Conventional Commits check, only if the owner wants it enforced |
| CI | the pre-push checks plus build and slower suites (CI rules below) |
| Dependency updates | Dependabot or Renovate, grouped, with security alerts enabled where the plan allows |
| Agent | project `check` skill, accurate agent instructions, relevant plugins |

## Hooks

- pre-commit (seconds): format and lint staged files; merge markers, large files, secret scanner if installed.
- commit-msg: only if agreed.
- pre-push (under ~2 minutes): full lint, type check, unit tests.
- Installed by the normal install step or one documented command.
- Proven: run them through git on a scratch branch with a deliberate lint error, then delete the scratch branch.

## CI rules

`pull_request` (and `merge_group` if a merge queue is or will be used) plus `push` to the base; least-privilege `permissions`; third-party actions pinned to full commit SHAs; frozen installs; correct cache keys; `concurrency` cancelling superseded runs; timeouts; no secrets to fork PRs and no `pull_request_target` checkout of PR heads; job names stable so they can be required checks. Required checks, rulesets and merge queues are repository settings: propose them in the issue for the owner to apply, with the exact steps; don't change them.

## Agent setup

- `.claude/settings.json`: merge `extraKnownMarketplaces`/`enabledPlugins`; never broaden permissions; never touch `settings.local.json`. Only plugins whose marketplace and plugin names were verified from their `marketplace.json`.
- Project `check` skill (`.claude/skills/check/SKILL.md`): the definition of done (checks.md), in order, with platform quirks actually observed and checks that must never run.
- Other project skills only with evidence of a recurring, rule-heavy workflow; every path and command must exist.
- Agent instructions: one source of truth (`AGENTS.md`, with `CLAUDE.md` containing `@AGENTS.md` plus Claude-specific notes, unless the repo chose otherwise). Fix claims that don't match the code (writing.md).
