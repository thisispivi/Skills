// Booking.com, run on a search results page, e.g.
// https://www.booking.com/searchresults.html?ss=Ljubljana&checkin=2026-12-26&checkout=2026-12-31&group_adults=1&no_rooms=1&group_children=0&selected_currency=EUR&nflt=review_score%3D80%3Bdistance%3D3000&order=price
// Optional: set DETAIL to a list of hotel URLs to read the room table (price, promo, cancellation) and coordinates.
const P = { DETAIL: [] };
await new Promise(r => setTimeout(r, 2000));
const t = (c, s) => c.querySelector(s)?.innerText.replace(/\s+/g, ' ').trim() || '';
const list = [...document.querySelectorAll('[data-testid="property-card"]')].map(c => ({
  name: t(c, '[data-testid="title"]'), score: t(c, '[data-testid="review-score"]'), distance: t(c, '[data-testid="distance"]'),
  price_total: t(c, '[data-testid="price-and-discounted-price"]'), unit: t(c, '[data-testid="recommended-units"]').slice(0, 140),
  url: (c.querySelector('a[data-testid="title-link"]')?.href || '').split('?')[0] }));
const details = [];
for (const u of P.DETAIL) {
  const q = location.search.match(/checkin=[^&]+&checkout=[^&]+/)?.[0] || '';
  const h = await fetch(u + (u.includes('?') ? '&' : '?') + q + '&group_adults=1&no_rooms=1&selected_currency=EUR', { credentials: 'include' }).then(r => r.text());
  const d = new DOMParser().parseFromString(h, 'text/html');
  details.push({ url: u, latlng: d.querySelector('[data-atlas-latlng]')?.getAttribute('data-atlas-latlng'),
    rooms: [...d.querySelectorAll('#hprt-table tbody tr')].slice(0, 8).map(r => r.textContent.replace(/\s+/g, ' ').trim().slice(0, 320)) });
}
({ url: location.href, read_at: new Date().toISOString(), heading: document.querySelector('h1')?.innerText, n: list.length, list, details });
