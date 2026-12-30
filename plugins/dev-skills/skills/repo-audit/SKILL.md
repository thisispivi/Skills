---
name: repo-audit
description: Read-only audit of repository and delivery health - fresh-clone usability, documentation checked against the code, agent instructions, runtime pinning and lockfiles, hooks, CI parity, speed and least-privilege workflows, action pinning, rulesets and merge settings, branch and PR hygiene, dependency updates, Docker images, versions, tags and automatic releases from the default branch, npm and GHCR publishing, license and security policy, deployment, health checks, observability, backups and rollback, using OpenSSF Scorecard and SLSA as proportional references. Reports a prioritized gap analysis with cost and plan limits and creates approved epics and issues for solver, which implements them. Changes no settings or files. Use for "is this repo in good shape", "review our CI", "check my Dockerfile", "are we release-ready", "automate releases", "repo hygiene". Not for application code quality (code-audit) or vulnerabilities in code (security-audit).
argument-hint: "[area]"
---

# Repository and delivery audit (read-only)

Read first: [references/rules.md](references/rules.md), [references/config.md](references/config.md), [references/specialists.md](references/specialists.md), [references/audit.md](references/audit.md), [references/research.md](references/research.md), [references/checks.md](references/checks.md), [references/ask.md](references/ask.md), [references/issues.md](references/issues.md). Checklist: [references/checklist.md](references/checklist.md). Release and container model: [references/release.md](references/release.md). Tool coverage: [references/needs.md](references/needs.md).

**Reads** the repo, `gh` settings and runs, the web. **Runs** a fresh clone and the documented setup in a scratch folder (with approval if it installs anything). **Changes** nothing: no rulesets, branch protection, secrets, environments or workflows. **Creates** issues only after approval. **Next** `/dev-skills:solver issues <numbers>`; settings changes are listed as owner steps.

Arguments: `$ARGUMENTS`

## Steps

1. Scope: all areas, or those named. Detect what the product is (library, app, service, CLI) so only relevant areas apply.
2. Inventory via audit.md, plus: `gh repo view --json` (visibility, merge settings, auto-delete, security features), rulesets and branch protection, workflows and their triggers and permissions, last 20 base-branch runs (duration, failure rate, flaky reruns), open PR age, stale branches, releases and tags, Dependabot/Renovate config. Note which data the token or plan can't read.
3. Fresh clone into a scratch folder; follow the README exactly; record where it breaks. Ask first if it would install toolchains or dependencies; declined → report the coverage limit. When config `runtime` is set, check that README, start scripts and deploy files agree with it and that the app reaches `ready`; for `runtime.deploy`, review the matching deployment, health-check and rollback setup in the checklist.
4. Research current guidance for the platform and stack (GitHub Actions security hardening, the package manager's lockfile and CI install modes, Scorecard checks, SLSA levels relevant to this project's distribution).
5. Answer the `delivery,docs` needs (needs.md), then go through the checklist and release.md. DORA-style delivery metrics (deploy frequency, lead time, change failure rate, recovery time) only if the repo has the data to measure them; never score individuals.
6. Report per audit.md: gaps ordered by risk and effort, each with cost/maintenance implications and plan or permission limits. Finding IDs `RA-<area>-<slug>`. Changes that need repository settings become issues whose acceptance criteria include owner-performed steps.

No badges without a real check behind them; no enterprise controls for a solo project unless the owner wants them.
