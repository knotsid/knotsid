"""card_header.py — 01 · HEADER: big name + typed role + live meta chips.
Mirrors the preview's HTML header as a standalone SVG card.
"""
from engine import *


def build(st):
    W, H = 1280, 250
    body = card(W, H)  # themed panel, no title

    # name (KUMAR in accent)
    body += (f'<text x="56" y="120" class="b rise" font-weight="800" font-size="62" '
             f'letter-spacing="-1" fill="{TEXT}">SIDDHARTHA <tspan fill="{TANG}">KUMAR</tspan></text>')

    # role — SMIL typing reveal + blinking caret
    role = "Data Engineer  ·  Automation Specialist"
    rw = tw("mo", role, 22)
    body += (f'<defs><clipPath id="twclip"><rect x="56" y="146" width="0" height="32">'
             f'<animate attributeName="width" from="0" to="{rw + 6:.0f}" dur="1.7s" begin="0.5s" fill="freeze"/>'
             f'</rect></clipPath></defs>'
             f'<text x="58" y="170" class="m" font-size="22" fill="{TANG}" clip-path="url(#twclip)">{esc(role)}</text>'
             f'<rect x="{58 + rw + 10:.0f}" y="152" width="11" height="23" fill="{TANG}" class="blink"/>')

    # meta chips
    chips = [f"{st['repos']} public repos", f"{st['followers']} followers", f"{st['stars']} stars",
             f"{st['prs']} PRs · {st['issues']} issues", "Kanpur, India"]
    x = 56.0
    y, ch = 198, 30
    for i, c in enumerate(chips):
        cw = tw("mo", c, 12.5) + 28
        body += (f'<g class="rise" style="animation-delay:{0.35 + i * 0.07:.2f}s">'
                 f'<rect x="{x:.0f}" y="{y}" width="{cw:.0f}" height="{ch}" rx="15" fill="{BG2}" stroke="{LINE}"/>'
                 f'<text x="{x + cw / 2:.0f}" y="{y + 19.5}" text-anchor="middle" class="m" font-size="12.5" fill="{MUTE}">{esc(c)}</text></g>')
        x += cw + 10
    return {"w": W, "h": H, "body": body, "css": ""}


if __name__ == "__main__":
    st = load_data(); r = build(st)
    doc = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {r["w"]} {r["h"]}" width="{r["w"]}" height="{r["h"]}" fill="none">'
           f'<style>{BASE_CSS}{r["css"]}{REDUCED}</style>{r["body"]}</svg>')
    open("test_header.svg", "w", encoding="utf-8").write(doc)
    print("OK", r["w"], "x", r["h"], "| body", len(r["body"]))
