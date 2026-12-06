---
name: docs-review
description: Check every claim in a repository's documentation against the real code and config - README, docs/, CLAUDE.md, AGENTS.md, CONTRIBUTING, changelog, .env.example, skills - fix what's wrong, merge duplicates, and rewrite for fast reading in plain human prose (short sections, important things first, copyable commands that were actually run). Use for "review the docs", "update the README", "is the documentation accurate", "clean up CLAUDE.md", "write the contributing guide", or after changes that affect setup, commands or configuration.
---

# Documentation review

## Ask, don't guess

Ask (multiple-choice question tool if available, otherwise a short numbered list; recommendation first, one line of evidence, consequence of each option) when:
- a document is wrong but the code might be the thing that's wrong (bug vs outdated doc);
- you'd delete a document, or it holds unresolved questions or proposals;
- two documents disagree and neither is clearly authoritative;
- documenting a limitation or behaviour the owner may not want public.

Never document behaviour that doesn't exist.

## 1. Inventory

All tracked Markdown and text docs: `README*`, `docs/`, `CLAUDE.md`, `AGENTS.md`, `CONTRIBUTING.md`, `SECURITY.md`, `CHANGELOG.md`, package-level READMEs, `.env.example`, `.claude/skills/*/SKILL.md`, ADRs. Note which one is meant to be the source of truth for each topic.

## 2. Verify claims against the code

For each material claim, find the evidence (`path:line`):
- commands → exist in manifests/Makefile/CI and actually run (run the safe ones);
- paths, file names, project tree → exist;
- functions, classes, modules, endpoints → exist with that name and behaviour;
- config and env vars → names, defaults and required/optional match the config schema; `.env.example` matches exactly, with fake values only;
- versions, limits, timeouts, ports → match the constants;
- features and "not supported" claims → match the code;
- internal links and anchors → resolve.

Classify each mismatch: wrong (fix), outdated (fix), intentional simplification (keep), undecided design (move to an "Open decisions" section in the docs index).

## 3. Fix and rewrite

- **README**: what it is (one or two sentences), requirements, install, configure, run, test/lint/build, how it's organised (short tree), where to read more. Commands in copyable code blocks.
- **Agent instructions**: one source of truth. Prefer `AGENTS.md`, with `CLAUDE.md` containing `@AGENTS.md` plus anything Claude-specific. Short, concrete, enforceable rules; no restating the code.
- **Changelog**: Keep a Changelog style under `## [Unreleased]` with `Added`/`Changed`/`Fixed`/`Removed`. Keep existing entries; never invent releases or dates.
- Merge duplicated sections; link instead of copying.
- Delete only tracked docs that are obsolete or superseded, after reading them and keeping their open decisions.

## 4. Writing rules

For readers who skim (written with ADHD readers in mind):
- the most important information first; one idea per paragraph; short sections with descriptive headings;
- bullets for steps and options, tables only when comparing;
- concrete examples over explanations;
- prerequisites before steps, troubleshooting after.

Sound like a competent maintainer, not a generator:
- no openers like "This document provides…", no closing summaries, no "robust", "seamless", "comprehensive", "leverage", "delve";
- no forced groups of three, no bold-label bullet walls, no em-dash chains;
- comments and docs explain why and constraints, not what the code plainly does.

If the `humanizer` or `anti-ai-writing` skill is available, run the rewritten text through it.

## 5. Verify and ship

Re-check links, commands and paths you touched. LF line endings, UTF-8. Ship with `git-ship` (`docs/…`).

## Report

Mismatches fixed (doc `path:line` ↔ code `path:line`), documents rewritten, merged or deleted, open decisions recorded, commands verified, anything you couldn't verify.
