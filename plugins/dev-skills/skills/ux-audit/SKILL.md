---
name: ux-audit
description: Audit the real rendered UI of a web or app project, whatever the framework - inventories routes, roles, journeys, shared components and states, runs the app locally with safe fixture data, and walks it in a real browser at the configured desktop and mobile viewports, keyboard only, with reduced motion and 200% zoom, checking console and network errors, layout, overflow, hierarchy, consistency, WCAG 2.2 AA accessibility (automated plus manual), dialogs, menus, tooltips, toasts, cursors, forms, empty/loading/error states, motion and Core Web Vitals lab measurements. Groups defects by shared component, records coverage gaps, and creates approved issues for solver. Changes no code. Use for "UX audit", "accessibility pass", "polish the UI", "the modals feel janky", "is the mobile layout OK", "add animations". Not for code structure (code-audit) or new product ideas (feature-ideas).
argument-hint: "[routes or components]"
---

# UX, accessibility and interaction audit

Read first: [references/rules.md](references/rules.md), [references/config.md](references/config.md), [references/specialists.md](references/specialists.md), [references/audit.md](references/audit.md), [references/research.md](references/research.md), [references/checks.md](references/checks.md), [references/ask.md](references/ask.md), [references/issues.md](references/issues.md). Checklist: [references/checklist.md](references/checklist.md). Tool coverage: [references/needs.md](references/needs.md) (group `ui`).

**Reads** code, the running app in a browser, the web. **Runs** the app locally with fixture data. **Changes** no code. **Creates** issues only after approval. **Next** `/dev-skills:solver issues <numbers>`; after the fixes, re-run to compare measurements.

Arguments: `$ARGUMENTS`

## Ask when

- routes need credentials, roles or data you don't have (test accounts from the project's seed, or the owner signs in);
- a fix would change visual identity, layout or copy users will notice;
- the motion system needs a new library or would replace one;
- two equivalent components behave differently and it's unclear which is right.

## 1. Stack and baseline

Review source and rendered behavior separately using the category matrix in checklist.md. If startup, access, fixtures or rendering fail, continue the source review and mark every visual result unverified.

research.md §1 for the UI: framework, router, component library, styling and tokens, state, animation tools, test tools, design-system docs, the approved design direction if `docs/` has one. Start the app with config `runtime` (`start`, wait for `ready` at `url`) or, when it's null, the project's dev command, with fixture data (never real data or production APIs). Baseline: accessibility scan and lab performance (LCP, INP proxy via interaction traces, CLS, long tasks) on key routes; save numbers with route, viewport and build mode.

## 2. Research

The framework's and component library's current accessibility and motion guidance at installed versions; built-in platform features for transitions and reduced motion; an animation library only if built-ins can't do the job; the automated accessibility checker that fits the repo's tests (for example axe with Playwright). A design skill enabled in config `optional_skills` is a supplementary critique only: Impeccable for apps and dashboards, Taste for showcase sites. Modern Web Guidance is a technical reference for native dialogs, popovers, forms and transitions, with their fallbacks; it does not judge the look. Check each suggestion against the browsers the project supports. Any proposal that changes the look comes with two or three visible examples (rendered mockups or screenshots) before the owner decides.

## 3. Walk everything

1. Inventory routes (router config or file routes), roles and shared components; list what can't be reached and why.
2. Each selected route at every `ui_viewports` size, keyboard only, with reduced motion (config `reduced_motion_check`), at 200% zoom; dark mode, high contrast and long translated strings if supported. Screenshots inspected, console and failed requests noted.
3. Checklist, every instance, not one per type. Run the automated checker alongside. A page that shows only an error can still pass it: confirm the expected content is there, signed out and signed in with at least one record of each kind. Walk a production build when it starts, because development overlays take keyboard focus.
4. Native mobile or desktop apps: use their device tools and platform guidelines, not web criteria.

No browser in this host → say the audit is source-level only and mark every visual finding unverified. Never claim a visual pass from code.

## 4. Motion system (when motion is in scope)

Use product tokens, user needs and approved intent. The following are illustrative options, never universal pass criteria.
- durations: feedback 100–150 ms, standard 200–250 ms, large surfaces 300–400 ms; exits shorter than entries;
- easing: ease-out entering, ease-in leaving, one standard curve;
- small distances (4–16 px), subtle scale (0.95–1); prefer transform and opacity;
- reduced motion: movement replaced by opacity or nothing, state feedback kept.

## 5. Report and handoff

audit.md report with screenshots or exact steps (route, viewport, state), measurements labelled as local lab data (not field data), routes and components not reached. Group recurring defects by shared component. Finding IDs `UX-<area>-<slug>`. Issue order: broken journeys and accessibility blockers → performance → inconsistent shared components → motion → polish. No claims of full accessibility compliance.
