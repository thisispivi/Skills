# dev-skills 2.0: design proposal

Status: approved 2026-12-16 and implemented in #6. Baseline revision `61f174d`. Owner decisions: old skill names removed and documented; only `pen-test` is explicit-only; delivered as issue + branch + PR; routing evals written and run once.

## 1. What the audit found

| # | Finding | Evidence |
|---|---------|----------|
| F1 | Two skills load with **no frontmatter at all**: an unquoted `: ` inside `description` breaks YAML, so Claude Code drops name and description silently. | `claude plugin validate plugins/dev-skills` → "Validation failed" on `skills/code-refactor/SKILL.md` and `skills/solve-issues/SKILL.md`. The root marketplace check passes, which is why it went unnoticed. |
| F2 | No CI besides release. Nothing validates manifests, frontmatter or that generated copies are in sync on PRs. | `.github/workflows/release.yml` only; the sync diff check runs at tag time. |
| F3 | Four overlapping execute skills; `ship` merges every change immediately and then deletes **every** non-main branch. | `skills/ship/SKILL.md` §6–7 ("only main remains"), `skills/solve-prs/SKILL.md` ("non-conforming branch name → new PR, close the old one"). |
| F4 | `solve-prs` replaces the owner's PRs only to rename the branch. | `skills/solve-prs/SKILL.md` §2. Conflicts with the brief. |
| F5 | Comment rule conflict: shared writing rule says "comments explain why"; you want no new inline comments. Ponytail (active in this session) asks for `ponytail:`/`shortcut:` comments. | `shared/writing.md` (Voice), `skills/code-refactor/SKILL.md` §3, Ponytail README FAQ. |
| F6 | Every shared file is copied into every skill (5 × 9), relevant or not. | `tools/sync.py` lines 19–32. |
| F7 | No persisted preferences, no resumable state, no status command, no pen-test, no repo-health audit, no greenfield creator, no planning entry. | Skill list. |
| F8 | Issue handoff exists (`shared/issues.md`) but uses a free-text "Applied by" line, no taxonomy, no dependency links, no stable finding IDs for idempotent re-audits. | `shared/issues.md` §3. |
| F9 | Repo state: public, no branch protection, no rulesets, no issues/PRs, squash/merge/rebase all allowed, auto-delete off, default labels only. | `gh repo view`, `gh api …/rulesets` → 0, protection → 404. |

Worth keeping (moved, not rewritten): stack detection and the research loop, 16 code-audit focus areas and presets, security report format and finding statuses, real-browser UX walk and motion system, baseline-vs-verify checks table, authorship check, ask-in-one-batch rule, sync + per-skill ZIPs, travel plugin untouched.

## 2. Platform facts this design depends on (verified)

| Fact | Source |
|------|--------|
| Plugin skills run as `/dev-skills:<name>`; arguments arrive as `$ARGUMENTS` / `$0…`; `argument-hint` gives autocomplete. | code.claude.com/docs/en/skills |
| `disable-model-invocation: true` makes a skill explicit-only; Claude Code ignores unknown fields; the portable spec allows only `name, description, license, compatibility, metadata, allowed-tools`. | code.claude.com/docs/en/skills, agentskills.io/specification |
| No alias or redirect mechanism for renamed plugin skills. | code.claude.com/docs/en/skills, …/plugins-reference |
| `${CLAUDE_PLUGIN_ROOT}` / `${CLAUDE_SKILL_DIR}` are substituted in skill Markdown (Claude Code only), so portable ZIPs still need self-contained copies. | code.claude.com/docs/en/plugins-reference |
| Description ≤ 1024 chars (portable), listing truncates at 1536 (Claude Code); SKILL.md under 500 lines. | both specs |
| `claude plugin validate --strict` for CI; `claude plugin eval` runs `evals/**/case.yaml` against a plugin with an ablation arm. | local `claude` 2.1.304 `--help` |
| `gh` 2.106: `gh pr merge --match-head-commit SHA`, `gh pr checks --required --watch`, `gh issue create --type/--parent`. | local `gh --help` |
| Ponytail: MIT, `ponytail@ponytail`, lifecycle hooks, session-wide. Taste: MIT, `taste-skill@taste-skill` or `design-taste-frontend`, needs Node 22+ and Chrome, has a Stop-hook gate, aimed at company websites. | github.com/DietrichGebert/ponytail, github.com/Leonxlnx/taste-skill |

## 3. Command surface (current → proposed)

