# Quality checklist

Check each item against the actual code. Skip items that don't apply to the stack and say so in the report.

## Guidelines

- Every concrete rule from `CLAUDE.md`, `AGENTS.md`, `CONTRIBUTING.md`, docs and configs: followed everywhere? List violations with locations.
- Informal rules that a tool could enforce (lint rule, import restriction, type setting, test, hook, CI step) → note for `quality-guardrails`.
- Guidelines that contradict each other or are stale (mention files, commands or libraries that no longer exist).

## Organization and boundaries

- "I'm adding feature X: where do its files go?" Is the answer obvious from the tree?
- Features or layers mixed in one module; infrastructure (HTTP, DB, file system, SDK calls) inside domain logic.
- Dependency direction: domain must not import from UI/transport; no circular imports.
- `utils`/`helpers`/`common`/`shared` that became dumping grounds of unrelated code.
- Barrel files (`index.ts`) that hide cycles or slow builds.
- Inconsistent naming of files, folders, functions, types, tests.
- Root-level clutter, old or parallel directories doing the same job.

## Duplication (same concept, not same shape)

- Business rules, authorization checks, calculations repeated in several places.
- The same data contract defined several times: interface + schema + validator + fixture.
- Repeated constants, query logic, API call handling, error mapping, formatting/parsing, test setup.
- Copy-pasted components or functions with small drift between copies (the drift is often a bug).
- Don't merge code that only looks similar but represents different concepts.

## Dead code

- Unused files, exports, imports, functions, components, types, schemas, constants, dependencies.
- Unreachable branches, obsolete feature flags, compatibility code for versions no longer supported.
- Commented-out code, debug logging, TODOs for work already done, stale scripts and configs.

## Hardcoding

- Magic numbers and strings in logic (timeouts, limits, status codes, roles, URLs, paths, prices, retries).
- Configuration that varies by environment written in code instead of validated config.
- Literals repeated in several files that should be one named constant or enum.
- Credentials, tokens, hostnames, IDs in source (→ security, never print the value).
- Text shown to users scattered in code when the project has an i18n or copy system.

## Reinvented wheels

Hand-rolled code where something maintained already exists. Check in this order: the language's standard library or platform API → a dependency already installed → a well-maintained package (see `quality-deps` for the criteria).

Typical cases: date/time arithmetic and time zones, deep clone/equality, retries and backoff, debounce/throttle, URL and query building, CSV/YAML/INI parsing, validation, UUIDs, slugify, money/decimal math, path joining, concurrency limits, caching, HTML sanitizing, crypto, CLI argument parsing, logging.

Don't flag a few clear lines that a dependency would replace.

## Design patterns

Recommend a pattern only for a problem visible in the code:
- a growing `switch`/`if` chain on a type → strategy or a lookup map;
- third-party SDK calls spread everywhere → one adapter module;
- object construction with many optional parts → builder or plain options object;
- the same cross-cutting step around many handlers → middleware/decorator;
- scattered state transitions → explicit state machine;
- data access mixed into handlers in many places → a data-access module (not a generic repository layer for trivial CRUD).

Also flag over-engineering to remove: interfaces with one implementation and no reason, factories for plain objects, wrapper classes that only forward, generic types nobody needs, DI frameworks in small apps, event buses for direct calls.

## Readability and complexity

- Long functions with several responsibilities, deep nesting, boolean-flag parameters, unclear names.
- `any`, `as` casts, non-null assertions, `# type: ignore`, `@ts-ignore`, lint disables without a reason.
- Comments that narrate code instead of explaining why.
- Inconsistent return shapes and error conventions.

## Correctness smells

- Missing `await`, floating promises, swallowed errors, `catch` that logs and continues where data can be lost.
- Race conditions, shared mutable state, stale caches, resource and listener leaks.
- Time zone and date handling, floating-point money, off-by-one in pagination.
- External data used without runtime validation (→ `quality-validation`).

## Tests

- Risky code (money, auth, permissions, parsing, data migrations) without tests.
- Skipped tests, `.only`, tests without assertions, flaky sleeps, tests coupled to implementation details.

## Tooling

- Formatter, linter, type checker, tests: present, configured strictly, run in hooks and CI? (→ `quality-guardrails`)
- Committed generated files, build output, local files; `.gitignore` gaps.
