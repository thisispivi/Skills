# Scope record

Show this filled in and get an explicit yes before sending any request.

```markdown
Run ID: PT-<YYYYMMDD-HHMM>
Target origin(s): http://127.0.0.1:<port>  (exact scheme, host, port; nothing else)
Started from: <command> at revision <sha>
Isolation: loopback bind / container network <name>; outbound to third parties: blocked | mocked | disabled
Data: disposable database <name>, seeded by <command>; reset plan: <command>
Test accounts: <role> → from <seed/fixture file> (values not printed)
Allowed classes: smoke · passive · authz · session · input-validation · business-rules · rate-limit · active-scan (only if separately approved)
Excluded: <routes, features, endpoints>
Limits: max <N> requests/minute, <M> total, stop after <T> minutes
Stop conditions: redirect or request to another host, real data, 5xx storm or crash, scope doubt
Owner approval: <yes, date>
```

## Safe test classes

| Class | Examples | Never |
|-------|----------|-------|
| smoke | each role loads its main pages and API calls | — |
| passive | headers (CSP, HSTS when HTTPS, frame options, content type), cookie flags, CORS policy, verbose errors, exposed debug/admin routes | exploiting what is found |
| authz | user A requests user B's object IDs; lower role calls higher-role actions; tenant A reads tenant B | touching data outside the disposable DB |
| session | token reuse after logout, expiry, session ID changes on login, single-use actions can't be replayed, CSRF protection on state-changing requests | stealing or replaying real sessions |
| input-validation | boundary lengths, wrong types, unknown fields, harmless markers for injection/XSS reflection (`dvskl-<random>`), path traversal probes against fixture files | payloads that execute, delete or exfiltrate |
| business-rules | duplicate or concurrent submission creates at most one order; steps can't be skipped or reordered; single-use codes work once | real payments, messages or third-party calls |
| rate-limit | a short burst within the agreed budget against login or expensive endpoints | sustained load, denial of service |
| active-scan | the scanner's active policy against the approved origin, request-capped | without separate approval, outside the origin |

Prefer existing fixture assertions, run through the real local proxy when there is one; record differences from deployment. Assign a request cost to each test before starting.

Record pass, fail or unverified with role, expected result and redacted observation. Separate passive, static, controlled dynamic and active-scan results. This is not a professional penetration test. For anything unsafe, missing or over budget recommend a fixture unit test or vendor configuration review. Never expand scope on retry.
