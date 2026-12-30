# Security review checklist

Language-neutral. Map each item to the stack's own APIs, using the research from step 2. Mark each area reviewed / not applicable / not reviewed (and why) in `coverage.md`.

## Authentication and sessions

- Login, signup, password reset, email change, MFA: bypasses, user enumeration, missing rate limits or lockout.
- Password storage: argon2id / bcrypt / scrypt with sane cost; no fast hashes, no reversible encryption.
- JWT/OIDC: signature verified with a fixed algorithm list (no `none`, no HS/RS confusion), `iss`, `aud`, `exp`, `nbf` checked, keys rotated, no secrets in the payload.
- Refresh tokens: rotation, reuse detection, revocation on logout and password change.
- Sessions: regenerated on login (fixation), invalidated on logout, idle and absolute timeouts, Redis/session store not exposed.
- Cookies: `HttpOnly`, `Secure`, `SameSite`, scoped domain and path, `__Host-` prefix where possible.

## Authorization

- Every route, resolver, WebSocket handler, background job and internal API enforces authorization server-side.
- Ownership checks on every object ID (IDOR/BOLA), including nested resources and bulk endpoints.
- Role checks centralised and consistent; no client-trusted role or tenant fields.
- Tenant isolation in every query (missing `tenantId` filter, cross-tenant joins, caches keyed without tenant).
- Admin and debug endpoints not reachable without admin rights; not enabled in production builds.
- Mass assignment: writable fields whitelisted (`role`, `isAdmin`, `ownerId`, `price`, `balance` never writable by users).

## Injection and input handling

- SQL/ORM: raw queries built by string concatenation, the ORM's raw-query and raw-fragment escape hatches, unsafe `ORDER BY`/column names from input.
- NoSQL operator injection (`{"$gt": ""}`), LDAP, XPath.
- Command injection: process execution through a shell, user input in command strings or arguments.
- Template injection (server-side templates rendering user input), dynamic code evaluation of any kind.
- Path traversal in uploads, downloads, static serving, archive extraction (zip slip).
- SSRF: URLs fetched from user input, webhooks, image proxies, PDF renderers; internal IP and metadata endpoints (169.254.169.254) blocked; redirects followed safely.
- Unsafe deserialization: native object serialization formats and unsafe YAML/XML loaders fed with untrusted data.
- XML: external entities disabled.
- Object/prototype pollution and mass merge of user objects (special keys such as `__proto__`/`constructor` in dynamic languages).
- Regular expressions vulnerable to catastrophic backtracking on user input (ReDoS).
- Runtime validation at every trust boundary.

## Web

- XSS: the framework's raw-HTML escape hatches, direct DOM HTML writes, unescaped templates, markdown rendering without sanitizing, URLs with `javascript:`.
- CSRF on cookie-authenticated state-changing requests.
- CORS: no reflected origin with credentials, no `*` with credentials, explicit allowlist.
- Open redirects in login/logout/`next` parameters.
- Security headers: CSP, `X-Content-Type-Options`, `Referrer-Policy`, `frame-ancestors`/`X-Frame-Options`, HSTS (at the edge).
- Cache: authenticated responses not cached publicly; cache keys include auth/tenant; no cache poisoning through unkeyed headers.
- Proxy trust configured correctly so IP-based rate limits and `Secure` cookies work.

## Business logic

- Race conditions on balances, stock, coupons, votes, one-time actions (missing transactions, row locks or unique constraints).
- Idempotency of payments and webhooks; webhook signatures verified with constant-time compare and timestamp tolerance.
- State machine skips (paying for an order in the wrong state, reusing an expired token).
- Client-supplied prices, totals, discounts or quantities trusted by the server; integer overflow, negative values, rounding.
- Rate limits and quotas on expensive or abusable operations.

## Resource limits and abuse

- Body, field, file, row and nesting limits enforced before buffering, parsing or storing, at the proxy and in the app; the framework's own body limits checked at the installed version.
- Work per request bounded: pairwise comparison, sorting, fuzzy search, regex over remote or user text, image and archive decoding, unbounded queries, synchronous CPU work on a single-threaded runtime.
- Exemptions from rate limits (assets, image optimizers, internal fetches, health routes) cannot trigger expensive work.
- Limit keys cannot be forged (client IP headers, ended or unrelated signed cookies), evicted by flooding, or shared so one person blocks others.
- Connections and locks: no second pooled connection while holding a lock; timeouts on both.
- Outbound calls: global cap, back-off, cache of misses, timeout and response size limit.
- Shared caches and catalogues: the key includes everything that changes the result; one user cannot change what others see.
- Audit logs and mail: user-controlled text bounded, volume limited.

