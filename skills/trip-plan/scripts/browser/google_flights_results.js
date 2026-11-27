// Google Flights: parse the open results page.
// Usage: https://www.google.com/travel/flights/search?q=Flights%20from%20{FROM}%20to%20{TO}%20on%20{YYYY-MM-DD}%20through%20{YYYY-MM-DD}&hl=en&gl={MKT}&curr={CUR}
//        (one way: q=One%20way%20flights%20from%20{FROM}%20to%20{TO}%20on%20{YYYY-MM-DD})
// Use hl=en so the labels parse (any market and currency work). Then click a result and run
// google_flights_booking.js to see who sells it and the airline's own price.
await new Promise(r => setTimeout(r, 2500));
const labels = [...new Set([...document.querySelectorAll('[aria-label]')].map(e => e.getAttribute('aria-label')).filter(t => /^From \d[\d,]* \w+/.test(t) && /Leaves /.test(t)))];
const options = labels.map(t => ({
  price: +(t.match(/^From ([\d,]+)/)[1].replace(/,/g, '')),
  currency: (t.match(/^From [\d,.]+ ([^.]+?)\./) || [])[1],  // e.g. euros, US dollars, British pounds
  round_trip: /round trip/.test(t),
  stops: /Nonstop/.test(t) ? 0 : +((t.match(/(\d+) stops? flight/) || [])[1] || 0),
  airlines: (t.match(/flight with ([^.]+)\./) || [])[1],
  leaves: (t.match(/Leaves (.+?) at ([\d:]+ [AP]M) on ([^,]+, [^ ]+ \d+)/) || []).slice(1).join(' | '),
  arrives: (t.match(/arrives at (.+?) at ([\d:]+ [AP]M) on ([^,]+, [^ ]+ \d+)/) || []).slice(1).join(' | '),
  duration: (t.match(/Total duration ([^.]+)\./) || [])[1],
  layovers: [...t.matchAll(/is a ([^.]+?) layover at ([^.]+?)(?: in [^.]+)?\./g)].map(m => m[1] + ' at ' + m[2]),
  no_cabin_bag: /does not include overhead bin access/.test(t),
}));
({ url: location.href, read_at: new Date().toISOString(), n: options.length, options: options.sort((a, b) => a.price - b.price) });
