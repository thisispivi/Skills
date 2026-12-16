# Rules per kind of change

**Bugs**: reproduce first, preferably with a failing regression test; otherwise the exact manual steps you ran. Find every caller of what you touch and fix the root cause once.

**Runtime validation** (with the validator the issue names or the repo already uses)
- One schema per data contract, next to its owner; types derived from it where the language allows; delete hand-written duplicates.
- Validate once at the edge, pass the typed result inward. Public and security-sensitive inputs reject unknown fields; writes list exactly the writable fields.
- Coerce only text-by-nature input (query, params, env, forms). Constraints state the real rule.
- Config and env parsed once at startup, fail fast with a readable list of problems (never printing secret values); the example env file matches the schema with fake values.
- External responses parsed safely; on failure log the mismatch path (no personal data) and return a controlled error.
- Validation is not authorization: keep permission checks.

**Dependencies** (the change the issue decided)
- The repo's package manager so the lockfile updates correctly; keep the pinning style.
- Upgrades: changelog and migration guide between versions, one major at a time, checks after each.
- Re-verify the version, advisories and license at install time; a different version than the issue states → back to `needs-decision`.

**Docs**: fix every mismatch the issue lists; check every command, path, env var, default, version and link you touch (writing.md).

**Public names**: follow the migration path in the issue (aliases, deprecation period, data migration); never rename silently.

**Security**: fix the root cause, add the regression test, never put exploit details in a public PR for a privately reported finding (reference the advisory ID only).

**UI**: fix the shared component, not each usage. Start the app with config `runtime` (`start`, then wait for `ready` at `url`; discover it if `runtime` is null) and verify in a real browser at the config's `ui_viewports`, keyboard only, with reduced motion when `reduced_motion_check` is on: screenshots inspected, console and network clean, no overflow, overlap or clipped text. No browser → say the UI is unverified; never claim a visual check from source.

**Runtime-affecting changes** (Dockerfile, compose, start scripts, ports, health route, deploy config): verify the app still starts and passes `ready` with the config `runtime`, and update `runtime` in `.dev-skills/config.json` in the same PR if it changed.

**Tests and tooling (`type:test`, `type:chore`, `area:ci`)**: never weaken an existing rule to get green; a stricter rule with many existing violations follows the issue's decision (fix now, or warn + follow-up issue).
