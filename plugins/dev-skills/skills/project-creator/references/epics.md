# Epics: work that belongs together ships together

Config `work_unit: epic` (default) groups approved findings into epics. One epic is one branch, one PR, several commits. `work_unit: issue` keeps one PR per issue.

## Build them

1. Collect every report of this run and merge equal causes (`findings.py merge`). The script only joins equal `cause_key`s: read the list for the same cause under two names, align the keys in a copy of the reports, and settle a "disputed" group by opening the code and correcting severity and status in that copy, then merge again. Originals stay as they are. With several audits, build epics once, after the last one.
2. Decide the target structure first (folders, names, shared modules), so no epic undoes another.
3. Group 2 to `epic_max_issues` issues that touch the same area or need each other. Aim for 3–8. A finding alone goes in `single` with the reason.
4. Order: whatever makes the project install and run its tests, only as far as security fixes need it → security → tooling and tests for critical paths → structure → everything else. Formatting the whole repository is its own PR, right after the security epics and before structure.
5. Security findings form one epic with one commit per problem. More than `epic_max_issues`: consecutive epics by area (open access first, then accounts, then hardening). A flaw leaves it only when it is urgent and cannot wait.
6. Suspected findings enter an epic with "reproduce it first" as the first acceptance criterion, or go to `deferred`. Findings that depend on an audit not done yet go to `deferred` as "waiting for <audit>".
7. Anything the owner may want to revert alone goes in a different epic: a squash merge reverts the epic as a whole.

## Prove they fit

Write `<report>/epics.json`:

```json
{
  "epics": [
    {"id": "E1", "title": "Make invoices correct", "touches": ["src/billing"], "contracts": ["db:invoices"], "after": [],
     "issues": [{"title": "Round once, at the end", "findings": ["CA-D2-rounding"]}, {"title": "Number without gaps", "findings": ["CA-B1-numbering"]}]}
  ],
  "single": [{"id": "S1", "findings": ["RA-docs-readme"], "touches": ["README.md"], "why": "unrelated one-line fix"}],
  "deferred": {"CA-N2-abbreviations": "owner chose to leave it"}
}
```

`python3 -B <skill-dir>/scripts/gates.py epics <report>/epics.json --findings <report>/merged.json --repo .` fails when a finding is lost or repeated, two unordered epics change the same path or contract, an epic comes before one its findings depend on, dependencies form a cycle, or an epic is too large. Fix the plan, never the check. The script needs `capabilities.json`, `findings.py` and `devskills.py` beside it.

New projects use their backlog IDs (`PC-…`) as findings and run the gate without `--findings`. Gates that need code to prove anything (coverage, unused code, tests) go in the same issue as the first small module.

`touches` includes manifests, lockfiles, test setup and workflows the work will need.

## Publish after approval

Show one table: epic, issues, what changes for users, touches, after, risk. Then per issues.md create the epic as a parent issue (`type` of its main work, label `epic` if approved) and each issue as a native sub-issue, or a checklist in the parent when sub-issues are unavailable. The parent body holds outcome, order, touched paths and contracts, and the line `<!-- dev-skills:epic E1 -->`. Security detail stays in the private channel (issues.md §6).

## When epics already exist

Read open epics before proposing new ones: GitHub issues with a `dev-skills:epic` line, or `.dev-skills/backlog/` without a remote.

| Case | Action |
|---|---|
| Same cause already tracked | Add the new evidence to that issue |
| Related, epic not started | Add an issue to that epic, within the limit |
| Epic already on a branch | Put it in a following epic with `after` |
| Contradicts an open epic | Stop and ask the owner |

After each merge, re-read the remaining epics: close what the merge already solved, update paths that moved, and ask before changing an approved decision.
