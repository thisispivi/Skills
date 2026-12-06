#!/usr/bin/env python3
"""Check a trip.json before delivering it. Exits 1 if there are errors.

Usage: python3 check_trip.py trip.json

Errors (must fix): broken source references, unknown currencies, days outside the proposal dates or out of
order, missing prices on the recommended option, photo files missing, map file missing, research-stage prices
(🔎) left in, meta-search prices used without a 'fallback' reason, a country theme that is invalid or fails
WCAG AA contrast.
Warnings (fix or mention in the reply): unused sources, costs without a legend mark, tight connections,
prices read more than 6 hours ago, duplicated walk points.
Listed at the end: every price taken from a meta-search instead of the operator — say these in the reply.
"""
import datetime, json, os, re, sys

path = sys.argv[1]; T = json.load(open(path, encoding="utf-8")); base = os.path.dirname(os.path.abspath(path))
E, W, FB = [], [], []
META = re.compile(r"google flights|skyscanner|kayak|momondo|kiwi|expedia|trip\.com|mytrip|gotogate|edreams|opodo|omio|rome2rio|busbud|12go|agency|agenzia", re.I)

def meta_check(x, where):
    """x: a dict with a price and optional 'mark' / 'fallback'."""
    mark = str(x.get("mark", "")); text = " ".join(str(x.get(k, "")) for k in ("note", "detail"))
    if "🔎" in mark or "🔎" in text:
        E.append(f"{where}: research-stage price (🔎) — confirm it on the operator's site, or keep the meta-search price with a 'fallback' reason")
    if META.search(mark) and not x.get("fallback"):
        E.append(f"{where}: price marked '{mark}' needs a 'fallback' reason (why the operator's site wasn't used)")
    if x.get("fallback"): FB.append(f"{where}: {mark or 'meta-search'} — {x['fallback']}")
MARKS = ("✅", "🔎", "🕓", "📘", "✏️", "n.v.", "gratis", "free")
src_ids = [s["id"] for s in T.get("sources", [])]
if len(set(src_ids)) != len(src_ids): E.append("duplicate source ids")
used = set()

def refs(x, where):
    if isinstance(x, dict):
        for k, v in x.items():
            if k == "src" and isinstance(v, list):
                for s in v:
                    used.add(s)
                    if s not in src_ids: E.append(f"{where}: unknown source '{s}'")
            else: refs(v, where)
    elif isinstance(x, list):
        for v in x: refs(v, where)
    elif isinstance(x, str):
        for s in re.findall(r"\[\[src:([\w-]+)\]\]", x):
            used.add(s)
            if s not in src_ids: E.append(f"{where}: unknown source '{s}' in text")

home = T.get("home_currency", "EUR"); rates = T.get("rates", {})
if not T.get("checked"): E.append("missing 'checked' (when prices were read)")

