#!/usr/bin/env python3
"""Render a trip.json into the dossier: interactive HTML or lightweight Markdown.

Usage:
  python3 render.py trip.json --format html --out index.html [--css ../assets/style.css]
  python3 render.py trip.json --format md   --out trip.md

Shape of trip.json: see skills/trip-dossier/assets/trip.example.json.
Inline markup in any text field: **bold** and [[src:KEY]] (a numbered source chip).
A cost can be a plain string or {"amount": 143, "cur": "PLN", "mark": "📘"}: it is shown in local
currency and converted to the home currency with the trip's dated rates.
Prices taken from a meta-search because the operator's site couldn't be used carry where they were read
and why: cost {"amount": 191, "cur": "EUR", "mark": "✅ Google Flights", "fallback": "vueling.com: captcha"}
or, on a flight option, "mark": "✅ Google Flights", "fallback": "…". The reason is printed next to the price.
Budget totals are always computed here, never copied from the JSON.
"""
import argparse, datetime, html, json, os, re, urllib.parse
import sys
import theme as TH

ap = argparse.ArgumentParser(); ap.add_argument("trip"); ap.add_argument("--format", choices=["html", "md"], default="html")
ap.add_argument("--out", required=True); ap.add_argument("--css", default=os.path.join(os.path.dirname(__file__), "..", "assets", "style.css"))
A = ap.parse_args()
T = json.load(open(A.trip, encoding="utf-8")); HTML = A.format == "html"; base_dir = os.path.dirname(os.path.abspath(A.trip))
L = T.get("lang", "en"); HOME = T.get("home_currency", "EUR"); RATES = T.get("rates", {}); SYM = T.get("symbols", {})

TXT = {
 "en": dict(days="days", nights="nights", full="full days on site", total="total per person", excl="excl. food",
   route="Route", flights="Getting there", stays="Stays", transport="Transport", plan="Day by day", budget="Budget",
   book="What to book and when", notes="Practical notes", sources="Sources", credits="Photo credits", day="Day",
   night="Night", time="Time", what="What", how="How", cost="Cost", src="Src", walk="On foot today — tick as you go",
   route_link="Today's route on Google Maps", item="Item", verified="How it's verified", when="When", where="Where",
   stay="Stay", dates="Dates", score="Score", location="Location", per_night="per night", why="Why", price="Price",
   service="Service", dep="From", arr="To", dur="Duration", open="Open proposal", choose="Pick a proposal to open the full plan",
   proposal="Proposal", legend=["✅ off. official site", "✅ platform: bookable price", "✅ Google Flights / Skyscanner: search-site price, operator site not checked (reason shown)", "✅ press", "🕓 current timetable", "📘 guide/aggregator", "✏️ estimate", "n.v. not verified"], fallback="Price from the search site, not checked on the operator site:",
   food="Food not included: allow about {d} a day ✏️ (~{t} for the trip).", map="Map: Natural Earth borders", read="Prices read on"),
 "it": dict(days="giorni", nights="notti", full="giorni interi sul posto", total="totale a persona", excl="pasti esclusi",
   route="Percorso", flights="Come arrivare", stays="Alloggio", transport="Trasporti", plan="Giorno per giorno", budget="Budget",
   book="Cosa prenotare e quando", notes="Note pratiche", sources="Fonti", credits="Crediti foto", day="Giorno",
   night="Notte", time="Ora", what="Cosa", how="Come", cost="Costo", src="Fonte", walk="A piedi oggi — spunta mentre vai",
   route_link="Percorso di oggi su Google Maps", item="Voce", verified="Come è verificato", when="Quando", where="Dove",
   stay="Struttura", dates="Date", score="Voto", location="Posizione", per_night="a notte", why="Perché", price="Prezzo",
   service="Servizio", dep="Partenza", arr="Arrivo", dur="Durata", open="Apri la proposta", choose="Scegli una proposta per aprire il piano completo",
   proposal="Proposta", legend=["✅ off. sito ufficiale", "✅ piattaforma: prezzo prenotabile", "✅ Google Flights / Skyscanner: prezzo del motore di ricerca, sito del vettore non verificato (motivo indicato)", "✅ press stampa", "🕓 orario attuale", "📘 guida/aggregatore", "✏️ stima", "n.v. non verificato"], fallback="Prezzo preso dal motore di ricerca, non verificato sul sito del vettore:",
   food="Pasti non inclusi: conta circa {d} al giorno ✏️ (~{t} per tutto il viaggio).", map="Mappa: confini Natural Earth", read="Prezzi letti il"),
}
TXT["es"] = dict(TXT["en"], days="días", nights="noches", full="días completos", total="total por persona", excl="sin comidas",
   route="Ruta", flights="Cómo llegar", stays="Alojamiento", transport="Transporte", plan="Día a día", budget="Presupuesto",
   book="Qué reservar y cuándo", notes="Notas prácticas", sources="Fuentes", credits="Créditos de fotos", day="Día",
   night="Noche", time="Hora", what="Qué", how="Cómo", cost="Coste", src="Fuente", walk="A pie hoy — marca al pasar",
   route_link="Ruta de hoy en Google Maps", item="Concepto", verified="Cómo se verificó", when="Cuándo", where="Dónde",
   stay="Alojamiento", dates="Fechas", score="Nota", location="Ubicación", per_night="por noche", why="Por qué", price="Precio",
   service="Servicio", dep="Salida", arr="Llegada", dur="Duración", open="Abrir propuesta", choose="Elige una propuesta para ver el plan completo",
   proposal="Propuesta", legend=["✅ off. web oficial", "✅ plataforma: precio reservable", "✅ Google Flights / Skyscanner: precio del buscador, web del operador no verificada (motivo indicado)", "✅ prensa", "🕓 horario actual", "📘 guía/agregador", "✏️ estimación", "n.v. no verificado"], fallback="Precio tomado del buscador, no verificado en la web del operador:",
   food="Comidas no incluidas: calcula unos {d} al día ✏️ (~{t} en total).", map="Mapa: fronteras Natural Earth", read="Precios consultados el")
