// Wikipedia: airline -> destinations table of the airport article open in this tab.
// Usage: the airport's English Wikipedia article, e.g. https://en.wikipedia.org/wiki/{Airport_name}
const t = [...document.querySelectorAll('table.wikitable')].find(t => /Airlines/i.test(t.querySelector('th')?.innerText || ''));
let res;
if (!t) res = ({ error: 'no "Airlines and destinations" table on this page' });
else {
  const rows = [...t.querySelectorAll('tbody tr')].map(r => r.querySelectorAll('td')).filter(c => c.length >= 2).map(c => {
    const txt = c[1].innerText.replace(/\[\d+\]/g, '').replace(/\s+/g, ' ').trim();
    const [regular, ...rest] = txt.split(/Seasonal(?: charter)?:/);
    const split = s => (s || '').split(',').map(x => x.trim()).filter(Boolean);
    return { airline: c[0].innerText.trim(), destinations: split(regular), seasonal: split(rest.join(',')) };
  });
  res = ({ airport: document.title.replace(' - Wikipedia', ''), read_at: new Date().toISOString(), routes: rows });
}
res;
