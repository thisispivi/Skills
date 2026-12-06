# dev-skills

Engineering workflow skills for Claude Code (and any tool that reads the Agent Skills format). Each skill asks before decisions that are yours to make: behaviour changes, deleting unclear code, new frameworks, merging someone else's code.

Install:

```
/plugin marketplace add thisispivi/Skills
/plugin install dev-skills@thisispivi
```

ChatGPT and Codex: copy the folders in `skills/` to `~/.agents/skills/` (or `.agents/skills/` in a repository), or point `~/.agents/plugins/marketplace.json` at this folder (`plugin.json` is the portable manifest).

## Skills

| Category | Skill | Use it for |
|----------|-------|------------|
| Git | `git-ship` | Branch `kind/short-text` → Conventional Commit (you as only author) → PR → green CI → merge → only `main` left |
| Git | `git-create-issues` | One issue per thing, no duplicates, then implement them |
| Git | `git-solve-issues` | Work open issues one by one, each in its own PR |
| Git | `git-solve-prs` | Review, fix and merge (or close) open PRs, bots included |
| Quality | `quality-audit` | Read-only: guidelines, organization, duplication, dead code, hardcoding, reinvented code, patterns, best practices researched online |
| Quality | `quality-refactor` | Apply the audit, preserve behaviour, write down conventions |
| Quality | `quality-validation` | Zod (or pydantic) at trust boundaries, env config, no unsafe casts |
| Quality | `quality-deps` | Unused/vulnerable/duplicate deps; pick new libraries with evidence |
| Quality | `quality-guardrails` | Lint, types, boundaries, pre-commit/pre-push hooks, CI |
| Security | `security-audit` | Read-only threat model, manual review, scanners, validated findings, report |
| Docs | `docs-review` | Docs checked against code, rewritten for fast reading |
| UX | `ux-overhaul` | Whole-app UX, motion system, accessibility, performance, issue by issue |
| Repo | `repo-check` | Run the definition of done, baseline vs after |
| Repo | `repo-claude-setup` | Claude Code plugins, project skills and cleanup for a repository |

Skills call each other: everything that commits goes through `git-ship`, everything that verifies goes through `repo-check`. Install the whole plugin, not single skills.

## Typical runs

- "Audit the code and fix it" → `quality-audit` → `quality-refactor` → `git-ship`.
- "Create an issue for each thing and solve them" → `git-create-issues` → `git-solve-issues`.
- "Security audit" → `security-audit`, then fixes with `quality-refactor`.