TXT["fr"] = dict(TXT["en"], days="jours", nights="nuits", full="jours complets sur place", total="total par personne", excl="repas exclus",
   route="Itinéraire", flights="Comment y aller", stays="Hébergement", transport="Transports", plan="Jour par jour", budget="Budget",
   book="Quoi réserver et quand", notes="Infos pratiques", sources="Sources", credits="Crédits photo", day="Jour",
   night="Nuit", time="Heure", what="Quoi", how="Comment", cost="Coût", src="Source", walk="À pied aujourd'hui — cochez en passant",
   route_link="Itinéraire du jour sur Google Maps", item="Poste", verified="Comment c'est vérifié", when="Quand", where="Où",
   stay="Hébergement", dates="Dates", score="Note", location="Emplacement", per_night="par nuit", why="Pourquoi", price="Prix",
   service="Service", dep="Départ", arr="Arrivée", dur="Durée", open="Ouvrir la proposition", choose="Choisissez une proposition pour voir le plan complet",
   proposal="Proposition", legend=["✅ off. site officiel", "✅ plateforme : prix réservable", "✅ Google Flights / Skyscanner : prix du comparateur, site du transporteur non vérifié (raison indiquée)", "✅ presse", "🕓 horaire actuel", "📘 guide/agrégateur", "✏️ estimation", "n.v. non vérifié"], fallback="Prix repris du comparateur, non vérifié sur le site du transporteur :",
   food="Repas non inclus : comptez environ {d} par jour ✏️ (~{t} au total).", map="Carte : frontières Natural Earth", read="Prix relevés le")
TXT["de"] = dict(TXT["en"], days="Tage", nights="Nächte", full="volle Tage vor Ort", total="gesamt pro Person", excl="ohne Essen",
   route="Route", flights="Anreise", stays="Unterkunft", transport="Verkehr", plan="Tag für Tag", budget="Budget",
   book="Was wann buchen", notes="Praktische Hinweise", sources="Quellen", credits="Bildnachweise", day="Tag",
   night="Nacht", time="Zeit", what="Was", how="Wie", cost="Kosten", src="Quelle", walk="Heute zu Fuß — abhaken unterwegs",
   route_link="Heutige Route in Google Maps", item="Posten", verified="Wie geprüft", when="Wann", where="Wo",
   stay="Unterkunft", dates="Daten", score="Bewertung", location="Lage", per_night="pro Nacht", why="Warum", price="Preis",
   service="Verbindung", dep="Ab", arr="An", dur="Dauer", open="Vorschlag öffnen", choose="Vorschlag wählen, um den ganzen Plan zu sehen",
   proposal="Vorschlag", legend=["✅ off. offizielle Seite", "✅ Plattform: buchbarer Preis", "✅ Google Flights / Skyscanner: Preis der Suchseite, Website des Anbieters nicht geprüft (Grund angegeben)", "✅ Presse", "🕓 aktueller Fahrplan", "📘 Reiseführer/Aggregator", "✏️ Schätzung", "n.v. nicht geprüft"], fallback="Preis von der Suchseite übernommen, nicht auf der Website des Anbieters geprüft:",
   food="Essen nicht enthalten: etwa {d} pro Tag ✏️ (~{t} insgesamt).", map="Karte: Grenzen Natural Earth", read="Preise abgerufen am")
