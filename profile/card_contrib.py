"""card_contrib.py — 06 · CONTRIBUTION TETRIS (crane drops the blocks).
Ported from ref/render.py contrib(); adapted to real GitHub levels: st['levels']
is a chronological list of [date, level(0-4)] — cells colored HEAT[level] directly.
"""
from engine import *


def build(st):
    W, H = 1280, 470
    levels = st["levels"][-371:]
    first = dt.date.fromisoformat(levels[0][0])
    pad = (first.weekday() + 1) % 7
    cs, gap = 17, 4
    ncols = (pad + len(levels) + 6) // 7
    gx = round((W - ncols * (cs + gap) + gap) / 2)
    gy, D, step = 184, 16, .045
    MN = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
    cells, mask, labels, last_m = "", "", "", None
    busiest = max(range(len(levels)), key=lambda i: levels[i][1])
    bxy = None
    for i, (ds, lv) in enumerate(levels):
        idx = i + pad
        col, row = idx // 7, idx % 7
        x, y = gx + col * (cs + gap), gy + row * (cs + gap)
        d = dt.date.fromisoformat(ds)
        if d.day <= 7 and d.month != last_m:
            labels += f'<text x="{x}" y="{gy - 12}" class="m" font-size="12" fill="{MUTE}">{MN[d.month - 1]}</text>'
            last_m = d.month
        cells += (f'<rect class="c" x="{x}" y="{y}" width="{cs}" height="{cs}" rx="4" fill="{HEAT[lv]}" '
                  f'style="animation-delay:{col * step + (6 - row) * .05:.2f}s"/>')
        mask += f'<rect x="{x}" y="{y}" width="{cs}" height="{cs}" rx="4"/>'
        if i == busiest:
            bxy = (x + cs / 2, y + cs)
        if i == len(levels) - 1:
            cells += f'<rect x="{x - 2}" y="{y - 2}" width="{cs + 4}" height="{cs + 4}" rx="5" stroke="{TEXT}" stroke-width="1.5" class="breathe"/>'
    for k, lab in [(1, "Mon"), (3, "Wed"), (5, "Fri")]:
        labels += f'<text x="{gx - 12}" y="{gy + k * (cs + gap) + 13}" text-anchor="end" class="m" font-size="11" fill="{DIM}">{lab}</text>'
    gh, gw = 7 * (cs + gap), ncols * (cs + gap)
    # the crane: gantry rail, trolley, cable and claw — travels over the grid as each column drops
    ry = 92
    crane = (f'<rect x="{gx - 30}" y="{ry - 3}" width="{gw + 60}" height="6" rx="3" fill="{BG2}" stroke="{LINE}"/>'
             + "".join(f'<rect x="{gx - 30 + k * 40}" y="{ry - 1}" width="18" height="2" fill="{LINE}"/>' for k in range(int((gw + 60) / 40)))
             + f'<rect x="{gx - 38}" y="{ry - 10}" width="12" height="{gy + gh - ry + 10}" rx="3" fill="{BG2}" stroke="{LINE}"/>'
               f'<rect x="{gx + gw + 26}" y="{ry - 10}" width="12" height="{gy + gh - ry + 10}" rx="3" fill="{BG2}" stroke="{LINE}"/>'
               f'<g class="trolley"><rect x="{gx - 14}" y="{ry - 12}" width="46" height="18" rx="5" fill="{BUTTER}"/>'
               f'<circle cx="{gx - 4}" cy="{ry + 6}" r="4" fill="{INK}"/><circle cx="{gx + 22}" cy="{ry + 6}" r="4" fill="{INK}"/>'
               f'<rect x="{gx - 6}" y="{ry - 8}" width="30" height="5" rx="2" fill="{INK}" opacity=".25"/>'
               f'<g class="cable"><path d="M{gx + 9} {ry + 6}V{ry + 34}" stroke="{MUTE}" stroke-width="2"/>'
               f'<path d="M{gx + 9} {ry + 34}l-10 8v8M{gx + 9} {ry + 34}l10 8v8" stroke="{TANG}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none" class="claw"/>'
               f'<rect x="{gx + 1}" y="{ry + 40}" width="16" height="16" rx="4" fill="{SAGE}" class="held"/></g>'
               f'<circle cx="{gx + 9}" cy="{ry - 3}" r="3" fill="{TANG}" class="blink"/></g>')
    sweep = (f'<defs><mask id="cm"><g fill="#fff">{mask}</g></mask><linearGradient id="sw" x1="0" x2="1"><stop offset="0" stop-color="#FFF6D6" stop-opacity="0"/>'
             f'<stop offset=".5" stop-color="#FFF6D6" stop-opacity=".8"/><stop offset="1" stop-color="#FFF6D6" stop-opacity="0"/></linearGradient></defs>'
             f'<g mask="url(#cm)"><rect class="sweep" x="{gx - 160}" y="{gy}" width="160" height="{gh}" fill="url(#sw)"/></g>')
    call = ""
    if bxy and levels[busiest][1]:
        bx, by = bxy
        lab = "peak activity · " + fmt(levels[busiest][0])
        lw = tw("mo", lab, 12) + 24
        lx = min(max(bx - lw / 2, 30), W - 30 - lw)
        ty = gy + gh + 16
        call = (f'<g class="tip"><path d="M{bx:.0f} {by + 2:.0f}V{ty}" stroke="{TEXT}" stroke-width="1.2" stroke-dasharray="2 3"/>'
                f'<rect x="{lx:.0f}" y="{ty}" width="{lw:.0f}" height="28" rx="8" fill="{TEXT}"/>'
                f'<text x="{lx + 12:.0f}" y="{ty + 18}" class="m" font-size="12" fill="{BG}">{esc(lab)}</text></g>')
    body = card(W, H, f"{'≈' if st.get('approx') else ''}{st['total']:,} contributions in the last year", "CONTRIBUTION TETRIS")
    body += crane + labels + cells + sweep + call
    lx = W - 32 - 6 * 21 - 82
    body += f'<text x="{lx}" y="{H - 26}" class="m" font-size="12" fill="{DIM}">Less</text>'
    for k in range(6):
        body += f'<rect x="{lx + 40 + k * 21}" y="{H - 39}" width="16" height="16" rx="4" fill="{HEAT[k]}"/>'
    body += f'<text x="{lx + 46 + 6 * 21}" y="{H - 26}" class="m" font-size="12" fill="{DIM}">More</text>'
    body += f'<text x="32" y="{H - 26}" class="m" font-size="12" fill="{DIM}">the crane drops every day into place, then the year clears like a finished line</text>'
    t_end = ncols * step / D * 100
    css = (f".c{{transform-box:fill-box;transform-origin:center;animation:drop {D}s cubic-bezier(.3,.6,.4,1) infinite}}"
           "@keyframes drop{0%{transform:translateY(-110px);opacity:0}2%{opacity:1}6%{transform:translateY(0)}7.5%{transform:translateY(-5px)}9%{transform:translateY(0)}"
           "85%{transform:none;opacity:1}87%{transform:scale(1.3);opacity:1}91%,100%{transform:scale(0);opacity:0}}"
           f".trolley{{animation:trolley {D}s linear infinite}}@keyframes trolley{{0%{{transform:translateX(0)}}{t_end:.2f}%,84%{{transform:translateX({gw - cs}px)}}96%,100%{{transform:translateX(0)}}}}"
           f".held{{animation:held .72s steps(1) infinite}}@keyframes held{{50%{{opacity:0}}}}"
           f".claw{{transform-box:fill-box;transform-origin:top;animation:claw .72s ease-in-out infinite}}@keyframes claw{{50%{{transform:scaleX(1.35)}}}}"
           f".sweep{{animation:sweep 5s 3s linear infinite}}@keyframes sweep{{from{{transform:translateX(0)}}to{{transform:translateX({gw + 320}px)}}}}"
           f".tip{{animation:tip {D}s infinite}}@keyframes tip{{0%,22%{{opacity:0}}27%,82%{{opacity:1}}86%,100%{{opacity:0}}}}")
    return {"w": W, "h": H, "body": body, "css": css}


if __name__ == "__main__":
    st = load_data(); r = build(st)
    doc = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {r["w"]} {r["h"]}" width="{r["w"]}" height="{r["h"]}"><style>{BASE_CSS}{r["css"]}</style>{r["body"]}</svg>'
    open("test_contrib.svg", "w", encoding="utf-8").write(doc); print("OK", r["w"], r["h"], len(doc))
