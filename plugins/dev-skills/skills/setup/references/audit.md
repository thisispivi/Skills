# Audit lifecycle

Used by `code-audit`, `security-audit`, `pen-test`, `ux-audit`, `feature-ideas` and `repo-audit`. Audits change no application code, commit nothing and create no issue without approval.

## Steps

1. **Scope**: what the request names, else the skill's preset question. Depth from config `research_depth` unless the owner says otherwise. Whole repo, a package or a folder.
2. **Reuse**: apply specialists.md before reuse. HEAD alone is insufficient.
3. **Baseline and inventory**: `git status` (note pre-existing changes; nothing may change by the end), stack and conventions (research.md §1), the project's checks in baseline mode (checks.md).
4. **Research** each selected area at the installed versions (research.md).
5. **Checks**: tools already in the repo or on the machine first. New analysis tools: ask once, listing name, source, version and install scope (project-local or container preferred; nothing global). Declined or unavailable → a named coverage gap. Temporary files and browser output go in a scratch folder outside the repo.
6. **Manual validation**: tool output is a lead. Open the code and confirm every finding.
7. **Report** with coverage.
8. **Handoff**.

## Finding fields

| Field | Content |
|-------|---------|
| ID | stable finding ID (issues.md §2) |
| Category | the skill's area code |
| Location | `path:line`, route, component or config key |
| Evidence | trimmed code, counts, command output, screenshot path |
| Impact | who is affected and how, one or two sentences |
| Severity | critical / high / medium / low / info |
| Status | confirmed · suspected · false positive (why) · unverified (what's missing) |
| Recommendation | the decision proposed, with sources |
| Effort, dependencies | `effort:*`, blocked by other findings |
| Verification | how a fix will be proven |

Merge duplicates into one root cause. Behaviour-preserving changes are `type:refactor`; everything else gets its real type.

## Report

- Where: in the conversation for short reports; files under `<git-common-dir>/dev-skills/reports/<skill>-<YYYYMMDD-HHMM>/` or a folder the owner names. Never commit reports of a public repo without asking; never put secrets or personal data in them.
- Start with a findings table (ID, title, severity, status, effort), then details (voice per writing.md), then:
- **Coverage**: what was inspected, what wasn't and why (no access, no browser, tool missing, out of scope). Never imply completeness.
- **Sources**: practice → URL → checked date → applies here?
- **Repo vs standard** disagreements waiting for a decision.

## Handoff

End with a recommendation and ask once:

Only confirmed findings or explicitly chosen proposals qualify. Keep confidential details separate.

1. **Create issues for selected findings** (recommended when there are actionable findings), then stop;
2. create issues and run `solver` on them with an explicit scope (`/dev-skills:solver issues <numbers>`);
3. report only.

Create issues per issues.md. Verify the same worktree state as step 3 before any separately approved local backlog writes. Report those paths separately.
