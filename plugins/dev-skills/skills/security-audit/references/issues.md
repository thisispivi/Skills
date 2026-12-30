# Issues: the durable handoff

Every change `solver` makes traces to an issue: audits, `plan`, `project-creator` and `feature-ideas` create them after approval; `solver` consumes them. Read-only answers need no issue.

## 1. Shape the items

1. Inventory: `gh issue list --state all --limit 500 --json number,title,state,labels,body` and `gh pr list --state all --limit 200 --json number,title,state,headRefName,body` (paginate further if the repo has more; never truncate silently).
2. Deduplicate: search each item by finding ID and by keywords (`gh issue list --state all --search "<id> in:body"`, then root-cause words). Already tracked → link it. Closed but the same problem is back → propose reopening; never reopen or close without permission.
3. Group by root cause, not by scanner warning or file. Split items that can be reviewed and reverted on their own. An `effort:xl` item usually splits.
4. Group related issues into epics per epics.md unless config `work_unit` is `issue`.
5. Never publish a finding that audit.md "Proportion" leaves out or that the current base already fixes.
6. Order: incidents and broken behaviour → accessibility blockers → security → performance → shared-code inconsistencies → features and polish. Record dependencies.
7. Ready means: outcome, scope, acceptance criteria and the main trade-off are clear and approved. Otherwise label `status:needs-decision` and list the open question.

## 2. Finding IDs (idempotent re-runs)

`<PREFIX>-<area>-<slug>`: prefix `CA` code-audit, `SA` security-audit, `PT` pen-test, `UX` ux-audit, `FI` feature-ideas, `RA` repo-audit, `LA` legal-audit, `PL` plan, `PC` project-creator. Slug = 2–5 words naming the root cause, stable across runs (`CA-D3-unused-date-utils`). Put it in the body as the last line: `<!-- dev-skills:id CA-D3-unused-date-utils -->`.

## 3. Taxonomy

| Axis | Values |
|------|--------|
| Type (exactly one) | `type:bug` `type:enhancement` `type:refactor` `type:security` `type:docs` `type:test` `type:chore` `type:performance` |
| Area (one or more) | `area:frontend` `area:backend` `area:api` `area:database` `area:auth` `area:ux` `area:accessibility` `area:i18n` `area:infra` `area:ci` `area:dependencies` `area:dx` `area:architecture` `area:observability` |
| Priority (one) | `priority:p0` incident/blocker · `priority:p1` high · `priority:p2` normal · `priority:p3` low |
| Effort (one) | `effort:xs` `effort:s` `effort:m` `effort:l` `effort:xl`, relative to this project, no invented hours |
| Risk (optional) | `risk:low` `risk:medium` `risk:high` (blast radius, reversibility) |
| Severity (defects/security) | `severity:critical` `severity:high` `severity:medium` `severity:low` `severity:info` — technical impact, separate from priority |
| Status (only when useful) | `status:needs-decision` `status:ready` `status:blocked` `status:in-progress` `status:needs-review` |

- Reuse existing labels: map equivalents through config `labels` (`type:bug` → `bug`) instead of duplicating. Never rename or delete existing labels.
- Before the first issue, `gh label list --limit 200`; propose the missing labels in one batch; create them only after approval (`gh label create`).
- Native features when the repo has them: issue types (`gh issue create --type`), sub-issues (`--parent`), dependencies (blocked-by relationships through the API, if available on this repo). Otherwise write `Blocked by #N` / `Blocks #N` in the body. Milestone or parent issue only for a coherent initiative.

## 4. Template

Adapt to the repo's issue forms if it has them.

```markdown
## Outcome
What should become true, for whom, and why.

## Current behavior / evidence
Reproduction or research evidence; `path:line` and baseline revision.

## Approved decision
Chosen approach, rejected alternatives, versions, source URLs (from the research record).

## Scope
In scope. Out of scope. Constraints and compatibility requirements.

## Acceptance criteria
- [ ] Observable, independently verifiable behaviour.
- [ ] Failure/edge cases and regression coverage.

## Implementation notes
Likely modules, APIs to reuse, dependency or migration notes. Not a rigid file list.

## Verification
Real project commands, browser/test cases, security or performance checks.

## Dependencies and risk
Blocked by / blocks. Risk, rollback or migration notes. Why this priority and effort.

<!-- dev-skills:id PREFIX-area-slug -->
```

## 5. Publishing

- `issue_publish: ask` (default): show the drafts as a table (title, labels, depends on) and ask: all, selected, none.
- `issue_publish: routine`: group routine drafts and ask for explicit approval before publication. Keep unresolved items as drafts.
- `gh issue create --title "<specific, actionable>" --body-file <file> --label ...`. After creating, re-query by finding ID; on an ambiguous network failure, query before retrying.

## 6. Security items

Keep exploit details, secrets, payloads and private data out of ordinary issues regardless of repository visibility. Offer, in this order: (a) private security advisory (`gh api repos/{owner}/{repo}/security-advisories` or the web form), (b) a redacted public issue with a vague title and no reproduction, details kept in the local report, (c) report only.

## 7. No issue tracker

No remote or issues disabled: after explicit approval write the same template to `.dev-skills/backlog/L<NNN>-<slug>.md` (numbered, committed only with approval). When GitHub becomes available, create the issues and replace `L<NNN>` references with `#N`.
