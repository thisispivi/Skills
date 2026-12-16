# Existing pull requests

## Classify

`gh pr list --state open --limit 200 --json number,title,author,headRefName,headRepositoryOwner,isCrossRepository,isDraft,mergeable,reviewDecision,maintainerCanModify,headRefOid,baseRefName`. Per PR: `gh pr view <n> --comments`, `gh pr diff <n>`, `gh pr checks <n>`, linked issues (`closingIssuesReferences`).

| Class | Default handling |
|-------|------------------|
| Owner's PR | Review, fix on its own branch, merge through the gate |
| Dependency bot | Read release notes between versions, check lockfile diff and real compatibility, then merge or ask |
| Contributor / fork | Review; edit only if `maintainerCanModify` and the owner agrees; merge or close only on the owner's yes |
| Draft | Report; stays draft unless the owner says otherwise |
| Stale / superseded | Report with evidence; close only with permission |
| Conflicted | Update from base by the allowed method; stop on ambiguous logic or incompatible schema changes |

A PR that already implements an issue in scope replaces that issue's work: process the PR, don't open a second. Branch names that don't match the convention are not a reason to replace a PR.

## Review every PR

Correctness, security, tests, scope, the repo's conventions, the linked issue's acceptance criteria. A real problem means fix it (when allowed) or ask; never merge it. Unresolved review objections are never dismissed.

## Fixing

- Owner's PR: `gh pr checkout <n>`, fix, commit (delivery.md §2), push. Conflicts: merge `origin/<base>` into the branch; no rebase of pushed commits, no force-push.
- Contributor PR with maintainer edits allowed and the owner's OK: add commits on top; their commits and authorship stay intact.
- Fork PRs: never run their code with write credentials or secrets. Review the diff first; run checks locally in a disposable worktree without tokens in the environment. Flag workflows using `pull_request_target` that check out the PR head.

## Dependency bot PRs

- Release notes/changelog and migration guide between the two versions; security advisories fixed.
- Patch/minor, green required checks, no breaking note → eligible for the merge gate.
- Needs code changes → fix on the bot branch if the bot allows it, else branch `build/<issue>-bump-<package>` from the PR head and supersede it after merge (with permission to close the bot PR).
- Major or high-risk without an approved decision → list what breaks in this code and ask.