TXT["pt"] = dict(TXT["en"], days="dias", nights="noites", full="dias inteiros no destino", total="total por pessoa", excl="sem refeições",
   route="Roteiro", flights="Como chegar", stays="Alojamento", transport="Transportes", plan="Dia a dia", budget="Orçamento",
   book="O que reservar e quando", notes="Notas práticas", sources="Fontes", credits="Créditos das fotos", day="Dia",
   night="Noite", time="Hora", what="O quê", how="Como", cost="Custo", src="Fonte", walk="A pé hoje — marque ao passar",
   route_link="Percurso de hoje no Google Maps", item="Item", verified="Como foi verificado", when="Quando", where="Onde",
   stay="Alojamento", dates="Datas", score="Nota", location="Localização", per_night="por noite", why="Porquê", price="Preço",
   service="Serviço", dep="Partida", arr="Chegada", dur="Duração", open="Abrir proposta", choose="Escolha uma proposta para ver o plano completo",
   proposal="Proposta", legend=["✅ off. site oficial", "✅ plataforma: preço reservável", "✅ Google Flights / Skyscanner: preço do buscador, site do operador não verificado (motivo indicado)", "✅ imprensa", "🕓 horário atual", "📘 guia/agregador", "✏️ estimativa", "n.v. não verificado"], fallback="Preço retirado do buscador, não verificado no site do operador:",
   food="Refeições não incluídas: conte cerca de {d} por dia ✏️ (~{t} no total).", map="Mapa: fronteiras Natural Earth", read="Preços consultados em")
t = TXT.get(L, TXT["en"])
WD = {"it": "lun mar mer gio ven sab dom", "en": "Mon Tue Wed Thu Fri Sat Sun", "es": "lun mar mié jue vie sáb dom", "fr": "lun mar mer jeu ven sam dim", "de": "Mo Di Mi Do Fr Sa So", "pt": "seg ter qua qui sex sáb dom"}.get(L, "Mon Tue Wed Thu Fri Sat Sun").split()
MO = {"it": "gen feb mar apr mag giu lug ago set ott nov dic", "en": "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec", "es": "ene feb mar abr may jun jul ago sep oct nov dic", "fr": "janv févr mars avr mai juin juil août sept oct nov déc", "de": "Jan Feb Mär Apr Mai Jun Jul Aug Sep Okt Nov Dez", "pt": "jan fev mar abr mai jun jul ago set out nov dez"}.get(L, "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec").split()
COMMA = L in ("it", "de", "fr", "es", "pt", "pl", "hu", "sl", "cs", "nl")

def num(x, d=2):
    s = f"{x:,.{d}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".") if COMMA else s
SYMBOLS = {"EUR": "€", "USD": "$", "GBP": "£", "JPY": "¥", "CNY": "¥", "KRW": "₩", "INR": "₹", "TRY": "₺", "ILS": "₪",
           "VND": "₫", "THB": "฿", "PHP": "₱", "UAH": "₴", "PLN": "zł", "CZK": "Kč", "HUF": "Ft", "AUD": "A$", "CAD": "C$",
           "NZD": "NZ$", "BRL": "R$", "MXN": "MX$", "HKD": "HK$", "SGD": "S$", "TWD": "NT$"}
PREFIX = {"€", "$", "£", "¥", "₩", "₹", "₺", "₪", "฿", "₱", "A$", "C$", "NZ$", "R$", "MX$", "HK$", "S$", "NT$"}
NO_CENTS = {"JPY", "KRW", "VND", "IDR", "CLP", "COP", "HUF", "ISK", "TWD", "UGX", "PYG"}
def money(x, cur=HOME, d=2):
    sym = SYM.get(cur, SYMBOLS.get(cur, cur))
    if cur in NO_CENTS: d = 0
    return f"{sym}{num(x, d)}" if sym in PREFIX and not COMMA else f"{num(x, d)} {sym}"
def dlabel(s):
    d = datetime.date.fromisoformat(s); return f"{WD[d.weekday()]} {d.day} {MO[d.month-1]}"
def to_home(a, cur): return a if cur == HOME else a / RATES[cur]

SRC = T.get("sources", []); SIDX = {s["id"]: i + 1 for i, s in enumerate(SRC)}
E = html.escape
def chip(k): n = SIDX[k]; return f'<a class="src" href="#s{n}">{n}</a>' if HTML else f"[{n}]"
def fmt(s):
    """**bold** and [[src:key]] -> html or md."""
    if s is None: return ""
    s = str(s)
    if HTML:
        s = E(s); s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    return re.sub(r"\[\[src:([\w-]+)\]\]", lambda m: chip(m.group(1)), s)
def chips(keys): return "".join(chip(k) for k in keys) if HTML else " ".join(chip(k) for k in keys)
def fbnote(x):  # price taken from a meta-search because the operator's site couldn't be checked
    if not x.get("fallback"): return ""
    return f' <span class="fb">⚠ {E(x["fallback"])}</span>' if HTML else f" (⚠ {x['fallback']})"
