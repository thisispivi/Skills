---
name: repo-check
description: Find the repository's real definition of done (from CI, package scripts, Makefile, contributing docs) and run it in the right order - install, format, lint, type check, tests, build, audit - recording exit codes and test counts, and comparing against a baseline taken before changes. Use before starting work ("baseline"), before committing or merging ("verify"), when asked "does it pass", "run the checks", or when another skill asks for the checks.
---

# Check: run the definition of done

Two modes: **baseline** (before changing anything: record, don't fix) and **verify** (after changes: compare with the baseline, fix what you broke).

## Ask, don't guess

Ask (multiple-choice question tool if available, otherwise a short numbered list; recommendation first, one line of evidence, consequence of each option) when:
- a check needs credentials, a paid or external service, or a non-local database;
- a command could migrate, seed, deploy, publish or delete anything outside a disposable local environment;
- CI and the docs disagree on what "done" means and the difference matters;
- a required tool or runtime is missing and installing it would change the machine.

## 1. Find the definition of done

Read, in this order of authority: CI workflows (`.github/workflows/*`, other CI configs) → `CLAUDE.md`/`AGENTS.md`/`CONTRIBUTING.md` → package manifests and task runners (`package.json` scripts, `Makefile`, `justfile`, `pyproject.toml`, `tox.ini`, `noxfile.py`, `Cargo.toml`, `go.mod`) → git hooks (`.husky/`, `lefthook.yml`, `.pre-commit-config.yaml`).

Use the commands they prescribe, with the package manager the lockfile implies (`pnpm-lock.yaml` → pnpm, `yarn.lock` → yarn, `package-lock.json` → npm, `uv.lock` → uv, `poetry.lock` → poetry). Never invent a replacement.

## 2. Run in dependency order

1. Install without changing the lockfile: `npm ci`, `pnpm install --frozen-lockfile`, `yarn install --immutable`, `uv sync --frozen`, `poetry install --sync`… Skip if dependencies are already installed and the lockfile is unchanged.
2. Format check (check mode, not write).
3. Lint.
4. Type check.
5. Unit tests, then integration tests (only against local/disposable services).
6. Build.
7. End-to-end tests if they run locally without external accounts.
8. Dependency audit (`npm audit --omit=dev`, `pnpm audit`, `pip-audit`, `cargo audit`, `govulncheck ./...`), informational.

Long commands go to the background. Record for each: exact command, exit code, duration, test counts (passed/failed/skipped), new warnings.

## 3. Classify failures

- **Code failure**: a test, lint or type error that points at source code. In verify mode: yours → fix it; pre-existing (same in baseline) → report, don't hide.
- **Environment failure**: missing service, port in use, network, missing binary, OS-specific behaviour (Windows: CRLF, path separators, shell syntax in scripts, case-insensitive file system). Report what's missing and the exact command that would provide it.
- **Not run**: say why. A skipped required check means "not verified", never "passed".

Never make a check pass by skipping tests, adding ignores or disables, loosening compiler settings or editing CI.

## 4. Output

```text
| Check | Command | Baseline | Now | Status |
|-------|---------|----------|-----|--------|
| Lint  | pnpm lint | 0 errors | 0 errors | pass |
| Tests | pnpm test | 212 passed, 3 skipped | 215 passed, 3 skipped | pass (+3 new) |
```

Then: regressions (must be zero before shipping), pre-existing failures, checks not run and why.
