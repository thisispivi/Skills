---
name: feature-ideas
description: Propose new features for any project - reads what the repo does, who it's for, its existing features, open issues, TODOs and architecture, then always searches the web (similar and competing projects, user requests and complaints in their trackers and forums, ecosystem trends, standards) to find gaps and opportunities, and proposes a chosen number of features ranked by value and effort, each with evidence, sources, fit with the current code and a first implementation outline. Asks what to pursue and opens feature issues for solve-issues. Changes no code. Use for "what features should I add", "ideas for this project", "what are we missing compared to X", "roadmap suggestions".
---

# Feature ideas

Research only: changes no code. Chosen ideas become issues for `solve-issues`.

Read first: [references/rules.md](references/rules.md), [references/research.md](references/research.md), [references/ask.md](references/ask.md).

## 1. Ask the frame

Unless the request already says:
1. **How many ideas**: 5 · 10 (recommended) · 20.
2. **Focus** (multi-select): user-facing features · integrations and APIs · developer experience and tooling · performance, reliability and scale · accessibility and internationalization · monetization or growth.
3. **Constraints**: effort ceiling (small wins only / anything), no new paid services, no new infrastructure, must stay compatible with current users.

## 2. Understand the project

- What it does and for whom: README, docs, landing copy, package metadata, UI routes or CLI commands, public API.
- What already exists: features (from routes, commands, modules, tests), integrations, configuration options.
- What people already asked for: open and closed issues, discussions, TODO/FIXME comments, changelog direction.
- Architecture and stack, so every idea is checked against what the code can support.

## 3. Search the web (always)

- **Similar and competing projects**: their feature lists, docs and changelogs. What do several of them have that this one doesn't?
- **User demand**: issues, discussions and forums of those projects, popular feature requests, recurring complaints.
- **Ecosystem**: new capabilities in this project's framework and platform at current versions that enable something users want; relevant standards and regulations.
- **Adoption signals**: how common each feature is among comparable projects.

Record URL and date for every source. No idea without at least one external source or a concrete in-repo signal.

## 4. Build the list

For each candidate:
- **What**: one sentence, from the user's point of view.
- **Why**: the evidence (external sources, issues, how many comparable projects have it).
- **Fit**: where it plugs into the current code (modules, files), what it reuses, what's new.
- **Effort**: S / M / L, with the main risk.
- **Value**: high / medium / low, and for whom.
- **Outline**: three to five implementation steps, using the repo's existing stack; a new library only with research.md evidence.

Drop ideas that duplicate existing features, contradict the project's purpose, or break the constraints. Rank by value against effort; mark quick wins.

## 5. Present and hand off

Show the ranked list as a table (rank, idea, value, effort, evidence count), then the details. Ask which to pursue (multi-select, grouped if long). For the chosen ones, create `feat` issues per [references/issues.md](references/issues.md), each carrying its decision and outline, applied by `solve-issues`.
