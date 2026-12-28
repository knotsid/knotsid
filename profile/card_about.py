"""card_about.py — 02 · ABOUT: the terminal session as a standalone SVG card.
Mirrors the preview's HTML terminal (traffic lights + coloured shell output).
"""
from engine import *

# each line = list of (text, colour-key) segments; [] = blank spacer
LINES = [
    [("$ ", "SAGE"), ("whoami", "TANG")],
    [("   Siddhartha Kumar — data engineer & automation specialist", "TEXT")],
    [],
    [("$ ", "SAGE"), ("cat mission.txt", "TANG")],
    [("   I build the parts of data work nobody wants to do by hand:", "TEXT")],
    [("   pipelines that move data, dashboards that answer questions,", "TEXT")],
    [("   and scripts that ", "TEXT"), ("delete repetitive hours", "BUTTER"), (".", "TEXT")],
    [],
    [("$ ", "SAGE"), ("focus --list", "TANG")],
    [("   ", "TEXT"), ("Power BI", "BUTTER"), (" · SQL · ETL · Databricks · Python · Automation", "TEXT")],
    [],
    [("$ ", "SAGE"), ("motto", "TANG")],
    [("   # if it runs more than twice, it should run itself", "DIM")],
]


def build(st):
    W, H = 1280, 470
    C = {"SAGE": SAGE, "TANG": TANG, "TEXT": TEXT, "BUTTER": BUTTER, "DIM": DIM, "MUTE": MUTE}
    body = (f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="18" fill="{BG}" stroke="{LINE}"/>'
            f'<circle cx="32" cy="32" r="6.5" fill="#ff5f57"/><circle cx="54" cy="32" r="6.5" fill="#ffbd2e"/>'
            f'<circle cx="76" cy="32" r="6.5" fill="#28c940"/>'
            f'<text x="102" y="37" class="m" font-size="12.5" fill="{MUTE}">knotsid@kanpur: ~/about</text>'
            f'<line x1="20" y1="56" x2="{W - 20}" y2="56" stroke="{LINE}"/>')
    y = 96
    last_y, last_w = y, 0
    for ln in LINES:
        if not ln:
            y += 16
            continue
        tsp = "".join(f'<tspan fill="{C[col]}">{esc(txt)}</tspan>' for txt, col in ln)
        body += f'<text x="34" y="{y}" class="m fade" font-size="16" style="animation-delay:{(y - 96) / 900:.2f}s">{tsp}</text>'
        plain = "".join(t for t, _ in ln)
        last_y, last_w = y, tw("mo", plain, 16)
        y += 27
    # blinking caret after the last line
    body += f'<rect x="{34 + last_w + 6:.0f}" y="{last_y - 14:.0f}" width="9" height="18" fill="{SAGE}" class="blink"/>'
    return {"w": W, "h": H, "body": body, "css": ""}


if __name__ == "__main__":
    st = load_data(); r = build(st)
    doc = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {r["w"]} {r["h"]}" width="{r["w"]}" height="{r["h"]}" fill="none">'
           f'<style>{BASE_CSS}{r["css"]}{REDUCED}</style>{r["body"]}</svg>')
    open("test_about.svg", "w", encoding="utf-8").write(doc)
    print("OK", r["w"], "x", r["h"], "| body", len(r["body"]))