## Account recovery

- Links bound to user, purpose, address and state at issue time, single use, and ended by email, password or role change and by a newer link.
- Privileges are never derived from an address that was not proven by the current holder.
- Admin-issued recovery ends when the issuer loses the role.

## Data and cryptography

- Secrets in code, configs, Docker layers, CI logs, frontend bundles, Git history.
- Sensitive data in logs, error messages, URLs, analytics, caches, API responses (over-fetching).
- Error handlers leaking stack traces or SQL in production.
- Crypto: no custom crypto, no ECB, no static IVs, a cryptographically secure random source for tokens (never the general-purpose random function), constant-time compares for secrets.
- File uploads: type checked by content, size limits, stored outside web root or in object storage with safe names, no execution.
- Personal data: retention, access scope, encryption at rest where required.

## Supply chain and CI/CD

- Known vulnerable dependencies and whether the vulnerable code is reachable.
- Install-time scripts of unfamiliar packages; typosquats; dependency confusion with internal package names.
- Lockfile committed and consistent with the manifest.
- GitHub Actions: `permissions` least privilege, third-party actions pinned by SHA, `pull_request_target` with checkout of untrusted code, script injection via `${{ github.event.* }}` in `run:`, secrets available to forks.

## Infrastructure

- Docker: non-root user, minimal and pinned base image, no secrets in build args or layers, `.dockerignore`, read-only filesystem where possible, no `--privileged`, no extra capabilities, healthchecks.
- Compose/Kubernetes: databases, Redis and admin UIs not published on `0.0.0.0`; Redis with auth; network segmentation; resource limits.
- TLS termination, HTTP→HTTPS redirect, reverse proxy headers and body size limits.
- Backups: encrypted, access restricted.

## LLM, agents, MCP (if present)

- Prompt injection from user content, retrieved documents, web pages and tool output reaching tool calls.
- Tool authorization: what the model can do on behalf of whom; destructive tools behind confirmation.
- Data exfiltration through tool calls, links or rendered markdown images.
- Tenant isolation in retrieval indexes and conversation memory.
- Secrets or system prompts exposed to the model or to users.

## Defensive control evidence by layer

For each applicable row record control owner, exact installed or deployed version, configuration evidence, vendor guidance, regression expectation and unknowns. Separate code, deployment and infrastructure conclusions. Compare lockfiles with runtime manifests, OS vendor backports, base image digest and proxy build. Never extrapolate production state from a repository default.

| Control | Evidence to request |
|---|---|
| HTTP/2 Rapid Reset | Edge and origin vendor patch status and resource policies |
| Authentication input and cache | Explicit length contract without silent truncation, consistent identity keys and revocation invalidation |
| SAML | Maintained library validates signed assertion, audience, destination and validity before identity mapping |
| OAuth and OIDC | Issuer and subject binding, explicit reauthentication for account linking, no email-only merge |
| GraphQL | Combined operation cost budgets including aliases, batches, depth and result sizes |
| MFA | Atomic single-use verification, expiration and concurrency regression tests |
| Regex | Bounded inputs and predictable runtime guarantees |
| JWT | Fixed algorithm policy and complete issuer, audience, time and purpose validation |
| Request smuggling prevention | Supported proxy and origin parsers, consistent framing and rejection policy |
| Cache isolation | Trusted key inputs, private response directives and principal separation |
| Client IP | Known proxy chain owns forwarded metadata |
| PostgreSQL | Effective role, RLS policy, view privileges and isolation tests under application roles |
| Token generation | Platform secure random APIs and established token libraries |
| Timing privacy | Library comparisons and consistent outward authentication responses |
| Encryption | Supported authenticated encryption APIs and uniform failure handling under vendor guidance |
| Prototype safety | Schema-limited object updates and safe dictionary handling |
| Server templates | Trusted templates with data-only parameters |
| XML | External resource resolution disabled |
| WebSockets | Approved origins, authorization and session invalidation through connection lifetime |
| Unicode identities | Consistent normalization and collision handling across registration, lookup and recovery |

Cross-reference [OWASP Cheat Sheets](https://cheatsheetseries.owasp.org/), [WSTG](https://owasp.org/www-project-web-security-testing-guide/), [agentic guidance](https://genai.owasp.org/), [CWE](https://cwe.mitre.org/) and [CVSS 4](https://www.first.org/cvss/v4.0/). Use vendor notices specific to the observed deployment. No exploit development, load tests or cryptanalysis.
