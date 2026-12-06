---
name: security-audit
description: Read-only security assessment of any repository, whatever the language or framework - maps the architecture and builds a STRIDE threat model, researches the security guidance and the most adopted scanners for the detected stack, reviews authentication, authorization, injection, web, business logic, data and crypto, supply chain, CI/CD, infrastructure and LLM/agent risks, runs static analysis, secret, dependency and configuration scanners, validates every finding (Confirmed/Likely/Potential/False positive/Not verified) with CWE and CVSS 4.0, writes a report and opens issues or private advisories for solve-issues. Fixes nothing, never prints secrets. Use for "security audit", "find vulnerabilities", "is this secure", "threat model", "SAST", "check for secrets".
---

# Security audit (read-only)

Goal: real, actionable vulnerabilities with evidence. This skill fixes nothing and commits nothing.

Read first: [references/rules.md](references/rules.md), [references/research.md](references/research.md), [references/ask.md](references/ask.md).

## Ask when

- scanners would have to be installed or downloaded (ask once, listing each with source, version and install scope; prefer container images or project-local installs);
- a scanner would send source code to an external service;
- where to write the report: default outside the repo, `~/security-audits/<repo>/<YYYYMMDD-HHMM>/`; alternative `security-assessment/` in the repo (then ask whether it may ever be committed; for a public repo recommend no);
- a finding depends on deployment facts you can't see (proxy, TLS termination, network exposure).

## 1. Recon

1. Repo root, branch, `git status`, recent history. Note pre-existing changes; at the end nothing must have changed.
2. Read `CLAUDE.md`, `AGENTS.md`, `README.md`, `SECURITY.md`, contributing docs.
3. Map: entry points (HTTP routes, sockets, CLI, jobs, queues, webhooks), middleware order, authentication and sessions, authorization model, data stores, external integrations, secrets handling, containers, CI/CD, LLM/agent/MCP components.
4. What's already there: security skills, scanners, platform alerts (`gh api repos/{owner}/{repo}/code-scanning/alerts`, `…/dependabot/alerts`, `…/secret-scanning/alerts` if the token allows).

## 2. Research the stack

Per the research loop, for the detected languages, frameworks and versions:
- the framework's official security guidance and known pitfalls;
- recent advisories for the installed versions;
- the most adopted, maintained scanners for each category below, and which rule sets fit this stack.

## 3. Threat model

STRIDE over the map: assets, attackers (anonymous, authenticated user, other tenant, admin, compromised dependency, malicious repo content), trust boundaries, sensitive operations, assumptions, likely attack chains. Prioritise by exposure and impact.

## 4. Scanners

One tool per category, chosen in step 2 (prefer what the repo or platform already runs). Local, read-only runs; record version, exact command, duration, result count; SARIF or JSON output when available.

| Category | What it must cover |
|----------|--------------------|
| Static analysis | the stack's languages, security rule sets, no telemetry |
| Secrets | working tree and full Git history, with redaction |
| Dependencies | every lockfile, known vulnerabilities, reachability where the tool supports it |
| Configuration | containers, compose/orchestration, infrastructure as code, CI workflows |
| Ecosystem audit | the package manager's own audit command |
| Deep analysis | a semantic code-query engine, only if available for the language |

A clean scan proves nothing. Scanner hits are leads.

## 5. Manual review

Go through [references/checklist.md](references/checklist.md), mapped to the stack's own APIs. Trace user-controlled input to sensitive sinks. A dangerous-looking function alone is not a finding.

## 6. Validate every candidate

1. Exact file and lines; execution path and preconditions; reachable by whom (unauthenticated / authenticated / admin).
2. Existing controls that block it.
3. Safe local proof where practical (a unit test or a local request), never against live systems.
4. High/Critical: an independent reviewer (a subagent given only the finding and the code) tries to disprove it.
5. Merge duplicates into root causes.
6. Status: **Confirmed** · **Likely** · **Potential** · **False positive** (say why) · **Not verified** (say what's missing).

## 7. Rate

CVSS 4.0 vector and score when there's enough information, CWE, OWASP category. Severity Critical/High/Medium/Low/Informational. Don't inflate; don't present speculative chains as proven.

## 8. Report

Files in the report directory, format in [references/report.md](references/report.md): `executive-summary.md`, `findings.md`, `threat-model.md`, `scanner-results.md` (+ raw outputs), `coverage.md`, `remediation-plan.md`. Redact secrets and personal data.

A secret in Git history: file, commit and type only; it must be rotated, and history may need cleaning. Don't rewrite history.

## 9. Finish

- `git status`: no source, manifest, lockfile or config changes. Report anything unexpected without reverting.
- Summary: counts by severity and status, the three most important fixes, limits and areas not examined.
- Ask how to track the fixes: private advisories (recommended for a public repo), issues per [references/issues.md](references/issues.md), or stop. Fixes go through `solve-issues`.
