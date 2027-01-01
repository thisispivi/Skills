# Design direction (graphical products)

[ui-craft.md](ui-craft.md) holds the visual rules for every direction, for the design system and for the final check.

## 1. Directions

Research current, relevant products and patterns for this kind of product and audience (not generic AI layouts). Each direction passes the default test in ui-craft.md §1. Present 2–3 distinct directions, each with reference links, what it suits, pros and cons, and recommend one. A dense dashboard, a consumer app and a marketing site need different answers.

Ask once: direction, density, typography, color and brand, light/dark/both, layout approach, motion level (none · minimal functional · richer intentional; a motion library only if the chosen level needs one).

Taste (when enabled in config) may help explore and critique; its landing-page rules and decorative motion don't apply to tools and dashboards.

## 2. Design system

Tokens: color (with contrast-checked pairs for each theme), spacing, typography scale, radii, focus ring, elevation, breakpoints, motion durations and easing, z-index layers. Reusable accessible components with all states (default, hover, active, focus-visible, disabled, loading, selected, error). Respect reduced motion, contrast in every theme, responsive layout and asset licenses.

## 3. Interaction rules

- Key journeys and screens with loading, empty, error and success states; form validation timing and messages; permission-denied states.
- Keyboard and screen reader behaviour for every interactive component; touch targets.
- Cursor: pointer for clickable non-text controls, text for editable text, not-allowed for disabled, grab/grabbing for drag; never pointer everywhere. Touch and keyboard alternatives for hover and drag.
- Toasts for transient, non-critical feedback, announced via a live region, deduplicated; inline or persistent messages for actionable errors.
- Tooltips supplement visible labels, open on focus and hover, never hold essential instructions.
- Dialogs and popovers: focus trap and restore, Escape, correct placement and flipping, scroll lock, stacking order.
- Destructive actions: confirmation or undo.

## 4. Visual verification after implementation

Run the app; capture screenshots at desktop and mobile widths (config `ui_viewports`) for each key screen and state; run ui-craft.md §5 and inspect them: overlap, overflow, clipped or unreadable text, focus visibility, interactive states, console and network errors. Fix and re-check. Automated accessibility scans and pixel diffs help but don't replace this. No browser available → say visual review was not done.
