# Behaviour-preserving changes (`type:refactor`)

A refactor changes how code is written, never what it does. Anything visible outside the code (API routes or fields, CLI flags, env vars, config keys, database names, persisted formats, public exports) is a behaviour change: it needs an approved migration path in the issue.

## Before

- Baseline checks (checks.md). Coverage on the code you'll touch. Thin coverage or fragile code → first add characterization tests that pin today's behaviour (bugs included), as their own `test` change and PR.
- Moving many files → the issue must show the target tree; otherwise ask.

## Change

- **Moves and renames**: the language's rename tooling where available; then every reference: imports, re-exports, tests, fixtures, mocks, configs, scripts, CI, docs, string-based lookups (routes, DI keys, reflection, dynamic imports). Search the old name afterwards: zero hits outside history. Case-only renames on case-insensitive file systems in two steps (`a` → `a.tmp` → `A`).
- **Duplication**: merge only the same concept; the shared version gets an obvious owner. No generic helper to save three lines.
- **Dead code**: delete only after checking dynamic loading, reflection, framework conventions (routes, pages, migrations, plugins), public exports, build steps, external scripts and runtime registrations.
- **Hardcoded values**: a named constant next to the owning domain, unit in the name (`TIMEOUT_MS`); environment-dependent values into the repo's config mechanism.
- **Hand-rolled code**: replace with exactly the library or standard API the issue decided; delete the old code completely.
- **Patterns**: introduce the decided pattern where the finding points; remove indirection that adds nothing.
- Keep guards, validation and error handling when moving or merging code.

## Prove nothing changed

Same test results as the baseline plus the new tests; read the diff as a reviewer for accidental behaviour changes, leftovers and formatting noise. When the change established a convention, write it into the repo's agent/contributor instructions in the same PR.
