---
name: security-audit
description: Read-only security assessment of any repository with a release verdict computed by a script - runs secret, code, dependency, container and workflow scanners, then reviews every entry point (who, permission, size, cost, rate, effects) and the life of every session and link, maps threats, checks authentication, authorization, tenant isolation, injection, web, business logic, data, crypto, CI/CD and AI boundaries against the OWASP lists and ASVS looked up that day, and validates each finding with status, CWE and CVSS when evidence allows. Private redacted report; proposes private advisories or redacted issues for solver. Fixes nothing, never prints secrets. Use for "security audit", "is it safe to deploy", "find vulnerabilities", "threat model", "check for secrets", "is this dependency vulnerable", "does this reel or CVE affect me". Not for testing a running app - that is the explicit-only /dev-skills:pen-test command, which the user must type.
argument-hint: "[area, path, or a claim to check]"
---

# Security audit (read-only)

Read first: [references/rules.md](references/rules.md), [references/config.md](references/config.md), [references/specialists.md](references/specialists.md), [references/audit.md](references/audit.md), [references/research.md](references/research.md), [references/checks.md](references/checks.md), [references/ask.md](references/ask.md), [references/issues.md](references/issues.md). Checklist: [references/checklist.md](references/checklist.md). Report format: [references/report.md](references/report.md). Scanner candidates: [references/tools.md](references/tools.md). OWASP lookup and coverage table: [references/owasp.md](references/owasp.md). Entry, token and verdict tables: [references/entries.md](references/entries.md). Tool coverage: [references/needs.md](references/needs.md).

**Reads** code, config, Git history (for secrets), platform alerts, the web. **Runs** local read-only scanners. **Changes** nothing. **Creates** advisories or issues only after approval. **Next** `/dev-skills:solver issues <numbers>`, then `/dev-skills:pen-test` to confirm fixes dynamically if there's a runnable app.

Arguments: `$ARGUMENTS`

## Ask when

- scanners are missing (once, listing publisher, version and the command from tools.md; without them the verdict cannot be ready);
- a scanner would send code to an external service (default: don't);
- a finding depends on deployment facts you can't see (proxy, TLS termination, network exposure).

Reports default to `<git-common-dir>/dev-skills/reports/security-<timestamp>/` (never committed) or a folder outside the repo the owner names.

A single claim from a video, post or advisory → entries.md "Checking a claim", then stop.

## 1. Inventory

1. `git status` (nothing may change), branch, recent history, `SECURITY.md`, agent and contributing docs.
2. Map entry points (HTTP routes, sockets, CLI, jobs, queues, webhooks), middleware order, authentication and sessions, authorization model, roles and tenants, data stores and sensitive data, external integrations, secrets handling, containers, IaC, CI/CD, LLM/agent/MCP components.
3. What already runs: security tools in CI, platform alerts (`gh api repos/{owner}/{repo}/code-scanning/alerts`, `…/dependabot/alerts`, `…/secret-scanning/alerts` when the token allows).

## 2. Research

**OWASP first, every run, before any review or scan.** Look up on owasp.org and genai.owasp.org which edition of each list is current today: Top 10, API Security Top 10, Top 10 for LLM Applications, and ASVS. Follow owasp.md: record each edition, its URL and the date checked, and build the coverage table from those editions.

Then research.md for the installed frameworks and versions: official security guidance and pitfalls, advisories for exact versions, the applicable ASVS level, and the scanners per category (tools.md candidates, checked against this stack and their current releases and advisories).

## 3. Threat model

STRIDE over the map: assets, attackers (anonymous, user, other tenant, admin, compromised dependency, malicious repo or issue content, prompt injection for AI features), trust boundaries, sensitive operations, assumptions, attack chains. Prioritise by exposure and impact.

## 4. Scanners

Run them, do not reason about them:

`python3 -B <skill-dir>/scripts/scan.py --repo . --out <report>/raw`

It works on a disposable copy, so the repository is never written, redacts secrets and records version, command, duration and counts in `scan.json`. Exit 1 means a mandatory category did not run: install the missing tool after one approval (tools.md) and run again. Read the raw files privately and triage every hit. Add the platform's own alerts and the package manager's audit. Then answer the `security` needs (needs.md).

| Category | Must cover |
|----------|------------|
| Secrets | working tree and full Git history, redacted output |
| Static analysis | the stack's languages with security rules, no telemetry |
| Dependencies | every lockfile, known vulnerabilities; affected version ranges and reachability verified by hand |
| Configuration | containers, compose, IaC, CI workflows (permissions, pinning, untrusted triggers) |
| Ecosystem audit | the package manager's own audit |
| Deep analysis | a semantic code-query engine, only if available and useful |

A clean scan proves nothing: in our own test the rule packs missed a SQL query built by concatenation, raw HTML and a request to a user-supplied URL. Hits are leads. Logic, limits and recovery flaws come from the next step.

## 5. Entry points, sessions, then the checklist

Fill both tables in entries.md for every row before writing conclusions. This is the main work of the audit. Then do the second look described there: it exists because a first pass missed real problems by accepting its own answers.

Checklist areas mapped to the stack's APIs; trace user-controlled input to sensitive sinks. Per candidate: exact lines, execution path and preconditions, who can reach it, existing controls, safe local proof (existing tests or a unit test in a scratch copy; requests to a running app belong to pen-test). High/Critical: an independent read-only reviewer subagent tries to disprove it when the host has one. Status: Confirmed · Likely · Potential · False positive (why) · Not verified (what's missing). CWE always; CVSS 4.0 vector only with enough evidence; severity separate from remediation priority.

A secret in history: sanitized location, commit and type only; recommend rotation; don't rewrite history.

## 6. Verdict, report and handoff

Compute the verdict with `gates.py verdict` (entries.md) and put it first, with its blockers and reservations.
Provide redacted files per report.md with requirement-level ASVS evidence (level 1, plus level 2 for authentication, authorization, sessions and data) and the OWASP coverage table. Summary: counts by severity and status, top fixes, OWASP categories not reviewed, coverage limits. Finding IDs `SA-<area>-<slug>`. Then audit.md's handoff with the security channel from issues.md §6 (private advisory recommended for a public repo). Final `git status` unchanged. Never claim the software is secure.