def cost(c):
    if isinstance(c, dict):
        a, cur, mark = c["amount"], c.get("cur", HOME), c.get("mark", "")
        if cur == HOME: return f"{money(a)} {mark}".strip() + fbnote(c)
        conv = f"≈ {money(to_home(a, cur))}"
        return (f"{money(a, cur, 0)} <span class=\"eur\">{conv}</span> {mark}" if HTML else f"{money(a, cur, 0)} {conv} {mark}").strip() + fbnote(c)
    return fmt(c)
def fprice(f):
    if f.get("price") is None: return "—"
    return f"{money(f['price'])} {f.get('mark', '')}".strip()
def fnote(f):
    n = fmt(f.get("note", ""))
    if not f.get("fallback"): return n
    return n + (f'<div class="fb">⚠ {t["fallback"]} {E(f["fallback"])}</div>' if HTML else f" ⚠ {t['fallback']} {f['fallback']}")
def gm(la, ln): return f"https://www.google.com/maps/search/?api=1&query={la},{ln}"
def am(la, ln, n): return f"https://maps.apple.com/?ll={la},{ln}&q={urllib.parse.quote(n)}"
def gdir(pts, mode):
    o, *mid, d = pts; u = f"https://www.google.com/maps/dir/?api=1&origin={o[0]},{o[1]}&destination={d[0]},{d[1]}&travelmode={mode}"
    return u + ("&waypoints=" + "|".join(f"{a},{b}" for a, b in mid) if mid else "")
def chunks(pts):  # Google Maps accepts ~9 waypoints: split long walks
    if len(pts) <= 11: return [pts]
    return [pts[i:i + 11] for i in range(0, len(pts) - 1, 10)]
def total(p): return round(sum(to_home(b["amount"], b.get("cur", HOME)) for b in p["budget"]), 2)

PH = T.get("photos", {})

# ---------------------------------------------------------------- HTML
def h_table(head, rows, cls="", foot=""):
    th = "".join(f'<th class="num">{x[1:]}</th>' if x.startswith(">") else f"<th>{x}</th>" for x in head)
    return f'<div class="tw"><table class="{cls}"><thead><tr>{th}</tr></thead><tbody>{"".join(rows)}</tbody>{foot}</table></div>'

