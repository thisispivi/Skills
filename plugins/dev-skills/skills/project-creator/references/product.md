# Product discovery and bootstrap deliverables

## 1. Discovery questions

Ask the ones whose answer changes the design; propose defaults for the rest.

| Topic | Ask about |
|-------|-----------|
| Problem | what hurts today, for whom, how they cope now |
| Users | roles, technical level, devices, accessibility needs, languages |
| Workflows | the 3–5 key journeys, in order of importance |
| MVP | smallest version that proves value; explicit non-goals |
| Platform | web, mobile, desktop, CLI, library, service, combination |
| Data | what is stored, sensitivity, retention, import/export, offline needs |
| Integrations | external APIs, payments, email, identity providers |
| Scale and quality | expected users and traffic, latency, availability, growth horizon |
| Hosting and budget | where it runs, free-tier limits, recurring cost ceiling |
| Team | languages and frameworks the team knows, who maintains it |
| Auth | none, accounts, roles, tenants, SSO (only if relevant) |
| Compliance | privacy law, accessibility law, industry rules, licensing |
| Inspiration | repos or products to follow for architecture, naming or look |

## 2. Deliverables (concise, durable)

- **Product brief**: problem, users, journeys, MVP, non-goals, success measures.
- **Decision table**: decision → options → choice → version → why → source.
- **Architecture**: modules and boundaries, data flow sketch (text diagram), dependency direction; modular monolith unless the problem needs more.
- **Folder tree** with naming conventions and examples, following the framework's own conventions; proportional to the MVP; no empty layers.
- **Contracts and data model** where relevant: schemas as the single source of types.
- **Threat model**: assets, roles, trust boundaries, top risks and controls.
- **Design brief** (graphical): chosen direction, tokens, key screens and states.
- **Testing plan**: unit, integration against disposable services, end-to-end for key journeys, accessibility checks.
- **Budgets**: performance (for example LCP/INP/CLS targets, bundle size, p95 latency), accessibility target, cost.
- **Operations**: environments, deployment and rollback, backups when there's data, logs/metrics only as needed.
- **ADRs** (`docs/adr/NNNN-title.md`: context, options, decision, consequences) for the important decisions only.

## 3. Repository foundation checklist

As applicable, in the first issues: license decision, README with fresh-clone steps, `.gitignore`, `.editorconfig`, runtime version file and lockfile, `.env.example` with fake values validated at startup, one documented dev/check/build workflow, formatter/linter/types/tests, hooks, CI, issue and PR templates, `SECURITY.md`, contributing guide, `AGENTS.md`, changelog/release approach, test fixtures and seeds, local service containers only if justified, deployment/rollback notes.

Done for milestone 1 means: fresh clone → install → checks → build → the real end-to-end happy path all verified. No unrequested cloud provisioning, telemetry, paid accounts or production secrets.
