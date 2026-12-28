"""card_stats.py — 04 · STATS + LANGUAGES side by side on one 1280×380 canvas.
Faithful port of ref/render.py stats_card() [511-541] and langs_card() [544-584]:
each 630-wide card body is built at local x=0, stats wrapped in <g> (x 0..630),
langs in <g transform='translate(650,0)'> (x 650..1280). 3D iso bars + spinning
rank coin (bar3/coin/shadow) and 3D language donut (seg/lift) — all animations kept.
Fonts are the Google-Fonts classes .b/.m from the page head; nothing embedded.
"""
import math
from engine import *


def _stats(st):
    """stats_card(st) — 3D iso bars for Stars/Commits/PRs/Issues/Contrib. + rank coin."""
    W, H = 630, 380
    score = min(100, st["commits"] / 10 + st["stars"] * 1.5 + st["prs"] * 2 + st["followers"] * .4 + st["contributed"] * 2)
    grade = "S" if score >= 95 else "A+" if score >= 80 else "A" if score >= 65 else "A-" if score >= 50 else "B+" if score >= 35 else "B"
    rows = [("Stars", st["stars"], BUTTER), ("Commits", st["commits"], TANG), ("PRs", st["prs"], SAGE),
            ("Issues", st["issues"], BLUSH), ("Contrib.", st["contributed"], "#C9B8FF")]
    body = card(W, H, f"{st['name'].split()[0]}’s GitHub Stats")
    mxl = max(math.log10(v + 1) for _, v, _ in rows) or 1
    base = 312
    floor = poly([(34, base + 4), (34 + 5 * 66, base + 4 + 5 * 66 * 0), (34 + 5 * 66 + 40, base - 16), (74, base - 16)])
    body += f'<path d="{floor}" fill="{BG2}"/>'
    for k, (lab, v, col) in enumerate(rows):
        x = 44 + k * 66
        h = 26 + 150 * math.log10(v + 1) / mxl
        body += (f'<g class="bar3" style="animation-delay:{.25 + k * .1:.2f}s">{iso_bar(x, base, 30, 22, h, col)}</g>'
                 f'<text x="{x + 26}" y="{base - h - 20:.0f}" text-anchor="middle" class="b pop" font-weight="800" font-size="17" fill="{TEXT}" style="animation-delay:{.9 + k * .1:.2f}s">{v:,}</text>'
                 f'<text x="{x + 26}" y="{base + 40}" text-anchor="middle" class="m" font-size="11" fill="{MUTE}">{lab}</text>')
    # spinning 3D rank coin
    gx, gy, r = 500, 196, 66
    coin = (f'<ellipse cx="{gx}" cy="{gy + 92}" rx="58" ry="10" fill="#000" opacity=".45" class="shadow"/>'
            f'<g class="coin"><circle cx="{gx}" cy="{gy}" r="{r}" fill="url(#cg)"/><circle cx="{gx}" cy="{gy}" r="{r - 9}" stroke="{shade(BUTTER, .6)}" stroke-width="2"/>'
            f'<circle cx="{gx}" cy="{gy}" r="{r - 9}" fill="url(#cg2)"/>'
            f'<text x="{gx}" y="{gy + 17}" text-anchor="middle" class="b" font-weight="800" font-size="48" fill="{INK}">{grade}</text></g>'
            f'<text x="{gx}" y="{gy + 124}" text-anchor="middle" class="m" font-size="11" letter-spacing="1.5" fill="{DIM}">GITHUB RANK</text>')
    body += (f'<defs><linearGradient id="cg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{shade(BUTTER, 1.3)}"/><stop offset=".5" stop-color="{BUTTER}"/><stop offset="1" stop-color="{shade(TANG, .8)}"/></linearGradient>'
             f'<radialGradient id="cg2" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#fff" stop-opacity=".55"/><stop offset=".6" stop-color="#fff" stop-opacity="0"/></radialGradient></defs>' + coin)
    css = (".bar3{transform-box:fill-box;transform-origin:bottom;animation:b3 1.2s cubic-bezier(.34,1.4,.64,1) both}@keyframes b3{from{transform:scaleY(0)}}"
           f".coin{{transform-box:view-box;transform-origin:{gx}px {gy}px;animation:coinin 1s .3s cubic-bezier(.34,1.56,.64,1) both,flip 6s 1.5s ease-in-out infinite}}"
           "@keyframes coinin{from{transform:scale(0)}}@keyframes flip{0%,70%,100%{transform:scaleX(1)}80%{transform:scaleX(.06)}90%{transform:scaleX(1)}}"
           ".shadow{transform-box:fill-box;transform-origin:center;animation:sh 6s 1.5s ease-in-out infinite}@keyframes sh{0%,70%,100%{transform:scaleX(1)}80%{transform:scaleX(.3)}90%{transform:scaleX(1)}}")
    return body, css


