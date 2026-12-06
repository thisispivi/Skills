# Report format

Never put secret values, tokens, passwords, keys or personal data in any report file. Write `[REDACTED]` and the location instead.

## executive-summary.md

- Overall posture in two or three sentences.
- Counts: severity × status (Confirmed / Likely / Potential).
- Top risks and the most dangerous attack paths.
- Three to five priority actions.
- What was not covered.

## findings.md

One block per finding, ordered by severity then confidence:

```markdown
### SEC-001 — <short title>

| Field | Value |
|-------|-------|
| Severity | High |
| Status | Confirmed / Likely / Potential / False positive / Not verified |
| CWE / OWASP | CWE-639 / A01:2021 Broken Access Control |
| CVSS 4.0 | 8.7 — CVSS:4.0/AV:N/AC:L/AT:N/PR:L/UI:N/VC:H/VI:H/VA:N/SC:N/SI:N/SA:N |
| Location | `src/orders/orders.controller.ts:42` |
| Endpoint | `GET /api/orders/:id` |
| Context | Authenticated (any user) |

**What's wrong.** Technical explanation and the code path.

**Preconditions and scenario.** Who can do it and how.

**Evidence.** Code excerpt or tool output; reproduction steps (local only, redacted).

**Impact.** What an attacker gains; trust boundary crossed.

**Fix.** Concrete remediation.

**Tests to add.** Regression tests that would catch it.
```

False positives go in a short section at the end with the reason, so nobody re-reports them.

## threat-model.md

Architecture overview, assets, attackers, entry points, trust boundaries, STRIDE table (threat → component → existing control → gap), attack chains.

## scanner-results.md

Per tool: version, source (local install / Docker image + tag), exact command, duration, raw count, triaged count (confirmed / false positive), limitations. Link the SARIF/JSON files.

## coverage.md

Components and checklist areas: reviewed / not applicable / not reviewed with reason. Tests and scanners that couldn't run and what they need.

## remediation-plan.md

Immediate (Critical/High confirmed) → high → medium → low. Each item: finding IDs, change, effort (S/M/L), suggested regression tests, dependencies between fixes.
