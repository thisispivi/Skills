---
name: ux-audit
description: Audit a whole web or app UI, whatever the framework - every route, shared component and state, walked in a real browser at desktop and mobile widths, keyboard only and with reduced motion - for UX, animation, accessibility and interaction performance, with measurements. Researches the UI stack's current guidance and built-in motion tools, designs a motion system (tokens, easing, reduced motion) on what the repo already has, and turns findings into prioritised issues for solve-issues. Changes no code. Use for "UX audit", "polish the UI", "add animations", "make it feel smooth", "accessibility pass", "the modals/dropdowns feel janky".
---

# UX, motion and accessibility audit

Goal: a plan for a cohesive app where motion helps understanding and never slows the user down, keeping the existing visual identity. This skill changes no code; `solve-issues` applies the issues.

Read first: [references/rules.md](references/rules.md), [references/research.md](references/research.md), [references/ask.md](references/ask.md).

## Ask when

- a fix would change the visual identity, layout or copy in a way users will notice;
- the motion system needs a new animation or UI library, or would replace one already used;
- routes need credentials, roles or data you don't have (ask for test accounts from the project's seed, or for the owner to sign in);
- two equivalent components behave differently and it's unclear which is right.

## 1. Understand the UI stack

Per the research loop: framework and router, component library, styling approach, state, animation tools already installed, test tools, design tokens and design-system docs. Run the repo's checks in baseline mode (`ship`).

Measure before anything: accessibility and performance scores on key routes, and a performance trace of the heaviest interactions (interaction latency, layout shift, long tasks). Save the numbers.

## 2. Research

- The framework's and component library's current accessibility and animation guidance at the installed versions.
- What the platform and the stack offer built in for transitions, enter/exit animations and reduced motion.
- Only if built-ins can't do what's needed (exit animations on unmount, layout animations, gestures): the most adopted, maintained animation library for this framework, with research.md evidence.
- The most adopted automated accessibility checker that fits the repo's test tools.

## 3. Audit everything

1. Inventory routes (router config or file-based routes) and shared components; include authenticated and role-specific screens when test access exists; list the ones you couldn't reach.
2. Walk each route in the browser: desktop and mobile widths, keyboard only, reduced motion on, zoom 200%. Check console errors and failed requests.
3. Go through [references/checklist.md](references/checklist.md), every instance, not one per type.
4. Run the automated accessibility checker alongside the manual pass.
5. If the `impeccable` skill is available, use it for the design critique.

## 4. Motion system (written into the issues)

Built on the repo's existing token system and the tools chosen in step 2:
- durations: instant feedback 100–150 ms, standard 200–250 ms, large surfaces 300–400 ms; exits a bit shorter than entries;
- easing: ease-out entering, ease-in leaving, one standard curve;
- distances: small translations (4–16 px), subtle scale (0.95–1);
- reduced motion: movement replaced by opacity or nothing, state feedback kept;
- animate transform and opacity only; no layout-property animation, no per-row animation on long lists.

Implementation rules for the issues:
- fix the shared component, not each usage;
- overlays: animated backdrop and panel, exit completes before unmount, focus trap, Escape, focus restored to the trigger, background inert, scroll lock, nested stacking;
- menus and popovers: anchored, flipped/shifted at edges, full keyboard support;
- controls: hover, active, focus-visible, selected, disabled, loading; no layout shift; no hover-only actions;
- async: skeletons matching the final layout, no flashing spinners for fast responses, errors with recovery;
- forms: inline errors announced to screen readers, clear submit/success/error states;
- tests: open/close, keyboard, focus restore, reduced motion; end-to-end for key journeys, waiting on real UI states, never fixed sleeps.

## 5. Report and issues

Report: findings by area with screenshots or steps, routes and components audited (and not reached), measurements, the motion system, sources.

Ask which findings to track, then create issues per [references/issues.md](references/issues.md), grouped by root cause, in this order: broken journeys and accessibility blockers → performance → inconsistent shared components → missing or wrong motion → polish. Each issue carries its decision and acceptance criteria. Offer `solve-issues` next; after the last merge, re-run this audit's measurements to compare.

No claims of perfect accessibility or performance.
