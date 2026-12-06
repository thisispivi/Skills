---
name: repo-setup
description: Set up any repository for agents and for self-enforcing rules - researches and verifies Claude Code plugins from their real marketplace metadata, writes a project check skill and only the custom skills the codebase needs, writes or fixes agent instructions, and researches the most adopted formatter, linter, type checking, boundary rules, commit message checks, pre-commit and pre-push hooks and CI for the detected stack, reusing what's already there; asks, installs, and proves the hooks fire. Use for "set up Claude Code for this repo", "configure plugins and skills", "make this repo agent-ready", "add pre-commit hooks", "enforce the guidelines", "set up lint/CI".
---

# Repository setup

The repo's code, manifests and existing instructions are the source of truth. Never invent paths, commands or identifiers.

Read first: [references/rules.md](references/rules.md), [references/research.md](references/research.md), [references/ask.md](references/ask.md).

## Hard rules

- Keep existing settings and permissions; never broaden permissions to make a plugin work. Never modify `.claude/settings.local.json`.
- Never install a plugin whose marketplace and plugin name you didn't verify from its `.claude-plugin/marketplace.json`.
- Never delete untracked or ignored local files.
- Never weaken an existing rule to get green.
- LF line endings and UTF-8 in every file you write.

## Ask when

- existing instructions conflict and precedence doesn't settle it;
- a plugin needs a binary, language server, credentials or broader permissions;
- a new tool would duplicate one already configured (two linters, two hook managers);
- a stricter rule produces many existing violations: fix them now, or enable as a warning with a follow-up issue;
- commit message enforcement or any rule that changes how the owner works;
- a CI change needs secrets, paid runners or repository settings (required checks).

Present the whole plan (plugins, skills, tools, hooks, CI) once, as grouped choices, before installing anything.

## 1. Baseline

1. Read `CLAUDE.md`, `AGENTS.md`, `README.md`, contributing docs, parent-directory instructions.
2. `git status`, branch, remotes, untracked and ignored files (sensitive names only as counts).
3. Checks in baseline mode (`ship`).
4. Current agent setup: `~/.claude/settings.json`, `~/.claude/skills/`, `.claude/settings.json`, `.claude/skills/`, `.claude/agents/`, `.mcp.json`: enabled plugins and scope, skills, MCP servers, hooks; duplicates and plugins irrelevant to this stack.
5. Current guardrails: formatter, linter and type configs, hook managers, CI workflows. For each written rule in the guidelines: enforced by a tool / could be / judgement only.

## 2. Research

- **Plugins**: the official marketplace (`anthropics/claude-plugins-official`), reputable maintainers, the owner's marketplace (`thisispivi/Skills`: `dev-skills`), and the owner's usual plugins (`humanizer`, `ponytail`) unless enabled globally. For each: repo, exact marketplace and plugin `name` from `marketplace.json`, maintenance, license, context cost, required binaries and permissions, overlap. Skip what duplicates, doesn't fit or can't be verified.
- **Guardrail tools** for the stack, per the research loop (reuse first): formatter, linter, strict type checking, import/architecture boundary rules, hook manager, commit message linter, CI setup.

## 3. Agent configuration

Merge into `.claude/settings.json` without replacing it, validate it with a JSON parser:

```json
{
  "extraKnownMarketplaces": {
    "<marketplace-name>": { "source": { "source": "github", "repo": "<owner>/<repo>" } }
  },
  "enabledPlugins": { "<plugin-name>@<marketplace-name>": true }
}
```

Project plugin changes apply in a new session; say so.

**Project skills** in `.claude/skills/<name>/SKILL.md` (`name` + a `description` saying what and exactly when):
- `check` (always): the definition of done from step 1, in order; code vs environment failures; platform quirks actually observed; checks that must never run (deploys, shared-database migrations).
- Others only with evidence of a recurring, rule-heavy workflow in this repo (adding an endpoint, a migration, a setting, an integration…): verified entry files, steps, tests, hard rules, when to stop and ask.

Every path, symbol, command and config key must exist. Don't copy `CLAUDE.md` into skills; point to it.

**Agent instructions**: one source of truth with the repo's conventions and commands, per [references/writing.md](references/writing.md). Fix claims that don't match the code.

## 4. Guardrails

- **pre-commit** (seconds): format and lint staged files only; quick checks (secrets scanner if one is installed, merge markers, large files).
- **commit-msg**: Conventional Commits, if the owner agreed.
- **pre-push** (under ~2 minutes): full lint, type check, unit tests.
- Hooks install themselves after a normal install (the manager's install step wired into the project's setup, or one documented command). No undocumented manual steps.
- **CI**: the pre-push checks plus build and slower suites; least-privilege `permissions`; third-party actions pinned by SHA; dependency caching; `concurrency` to cancel superseded runs; no secrets to fork PRs. Required checks on `main` only with the owner's OK.
- **Prove the hooks fire**: run them through git or the manager, and make one throwaway commit with a deliberate lint error on a scratch branch, then delete it.

## 5. Verify and ship

Checks in verify mode against the baseline; validate every JSON/YAML file and skill frontmatter; every referenced path and command exists; no secrets or local files in the diff. Then ask: ship through `ship` (`chore/…`, `ci/…`), or leave uncommitted for review.

## Report

Baseline vs final checks; plugins enabled (id, source, why, new session needed) and skipped (why); skills created; rules now enforced and by what; hooks with measured durations; CI jobs; rules still judgement-only; decisions for the owner. Suggest `code-audit` next if the code itself wasn't reviewed.
