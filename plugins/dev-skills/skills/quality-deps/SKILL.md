---
name: quality-deps
description: Review and improve a project's dependencies - unused, misplaced (dev vs runtime), duplicated, deprecated, vulnerable or outdated packages - and find hand-rolled code that a well-maintained library should replace, adding new libraries only when they pass explicit maintenance, adoption, license, size and compatibility checks with sources. Use for "check the dependencies", "is there a library for this", "can we use a library instead", "npm audit", "remove unused packages", "upgrade deps", or when choosing between libraries.
---

# Dependencies and library choices

The owner allows new libraries when they are well maintained and widely used. This skill decides that with evidence, not taste.

## Ask, don't guess

Ask (multiple-choice question tool if available, otherwise a short numbered list; recommendation first, one line of evidence, consequence of each option) before:
- adding a framework-level library (state management, ORM, UI kit, router, test runner, build tool) or replacing one already in use;
- any major-version upgrade with breaking changes that touch this code;
- a copyleft or unusual license (GPL, AGPL, SSPL, BUSL, no license);
- removing a dependency whose use you couldn't prove or disprove.

Small leaf utilities that pass every check in step 3 can be added without asking.

## 1. Inventory

- Manifests and lockfiles; package manager from the lockfile. Monorepo: each package.
- Unused / missing: `knip` (JS/TS), `depcheck`; `deptry` (Python); `cargo machete`; `go mod tidy -diff` (Go ≥ 1.23). Confirm each by searching imports, config files, scripts and CLI usage before calling it unused.
- Misplaced: runtime imports from devDependencies, build-only tools in dependencies, `@types/*` in dependencies.
- Duplicates: two libraries for the same job (`moment` + `dayjs`, `axios` + `ky`, two validators, two test runners); several major versions in the lockfile (`npm ls <pkg>`, `pnpm why`).
- Vulnerable: `npm audit` / `pnpm audit` / `yarn npm audit`, `pip-audit`, `cargo audit`, `govulncheck`, or `osv-scanner` on the lockfile. For each, check whether the vulnerable code path is reachable here.
- Outdated and deprecated: `npm outdated`, `pnpm outdated`, `uv pip list --outdated`, the registry's deprecation notice.

## 2. Find reinvented code

Look for hand-rolled code that a maintained library does better (dates and time zones, retries, validation, parsing, sanitizing, money math, concurrency limits, caching, CLI parsing). Prefer, in order: standard library → already installed dependency → new package. A few clear lines are not worth a dependency.

## 3. Evaluate any new library

Collect evidence and show it as a table, with sources:

| Check | Pass when |
|-------|-----------|
| Maintenance | release in the last 12 months, recent commits, issues get answers |
| Adoption | high weekly downloads / dependents for its niche; used by known projects |
| Health | no unpatched critical advisories (`osv.dev`, GitHub advisories); few unanswered critical bugs |
| License | compatible with the project's license |
| Fit | supports the project's runtime, module system, framework version; ships types |
| Cost | bundle size for frontend code (`bundlephobia`, `pkg-size.dev`); install footprint and postinstall scripts |
| Overlap | doesn't duplicate something already installed |

Use registry data (`npm view <pkg> time.modified versions --json`, PyPI JSON API, crates.io) and the repository page; never invent numbers. Compare at least two candidates when the choice isn't obvious.

## 4. Apply

- Install with the project's package manager so the lockfile updates correctly; respect the version pinning style in use.
- Replace the hand-rolled code completely, delete the old code, update tests.
- Upgrades: read the changelog and migration guide between the versions, upgrade one major at a time, run `repo-check`.
- Remove unused dependencies one group at a time and re-run the checks.
- Ship with `git-ship` (`build/…` for dependency changes, `refactor/…` when replacing code with a library). The PR body carries the evaluation table.

## Report

Removed, moved, added (with the evaluation), upgraded, vulnerabilities fixed, vulnerabilities left with the reason (no fix available, not reachable, needs a major upgrade), decisions for the owner.
