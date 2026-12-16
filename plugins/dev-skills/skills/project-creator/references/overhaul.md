# Overhaul: rebuilding an existing project

Used when the owner explicitly asks to rebuild, re-platform or rewrite an existing repository or application. The current code is the main input: it defines what users rely on today.

## 1. Inventory what exists (read-only)

- Why the overhaul: the concrete pains (unmaintained framework, end-of-life runtime, performance, hiring, cost, security debt). Each later decision must address at least one.
- Behaviour users rely on: routes, screens, commands, public APIs, file and data formats, integrations, auth and roles, background jobs, configuration and environment variables, emails and notifications. Count, don't guess.
- Data: schemas, volumes, migrations history, retention, who writes what.
- Quality baseline: the project's checks (checks.md) and their results, test coverage of critical journeys, known bugs (open issues), performance numbers where measurable.
- Constraints: uptime expectations, deployment and runtime (config `runtime`), team skills, budget, contracts with external consumers.
- What to drop: features with no users or demand (evidence from issues, analytics if the owner shares them, or the owner's word).

## 2. Research the target

stack.md applies, with "keep the current stack and fix it in place" always one of the options. Add: migration tooling between the old and new stack, compatibility layers, and how mature projects made the same move (official migration guides first).

## 3. Choose a migration strategy

Compare with evidence for this codebase, recommend one, and ask:

| Strategy | Fits when | Main risks |
|----------|-----------|------------|
| Improve in place | the pains are local; the stack is still supported | slow drift if not tracked as issues |
| Incremental replacement (strangler fig: new parts behind the same entry point, route by route or module by module; reference: martinfowler.com/bliki/StranglerFigApplication.html) | the system is in use, can be split by route, module or service boundary, and must keep working | running two stacks for a while; shared data and auth between them |
| Full rewrite, then cutover | small codebase, few users, or the old stack can't coexist with the new one | feature parity gaps, long freeze, big-bang cutover |

## 4. Plan the migration

- **Behaviour spec first**: characterization tests or recorded end-to-end journeys against the current app, so parity is measured, not assumed. These run against both old and new.
- **Parity checklist** from the inventory: each item kept, changed (approved) or dropped (approved).
- **Data**: migration scripts with a dry run on a copy, verification counts, and a rollback path; expand/contract when old and new run together.
- **Cutover**: per slice (incremental) or once (rewrite); feature flags or routing switches; rollback plan; who verifies what after each step.
- **Decommission**: removing old code, routes, dependencies and infrastructure once each slice is verified.

## 5. Backlog

Issue order: behaviour spec and baseline → new foundation → first slice end to end (old part removed for that slice) → remaining slices by risk and value → data migration → decommission. Every slice is a working state; the default branch never holds a half-migrated, broken app. Finding IDs `PC-<area>-<slug>`.
