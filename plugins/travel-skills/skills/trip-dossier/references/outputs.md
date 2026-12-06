# Output formats

The user picks one in the interview. Same content and rules in all three; they differ in cost and richness.

| Format | Best for | Includes | Token cost |
|---|---|---|---|
| **Artifact / HTML page** | browsing, sharing a link, using on the phone during the trip | everything: map, photos with stories, tick-box walking checklists, proposal chooser | highest |
| **PDF** | printing, sending, offline | the same page printed: map, photos, tables; checklists as empty boxes | high (same as HTML + render) |
| **Markdown** | quick decisions, low token budgets, pasting into notes | all tables, schedule, budget, sources and links; **no photos, no map**, checklists as `- [ ]` | lowest |

## How to produce each

- Keep all research in one `trip.json` (shape: `assets/trip.example.json` in the trip-dossier skill). Every format is generated from it, so switching format never means researching again.
- **Artifact**: `python3 scripts/render.py trip.json --format html --out index.html`, then publish it if the platform can publish pages (Claude artifacts, ChatGPT canvas…); photos as files next to the page or as data URIs (remote images usually don't load).
- **HTML file**: same page, delivered as a file.
- **PDF**: render the HTML with a headless browser (`python3 scripts/html_to_pdf.py page.html out.pdf`). If no headless browser is available, use the platform's PDF tool from the Markdown version.
- **Markdown**: `python3 scripts/render.py trip.json --format md --out trip.md`. Skip the photo and map steps entirely to save tokens and time. No code tool? Write the Markdown directly following the same structure.

## Country theme (HTML and PDF)

The page takes the look of the destination. Markdown has no styling and stays plain.

1. **Research the destination's visual culture** with web search: flag colours, traditional and national colours, the colours of its best-known crafts, architecture and textiles, its writing system and typical motifs. Keep two or three sources (museum, tourism board, encyclopedia).
2. **Pick respectfully**: colours and motifs people there would recognise and feel fine about. No caricature, no stereotypes, no religious or political symbols, no flag as a background.
3. **Fill `theme` in `trip.json`**:
   - `country`, and `note`: one line on where the colours and motif come from.
   - `light` and `dark`: any of `bg`, `card`, `ink`, `mute`, `rule`, `acc` (links, times, chips), `acc_soft` (chip backgrounds), `warm` (eyebrows, route line), `ok` (prices), `sea`, `land`, `hl` (map) as `#rrggbb`. Usually `acc`, `warm`, `acc_soft`, `bg` and the map colours are enough; dark mode needs lighter accents on a dark tinted background.
   - `font_display` (headings) and `font_body` (text): Google Fonts family names. Use one that covers the destination's script when it's used on the page (for example Noto Serif SC/JP/KR, Noto Naskh Arabic, Noto Serif Devanagari), or a display face that echoes local lettering. Omit to keep the defaults.
   - `pattern`: a subtle motif behind the title: `lattice` (window screens, lattice work), `waves` (sea, rivers, wave prints), `dots`, `diamonds` (lace, weaving), `stripes`, `tiles` (stars and tilework), or `none`.
4. **Several countries**: use the main destination (most nights).
5. `check_trip.py` validates the theme: valid colours and WCAG AA contrast (4.5:1) for every text colour in light and dark mode. A failing theme is not applied; `render.py` keeps the neutral look and prints why. Fix it rather than deliver the neutral page.
6. Look at the rendered page in light and dark mode before delivering.

Example (China): `acc #b0201c` vermilion, `warm #8a6200` gold, `bg #faf5ee` rice paper, `font_display` Noto Serif SC, `pattern` lattice.

## Common structure (all formats)

1. Header: title, dates, route in one line, read time of prices, price rules, key facts (days, nights, full days on site, total per person), legend.
2. (Several proposals) Chooser: one card per proposal + comparison table.
3. Route: map (HTML/PDF) or stop list (Markdown) + "why this way".
4. Flights / transport to get there: options table (recommended, cheapest, most comfortable, to avoid) with reasons.
5. Stays: table with platform, score, reviews, location, total, per-night, cancellation, link.
6. Local transport and how to pay.
7. Day by day: intro, timed table (time · what · how · cost ≈ home currency + mark · source), walking checklist with map links and a "today's route" link.
8. Budget per person with how each line was verified; food excluded or estimated separately as the user chose.
9. What to book and when.
10. Practical notes: documents, money and apps, luggage and weather, closures considered, how certain the prices are.
11. Numbered sources; photo credits.
