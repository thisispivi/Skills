---
name: project-creator
description: Design a new product, repository or module from an idea, or an approved overhaul of an existing project (its current code as the spec, plus a researched migration path - improve in place, replace pieces gradually, or rewrite and cut over). Covers product discovery (users, workflows, MVP, non-goals, platform, data, hosting, budget, auth, privacy, accessibility, localization), sourced option comparisons for language, framework, architecture, storage, contracts, auth, UI, testing, tooling and hosting at current stable versions, a folder tree and naming conventions, 2-3 researched visual directions and a design system for graphical products, threat model, budgets, ADRs, and a dependency-ordered backlog whose first milestone is a working minimal product. Creates issues on approval and hands off to solver. Use for "start a new project", "I have an idea for an app", "rebuild this repo in X", "migrate off Y", "what stack should I use". Not for a focused change to an existing project (use plan).
argument-hint: "<product idea>"
---

# Project creator

Read first: [references/rules.md](references/rules.md), [references/config.md](references/config.md), [references/research.md](references/research.md), [references/ask.md](references/ask.md), [references/issues.md](references/issues.md), [references/epics.md](references/epics.md), [references/needs.md](references/needs.md). Guides: [references/product.md](references/product.md), [references/stack.md](references/stack.md), [references/design.md](references/design.md), [references/overhaul.md](references/overhaul.md).

**Reads** the idea, any inspiration repos the owner names, the web. **Drafts** design docs for Solver. **Creates** issues after approval. **Never** scaffolds, installs dependencies, provisions cloud resources or creates accounts directly. **Next** `/dev-skills:setup` (if the repo is new), then `/dev-skills:solver issues <numbers>`.

Idea: `$ARGUMENTS`

## Mode

- **New**: no repository yet, or an explicitly new app or module → steps 1–6.
- **Overhaul**: the owner asks to rebuild, re-platform or rewrite an existing project → [references/overhaul.md](references/overhaul.md) replaces step 1 (the current code is the input), then steps 2–6 with the chosen migration strategy. Confirm the scope in one question first: whole repo or which parts.
- A focused change to an existing project → suggest `plan` instead.

## 1. Discover

product.md §1: one batch of material questions with proposed defaults for the rest. Skip authentication or visual design questions when they don't apply. Ask whether the owner has repos to use as architecture, naming or visual inspiration.

## 2. Research and decide the stack

stack.md: per material decision, compare at least two options with evidence at current stable or LTS versions (verified today in registries and release notes), recommend one, record it as a research record. Prefer fewer services and dependencies; framework conventions for the tree. Show the comparison and recommendations; ask once.

## 3. Design direction (graphical products only)

design.md: 2–3 distinct researched directions with references, then the owner's choice of direction, density, typography, color, theme, layout and motion level. Taste only if enabled and suitable.

## 4. Write the plan

product.md §2 deliverables, proportional to the project: product brief with MVP and non-goals, decision table, architecture and data flow sketch, folder tree with naming examples, contracts/data model, threat model, design brief, testing plan, budgets, operating assumptions, ADRs for the important decisions. Show it; on approval it becomes `docs/` content in the first bootstrap issue.

## 5. Backlog

Walk the needs map (needs.md) for the chosen stack, so tooling, security, tests and release needs are in the backlog from the start; there is no repository to scan yet, so answer from the design. Dependency-ordered epics (epics.md) of issues (issues.md template, IDs `PC-<area>-<slug>`): repository foundation first (product.md §3 checklist), then vertical slices; milestone 1 must be a working minimal product with one real end-to-end journey, not empty folders. Each issue carries its decision, versions and sources. Ask, then create.

Empty or missing repository: the minimal bootstrap goes through an approved local issue for Solver (initial commit only with the owner’s OK); the issues hold everything else. No GitHub yet → `.dev-skills/backlog/` (issues.md §7).

## 6. Hand off

Offer `/dev-skills:solver issues <first milestone>`. After implementation, visual products get a real-browser check (design.md §4) before milestone 1 is called done.
