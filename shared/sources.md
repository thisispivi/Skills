# Where to look, and how

Recipes for collecting real data, for **any departure city, any destination, any operator**.
Use a browser tool when the environment has one: most of these sites need a real page. Run snippets
(`scripts/browser/`) **inside a tab already on the site**. Placeholders: `{FROM}`/`{TO}` IATA codes,
`{CUR}` the user's currency (ISO code), `{MKT}` the user's country (ISO 2-letter, where they buy),
dates as the site expects. URLs were working on 2026-11-27; sites change, so if one fails, read
the page instead.

## 0. When a site asks "are you a person?" (captcha)

Some sites (Skyscanner often, some airlines) show a captcha or "press and hold" check. **Never try to
solve or get around it yourself.**
1. Stop and tell the user which site and page: "Skyscanner is showing a captcha — please solve it in
   the browser, then write *done*." Keep working on other sites meanwhile.
2. In the Claude desktop app the user opens the browser pane (Cmd/Ctrl+Shift+B) and solves it; in
   other agents, ask them to take control of the browser.
3. When they say done, re-read the same page and continue.
4. If the user said they won't solve captchas, or isn't around (scheduled run), skip that site, use
   the next source in the chain below, and say so in the output.

## 1. Flights — find on a meta-search, confirm on the airline

**The chain, for every flight leg:**

| Step | Source | Mark in the dossier |
|---|---|---|
| Find | Skyscanner (A) and Google Flights (B) | — |
| Confirm | the **operating airline's own site** (C) | ✅ off. |
| If C fails | Google Flights "booking options": the price **sold by the airline itself** (D) | ✅ Google Flights + reason |
| If D has none | Skyscanner's price for the airline's own site, else the cheapest reputable agency, named (D) | ✅ Skyscanner / ✅ {agency} + reason |

Meta-search prices are taken as final **only** when step C failed, and the output always says so
(see `verification.md` rule 1). In tests the airline was often cheaper than the meta-search
(a 4-flight self-transfer: 138 on Skyscanner, 121.17 on the airline), so step C is worth doing.

### A. Discover with Skyscanner (all airlines at once, self-transfers included)
Always open Skyscanner **in English with the user's market and currency**, so prices are those the
user would see and the parser works in every country:
- **One route**: `https://www.skyscanner.net/transport/flights/{from}/{to}/{yymmdd}/{yymmdd}/?adultsv2={n}&cabinclass=economy&rtn=1&preferDirects=false&currency={CUR}&market={MKT}&locale=en-GB` (lowercase codes; omit the return date and use `rtn=0` for one-way; city codes like `lond`, `rome`, `tyoa` cover all airports).
- **Everywhere** from an airport or city: `https://www.skyscanner.net/transport/flights-from/{from}/{yymmdd}/{yymmdd}/?adultsv2={n}&cabinclass=economy&rtn=1&preferDirects=false&currency={CUR}&market={MKT}&locale=en-GB` → countries "from X", direct or with stops; open a country to see its cities. Run it for each date pair you compare.
- skyscanner.net redirects to the market's own domain and keeps English. Read with `skyscanner_results.js`; sort its list by price yourself (the page shows only the first batch until you press "Show more results").
- **Flags to carry into the dossier:** *self-transfer* (separate tickets, no protection), *change of airport* (add the transfer time and cost, or drop the option), *+1* (arrives next day), overnight layovers.
- Respect the user's connection rules: drop airport changes and overnight layovers unless allowed; never combine a connection with a bus/train unless the user changed that rule.

### B. Second net: Google Flights (and route lists)
- `https://www.google.com/travel/flights/search?q=Flights%20from%20{FROM}%20to%20{TO}%20on%20{YYYY-MM-DD}%20through%20{YYYY-MM-DD}&hl=en&gl={MKT}&curr={CUR}` (round trip) or `…?q=One%20way%20flights%20from%20{FROM}%20to%20{TO}%20on%20{YYYY-MM-DD}&hl=en&gl={MKT}&curr={CUR}`. Read with `google_flights_results.js`. Always `hl=en`.
- Google Flights does **not** build self-transfers between low-cost carriers; Skyscanner does.
- **Who flies where**: the airport's English Wikipedia article ("Airlines and destinations") lists every carrier and route, seasonal ones included: `wiki_airport_routes.js`. Use it to catch carriers or seasonal routes the meta-searches showed poorly.

