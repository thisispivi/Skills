---
name: code-audit
description: Read-only code health review for any language. Detects the stack, reports every missing or unenforced support tool and library (formatter, linter, types, unused code, slow regexes, tests, hooks and more, so the owner need not remember they exist), and inspects architecture, naming, AI code slop, dead code, duplication, complexity, failure paths, data and migrations, frontend state, operability, tests, performance and API contracts. Use for code audits, "what tools am I missing", cleanup or refactor recommendations. Reports evidence and coverage, then proposes epics and issues for approval. Routes vulnerabilities to security-audit, rendered UI to ux-audit and CI to repo-audit.
argument-hint: "[preset or areas] [path]"
---

# Code audit (read-only)

Read first: [references/rules.md](references/rules.md), [references/config.md](references/config.md), [references/specialists.md](references/specialists.md), [references/audit.md](references/audit.md), [references/research.md](references/research.md), [references/checks.md](references/checks.md), [references/ask.md](references/ask.md), [references/issues.md](references/issues.md). Checklist: [references/checklist.md](references/checklist.md). Tool and library coverage: [references/needs.md](references/needs.md).

**Reads** code, config, the web; runs existing non-mutating checks. **Changes** no code. **Creates** issues only after approval. **Next** `/dev-skills:solver issues <numbers>`.

Arguments: `$ARGUMENTS`

## 1. Focus

A named focus ("naming", "dead code", "performance in src/api") is used directly. Otherwise ask the preset (single choice), then areas for Custom (multi-select per group), and the scope (repo, package, folder).

| Preset | Areas |
|--------|-------|
| Structure and naming | S1–S4, N1–N4 |
| AI code slop | A1 |
| Cleanup | A1, D2, D3, D4, E1, E2 |
| Performance and reliability | R1, R2, E3 |
| Tests and contracts | E4, R3, R4 |
| Tools and libraries | G1, E1, E2 |
| Full | all 26 |
| Custom | pick |

| Group | Areas |
|-------|-------|
| AI code slop | A1 unnecessary or unsupported code |
| Structure | S1 folder organization · S2 module boundaries and dependency direction · S3 architecture fit · S4 file size and responsibility |
| Naming | N1 file and folder names · N2 code identifiers · N3 domain vocabulary · N4 names visible outside the code |
| Design and health | D1 design patterns · D2 duplicated logic · D3 dead code · D4 hardcoded values |
| Ecosystem and quality | E1 hand-rolled code · E2 dependencies · E3 errors, logging, validation at boundaries · E4 guidelines, types, tests, docs |
| Runtime and contracts | R1 performance · R2 reliability · R3 test depth · R4 API contracts |
| Guardrails | G1 tools and libraries every project of this kind needs, present and blocking |
| Complexity | C1 code that is hard to follow |
| Data | B1 schema, transactions, migrations |
| Frontend | F1 state, effects, server-client boundary |
| Operability | O1 logs, health, limits, shutdown |

For "audit everything" use `audit`, which runs every relevant audit and builds the epics once.

## 2. Lifecycle

Follow audit.md. Specifics for this skill:

- Tools first for mechanical problems: run the project's own checks, then approved read-only runs of the missing ones on a scratch copy (unused code, slow regexes, duplicates, complexity) and verify each hit. Then read for what no tool sees.
- Full, G1 or "what am I missing": answer the `code,library,data` needs with `gates.py` (needs.md). Prove a barrier by feeding it one fake error in the scratch copy; installed but not blocking counts as misconfigured.
- Keep a list of folders read, partly read and not read while you work, and report it.

- Map the structure first: entry points, layers or features, where domain logic, I/O, config, types and tests live, which way dependencies point.
- For naming and structure, count the repo's majority convention and compare with the researched standard; report both.
- Before calling anything dead: dynamic loading, reflection, framework conventions (routes, pages, migrations, plugins), public exports, build steps, scripts run from outside.
- Performance claims need a measurement or a clear algorithmic argument; say which.
- File length or complexity thresholds alone are not defects.
- Over-engineering is a finding too: abstractions with one user, wrappers that forward, layers for hypothetical scale.

Finding IDs: `CA-<area>-<slug>` (`CA-D3-unused-date-utils`, `CA-G1-no-regex-lint`). Behaviour-preserving fixes are `type:refactor`; changes to external names, contracts or behaviour get their real type and a migration note.

## 3. Report extras

Besides audit.md's report: **Conventions to adopt** (short rules for where new code goes and how things are named, ready for `AGENTS.md`), and **Repo vs standard** disagreements waiting for a decision.
