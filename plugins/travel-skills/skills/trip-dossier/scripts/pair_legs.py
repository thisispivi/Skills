#!/usr/bin/env python3
"""Pair one-way flight legs into self-transfer trips and rank complete round trips.

Usage:
  python3 pair_legs.py legs.json rules.json > trips.json

legs.json: a list of one-way legs, any carrier, as collected from the carriers' own fare engines:
  {"from": "BGY", "to": "TRN", "dep": "2026-12-26T06:40", "arr": "2026-12-26T08:05",
   "price": 31.5, "carrier": "FR", "flight": "FR2414", "country_to": "IT"}
  Times are local times of the airport, ISO format. Include direct legs home->dest too.

rules.json:
  {"home": ["BGY"], "window": ["2026-12-26", "2027-01-06"],
   "min_gap_h": 2, "max_gap_h": 20, "allow_overnight": true,
   "min_full_days": 2, "max_days": 6,
   "exclude_countries": ["IT", "MT"], "exclude_airports": [],
   "top": 30}

Output: best round trip per destination, sorted by total price, each with legs, waits and full days.
A "full day" counts the days strictly between arrival and departure, plus the arrival day if you land
before 11:00 and half the departure day if you leave after 17:00.
Separate tickets give no protection on missed connections: report waits < 3 h as risky.
"""
import json, sys
from datetime import datetime, date

legs = json.load(open(sys.argv[1], encoding="utf-8")); R = json.load(open(sys.argv[2], encoding="utf-8"))
home = set(R["home"]); w0, w1 = (date.fromisoformat(d) for d in R["window"])
gmin, gmax = R.get("min_gap_h", 2), R.get("max_gap_h", 20)
exc_c = set(R.get("exclude_countries", [])); exc_a = set(R.get("exclude_airports", []))
T = lambda s: datetime.fromisoformat(s)

def gap_ok(a, b):
    g = (T(b["dep"]) - T(a["arr"])).total_seconds() / 3600
    if not (gmin <= g <= gmax): return None
    if not R.get("allow_overnight", True) and T(a["arr"]).date() != T(b["dep"]).date(): return None
    return round(g, 1)

def journeys(origin_set, dest_filter):
    """All 1- or 2-leg journeys starting in origin_set."""
    out = []
    by_from = {}
    for l in legs: by_from.setdefault(l["from"], []).append(l)
    for l1 in legs:
        if l1["from"] not in origin_set: continue
        if dest_filter(l1["to"]): out.append({"legs": [l1], "waits": [], "dest": l1["to"]})
        for l2 in by_from.get(l1["to"], []):
            if l2["to"] in origin_set or l2["to"] == l1["from"]: continue
            g = gap_ok(l1, l2)
            if g is None or not dest_filter(l2["to"]): continue
            out.append({"legs": [l1, l2], "waits": [g], "dest": l2["to"]})
    return out

country = {l["to"]: l.get("country_to") for l in legs}
ok_dest = lambda a: a not in home and a not in exc_a and country.get(a) not in exc_c
outb = journeys(home, ok_dest)
# returns: journeys from a destination back home
ret = []
by_from = {}
for l in legs: by_from.setdefault(l["from"], []).append(l)
for l1 in legs:
    if l1["to"] in home and l1["from"] not in home: ret.append({"legs": [l1], "waits": [], "src": l1["from"]})
    for l2 in by_from.get(l1["to"], []):
        if l2["to"] in home and l1["from"] not in home and l1["to"] not in home:
            g = gap_ok(l1, l2)
            if g is not None: ret.append({"legs": [l1, l2], "waits": [g], "src": l1["from"]})

def price(j): return round(sum(l["price"] for l in j["legs"]), 2)
best = {}
for o in outb:
    arr = T(o["legs"][-1]["arr"]); start = T(o["legs"][0]["dep"]).date()
    if start < w0: continue
    for r in ret:
        if r["src"] != o["dest"]: continue
        dep = T(r["legs"][0]["dep"]); end = T(r["legs"][-1]["arr"]).date()
        if dep <= arr or end > w1: continue
        full = (dep.date() - arr.date()).days - 1 + (1 if arr.hour < 11 else 0) + (0.5 if dep.hour >= 17 else 0)
        span = (end - start).days + 1
        if full < R.get("min_full_days", 2) or span > R.get("max_days", 99): continue
        t = {"dest": o["dest"], "country": country.get(o["dest"]), "total": round(price(o) + price(r), 2),
             "full_days": full, "days": span, "out": o, "ret": r,
             "risky_waits": [g for g in o["waits"] + r["waits"] if g < 3]}
        if o["dest"] not in best or best[o["dest"]]["total"] > t["total"]: best[o["dest"]] = t
res = sorted(best.values(), key=lambda t: t["total"])[: R.get("top", 30)]
json.dump(res, sys.stdout, ensure_ascii=False, indent=1)
