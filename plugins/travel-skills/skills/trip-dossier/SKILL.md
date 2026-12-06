---
name: trip-dossier
description: Turn collected trip research into the final travel dossier as an interactive HTML page/artifact, a PDF, or a lightweight Markdown file, with proposal chooser, map, day cards, checklists, budget and numbered sources. Used by trip-plan and trip-explore; also use directly to re-render an existing plan in another format ("make it a PDF", "give me the markdown").
---

# Dossier: build the output

Read `references/outputs.md` (structure, formats) and `references/verification.md` (legend).

## Pick the format

- **Artifact / HTML** → `scripts/render.py --format html` (styles in `assets/style.css`, country theme from `scripts/theme.py`).
- **PDF** → build the HTML, then `python3 scripts/html_to_pdf.py index.html trip.pdf` (needs Playwright + Chromium; `pip install playwright && playwright install chromium`). No headless browser → build the Markdown and convert with the platform's PDF tool.
- **Markdown** → `scripts/render.py --format md`. No photos, no map: cheapest in tokens. Without a code tool, write it by hand with the same sections.

## Data in, page out

Keep the research in one JSON file (`trip.json`, a complete illustrative example in `assets/trip.example.json`) so any format can be regenerated without researching again. Then check it and render:

- `python3 scripts/check_trip.py trip.json` (fix every error before rendering; it also lists every price taken from a meta-search instead of the operator — those need a `mark` saying where it was read and a `fallback` reason, and must be named in the final reply)

- `python3 scripts/render.py trip.json --format html --out index.html`
- `python3 scripts/render.py trip.json --format md --out trip.md`

`render.py` (languages built in: en, it — add more in its `TXT` table) writes every visible string from the JSON in the trip's language, numbers in that language's format, the legend, nav, chooser (when there are several proposals), day cards, checklists, budget totals (computed, not copied) and numbered sources.

## Country theme

HTML and PDF take the destination's look from the `theme` block in `trip.json`: colours, fonts that fit its script, a subtle motif. How to research and fill it: `references/outputs.md`, "Country theme". Re-rendering an old `trip.json` without a theme: research and add one first. `check_trip.py` rejects a theme with invalid colours or poor contrast, and `render.py` then falls back to the neutral style.

## HTML rules

- One self-contained page; CSS inline; photos as files next to the page (`img/…`) or data URIs — remote images usually don't load in hosted artifacts.
- Map: `python3 scripts/route_map.py countries.json map_spec.json map.svg` (country shapes: `npm pack world-atlas@2.0.2`, use `countries-10m.json` for city-scale maps).
- Several proposals: each in a hidden block with prefixed ids (`p1-…`), a chooser on top; the choice is remembered and each proposal has its own `#pN` link.
- Checklist ticks saved in the browser (localStorage in try/catch).
- Check at desktop and phone width, light and dark.

## Publishing

If the platform can publish pages (e.g. Claude artifacts), publish the HTML and its image files; otherwise deliver the file(s). A page that is already shared publicly is only updated if the user explicitly asks.