def h_prop(p, k):
    d0, d1 = p["dates"]; n_days = (datetime.date.fromisoformat(d1) - datetime.date.fromisoformat(d0)).days + 1; TT = total(p)
    o = [f'<div class="wrap"><header class="top"><p class="eyebrow">{fmt(p.get("eyebrow", ""))}</p><h1>{fmt(p["name"])}</h1><p class="lede">{fmt(p["lede"])}</p>',
         f'<p class="sub">{t["read"]} {E(T["checked"])}. {fmt(T.get("price_rules", ""))}</p>',
         f'<div class="facts"><div><b>{n_days}</b><span>{t["days"]}</span></div><div><b>{p["nights"]}</b><span>{t["nights"]}</span></div><div><b>{p["full_days"]}</b><span>{t["full"]}</span></div><div><b>~{money(TT, d=0)}</b><span>{t["total"]}, {t["excl"]}</span></div></div>',
         '<div class="legend">' + "".join(f"<span>{x}</span>" for x in t["legend"]) + "</div></header>"]
    secs = [("route", t["route"]), ("flights", t["flights"]), ("stays", t["stays"]), ("transport", t["transport"]), ("days", t["plan"]), ("budget", t["budget"]), ("book", t["book"]), ("notes", t["notes"])]
    o.append('<nav class="toc">' + "".join(f'<a class="sec" href="#{k}-{a}">{b}</a>' for a, b in secs)
             + "".join(f'<a href="#{k}-g{i+1}">{int(dd["date"][8:])}/{int(dd["date"][5:7])}</a>' for i, dd in enumerate(p["days"])) + '<a class="sec" href="#sources">' + t["sources"] + "</a></nav>")
    svg = open(os.path.join(base_dir, p["map_svg"]), encoding="utf-8").read() if p.get("map_svg") else ""
    rows = [f'<tr><td>{i+1}</td><td><b>{fmt(dd["title"])}</b></td><td>{dlabel(dd["date"])}</td></tr>' for i, dd in enumerate(p["days"])]
    o.append(f'<section id="{k}-route"><p class="eyebrow">{t["route"]}</p><div class="grid2">'
             + (f'<figure class="map">{svg}<figcaption>{t["map"]}</figcaption></figure>' if svg else "")
             + h_table(["#", t["plan"], t["dates"]], rows) + f'</div><p class="call">{fmt(p["why"])}</p></section>')
    fr = [f'<tr class="{f.get("kind", "")}"><td><span class="tag">{fmt(f["tag"])}</span></td><td><b>{fmt(f["route"])}</b><div class="sub">{fmt(f["detail"])}</div></td><td>{fnote(f)}</td>'
          f'<td class="num">{fprice(f)}</td><td>{chips(f.get("src", []))}</td></tr>' for f in p["flights"]]
    boxes = "".join(f'<div class="box"><h3>{fmt(b["title"])}</h3><p>{fmt(b["text"])}</p></div>' for b in p.get("flight_notes", []))
    o.append(f'<section id="{k}-flights"><p class="eyebrow">{t["flights"]}</p><h2>{fmt(p.get("flights_title", t["flights"]))}</h2>'
             + h_table(["", t["route"], t["why"], ">A/R", t["src"]], fr) + f'<div class="cols">{boxes}</div>' + h_extra(p.get("extra_tables", [])) + "</section>")
    sr = []
    for s in p["stays"]:
        sr.append(f'<tr><td><a href="{E(s["url"])}" target="_blank" rel="noopener"><b>{fmt(s["name"])}</b></a> <span class="sub">· {fmt(s.get("platform", ""))}</span><div class="sub">{fmt(s.get("why", ""))}</div>'
                  f'<div class="sub"><a href="{gm(s["lat"], s["lng"])}" target="_blank" rel="noopener">Google Maps</a> · <a href="{am(s["lat"], s["lng"], s["name"])}" target="_blank" rel="noopener">Apple Maps</a></div></td>'
                  f'<td>{fmt(s["dates"])}</td><td class="num"><b>{fmt(s["score"])}</b><div class="sub">{fmt(s.get("reviews", ""))}</div></td><td>{fmt(s.get("where", ""))}</td>'
                  f'<td class="num">{money(s["total"])}</td><td class="num">{money(s["total"] / s["nights"])}</td><td>{chips(s.get("src", []))}</td></tr>')
    o.append(f'<section id="{k}-stays"><p class="eyebrow">{t["stays"]}</p>' + h_table([t["stay"], t["dates"], ">" + t["score"], t["location"], ">Tot.", ">" + t["per_night"], t["src"]], sr)
             + f'<p class="sub">{fmt(p.get("stay_note", ""))}</p></section>')
    tr = [f'<tr><td>{fmt(x["date"])}</td><td><b>{fmt(x["service"])}</b></td><td>{fmt(x["from"])}</td><td>{fmt(x["to"])}</td><td>{fmt(x["duration"])}</td><td class="num">{cost(x["price"])}</td><td>{chips(x.get("src", []))}</td></tr>' for x in p["transport"]]
    o.append(f'<section id="{k}-transport"><p class="eyebrow">{t["transport"]}</p>' + h_table([t["dates"], t["service"], t["dep"], t["arr"], t["dur"], ">" + t["price"], t["src"]], tr)
             + '<div class="cols"><div class="box"><ul>' + "".join(f"<li>{fmt(x)}</li>" for x in p.get("city_notes", [])) + "</ul></div></div></section>")
    dh = []
    for i, dd in enumerate(p["days"]):
        n = i + 1; st = ""
        if dd.get("stay") is not None:
            s = p["stays"][dd["stay"]]
            st = f'<p class="stay"><b>{t["night"]}</b> <a href="{E(s["url"])}" target="_blank" rel="noopener">{fmt(s["name"])}</a> · <a href="{gm(s["lat"], s["lng"])}" target="_blank" rel="noopener">Google Maps</a> · <a href="{am(s["lat"], s["lng"], s["name"])}" target="_blank" rel="noopener">Apple Maps</a></p>'
        ph = ""
        if dd.get("photos"):
            ph = '<div class="photos">' + "".join(
                f'<figure><a href="{E(PH[x]["page"])}" target="_blank" rel="noopener"><img src="{E(PH[x]["file"])}" alt="{E(PH[x]["name"])}" width="360" height="270" loading="lazy"></a><figcaption><b>{E(PH[x]["name"])}</b>{E(PH[x]["blurb"])}</figcaption></figure>'
                for x in dd["photos"]) + "</div>"
        rr = [f'<tr><td class="t">{fmt(r["time"])}</td><td>{fmt(r["what"])}</td><td class="how">{fmt(r.get("how", ""))}</td><td class="cost">{cost(r.get("cost", ""))}</td><td>{chips(r.get("src", []))}</td></tr>' for r in dd["rows"]]
        wk = ""
        if dd.get("walk"):
            li = "".join(f'<li><input type="checkbox" id="{k}-w{n}-{j}"><label for="{k}-w{n}-{j}"><b>{fmt(w["name"])}</b><span>{fmt(w.get("note", ""))} · <a href="{gm(w["lat"], w["lng"])}" target="_blank" rel="noopener">map</a></span></label></li>' for j, w in enumerate(dd["walk"]))
            pts = [(w["lat"], w["lng"]) for w in dd["walk"]]
            links = " · ".join(f'<a href="{E(gdir(c, dd.get("mode", "walking")))}" target="_blank" rel="noopener">{t["route_link"]}{" " + str(ci + 1) if len(chunks(pts)) > 1 else ""}</a>' for ci, c in enumerate(chunks(pts)) if len(c) > 1)
            wk = f'<div class="walk"><h4>{t["walk"]}</h4><ol>{li}</ol>{links}</div>'
        dh.append(f'<article class="day" id="{k}-g{n}"><header><p class="dnum">{t["day"]} {n} · {dlabel(dd["date"])}</p><h3>{fmt(dd["title"])}</h3><span class="local">{fmt(dd.get("local", ""))}</span></header>'
                  f'<p class="intro">{fmt(dd.get("intro", ""))}</p>{st}{ph}' + h_table([t["time"], t["what"], t["how"], t["cost"], t["src"]], rr, "sched") + wk + "</article>")
    o.append(f'<section id="{k}-days"><p class="eyebrow">{t["plan"]}</p><div class="days">{"".join(dh)}</div></section>')
    br = [f'<tr><td>{fmt(b["item"])}</td><td class="num">{money(to_home(b["amount"], b.get("cur", HOME)))}</td><td>{fmt(b.get("how", ""))}</td></tr>' for b in p["budget"]]
    o.append(f'<section id="{k}-budget"><p class="eyebrow">{t["budget"]}</p>' + h_table([t["item"], ">" + t["cost"], t["verified"]], br, foot=f'<tfoot><tr><td>Tot.</td><td class="num">{money(TT)}</td><td></td></tr></tfoot>')
             + (f'<p class="sub">{t["food"].format(d=money(p["food_per_day"], d=0), t=money(p["food_per_day"] * len(p["days"]), d=0))}</p>' if p.get("food_per_day") else "") + "</section>")
    bk = [f'<tr><td><b>{fmt(b["when"])}</b></td><td>{fmt(b["what"])}</td><td>{fmt(b["where"])}</td></tr>' for b in p["book"]]
    o.append(f'<section id="{k}-book"><p class="eyebrow">{t["book"]}</p>' + h_table([t["when"], t["what"], t["where"]], bk) + "</section>")
    o.append(f'<section id="{k}-notes"><p class="eyebrow">{t["notes"]}</p><div class="cols">' + "".join(f'<div class="box"><h3>{fmt(b["title"])}</h3><p>{fmt(b["text"])}</p></div>' for b in p["notes"]) + "</div></section></div>")
    return "".join(o), TT

