"""card_repos.py — Featured Projects: 4 pinned-style coloured repo cards in one SVG.
Ported from ref/render.py repos() [lines 859-899]. The reference emitted 4 separate
630x230 SVGs; here they are arranged 2 cols x 2 rows inside a single 1280x560 card,
each 600x214 sub-card drawn in local coords via <g transform>. Data: st['featured'].
"""
from engine import *

W, H = 1280, 560          # outer card
SW, SH = 600, 214         # sub-card
ACCENTS = ACC_BRIGHT   # bright in BOTH themes (dark INK text sits on these)


def build(st):
    body = card(W, H, "Featured Projects")
    for i, f in enumerate(st["featured"][:4]):
        col, row = i % 2, i // 2
        accent = ACCENTS[i % 4]
        name = f["name"]
        desc = f["desc"]
        lang = f["lang"]
        ics = [s for s in f.get("icons", []) if s in ICONS]
        lines = wrap(desc or "No description", "b5", 16, SW - 80)
        s = (f'<defs><linearGradient id="rg{i}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{shade(accent, 1.18)}"/><stop offset="1" stop-color="{accent}"/></linearGradient>'
             f'<clipPath id="rc{i}"><rect width="{SW}" height="{SH}" rx="20"/></clipPath>'
             f'<linearGradient id="sh{i}" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".4"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>'
             f'<rect width="{SW}" height="{SH}" rx="20" fill="url(#rg{i})"/>'
             f'<g clip-path="url(#rc{i})"><circle cx="{SW - 40}" cy="-10" r="120" fill="#fff" opacity=".12"/><circle cx="{SW - 120}" cy="{SH + 40}" r="90" fill="{INK}" opacity=".06"/>'
             f'<rect width="{SW * .4:.0f}" height="{SH}" fill="url(#sh{i})" class="shine" style="animation-delay:{i * .9:.1f}s"/></g>'
             f'<path d="M34 34h14a3 3 0 0 1 3 3v19h-15a2 2 0 0 0 0 4h15M36 34v22" stroke="{INK}" stroke-width="2" fill="none"/>'
             f'<text x="64" y="53" class="b" font-weight="800" font-size="22" fill="{INK}">{esc(name)}</text>'
             f'<rect x="{76 + tw("b8", name, 22):.0f}" y="35" width="58" height="24" rx="12" stroke="{INK}" stroke-opacity=".4" fill="none"/>'
             f'<text x="{105 + tw("b8", name, 22):.0f}" y="52" text-anchor="middle" class="m" font-size="11" fill="{INK}">Public</text>'
             f'<circle cx="{SW - 46}" cy="46" r="18" fill="{INK}"/><path d="M{SW - 52} {52}l12 -12M{SW - 49} 40h9v9" stroke="{accent}" stroke-width="2.2" fill="none" class="nudge"/>')
        for k, ln in enumerate(lines[:2]):
            s += f'<text x="34" y="{100 + k * 24}" class="b" font-weight="500" font-size="16" fill="{INK}" opacity=".8">{esc(ln)}</text>'
        # language pill removed per request
        # tech-icon badges (rounded boxes, bottom-right) removed per request
        body += f'<g transform="translate({col * 652 + 24},{row * 232 + 84})">{s}</g>'
    css = ".nudge{animation:ng 2.4s ease-in-out infinite}@keyframes ng{0%,60%,100%{transform:none}30%{transform:translate(3px,-3px)}}"
    return {"w": W, "h": H, "body": body, "css": css}


if __name__ == "__main__":
    st = load_data()
    r = build(st)
    doc = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{r["w"]}" height="{r["h"]}" viewBox="0 0 {r["w"]} {r["h"]}" fill="none">'
           f'<style>{BASE_CSS}{r["css"]}</style>{r["body"]}</svg>')
    open("test_repos.svg", "w", encoding="utf-8").write(doc)
    print("OK", r["w"], "x", r["h"], "-", len(st["featured"][:4]), "repos,", len(doc), "bytes")
