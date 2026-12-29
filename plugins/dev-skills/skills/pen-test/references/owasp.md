# OWASP coverage

Used by `security-audit` and `pen-test`.

## Look the lists up every run

Before reviewing or testing anything, check owasp.org and genai.owasp.org for the edition of each list that is current **today**:

- OWASP Top 10 (web applications)
- OWASP API Security Top 10
- OWASP Top 10 for LLM Applications
- [ASVS](https://asvs.owasp.org/) and [WSTG](https://owasp.org/www-project-web-security-testing-guide/)
- [OWASP agentic application risks](https://genai.owasp.org/) for tools and agents. Include a separate row per applicable risk.

Record per list: edition, URL, date checked. If the current edition differs from the last-reviewed IDs below, use the current one and note the change. Without web access, use the IDs below, title the table "editions not verified today" and repeat that in the summary. Never present the list below as current without checking.

## Coverage table

One row per category of every list. LLM rows apply only if the product calls a language model or runs agents/tools driven by one; API rows if it exposes an API. Status is exactly one of: **reviewed** (say how: manual review, scanner, dynamic test), **not applicable** (say why), **not reviewed** (say why: no access, out of scope, no time, tool missing).

```markdown
Editions: Top 10 <edition> (<URL>, checked <date>) · API Top 10 <edition> (…) · LLM Top 10 <edition> (…)

| List | ID | Category | Status | How / why | Findings |
|------|----|----------|--------|-----------|----------|
| Top 10 | A01:2025 | Broken Access Control | reviewed | manual trace of every route's authz | SA-authz-order-idor |
| API | API4:2023 | Unrestricted Resource Consumption | not reviewed | rate limits are set in the gateway, not in this repo | — |
| LLM | LLM01:2026 | Prompt Injection | not applicable | no model calls | — |
```

A category marked reviewed with no findings means "nothing found with the methods listed", never "secure".

## Last-reviewed IDs (checked 2026-12-16; verify before use)

**Top 10:2025** (https://top10.owasp.org/2025/): A01 Broken Access Control · A02 Security Misconfiguration · A03 Software Supply Chain Failures · A04 Cryptographic Failures · A05 Injection · A06 Insecure Design · A07 Authentication Failures · A08 Software or Data Integrity Failures · A09 Security Logging and Alerting Failures · A10 Mishandling of Exceptional Conditions.

**API Security Top 10 2023** (https://owasp.org/www-project-api-security/, latest listed): API1 Broken Object Level Authorization · API2 Broken Authentication · API3 Broken Object Property Level Authorization · API4 Unrestricted Resource Consumption · API5 Broken Function Level Authorization · API6 Unrestricted Access to Sensitive Business Flows · API7 Server Side Request Forgery · API8 Security Misconfiguration · API9 Improper Inventory Management · API10 Unsafe Consumption of APIs.

**Top 10 for LLM Applications 2026** (https://genai.owasp.org/top-10-for-llm-applications-2026/): LLM01 Prompt Injection · LLM02 Sensitive Information Disclosure · LLM03 Excessive Agency · LLM04 Supply Chain · LLM05 Data and Model Poisoning · LLM06 Unbounded Consumption · LLM07 Misinformation · LLM08 Hidden Context Exposure · LLM09 Vector and Embedding Weaknesses · LLM10 Improper Output Handling.
