"""Country theme for the dossier: optional "theme" block in trip.json, validated, turned into CSS.

  "theme": {
    "country": "China",
    "note": "Vermilion and imperial gold from lacquer and palace roofs; Noto Serif SC for headings.",
    "light": {"acc": "#b0201c", "warm": "#8a6200", "bg": "#faf5ee", "acc_soft": "#f6e3df"},
    "dark":  {"acc": "#ff8a7a", "warm": "#e8c060", "bg": "#1a1210", "card": "#24191a"},
    "font_display": "Noto Serif SC",
    "font_body": "Noto Sans SC",
    "pattern": "lattice"
  }

Every key is optional; missing colours keep the neutral defaults below (the values in assets/style.css).
Used by render.py (applies it) and check_trip.py (reports problems). A theme that fails is not applied.
"""
import re

DEFAULTS = {
    "light": dict(bg="#f4f6f9", card="#ffffff", ink="#152036", mute="#596480", rule="#d8dfea", acc="#1f4fb0",
                  acc_soft="#e6edfb", warm="#a3303d", ok="#257552", sea="#e3ecf7", land="#dde3ec", hl="#c9d6ee"),
    "dark": dict(bg="#0f1420", card="#161d2c", ink="#e7ecf6", mute="#9da8c0", rule="#28324a", acc="#91b2ff",
                 acc_soft="#1d2b4e", warm="#ff919a", ok="#72d4a4", sea="#111a2d", land="#1e2739", hl="#283a63"),
}
# text colour on background colour that must reach WCAG AA for normal text (4.5:1)
PAIRS = [("ink", "bg"), ("ink", "card"), ("mute", "bg"), ("mute", "card"), ("acc", "bg"), ("acc", "card"),
         ("acc", "acc_soft"), ("warm", "bg"), ("warm", "card"), ("ok", "card")]
# one-line SVG tiles drawn in the accent colour at low opacity behind the title block
PATTERNS = {
    "lattice": '<path d="M0 12h24M12 0v24M6 6h12v12H6z" fill="none" stroke="#000" stroke-width="1.2"/>',
    "waves": '<path d="M0 12q6-8 12 0t12 0M0 24q6-8 12 0t12 0" fill="none" stroke="#000" stroke-width="1.2"/>',
    "dots": '<circle cx="6" cy="6" r="1.6"/><circle cx="18" cy="18" r="1.6"/>',
    "diamonds": '<path d="M12 2l10 10-10 10L2 12z" fill="none" stroke="#000" stroke-width="1.2"/>',
    "stripes": '<path d="M-6 6l12-12M0 24L24 0M18 30l12-12" stroke="#000" stroke-width="2"/>',
    "tiles": '<path d="M12 0l3 9 9 3-9 3-3 9-3-9-9-3 9-3z" fill="none" stroke="#000" stroke-width="1.2"/>',
}
HEX = re.compile(r"^#[0-9a-fA-F]{6}$")
FONT = re.compile(r"^[A-Za-z0-9 ]{2,60}$")


def _lum(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def contrast(a, b):
    la, lb = sorted((_lum(a), _lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def problems(th):
    """List of errors; empty means the theme can be applied."""
    out = []
    if not isinstance(th, dict):
        return ["theme must be an object"]
    for k in th:
        if k not in ("country", "note", "light", "dark", "font_display", "font_body", "pattern"):
            out.append(f"theme: unknown key '{k}'")
    for mode in ("light", "dark"):
        given = th.get(mode, {})
        for k, v in given.items():
            if k not in DEFAULTS[mode]:
                out.append(f"theme.{mode}: unknown colour '{k}' (allowed: {', '.join(DEFAULTS[mode])})")
            elif not isinstance(v, str) or not HEX.match(v):
                out.append(f"theme.{mode}.{k}: '{v}' is not a #rrggbb colour")
        if out:
            continue
        col = {**DEFAULTS[mode], **given}
        for fg, bg in PAIRS:
            r = contrast(col[fg], col[bg])
            if r < 4.5:
                out.append(f"theme.{mode}: {fg} {col[fg]} on {bg} {col[bg]} has contrast {r:.2f}, needs 4.5")
    for k in ("font_display", "font_body"):
        if k in th and not (isinstance(th[k], str) and FONT.match(th[k])):
            out.append(f"theme.{k}: '{th[k]}' is not a plain font family name")
    if th.get("pattern", "none") not in (*PATTERNS, "none"):
        out.append(f"theme.pattern: '{th['pattern']}' (allowed: {', '.join(PATTERNS)}, none)")
    return out


def font_families(th):
    """Google Fonts family parameters for the theme's fonts."""
    fams = []
    if th.get("font_display"):
        fams.append(th["font_display"].replace(" ", "+"))
    if th.get("font_body"):
        fams.append(th["font_body"].replace(" ", "+") + ":wght@400;500;600")
    return fams


def css(th):
    """CSS appended after style.css. Call only when problems(th) is empty."""
    light, dark = th.get("light", {}), th.get("dark", {})
    keys = [k for k in DEFAULTS["light"] if k in light or k in dark]
    var = lambda k: "--" + k.replace("_", "-")
    rules = [f'{var(k)}:light-dark({light.get(k, DEFAULTS["light"][k])},{dark.get(k, DEFAULTS["dark"][k])})' for k in keys]
    if th.get("font_display"):
        rules.append(f'--serif:"{th["font_display"]}",Georgia,serif')
    if th.get("font_body"):
        rules.append(f'--sans:"{th["font_body"]}",system-ui,sans-serif;--cond:"{th["font_body"]}",system-ui,sans-serif')
    out = ":root{" + ";".join(rules) + "}" if rules else ""
    tile = PATTERNS.get(th.get("pattern", "none"))
    if tile:
        svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24">{tile}</svg>'.replace("#", "%23").replace('"', "'")
        out += ('.top{position:relative;isolation:isolate}.top::before{content:"";position:absolute;inset:-12px -16px 0;z-index:-1;'
                f'background:var(--acc);opacity:.08;pointer-events:none;-webkit-mask:url("data:image/svg+xml,{svg}");mask:url("data:image/svg+xml,{svg}")}}'
                '@media print{.top::before{display:none}}')
    return out


if __name__ == "__main__":  # self-check
    assert round(contrast("#000000", "#ffffff"), 1) == 21.0
    assert problems({}) == [], problems({})
    assert any("contrast" in p for p in problems({"light": {"acc": "#ffff00"}}))
    assert problems({"light": {"acc": "red"}}) and problems({"pattern": "x"}) and problems({"font_display": "a;}"})
    ok = {"light": {"acc": "#b0201c"}, "font_display": "Noto Serif SC", "pattern": "lattice"}
    assert problems(ok) == [] and "--acc:light-dark(#b0201c,#91b2ff)" in css(ok) and "mask:" in css(ok)
    print("theme.py ok")
