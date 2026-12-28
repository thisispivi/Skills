# Scanner candidates

A starting list, not a default install. Every run: prefer what the repo or its CI already runs; check each candidate against the detected stack, its current release, maintenance and advisories (research.md); then ask once before installing anything, listing name, version, source and install scope. Container images or project-local installs over global ones; pin by version and checksum or image digest, never a floating tag.

Last reviewed 2026-12-16. Facts below are dated: re-verify them, don't repeat them.

| Category | First candidate | Alternatives | Notes to re-check |
|----------|-----------------|--------------|-------------------|
| Secrets (tree and Git history) | Gitleaks | TruffleHog, Betterleaks | Gitleaks' creator reported losing admin control of the repository and started Betterleaks (2026); check which project is maintained and use a release without known advisories (8.30.1 fixed a template-injection issue). |
| Static analysis (SAST) | Semgrep Community Edition | Opengrep, CodeQL | Semgrep engine is LGPL-2.1; registry rules are under the Semgrep Rules License (internal use fine, no reselling). CodeQL CLI is free for open-source code only: private repositories need GitHub Code Security, so don't run it on private code without that license. |
| Dependencies (SCA) | OSV-Scanner | the package manager's own audit, Trivy | Verify each advisory's affected range and reachability by hand. |
| Containers and images | Trivy | Grype | Trivy's release binaries, images and GitHub Action tags were compromised in March 2026 (GHSA-69fq-xp46-6x23, CVE-2026-33634). Use a version published after the incident, verify checksums or signatures, pin image digests and never `trivy-action` by tag. |
| IaC and configuration | Checkov | Trivy config, KICS | KICS' GitHub Action was hit in the same 2026 campaign; same pinning rules. |
| CI workflows | zizmor or actionlint, plus Checkov's GitHub Actions checks | — | Look for unpinned actions, broad `permissions`, `pull_request_target` with PR checkout, script injection from event fields. |
| Dynamic (DAST) | ZAP (baseline/passive) | — | Only through `/dev-skills:pen-test` with an approved local scope; never from this skill. |

Check telemetry, uploads and advisory-database age too; nothing leaves the machine without approval. Exact image digests and lockfiles, not floating names.

Overlapping tools in one category add noise, not coverage: one per category unless there's a clear gap.

## Specialist evidence

Use only approved, shielded evidence from external security agents. Claude Security repository reports can inform broad coverage, diff reports apply only to the reviewed candidate, and SARIF triage verdicts require independent review including rejected records. JSONL identifiers help correlate repeat observations. Never activate patching, hooks or live views. Security Guidance overlaps automatic review and stays outside installation.

For Trail of Bits select existing evidence by question. Use audit-context-building for system boundaries, static-analysis for SARIF interpretation, insecure-defaults and sharp-edges for documented configuration contracts, fp-check for disputed results, variant-analysis for related control coverage, supply-chain-risk-auditor for dependency decisions, agentic-actions-auditor for agent CI and post-patch-validation for remediation. Missing reports mean manual control review and a named limitation.

Sources (checked 2026-12-16): https://github.com/aquasecurity/trivy/security/advisories/GHSA-69fq-xp46-6x23 · https://www.aquasec.com/blog/trivy-supply-chain-attack/ · https://semgrep.dev/docs/licensing · https://docs.github.com/en/code-security/concepts/code-scanning/codeql/codeql-cli · https://github.com/google/osv-scanner/releases · https://www.zaproxy.org/docs/docker/baseline-scan/
