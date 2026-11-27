#!/usr/bin/env python3
"""Compute budget totals and currency conversions in code, never by hand.

Usage:
  python3 budget.py budget.json

budget.json:
  {"home": "EUR", "rates": {"PLN": 4.4038, "HUF": 364.93}, "rates_date": "2026-11-17",
   "travellers": 1,
   "items": [{"item": "Flights", "amount": 105.98, "cur": "EUR", "per": "group"},
             {"item": "Wieliczka", "amount": 143, "cur": "PLN", "per": "person", "count": 1}]}

"per": "person" multiplies by travellers; "group" splits by travellers. Prints a table and the totals
per person and per group in the home currency. Rates are units of local currency per 1 home unit.
"""
import json, sys
B = json.load(open(sys.argv[1], encoding="utf-8")); home = B["home"]; n = B.get("travellers", 1); rates = B.get("rates", {})
def to_home(a, c): return a if c == home else a / rates[c]
pp = grp = 0.0
print(f"{'item':40} {'local':>14} {'per person':>12} {'group':>12}")
for it in B["items"]:
    a = it["amount"] * it.get("count", 1); h = to_home(a, it.get("cur", home))
    if it.get("per", "person") == "person": p, g = h, h * n
    else: p, g = h / n, h
    pp += p; grp += g
    print(f"{it['item'][:40]:40} {a:>10.2f} {it.get('cur', home):>3} {p:>12.2f} {g:>12.2f}")
print(f"{'TOTAL ' + home:40} {'':>14} {pp:>12.2f} {grp:>12.2f}")
if rates: print(f"rates ({B.get('rates_date', 'n.d.')}): " + ", ".join(f"1 {home} = {v} {k}" for k, v in rates.items()))
