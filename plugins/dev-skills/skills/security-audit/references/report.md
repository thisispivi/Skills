# Report format

`findings.json` has no separate field for them: put CWE, OWASP category and CVSS vector in `standards`.

Never put secret values, tokens, passwords, keys or personal data in any report file. Write `[REDACTED]` and the location instead.

`findings.json` uses other status words: Confirmed → confirmed, Likely → suspected (high or medium confidence), Potential → suspected (low), False positive → rejected, Not verified → unverified.

## executive-summary.md

- Overall posture in two or three sentences.
- Counts: severity × status (Confirmed / Likely / Potential).
- Top risks and the most dangerous attack paths.
- Three to five priority actions.
- What was not covered, including OWASP categories not reviewed and whether the OWASP editions were verified today.

## findings.md

One block per finding, ordered by severity then confidence:

```markdown
### SA-authz-order-ownership — <short title>

| Field | Value |
|-------|-------|
| Severity | High |
| Status | Confirmed / Likely / Potential / False positive / Not verified |
| CWE / OWASP | CWE-639 / A01:2025 Broken Access Control (edition looked up this run) |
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

## owasp-coverage.md

The edition line and coverage table from owasp.md: every category of the Top 10, API Top 10 and LLM Top 10 editions looked up this run, each reviewed / not applicable / not reviewed with how or why, linked to finding IDs. The executive summary lists the categories not reviewed.

## asvs-coverage.json

Use the [ASVS release](https://asvs.owasp.org/) verified this run (5.0.0 at design review). Level 1 for everything plus level 2 in the authentication, session, authorization and data protection chapters of that release. Build a JSON array of all those requirement IDs from the official catalog. A level 2 feature the product reasonably lacks is `na` with the reason, not a finding. Compare against the catalog count. No catalog means unknown coverage. Supply a separate review object keyed by version-qualified ID, for example `{"v5.0.0-1.1.1":{"status":"unverified","reason":"No applicable evidence collected yet"}}`. Use met, gap, na or unverified. Give location, method and evidence or exclusion reason, plus a finding ID under `finding` for each gap. Run `findings.py coverage ids.json reviews.json`. Missing rows stay unverified. Small documentation gaps may share one info finding. Summarize counts by status. Broad category review never implies requirement compliance.

Map Confirmed to confirmed, Likely to suspected with high or medium confidence, Potential to suspected with low confidence, False positive to rejected and Not verified to unverified. Carry all limitations forward.

## threat-model.md

Architecture overview, assets, attackers, entry points, trust boundaries, STRIDE table (threat → component → existing control → gap), attack chains.

## scanner-results.md

Per tool: version, source (local install / Docker image + tag), exact command, duration, raw count, triaged count (confirmed / false positive), limitations. Triage raw output privately; never link raw artifacts or copy raw messages into the report. For SARIF 2.1.0, use `findings.py sarif FILE` for counts only. Missing execution evidence, failures or malformed files leave coverage open. Manually retain only sanitized control evidence. Keep confidential reports access-restricted, separate from ordinary issues.

## coverage.md

Components and checklist areas: reviewed / not applicable / not reviewed with reason. Tests and scanners that couldn't run and what they need.

## remediation-plan.md

Immediate (Critical/High confirmed) → high → medium → low. Each item: finding IDs, change, effort (S/M/L), suggested regression tests, dependencies between fixes.
