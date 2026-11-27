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
