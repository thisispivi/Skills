# Data you can trust

The traveller will book on these numbers. **A made-up number is worse than a gap.**

## The rules

1. **Flights (and buses, trains, ferries): found on a meta-search, confirmed on the operator's own site** with the generic routine in `sources.md` §1C — for any operator, no special script needed. The dossier shows the operator's price (✅ off.). When the operator's site can't be used (captcha the user can't solve, bot protection, login wall, not on sale, time box exceeded), the meta-search price is **taken as final**: the airline-sold price on Google Flights first, then Skyscanner, then a named agency (`sources.md` §1D). It is marked with where it was read (✅ Google Flights, ✅ Skyscanner, ✅ {agency}), carries a `fallback` reason, and the user is told — next to the price in the dossier and in the final reply.
2. **Bookable items are read, never estimated.** Flights, buses, trains, beds and rooms, attraction tickets: read the price on the page where it can be booked, for the exact dates, number of travellers and bags. If you can't read it, write `n.v.` and give the link — do not fill in a "typical" price.
3. **Every number has a source and a time.** Record value, URL, the date and time it was read, and the source type (legend below). Show the read time in the output header.
4. **Totals are computed in code** (scripts/budget.py or any code tool), not in your head. Same for currency conversions, with one dated rate used everywhere.
5. **Say what a price includes.** Bags, fees, tourist tax, cleaning fee (Airbnb), service fee, breakfast, refundability.
6. **Re-check before delivering** if more than ~6 hours passed since a price was read, or if it was a limited offer or "X seats left".
7. **Weekdays match dates; nothing is scheduled on its closing day;** connections have their margins (see `sources.md`).
8. **Captcha?** Ask the user to solve it in the browser and wait (see `sources.md` §0). Never solve or bypass it yourself.
9. **No browser? Downgrade honestly.** Without page access, prices from web search are marked 📘 or ✏️ and the output says clearly that they must be checked before booking.
10. **Facts in stories** (history, fun facts) only when well known and certain; leave out anything unsure.

## Legend (translate into the output language)

| Mark | Meaning |
|---|---|
| ✅ off. | official site of the operator, venue or government |
| ✅ {Platform} | bookable price on a platform (Booking, Hostelworld, Airbnb…), for the exact search |
| ✅ Google Flights / ✅ Skyscanner | price read on the meta-search for this exact itinerary, used because the operator's site couldn't be checked; the reason is shown next to it |
| 🔎 | meta-search price during research (shortlist), not yet confirmed — before delivery it becomes ✅ off. or a fallback mark with a reason |
| ✅ press | figure reported by a newspaper |
| 🕓 | operator's current timetable or fare; the timetable for the travel date may change or not be on sale yet |
| 📘 | guidebook, blog, aggregator — not official |
| ✏️ | your estimate (food, taxis) — always labelled |
| n.v. | not verified |

## Honest wording

- Never call a price "guaranteed". Use "read on {site} at {time}".
- When a sale or member price is used, show the standard price next to it.
- In the final reply, list what could **not** be verified and why, and every price taken from a meta-search instead of the operator, with the reason.
