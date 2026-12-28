"""card_streak.py — 05 · STREAK: 1280×250, three columns (Total Contributions,
Current Streak with flame + arc ring, Longest Streak). Ported from
ref/render.py streak_card [588-616]. Uses the precomputed streak fields in
st.json (current_streak/longest_streak + cur_start/cur_end/long_start/long_end).
Note: the ref relied on fill="none" on the root <svg>; the two ring circles
carry it explicitly here so the body is wrapper-independent.
"""
from engine import *


def build(st):
    W, H = 1280, 250
    days = st["days"][-365:]
    cur, longest = st["current_streak"], st["longest_streak"]
    cs, ce = st["cur_start"], st["cur_end"]
    ls, le = st["long_start"], st["long_end"]
    body = card(W, H)
    cols = [(f"{'≈' if st.get('approx') else ''}{st['total']:,}", "Total Contributions", "last 12 months"),
            (f"{cur}", "Current Streak", f"{fmt(cs)} – {fmt(ce)}" if cur else "start one today"),
            (f"{longest}", "Longest Streak", f"all-time · {fmt(ls)} – {fmt(le)}")]
    for k, (v, lab, sub) in enumerate(cols):
        cx = 213 + k * 427
        if k == 1:
            C = 2 * math.pi * 60
            body += (f'<circle cx="{cx}" cy="114" r="60" fill="none" stroke="{BG2}" stroke-width="7"/>'
                     f'<circle cx="{cx}" cy="114" r="60" fill="none" stroke="{TANG}" stroke-width="7" stroke-linecap="round" stroke-dasharray="{C * max(.03, min(1, cur / max(longest, 1))):.1f} {C:.1f}" '
                     f'transform="rotate(-90 {cx} 114)" class="arc" style="--c:{C:.1f}px"/>'
                     f'<g class="flame"><path d="M{cx} 30c10 12 18 20 18 32a18 18 0 0 1 -36 0c0 -8 5 -12 8 -18c2 6 5 8 8 8c0 -8 0 -14 2 -22z" fill="{TANG}" stroke="{BG}" stroke-width="5"/>'
                     f'<path d="M{cx} 50c4 6 8 9 8 14a8 8 0 0 1 -16 0c0 -5 4 -8 8 -14z" fill="{BUTTER}"/></g>'
                     f'<text x="{cx}" y="132" text-anchor="middle" class="b pop" font-weight="800" font-size="46" fill="{TEXT}" style="animation-delay:.8s">{esc(v)}</text>'
                     f'<text x="{cx}" y="208" text-anchor="middle" class="b" font-weight="700" font-size="18" fill="{TANG}">{esc(lab)}</text>'
                     f'<text x="{cx}" y="230" text-anchor="middle" class="m" font-size="12" fill="{DIM}">{esc(sub)}</text>')
        else:
            body += (f'<g class="rise" style="animation-delay:{.2 + k * .1:.2f}s"><text x="{cx}" y="118" text-anchor="middle" class="b" font-weight="800" font-size="50" letter-spacing="-1.5" fill="{TEXT}">{esc(v)}</text>'
                     f'<text x="{cx}" y="156" text-anchor="middle" class="b" font-weight="700" font-size="18" fill="{TEXT}">{esc(lab)}</text>'
                     f'<text x="{cx}" y="180" text-anchor="middle" class="m" font-size="12" fill="{DIM}">{esc(sub)}</text></g>')
        if k < 2:
            body += f'<rect x="{cx + 213}" y="50" width="1" height="150" fill="{LINE}"/>'
    css = (".arc{animation:arc 1.6s .3s cubic-bezier(.16,1,.3,1) both}@keyframes arc{from{stroke-dashoffset:var(--c)}}"
           ".flame{transform-box:fill-box;transform-origin:bottom;animation:flame 1.2s ease-in-out infinite}@keyframes flame{50%{transform:scale(1.08,.94)}}")
    return {"w": W, "h": H, "body": body, "css": css}


if __name__ == "__main__":
    st = load_data()
    r = build(st)
    doc = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {r["w"]} {r["h"]}" width="{r["w"]}" height="{r["h"]}" fill="none">'
           f'<style>{BASE_CSS}{r["css"]}{REDUCED}</style>{r["body"]}</svg>')
    open(os.path.join(ROOT, "test_streak.svg"), "w", encoding="utf-8").write(doc)
    print("OK", r["w"], "x", r["h"], "| body", len(r["body"]), "chars | css", len(r["css"]), "chars")
