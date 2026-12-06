# Research: what the repo has, then what the web says

Research skills (`code-audit`, `security-audit`, `ux-audit`, `repo-setup`, `feature-ideas`) run this loop for every area they look at. Execute skills don't search: they apply what was decided.

No language, framework or tool is assumed. Everything below is discovered.

## 1. Read what the repo already offers

- **Stack**: languages and their versions, frameworks, runtime, package manager (from the lockfile), build tool, test runner, formatter, linter, type checker, CI, container and deploy files. Read manifests and configs, not just the README.
- **Installed libraries**: what each one is used for. A library already installed is the first candidate for any new need.
- **Written conventions**, in order of authority: `CLAUDE.md`, `AGENTS.md`, `CONTRIBUTING.md`, `docs/` (architecture, ADRs, style guides), linter/formatter/compiler configs, `.editorconfig`.
- **Unwritten conventions**: what most of the code already does (folder layout, naming, error handling, test style). Count, don't guess: "34 of 40 files use kebab-case".
- **Commands**: the scripts and CI jobs that define "done".

## 2. Search the web for this stack

For each area, at the installed versions:

1. Search for the official docs, style guides and migration guides first, then the maintainers' own writing, then widely cited community guides. Ignore content farms and anything older than the installed major version.
2. Find the **current best practice** and the **most widely adopted option** for this stack (tool, library, pattern or convention).
3. Record, for every source: URL, date, the version it targets.
4. For any tool or library: maintenance (last release, recent commits, answered issues), adoption (downloads, dependents, stars, known users), license, open security advisories, fit with the stack's versions. Take numbers from the registry or the repository page; never invent them.

## 3. Choose

In this order:

1. **What the repo already uses**, if it's still a reasonable choice. Consistency beats a marginally better tool.
2. **The most common, well-maintained option** for this stack.
3. **Something new or less common**, only with evidence of a clear gain, and only after asking.

When the repo's convention and the researched standard disagree, show both (with counts and sources) and ask which to follow. Never rewrite code to a style the repo didn't choose without that answer.

## 4. Write it down

Every recommendation carries: what, why, the source URLs, and whether it matches the repo's current choice. Execute skills will apply it later without searching again, so the decision must be complete: the exact tool, library, version, convention or pattern.
