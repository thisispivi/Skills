---
name: pen-test
description: Authorized, strictly local dynamic security testing of the owner's own running app or API - requires an explicit written scope for each run (exact local origin and ports, allowed test classes, test accounts, time and request limits, reset plan), confirms the target is disposable and isolated, then runs functional and API negative tests, passive scanning such as ZAP baseline, and safe access-control, session and input-validation checks with fake data. Active scanning needs separate approval. Stops on redirects to other hosts, real data, instability or scope doubt. Writes a redacted report with pass/fail/unverified results and limits, and proposes regression tests as issues. Not a certified penetration test. Use only when invoked as /dev-skills:pen-test. Not for source review (use security-audit).
argument-hint: "<local origin, e.g. http://127.0.0.1:3000>"
disable-model-invocation: true
---

# Local pen test (dynamic, authorized)

Read first: [references/rules.md](references/rules.md), [references/config.md](references/config.md), [references/specialists.md](references/specialists.md), [references/audit.md](references/audit.md), [references/research.md](references/research.md), [references/ask.md](references/ask.md), [references/issues.md](references/issues.md). Scope and tests: [references/scope.md](references/scope.md). OWASP lookup and coverage table: [references/owasp.md](references/owasp.md).

**Reads** the code and the local target's responses. **Sends** requests only to the approved local origin. **Changes** only disposable test data inside the approved target. **Creates** issues only after approval.

Target: `$ARGUMENTS`

## Hard limits

- Targets: loopback (`127.0.0.1`, `::1`, `localhost`) or an isolated container network the owner created for this run. Never production, shared staging, third-party APIs, cloud metadata endpoints or anything not in the scope. A URL alone is not authorization.
- No credential attacks, brute force, denial of service, persistence, evasion, destructive writes outside the disposable data, real-data extraction or uncontrolled fuzzing.
- Fake data and designated test accounts only; credentials come from the project's seed/fixtures, never real ones.
- Stop immediately and report on: a redirect or request to another host, real or personal data, target instability, unexpected target change, or any scope doubt.

## 1. Scope (every run)

Fill the scope record in scope.md and get an explicit "yes" to it. Pre-fill the origin, start command and readiness check from config `runtime` when set (its `url` is already restricted to local hosts); the owner still confirms every field. Confirm ownership and isolation: the app runs from this repo, binds to loopback or the isolated network, uses a disposable database, and outbound calls to third parties are disabled, mocked or blocked. If no runnable target exists, propose a local fixture (compose file or test server) as an issue and stop.

## 2. Plan the tests

Read the threat model or a recent `security-audit` report if one exists. **Every run**, look up the current OWASP WSTG and ASVS editions and the current Top 10, API Top 10 and LLM Top 10 on owasp.org and genai.owasp.org (edition, URL, date checked) before choosing tests; map them to the app's routes and roles. No web access → say which editions are unverified. Pick maintained tools that fit (for example ZAP baseline for passive web checks, the project's own HTTP test client for negative tests); ask once before installing any; record versions. Prefer the repo's test framework so checks can become regression tests.

## 3. Run, in order

1. Functional and API smoke with each test role.
2. Passive checks: security headers, cookie flags, CORS, TLS settings if used, error leakage, exposed debug endpoints, reconnaissance of the app's own pages.
3. Safe negative tests from scope.md: authorization (other user's and other tenant's IDs, role escalation), session (logout, expiry, fixation), input validation (boundary and malformed input with harmless payloads), business rules, rate limits within the agreed request budget.
4. Active scanning only if the scope says so and the owner approved it separately, within the request and time limits.
5. Always complete approved cleanup, including on interruption. Report data reset, services stopped, residual artifacts and any failed cleanup.

Throughout: count every request, including redirects, retries, browser resources and readiness checks. Disable automatic redirect following and block off-origin traffic before sending. Stop before any limit or if accounting is unreliable. Log every request class, tool and command.

## 4. Report and handoff

Report (audit.md location rules; never committed by default): the OWASP coverage table from owasp.md (editions looked up this run; "reviewed" means tested dynamically here, otherwise not applicable or not reviewed), approved scope, environment, tool versions, commands, test cases with pass / fail / unverified, evidence redacted, false positives, cleanup done, what passive vs active vs manual coverage means and what a local test can't show. Finding IDs `PT-<area>-<slug>`. Approved fixes become issues (security channel per issues.md §6) with a regression test that proves the protection. Re-test fixed items with the same scope and fixtures.
