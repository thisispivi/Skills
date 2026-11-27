// Generic reader for ANY booking or results page (airline, bus, train, ferry, hotel).
// It does not know the site: it finds every price on the page, grows each one into the
// smallest card/row around it (one trip, one fare, one calendar day…), and returns those
// cards with the times, flight/train numbers and "seats left" warnings found in them.
// Works in any language and currency. You then match the cards to the leg you need.
// Usage: open the site's results page for the exact route, date and travellers, reject
// non-essential cookies, close popups, scroll if results load lazily, then run this.
const P = { WAIT_MS: 2000, MAX_CARDS: 80, MAX_CHARS: 300, CARD_CHARS: 280 };
await new Promise(r => setTimeout(r, P.WAIT_MS));
const CUR = '(?:€|£|\\$|US\\$|A\\$|C\\$|R\\$|¥|₩|₹|₺|₽|₴|₪|₫|฿|₱|zł|Kč|Ft|kr|lei|лв|CHF|EUR|GBP|USD|PLN|CZK|HUF|RON|BGN|SEK|NOK|DKK|ISK|TRY|JPY|KRW|CNY|HKD|TWD|SGD|AUD|NZD|CAD|MXN|BRL|ARS|CLP|COP|PEN|INR|THB|VND|IDR|MYR|PHP|AED|SAR|QAR|ILS|EGP|MAD|ZAR)';
const NUM = '\\d{1,3}(?:[.,\\u00a0\\u202f ]\\d{3})*(?:[.,]\\d{1,2})?|\\d+(?:[.,]\\d{1,2})?';
const pre = new RegExp(`${CUR}\\s?(?:${NUM})`, 'g'), post = new RegExp(`(?:${NUM})\\s?${CUR}(?![A-Za-z])`, 'g');
const prices = t => { const a = t.match(pre) || [], b = t.match(post) || []; return [...new Set(a.length >= b.length ? a : b)]; };
const timeRe = /\b(?:[01]?\d|2[0-3])[:.][0-5]\d(?:\s?[AaPp]\.?[Mm]\.?)?(?!\d)/g;
const numRe = /\b(?:[A-Z]{2}|[A-Z]\d|\d[A-Z])\s?\d{2,4}[A-Z]?\b/g;
const warnRe = /\b\d+\s*(?:seats?|posti|plazas?|places?|Plätze|lugares|miejsc\w*|míst\w*|lugar\w*)\b[^.,;]{0,25}|last seats?|ultimi posti|últimas plazas|sold out|esaurit\w*|agotad\w*|ausgebucht|complet\w*/gi;
const T = e => (e.innerText || '').replace(/\s+/g, ' ').trim();
const visible = e => { const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0 && getComputedStyle(e).visibility !== 'hidden'; };
const skip = new Set(['SCRIPT', 'STYLE', 'NOSCRIPT', 'svg', 'SVG', 'path', 'HEAD', 'OPTION', 'SELECT']);
// 1. leaves: elements showing a price that no child element shows on its own
const leaves = [...document.querySelectorAll('body *')].filter(e => {
  if (skip.has(e.tagName) || !visible(e)) return false;
  const t = T(e); if (t.length > 120 || !prices(t).length) return false;
  return ![...e.children].some(c => prices(T(c)).length);
});
// 2. grow each leaf into its card: stop before the parent gets long or holds a 2nd trip
const card = e => { let c = e;
  while (c.parentElement && c.parentElement !== document.body) {
    const t = T(c.parentElement);
    if (t.length > P.CARD_CHARS || (t.match(timeRe) || []).length > 2 || prices(t).length > 4) break;
    c = c.parentElement; }
  return c; };
const cards = [...new Set(leaves.map(card))];
const seen = new Set(), out = [];
for (const c of cards) {
  const text = T(c); if (seen.has(text)) continue; seen.add(text);
  out.push({
    text: text.slice(0, P.MAX_CHARS),
    prices: prices(text),
    times: [...new Set(text.match(timeRe) || [])],
    numbers: [...new Set(text.match(numRe) || [])],
    warnings: [...new Set(text.match(warnRe) || [])],
    struck_price: c.querySelector('s, del, strike') ? T(c.querySelector('s, del, strike')) : undefined,
  });
  if (out.length >= P.MAX_CARDS) break;
}
const body = document.body.innerText;
({
  url: location.href, title: document.title, read_at: new Date().toISOString(),
  blocked: (/captcha|are you a (human|robot|person)|verify you are (a )?human|access denied|unusual traffic|press (and|&) hold/i.test(body) && body.length < 4000) || undefined,
  needs_login: /log ?in to see|sign in to (see|view) (the )?price/i.test(body) || undefined,
  n: out.length, cards: out,
});
