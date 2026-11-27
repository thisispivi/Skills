// Wizz Air timetable, run in a tab on wizzair.com. Routes from FROM and price per day (with departure times) to TO.
// Arrival times are not in the timetable: read them on the booking page or Google Flights.
// The detailed search API is bot-protected: don't call it; read the booking page instead:
// https://wizzair.com/en-gb/booking/select-flight/FROM/TO/YYYY-MM-DD/YYYY-MM-DD-or-null/1/0/0/null
const P = { FROM: 'BGY', TO: 'VCE', START: '2026-12-26', END: '2027-01-06' };
const api = (document.documentElement.outerHTML.match(/apiUrl:"([^"]+)"/) || [])[1];
let res;
if (!api) res = { error: 'apiUrl not found: reload wizzair.com' };
else {
  const map = await fetch(api + '/asset/map?languageCode=en-gb', { credentials: 'include' }).then(r => r.json());
  const me = map.cities.find(c => c.iata === P.FROM);
  const routes = (me?.connections || []).map(c => ({ iata: c.iata, from: c.operationStartDate?.slice(0, 10), direct: c.isDirectFlight }));
  let fares = [];
  if (P.TO) {
    const body = { flightList: [{ departureStation: P.FROM, arrivalStation: P.TO, from: P.START, to: P.END }, { departureStation: P.TO, arrivalStation: P.FROM, from: P.START, to: P.END }], priceType: 'regular', adultCount: 1, childCount: 0, infantCount: 0 };
    const j = await fetch(api + '/search/timetable', { method: 'POST', credentials: 'include', headers: { 'content-type': 'application/json' }, body: JSON.stringify(body) }).then(r => r.json());
    fares = [...(j.outboundFlights || []), ...(j.returnFlights || [])].filter(f => f.price?.amount).map(f => ({ from: f.departureStation, to: f.arrivalStation, date: f.departureDate.slice(0, 10), price: f.price.amount, currency: f.price.currencyCode, departures: f.departureDates.map(d => d.slice(11, 16)) }));
  }
  res = { source: 'wizzair.com timetable', read_at: new Date().toISOString(), routes, fares };
}
res;
