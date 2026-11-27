# Browser snippets

Small scripts to paste into a browser tool's "run JavaScript" action, **in a tab already open on the
site** (same-origin requests are what sites accept). Edit the `P` object at the top if there is one,
run, and you get JSON back. Each snippet reads what a person would see; none of them logs in, books,
pays, or gets around a captcha or bot protection.

All of them work for **any route, any country, any operator**. Nothing here is needed for one
airline or one city.

| Snippet | Open this page first | Returns |
|---|---|---|
| `skyscanner_results.js` | a Skyscanner results page (route or "everywhere"), opened in English (see `sources.md` §1A) | options with total price, airlines, times, stops, self-transfer / airport-change flags; or place prices on "everywhere" |
| `google_flights_results.js` | a Google Flights results page with `hl=en` | options parsed from each result's aria-label |
| `google_flights_booking.js` | a Google Flights "booking options" page (after clicking a result) | flight numbers per leg, who sells it (**airline** vs agency) and at what price, bag notes — the fallback price when an airline's site can't be used |
| `fare_page_reader.js` | **any** operator's results page: airline, bus, train, ferry | every fare card on the page with its prices, times, flight/train numbers and seats-left warnings, in any language and currency; also says if the page is a captcha or needs login |
| `wiki_airport_routes.js` | the airport's Wikipedia article (English) | airline → destinations (seasonal marked) |
| `booking_search.js` | a Booking.com search results page | properties: name, score, reviews, distance, price, unit, link |
| `hostelworld_search.js` | a Hostelworld search results page | properties: rating, reviews, distance, private/dorm price per night, link |
| `airbnb_search.js` | an Airbnb search results page | listings: name, type, rating, reviews, total for the stay, free cancellation, link |

`accelerators/` holds optional shortcuts for a few operators with public fare calendars (see its
README). The skills never depend on them.

If a snippet returns nothing, the site changed: read the page with the browser's page-text tool,
or run `fare_page_reader.js`, and fix the snippet later.
