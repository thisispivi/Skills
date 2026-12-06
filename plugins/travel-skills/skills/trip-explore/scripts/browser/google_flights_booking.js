// Google Flights "booking options" page: who sells this exact itinerary and at what price.
// Usage: on a Google Flights results page (hl=en), click a result (and the return, for a round
// trip) until the page shows "Booking options"; then run this.
// Each option says whether the seller is the airline itself ("Airline") or an agency (OTA).
// The airline's own price here is what Google read from the airline: use it as the fallback
// price when the airline's site can't be checked directly (mark it "✅ Google Flights", say why).
await new Promise(r => setTimeout(r, 2500));
const labels = [...new Set([...document.querySelectorAll('[aria-label]')].map(e => e.getAttribute('aria-label')).filter(t => /^Continue to book with /.test(t)))];
const text = document.body.innerText.replace(/\s+/g, ' ');
const options = labels.map(t => {
  const m = t.match(/^Continue to book with (.+?)( airline)? for ([\d,.]+) (.+)$/) || [];
  return { seller: m[1], is_airline: !!m[2], price: m[3] && +m[3].replace(/,/g, ''), currency: m[4] };
});
const flights = [...text.matchAll(/(\d{1,2}:\d{2} [AP]M) ([A-Z]{3}) (\d{1,2}:\d{2} [AP]M)(\+\d)? ([A-Z]{3}) (Nonstop|\d stops?)[^A-Z]*?(\d+ hr(?: \d+ min)?|\d+ min)([A-Z][^€$£\d]*)/g)]
  .map(m => ({ dep: m[1], from: m[2], arr: m[3] + (m[4] || ''), to: m[5], stops: m[6], duration: m[7], carriers: m[8].trim().slice(0, 80) }));
// Flight numbers are not printed on the page but are inside the URL's tfs parameter
// (each leg: date, from, to, carrier code "*\x02XX", number "2\x04NNNN").
let legs = [];
try {
  const tfs = new URL(location.href).searchParams.get('tfs');
  const bin = atob(tfs.replace(/-/g, '+').replace(/_/g, '/') + '==='.slice((tfs.length + 3) % 4));
  legs = [...bin.matchAll(/\n\x03([A-Z]{3})\x12\n(\d{4}-\d{2}-\d{2})\x1a\x03([A-Z]{3})\*\x02([A-Z0-9]{2})2[\s\S](\d{1,4})/g)]
    .map(m => ({ date: m[2], from: m[1], to: m[3], flight: m[4] + m[5] }));
} catch (e) { /* URL format changed: read flight numbers on the airline's page instead */ }
({
  url: location.href, read_at: new Date().toISOString(),
  legs,
  flights,
  bags: (text.match(/(?:\d+ carry-on bag|1st checked bag|No carry-on|Carry-on bag)[^.]*?(?=\d+ carry-on|1st checked|Bag fee|Baggage conditions|Booking options)/g) || []).map(s => s.trim()),
  airline_options: options.filter(o => o.is_airline),
  agency_options: options.filter(o => !o.is_airline),
  note: options.length ? undefined : 'No booking options found: click the flight(s) first, or Google shows only "Book on airline" with no price.',
});
