# Code audit checklist

Language- and framework-neutral. For each area, compare against the repo's own majority convention and the researched standard for its stack. Skip what doesn't apply and say so.

## Structure

**S1 Folder organization**
- "I'm adding feature X: where do its files go?" Is the answer obvious from the tree?
- Grouped by feature or by layer? Consistent, or mixed? Matches the framework's documented layout?
- Depth: too deep (long paths for small things) or too flat (dozens of files in one folder).
- Junk drawers (`utils`, `helpers`, `common`, `shared`, `misc`) holding unrelated code.
- Old and new structures side by side doing the same job; root-level clutter.

**S2 Module boundaries and dependency direction**
- Domain logic importing UI, transport, framework or I/O code.
- Circular dependencies; internals of one module imported by others.
- Re-export or barrel files hiding cycles or slowing builds.
- Infrastructure (HTTP, database, file system, SDK calls) spread inside business logic.

**S3 Architecture fit**
- Does the overall structure match what the framework expects and what similar projects of this size use? Too much architecture for a small app, or too little for a big one.

**S4 File size and responsibility**
- Files or classes doing several unrelated jobs; very long functions; files much larger than the repo's norm.

## Naming

Every naming area also checks: one style used consistently, booleans read as questions (`isReady`, `hasAccess`), functions named as verbs, collections plural, no unexplained abbreviations, no names that say something the code doesn't do.

**N1 File and folder names**
- Casing, singular vs plural folders, suffixes and role markers (`.test`, `_spec`, `.service`, `Controller`), index/entry files.
- File name matches its main export or content.

