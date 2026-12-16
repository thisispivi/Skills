# Research: what the repo has, then what current sources say

Research skills (`plan`, `project-creator`, the audits, `feature-ideas`, `setup`) run this loop for every area they decide on. `solver` doesn't re-research approved decisions: it reads official docs for the approved version, release notes and fresh advisories only to implement correctly. If that reading would change the agreed technology, scope, behaviour, security policy or architecture, the item goes back to `needs-decision`.

No language, framework or tool is assumed. Everything below is discovered.

## 1. Read what the repo already offers

- **Stack**: languages and versions, frameworks, runtime, package manager (from the lockfile), build tool, test runner, formatter, linter, type checker, CI, container and deploy files. Read manifests and configs, not just the README. Use installed versions, not "latest".
- **Installed libraries** and what each is used for. An installed library is the first candidate for a new need.
- **Written conventions**, in order of authority: `AGENTS.md`/`CLAUDE.md`, `CONTRIBUTING.md`, `docs/` (architecture, ADRs), linter/formatter/compiler configs, `.editorconfig`.
- **Unwritten conventions**: what most of the code does. Count, don't guess: "34 of 40 files use kebab-case".
- **Commands** that define "done" (see checks.md).

## 2. Search current sources

Research the specific question (the feature, the bug class, the tool), not just the general stack.

1. Official docs, standards, release notes, package registries, security advisories and upstream repositories first; then maintainers' writing and mature real projects (including any the owner nominates); then community experience. Ignore content farms and anything older than the installed major version.
2. For a meaningful decision compare at least two viable options, including "keep what we have" or the standard library. A trivial choice needs one authoritative source; don't pad.
3. For a tool or library: maintenance (last release, recent commits, answered issues), security responsiveness and open advisories, license, compatibility with installed versions, size/performance on the relevant workload, operating cost, accessibility, reversibility. Stars and downloads are weak signals. Take numbers from the registry or repository page; never invent them.
4. If performance would change the decision, run a small representative benchmark and report environment, workload and limits.

**Depth** (config `research_depth`): `quick` = official docs for the question only; `standard` = the above; `deep` = also issue trackers, real-project comparisons, a spike when useful. Depth never skips verification a decision needs.

Without web access: say what couldn't be verified and defer consequential decisions. Never simulate research. Never paste proprietary code, secrets or user data into external tools.

## 3. Choose

1. **What the repo already uses**, if still reasonable. Consistency beats a marginally better tool.
2. **The most common well-maintained option** for this stack and version.
3. **Something newer or less common**, only with evidence of a clear gain, and only after asking.

When the repo's convention and the researched standard disagree, show both (counts and sources) and ask.

## 4. Research record

Every decision carries, short:

```markdown
**Question**: …
**Options**: A (current) · B · C
**Evidence**: <fact> — <URL> (checked YYYY-MM-DD, applies to vX.Y)
**Inference**: <what you conclude, labelled as such>
**Recommendation**: … because …   **Confidence**: high / medium / low
**Caveats**: what wasn't verified
```

This goes into the issue's "Approved decision" once the owner agrees, so `solver` can apply it without searching again.
