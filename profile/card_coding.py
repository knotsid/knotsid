"""card_coding.py — 'Competitive Programming' card.
Faithful port of ref/render.py coding() [lines 834-856]: 4 gradient tiles
(LeetCode, CodeChef, GeeksforGeeks, HackerRank) with big number, label,
progress bar, shine sweep, hover float and a big rotated watermark icon.
Built from st['cp'] (slug/name/num/label/frac/color) — he hasn't provided
stats, so num='—' and frac=0 render honestly ('—' + empty bar).
"""
from engine import *

W, H = 1280, 300


def build(st):
    body = card(W, H, "Competitive Programming", "ADD YOUR STATS")
    w = (W - 64 - 3 * 16) / 4
    for k, c in enumerate(st["cp"]):
        slug, name, num, lab, fr, col = c["slug"], c["name"], c["num"], c["label"], c["frac"], c["color"]
        x = 32 + k * (w + 16)
        body += (f'<defs><linearGradient id="cc{k}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{shade(col, 1.15)}"/><stop offset="1" stop-color="{col}"/></linearGradient>'
                 f'<clipPath id="ck{k}"><rect x="{x:.0f}" y="78" width="{w:.0f}" height="196" rx="18"/></clipPath>'
                 f'<linearGradient id="sh" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".45"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>'
                 f'<g class="rise" style="animation-delay:{.15 + k * .1:.2f}s"><g class="hover" style="animation-delay:{-k * .7:.1f}s">'
                 f'<rect x="{x:.0f}" y="78" width="{w:.0f}" height="196" rx="18" fill="url(#cc{k})"/>'
                 f'<g clip-path="url(#ck{k})"><g opacity=".14" transform="rotate(-14 {x + w - 50:.0f} 200)">{icon(slug, round(x + w - 120), 130, 130, INK)}</g>'
                 f'<rect x="{x:.0f}" y="78" width="{w * .5:.0f}" height="196" fill="url(#sh)" class="shine" style="animation-delay:{k * .8:.1f}s"/></g>'
                 f'<rect x="{x + 20:.0f}" y="98" width="46" height="46" rx="12" fill="{INK}"/>{icon(slug, round(x + 31), 109, 24)}'
                 f'<text x="{x + 80:.0f}" y="127" class="b" font-weight="800" font-size="18" fill="{INK}">{esc(name)}</text>'
                 f'<text x="{x + 20:.0f}" y="210" class="b" font-weight="800" font-size="54" letter-spacing="-2" fill="{INK}">{esc(num)}</text>'
                 f'<text x="{x + 22:.0f}" y="234" class="m" font-size="12" fill="{INK}" opacity=".75">{esc(lab)}</text>'
                 f'<rect x="{x + 20:.0f}" y="250" width="{w - 40:.0f}" height="7" rx="3.5" fill="{INK}" opacity=".18"/>'
                 f'<rect x="{x + 20:.0f}" y="250" width="{(w - 40) * fr:.0f}" height="7" rx="3.5" fill="{INK}" class="grow" style="animation-delay:{.6 + k * .1:.2f}s"/></g></g>')
    body += f'<text x="{W - 32}" y="{H - 14}" text-anchor="end" class="m" font-size="10" fill="{DIM}">sample — add your stats</text>'
    css = ".hover{animation:hover 5s ease-in-out infinite}@keyframes hover{50%{transform:translateY(-5px)}}"
    return {"w": W, "h": H, "body": body, "css": css}


if __name__ == "__main__":
    st = load_data()
    r = build(st)
    doc = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {r["w"]} {r["h"]}" width="{r["w"]}" height="{r["h"]}"><style>{BASE_CSS}{r["css"]}</style>{r["body"]}</svg>'
    open("test_coding.svg", "w", encoding="utf-8").write(doc)
    print("OK", r["w"], "x", r["h"], len(doc), "bytes,", doc.count("<rect"), "rects,", doc.count('class="shine"'), "shines,", doc.count('class="hover"'), "hovers")
