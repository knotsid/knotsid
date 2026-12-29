"""card_activity.py — 07 · Contribution Activity as a 3D extruded ribbon.
Faithful port of ref/render.py activity() (lines 700-741).
"""
from engine import *


def build(st):
    W, H = 1280, 400
    DAYS = 30
    days = st["days"][-DAYS:]
    vals = [c for _, c in days]
    mx = max(vals) or 1
    x0, x1, y1, ht = 90, W - 110, H - 70, 210
    dx, dy = 20, -14
    pts = [(x0 + (x1 - x0) * i / (len(vals) - 1), y1 - ht * v / mx) for i, v in enumerate(vals)]
    body = card(W, H, "Contribution Activity", f"LAST {DAYS} DAYS · 3D")
    # isometric floor grid
    for k in range(0, DAYS + 1, 5):
        x = x0 + (x1 - x0) * k / DAYS
        body += f'<path d="M{x:.0f} {y1}l{dx} {dy}" stroke="{LINE}"/>'
    for k in range(4):
        body += f'<path d="M{x0 + dx * k / 3:.0f} {y1 + dy * k / 3:.0f}H{x1 + dx * k / 3:.0f}" stroke="{LINE}"/>'
    for k in range(1, 5):
        y = y1 - ht * k / 4
        body += (f'<path d="M{x0 + dx} {y + dy:.0f}H{x1 + dx}" stroke="{LINE}" stroke-dasharray="3 6"/>'
                 f'<text x="{x1 + dx + 10}" y="{y + dy + 4:.0f}" class="m" font-size="11" fill="{DIM}">{round(mx * k / 4)}</text>')
    roofs = ""
    for i in range(len(pts) - 1):
        (xa, ya), (xb, yb) = pts[i], pts[i + 1]
        hgt = (vals[i] + vals[i + 1]) / 2 / mx
        col = (shade(BUTTER, .35 + .65 * hgt) if hgt < .5 else shade(TANG, .6 + .4 * hgt)) if hgt > 0 else ZERO
        roofs += f'<path d="{poly([(xa, ya), (xb, yb), (xb + dx, yb + dy), (xa + dx, ya + dy)])}" fill="{col}" stroke="{BG}" stroke-width=".6"/>'
    front = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + f"L{x1} {y1}L{x0} {y1}Z"
    side = poly([pts[-1], (pts[-1][0] + dx, pts[-1][1] + dy), (x1 + dx, y1 + dy), (x1, y1)])
    ridge = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    body += (f'<defs><linearGradient id="fr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{TANG}" stop-opacity=".55"/>'
             f'<stop offset="1" stop-color="{TANG}" stop-opacity=".05"/></linearGradient></defs>'
             f'<g class="up3">{roofs}<path d="{side}" fill="{shade(TANG, .35)}"/><path d="{front}" fill="url(#fr)"/>'
             f'<path d="{ridge}" stroke="{BUTTER}" stroke-width="2.2" stroke-linejoin="round"/></g>'
             f'<circle r="7" fill="{TEXT}" stroke="{TANG}" stroke-width="3"><animateMotion path="{ridge}" dur="8s" begin="1.6s" repeatCount="indefinite"/></circle>')
    for i in range(0, len(days), 7):
        body += f'<text x="{pts[i][0]:.0f}" y="{y1 + 26}" text-anchor="middle" class="m" font-size="11" fill="{DIM}">{dt.date.fromisoformat(days[i][0]):%d %b}</text>'
    pk = max(range(len(vals)), key=lambda i: vals[i])
    px_, py_ = pts[pk]
    body += (f'<g class="pop" style="animation-delay:1.6s"><path d="M{px_:.0f} {py_ - 8:.0f}V{py_ - 34:.0f}" stroke="{TEXT}" stroke-width="1.2"/>'
             f'<rect x="{px_ - 46:.0f}" y="{py_ - 62:.0f}" width="92" height="28" rx="8" fill="{TEXT}"/>'
             f'<text x="{px_:.0f}" y="{py_ - 43:.0f}" text-anchor="middle" class="m" font-size="12" fill="{BG}">peak · {vals[pk]}</text></g>')
    css = ".up3{transform-box:fill-box;transform-origin:bottom;animation:up3 1.6s .2s cubic-bezier(.34,1.3,.64,1) both}@keyframes up3{from{transform:scaleY(0)}}"
    return {"w": W, "h": H, "body": body, "css": css}


if __name__ == "__main__":
    st = load_data()
    r = build(st)
    doc = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {r["w"]} {r["h"]}" width="{r["w"]}" height="{r["h"]}"><style>{BASE_CSS}{r["css"]}</style>{r["body"]}</svg>'
    open("test_activity.svg", "w", encoding="utf-8").write(doc)
    print("OK", r["w"], r["h"], len(doc))
