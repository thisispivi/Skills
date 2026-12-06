# UX audit checklist

Check every instance in the app, not one example per type.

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
- Animations on `transform`/`opacity` only; no animating large surfaces or long lists.
- Listener and timer cleanup after unmount; no leaks after repeated open/close.
- Bundle growth from added libraries.