### C. Confirm on the airline — the generic routine (any airline in the world)
For each leg of the 3–5 itineraries that matter (trip-explore: the best itinerary of each top candidate):

1. **Identify the leg**: operating airline, flight number, date, times. Google Flights' booking page gives flight numbers (`google_flights_booking.js` → `legs`); Skyscanner shows airlines and times.
2. **Find the airline's official site**: the airline's name in a web search, or the "Book with {airline}" seller on Google Flights. Check the domain is the airline's, not an agency. If an accelerator exists for it (`scripts/browser/accelerators/`), you may use it as a shortcut.
3. **Open the search on the airline's site**, in this order of preference:
   a. a link on the site that already carries route and date (fare calendar, "cheap flights from X to Y" route pages, a search URL from a previous search on that site: change its codes and dates);
   b. the search form on the home page. Set the browser to a desktop-size window first (mobile layouts hide fields behind overlays). Reject non-essential cookies; close promo popups (Escape or the close button). Type the airport code in origin/destination and pick the suggestion with the matching code; set one-way for single legs of a self-transfer; enter dates and the number of travellers; search.
   Never log in, never enter personal data, never go past the fare-selection page.
4. **Read the result** with `fare_page_reader.js` (any language and currency) or the page-text tool: match the card by flight number or departure time. Record the price for the user's travellers, the fare brand, what bags it includes compared with the user's bags (if the user's bag needs a higher fare or an add-on shown on the page, add it; otherwise say it's extra), seats-left warnings, currency, read time.
5. **Time box**: at most ~2 attempts or ~5 minutes per airline. Then go to D. Count it as failed when: the site shows a captcha the user can't solve now; bot protection blocks it (403/429, "access denied", endless loading); it shows prices only after login; the date isn't on sale; the form fights back after two tries; or the airline sells this route only through partners.
6. Sum legs in code. A one-ticket connection is priced as a whole (confirm the whole itinerary, not the legs).

Tested on 2026-11-27 with two airlines that have no script: **Vueling** — the site's own fare-calendar link (step 3a) gave 191 € for the date, the same as Google's airline-sold price; **Viva Aerobus** (US → Mexico, USD) — the date picker didn't respond after two tries, so the routine fell back to Google Flights' price sold by Viva itself ($274, VB101) with that reason.

