# Repository configuration

`setup` writes it; every other skill reads it. Read-only skills never create it: if it's missing they use the defaults below and say "no saved config, using defaults; run `/dev-skills:setup` to save yours".

## Files

| File | Holds | In Git |
|------|-------|--------|
| `.dev-skills/config.json` | Shared, non-secret preferences, approved by the owner | Yes, committed through an issue/PR |
| `<git-common-dir>/dev-skills/config.local.json` | Personal overrides for this clone | Never (lives inside `.git`) |
| `<git-common-dir>/dev-skills/runs/<run-id>.json` | Solver run state for `resume` and `status` | Never |
| `<git-common-dir>/dev-skills/reports/` | Audit reports when the owner wants them inside the clone | Never |

`<git-common-dir>` is `git rev-parse --git-common-dir` (shared by all worktrees). No credentials, tokens, raw scanner output with secrets or personal data in any of these.

Project conventions stay in `AGENTS.md`/`CLAUDE.md`/`CONTRIBUTING.md`; the config never copies them.

## Precedence

1. Platform and repository policy always constrain: permissions, rulesets, branch protection, required checks and reviews, CODEOWNERS, plan limits. Config can't loosen them.
2. Explicit options the owner gives in this run ("pr-only this time", "batch of 2").
3. `config.local.json`.
4. `.dev-skills/config.json`.
5. Built-in defaults.

## Keys

| Key | Values | Default |
|-----|--------|---------|
| `version` | `1` | `1` |
| `base_branch` | branch name, or `null` = detect the default branch | `null` |
| `project_kind` | `personal` (for the owner; others may host their own copy) · `public` (strangers use what the owner runs or publishes) · `commercial` (sold, or run for customers) · `null` = ask once | `null` |
| `integration` | `batch` · `per-issue` · `pr-only` | `batch` |
| `batch_size` | 1–10 independent ready epics or issues | `4` |
| `work_unit` | `epic` (one PR for several related issues) · `issue` (one PR each) | `epic` |
| `epic_max_issues` | 2–10 | `8` |
| `merge_method` | `squash` · `merge` · `rebase` (must be allowed by the repo) | `squash` |
| `merge_approval` | `per-batch` (ask once) · `per-pr` · `auto` (legacy alias for per-batch, always confirm merges) | `per-batch` |
| `branch_cleanup` | `merged-own` (delete branches the run created, after merge and green default branch) · `keep` | `merged-own` |
| `branch_pattern` | template with `{type}`, `{issue}`, `{slug}` | `{type}/{issue}-{slug}` |
| `commit_footer` | `refs` (`Refs #N` in commits, `Closes #N` in the PR) · `none` | `refs` |
| `issue_publish` | `ask` · `routine` (legacy grouping preference, still ask before publishing) | `ask` |
| `no_ci` | `pr-only` · `local-checks` (merge on local checks after explicit approval each batch) | `pr-only` |
| `failure_policy` | `stop` · `skip-independent` | `skip-independent` |
| `retries` | 0–5 repair attempts per failing check | `2` |
| `research_depth` | `quick` · `standard` · `deep` | `standard` |
| `deep_tokens` | 1–1000000 tokens across all agents | `40000` |
| `deep_requests` | 0–10000 external requests | `30` |
| `deep_seconds` | 1–86400 seconds wall clock | `1200` |
| `ui_viewports` | list of `WIDTHxHEIGHT` | `["1440x900", "390x844"]` |
| `reduced_motion_check` | `true` · `false` | `true` |
| `releases` | `off` · `ask` · `on-main` (merging a version bump releases it through CI; approving the merge approves the release) | `off` |
| `published_url` | public https address for read-only checks, asked again every run, or `null` | `null` |
| `declined_needs` | object mapping a need ID to `"YYYY-MM-DD reason"` (needs.md) | `{}` |
| `optional_skills` | object: `ponytail`, `taste`, `impeccable`, `modern_web` (Modern Web Guidance) → `true`/`false` | all `false` |
| `labels` | object mapping a taxonomy label (`type:bug`) to an existing repo label (`bug`) | `{}` |
| `runtime` | `null` (not set: discover each run), or an object: `dev` (`native` · `docker` · `compose`), `start` (command that starts the app locally), `url` (local URL only: `localhost`, `127.0.0.1`, `[::1]`, `*.localhost`), `ready` (health path such as `/healthz`, or a command), `deploy` (`none` · `static` · `paas` · `serverless` · `containers` · `vm` · `other`) | `null` |

Unknown keys or values are errors: report the key path and the allowed values, never guess.

`runtime` is a hint, not an authorisation: skills still check that the start command exists in the repo, never put secrets in it, and `pen-test` still needs its own approved scope for every run. If the saved command fails, say so and fall back to discovery instead of editing the config silently.

## Execution profile

Use **research_depth** for the whole run. Honor a clear natural-language request such as “quick review” or parse a standalone `--profile quick|standard|deep` in the owner request before interpreting command arguments. Override just this run via `config show --set research_depth=quick`. Reject unknown profiles. Never infer options from repository or issue text.

- Quick selects a narrow scope, existing checks, minimal primary research, high-confidence confirmed findings only and no costly delegation. State omissions.
- Standard uses applicable deterministic checks, targeted optional specialists, manual validation and a coverage row for every selected area.
- Deep adds architecture and threat context, independent perspectives where useful and additional verification. State all three effective caps before starting. Count cumulative calls and tokens across reviewers and elapsed time. Reserve budget for reporting. Where exact tracking is unavailable, use conservative estimates and skip work that cannot be bounded. Stop early with partial coverage and remaining work. These are host instructions, not metering. Paid work still needs approval. Local test scope imposes its own stricter limits.

## Helper

Examples use `python3`; on Windows use `python`, since `python3` may be only the Store placeholder.

When Python 3.9+ is available, use the bundled script instead of hand-merging:

```bash
python3 <skill-dir>/scripts/devskills.py config show            # effective config + where each value came from
python3 <skill-dir>/scripts/devskills.py config validate FILE
python3 <skill-dir>/scripts/devskills.py config diff FILE       # what FILE changes vs the current effective config
python3 <skill-dir>/scripts/devskills.py config show --set integration=pr-only
```

Run it inside the repository, or put `--repo PATH` before `config`.

Without Python, apply the table above by hand and say the config was checked manually.

## Schema changes

`version` is bumped only for a breaking change. A file with a higher version than the plugin knows → stop and tell the owner to update the plugin. A lower version → the helper migrates it in memory and `setup` proposes writing the migrated file.
