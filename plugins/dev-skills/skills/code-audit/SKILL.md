---
name: code-audit
description: Read-only code audit for any language or framework - detects the stack and what the repo already uses, researches current best practices and the most adopted conventions online, then checks the focus areas you pick from 16 (folder organization, module boundaries, architecture, file responsibility, file and identifier naming, domain vocabulary, external names, design patterns, duplication, dead code, hardcoded values, hand-rolled code a library covers, dependencies, error handling and validation, guidelines, types, tests and docs). Ranked, sourced report; asks what to act on and opens issues for code-refactor or solve-issues. Changes no code. Use for "audit the code", "is the structure/naming good", "should we use a design pattern", "find duplicates or dead code", "what should we refactor".
---

# Code audit (read-only)

Changes no code. Findings become issues; `code-refactor` and `solve-issues` apply them.

Read first: [references/rules.md](references/rules.md), [references/research.md](references/research.md), [references/ask.md](references/ask.md).

## 1. Pick the focus

If the request names a focus ("naming", "structure and patterns", "dead code"), use it. Otherwise ask, in two steps:

**Preset** (single choice):
1. **Structure and naming**: the Structure and Naming groups.
2. **Cleanup**: duplication, dead code, hardcoded values, hand-rolled code.
3. **Full audit**: all 16 areas.
4. **Custom**: pick areas.

**Custom** (multi-select, one question per group):

| Group | Areas |
|-------|-------|
| Structure | S1 folder organization · S2 module boundaries and dependency direction · S3 architecture fit for the stack · S4 file size and responsibility |
| Naming | N1 file and folder names · N2 code identifiers · N3 meaning and domain vocabulary · N4 names visible outside the code |
| Design and health | D1 design patterns · D2 duplicated logic · D3 dead code · D4 hardcoded values |
| Ecosystem and quality | E1 hand-rolled code a library covers · E2 dependencies · E3 error handling, logging, validation at boundaries · E4 guidelines, type safety, tests, docs accuracy |

Also ask the scope when unclear: whole repo, one package, one folder.

## 2. Understand the repo

Step 1 of the research loop: stack, installed libraries, written and unwritten conventions, commands. Map the structure: entry points, layers or features, where domain logic, I/O, config, types and tests live, and which way dependencies point.

Run the repo's checks in baseline mode (the `ship` skill's checks section, or at least its lint, type check and tests) so tool findings are real.

## 3. Research each chosen area

Step 2 of the research loop, per area. Examples of what to search for this stack and version:
- the framework's recommended project structure and the most common one in real projects;
- the language's official naming conventions and the framework's file naming rules;
- the patterns the framework expects (and the ones it makes unnecessary);
- the most adopted analysis tools for dead code, duplication, dependency graphs and complexity in this ecosystem.

Analysis tools not installed in the repo: ask once, listing them all, before running them. Tool output is a lead; open the code and confirm every finding.

## 4. Check

Go through the chosen areas in [references/checklist.md](references/checklist.md).

For naming and structure, measure the repo's own majority convention first ("34 of 40 files use kebab-case"), compare it with the researched standard, and report both.

Before calling anything dead or unused: check dynamic loading, reflection, framework conventions (routes, pages, migrations, plugins), public exports and scripts run from outside the build.

## 5. Report

In the conversation, or a file the owner names. Per finding:

- `ID` (by area: `N1-003`), severity (high / medium / low), confidence (confirmed / likely)
- location `path:line` (or a list, for naming and structure findings)
- evidence: trimmed code, counts or tool output
- why it matters, in one or two plain sentences
- the decision proposed, with sources (exact convention, pattern, library and version)
- effort (S / M / L) and who applies it: `code-refactor` (behaviour unchanged) or `solve-issues` (behaviour changes)

Order by severity, then by how much other work depends on it. Merge duplicates into one root cause. Then:

- **Sources consulted**: practice → URL → applies here?
- **Repo vs standard**: each disagreement with counts and sources, waiting for a decision.
- **Conventions to adopt**: short rules for where new code goes and how things are named, ready for `AGENTS.md`/`CLAUDE.md`.

## 6. Hand off

Ask: create issues for all findings, for selected ones, or stop at the report. Create them with [references/issues.md](references/issues.md), each carrying its decision. Then offer the next step: `code-refactor` for behaviour-preserving issues, `solve-issues` for the rest.
