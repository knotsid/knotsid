"""card_connect.py — 'Connect' link buttons (footer text removed per request).
Ported from ref/render.py connect() [902-927]: a centred row of link buttons
(icon, label, pulsing .glow underline), each a real <a href> from st['links'].
Icons: gmail/github from engine.ICONS; linkedin uses her inline fallback;
Portfolio (netlify) has no slug -> clean globe glyph on a teal box.
"""
from engine import *          # noqa: F401,F403

W, H = 1280, 120              # buttons row only (footer line removed)
BW, BH, GAP = 230, 64, 24     # button size / gap
ICY = 20                      # icon box top -> icon centre = ICY+12 = 32 = button centre
TBASE = 38                    # label baseline -> 16px cap centre ≈ 32 (same axis as icon)


def _btn_icon(slug):
    """Icon block in button-local coords (24px box at x=18, y=ICY)."""
    cy = ICY + 12                                       # icon optical centre
    if slug in ICONS:                                    # gmail, github, ...
        return icon(slug, 18, ICY, 24)
    if slug == "linkedin":                               # her fallback, verbatim
        return (f'<rect x="18" y="{ICY}" width="24" height="24" rx="5" fill="#0A66C2"/>'
                f'<text x="30" y="{cy + 6}" text-anchor="middle" class="b" font-weight="700" '
                f'font-size="14" fill="#fff">in</text>')
    # netlify / Portfolio (no slug in her set): globe on a netlify-teal box
    return (f'<rect x="18" y="{ICY}" width="24" height="24" rx="5" fill="#00C7B7"/>'
            f'<g fill="none" stroke="#fff" stroke-width="1.4" stroke-linecap="round">'
            f'<circle cx="30" cy="{cy}" r="7"/><ellipse cx="30" cy="{cy}" rx="3" ry="7"/>'
            f'<path d="M23 {cy}h14M24.2 {cy - 3.5:.1f}h11.6M24.2 {cy + 3.5:.1f}h11.6"/></g>')


def build(st):
    links = st["links"]
    body = card(W, H)                                    # panel chrome, no title
    x0 = (W - (len(links) * BW + (len(links) - 1) * GAP)) // 2
    for i, ln in enumerate(links):
        slug, lab, url = ln["slug"], ln["label"], ln["url"]
        col = [TANG, BUTTER, SAGE, BLUSH][i % 4]
        body += (f'<a href="{esc(url)}" target="_blank">'
                 f'<g transform="translate({x0 + i * (BW + GAP)} 28)">'
                 f'<rect x=".5" y=".5" width="{BW - 1}" height="{BH - 1}" rx="14" fill="{BG}" stroke="{LINE}"/>'
                 f'{_btn_icon(slug)}'
                 f'<text x="54" y="{TBASE}" class="b" font-weight="700" font-size="16" fill="{TEXT}">{esc(lab)}</text>'
                 f'<rect x="14" y="{BH - 4}" width="{BW - 28}" height="3" rx="1.5" fill="{col}" '
                 f'class="glow" style="animation-delay:{i * .3:.1f}s"/>'
                 f'</g></a>')
    css = ".glow{animation:glow 2.1s ease-in-out infinite}@keyframes glow{0%,100%{opacity:.25}50%{opacity:1}}"
    return {"w": W, "h": H, "body": body, "css": css}


if __name__ == "__main__":
    st = load_data()
    r = build(st)
    doc = (f'<svg xmlns="http://www.w3.org/2000/svg" '
           f'width="{r["w"]}" height="{r["h"]}" viewBox="0 0 {r["w"]} {r["h"]}" fill="none">'
           f'<style>{BASE_CSS}{r["css"]}{REDUCED}</style>{r["body"]}</svg>')
    open("test_connect.svg", "w", encoding="utf-8").write(doc)
    print("OK", f'{r["w"]}x{r["h"]}', f'{len(doc) / 1024:.1f} KB', "-> test_connect.svg")
