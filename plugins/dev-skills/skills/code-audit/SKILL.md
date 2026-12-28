---
name: code-audit
description: Read-only code health review for any language. Detect the stack and inspect architecture, naming, AI code slop, dead code, duplication, failure paths, tests, performance and API contracts. Use for code audits, cleanup or refactor recommendations. Report evidence and coverage, then propose issues for approval. Route vulnerabilities to security-audit, rendered UI to ux-audit and CI to repo-audit.
argument-hint: "[preset or areas] [path]"
---

# Code audit (read-only)

Read first: [references/rules.md](references/rules.md), [references/config.md](references/config.md), [references/specialists.md](references/specialists.md), [references/audit.md](references/audit.md), [references/research.md](references/research.md), [references/checks.md](references/checks.md), [references/ask.md](references/ask.md), [references/issues.md](references/issues.md). Checklist: [references/checklist.md](references/checklist.md).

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
| Full | all 21 |
| Custom | pick |

| Group | Areas |
|-------|-------|
| AI code slop | A1 unnecessary or unsupported code |
| Structure | S1 folder organization · S2 module boundaries and dependency direction · S3 architecture fit · S4 file size and responsibility |
| Naming | N1 file and folder names · N2 code identifiers · N3 domain vocabulary · N4 names visible outside the code |
| Design and health | D1 design patterns · D2 duplicated logic · D3 dead code · D4 hardcoded values |
| Ecosystem and quality | E1 hand-rolled code · E2 dependencies · E3 errors, logging, validation at boundaries · E4 guidelines, types, tests, docs |
| Runtime and contracts | R1 performance · R2 reliability · R3 test depth · R4 API contracts |

For "audit everything" also suggest `security-audit`, `ux-audit` (if there's a UI) and `repo-audit`; run them one after another only if the owner agrees.

## 2. Lifecycle

Follow audit.md. Specifics for this skill:

- Map the structure first: entry points, layers or features, where domain logic, I/O, config, types and tests live, which way dependencies point.
- For naming and structure, count the repo's majority convention and compare with the researched standard; report both.
- Before calling anything dead: dynamic loading, reflection, framework conventions (routes, pages, migrations, plugins), public exports, build steps, scripts run from outside.
- Performance claims need a measurement or a clear algorithmic argument; say which.
- File length or complexity thresholds alone are not defects.
- Over-engineering is a finding too: abstractions with one user, wrappers that forward, layers for hypothetical scale.

Finding IDs: `CA-<area>-<slug>` (`CA-D3-unused-date-utils`). Behaviour-preserving fixes are `type:refactor`; changes to external names, contracts or behaviour get their real type and a migration note.

## 3. Report extras

Besides audit.md's report: **Conventions to adopt** (short rules for where new code goes and how things are named, ready for `AGENTS.md`), and **Repo vs standard** disagreements waiting for a decision.
