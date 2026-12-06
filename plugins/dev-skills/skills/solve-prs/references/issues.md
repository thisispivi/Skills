# Writing GitHub issues

Used by every research skill to hand findings over, and by `solve-issues`.

## 1. Shape the items

1. `gh issue list --state all --limit 200 --json number,title,state,labels`, and search each item (`gh issue list --state all --search "<keywords>"`). Already tracked → link it, don't duplicate; reopen only if it's clearly the same problem back.
2. Group items that share a root cause and are fixed and verified together. Split items that can be reviewed or reverted on their own: one issue → one branch → one PR.
3. Order: broken behaviour and accessibility blockers → security → performance → inconsistencies in shared code → features and polish. Note dependencies.
4. Mark which skill applies it:
   - `code-refactor` when behaviour stays the same (structure, renames, patterns, duplication, dead code, hardcoded values, hand-rolled code replaced by a library);
   - `solve-issues` for everything else (bugs, features, validation, dependency fixes, docs, UX, security).

## 2. Security items in a public repository

No exploit details in public issues. Offer: (a) a private security advisory (recommended), (b) a public issue with a vague title and no reproduction, (c) fix directly without an issue.

## 3. Create

`gh issue create --title "<specific, actionable title>" --body-file <file>`, with existing labels only (`gh label list`; ask before creating labels). Body:

```markdown
## Problem
What happens, where (files, routes, components), who is affected and how badly.

## Decision
What was chosen and why, with sources: the exact convention, pattern, library and version, or tool.
The skill that applies this issue won't research again, so this must be complete.

## Plan
Short implementation outline. Migration, accessibility or security notes if relevant.

## Acceptance criteria
- [ ] Observable, testable statements.

## Verification
Commands, tests or manual steps that prove it.

## Meta
Applied by: code-refactor | solve-issues. Priority: high / medium / low and why. Depends on: #N or none.
```

Plain, specific language, no AI mentions (see rules.md).
