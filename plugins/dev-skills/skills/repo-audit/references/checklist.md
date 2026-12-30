# Repository audit checklist

Mark each area reviewed / not applicable / not reviewed (why).

## Onboarding and docs

- Fresh clone → install → test → run works from the README alone; prerequisites and versions stated.
- Agent instructions (`AGENTS.md`/`CLAUDE.md`) accurate and single-sourced; contributing guide; architecture notes or ADRs where decisions matter.
- Every command, path, env var and version in docs exists.

## Reproducibility

- Runtime versions pinned (`.nvmrc`, `.python-version`, `rust-toolchain`, `engines`, toolchain files); lockfiles committed and used in frozen mode in CI.
- One documented dev/check/build workflow; `.env.example` with fake values matching the config schema; editor config.
- Local services (containers) only where needed and documented.

## Quality gates

- Formatter, linter, type checker, tests: present, consistent between hooks, scripts and CI.
- Hooks fast and installed automatically; CI is the authoritative gate.
- Test reliability: flaky reruns, skipped tests, duration trend.

## CI/CD

- Triggers cover PRs, pushes to the base and `merge_group` when a merge queue is used; required jobs can't be skipped by path filters in a way that lets PRs merge untested.
- `permissions` least privilege at workflow or job level; third-party actions pinned to full SHAs; no secrets in fork PR runs; no `pull_request_target` checking out PR code; no script injection from issue/PR titles in `run:`.
- `concurrency`, timeouts, caching with correct keys, useful artifacts and logs; duration acceptable.

## Branches, PRs, issues

- Default branch protected by rulesets or protection: PR required, required checks, review policy fitting the team size, no force-push or deletion, limited bypass.
- Merge methods and auto-delete consistent with the workflow; stale branches and old PRs.
- Issue and PR templates, label taxonomy coherent, `CODEOWNERS` where ownership matters.

## Dependencies and supply chain

- Dependabot or Renovate configured, grouped, with security updates; alerts enabled where available.
- License present and compatible with dependencies; `SECURITY.md` with a private reporting channel; secret scanning and push protection where the plan allows.
- For published artifacts: reproducible builds, SBOM, provenance or signing at a proportionate SLSA level.

## Releases

- Versioning scheme (SemVer where meaningful), changelog or release notes, compatibility policy, tag and release process documented; release.md checks for containers, packages and automatic releases. Without config `releases: on-main`, release stays separate from merge.

## Operations (services and apps only)

- Deployment environments with approvals, health/readiness checks, rollback procedure, migrations compatible across deploys (expand/contract), backups with a tested restore, structured redacted logs, metrics and alerts on meaningful failures, data retention and privacy.
- Accessibility, SEO and privacy requirements only where the product needs them.

## Decisions and specialist evidence

Separate demonstrated misconfiguration (expected rule, observed state, impact) from optional improvements (benefit, burden) and unknown permissions. A 404 alone cannot establish absent protection. Check repository roles, token scope, protected deployment gates, migration compatibility across mixed app versions, restore drill evidence and rollback ownership. Never change settings or perform a restore.

Use claude-automation-recommender for repeated manual tasks, claude-md-improver only for the report phase. Resolve contradictory instructions against actual CI and scoped rules. For agent workflows compare approved agentic-actions-auditor evidence with event trust, token permissions, approval gates and output destinations. Use actionlint for workflow expressions and job wiring, zizmor for trust policy, existing Scorecard results for repository signals and SLSA for applicable build provenance. Missing badges or scores are not defects.
