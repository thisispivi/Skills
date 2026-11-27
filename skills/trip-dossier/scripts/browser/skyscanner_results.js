// Skyscanner: parse the results page open in this tab (one route, or "everywhere").
// Open it in English with the user's market and currency (works for any country), e.g.
// https://www.skyscanner.net/transport/flights/{from}/{to}/{yymmdd}/{yymmdd}/?adultsv2=1&cabinclass=economy&rtn=1&preferDirects=false&currency={CUR}&market={MKT}&locale=en-GB
// (skyscanner.net redirects to the market's domain and keeps English.)
// If a captcha shows, ask the user to solve it, then run this.
// Press "Show more results" first if you need more than the first batch.
await new Promise(r => setTimeout(r, 2000));
const text = document.body.innerText.replace(/\s+/g, ' ');
const n = s => +s.replace(/[\s  ]/g, '').replace(/[.,](?=\d{3}\b)/g, '').replace(',', '.');
let res;
if (/robot|captcha|are you a person|sei una persona/i.test(text) && text.length < 2500) {
  res = { captcha: true, url: location.href, ask_user: 'Please solve the check in the browser, then say done.' };
} else {
  // Each result card starts with an accessible "Flight option N:" summary and ends before the next one.
  // English is the target; the Italian pattern is kept in case the page ignored locale=en-GB.
  const parts = text.split(/(?=Flight option \d+:|Opzione di volo \d+:)/).slice(1);
  const options = [];
  for (const seg of parts) {
    const ad = /^.{0,60}(Advertisement|Sponsored|Annuncio|Sponsorizzat)/i.test(seg);
    const m = seg.match(/(?:Total cost|Costo totale):?\s*([^\d\s]{1,4})?\s?([\d.,\s ]+?)\s?([^\d\s.]{1,4})?\./);
    if (!m) continue;
    const summary = (seg.match(/(?:Total cost|Costo totale)[^.]*\.\s*(.*?)(?:Prices include|Tasse e costi|Taxes and fees)/) || [])[1] || '';
    options.push({
      total: n(m[2]), currency: (m[1] || m[3] || '').trim(),
      summary: summary.trim().slice(0, 600),
      airlines: (summary.match(/(?:Outbound flight with|Volo di andata con) ([^.]+)\./) || [])[1],
      stops_via: [...summary.matchAll(/(?:stops? in|scal\w* a) ([^.]+?)\./g)].map(x => x[1]),
      self_transfer: /Self-transfer|Trasferimento autonomo/i.test(seg) || undefined,
      airport_change: /change of airport|airport change|change airports|different airport|Cambio aeroporto/i.test(seg) || undefined,
      next_day: /\+1\b|next day|one day later|un giorno dopo/i.test(seg) || undefined,
      deals: (seg.match(/(\d+) deals? from|(\d+) offert/i) || []).slice(1).find(Boolean),
      sponsored: ad || undefined,
    });
  }
  const real = options.filter(o => !o.sponsored).sort((a, b) => a.total - b.total);
  // "Everywhere" page: places with "from" prices
  const places = [...text.matchAll(/(Direct|1\+ stops?) flights to (.+?) from ([^\d\s]{0,4})\s?([\d.,]+)\./gi)]
    .map(m => ({ place: m[2], from: n(m[4]), direct: /direct/i.test(m[1]) }))
    .concat([...text.matchAll(/Voli (Diretto|1 o più scali) a ([^,]+), , da € ([\d.,]+)/g)].map(m => ({ place: m[2], from: n(m[3]), direct: m[1] === 'Diretto' })));
  const cheapest = (text.match(/(?:Cheapest|Il più economico) ([^\d\s]{0,4})\s?([\d.,]+)/) || [])[2];
  res = {
    url: location.href, read_at: new Date().toISOString(),
    cheapest_shown: cheapest && n(cheapest), n: real.length, options: real.slice(0, 40), places,
    note: real.length || places.length ? undefined : 'Nothing parsed: page still loading, layout changed, or not English. Read it with the page-text tool or fare_page_reader.js.',
  };
}
res;
