---
name: ux-overhaul
description: Audit a whole web app's UX, animations, accessibility and interaction performance - every route, shared component and state, in a real browser - then turn the findings into prioritised GitHub issues and fix them one by one through git-ship with a shared motion system (tokens, easing, reduced motion), correct focus management, keyboard support and measured performance. Use for "polish the UI", "add animations", "make it feel smooth", "UX audit", "accessibility pass", "the modals/dropdowns feel janky".
---

# UX, motion and accessibility overhaul

Goal: a cohesive app where motion helps understanding and never slows the user down. Keep the existing visual identity.

## Ask, don't guess

Ask (multiple-choice question tool if available, otherwise a short numbered list; recommendation first, one line of evidence, consequence of each option) when:
- a fix changes the visual identity, layout or copy in a way users will notice;
- adding an animation or UI library, or replacing one already used;
- routes need credentials, roles or data you don't have (ask for test accounts from the project's seed or for the owner to sign in);
- two equivalent components behave differently and it's unclear which one is right.

## 1. Baseline

1. Stack: framework and router, component library, styling (CSS modules, Tailwind, CSS-in-JS), state, animation libraries, test tools (unit, Playwright/Cypress), design tokens.
2. Read `CLAUDE.md`/`AGENTS.md`/`CONTRIBUTING.md` and any design system docs.
3. `repo-check` baseline; identity preflight from `git-ship`.
4. Measure: Lighthouse (performance, accessibility) on key routes, and a performance trace of the heaviest interactions. Save the numbers.

## 2. Audit everything

1. Inventory routes (router config, file-based routes) and shared components; include authenticated and role-specific screens when test access exists, and list the ones you couldn't reach.
2. Walk each route in the browser (desktop and mobile widths, keyboard only, `prefers-reduced-motion: reduce`). Check console errors and failed requests.
3. Go through [references/checklist.md](references/checklist.md).
4. Run automated accessibility checks (axe via `@axe-core/playwright` or the browser) alongside the manual pass.
5. If the `impeccable` skill is available, use it for the design critique.

## 3. Issues

Create them with `git-create-issues`, grouped by root cause, priority order: broken journeys and accessibility blockers → performance and latency → inconsistent shared components → missing or wrong motion → polish.

## 4. Motion system

- Prefer CSS transitions and the Web Animations API. Add a library only if it earns its place (exit animations on unmount, layout animations, gestures): React → `motion` (Motion), Vue → built-in `<Transition>`, Svelte → `svelte/transition`. Evaluate with `quality-deps`.
- Tokens in the existing token system (CSS custom properties or theme):
  - durations: instant feedback 100–150 ms, standard 200–250 ms, large surfaces 300–400 ms; exits a bit shorter than entries;
  - easing: ease-out for entering, ease-in for leaving, one standard curve;
  - distances: small (4–16 px) translate, subtle scale (0.95–1);
  - reduced motion: replace movement with opacity or nothing, keep state feedback.
- Animate `transform` and `opacity`. No layout-property animation, no per-row animation on long lists.

## 5. Implement, issue by issue

For each issue, through `git-ship`:
- Fix the shared component, not each usage.
- Overlays: animated backdrop and panel, exit completes before unmount, focus trap, Escape, focus restored to the trigger, background inert, scroll lock, correct stacking for nested overlays.
- Menus and popovers: anchored, flipped/shifted at viewport edges, full keyboard support, fast.
- Controls: hover, active, focus-visible, selected, disabled, loading states, no layout shift, no hover-only actions.
- Async: skeletons matching final layout, no flashing spinners for fast responses, errors with recovery, loading stops on failure.
- Forms: inline errors announced to screen readers (`aria-describedby`, live region), clear submit/success/error states.
- Tests: interaction tests for open/close, keyboard, focus restore, reduced motion; Playwright for key journeys; waits on real UI states, never fixed sleeps.

## 6. Final pass

After all merges: walk the whole app again, rerun the measurements, `repo-check` on `main`. Branch cleanup from `git-ship` step 6.

## Report

Improvements by area, routes and components audited (and not reached), issues and PRs, libraries added or kept with evidence, skills used, accessibility and test results, before/after measurements, open issues and limits. No claims of perfect accessibility or performance.
