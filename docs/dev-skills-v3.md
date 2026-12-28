# Dev Skills 3.0 guide

Use the [command decision table](../plugins/dev-skills/README.md#which-command) to start. For an existing project, run `/dev-skills:setup`, then an audit. Approve only the issues you want. Give those numbers to `/dev-skills:solver issues 42 57`. Solver owns changes, review, PRs and integration. CI and explicit approval gate merges. Only verified, run-owned branches qualify for cleanup. Use `/dev-skills:status` after interruptions.

## User installation

From a trusted checkout of this repository, with Python 3.9+ and Claude Code 2.1.304 or later on PATH, run the following in a terminal. Use `python3` on macOS/Linux or `py -3` on Windows if needed. The checkout must remain available for the local marketplace.

```sh
python tools/install.py versions
python tools/install.py core --dry-run
python tools/install.py recommended --dry-run
python tools/install.py full --with python --with typescript --dry-run
python tools/install.py recommended --apply
```

All plans default to dry run. Apply asks for the literal word `INSTALL`, refreshes the plan, uses the Claude CLI at user scope and checks registrations. It does not directly write settings, credentials, permissions or hooks. Claude itself records the selected plugins. No automatic updates, uninstalls, replacements or rollbacks. Inspect any partial installation before retrying. The example apply command is optional.

| Selection | Adds when missing |
|---|---|
| core | Local Dev Skills using this checkout as the thisispivi marketplace |
| recommended | Core plus PR Review Toolkit and Claude Code Setup |
| full | Recommended plus CLAUDE.md Management, Frontend Design, Skill Creator and security capability inventory |
| `--with frontend` or `--with development` | Frontend Design or Skill Creator individually |
| `--with python` or `--with typescript` | Pyright or TypeScript LSP if its server already exists |
| `--with security` | Inspect optional scanner availability. Defensive review and approved report handling ship in core. No automatic security hooks or scanner provisioning |

Claude's official GitHub marketplace must already be registered for optional installations. [Lock](../tools/install-lock.json) checks the selected catalog entry and cached file contents, normalizing text line endings. This is a preflight check. The CLI controls actual resolution and subsequent updates. The trusted local checkout supplies core. For reproducibility record its commit, review any dirty files and keep the official marketplace at the reviewed revision. No guarantee against concurrent marketplace changes. An existing marketplace at another path is preserved. Use its normal update process only after separately reviewing the diff. Re-run versions, then restart Claude and confirm effective tools. A missing or mismatched official cache blocks that plan. Try core alone.

Duplicate detection uses plugin IDs across CLI scopes and marketplaces including synced registrations, plus visible user and current-project skill, command and local plugin folders. Disabled copies are retained. For project-only or session-sideloaded plugins invisible from this checkout, inspect the target session before applying. Different aliases may escape detection. Check same-name overlaps manually. An unavailable binary is skipped. Never grant broad shell access to make a reviewer work.

Review the registry, source revision, license, manifest, scripts, hooks, external endpoints and developer permissions before promoting a lock change. Recompute the catalog entry SHA-256 over Python `json.dumps(entry, sort_keys=True).encode()` and directory hash using `tools/install.py`'s fingerprint after review. If installed, use the [Cisco scanner](https://github.com/cisco-ai-defense/skill-scanner) in approved static-only mode on each candidate skill. Investigate flags manually. Keep model providers and optional telemetry off unless authorized. A matching digest does not assess safety.

## Execution

```json
{
  "version": 1,
  "research_depth": "standard",
  "deep_tokens": 40000,
  "deep_requests": 30,
  "deep_seconds": 1200,
  "optional_skills": {"ponytail": false, "taste": false}
}
```

Use [configuration](../plugins/dev-skills/shared/config.md) for all keys and precedence. Upgrade all hosts before adding deep budget keys to v2 configs. No issue or merge approval carries over from old routine or auto settings. Refresh old inventories. Portable skills work without the installer. Claude-only metadata is stripped in upload ZIPs. Hosts without explicit-only controls must still require the user to invoke pen-test and approve each scope. Helpers need Git and Python. Sync and packaging use Python 3.10+.

| Request | Expected work |
|---|---|
| `/dev-skills:code-audit cleanup src --profile quick` | Existing checks and focused manual confirmation |
| `/dev-skills:ux-audit checkout --profile standard` | Source and rendered journeys, distinct limitations per category |
| `/dev-skills:security-audit auth --profile deep` | STRIDE and requirement-level control evidence within stated limits |

## Integration and responsibility matrix

[Registry](../plugins/dev-skills/scripts/registry.json) lists upstream, license, snapshot, install ID, capability, invocation method, privileges, network, estimated cost, result and fallback. Entries are optional. A revision records a reference point, not certification of every release. [Dispatch rules](../plugins/dev-skills/shared/specialists.md) describe preflight and reuse. No registry entry grants permissions or launches software automatically.

| Owner | Selective inputs | Boundaries |
|---|---|---|
| Code audit | Matt architecture and language, Ponytail, Vercel React, local language tools and PR reviewers | Rubrics and diagnostics, no competing workflow |
| UX audit | Impeccable detector and critique, Emil, Vercel rules, Playwright, axe, Lighthouse | Isolated local app, no edits, field metrics need separate evidence |
| Repository audit | Setup, CLAUDE.md review, actionlint, zizmor, Scorecard and SLSA | Recommendations only, no configuration changes |
| Security audit | Local scanners, CI evidence, vendor guidance, approved Claude Security and Trail of Bits reports | Asks before installing. Scanner hits are leads, private report, no exploitation |
| Pen test | Safe negative tests, ZAP baseline, separately approved active scan | Explicit only, approved local disposable target |
| Solver | Targeted PR reviewers, TDD, property tests, post-patch evidence | Reviewers have no write privileges |
| Maintainers | Plugin Dev, Skill Creator and Cisco scanner | Separate review and evaluation budget |

Host model traffic follows host policy. Installer sources use the local checkout and Claude's official marketplace cache, which Claude may refresh from GitHub. All optional installer entries are Apache-2.0 with no lifecycle hooks at review. Skills and agents can be selected automatically. LSP plugins start local binaries. Skill Creator scripts can run model calls and open a localhost report with Google Fonts. Context7 sends queries to mcp.context7.com. Never send private code or credentials. No automatic Ponytail, Taste, Superpowers, security hooks or secondary orchestration.

## Evidence and troubleshooting

Run helpers from the trusted plugin directory and pass the project path. For example, from this repository root run

```sh
python -B plugins/dev-skills/scripts/inventory.py --repo . --scope "repo-audit CI" --host claude
python -B plugins/dev-skills/scripts/findings.py merge plugins/dev-skills/shared/finding-example.json
```

No external context means no report reuse. Ignored files are excluded, so supply resolved dependency and runtime context separately. Fingerprinting reads nonignored regular files except recognized sensitive paths. Committed, unmodified sensitive files are tracked by their Git hash and counted in `unread`. Modified or untracked ones block reuse. Use a sanitized checkout if secrets may appear elsewhere. Keep metadata private. The helper infers common languages and manifest versions, with manual completion required for other stacks and deployed versions. Missing integrations, uncertain credentials or failed scanners leave named gaps. No rendered app means visual claims remain unverified. Keep raw confidential artifacts out of prompts and public issues. Only manually sanitized reports may enter the grouping helper. Conflicting verdicts require adjudication.

## Evaluation

Run `python -m unittest discover plugins/dev-skills/tests`, `python tools/sync.py`, `python tools/check_skills.py` and strict Claude plugin validation on the marketplace and plugin. Unit tests use local temporary repositories. No model fees.

Generate four synthetic repos under a new path outside the checkout with `python tools/benchmark.py fixtures <new-directory>`. Keep these local. Never install packages, deploy fixtures or publish the sample workflow. Cases 1–4 correspond to UX, code, security and repository audits. Ask respectively about panel accessibility and responsiveness, architecture and test quality, fixture policy evidence, and workflow and agent instructions. Keep the scorer and answer keys out of model context.

Only after cost approval, use isolated sessions with identical model, prompts, files and budgets. Compare bare Claude, this repository at `4ab381879615eab5df78e8fa741e42fe8cfeef09`, v3 alone and v3 with the exact selected specialists. Verify loaded capabilities per session, including the bare arm. Repeat equally and randomize order. Use the same routing cases across revisions. Claude CLI supports `claude plugin eval plugins/dev-skills --runs 1 --ablation with-without --scaffold --no-publish` for paired routing trials after reviewing the scaffold. This command spends tokens and runs a shell script. It does not run the four fixture arms for you.

Blind the grader to arm. Record one JSON array row per trial with arm (`bare`, `v2`, `v3`, `v3-specialists`), case (expected command), route (observed command), hits (distinct matching IDs from TRUTH in tools/benchmark.py), false_positives (unsupported claims), evidence (hits with a correct location and verifiable explanation), regressions (hits with an executable or precise discriminating test), tokens, seconds, unnecessary_calls and interruptions. Use null for unavailable numeric metrics. Adjudicate novel valid findings before scoring. Run `python tools/benchmark.py score <trials.json>` for trial metrics and missing combinations. Retain failures, gaps and variance. Never infer model quality from unit-test success.
