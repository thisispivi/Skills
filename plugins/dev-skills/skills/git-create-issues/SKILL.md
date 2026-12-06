---
name: git-create-issues
description: Turn a list of problems, findings or requests into well-formed GitHub issues (one per independent change, no duplicates, with acceptance criteria and a verification plan), then implement them one by one through git-ship. Use for "create an issue for each thing", "open issues for these findings", "track this in GitHub", or after an audit skill produced findings the owner wants tracked and fixed.
---

# Create issues, then work them

## Ask, don't guess

Ask (multiple-choice question tool if available, otherwise a short numbered list; recommendation first, one line of evidence, consequence of each option) when:
- the scope of an item is unclear or two readings would lead to different work;
- an item is a product or design decision, not a task;
- items are security vulnerabilities and the repository is public (see step 2);
- new labels or milestones would be created;
- the owner didn't say whether to only create the issues or also implement them.

Don't ask what the repository or `gh` can answer.

## 1. Collect and shape the items

1. Source: the owner's message, an audit report from another skill, or the conversation. If there's no list, ask for one.
2. `gh issue list --state all --limit 200 --json number,title,state,labels` and search each item (`gh issue list --state all --search "<keywords>"`). Already tracked → link it, don't duplicate; reopen only if it's clearly the same bug come back.
3. Group items that share a root cause and would be fixed and verified together. Split items that can be reviewed or reverted on their own.
4. Order: broken behaviour and accessibility blockers → security → performance → inconsistencies in shared code → missing features or polish. Note dependencies between issues.

## 2. Security items in a public repository

Don't put exploit details in public issues. Offer: (a) a private security advisory (`gh api -X POST repos/{owner}/{repo}/security-advisories …`, or the GitHub UI), (b) a public issue with a vague title and no reproduction, (c) fix directly without an issue. Recommend (a).

## 3. Write each issue

`gh issue create --title "<specific, actionable title>" --body-file <file>` with existing labels only (`gh label list`). Body:

```markdown
## Problem
What happens, where (routes / files / components), who is affected and how badly.

## Expected
What should happen instead.

## Plan
Short implementation outline. Accessibility, reduced motion, security or migration notes if relevant.

## Acceptance criteria
- [ ] Observable, testable statements.

## Verification
Commands, tests or manual steps that prove it.

## Depends on
#N, or "none". Priority: high / medium / low and why.
```

Plain, specific language. No mention of Claude, AI or assistants (see `git-ship` rules).

## 4. Implement

Unless the owner asked only for issues: work them in order with the `git-solve-issues` skill, which ships each one through `git-ship` (branch `kind/short-text`, PR with `Closes #N`, green CI, merge, branch cleanup).

## Report

Table: issue number, title, priority, status (created / already existed / skipped and why), PR when implemented.