**N2 Code identifiers**
- Variables, functions, methods, classes, types, interfaces, enums, generics, modules: casing per the language's official convention.
- Prefixes and suffixes the language discourages (Hungarian notation, `I` for interfaces where the language doesn't use it).

**N3 Meaning and domain vocabulary**
- Vague names: `data`, `info`, `item`, `obj`, `handle`, `process`, `manager`, `helper`, `temp`, `foo`, `x`.
- Several words for one concept (`user`/`account`/`member`), or one word for several concepts.
- Names that don't match the business vocabulary used in docs, UI and issues.
- Misleading names: `getX` that writes, `isX` that returns a non-boolean.

**N4 Names visible outside the code**
- Constants and enum values, config keys, environment variables, CLI flags.
- API routes and parameters, response fields, events and message topics.
- Database tables, columns, indexes, migrations.
- CSS classes and design tokens, test names, script names.
- Renaming these changes behaviour for clients: such findings are behaviour changes (not `type:refactor`) and need a migration path.

## Design and health

**D1 Design patterns**
Recommend one only for a problem visible in the code:
- a growing conditional on a type or kind → strategy or a lookup table;
- third-party SDK calls spread everywhere → one adapter module;
- construction with many optional parts → builder or an options object;
- the same step around many handlers → middleware or decorator;
- scattered state transitions → explicit state machine;
- data access mixed into handlers → one data-access module.

Also flag patterns the framework already provides (don't hand-build them) and over-engineering to remove: interfaces with one implementation and no reason, factories for plain objects, forwarding wrappers, unused generics, heavyweight dependency injection in small apps, event buses for direct calls.

**D2 Duplicated logic** (same concept, not same shape)
- Business rules, permission checks, calculations repeated in several places.
- The same data contract defined several times (type + schema + validator + fixture).
- Copies with small drift between them (the drift is often a bug).
- Don't merge code that only looks alike.

**D3 Dead code**
- Unused files, exports, functions, components, types, constants, styles, dependencies, scripts and configs.
- Unreachable branches, obsolete feature flags, compatibility code for unsupported versions, commented-out code, debug output, finished TODOs.

**D4 Hardcoded values**
- Magic numbers and strings in logic (timeouts, limits, status codes, roles, URLs, paths, prices, retries).
- Environment-dependent values in code instead of config.
- The same literal in several files instead of one named constant.
- Credentials, hostnames, IDs in source (→ also a security finding; never print the value).
- User-facing text scattered in code when the repo has a copy or i18n system.

## Ecosystem and quality

**E1 Hand-rolled code a library covers**
Order: the language's standard library or platform API → a dependency already installed → a well-maintained, widely adopted package (research.md criteria). In the browser check whether a native feature now replaces a library or handwritten widget (dialog, popover, `structuredClone`, `Intl`). Report it only when every supported browser has it or a small fallback exists, and the change removes real code. With `modern_web` enabled, `modern-web-guidance legacy-scan` gives provisional hits: verify each one. Typical: dates and time zones, deep clone/equality, retries and backoff, debounce/throttle, URL and query building, parsing data formats, validation, IDs, slugs, decimal/money math, paths, concurrency limits, caching, sanitizing, crypto, CLI arguments, logging. A few clear lines aren't worth a dependency.

**E2 Dependencies**
- Unused, missing (imported but undeclared), misplaced (runtime vs dev), duplicated (two libraries for one job, several major versions), deprecated, outdated by a major, vulnerable (and whether the vulnerable path is reachable), unusual licenses.

**E3 Error handling, logging, validation at boundaries**
- Swallowed errors, catch-log-continue where data can be lost, inconsistent error shapes, missing awaits or unhandled async failures.
- Logs leaking secrets or personal data; no logs where failures need them.
- Data crossing a trust boundary (requests, env, config, files, external APIs, storage, messages) used without runtime validation; unsafe casts on external data; more than one validation approach for the same job.

**E4 Guidelines, type safety, tests, docs**
- Every written rule from the repo's guidelines: followed everywhere? Rules a tool could enforce (→ `setup tooling`). Stale or contradictory guidelines.
- Type escapes and lint disables without a reason.
- Risky code (money, auth, permissions, parsing, migrations) without tests; skipped or assertion-free tests; tests coupled to implementation details; fixed sleeps.
- Docs claims checked against code: commands, paths, env vars, defaults, versions, features, links. Each mismatch: wrong / outdated / intentional simplification / undecided.

## Runtime and contracts

**R1 Performance** (measure before proposing; state workload and a before/after target)
- Unnecessary computation or network calls, N+1 queries, missing or unused indexes, unbounded queries.
- Rendering and re-render cost, bundle size, startup time, memory or handle leaks, caching that is missing, wrong or unbounded.
- Profile or benchmark only where it would change the decision; record environment and limits.

**R2 Reliability**
- Timeouts on every outbound call, bounded retries with backoff, idempotency for retried writes.
- Cancellation, concurrency and race conditions, transactions, resource cleanup (files, connections, listeners).
- Failure paths: partial writes, crash in the middle of a job, poison messages.

**R3 Tests in depth**
- Critical journeys covered end to end; missing regression tests for past bugs (from closed issues).
- Flaky, over-mocked or assertion-free tests; nondeterministic fixtures; shared state between tests; slow suites.
- Coverage is a signal, not proof; no arbitrary coverage target.

**R4 API contracts and compatibility**
- One source of truth for request/response types and schemas; drift between server, client, docs and tests.
- Breaking changes without versioning or deprecation; inconsistent error format; undocumented public behaviour.

## A1 AI code slop

Review symptoms without guessing authorship. Trace a representative task through forwarding wrappers and speculative configuration. Identify the responsibility lost if each layer disappeared. Compare duplicated schemas, dependencies and reimplemented utilities with real consumers and the standard library. Verify API calls against installed declarations. Check assertions, warning suppressions, stale comments, silent defaults and tests that would still pass if behavior vanished. Cross-link D1–D4, E1–E4 and R1–R4 once per cause. Require concrete maintenance cost or user impact.

Select by actual stack and existing commands. Python might use Ruff, mypy and pytest, Go vet and tests, Rust Clippy and cargo test, JVM the configured Gradle or Maven checks. For TypeScript distinguish tsc no-emit diagnostics, ESLint policy, Knip unused entry points, dependency-cruiser layer violations and jscpd repeated text. Check generated files, dynamic routes and public exports manually. Only for explicit deep test analysis use mutation-testing guidance and existing Stryker in disposable space under a time cap. Surviving equivalent mutations prove nothing.

For boundaries and language consult Matt's architecture, deep interface and domain rubrics. For simplicity use opted-in Ponytail review. Use Vercel React and Composition only for React components. Match PR toolkit to types, tests or failure paths. Property-based testing suits round trips and invariants. No competing ticket, implementation or PR commands.

## G1 Guardrails

Answer each applicable need in needs.md. Look for near misses: a script no gate calls, a hook that skips on error, `continue-on-error`, `|| true`, warnings that never fail, ignored folders that hold real code, coverage without a floor, different commands locally and in CI, two tools for one job, type checking that excludes tests or scripts.

## C1 Complexity

- Functions a new reader cannot hold in mind: deep nesting, many branches, flags that switch behaviour, more than about four parameters, long boolean expressions, mutation far from use.
- Measure with the linter, then judge: a flat table or parser can be long and clear. Report the mistake it invites, not the number.

## B1 Data

- Constraints in the database, not only in code: foreign keys, unique, not null, checks; types fit the values (money, time with zone, identifiers).
- Indexes for real queries and foreign keys; unbounded lists; N+1.
- Read-then-write without transaction, lock or unique constraint; external calls inside a transaction; a second connection while a lock is held.
- Migrations: committed, in step with the schema, compatible with the version still running, no long lock on a big table, a way back; backup restore tried.
- Deletion and retention really remove related data.

## F1 Frontend

- The same fact stored twice (server data copied to state, derived values in state); effects used for derivation or events; missing cancellation and races between responses.
- Server-client boundary: secrets or heavy code sent to the browser, too much marked as client, unserializable props.
- Loading, empty, error and offline states; double submission; optimistic updates without rollback.
- Supported browsers written down, and code that they cannot run blocked or given a fallback.
- Text outside the translation system, dates and numbers formatted by hand, keys missing in one language.

## O1 Operability

- A failure can be understood from logs alone: event, identifier, cause, no personal data or secrets.
- Health separates "alive" from "ready"; timeouts, pool sizes and memory limits set; graceful shutdown finishes or returns work.
- Configuration validated at startup with a clear message; scheduled jobs safe to run twice and visible when they stop.
