#!/usr/bin/env python3
"""Draw a small inline SVG route map from Natural Earth country shapes (world-atlas TopoJSON).

Usage: python3 route_map.py countries.json map_spec.json map.svg
Shapes: npm pack world-atlas@2.0.2 && tar xzf world-atlas-2.0.2.tgz  -> package/countries-10m.json (city scale)
         or countries-50m.json (country scale).

map_spec.json:
{
  "highlight": ["705"],            # ISO 3166 numeric ids to tint (e.g. 705 Slovenia, 380 Italy)
  "width": 900, "aspect": 1.8,     # width px, width/height ratio
  "margin_deg": 0.15,              # padding around the points
  "bases": [{"name": "Ljubljana", "lon": 14.506, "lat": 46.057, "label": "Lubiana"}],   # where you sleep, numbered
  "trips": [{"name": "Bled", "lon": 14.114, "lat": 46.369}],                            # day trips / airports, hollow
  "lines": [["Ljubljana", "Bled"]],                                                      # dashed lines by name
  "label_offsets": {"Bled": [12, -10]},                                                  # px offsets
  "title": "Map: Venice, Ljubljana and day trips"
}
CSS classes used: sea, land, hl, base, trip, line, lab, lab-s, num, scale.
"""
import json, math, sys, html

topo_p, spec_p, out_p = sys.argv[1:4]
topo = json.load(open(topo_p, encoding="utf-8")); spec = json.load(open(spec_p, encoding="utf-8"))
sx, sy = topo["transform"]["scale"]; tx, ty = topo["transform"]["translate"]

def decode(arc):
    x = y = 0; pts = []
    for dx, dy in arc:
        x += dx; y += dy; pts.append((x * sx + tx, y * sy + ty))
    return pts
ARCS = [decode(a) for a in topo["arcs"]]
def ring(ix):
    pts = []
    for i in ix:
        seg = ARCS[i] if i >= 0 else ARCS[~i][::-1]
        pts += seg if not pts else seg[1:]
    return pts

P = spec["bases"] + spec.get("trips", [])
m = spec.get("margin_deg", 0.2)
la0, la1 = min(p["lat"] for p in P) - m, max(p["lat"] for p in P) + m
lo0, lo1 = min(p["lon"] for p in P) - m, max(p["lon"] for p in P) + m
k = math.cos(math.radians((la0 + la1) / 2)); asp = spec.get("aspect", 1.8)
# grow the box to the requested aspect
if (lo1 - lo0) * k / (la1 - la0) < asp:
    c, half = (lo0 + lo1) / 2, (la1 - la0) * asp / k / 2; lo0, lo1 = c - half, c + half
else:
    c, half = (la0 + la1) / 2, (lo1 - lo0) * k / asp / 2; la0, la1 = c - half, c + half
W = spec.get("width", 900); s = W / ((lo1 - lo0) * k); H = round((la1 - la0) * s)
proj = lambda lon, lat: ((lon - lo0) * k * s, (la1 - lat) * s)

def near(poly):
    return any(lo0 - 3 < x < lo1 + 3 and la0 - 3 < y < la1 + 3 for x, y in ring(poly[0])[::7])
def path(geom):
    polys = [geom["arcs"]] if geom["type"] == "Polygon" else geom["arcs"]
    d = []
    for poly in polys:
        if not near(poly): continue
        for r in poly:
            pts, last = [], None
            for lon, lat in ring(r):
                p = proj(lon, lat)
                if last and abs(p[0] - last[0]) + abs(p[1] - last[1]) < 3: continue
                pts.append(p); last = p
            if len(pts) > 2: d.append("M" + "L".join(f"{x:.0f} {y:.0f}" for x, y in pts) + "Z")
    return "".join(d)

hl = set(spec.get("highlight", []))
land = hi = ""
for g in topo["objects"]["countries"]["geometries"]:
    if "arcs" not in g: continue
    if g.get("id") in hl: hi += path(g)
    else: land += path(g)
def lab(x, y, dx, dy, text, cls):
    """Place a label, flipping it to the left of the point if it would run off the right edge."""
    est = len(text) * (16 if "lab-s" in cls else 18)
    if x + dx + est > W - 8: return f'<text class="{cls}" text-anchor="end" x="{x - abs(dx):.1f}" y="{y + dy:.1f}">{E(text)}</text>'
    return f'<text class="{cls}" x="{x + dx:.1f}" y="{y + dy:.1f}">{E(text)}</text>'
E = html.escape; XY = {p["name"]: proj(p["lon"], p["lat"]) for p in P}; off = spec.get("label_offsets", {})
o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{E(spec.get("title", "Map"))}">',
     f'<rect class="sea" width="{W}" height="{H}"/><path class="land" d="{land}"/><path class="hl" d="{hi}"/>']
for a, b in spec.get("lines", []):
    (x1, y1), (x2, y2) = XY[a], XY[b]
    o.append(f'<line class="line" x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}"/>')
for p in spec.get("trips", []):
    x, y = XY[p["name"]]; dx, dy = off.get(p["name"], [12, -10])
    o.append(f'<circle class="trip" cx="{x:.1f}" cy="{y:.1f}" r="9"/>' + lab(x, y, dx, dy, p.get("label", p["name"]), "lab lab-s"))
for i, p in enumerate(spec["bases"], 1):
    x, y = XY[p["name"]]; dx, dy = off.get(p["name"], [20, -16])
    o.append(f'<circle class="base" cx="{x:.1f}" cy="{y:.1f}" r="16"/><text class="num" x="{x:.1f}" y="{y+5:.1f}">{i}</text>'
             + lab(x, y, dx, dy, p.get("label", p["name"]), "lab"))
px_km = s / 111.32
km = max(v for v in (1, 2, 5, 10, 20, 50, 100, 200, 500, 1000) if v * px_km <= W / 4)
o.append(f'<g class="scale"><line x1="24" y1="{H-28}" x2="{24+km*px_km:.0f}" y2="{H-28}"/><text x="24" y="{H-38}">{km} km</text></g></svg>')
open(out_p, "w", encoding="utf-8").write("".join(o)); print("ok", W, H, f"scale {km} km")
