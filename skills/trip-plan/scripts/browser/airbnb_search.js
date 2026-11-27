// Airbnb, run on a search results page, e.g.
// https://www.airbnb.com/s/Ljubljana--Slovenia/homes?checkin=2026-12-26&checkout=2026-12-31&adults=1&currency=EUR&locale=en
// The card price is the TOTAL for the stay including fees ("€612 total"). Open the listing to confirm.
await new Promise(r => setTimeout(r, 3000));
const seen = new Set();
const list = [...document.querySelectorAll('[itemprop="itemListElement"]')].map(c => {
  const s = c.innerText.replace(/\s+/g, ' ');
  const tot = s.match(/([€£$][\d.,]+) total/); const orig = s.match(/originally ([€£$][\d.,]+)/);
  const r = s.match(/([\d.]+) out of 5 average rating, (\d+) reviews?/);
  return { name: c.querySelector('[data-testid="listing-card-name"]')?.innerText, type: c.querySelector('[data-testid="listing-card-title"]')?.innerText,
    rating: r ? +r[1] : (/New/.test(s) ? 'new' : null), reviews: r ? +r[2] : 0, guest_favorite: /Guest favorite/.test(s),
    total: tot?.[1], original_total: orig?.[1] || null, free_cancellation: /Free cancellation/i.test(s),
    url: (c.querySelector('a[href*="/rooms/"]')?.href || '').split('?')[0] };
}).filter(x => x.url && !seen.has(x.url) && seen.add(x.url));
({ url: location.href, read_at: new Date().toISOString(), n: list.length, list });
