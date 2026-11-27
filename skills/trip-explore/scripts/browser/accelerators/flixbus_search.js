// FlixBus, run in a tab on a flixbus site. Trips between two cities on one date.
const P = { FROM: 'Venezia', TO: 'Lubiana', DATE: '2026-12-26', ADULTS: 1, LANG: 'it', CURRENCY: 'EUR' };
const API = 'https://global.api.flixbus.com/search';
const city = async q => (await fetch(`${API}/autocomplete/cities?q=${encodeURIComponent(q)}&lang=${P.LANG}&flixbus_cities_only=false`).then(r => r.json())).map(c => ({ name: c.name, id: c.id }));
const from = await city(P.FROM), to = await city(P.TO);
// Choose the right city ids (e.g. "Aeroporto di Venezia" vs "Venezia") from the candidates, then search.
const [d, m, y] = [P.DATE.slice(8, 10), P.DATE.slice(5, 7), P.DATE.slice(0, 4)];
async function trips(fid, tid) {
  const u = `${API}/service/v4/search?from_city_id=${fid}&to_city_id=${tid}&departure_date=${d}.${m}.${y}&products=${encodeURIComponent(JSON.stringify({ adult: P.ADULTS }))}&currency=${P.CURRENCY}&locale=${P.LANG}&search_by=cities&include_after_midnight_rides=1`;
  const j = await fetch(u).then(r => r.json()); const st = j.stations || {};
  return Object.values(j.trips?.[0]?.results || {}).filter(x => x.status !== 'full').map(x => ({
    dep: x.departure.date.slice(0, 16), dep_station: st[x.departure.station_id]?.name, arr: x.arrival.date.slice(0, 16), arr_station: st[x.arrival.station_id]?.name,
    price: x.price.total, transfers: x.transfer_type, seats_left: x.available?.seats }));
}
const results = await trips(from[0].id, to[0].id);
({ source: 'FlixBus search', read_at: new Date().toISOString(), from_candidates: from.slice(0, 4), to_candidates: to.slice(0, 4), used: [from[0].name, to[0].name], results });
