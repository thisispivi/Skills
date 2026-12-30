# Dev Skills 4.0: what changed and how it was tested

Tested on 30 December 2026, in Claude Code on Windows. Original plan, in Italian: [dev-skills-v4-piano.md](dev-skills-v4-piano.md).

## In short

- **New project:** describe an idea, get a repository with working code and checks that block mistakes.
- **Existing project:** `/dev-skills:audit` checks everything and groups the problems into epics. `/dev-skills:solver epic N` fixes one epic in one pull request.
- **You no longer need to know which tools exist.** The skill holds a list of 80 needs (formatting, dead code, slow regexes, secrets, money, timeouts…) and 173 tools and libraries. A script refuses an audit that leaves a need unanswered.
- **"Can I deploy?" gets a computed answer:** ready, ready with reservations, or not ready. A scanner that did not run or an entry point nobody reviewed can never become "ready".

## Results

Except for the last row, each test used a fresh agent that followed the skill files and did not know the expected answers. Results were then checked separately.

| Test | Result |
|---|---|
| Security audit of a deliberately bad shop | 22 of 22 planted problems found, all 14 severe ones. Verdict: not ready |
| Code audit of the same shop | 18 of 18 planted problems found, all 3 severe ones. It also found needs missing from our list, now added |
| `audit` with repository and legal checks | 87 merged findings in 11 epics. It found analytics and remote fonts loaded before consent |
| `solver` on an epic of 4 issues | One branch, one commit per issue plus one build fix. 29 of 29 tests pass; on the old code 23 of them fail |
| Security audit of a real app with 25 known problems | 20 of 25 found, including all 8 medium ones. Version 3 had found 1 problem in total |
| Idea to repository | A working command and library, 51 tests, 30 deliberate mistakes each stopped by its check (three repeated by hand). A fresh clone passes |
| `ux-audit` steps on the running shop, 7 visits in a real browser | The home page crashes for a customer with a paid order. Also a request for order `undefined`, a 500 on a wrong share link, no title or language on any page, and sideways scroll on mobile |

The last row was done by the author of the skill, not by a fresh agent. It used a development build and did not measure performance.

No audit changed the repository it read.

### The real app in detail

- The first pass found 16 of 25 and missed two medium ones, because it had accepted its own "this is fine" answers. The audit now needs a **second look** by a fresh reader who tries to disprove them. That raised the result to 20.
- Both passes together also reported problems outside the known 25. One was reproduced with the real library and is new.
- Still missed: 5 low ones (one of them partly covered).
- None of the 25 came from a scanner. Tools are necessary and not enough.
- **This test was not fully independent.** Some checklist rules were written by someone who knew the 25 problems, and an example in the skill resembled one of them. The example has been replaced. The shop tests do not have this flaw, but the shop was written by the same author as the skill.

### What the tests cost

Between about 130,000 and 330,000 tokens per run. A security audit with its second look on a medium-sized app used about 640,000.

## Defects the tests found in the skills

The agents also reported every instruction that failed or was unclear. The main fixes:

- The dependency scan counted as complete when packages were not locked. It is now `partial` and blocks "ready".
- Pages, middleware, re-exported handlers and risky workflow triggers were missing from the entry list.
- A plain Python script was treated as a web server because the repository also had a JavaScript one.
- Epics could be ordered before work they depend on. The script now refuses that.
- Progress inside an epic could not be saved, so a crash would have lost it.
- "Connected" was read as "effective": Semgrep with only language packs let a command injection through. Each gate must now be proven with the mistake it exists for.

These fixes have unit tests where a script changed. The full agent runs were not repeated after them.

## Plan goals

| Goal | Status |
|---|---|
| Removing any basic tool from a good repository is noticed | Reached, automatic test |
| Known medium problems: at least 6 of 8 | Reached: 8, after the second look |
| Planted code problems: at least 80% | Reached: 18 of 18 |
| Every barrier blocks a fake mistake | Reached for JavaScript and TypeScript, on this PC. Not tried in hosted CI |
| Epics without conflicts, one pull request per epic | Epic plan and local branch reached. No real pull request opened |
| A second audit adds to existing epics; an interrupted run resumes | Rules and state tests only, no complete run |
| A merge produces tag, release and image | Tag step tested on a local Git server. Image, npm and GHCR not tested |
| Legal: three kinds of project | One of three (a shop) |
| Codex and Copilot | Not tested |
| False alarms | Not measured |

## Not tested

- Codex, GitHub Copilot and ChatGPT. The skills use the open format they read, but nobody has run them there.
- `pen-test` on a running app, and `ux-audit` by a fresh agent.
- Python, Go, Rust, Java, C# and PHP projects as a whole. Python was covered only by the shop's worker.
- The four new routing tests in `evals/`, because they spend tokens.
- A comparison with Claude working without the skills.
- `legal-audit` prepares a dossier. A lawyer decides.

## Browser support and Modern Web Guidance

Added last, after the agent tests above, so no agent has used them yet. Tried directly on 2026-12-30:

- `modern-web-guidance` 1.0.5 `legacy-scan`, telemetry off, found one item in the bad shop and one in the real app. Both copies stayed unchanged. In the real app it suggested the native `switch` attribute, which only Safari supports. This is why every hit is checked against the supported browsers.
- On a file with two calls that are not widely available, `eslint-plugin-baseline-js` 0.7.8 blocked both and `eslint-plugin-compat` 7.0.2 blocked one.
- With no browser list, `eslint-plugin-compat` also rejected `fetch`, because its default list includes Opera Mini. The list comes first.

The skill is optional and off by default. Its own benchmark reports a gain from 55% to 92% with Claude Code. We did not verify that number.

## Check it yourself

Scripts, needs map, gates and epics:

```powershell
python -m unittest discover plugins/dev-skills/tests
```

Skill files, and whether each recommended tool is still maintained (needs `gh`):

```powershell
python tools/check_skills.py
```

```powershell
python tools/check_tools.py
```

Create the bad shop in a new folder, then run an audit in it. The shop is intentionally insecure: never deploy it.

```powershell
python tools/badshop.py create ../bad-shop
```

Score the report of that audit:

```powershell
python tools/badshop.py score PATH/TO/findings.json --audit security-audit
```

The score matches by file and keywords, so read doubtful matches yourself.

## Tools

The scanners must be installed once. Versions and commands: [tools.md](../plugins/dev-skills/skills/security-audit/references/tools.md). They run on a temporary copy, so the project stays unchanged. Semgrep downloads its rules and OSV-Scanner sends package names and versions to osv.dev. Source code stays on the PC.

A weekly workflow reports recommended tools that were archived or abandoned.