def h_extra(tables):
    out = ""
    for x in tables:
        rows = ["<tr>" + "".join(f'<td class="num">{fmt(c)}</td>' if isinstance(c, (int, float)) else f"<td>{fmt(c)}</td>" for c in r) + "</tr>" for r in x["rows"]]
        out += f'<div class="box"><h3>{fmt(x["title"])}</h3><p>{fmt(x.get("text", ""))}</p></div>' + h_table(x["head"], rows)
    return out

SCRIPT = """<script>{
document.querySelectorAll('.walk input').forEach(function(c){var k='walk:'+c.id;try{c.checked=localStorage.getItem(k)==='1'}catch(e){}c.addEventListener('change',function(){try{localStorage.setItem(k,c.checked?'1':'0')}catch(e){}})});
var K='trip:'+document.title;function show(n,s){document.querySelectorAll('.variant').forEach(function(v){v.hidden=v.dataset.p!==String(n)});
document.querySelectorAll('.pick').forEach(function(c){c.classList.toggle('on',c.dataset.p===String(n))});document.querySelectorAll('.cmp tr[data-p]').forEach(function(r){r.classList.toggle('on',r.dataset.p===String(n))});
try{localStorage.setItem(K,String(n));history.replaceState(null,'','#p'+n)}catch(e){}if(s){var v=document.getElementById('p'+n);if(v)v.scrollIntoView()}}
document.querySelectorAll('.pick button,.cmp tr[data-p]').forEach(function(el){el.addEventListener('click',function(){show(el.dataset.p,true)})});
function fromHash(){var h=location.hash.slice(1);if(!h)return null;var m=h.match(/^p(\\d+)$/);if(m)return m[1];var el=document.getElementById(h);var v=el&&el.closest('.variant');return v?v.dataset.p:null}
var st=fromHash();if(!st){try{st=localStorage.getItem(K)}catch(e){}}if(!st&&document.querySelectorAll('.variant').length===1)st='1';if(st&&document.getElementById('p'+st))show(st,false);
document.addEventListener('click',function(e){var a=e.target.closest('a[href^="#"]');if(!a)return;var x=document.getElementById(a.getAttribute('href').slice(1));var v=x&&x.closest('.variant');if(v&&v.hidden)show(v.dataset.p,false)});
}</script>"""

# country theme (optional): applied only when valid, otherwise the neutral style is kept and the reason printed
THEME = T.get("theme") or {}; THEME_ERR = TH.problems(THEME) if THEME else []
for x in THEME_ERR: print("theme not applied:", x, file=sys.stderr)
THEME_CSS = TH.css(THEME) if THEME and not THEME_ERR else ""
FONTS = ["IBM+Plex+Sans:wght@400;500;600", "IBM+Plex+Sans+Condensed:wght@500;600", "Instrument+Serif"] + (TH.font_families(THEME) if THEME_CSS else [])

