# Checks: the repository's definition of done

Two modes: **baseline** (before changing anything: record, don't fix) and **verify** (after changes: compare, fix what you broke).

## Find the definition of done

In order of authority: CI workflows (required checks first: `gh api repos/{owner}/{repo}/rules/branches/<base>` and branch protection, when the token can read them) → `AGENTS.md`/`CLAUDE.md`/`CONTRIBUTING.md` → manifests and task runners (package scripts, Makefile, justfile, `pyproject.toml`, …) → git hooks. Use the commands they prescribe with the package manager the lockfile implies. When sources contradict each other, report the contradiction and use CI's version; never invent a replacement command.

## Run, in dependency order

In audits use only reviewed, non-mutating commands. If dependencies are missing, ask once before the frozen install below and run it in a scratch clone, never in the owner's worktree. Declined → report the gap. Isolate builds, caches and test writes in disposable scratch space. Never run untrusted project scripts with credentials. Report gaps if isolation is unavailable.

frozen/locked install (never update the lockfile here) → format check (check mode) → lint → type check → unit tests → integration tests (local or disposable services only) → build → end-to-end/visual checks for touched UI → dependency/security audit (informational unless CI requires it) → domain-specific checks.

Run what the risk needs: a docs change doesn't need the e2e suite; a change in shared code does. CI remains the authoritative gate. Long commands in the background; never block past the run's time budget without saving state.

Record per command: command, exit code, duration, revision, test counts, skipped tests and why.

## Classify failures

- **Code failure**: yours → fix. Pre-existing (same in baseline) → report, don't hide, don't fix outside scope.
- **Environment failure** (missing service, port, network, binary, line endings, path separators, case-insensitive file systems): report what's missing and the command that would provide it.
- **Not run**: say why. Skipped is "not verified", never "passed".

```text
| Check | Command | Baseline | Now | Status |
|-------|---------|----------|-----|--------|
| Tests | <cmd>   | 212 passed, 3 skipped | 215 passed, 3 skipped | pass (+3 new) |
```

Regressions must be zero. Pre-existing failures in required checks block integration (delivery.md), but never permission to add new ones.

## Never

Run checks that deploy, publish, migrate or seed shared databases, need real credentials or paid services. Ask instead.
