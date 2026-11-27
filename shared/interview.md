# Interview: the question bank

Ask before researching anything. The goal is to never research twice because of a missing answer.

## How to ask

- Talk in the user's language.
- Ask in **one round, grouped into screens of at most 4 questions**. If the environment has a tool for multiple-choice questions, use it, put the recommended option first and mark it "(recommended)"; the user can always type their own answer. Otherwise ask in plain text as a short numbered list with suggested answers in brackets.
- **Skip what you already know.** Before asking, read the traveller profile (see `profile.md`) and anything the user already said. Show known answers in one line ("Using your profile: from {home airport}, backpack only, hostels OK, already visited {countries} — say if anything changed") instead of asking again.
- Only the questions marked **[core]** are always needed. Ask **[detail]** questions only when the core answers make them relevant (e.g. room split only for groups).
- If an answer leaves an ambiguity that would change a lot of work, ask once more. Otherwise choose, state your reading at the top of the output, and go on.

## Screen 1 — the trip

1. **[core] Output** — format: interactive page (artifact/HTML), PDF, or Markdown (lightest, uses the fewest tokens: no photos or maps). And the language of the output (default: the user's language).
2. **[core] Departure** — home city and airports, the country they book from and their currency (for prices in the right market). [detail] Other airports they'd travel to, and how (train, bus, car, cheap feeder flight); max time to reach them.
3. **[core] Dates** — window, trip length (min–max days, and minimum number of *full* days on site), flexibility. [detail] Days that must be at home (e.g. back for New Year's Eve).
4. **[core] Travellers** — how many, rough ages (children? seniors?). [detail] Room split; same accommodation for everyone.

## Screen 2 — money and connections

5. **[core] Budget** — total or per person; what it includes (flights, stays, local transport, tickets, food). Hard cap or soft target.
6. **[core] Price rules** — include temporary sales (flash deals, seasonal sales, member prices) or only standard prices? Refundable only? Booking through agencies OK, or airlines/operators only?
7. **[core] Connection style** — pick one or more:
   - direct flights only;
   - up to 1 stop on one ticket;
   - "Skyscanner-style" self-transfer on separate tickets (long or overnight layovers in the airport);
   - direct flight + bus/train/ferry to the destination.
   Default rule unless the user says otherwise: **either** a connecting flight **or** a direct flight + ground transport — never a connection followed by a bus/train.
8. **[detail] Layover limits** — min and max layover; overnight in the airport OK? Airport changes in the same city (landing at one airport, leaving from another) OK? Night buses/trains OK? Arrival/departure hours to avoid.
8b. **[core, if a browser is used] Captchas** — "Sites like Skyscanner and some airlines sometimes ask *are you a person?*. Can you solve it in the browser when I ask, or should I skip those sites?" (Never solve it yourself.) If they skip, prices from blocked sites come from the next source in the chain and are flagged.

## Screen 3 — comfort

9. **[core] Bags** — under-seat bag only, cabin trolley (weight), checked bag.
10. **[core] Stays** — types allowed (dorm bed, private room in hostel, hotel, apartment/Airbnb, guesthouse), minimum score and minimum number of reviews, location (centre / near station), free cancellation, must-haves (private bathroom, kitchen, breakfast).
11. **[detail] Getting around** — rule for choosing between transport modes (e.g. "fly only if it saves 3+ hours counting airport time"), car rental OK, driving licence.
12. **[detail] Loyalty / discounts** — airline or hotel memberships, youth/student cards, rail passes.

## Screen 4 — what the trip is for

13. **[core] Interests** — big cities, history, nature, food, museums, nightlife, sport (matches, stadiums), events, Christmas markets, beaches, hiking…; must-sees and things to avoid.
14. **[core] Pace** — slow / medium / intense.
15. **[core] Exclusions** — countries or cities already visited or not wanted (read the profile first; a travel log the user points to is a valid source).
16. **[detail] Constraints** — mobility, heat/cold tolerance, diet, health, fear of flying, night travel.
17. **[core for international trips] Documents** — nationality (for visas and entry rules), passport or national ID, passport expiry.
18. **[core] Number of proposals** (1–4) and how they should differ (place, dates, budget, comfort).

## Mode-specific questions

**trip-explore** also asks:
- How far: max door-to-door travel time one way, or "anywhere".
- Climate or vibe wanted (warm, snow, city, sea).
- How many shortlist candidates to show (default 8–12).

**trip-plan** also asks:
- The destination(s) and whether the route is fixed or open to suggestions (single base vs multi-stop).
- Fixed bookings already made (flights, hotel, tickets) — never re-plan those, build around them.

## After the interview

- Show a 3–5 line summary of what you understood and start; don't wait for approval unless something expensive is ambiguous.
- At the end of the session, offer to save new or changed answers to the traveller profile.
