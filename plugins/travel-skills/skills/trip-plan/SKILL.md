---
name: trip-plan
description: Plan a trip to a destination the user already chose, with real sourced data - flights found on Skyscanner/Google Flights and confirmed on each airline's own site (any airline; meta-search price kept and flagged when a site can't be used), flight + bus/train combos, stays from Booking, Hostelworld and Airbnb, local transport, sights, a day-by-day schedule and a budget - delivered as an interactive page, PDF or Markdown. Use for "plan my trip to X", "itinerary for X on these dates". Not for "where should I go" (use trip-explore).
---

# Plan: I know where I want to go

Read first (in `references/`): `interview.md`, `profile.md`, `sources.md`, `verification.md`, `outputs.md`. Browser snippets: `scripts/browser/` (see its README).

## 1. Interview

Run `interview.md` with the trip-plan extras. Skip answers already in the traveller profile or the conversation. If something is already booked, build around it. Ask whether the user can solve a captcha in the browser if a site asks. Show a 3–5 line summary and start.

## 2. Design the route

- One base with day trips beats one-night hops; multi-stop trips in geographic order, no back-and-forth; open-jaw (in to one city, out of another) when linear.
- Before fixing dates, check per place: weekly closing days, public and school holidays, season (heat, rain, snow, daylight), events, sights with daily caps or booking windows (convert release times to the user's time zone).
- In hot months outdoor sights at opening or sunset; in winter outdoor sights before sunset.

## 3. Getting there — find, then confirm

1. **Find** on Skyscanner for the route and several date pairs in the window (`sources.md` §1A, `skyscanner_results.js`); add Google Flights (`google_flights_results.js`). Captcha → ask the user to solve it, wait, continue (§0).
2. **Flight + ground** if allowed: direct flights to nearby airports + bus/train/ferry found on an aggregator and confirmed on the operator's own site (`sources.md` §2), with the 2 h / 3 h margins. Never a connecting flight followed by a bus/train unless the user changed that rule.
3. **Confirm** the 3–5 best itineraries leg by leg on each operating airline's own site with the generic routine (§1C, `fare_page_reader.js`; optional `accelerators/`). Record flight numbers, times, fare brand and included bags, price, seats-left warnings, read time. Use the airline price (✅ off.). Where a site can't be used, keep the meta-search price as final (§1D, `google_flights_booking.js`) with its mark and a `fallback` reason, and say so.
4. **Flag**: self-transfer (no protection), airport changes, overnight layovers, connections under 3 h, next-day arrivals.
5. Show 3–5 options: recommended, cheapest, most comfortable, and the ones to avoid with the reason.

## 4. Everything else, with real data

- **Between cities**: trains, buses, ferries — find on an aggregator, confirm on the operator's site (`sources.md` §2).
- **Stays**: Booking, Hostelworld and Airbnb with exact dates and guests (`booking_search.js`, `hostelworld_search.js` — per night, `airbnb_search.js` — stay total with fees); the property's own site when useful. Compare totals including fees; record cancellation terms; when a promo or member price is used, show the standard price too.
- **City transport and how to pay**; **sights** (prices, hours, closing days, booking windows) from official sites; **money, documents, weather** (`sources.md` §4–6).
- Totals and conversions in code (`scripts/budget.py`).

## 5. Day by day

Each day: header (number, weekday + date, place and local-script name, tonight's stay with map links), a one-or-two-sentence intro on why the day is shaped this way, a timed table (time · what · how · cost in local currency ≈ home currency with legend mark · source numbers), and a walking checklist of everything passed on foot in order (squares, churches, viewpoints, markets, a dish to try) with map links and a "today's route" Google Maps link (render.py splits long walks). Page/PDF only: photos with 1–2 certain facts per place (`sources.md` §7).

## 6. Build, check, deliver

1. Put everything in `trip.json` (example: `assets/trip.example.json`), including the destination's `theme` for HTML/PDF (`references/outputs.md`, "Country theme").
2. `python3 scripts/check_trip.py trip.json` — fix every error; fix or mention every warning.
3. Render: `python3 scripts/render.py trip.json --format html|md --out …` (PDF: `scripts/html_to_pdf.py`), or use the trip-dossier skill. Several proposals → one output with a chooser.
4. HTML: open it at desktop and phone width (no horizontal scroll, photos load, anchors work, theme applied and legible in light and dark mode).
5. Re-read limited offers if hours have passed.

Final reply: 2–4 lines on the result, an honest list of what could **not** be verified and why — including every price taken from a meta-search instead of the operator (`check_trip.py` lists them) — and the main sources. Offer to save new answers to the traveller profile.
