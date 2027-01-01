# UX audit checklist

Check every instance in the selected scope, not one example per type.

## Components and interactions

- Modals and dialogs: open, close, Escape, backdrop click, nested dialogs, focus trap and restore, scroll lock.
- Dropdowns, selects, autocomplete, command palette, context menus: keyboard (arrows, Home/End, typeahead, Escape), clipping at viewport edges.
- Tooltips, popovers, hover cards: keyboard and touch reachable, not hover-only, delay sensible.
- Navigation, tabs, breadcrumbs: active state, route transitions, scroll restoration, focus placement after navigation.
- Buttons and toggles: all states (hover, active, focus-visible, selected, disabled, loading), touch target ≥ 24×24 px (44 preferred on mobile).
- Forms: labels, validation timing, error messages, submit states, success feedback, double-submit prevention.
- Accordions, disclosures, expandable rows: `aria-expanded`, animated height without jank.
- Drawers, sidebars, mobile navigation.
- Tables: sorting, filters, pagination, selection, empty and loading states, large data performance.
- Search: debounce, suggestions, no-results state.
- Toasts, alerts, banners: announced (`role="status"`/`alert`), dismissible, not covering actions.
- Loading: skeletons, spinners, optimistic updates, layout shift.
- Uploads, downloads, previews, progress.
- Multi-step flows, onboarding, settings, destructive actions with confirmation or undo.
- Charts and dashboards: readable, keyboard and screen-reader alternatives.
- Drag and drop: keyboard alternative.

## UX

- Unclear labels, ambiguous actions, inconsistent terminology.
- Missing feedback after actions; confusing loading/saving states; misleading disabled states.
- Unexpected navigation, unnecessary steps, layout shifts.
- Inconsistent spacing, typography, alignment, hierarchy.
- Overflow, clipping, awkward breakpoints; zoom to 200%; small screens.
- Missing empty, error, success and recovery states.
- Excessive, slow or decorative motion that replays on rerender.
- Mouse, keyboard and touch behaving differently.

## Accessibility

- Semantic elements first, ARIA only when needed and correct.
- Accessible names on all controls; visible focus everywhere.
- Contrast (text 4.5:1, large text and UI 3:1).
- `prefers-reduced-motion` respected; no flashing.
- Dynamic content announced; errors linked to fields.

## Performance

- Interaction latency (INP), layout shift (CLS), long tasks during animations.
- Measure layout and paint costs, particularly on large surfaces or lists.
- Listener and timer cleanup after unmount; no leaks after repeated open/close.
- Bundle growth from added libraries.

## Independent coverage matrix

Give each row separate source and rendered status, evidence, impact and limitations. Start with product identity, task, audience and design system. A repeated pattern alone is not a defect, and neither is a look the owner chose.

| Area | Compare |
|---|---|
| AI UI slop | The defaults in [ui-craft.md](ui-craft.md) §2 against actual information needs. One is never a finding. Report a group of them, what it costs the user and the design choice it ignores |
| Honesty | Invented proof, fake urgency, hidden costs, refusal harder than acceptance. One is enough for a finding |
| Hierarchy | First scan and primary action against task priority |
| Typography | Scale, line length, legibility and font fallback |
| Color and contrast | Computed foreground and background pairs across states, themes and non-color cues |
| Spacing and composition | Alignment, grouping, wasted space and clipping |
| Density | Useful records visible and comparisons possible at each width |
| System consistency | Equivalent actions and variants across screens |
| Components and tokens | Source literals and local duplicates against shared primitives and computed values |
| Accessibility | Keyboard, names, focus, semantics and zoom alongside axe incomplete results |
| Responsive behavior | Breakpoints and widths between them, touch and reflow |
| Journeys | Required steps, unnecessary confirmations and recovery |
| Navigation | Back, deep links, current location and focus |
| Forms | Labels, validation, retained input and resubmission |
| Tables and charts | Units, scales, missing values, keyboard and text alternatives |
| States | Loading, empty, failure, retry and success with stable reserved space |
| Motion and micro-interactions | Interrupt, reverse, navigate away and reopen mid-transition. Verify focus, final state and reduced motion |
| UI performance | Repeated lab traces, build, viewport, throttling, shifts, long tasks and outliers. Never infer field INP |
| Localization and unusual data | Long tokens, RTL, pluralization, zero, null, extreme dates and counts |
| Console and network | Correlate failed requests and errors with actions. Omit headers, query strings and bodies |

Use Vercel web-design-guidelines bundled rules for source. When installed and trusted, run local `impeccable detect <source-directory>` in scratch and compare hits with the Impeccable critique rubric. Consult Emil’s improve-animations, emil-design-eng and break-ui for motion, interactions and unusual fixture states. Skip any edit or hook phase. Use Playwright CLI or a host browser against the isolated local app, axe-core per reachable state and Lighthouse on representative local builds. Block external traffic and use fake data. No browser means no visual confirmation.
