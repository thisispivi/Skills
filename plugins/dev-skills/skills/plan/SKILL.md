---
name: plan
description: Start here before writing code for any requested change in an existing project - add or build a feature, change behaviour, fix a bug properly, refactor, upgrade a dependency. Reads the code and config, researches the specific feature or problem at the installed versions, compares options including keeping the current approach, asks the material questions once, then drafts GitHub issues with decision, scope, acceptance criteria and dependencies, creates them on approval and hands them to solver. Lightweight path for tiny fixes. Changes no code. Use for "add X", "implement Y", "make Z work like W", "plan this feature", "fix this bug properly", "how should we implement…". Not for a brand-new product or a rebuild of the whole project (use project-creator), broad audits (use the audit skills) or an existing issue number (use solver).
argument-hint: "<what you want changed>"
---

# Plan

Research and decide; record the decision as issues. Read first: [references/rules.md](references/rules.md), [references/config.md](references/config.md), [references/research.md](references/research.md), [references/ask.md](references/ask.md), [references/issues.md](references/issues.md), [references/epics.md](references/epics.md).

**Reads** code, config, issues, PRs, the web. **Changes** nothing in the code. **Creates** issues only after approval. **Next** `/dev-skills:solver issues <numbers>`.

Request: `$ARGUMENTS`

## 1. Size it

- **Tiny** (typo, one-line obvious fix, no behaviour or API decision): skip research, draft one issue with outcome, change, acceptance criterion and verification; ask "create issue and solve it now?" in one question.
- **Normal**: continue below.
- **Actually a new product or app, or a rebuild of the whole project** → `project-creator`. **Actually "what's wrong with the code"** → the matching audit.

## 2. Understand

- What the owner wants and why; who is affected. Ask only what changes the work.
- The current code path: entry points, modules involved, existing similar features, tests, public contracts touched. Reproduce bugs and record evidence (`path:line`, revision).
- Existing issues and PRs on the same topic (issues.md §1): extend or link instead of duplicating.

## 3. Research the specific question

research.md at config `research_depth`: the feature or problem itself at the installed versions (official docs, how mature projects solve it, known pitfalls), not just the stack. For each real decision compare at least two options including the current approach or the standard library. For browser UI include the native feature, its support in the project's browsers and its fallback (Modern Web Guidance when `modern_web` is enabled, otherwise MDN and Baseline). Security, accessibility, migration and performance implications where relevant. Write a research record per decision.

## 4. Decide with the owner

One batch of questions: each decision with the recommended option first, evidence and consequence. Behaviour, API or schema changes, new dependencies and trade-offs are always the owner's. Record the answers.

## 5. Draft issues

Split into independently reviewable issues, grouped in an epic when they belong together (epics.md); order and dependencies explicit; first slice delivers working value. Each uses the template in issues.md with the approved decision and sources, taxonomy labels, and a finding ID (`PL-<area>-<slug>`). Several issues with nothing in common stay separate.

Show the drafts as a table (title, labels, effort, depends on), then publish only after explicit approval.

## 6. Hand off

Ask: stop here (recommended for large plans), or run `/dev-skills:solver issues <numbers>` now with that explicit scope.
