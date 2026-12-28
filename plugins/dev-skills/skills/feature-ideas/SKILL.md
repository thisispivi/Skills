---
name: feature-ideas
description: Propose worthwhile improvements for an existing project - reads what it does and for whom, its features, code, running UI or CLI, open and closed issues and discussions, then always researches similar and competing products, their changelogs and user requests, ecosystem capabilities and standards. Separates confirmed demand, competitor parity, inferred opportunity and speculation; includes a do-nothing option and things to remove or simplify; ranks by value, confidence, effort, risk and fit with evidence, expected outcome and acceptance criteria. Asks which to pursue and creates approved issues for solver. Changes no code. Use for "what features should I add", "what are we missing compared to X", "roadmap ideas", "how can this be more useful". Not for planning one feature you already chose (use plan).
argument-hint: "[count] [focus]"
---

# Feature ideas

Read first: [references/rules.md](references/rules.md), [references/config.md](references/config.md), [references/specialists.md](references/specialists.md), [references/audit.md](references/audit.md), [references/research.md](references/research.md), [references/ask.md](references/ask.md), [references/issues.md](references/issues.md).

**Reads** the project, its issues, the running app when available, the web. **Changes** no code. **Creates** issues only for chosen ideas. **Next** `/dev-skills:plan` for an idea that needs more design, or `/dev-skills:solver issues <numbers>`.

Arguments: `$ARGUMENTS`

## 1. Frame

Unless given: how many ideas (5 · 10 recommended · 20); focus (multi-select: user-facing features, usability, integrations and APIs, developer experience, performance and reliability, accessibility and i18n, growth); constraints (effort ceiling, no paid services, no new infrastructure, compatibility).

## 2. Understand the project

Purpose and audience (README, docs, metadata, UI routes, CLI commands, public API); existing features (routes, commands, modules, tests); demand already expressed (issues, discussions, TODOs, changelog direction); architecture limits. Use the running app or CLI when it can start locally.

## 3. Research (always)

Similar and competing products (features, docs, changelogs), user demand in their trackers and forums, recurring complaints, new platform capabilities at the current versions, relevant standards and regulations. URL and date for every source. Competitor feature counts are not user value.

## 4. Build the list

Per idea: **What** (user's point of view) · **Evidence class** (confirmed demand / parity / inferred / speculative) with sources · **Why now** · **Expected outcome** and how to measure it · **Fit** (modules it touches, what it reuses) · **Effort** and main **risk** · **Value** and for whom · **Confidence** · first acceptance criteria. Also: "do nothing" with its cost, and features to remove or simplify when evidence supports it.

Drop gimmicks, duplicates of existing features, paid dependencies without consent and unrelated rewrites. Rank; mark quick wins vs bigger bets.

## 5. Handoff

Ranked table (rank, idea, evidence class, value, effort, confidence), then details. Ask which to pursue (multi-select). Chosen ideas become `type:enhancement` issues with IDs `FI-<area>-<slug>`; ideas that still need design decisions go to `plan` instead.
