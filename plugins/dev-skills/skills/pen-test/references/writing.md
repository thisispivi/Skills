# Writing docs, instructions and reports

For READMEs, `AGENTS.md`/`CLAUDE.md`, contributing guides, changelogs, issues, PR bodies and reports.

## Structure

- The most important information first; one idea per paragraph; short sections with descriptive headings.
- Bullets for steps and options; tables only for comparisons.
- Concrete examples over explanations; commands in copyable code blocks, and only commands you actually ran or verified exist.
- Prerequisites before steps, troubleshooting after.

## Content

- Never document behaviour that doesn't exist. Every path, command, env var, default and version must match the code.
- One source of truth per topic; link instead of copying. Agent instructions: prefer `AGENTS.md`, with `CLAUDE.md` containing `@AGENTS.md` plus anything Claude-specific, unless the repo already chose otherwise.
- Changelog: keep the existing format; never invent releases or dates.

## Voice

Sound like a competent maintainer:
- no openers like "This document provides…", no closing summaries;
- no "robust", "seamless", "comprehensive", "leverage", "delve";
- no forced groups of three, no walls of bold-label bullets, no em-dash chains;
- docs explain why and constraints, not what the code plainly does. Code comments follow rules.md (no new inline comments; docstrings and ADRs instead).

If the `humanizer` or `anti-ai-writing` skill is available, run rewritten text through it.
