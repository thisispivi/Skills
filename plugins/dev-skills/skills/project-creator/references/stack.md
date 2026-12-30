# Stack decisions

For each material decision: at least two viable options (one may be "standard library / platform only"), evidence from official docs, release notes, registries and advisories checked today, a recommendation and its research record. Trivial choices need one source. Synthetic benchmarks (for example TechEmpower) are context, never the deciding factor; run a small spike when performance would change the choice.

## Per dependency that matters

Exact stable candidate version (or LTS), license, maintenance and end-of-life dates, security history, compatibility with the other choices, size or performance impact, why not the built-in, operating and free-tier cost. Newest prerelease or major is not automatically best. Lock dependencies and pin runtimes; re-verify versions at install time.

## Defaults to start the comparison from (not to skip it)

- Strongly typed language suited to the problem. JS-family → TypeScript with `strict`. Python → typed Python with `uv` (`pyproject.toml`, `uv.lock`), Ruff for lint and format, a type checker (mypy or Pyright), pytest.
- Schema validation at trust boundaries with the ecosystem's standard (Zod/Valibot, Pydantic, …), types derived from schemas.
- Auth through the framework's maintained library or an established identity provider; never homegrown auth or crypto.
- Supported browsers: decide with the owner, write them down and lint against them (needs `browser-targets`, `browser-support`). Prefer native features they all have.
- UI: accessible primitives, framework-native styling or Tailwind, design tokens; charts, maps and animation libraries only when a journey needs them.
- i18n only when localization is a requirement: platform `Intl` plus a library with message extraction, plurals, fallback, RTL if needed.
- Tests: the ecosystem's runner, integration tests against disposable services, Playwright (or native device tooling) for key journeys, axe for automated accessibility.
- One hook stack, one formatter/linter set, dependency and secret scanning chosen for the stack without overlapping tools.
- Operations proportional to the project: structured logs, health endpoint, error reporting, migrations and backups when there's data. No Kubernetes, microservices or paid observability for a small app.

A CLI or library gets no UI dependencies; a service without users gets no design system.

## Folder tree

Check the framework's documented layout and 2–3 mature real projects of similar size. Propose feature-first or layered organisation per the framework's convention, show the tree with file naming examples (routes, components, modules, tests, migrations, config, assets, public exports) and dependency direction rules.
