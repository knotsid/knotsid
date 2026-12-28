"""card_connect.py — 'Connect' buttons + footer, faithful port of ref/render.py connect() [902-927].

Hers emitted one small SVG per link button (180×56: icon, label, pulsing .glow
underline) plus a separate 1280×110 footer SVG whose message reveals through a
.type clip-path rect (scaleX steps typewriter). This port combines both into ONE
1280×230 card: a centred row of four 230×64 buttons (total 4·230+3·24=992,
start x=144, y=28), each a real <a href> from st['links'], then her footer
message centred at y≈170 with the same clip-path reveal.

Icons: gmail/github come from engine.ICONS; linkedin uses her inline fallback
(#0A66C2 rounded box + white 'in'); netlify (Portfolio) has no slug in her icon
set → clean globe glyph on a netlify-teal box. Underline colours cycle
TANG/BUTTER/SAGE/BLUSH with her staggered .glow delay (i·.3s).
"""
from engine import *          # noqa: F401,F403

W, H = 1280, 230              # combined canvas (buttons row + footer)
BW, BH, GAP = 230, 64, 24     # button size / gap per task layout
MSG = "Thanks for stopping by — let\u2019s build something that scales."


def _btn_icon(slug):
    """Icon block in button-local coords (box at 18,16 size 24), per her connect()."""
    if slug in ICONS:                                    # gmail, github, …
        return icon(slug, 18, 16, 24)
    if slug == "linkedin":                               # her fallback, verbatim
        return (f'<rect x="18" y="16" width="24" height="24" rx="5" fill="#0A66C2"/>'
                f'<text x="30" y="34" text-anchor="middle" class="b" font-weight="700" '
                f'font-size="14" fill="#fff">in</text>')
    # netlify / Portfolio (no slug in her set): globe on a netlify-teal box
    return (f'<rect x="18" y="16" width="24" height="24" rx="5" fill="#00C7B7"/>'
            f'<g fill="none" stroke="#fff" stroke-width="1.4" stroke-linecap="round">'
            f'<circle cx="30" cy="28" r="7"/><ellipse cx="30" cy="28" rx="3" ry="7"/>'
            f'<path d="M23 28h14M24.2 24.5h11.6M24.2 31.5h11.6"/></g>')


def build(st):
    links = st["links"]
    body = card(W, H)                                    # panel chrome, no title
    x0 = (W - (len(links) * BW + (len(links) - 1) * GAP)) // 2   # 144 for 4 links
    for i, ln in enumerate(links):
        slug, lab, url = ln["slug"], ln["label"], ln["url"]
        col = [TANG, BUTTER, SAGE, BLUSH][i % 4]
        body += (f'<a href="{esc(url)}" target="_blank">'
                 f'<g transform="translate({x0 + i * (BW + GAP)} 28)">'
                 f'<rect x=".5" y=".5" width="{BW - 1}" height="{BH - 1}" rx="14" fill="{BG}" stroke="{LINE}"/>'
                 f'{_btn_icon(slug)}'
                 f'<text x="54" y="40" class="b" font-weight="700" font-size="16" fill="{TEXT}">{esc(lab)}</text>'
                 f'<rect x="14" y="{BH - 4}" width="{BW - 28}" height="3" rx="1.5" fill="{col}" '
                 f'class="glow" style="animation-delay:{i * .3:.1f}s"/>'
                 f'</g></a>')
    # footer — her typewriter clip-path reveal, shifted into the taller card
    wpx = tw("mo", MSG, 18)
    x = (W - wpx) / 2
    body += (f'<clipPath id="ft"><rect x="{x - 2:.0f}" y="144" width="{wpx + 4:.0f}" height="40" class="type"/></clipPath>'
             f'<text x="{x:.0f}" y="170" class="m" font-size="18" fill="{MUTE}" clip-path="url(#ft)">{esc(MSG)}</text>')
    css = (".glow{animation:glow 2.1s ease-in-out infinite}@keyframes glow{0%,100%{opacity:.25}50%{opacity:1}}"
           f".type{{transform-box:fill-box;transform-origin:left;animation:type 4s steps({len(MSG)}) infinite alternate}}"
           "@keyframes type{from{transform:scaleX(0)}55%,to{transform:scaleX(1)}}")
    return {"w": W, "h": H, "body": body, "css": css}


if __name__ == "__main__":
    st = load_data()
    r = build(st)
    doc = (f'<svg xmlns="http://www.w3.org/2000/svg" '
           f'width="{r["w"]}" height="{r["h"]}" viewBox="0 0 {r["w"]} {r["h"]}" fill="none">'
           f'<style>{BASE_CSS}{r["css"]}{REDUCED}</style>{r["body"]}</svg>')
    open("test_connect.svg", "w", encoding="utf-8").write(doc)
    print("OK", f'{r["w"]}x{r["h"]}', f'{len(doc) / 1024:.1f} KB', "→ test_connect.svg")