def render_html():
    bodies = [h_prop(p, f"p{i+1}") for i, p in enumerate(T["proposals"])]
    many = len(bodies) > 1
    head = (f'<!DOCTYPE html><html lang="{L}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{E(T["title"])}</title>'
            '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
            f'<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family={"&family=".join(FONTS)}&display=swap">'
            f'<style>{open(A.css, encoding="utf-8").read()}{THEME_CSS}</style></head><body>')
    ch = ""
    if many:
        cards = "".join(f'<article class="pick" data-p="{i+1}">' + (f'<img src="{E(PH[p["cover"]]["file"])}" alt="">' if p.get("cover") in PH else "")
                        + f'<p class="eyebrow">{t["proposal"]} {i+1} · {fmt(p.get("tag", ""))}</p><h3>{fmt(p["name"])}</h3><p class="sub">{dlabel(p["dates"][0])} – {dlabel(p["dates"][1])} · {p["full_days"]} {t["full"]}</p>'
                        f'<p class="total"><b>~{money(tt, d=0)}</b> {t["excl"]}</p><p class="note">{fmt(p["why"])}</p><button type="button" data-p="{i+1}">{t["open"]} {i+1}</button></article>'
                        for i, (p, (_, tt)) in enumerate(zip(T["proposals"], bodies)))
        rows = [f'<tr data-p="{i+1}"><td>{i+1}</td><td><b>{fmt(p["name"])}</b></td><td>{dlabel(p["dates"][0])} – {dlabel(p["dates"][1])}</td><td class="num">{p["full_days"]}</td><td class="num"><b>{money(tt)}</b></td></tr>' for i, (p, (_, tt)) in enumerate(zip(T["proposals"], bodies))]
        ch = (f'<div class="wrap"><p class="eyebrow">{fmt(T.get("eyebrow", ""))}</p><h1>{fmt(T["title"])}</h1><p class="lede">{fmt(T.get("lede", ""))}</p><p class="sub">{t["choose"]}</p>'
              f'<div class="picks">{cards}</div>' + h_table(["#", t["proposal"], t["dates"], ">" + t["full"], ">" + t["total"]], rows, "cmp") + "</div>")
    var = "".join(f'<div class="variant" id="p{i+1}" data-p="{i+1}"{" hidden" if many else ""}>{b}</div>' for i, (b, _) in enumerate(bodies))
    used = [k for k in PH if any(k in d.get("photos", []) for p in T["proposals"] for d in p["days"]) or any(p.get("cover") == k for p in T["proposals"])]
    foot = (f'<div class="wrap" id="sources"><h2>{t["sources"]}</h2><ol class="src">' + "".join(f'<li id="s{i+1}"><span>{i+1}</span> <a href="{E(s["url"])}" target="_blank" rel="noopener">{fmt(s["text"])}</a></li>' for i, s in enumerate(SRC)) + "</ol>"
            + (f'<h3>{t["credits"]}</h3><ol class="credits">' + "".join(f'<li><a href="{E(PH[k]["page"])}">{E(PH[k]["name"])}</a> — {E(PH[k].get("artist") or "Wikimedia Commons")} · {E(PH[k].get("license", ""))}</li>' for k in used) + "</ol>" if used else "") + "</div>")
    return head + ch + var + foot + SCRIPT + "</body></html>", [tt for _, tt in bodies]

# ---------------------------------------------------------------- Markdown
def md_table(head, rows):
    h = [x.lstrip(">") for x in head]; al = ["---:" if x.startswith(">") else "---" for x in head]
    esc = lambda c: str(c).replace("|", "\\|").replace("\n", " ")
    return "\n".join(["| " + " | ".join(h) + " |", "| " + " | ".join(al) + " |"] + ["| " + " | ".join(esc(c) for c in r) + " |" for r in rows]) + "\n"