| Old | New | Notes |
|-----|-----|-------|
| `repo-setup` | `setup` | Adds config interview, capability discovery, `show/edit/reset`. Tooling/agent setup stays, but changes go through issues. |
| — | `project-creator` | New. Greenfield discovery → research → design direction → bootstrap backlog → solver. |
| — | `plan` | New. Any feature/bug/refactor request → researched, approved issue(s). Lightweight path for tiny fixes. |
| `code-audit` | `code-audit` | Kept. 16 areas + R1 performance, R2 reliability, R3 test depth, R4 API contracts = 20, with matching presets. |
| `security-audit` | `security-audit` | Kept. Static/config/supply chain only. |
| — | `pen-test` | New. Local, scoped, passive-by-default dynamic testing. Explicit-only. |
| `ux-audit` | `ux-audit` | Kept. Adds Web Vitals, zoom, i18n/dark-mode checks; Taste optional. |
| `feature-ideas` | `feature-ideas` | Kept. Adds "do nothing" and removal candidates. |
| — | `repo-audit` | New. Repo/CI/release/ops health (Scorecard/SLSA as reference). |
| `solve-issues`, `solve-prs`, `code-refactor`, `ship` | `solver` | One executor: `issue N`, `issues N M`, `issues all`, `pr N`, `prs all`, `all`, `resume`, `merge`, `review`. Refactor, PR handling and delivery become its reference procedures. |
| — | `status` | New. Read-only: effective config, batch state, CI, blockers, next command. |

11 skills (from 9). No `audit all` skill: `code-audit` gets an `all` preset note pointing at the others. Plugin version → `2.0.0` (breaking).

## 4. Layout

```text
plugins/dev-skills/
  shared/       rules, config, research, ask, issues, audit, checks, writing (copied only where named)
  scripts/      devskills.py: config validate/show/diff, run state new/set/show (stdlib only)
  skills/<11>/  SKILL.md + own references: code-audit, security-audit, ux-audit, repo-audit checklists;
                pen-test scope; setup tooling; project-creator product/stack/design;
                solver delivery, state, prs, refactor, kinds
  tests/        unittest for devskills.py
  evals/        routing cases for `claude plugin eval`
tools/check_skills.py   frontmatter and link checks for every plugin's skills
.github/workflows/check.yml   sync, skill checks and tests on every PR
```

Delivery rules live in `skills/solver/references/delivery.md`: only the solver needs them.

`tools/sync.py`: copy a shared file into a skill only if its SKILL.md (or its own references) links `references/<file>`; `scripts/` copied only into skills that call it. Travel keeps today's behaviour (all its skills already link what they use; verified with grep). CI re-runs sync and fails on any diff. Zips drop `argument-hint` and `disable-model-invocation`, which portable hosts don't accept.

## 5. Configuration

- Shared, committed after approval: `.dev-skills/config.json` with `"version": 1`. Host-neutral path so Codex/ChatGPT users get the same file.
- Local overrides and run state: `$(git rev-parse --git-common-dir)/dev-skills/` (`config.local.json`, `runs/<run-id>.json`). Never committed, shared by worktrees, no `.gitignore` edit needed.
- Precedence: platform and repo policy (rulesets, required reviews, permissions) constrain everything → explicit options in this run → local overrides → shared config → built-in defaults. Unknown keys and bad values rejected with the key path and allowed values.
- Defaults = the table in the brief (batch integration, size 4, squash, merge approval once per batch, cleanup of verified merged agent-owned branches only, `type/<n>-<slug>` adapted to the repo, Conventional Commits + `Refs #N`, issues drafted then published on approval, strict CI gate, pr-only when no CI, research `standard`, deploy off, Ponytail/Taste off until opted in).
- `devskills.py config validate|show|diff|migrate` makes this testable; without Python the skills read the schema in `config.md` and validate by hand, saying so.

## 6. Solver and batch integration

State machine and per-item flow as in the brief §9. Key mechanics:

- Inventory freezes the batch (issues + PRs, deduped, topo-sorted; cycles reported).
- One writer, one item at a time; dependents wait for the prerequisite's merge **and** its default-branch run.
- Merge gate per PR: refresh base SHA and head SHA → required checks green on that head and PR up to date with base (or merge queue result) → reviews/conversations OK → `gh pr merge --squash --match-head-commit <sha>` → wait for the default-branch run of the resulting SHA → next PR. Any red → stop merging, propose fix-forward or revert issue.
- Existing merge queue used when configured; never enabled or rulesets changed without approval.
- State in `runs/<id>.json`; `resume` re-queries GitHub before any mutation (search by branch/`Refs #N` before creating a PR, by finding ID before creating an issue).
- Cleanup: delete only branches the run created, after merged-PR identity check and green default branch. Nothing else is touched.

## 7. Testing

- Deterministic (CI): `unittest` for config/state helpers, `tools/check_skills.py` (frontmatter, name/folder, description length, links), sync diff. Locally also `claude plugin validate --strict`; CI doesn't install the Claude CLI.
- Scenario evals: `evals/` with routing cases (code vs security audit vs pen-test vs UX; plan vs project-creator; solver issue vs pr; status vs action; malicious issue text). These cost tokens to run.
- Workflow scenarios needing GitHub (batch merge, stale head, resume after crash) are written as step lists and run only against a local temporary git repo, or a disposable test repo you approve.

## 8. Migration

README task table and "old → new" section; removed skill folders deleted in the same change; marketplace and both manifests updated; `CHANGELOG.md` added for dev-skills with the breaking change. No tag pushed.
