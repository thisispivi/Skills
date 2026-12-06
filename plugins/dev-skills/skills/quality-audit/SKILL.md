---
name: quality-audit
description: Read-only code quality audit of a repository - detects the stack and researches current best practices for it online, then checks adherence to the project's coding guidelines, folder organization and module boundaries, duplicated logic, dead code, hardcoded values, hand-rolled code that a standard library or well-maintained package already does, missing or over-engineered design patterns, complexity, error handling and test gaps. Produces a ranked, evidence-backed report and asks which findings to fix. Changes nothing. Use for "audit the code", "is the code well organized", "find duplicates / dead code", "are we following the guidelines", "what should we refactor".
---

# Quality audit (read-only)

This skill changes no files. Fixes happen afterwards with `quality-refactor`.

## Ask, don't guess

Ask (multiple-choice question tool if available, otherwise a short numbered list; recommendation first, one line of evidence, consequence of each option) when:
- the scope is unclear (whole repo, one package, one feature);
- project guidelines contradict each other or contradict current best practice;
- analysis tools that aren't in the project would have to be downloaded (ask once, listing them all);
- code looks unused but could be loaded dynamically, by a framework convention or by an external consumer.

Don't ask what reading the code can answer.

## 1. Understand the repository

1. Stack: languages and versions, frameworks, package manager, build, test runner, linters, formatter, type checker, CI, Docker/deploy. Read the manifests and configs, not just the README.
2. Guidelines, in order of authority: `CLAUDE.md`, `AGENTS.md`, `CONTRIBUTING.md`, `docs/` (architecture, ADRs, style guides), linter/formatter/compiler configs, `.editorconfig`. Write down each concrete rule.
3. Map the structure: entry points, layers or features, where domain logic, I/O, config, schemas, types and tests live, and the dependency direction between them.
4. Baseline with the `repo-check` skill (or at least lint + type check + tests) so findings from the tools are real.

## 2. Research current best practices

For each major technology at its installed version (framework, language, ORM, test runner, build tool):
- Search the web for the official docs, migration guides and style guides for that version. Prefer official docs, then the maintainers' own writing, then widely cited community guides. Ignore content farms and posts older than the installed major version.
- Note the practices that apply to this code base, each with its source URL and the version it targets.
- Check whether installed versions are behind a major or deprecated, and what that changes.

## 3. Review

Go through every dimension in [references/checklist.md](references/checklist.md). Use tools where they exist in the project or the owner allowed them:

| Need | JS/TS | Python | Others |
|------|-------|--------|--------|
| Dead code, unused exports/deps | `knip` | `vulture`, `deptry` | `go vet`/`staticcheck`, `cargo machete`, `cargo udeps` |
| Duplication | `jscpd` | `jscpd`, `pylint --enable=duplicate-code` | `jscpd` |
| Dependency graph, cycles | `dependency-cruiser`, `madge` | `import-linter`, `pydeps` | `go list -deps` |
| Complexity | ESLint `complexity`, `sonarjs` | `ruff` (C90, PL rules), `radon` | `gocyclo` |

Tool output is a lead, not a finding. Open the code and confirm each one. For dead code check dynamic imports, reflection, framework conventions (routes, pages, migrations, plugins), public package exports and scripts run from outside the build before calling it unused.

## 4. Report

Write the report in the conversation (or to a file the owner names). For each finding:

- `ID` (Q-001…), category, severity (high / medium / low), confidence (confirmed / likely)
- location `path:line`
- evidence: the code or tool output, trimmed
- why it matters, in one or two plain sentences
- proposed change and rough effort (S / M / L)
- risk: `SAFE` (behaviour-preserving, provable) or `RISKY` (behaviour, API, data or security impact, or needs a decision)

Order by severity, then by how much other work depends on it. Merge duplicates into one root-cause finding. Then:

- **Best practices consulted**: practice → source URL → applies here? where.
- **Conventions to adopt**: short rules for where new code goes, that the owner can approve into `CLAUDE.md`/`AGENTS.md`.
- **Decisions for the owner**: each with evidence, options, recommendation and consequences.

## 5. Hand off

Ask what to do next: fix all `SAFE` findings, pick findings, create issues for them (`git-create-issues`), or stop at the report. Fixes go through `quality-refactor`.