def render_md():
    o = [f"# {fmt(T['title'])}\n", f"{fmt(T.get('lede', ''))}\n" if T.get("lede") else "", f"_{t['read']} {T['checked']}. {fmt(T.get('price_rules', ''))}_\n", "Legend: " + " · ".join(t["legend"]) + "\n"]
    totals = []
    if len(T["proposals"]) > 1:
        rows = []
        for i, p in enumerate(T["proposals"]):
            tt = total(p); totals.append(tt)
            rows.append([i + 1, fmt(p["name"]), f"{dlabel(p['dates'][0])} – {dlabel(p['dates'][1])}", p["full_days"], money(tt)])
        o.append(md_table(["#", t["proposal"], t["dates"], ">" + t["full"], ">" + t["total"]], rows))
    for i, p in enumerate(T["proposals"]):
        tt = total(p)
        o.append(f"\n---\n\n## {i+1}. {fmt(p['name'])}\n\n{fmt(p['lede'])}\n\n**{p['nights']} {t['nights']} · {p['full_days']} {t['full']} · ~{money(tt, d=0)} {t['total']} ({t['excl']})**\n\n> {fmt(p['why'])}\n")
        o.append(f"\n### {t['flights']}\n\n" + md_table(["", t["route"], t["why"], ">A/R", t["src"]], [[fmt(f["tag"]), f"**{fmt(f['route'])}** — {fmt(f['detail'])}", fnote(f), fprice(f), chips(f.get("src", []))] for f in p["flights"]]))
        o.append("\n")
        for b in p.get("flight_notes", []): o.append(f"- **{fmt(b['title'])}**: {fmt(b['text'])}\n")
        for x in p.get("extra_tables", []): o.append(f"\n**{fmt(x['title'])}** {fmt(x.get('text', ''))}\n\n" + md_table(x["head"], [[fmt(c) for c in r] for r in x["rows"]]))
        o.append(f"\n### {t['stays']}\n\n" + md_table([t["stay"], t["dates"], ">" + t["score"], t["location"], ">Tot.", ">" + t["per_night"], t["src"]],
                 [[f"[{fmt(s['name'])}]({s['url']}) · {fmt(s.get('platform', ''))} — {fmt(s.get('why', ''))}", fmt(s["dates"]), f"{fmt(s['score'])} ({fmt(s.get('reviews', ''))})", fmt(s.get("where", "")), money(s["total"]), money(s["total"] / s["nights"]), chips(s.get("src", []))] for s in p["stays"]]))
        if p.get("stay_note"): o.append(f"\n_{fmt(p['stay_note'])}_\n")
        o.append(f"\n### {t['transport']}\n\n" + md_table([t["dates"], t["service"], t["dep"], t["arr"], t["dur"], ">" + t["price"], t["src"]], [[fmt(x["date"]), fmt(x["service"]), fmt(x["from"]), fmt(x["to"]), fmt(x["duration"]), cost(x["price"]), chips(x.get("src", []))] for x in p["transport"]]))
        o += [f"- {fmt(x)}\n" for x in p.get("city_notes", [])]
        o.append(f"\n### {t['plan']}\n")
        for j, dd in enumerate(p["days"]):
            o.append(f"\n#### {t['day']} {j+1} · {dlabel(dd['date'])} — {fmt(dd['title'])}\n\n{fmt(dd.get('intro', ''))}\n")
            if dd.get("stay") is not None:
                s = p["stays"][dd["stay"]]; o.append(f"\n{t['night']}: [{fmt(s['name'])}]({s['url']}) · [Google Maps]({gm(s['lat'], s['lng'])})\n")
            o.append("\n" + md_table([t["time"], t["what"], t["how"], t["cost"], t["src"]], [[fmt(r["time"]), fmt(r["what"]), fmt(r.get("how", "")), cost(r.get("cost", "")), chips(r.get("src", []))] for r in dd["rows"]]))
            if dd.get("walk"):
                o.append(f"\n{t['walk']}\n\n" + "".join(f"- [ ] **{fmt(w['name'])}** — {fmt(w.get('note', ''))} ([map]({gm(w['lat'], w['lng'])}))\n" for w in dd["walk"]))
                pts = [(w["lat"], w["lng"]) for w in dd["walk"]]
                o += [f"\n[{t['route_link']}]({gdir(c, dd.get('mode', 'walking'))})\n" for c in chunks(pts) if len(c) > 1]
        o.append(f"\n### {t['budget']}\n\n" + md_table([t["item"], ">" + t["cost"], t["verified"]], [[fmt(b["item"]), money(to_home(b["amount"], b.get("cur", HOME))), fmt(b.get("how", ""))] for b in p["budget"]] + [["**Tot.**", f"**{money(tt)}**", ""]]))
        if p.get("food_per_day"): o.append("\n" + t["food"].format(d=money(p["food_per_day"], d=0), t=money(p["food_per_day"] * len(p["days"]), d=0)) + "\n")
        o.append(f"\n### {t['book']}\n\n" + md_table([t["when"], t["what"], t["where"]], [[fmt(b["when"]), fmt(b["what"]), fmt(b["where"])] for b in p["book"]]))
        o.append(f"\n### {t['notes']}\n\n" + "".join(f"- **{fmt(b['title'])}**: {fmt(b['text'])}\n" for b in p["notes"]))
    o.append(f"\n---\n\n## {t['sources']}\n\n" + "".join(f"{i+1}. [{fmt(s['text'])}]({s['url']})\n" for i, s in enumerate(SRC)))
    return "".join(o)

if HTML:
    page, tots = render_html()
else:
    page = render_md(); tots = [total(p) for p in T["proposals"]]
open(A.out, "w", encoding="utf-8").write(page)
print("ok", A.out, "totals:", tots)
