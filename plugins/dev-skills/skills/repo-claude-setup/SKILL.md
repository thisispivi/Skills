---
name: repo-claude-setup
description: Set up Claude Code for a repository - audit the existing user and project configuration, verify candidate plugins from their real marketplace metadata before enabling them in .claude/settings.json, write a project-specific check skill plus only the custom skills the codebase actually needs, run read-only documentation and code-cleanup audits, apply the safe fixes, and verify against a baseline. Use for "set up Claude Code for this repo", "configure plugins and skills", "create project skills", "make this repo agent-ready".
---

# Claude Code setup for a repository

The repository's code, manifests and existing instructions are the source of truth. Never invent paths, commands or identifiers.

## Hard rules

- Never read or print secrets (`.env`, credentials, tokens in settings files): read only the fields you need and redact.
- Never delete untracked or ignored local files.
- Keep existing settings and permissions. Never broaden permissions to make a plugin work.
- Never install a plugin or skill whose marketplace and plugin name you didn't verify from its `.claude-plugin/marketplace.json`.
- LF line endings and UTF-8 in every file you write.

## Ask, don't guess

Ask (multiple-choice question tool if available, otherwise a short numbered list; recommendation first, one line of evidence, consequence of each option) when:
- existing instructions conflict and precedence doesn't settle it;
- a plugin needs a binary, language server, credentials or broader permissions;
- a cleanup is `RISKY` (behaviour, API, security or data impact, or needs a decision);
- a document to delete holds open questions;
- at the end: ship the changes with `git-ship` (branch `chore/claude-setup`) or leave them uncommitted for review.

## 1. Baseline

1. Confirm the repository, read `CLAUDE.md`, `AGENTS.md`, `README.md`, contributing docs and parent-directory instructions.
2. `git status`, branch, remotes, untracked and ignored files (report sensitive names only as counts). Record what must be preserved.
3. Run the `repo-check` skill in baseline mode. Record commands, exit codes and test counts.

## 2. Current Claude Code setup

Inspect `~/.claude/settings.json`, `~/.claude/skills/`, `.claude/settings.json`, `.claude/settings.local.json` (don't modify it), `.claude/skills/`, `.claude/agents/`, `.mcp.json`. List installed and enabled plugins and their scope, project skills, MCP servers, hooks. Note duplicates and plugins irrelevant to this stack.

## 3. Choose plugins

Candidates: the official marketplace (`anthropics/claude-plugins-official`), reputable maintainers (e.g. `trailofbits/skills`), the owner's own marketplace (`thisispivi/Skills`: `dev-skills`), and the owner's usual plugins (`humanizer`, `ponytail`) unless already enabled globally.

For each: open its repository, read `.claude-plugin/marketplace.json` for the exact marketplace `name` and plugin `name`, check maintenance, license, what it loads into context, required binaries and permissions, overlap with what's enabled. Record the source URLs. Skip anything that duplicates, doesn't fit the stack, or can't be verified.

## 4. Configure

Merge into `.claude/settings.json` without replacing it:

```json
{
  "extraKnownMarketplaces": {
    "<marketplace-name>": { "source": { "source": "github", "repo": "<owner>/<repo>" } }
  },
  "enabledPlugins": { "<plugin-name>@<marketplace-name>": true }
}
```

Validate the JSON with a parser. Tell the owner project plugin changes apply in a new session.

## 5. Project skills

Create `.claude/skills/<name>/SKILL.md` with `name` and a `description` that says what it does and exactly when to use it.

- **`check` (always)**: the definition of done from step 1: commands in order, how to tell code failures from environment failures, platform quirks you actually observed, compare against the baseline, checks that must never run (deploys, migrations on shared databases).
- **Others only with evidence** of a recurring, rule-heavy workflow in this repository: adding an endpoint, a migration, a setting, an integration, changing prompts or evaluation data, updating API contracts. Each lists verified entry files, the steps, the tests to run, hard rules and when to stop and ask.

Every path, symbol, command and config key in a skill must be checked in the repository before writing it. Don't copy `CLAUDE.md` into skills; point to it.

## 6. Two read-only audits

In parallel subagents if available, otherwise one after the other:
- **A, docs vs implementation**: the `docs-review` method, report only.
- **B, code and tooling cleanup**: the `quality-audit` method, each finding labelled `SAFE` or `RISKY` with `path:line`, evidence, risk and the check that validates it.

Reconcile them yourself by reading the source.

## 7. Apply

- Fix verified documentation mismatches (`docs-review` rules).
- Apply `SAFE` code findings only; `RISKY` ones go to the owner.
- `.gitignore`: move only clearly personal, machine-specific entries to `.git/info/exclude`, keeping existing entries there.
- No dependency or lockfile changes, no broad reformatting.

## 8. Verify

`repo-check` in verify mode against the baseline; validate `settings.json` and every skill's frontmatter; check every referenced path and command exists; check links, line endings, no secrets in the diff, no local files touched. Then ask whether to ship (`git-ship`) or leave uncommitted.

## Report

Summary; baseline vs final table (command, baseline, final, status); plugins enabled (marketplace, plugin id, source links, why, new session needed) and skipped (why); skills created and why others weren't; files added/changed/deleted; `RISKY` findings and decisions for the owner with evidence, options, recommendation and consequences; Git state.
