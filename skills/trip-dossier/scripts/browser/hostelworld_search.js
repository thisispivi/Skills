// Hostelworld, run on a search results page, e.g.
// https://www.hostelworld.com/pwa/s?q=Ljubljana,%20Slovenia&country=Slovenia&city=Ljubljana&type=city&id=306&from=2026-12-26&to=2026-12-31&guests=1&page=1
// (city id: https://prod.apigee.hostelworld.com/legacy-hwapi-service/2.2/suggestions/?text=Ljubljana)
// Prices on cards are PER NIGHT. Open the property page for the total and cancellation terms.
await new Promise(r => setTimeout(r, 2500));
const TYPES = /(Hostel|Hotel|Bed and Breakfast|Guesthouse|Apartment|Campsite)/;
const seen = new Set();
const list = [...document.querySelectorAll('.property-info-container')].filter(c => /from city centre/.test(c.innerText)).map(c => {
  const s = c.innerText.replace(/\s+/g, ' ');
  const a = c.closest('a') || c.parentElement?.querySelector('a[href*="hosteldetails"]');
  const card = (a || c).innerText.replace(/\s+/g, ' ');
  return {
    type: (s.match(TYPES) || [])[1],
    name: s.split(/ \d\.\d /)[0].replace(new RegExp('^.*?' + TYPES.source + '\\s*(★+\\s*)?'), '').trim(),
    rating: +(s.match(/ (\d\.\d) /) || [])[1] || null,
    reviews: +(s.match(/\((\d+)\)/) || [])[1] || null,
    distance: (s.match(/([\d.]+km) from city centre/) || [])[1],
    private_from_per_night: (s.match(/Privates From ([€£$][\d.,]+)/) || [])[1] || null,
    dorm_from_per_night: (s.match(/Dorms From ([€£$][\d.,]+)/) || [])[1] || null,
    free_cancellation: /Free Cancellation/i.test(card),
    url: a?.href?.split('#')[0] };
}).filter(x => x.url && !seen.has(x.url) && seen.add(x.url));
({ url: location.href, read_at: new Date().toISOString(), note: 'prices per night', n: list.length, list });
