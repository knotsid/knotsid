"""card_coding.py — 'Competitive Programming' card: 3 real profiles with live
stats pulled from each platform (LeetCode / CodeChef / GeeksforGeeks) + links.
Ported from ref/render.py coding(): gradient tiles with big number, label,
sub-line, progress bar, shine sweep, hover float, rotated watermark icon.
"""
from engine import *

W, H = 1280, 300


def build(st):
    cps = st["cp"]
    n = len(cps)
    gap = 16
    body = card(W, H, "Competitive Programming", "LeetCode · CodeChef · GeeksforGeeks")
    w = (W - 64 - (n - 1) * gap) / n
    for k, c in enumerate(cps):
        slug, name = c["slug"], c["name"]
        handle = c.get("handle", "notsid")
        num, lab, sub = c["num"], c["label"], c.get("sub", "")
        fr, col, url = c["frac"], c["color"], c.get("url", "#")
        x = 32 + k * (w + gap)
        body += (f'<defs><linearGradient id="cc{k}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{shade(col, 1.15)}"/><stop offset="1" stop-color="{col}"/></linearGradient>'
                 f'<clipPath id="ck{k}"><rect x="{x:.0f}" y="78" width="{w:.0f}" height="196" rx="18"/></clipPath>'
                 f'<linearGradient id="sh{k}" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".45"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>'
                 f'<a href="{esc(url)}" target="_blank">'
                 f'<g class="rise" style="animation-delay:{.15 + k * .1:.2f}s"><g class="hover" style="animation-delay:{-k * .7:.1f}s">'
                 f'<rect x="{x:.0f}" y="78" width="{w:.0f}" height="196" rx="18" fill="url(#cc{k})"/>'
                 f'<g clip-path="url(#ck{k})"><g opacity=".14" transform="rotate(-14 {x + w - 60:.0f} 200)">{icon(slug, round(x + w - 130), 125, 140, INK)}</g>'
                 f'<rect x="{x:.0f}" y="78" width="{w * .5:.0f}" height="196" fill="url(#sh{k})" class="shine" style="animation-delay:{k * .8:.1f}s"/></g>'
                 f'<rect x="{x + 22:.0f}" y="98" width="46" height="46" rx="12" fill="{INK}"/>{icon(slug, round(x + 33), 109, 24)}'
                 f'<text x="{x + 82:.0f}" y="120" class="b" font-weight="800" font-size="19" fill="{INK}">{esc(name)}</text>'
                 f'<text x="{x + 82:.0f}" y="138" class="m" font-size="11.5" fill="{INK}" opacity=".7">@{esc(handle)}</text>'
                 f'<text x="{x + 22:.0f}" y="206" class="b" font-weight="800" font-size="52" letter-spacing="-2" fill="{INK}">{esc(num)}</text>'
                 f'<text x="{x + 24:.0f}" y="228" class="m" font-size="12" fill="{INK}" opacity=".82">{esc(lab)}</text>'
                 f'<text x="{x + 24:.0f}" y="246" class="m" font-size="11" fill="{INK}" opacity=".6">{esc(sub)}</text>'
                 f'<rect x="{x + 22:.0f}" y="256" width="{w - 44:.0f}" height="6" rx="3" fill="{INK}" opacity=".18"/>'
                 f'<rect x="{x + 22:.0f}" y="256" width="{(w - 44) * fr:.0f}" height="6" rx="3" fill="{INK}" class="grow" style="animation-delay:{.6 + k * .1:.2f}s"/></g></g></a>')
    css = ".hover{animation:hover 5s ease-in-out infinite}@keyframes hover{50%{transform:translateY(-5px)}}"
    return {"w": W, "h": H, "body": body, "css": css}


if __name__ == "__main__":
    st = load_data()
    r = build(st)
    doc = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {r["w"]} {r["h"]}" width="{r["w"]}" height="{r["h"]}"><style>{BASE_CSS}{r["css"]}</style>{r["body"]}</svg>'
    open("test_coding.svg", "w", encoding="utf-8").write(doc)
    print("OK", r["w"], "x", r["h"], len(doc), "bytes,", doc.count("leetcode.com") + doc.count("codechef.com") + doc.count("geeksforgeeks"), "links")
