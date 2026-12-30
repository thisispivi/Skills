---
name: audit
description: Complete read-only audit of an existing repository, good or bad, from one command - detects what the project is, chooses the relevant audits (code, security, UX, repository and delivery, legal), shows the plan, runs them one at a time with saved reports, merges findings with the same cause, builds all epics together so they do not collide, and hands approved ones to solver. Changes no code. Use for "audit everything", "full audit", "check my whole repo", "get this repo ready to ship", "what is wrong with this project", "make this repo perfect". Not for one area only (use code-audit, security-audit, ux-audit, repo-audit or legal-audit), a new idea (use project-creator) or fixing issues (use solver).
argument-hint: "[areas to include or skip]"
---

# Full audit

A thin conductor. Each audit keeps its own method; this skill only chooses, orders, merges and groups. Read first: [references/rules.md](references/rules.md), [references/config.md](references/config.md), [references/ask.md](references/ask.md), [references/audit.md](references/audit.md), [references/needs.md](references/needs.md), [references/epics.md](references/epics.md), [references/issues.md](references/issues.md), [references/specialists.md](references/specialists.md).

**Reads** what the audits read. **Changes** nothing. **Creates** epics and issues once, after approval. **Next** `/dev-skills:solver epic <number>`.

Arguments: `$ARGUMENTS`

## 1. Recognise the project

No saved config → continue with defaults and recommend `/dev-skills:setup`. Run `gates.py scan --repo .` for all groups and read the README. State in two lines what the product is, who uses it and what it ships.

| Audit | Runs when |
|---|---|
| `security-audit` | always |
| `code-audit` | there is source code |
| `repo-audit` | always |
| `ux-audit` | tag `ui` and the app can start locally |
| `legal-audit` | people other than the owner use it, it is published or sold, or it handles personal data |

`pen-test` never starts from here: give the exact command to type. Published-site checks need their own yes.

## 2. Show the plan

One message: audits that run, audits skipped with the reason, tools missing on this machine with install commands, what needs starting, and rough size. Ask once for everything the audits would ask separately. Reuse a saved report only under the rules in specialists.md.

## 3. Run one at a time

Order: security, code, repository, UX, legal. Invoke the installed skill of that name. If the host cannot call another skill, read its `SKILL.md` from the sibling folder and follow it; if it is not installed, list that audit as not done. Tell each one it belongs to a wider audit, so it saves its report under `<git-common-dir>/dev-skills/reports/audit-<YYYYMMDD-HHMM>/<skill>/` and stops before creating issues. All must use the same commit; if files changed, say which reports are stale.

After each audit write a short progress line and save state in `progress.json` (audit, status, report path, revision). A stopped audit resumes from there. Never shorten a later audit silently: with too little budget left, stop and say which ones remain.

## 4. Merge

1. `findings.py merge` over all reports; settle disputed groups by opening the code.
2. Merge the needs answers and run `gates.py check` with `--group` listing the groups of the audits that ran. Report the other groups as not audited; without `--group` the check fails on purpose while any audit is missing.
3. Remove repeats between areas (a missing limit seen by code and security is one finding).

## 5. Epics once

Follow epics.md over the merged findings and existing open epics. `gates.py epics` must print `complete`.

## 6. Report

In this order, in plain language: security verdict with its commit; the three things to do first and why; table of epics; table of missing tools and libraries; what was not checked; reports saved. Then ask which epics to create: all, selected, or none.