def _langs(st):
    """langs_card(st) — 3D donut of st['langs'] + center count + right-side legend."""
    W, H = 630, 380
    langs = st["langs"][:7]
    tot = sum(l[1] for l in langs) or 1
    body = card(W, H, "Most Used Languages")
    cx, cy, rx, ry, th = 180, 220, 140, 70, 26
    k_in = .52
    segs_side, segs_top = "", ""
    a = -math.pi / 2
    for k, (n, v, col) in enumerate(langs):
        a1 = a + 2 * math.pi * v / tot
        steps = max(3, int((a1 - a) / .08))
        outer = [(cx + rx * math.cos(a + (a1 - a) * i / steps), cy + ry * math.sin(a + (a1 - a) * i / steps)) for i in range(steps + 1)]
        inner = [(cx + rx * k_in * math.cos(a + (a1 - a) * i / steps), cy + ry * k_in * math.sin(a + (a1 - a) * i / steps)) for i in range(steps + 1)]
        top = poly(outer + inner[::-1])
        # front wall: only where the outer edge faces the viewer (sin > 0)
        wall = ""
        lo, hi = max(a, 0), min(a1, math.pi)
        for (l0, l1) in [(lo, hi), (max(a, 2 * math.pi), min(a1, 3 * math.pi))]:
            if l1 > l0:
                s2 = max(2, int((l1 - l0) / .08))
                edge = [(cx + rx * math.cos(l0 + (l1 - l0) * i / s2), cy + ry * math.sin(l0 + (l1 - l0) * i / s2)) for i in range(s2 + 1)]
                wall += f'<path d="{poly(edge + [(x, y + th) for x, y in edge[::-1]])}" fill="{shade(col, .55)}"/>'
        lift = "lift" if k == 0 else ""
        segs_side += f'<g class="seg {lift}" style="animation-delay:{.2 + k * .12:.2f}s">{wall}</g>'
        segs_top += f'<g class="seg {lift}" style="animation-delay:{.2 + k * .12:.2f}s"><path d="{top}" fill="{col}" stroke="{BG}" stroke-width="1.5"/></g>'
        a = a1
    body += (f'<ellipse cx="{cx}" cy="{cy + th + 16}" rx="{rx + 6}" ry="{ry * .5}" fill="#000" opacity=".4"/>'
             f'<g>{segs_side}{segs_top}</g>'
             f'<ellipse cx="{cx}" cy="{cy}" rx="{rx * k_in - 1:.0f}" ry="{ry * k_in - 1:.0f}" fill="{BG}"/>'
             f'<text x="{cx}" y="{cy + 7}" text-anchor="middle" class="b pop" font-weight="800" font-size="20" fill="{TEXT}" style="animation-delay:1s">{len(st["langs"])} langs</text>')
    for k, (n, v, col) in enumerate(langs):
        ly = 110 + k * 36
        body += (f'<g class="rise" style="animation-delay:{.5 + k * .07:.2f}s"><rect x="372" y="{ly - 13}" width="14" height="14" rx="4" fill="{col}"/>'
                 f'<text x="396" y="{ly}" class="b" font-weight="500" font-size="16" fill="{TEXT}">{esc(n)}</text>'
                 f'<text x="{W - 34}" y="{ly}" text-anchor="end" class="m" font-size="13" fill="{MUTE}">{100 * v / tot:.1f}%</text></g>')
    if st.get("sample"):
        body += f'<text x="{W - 32}" y="{H - 16}" text-anchor="end" class="m" font-size="9" fill="{DIM}">sample data</text>'
    css = (".seg{animation:seg 1s cubic-bezier(.34,1.56,.64,1) both}@keyframes seg{from{opacity:0;transform:translateY(-40px)}}"
           ".lift{animation:seg 1s .2s cubic-bezier(.34,1.56,.64,1) both,lift 4s 1.5s ease-in-out infinite}@keyframes lift{0%,100%{transform:none}50%{transform:translateY(-12px)}}")
    return body, css


def build(st):
    stats_body, stats_css = _stats(st)
    langs_body, langs_css = _langs(st)
    body = f'<g>{stats_body}</g><g transform="translate(650,0)">{langs_body}</g>'
    css = stats_css + langs_css + REDUCED
    return {"w": 1280, "h": 380, "body": body, "css": css}


if __name__ == "__main__":
    st = load_data()
    r = build(st)
    doc = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {r["w"]} {r["h"]}" width="{r["w"]}" height="{r["h"]}" fill="none">'
           f'<style>{BASE_CSS}{r["css"]}</style>{r["body"]}</svg>')
    open("test_stats.svg", "w", encoding="utf-8").write(doc)
    print("OK", f'{r["w"]}x{r["h"]}', "| body", len(r["body"]), "chars | css", len(r["css"]), "chars | doc", len(doc), "chars")
