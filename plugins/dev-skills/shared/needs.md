# Needs: the owner never has to remember a tool

Start from what a project needs, never from the tools you happen to recall. `scripts/capabilities.json` lists each need, when it applies, candidate tools per language and the gate that should enforce it. `scripts/gates.py` (with `findings.py` and `devskills.py`) reads the repository and refuses an audit with an empty box.

## Run

```bash
python3 -B <skill-dir>/scripts/gates.py scan --repo . --group code,library,data > <report>/needs.json
python3 -B <skill-dir>/scripts/gates.py check <report>/answers.json --repo . --group code,library,data
```

| Command | Groups it answers |
|---|---|
| `code-audit` | `code,library,data` |
| `security-audit` | `security` |
| `ux-audit` | `ui` |
| `repo-audit` | `delivery,docs` |
| `setup tooling`, `project-creator`, `audit` | all (omit `--group`) |

`scan` states are file evidence only: `wired` (a hook, CI job or config really uses it), `installed-not-enforced`, `absent`, `not-applicable` (already answered for you). A focused audit answers only the groups in its scope and says so.

## Answer every applicable need

```json
{
  "needs": {
    "unused-code/js": {"answer": "covered", "tool": "knip", "proof": "CI job lint runs knip; a fake unused export made it exit 1"},
    "slow-regex/js": {"answer": "missing", "proposal": "eslint-plugin-regexp", "why": "parser.ts builds six regexes over remote HTML"},
    "tests/js": {"answer": "misconfigured", "tool": "vitest", "problem": "script exists, no gate calls it"},
    "links/md": {"answer": "declined"},
    "dates/js": {"answer": "not-applicable", "reason": "no date arithmetic in the code"}
  },
  "sources": ["https://…", "https://…"]
}
```

- **covered** needs proof that the gate blocks something, not that a package is listed. If enforcement lives outside the files (platform secret scanning), add `outside` and say where you saw it.
- **configured** is for a gate you read but did not provoke (`tool`, `evidence`). Prefer it to a guess; the report lists these as unproven.
- `wired` says a tool is connected, not that it catches anything. In our test Semgrep with only the language packs let `exec("ls " + name)` through, while `p/default` blocked it: prove each gate with the mistake it exists for.
- Release wait against an urgent fix: shorten the wait for that one package only, and write down why and until when.
- Browser support: the owner chooses the supported browsers first. Without a list, tools fall back to one that includes Opera Mini and even `fetch` fails. `baseline widely available` is a good default. With Baseline targets prefer `eslint-plugin-baseline-js`. With a custom browser list use `eslint-plugin-compat`, which misses some methods such as `navigator.share`.
- A hook that needs a program outside the package manager fails with the install command when it is missing; it never skips silently.
- **missing** names one tool, the real problem it would catch in this repository and its gate. Library needs ask a different question: which delicate part is handwritten or absent? "Not needed" is a valid answer with a reason.
- **declined** counts only when the owner saved it in config `declined_needs` with date and reason. Never propose it again; mention it in one line.
- One tool per need. Keep what the repository already uses when it works. Level A needs are optional: raise them only with a specific reason.

`check` must print `complete` before the report may call itself complete. Otherwise the report is partial and lists the gaps.

## Look for what the map does not know

Every standard or deep run, search at least two of these at the installed versions and list the URLs in `sources`: official framework and language docs, the [static-analysis catalogue](https://github.com/analysis-tools-dev/static-analysis), CI of mature projects with the same stack, release notes of tools already installed. No single source is enough: that catalogue has Vulture but not Knip. Report a new need under "Needs missing from the map" so the maintainer can add it.

## Present

One table for the owner: need, current state, proposal, level, gate. Offer: all, base only, or pick. Missing base needs become findings; related ones become one epic (epics.md), not twenty issues.

Without Python, walk `capabilities.json` by hand, answer every row and state that no script checked it.
