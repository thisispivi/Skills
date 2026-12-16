---
name: project-creator
description: Design a new product, repository or deliberately new application module from an idea - product discovery (problem, users, workflows, MVP and non-goals, platform, data, integrations, hosting, scale, budget, accessibility, privacy, auth, localization), sourced research and option comparisons for language, framework, architecture, storage, API contracts, auth, UI, validation, i18n, testing, tooling and hosting at current stable versions, a concrete folder tree and naming conventions, 2-3 researched visual directions and a design system for graphical products, threat model, budgets, ADRs for key decisions, and a dependency-ordered bootstrap backlog whose first milestone is a working minimal product. Creates issues on approval and can hand off to solver. Use for "start a new project", "I have an idea for an app", "bootstrap a repo", "what stack should I use for X". Not for changing an existing project (use plan).
argument-hint: "<product idea>"
---

# Project creator

Read first: [references/rules.md](references/rules.md), [references/config.md](references/config.md), [references/research.md](references/research.md), [references/ask.md](references/ask.md), [references/issues.md](references/issues.md). Guides: [references/product.md](references/product.md), [references/stack.md](references/stack.md), [references/design.md](references/design.md).

**Reads** the idea, any inspiration repos the owner names, the web. **Writes** short design docs only after approval (in the new repo's `docs/`). **Creates** issues after approval. **Never** scaffolds, installs dependencies, provisions cloud resources or creates accounts before the backlog is approved. **Next** `/dev-skills:setup` (if the repo is new), then `/dev-skills:solver issues <numbers>`.

Idea: `$ARGUMENTS`

Existing project with no explicit "new module/app" scope → stop and suggest `plan`.

## 1. Discover

product.md §1: one batch of material questions with proposed defaults for the rest. Skip authentication or visual design questions when they don't apply. Ask whether the owner has repos to use as architecture, naming or visual inspiration.

## 2. Research and decide the stack

stack.md: per material decision, compare at least two options with evidence at current stable or LTS versions (verified today in registries and release notes), recommend one, record it as a research record. Prefer fewer services and dependencies; framework conventions for the tree. Show the comparison and recommendations; ask once.

## 3. Design direction (graphical products only)

design.md: 2–3 distinct researched directions with references, then the owner's choice of direction, density, typography, color, theme, layout and motion level. Taste only if enabled and suitable.

## 4. Write the plan

product.md §2 deliverables, proportional to the project: product brief with MVP and non-goals, decision table, architecture and data flow sketch, folder tree with naming examples, contracts/data model, threat model, design brief, testing plan, budgets, operating assumptions, ADRs for the important decisions. Show it; on approval it becomes `docs/` content in the first bootstrap issue.

## 5. Backlog

Dependency-ordered issues (issues.md template, IDs `PC-<area>-<slug>`): repository foundation first (product.md §3 checklist), then vertical slices; milestone 1 must be a working minimal product with one real end-to-end journey, not empty folders. Each issue carries its decision, versions and sources. Ask, then create.

Empty or missing repository: the minimal bootstrap goes through `setup` (initial commit only with the owner's OK); the issues hold everything else. No GitHub yet → `.dev-skills/backlog/` (issues.md §7).

## 6. Hand off

Offer `/dev-skills:solver issues <first milestone>`. After implementation, visual products get a real-browser check (design.md §4) before milestone 1 is called done.
