// easyJet fares, run in a tab on easyjet.com. Every flight on a route in a date range, with times and price.
const P = { FROM: 'MXP', TO: 'BGY', START: '2026-12-26', END: '2027-01-06', CURRENCY: 'EUR', BOTH_WAYS: true };
async function get(a, b) {
  const u = `/api/routepricing/v3/searchfares/GetAllFaresByDate?departureAirport=${a}&arrivalAirport=${b}&currency=${P.CURRENCY}&departureDateFrom=${P.START}&departureDateTo=${P.END}`;
  const j = await fetch(u, { credentials: 'include' }).then(r => r.json());
  return j.map(f => ({ from: f.departureAirport, to: f.arrivalAirport, dep: f.departureDateTime.slice(0, 16), arr: f.arrivalDateTime.slice(0, 16), price: f.outboundPrice, carrier: 'U2', flight: 'U2' + f.flightNumber }));
}
const legs = [...await get(P.FROM, P.TO), ...(P.BOTH_WAYS ? await get(P.TO, P.FROM) : [])];
({ source: 'easyjet.com route pricing', read_at: new Date().toISOString(), n: legs.length, legs, note: 'Empty = easyJet does not fly this route in these dates. Confirm on the booking page.' });
