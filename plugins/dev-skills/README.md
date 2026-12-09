# dev-skills

Engineering skills for any language or framework. Nothing is hardcoded: each skill reads what the repo already uses and builds on it.

Install:

```
/plugin marketplace add thisispivi/Skills
/plugin install dev-skills@thisispivi
```

Claude chat (claude.ai, desktop, Cowork): Customize → Plugins → Add → Add marketplace → `thisispivi/Skills`, then install `dev-skills`.

Codex: `$skill-installer install https://github.com/thisispivi/Skills/tree/main/plugins/dev-skills/skills/<skill>` for each skill.

ChatGPT and Codex, by hand: copy the folders in `skills/` to `~/.agents/skills/` (or `.agents/skills/` in a repository), or point `~/.agents/plugins/marketplace.json` at this folder (`plugin.json` is the portable manifest).

## Two kinds of skill

**Research skills** detect the stack, search the web for current best practices and the most adopted options, and change no code. They end with a sourced report, ask what to act on, and open issues that carry the decision.

**Execute skills** don't search. They apply what an issue or report decided, using the repo's own tools, and deliver through `ship`. When a decision is missing they ask instead of choosing.

| Skill | Kind | Use it for |
|-------|------|------------|
| `code-audit` | Research | Structure, naming, design patterns, duplication, dead code, hardcoded values, hand-rolled code, dependencies, validation, guidelines, tests, docs. Pick from 16 focus areas |
| `security-audit` | Research | Threat model, manual review, scanners chosen for the stack, validated findings with CWE and CVSS, report |
| `ux-audit` | Research | Every route in a real browser: UX, motion system, accessibility, interaction performance |
| `feature-ideas` | Research | New features, ranked by value and effort, backed by similar projects and user demand |
| `repo-setup` | Research, then apply | Agent plugins and project skills, formatter, linter, hooks, CI |
| `code-refactor` | Execute | Behaviour-preserving changes: moves, renames, patterns, duplication, dead code, hardcoded values |
| `solve-issues` | Execute | Turn a list into issues, then fix them one by one: bugs, features, validation, dependencies, docs, UX, security |
| `solve-prs` | Execute | Review, fix and merge (or close) open PRs, bots included |
| `ship` | Execute | Run the repo's checks, then branch `kind/short-text` → Conventional Commit (you as only author) → PR → green CI → merge → only `main` left |

Every skill asks before decisions that are yours: behaviour changes, deleting unclear code, new or replaced libraries, conventions that contradict the repo, merging someone else's code.

## Typical runs

- "Is the folder structure and naming good?" → `code-audit` (preset *Structure and naming*) → `code-refactor` → `ship`.
- "Security audit" → `security-audit` → `solve-issues`.
- "Polish the UI" → `ux-audit` → `solve-issues`.
- "What should I build next?" → `feature-ideas` → `solve-issues`.
- "Fix the open issues" / "merge the PRs" → `solve-issues` / `solve-prs`.

## Code audit focus areas

| Group | Areas |
|-------|-------|
| Structure | folder organization · module boundaries · architecture fit · file responsibility |
| Naming | file and folder names · code identifiers · domain vocabulary · names visible outside the code |
| Design and health | design patterns · duplication · dead code · hardcoded values |
| Ecosystem and quality | hand-rolled code · dependencies · errors, logging, validation · guidelines, types, tests, docs |

Presets: *Structure and naming*, *Cleanup*, *Full audit*, *Custom*. Or name the focus: `/dev-skills:code-audit naming`.

## Layout

`shared/` holds the rules every skill follows (research loop, asking, authorship, issue format, writing). `tools/sync.py` copies them into each skill's `references/`; edit the originals.
