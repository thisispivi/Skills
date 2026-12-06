---
name: trip-explore
description: Find where someone can travel from any home city for given dates and budget - scan Skyscanner "Everywhere" and Google Flights, add flight + bus/train combos, confirm the real price on each airline's own site (any airline, generic routine; meta-search price kept and flagged when a site can't be used), shortlist the best destinations, then plan the ones the user picks. Use for "where can I go from X", "suggest a trip", "cheap destinations for these dates". Not for a destination already chosen (use trip-plan).
---

# Explore: where can I go from here?

Two phases with a stop in between: a **wide scan** of everything reachable, then a **deep plan** only for the destinations the user picks.

Read first (in `references/`): `interview.md`, `profile.md`, `sources.md` (how to search each site, captcha rule), `verification.md` (data rules — follow strictly), `outputs.md`. Browser snippets are in `scripts/browser/` (see its README).

## 1. Interview

Run `interview.md` with the trip-explore extras. Read the traveller profile first and ask only what's missing. Ask whether the user can solve a captcha in the browser if a site asks. Show a 3–5 line summary and start. Keep a task list if the environment has one.

## 2. Wide scan — find

Goal: every destination reachable within the user's rules, with a price for the best dates in the window.

1. **Date pairs**: from the window and trip length, pick the candidate departure/return pairs (typically 3–6 pairs; more if the user is flexible).
2. **Skyscanner "Everywhere"** for each home airport (and accepted alternative airports) and each date pair: `sources.md` §1A, parse with `scripts/browser/skyscanner_results.js`. Open the countries that fit to see city prices. If a captcha appears, follow `sources.md` §0 (ask the user, wait, continue; never solve it yourself).
3. **Second net**: Google Flights for the same airports/dates on promising destinations (`google_flights_results.js`), and the airport's route list on Wikipedia (`wiki_airport_routes.js`) to catch seasonal routes and carriers Skyscanner showed poorly.
4. **Flight + ground** (only if allowed): for attractive places without a good flight, find direct flights to airports within the user's ground-travel limit and read the bus/train/ferry leg on the operator's own site (`sources.md` §2: find on an aggregator, confirm on the operator with `fare_page_reader.js`). Margins: bus at least 2 h after landing, airport at least 3 h before the return flight. Never a connecting flight followed by a bus/train unless the user changed that rule.
5. **Filter**: excluded countries/cities, airport changes and overnight layovers the user didn't allow, visas for the user's documents, events or closures that kill the trip, transport too expensive to leave room for the stay.

## 3. Confirm the real prices (top ~10–15 candidates)

For each candidate, the best itinerary:
- **Flights**: confirm every leg on the operating airline's own site with the generic routine (`sources.md` §1C: find the official site, open its search or fare calendar, read with `fare_page_reader.js`; ~2 tries / ~5 min per airline). Works for any airline; `scripts/browser/accelerators/` has optional shortcuts for a few. Use the airline price (✅ off.). If the site can't be used, keep the meta-search price as final (§1D: airline-sold price on Google Flights via `google_flights_booking.js`, else Skyscanner) with its mark and a `fallback` reason, and tell the user. Sum legs in code.
- **Stay**: one search per destination on Booking + Hostelworld (+ Airbnb if allowed) with exact dates and the user's stay rules (`booking_search.js`, `hostelworld_search.js`, `airbnb_search.js`); take the cheapest that meets them. Hostelworld cards are per night, Airbnb cards are the stay total with fees.
- **Rank** by total (transport + stay + a labelled ✏️ allowance for local transport and sights) and fit with interests.

## 4. Shortlist — STOP here

Show 8–12 candidates (or the number asked):

| # | Destination | Dates | Full days | How (direct / via hub + wait / flight + bus) | Transport A/R (price + where it was read) | Cheapest stay that fits | Est. total | Why it fits | Watch out |

Below it: what was searched (sites, airports, date pairs) and what was not; any captcha that blocked a site; which prices are the airline's own and which come from a meta-search (and why). Ask the user to pick 1–4 (multiple-choice tool if available). **Don't start deep planning before they answer.**

## 5. Deep plan

For the picks, follow **trip-plan** from step 2 onward, reusing everything collected (interview, confirmed flights, stay results). Several picks → one output with a chooser.

## 6. Deliver

Build `trip.json` (with the main destination's `theme` for HTML/PDF: `outputs.md`, "Country theme"), run `python3 scripts/check_trip.py trip.json` and fix every error, then render in the chosen format (`outputs.md`; `scripts/render.py`, styles in `assets/style.css`). Final reply: 2–4 lines on the result, an honest list of what could not be verified and why — including every price taken from Google Flights/Skyscanner instead of the operator (`check_trip.py` lists them) — and the main sources. Offer to save new answers to the traveller profile.
