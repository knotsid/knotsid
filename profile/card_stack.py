"""card_stack.py — 03 · TECH STACK  (ALT design: categorised centred icon board).

Replaces the spinning-3D-rings version with a clean, readable board: three labelled
categories, each a centred row of glossy tiles. Real brand icons where the reference
icon set has them; brand-coloured monogram tiles otherwise (Power BI / Databricks /
SQL / Excel aren't in her icons.json). Charcoal + tangerine palette, .pop stagger.
(The rings version is preserved in git/ref history if you want to switch back.)
"""
import os
from engine import *          # card, icon, esc, ICONS, palette, BASE_CSS, REDUCED, load_data, ROOT

GROUPS = [
    ("LANGUAGES", TANG, [
        {"slug": "javascript", "label": "JavaScript"},
        {"slug": "typescript", "label": "TypeScript"},
        {"slug": "python", "label": "Python"},
    ]),
    ("DATA  ·  BI", BUTTER, [
        {"mono": "BI", "label": "Power BI", "color": "#F2C811"},
        {"mono": "DB", "label": "Databricks", "color": "#FF6B4A"},
        {"mono": "SQL", "label": "T-SQL", "color": "#7FB4FF"},
        {"mono": "XL", "label": "Excel", "color": "#57A773"},
        {"slug": "mysql", "label": "MySQL"},
    ]),
    ("TOOLS  ·  CLOUD", SAGE, [
        {"slug": "git", "label": "Git"},
        {"slug": "docker", "label": "Docker"},
        {"slug": "linux", "label": "Linux"},
        {"slug": "github", "label": "GitHub"},
        {"slug": "react", "label": "React"},
        {"slug": "nodedotjs", "label": "Node.js"},
    ]),
]


def build(st):
    W = 1280
    ts, gap = 66, 30            # tile size, gap between tiles
    top, pitch = 108, 124       # first row top, vertical pitch per category
    H = top + (len(GROUPS) - 1) * pitch + ts + 54
    n_total = sum(len(g[2]) for g in GROUPS)
    body = card(W, H, "Tech Stack", f"{n_total} CORE TOOLS")

    for ri, (gname, gcol, items) in enumerate(GROUPS):
        y = top + ri * pitch
        n = len(items)
        total_w = n * ts + (n - 1) * gap
        sx = (W - total_w) / 2.0
        # centred category label with flanking hairlines — rules placed clear of the text
        hw = tw("mo", gname, 12.5) + 3 * len(gname)        # rendered width incl. letter-spacing
        half = hw / 2 + 16                                  # text half-width + gap before each rule
        body += (f'<text x="{W/2:.0f}" y="{y-16:.0f}" text-anchor="middle" class="m" '
                 f'font-size="12.5" letter-spacing="3" fill="{gcol}">{esc(gname)}</text>')
        body += (f'<rect x="{W/2 - half - 66:.0f}" y="{y-20:.0f}" width="66" height="1.5" fill="{LINE}"/>'
                 f'<rect x="{W/2 + half:.0f}" y="{y-20:.0f}" width="66" height="1.5" fill="{LINE}"/>')
        for k, it in enumerate(items):
            x = sx + k * (ts + gap)
            delay = 0.06 + ri * 0.12 + k * 0.05
            body += f'<g class="pop" style="animation-delay:{delay:.2f}s">'
            body += (f'<rect x="{x:.1f}" y="{y:.0f}" width="{ts}" height="{ts}" rx="16" '
                     f'fill="{BG2}" stroke="{LINE}"/>')
            slug = it.get("slug")
            if slug and slug in ICONS:
                body += icon(slug, x + (ts - 32) / 2, y + (ts - 32) / 2, 32)
            else:
                col = it.get("color", gcol)
                mono = it.get("mono", it["label"][:3].upper())
                fs = 17 if len(mono) <= 2 else (14 if len(mono) == 3 else 11)
                body += (f'<text x="{x+ts/2:.1f}" y="{y+ts/2+fs*0.36:.1f}" text-anchor="middle" '
                         f'class="b" font-weight="800" font-size="{fs}" fill="{col}">{esc(mono)}</text>')
            body += (f'<text x="{x+ts/2:.1f}" y="{y+ts+20:.0f}" text-anchor="middle" class="m" '
                     f'font-size="10" fill="{MUTE}">{esc(it["label"])}</text>')
            body += '</g>'
    return {"w": W, "h": H, "body": body, "css": ""}


if __name__ == "__main__":
    st = load_data()
    r = build(st)
    doc = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {r["w"]} {r["h"]}" '
           f'width="{r["w"]}" height="{r["h"]}" fill="none"><style>{BASE_CSS}{r["css"]}{REDUCED}</style>{r["body"]}</svg>')
    open(os.path.join(ROOT, "test_stack.svg"), "w", encoding="utf-8").write(doc)
    print("OK", r["w"], "x", r["h"], "| body", len(r["body"]), "chars")