for i, p in enumerate(T.get("proposals", []), 1):
    w = f"proposal {i} ({p.get('name', '?')})"
    refs(p, w)
    try:
        d0, d1 = (datetime.date.fromisoformat(d) for d in p["dates"])
    except Exception:
        E.append(f"{w}: bad 'dates'"); continue
    last = None
    for j, dd in enumerate(p.get("days", []), 1):
        d = datetime.date.fromisoformat(dd["date"])
        if not d0 <= d <= d1: E.append(f"{w} day {j}: {d} outside {d0}–{d1}")
        if last and d <= last: E.append(f"{w} day {j}: date not after previous day")
        last = d
        if dd.get("stay") is not None and dd["stay"] >= len(p.get("stays", [])): E.append(f"{w} day {j}: stay index out of range")
        for k in dd.get("photos", []):
            ph = T.get("photos", {}).get(k)
            if not ph: E.append(f"{w} day {j}: photo '{k}' not in photos")
            elif not os.path.exists(os.path.join(base, ph["file"])): E.append(f"photo file missing: {ph['file']}")
        for r in dd.get("rows", []):
            c = r.get("cost")
            if isinstance(c, dict):
                if c.get("cur", home) != home and c["cur"] not in rates: E.append(f"{w} day {j}: no rate for {c['cur']}")
                if not c.get("mark"): W.append(f"{w} day {j} {r.get('time')}: cost without a legend mark")
                meta_check(c, f"{w} day {j} {r.get('time', '')}".strip())
            elif isinstance(c, str) and re.search(r"\d", c) and not any(m in c for m in MARKS):
                W.append(f"{w} day {j} {r.get('time')}: cost '{c}' without a legend mark")
        pts = [(x["lat"], x["lng"]) for x in dd.get("walk", [])]
        if len(pts) != len(set(pts)): W.append(f"{w} day {j}: duplicated walk points")
        for x in dd.get("walk", []):
            if not (-90 <= x["lat"] <= 90 and -180 <= x["lng"] <= 180): E.append(f"{w} day {j}: bad coordinates for {x['name']}")
    if p.get("days") and datetime.date.fromisoformat(p["days"][0]["date"]) != d0: W.append(f"{w}: first day is not the start date")
    best = [f for f in p.get("flights", []) if f.get("kind") == "best"]
    if not best: W.append(f"{w}: no option marked 'best'")
    for f in best:
        if f.get("price") is None: E.append(f"{w}: recommended option has no price")
    for f in p.get("flights", []):
        txt = " ".join(str(f.get(k, "")) for k in ("note", "detail"))
        for h, mnt in re.findall(r"(\d+)h(\d{2})", txt):
            if int(h) < 3 and "margin" not in txt.lower() and "margine" not in txt.lower(): W.append(f"{w}: '{f.get('tag')}' has a {h}h{mnt} connection — flag it")
        meta_check(f, f"{w}: '{f.get('tag')}'")
    for b in p.get("budget", []):
        cur = b.get("cur", home)
        if cur != home and cur not in rates: E.append(f"{w}: budget '{b['item']}' in {cur} without a rate")
        if not isinstance(b.get("amount"), (int, float)): E.append(f"{w}: budget '{b['item']}' amount is not a number")
    for s in p.get("stays", []):
        if not s.get("url"): E.append(f"{w}: stay '{s.get('name')}' has no link")
        if not s.get("src"): W.append(f"{w}: stay '{s.get('name')}' has no source")
    if p.get("map_svg") and not os.path.exists(os.path.join(base, p["map_svg"])): E.append(f"{w}: map file missing {p['map_svg']}")

for s in src_ids:
    if s not in used: W.append(f"source '{s}' is never cited")
for s in T.get("sources", []):
    if not s.get("url", "").startswith("http"): E.append(f"source '{s['id']}' has no URL")

# age of prices: 'checked' may be dd/mm/yyyy or ISO
chk = T.get("checked", "")
try:
    dt = datetime.datetime.fromisoformat(chk) if "-" in chk else datetime.datetime.strptime(chk, "%d/%m/%Y")
    if (datetime.datetime.now() - dt).total_seconds() > 6 * 3600: W.append(f"prices read at {chk}: more than 6 hours ago — re-check limited offers before delivering")
except ValueError:
    W.append("could not parse 'checked'")

for b in [b for p in T.get("proposals", []) for b in p.get("budget", [])]:
    if b.get("fallback") or "🔎" in str(b.get("mark", "")): meta_check(b, f"budget '{b.get('item')}'")
if T.get("theme"):
    import theme as TH  # same folder
    E += [x + " (the dossier falls back to the neutral style)" for x in TH.problems(T["theme"])]
for x in E: print("ERROR  ", x)
for x in W: print("warning", x)
for x in FB: print("from meta-search:", x)
print(f"{len(E)} errors, {len(W)} warnings, {len(FB)} prices from a meta-search (tell the user)")
sys.exit(1 if E else 0)
