// Ryanair fare engine, run in a tab on ryanair.com.
// Returns the routes from FROM and, for each route (or only TO), the cheapest fare per day in [START, END],
// as one-way legs ready for scripts/pair_legs.py. Then confirm the chosen dates on the booking page:
// https://www.ryanair.com/it/it/trip/flights/select?adults=1&teens=0&children=0&infants=0&isConnectedFlight=false&discount=0&isReturn=true&promoCode=&dateOut=YYYY-MM-DD&dateIn=YYYY-MM-DD&originIata=XXX&destinationIata=YYY
const P = { FROM: 'BGY', TO: null /* e.g. 'BUD' or null for all */, START: '2026-12-26', END: '2027-01-06', CURRENCY: 'EUR', MARKET: 'it-it', BOTH_WAYS: true };
const days = []; for (let d = new Date(P.START); d <= new Date(P.END); d.setDate(d.getDate() + 1)) days.push(d.toISOString().slice(0, 10));
const routes = (await fetch(`/api/views/locate/searchWidget/routes/${P.MARKET.split('-')[0]}/airport/${P.FROM}`).then(r => r.json()))
  .map(r => ({ iata: r.arrivalAirport.code, name: r.arrivalAirport.name, country: r.arrivalAirport.country?.name || r.arrivalAirport.country?.code }));
async function day(o, d, to) {
  const u = `/api/farfnd/v4/oneWayFares?departureAirportIataCode=${o}${to ? '&arrivalAirportIataCode=' + to : ''}&outboundDepartureDateFrom=${d}&outboundDepartureDateTo=${d}&currency=${P.CURRENCY}&market=${P.MARKET}&limit=300`;
  try { const j = await fetch(u).then(r => r.json()); return j.fares.map(f => ({ from: o, to: f.outbound.arrivalAirport.iataCode, country_to: f.outbound.arrivalAirport.countryName, dep: f.outbound.departureDate.slice(0, 16), arr: f.outbound.arrivalDate.slice(0, 16), price: f.outbound.price.value, carrier: 'FR', flight: f.outbound.flightNumber })); }
  catch (e) { return []; }
}
const legs = (await Promise.all(days.map(d => day(P.FROM, d, P.TO)))).flat();
if (P.BOTH_WAYS) {
  const dests = P.TO ? [P.TO] : [...new Set(legs.map(l => l.to))];
  for (const x of dests) legs.push(...(await Promise.all(days.map(d => day(x, d, P.FROM)))).flat());
}
({ source: 'ryanair.com fare engine (cheapest fare per day)', read_at: new Date().toISOString(), routes, legs });
