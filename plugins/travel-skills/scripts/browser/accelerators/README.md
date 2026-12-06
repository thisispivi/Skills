# Accelerators (optional)

**The skills never need these.** Every airline, bus, train or ferry operator is handled by the
generic routine in `references/sources.md` §1C (open the operator's own site → search → read with
`../fare_page_reader.js`). An accelerator is a shortcut for one operator whose site exposes a fare
calendar or timetable that returns many days or routes in one call. Use one when it fits the trip;
ignore the folder otherwise.

Each accelerator runs in a tab already open on the operator's site and returns JSON. If it fails
(sites change), fall back to the generic routine: never retry an accelerator more than once.

| File | Operator | Open first | Gives |
|---|---|---|---|
| `ryanair_fares.js` | Ryanair | ryanair.com | routes from an airport (`/api/views/locate/searchWidget/routes/{lang}/airport/{IATA}`) and the cheapest fare per day per route (`/api/farfnd/v4/oneWayFares`) as legs for `pair_legs.py`. The availability API is bot-protected: confirm on the select page `https://www.ryanair.com/{market}/{lang}/trip/flights/select?adults=1&teens=0&children=0&infants=0&isConnectedFlight=false&discount=0&isReturn={true/false}&promoCode=&dateOut={d}&dateIn={d}&originIata={X}&destinationIata={Y}` |
| `easyjet_fares.js` | easyJet | easyjet.com | every flight with times and price for a route and date range (`/api/routepricing/v3/searchfares/GetAllFaresByDate`) |
| `wizz_timetable.js` | Wizz Air | wizzair.com | routes from an airport and the price per day with departure times (`{apiUrl}/asset/map`, `POST {apiUrl}/search/timetable`; `apiUrl` is printed in the page HTML). The detailed search is bot-protected: read times on the booking page `https://wizzair.com/en-gb/booking/select-flight/{FROM}/{TO}/{yyyy-mm-dd}/{yyyy-mm-dd or null}/1/0/0/null` |
| `flixbus_search.js` | FlixBus | flixbus.* | trips between two cities on a date: stations, times, price, transfers, seats left (`global.api.flixbus.com/search/autocomplete/cities`, `/search/service/v4/search`) |

Tested live on 2026-11-27.

## Adding an accelerator

Worth it only for an operator you search often. In a tab on the operator's site, run a normal
search and look at the page's network requests: if a JSON request returns the fares, copy its URL
pattern into a small script that calls it with same-origin `fetch` and returns
`{from, to, dep, arr, price, currency, carrier, number}` per leg (the `pair_legs.py` format).
Rules: read only what a visitor sees; no login, no booking, no getting around bot protection or a
captcha; if the endpoint answers 403/429, drop it and use the page.
