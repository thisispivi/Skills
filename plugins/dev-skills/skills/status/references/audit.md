# Audit lifecycle

Used by `audit`, `code-audit`, `security-audit`, `pen-test`, `ux-audit`, `feature-ideas`, `repo-audit` and `legal-audit`. Audits change no application code, commit nothing and create no issue without approval.

## Steps

1. **Version**: run `devskills.py version`. Outdated → say so and let the owner choose between updating first and going on. Unknown → say so and go on.
2. **Scope**: what the request names, else the skill's preset question. Depth from config `research_depth` unless the owner says otherwise. Whole repo, a package or a folder.
3. **Reuse**: apply specialists.md before reuse. HEAD alone is insufficient.
4. **Baseline and inventory**: `git status` (note pre-existing changes; nothing may change by the end), stack and conventions (research.md §1), the project's checks in baseline mode (checks.md).
5. **Research** each selected area at the installed versions (research.md).
6. **Needs**: answer every applicable row of your groups per needs.md (`pen-test`, `feature-ideas` and `legal-audit` have none). An empty row makes the audit partial.
7. **Checks**: tools already in the repo or on the machine first. New analysis tools: ask once, listing name, source, version and install scope (from the official publisher, version pinned). Declined or unavailable → a named coverage gap. Temporary files and browser output go in a scratch folder outside the repo.
8. **Read by journey, not only by file**: follow the main actions from input to stored result and back. Bugs live between files. Ask at each step: no network, huge input, double click, two people at once, a dependency that answers with an error?
9. **Manual validation**: tool output is a lead. Open the code and confirm every finding. Reproduce critical and high ones when a safe local proof exists, otherwise mark them read-only.
10. **Second look**: a fresh context tries to disprove critical and high findings when the host has one.
11. **Report** with coverage.
12. **Still true?**: fetch the base branch and re-check every finding there, plus open issues with the same cause and PRs merged since step 4. Already fixed → drop the finding and offer to close the issue with the commit that fixed it.
13. **Handoff**.

## Proportion

Config `project_kind`, else what the README and this conversation say; still unclear → ask once, with the other questions, before reading code.

| Kind | Leave out unless a concrete harm is shown |
|---|---|
| `personal` | privacy notices, terms, support and incident processes, uptime targets, growth features, scale beyond the owner's use |
| `public` | contracts, paid-plan and customer processes |
| `commercial` | nothing |

Left-out items get one line in coverage, never an issue. The kind never lowers the severity of a security flaw, a data loss or an accessibility failure.

## Finding fields

| Field | Content |
|-------|---------|
| ID | stable finding ID (issues.md §2) |
| Category | the skill's area code (`B1`) or area name |
| Location | `path:line`, route, component or config key |
| Evidence | trimmed code, counts, command output, screenshot path |
| Impact | who is affected and how, one or two sentences |
| Severity | critical / high / medium / low / info |
| Status | confirmed · suspected · false positive (why) · unverified (what's missing) |
| Recommendation | the decision proposed, with sources |
| Effort, dependencies | `effort:*`, blocked by other findings |
| Verification | how a fix will be proven |

Severity assumes the code is reachable. When nothing calls it today, keep that severity, set the status to suspected and say so in the preconditions. Merge duplicates into one root cause. Behaviour-preserving changes are `type:refactor`; everything else gets its real type.

## Report

- Where: in the conversation for short reports; files under `<git-common-dir>/dev-skills/reports/<skill>-<YYYYMMDD-HHMM>/` or a folder the owner names. Never commit reports of a public repo without asking; never put secrets or personal data in them.
- Start with a findings table (ID, title, severity, status, effort), then details (voice per writing.md), then:
- **Coverage**: every top-level folder as read, partly read or not read with the reason; what was inspected, what wasn't and why (no access, no browser, tool missing, out of scope). Never imply completeness.
- **Sources**: practice → URL → checked date → applies here?
- **Repo vs standard** disagreements waiting for a decision.

## Handoff

End with a recommendation and ask once:

Confirmed findings, suspected ones marked "reproduce first" and explicitly chosen proposals qualify. Keep confidential details separate.

1. **Create epics and issues for selected findings** per epics.md (recommended when there are actionable findings), then stop;
2. create them and run `solver` on them with an explicit scope (`/dev-skills:solver issues <numbers>`);
3. report only.

Part of a wider `audit`: save the report and stop, epics come after the last audit. Create issues per issues.md. Verify the same worktree state as step 4 before any separately approved local backlog writes. Report those paths separately.

## Published site

Only the owner's own address from config `published_url` or this conversation, only after a yes in this run, even when it was granted before. Read-only GET and HEAD requests to public pages at human speed: headers, TLS, cookies before consent, redirects, exposed files that should be private. No login, forms, payloads, load, brute force or other hosts. Anything stronger goes to `/dev-skills:pen-test` on a local copy.