### D. Fallback: keep the meta-search price, and say so
- First choice: on Google Flights, open the itinerary's **booking options** (click the result; for round trips also the return) and run `google_flights_booking.js`. Use the option sold by the **airline itself** (`airline_options`): it is the airline's price as Google read it. Mark ✅ Google Flights.
- If Google lists no airline seller: Skyscanner's price for the airline's own site (on the itinerary's booking panel), mark ✅ Skyscanner; else the cheapest **reputable agency**, named, mark ✅ {agency}, and warn that agency bookings make changes and refunds harder.
- Always record **why** C failed (`fallback` field in `trip.json`: "airline site: captcha", "login required", "bot protection", "not on sale yet", "no time: shortlist stage"…). The dossier shows it next to the price and the final reply lists every such leg.

### E. Self-transfer scan (optional deep step)
Skyscanner already builds self-transfers. For an exhaustive check (e.g. Skyscanner blocked), collect one-way legs for the dates (Google Flights one-way searches, airline fare calendars, accelerators) as `legs.json` and pair them with `scripts/pair_legs.py` (gap 2–20 h by default, rules from the interview). Separate tickets give **no protection**; flag waits under 3 h and airport changes.

## 2. Buses, trains, ferries — same chain

- **Find**: Google Maps directions (transit), Rome2rio, and regional aggregators: Omio, Trainline, Busbud, BlaBlaCar, Wanderu (North America), 12Go (Southeast Asia), redBus (India, Latin America), Bookaway, Direct Ferries. They show which operators run the route.
- **Confirm** on the **operator's own site** (national railway, bus company, ferry line) with the same generic routine as §1C: search form or a URL with route and date, read with `fare_page_reader.js`, record times, price, seats left, read time. Mark ✅ off.
- **Fallback** if the operator's site can't be used: the aggregator's price for that exact departure, named (✅ {aggregator}) with the reason; if only a timetable is available, 🕓.
- **Flight + ground combos**: departure at least **2 h after landing** on the way out; arrive at the airport at least **3 h before** the flight on the way back; list later departures as a backup. They're separate tickets — say so.
- If the date isn't on sale yet: query a near sample date, mark 🕓 and say when sales open.

## 3. Stays — search wide

Search several platforms with the **same dates, guests and rooms**, in `{CUR}`, then compare totals for the room combination actually needed.

- **Booking.com**: `https://www.booking.com/searchresults.html?ss={city}&checkin={YYYY-MM-DD}&checkout={…}&group_adults={n}&no_rooms={r}&group_children=0&selected_currency={CUR}&nflt=review_score%3D80%3Bdistance%3D3000&order=price`. Cards → `booking_search.js`. Hotel page: room table `#hprt-table tbody tr` (occupancy, price, promo label, cancellation, rooms left); coordinates in `[data-atlas-latlng]`. Member (Genius) and promo prices need login or are temporary: show the standard price too.
- **Hostelworld**: city id from `https://prod.apigee.hostelworld.com/legacy-hwapi-service/2.2/suggestions/?text={city}`, then `https://www.hostelworld.com/pwa/s?q={City},%20{Country}&country={Country}&city={City}&type=city&id={id}&from={YYYY-MM-DD}&to={YYYY-MM-DD}&guests={n}&page=1` → `hostelworld_search.js` (prices **per night**). Open the property for the total and cancellation terms.
- **Airbnb**: `https://www.airbnb.com/s/{City}--{Country}/homes?checkin={d}&checkout={d}&adults={n}&currency={CUR}&locale=en` (add `&room_types[]=Private%20room` or `&price_max=`) → `airbnb_search.js` (cards show the **total for the stay with fees**). Open the listing to confirm total, cancellation policy and exact area.
- **Others when useful**: Google Hotels (overview → then the source), the property's own site (often cheaper or with breakfast), Vrbo, Agoda (strong in Asia), regional platforms. Unknown platform → `fare_page_reader.js` works on its results page too.
- Record: name, platform, score + review count, distance, coordinates, total, per-person-per-night, what's included, cancellation, and a link that carries dates and guests. If the same property appears on two platforms, show the cheaper and say so.

## 4. City transport

- Route, line, stop and duration: Google Maps transit where it has data; fares from the **transit authority's site**.
- Say how to pay, with a source: contactless bank card / phone wallet (yes/no, on which modes), local cards, official apps, paper tickets.
- Where Google Maps lacks transit data, say so and use local official sources or local map apps.

## 5. Sights and events

- Price, hours, **closing days and holidays**, booking windows and daily caps from the official site; otherwise a ticket platform (✅ {Platform}) or a recent guide (📘).
- Write "free" only when a source says so.
- Seasonal events (markets, festivals, matches): official dates.

## 6. Money, documents, weather

- Exchange rate: one dated quote (the central bank of the user's currency, or the ECB) used everywhere; show local ≈ home currency.
- Visas, entry rules, health requirements: official government sources only (the destination's and the user's own foreign ministry), for the user's **nationality**, dated.
- Weather and daylight: climatological averages are ✏️ unless from an official met service.

## 7. Photos (artifact and PDF only)

- Wikimedia Commons: Wikipedia lead image via `https://en.wikipedia.org/w/api.php?origin=*&action=query&format=json&redirects=1&prop=pageimages&piprop=name&titles=A|B`, file info (author, licence) via `https://commons.wikimedia.org/w/api.php?origin=*&action=query&format=json&prop=imageinfo&iiprop=url|extmetadata&iiurlwidth=520&titles=File:NAME`, search via `list=search&srnamespace=6&srsearch=QUERY filetype:bitmap`.
- If the code sandbox can't reach Wikimedia, do it from a browser tab on commons.wikimedia.org: crop to 360×270 on a canvas, export JPEG data URIs, return them in batches.
- Make a contact sheet and drop wrong images (maps, logos, another place with the same name). Credit author and licence for every photo.
