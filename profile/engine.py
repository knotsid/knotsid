"""engine.py — shared helpers for the profile-card engine.
Ported from lohithadamisetti123's render.py: palette, card chrome, icons,
animation classes. Text metrics use Pillow + her WOFF files (exact).
Cards are emitted as INLINE SVG; fonts come from Google Fonts in the page head
(.b = Bricolage Grotesque, .m = Fragment Mono), so no font embedding here.

THEMES: apply_theme("dark"|"light") reassigns the palette globals. Card modules
do `from engine import *`, so the assembler must apply_theme() and then RE-IMPORT
each card module for it to pick up the themed colours.
"""
import json, math, os, datetime as dt
from PIL import ImageFont

ROOT = os.path.dirname(os.path.abspath(__file__))   # portable: works in kit, repo, and Actions
REF = ROOT
FONTS = os.path.join(ROOT, "fonts")

USER = "knotsid"
NAME = "Siddhartha Kumar"

# ── palette: dark is the default; light added below ──
BG, BG2, LINE = "#0F1012", "#17191C", "#26292E"
TEXT, MUTE, DIM, INK = "#F3EEE6", "#A29C94", "#5E5A55", "#16130F"
TANG, BUTTER, SAGE, BLUSH = "#FF8A3D", "#FFD45C", "#8FD694", "#FF9EB1"
HEAT = ["#1C1E22", "#2E4429", "#4C7A38", "#8FD694", "#FFD45C", "#FF8A3D"]
ZERO = "#24272B"   # flat/empty surfaces (e.g. zero-activity roofs)

# Bright accents used as CARD BACKGROUNDS (repo / coding tiles) with INK text on
# top — kept identical in BOTH themes so those coloured cards always stay legible.
ACC_BRIGHT = ["#FF8A3D", "#FFD45C", "#8FD694", "#FF9EB1"]

THEMES = {
    "dark": dict(
        BG="#0F1012", BG2="#17191C", LINE="#26292E",
        TEXT="#F3EEE6", MUTE="#A29C94", DIM="#5E5A55", INK="#16130F",
        TANG="#FF8A3D", BUTTER="#FFD45C", SAGE="#8FD694", BLUSH="#FF9EB1",
        ZERO="#24272B",
        HEAT=["#1C1E22", "#2E4429", "#4C7A38", "#8FD694", "#FFD45C", "#FF8A3D"],
    ),
    "light": dict(
        BG="#FFFFFF", BG2="#F1F4F8", LINE="#D9DFE7",
        TEXT="#161A20", MUTE="#59636E", DIM="#78838F", INK="#16130F",
        TANG="#E2571E", BUTTER="#A8760A", SAGE="#2E9E4F", BLUSH="#D6457F",
        ZERO="#E7EAEE",
        HEAT=["#EBEEF2", "#FFDCC2", "#FFB682", "#FF8A3D", "#E2571E", "#C43E08"],
    ),
}

def apply_theme(name="dark"):
    g = globals()
    for k, v in THEMES[name].items():
        g[k] = v
    return name

ICONS = json.loads(open(os.path.join(REF, "icons.json"), encoding="utf-8").read())

# ── fonts / text metrics (Pillow reads her WOFFs → exact widths) ──
FONT_FILES = {
    "b5": "bricolage-grotesque-latin-500-normal.woff",
    "b7": "bricolage-grotesque-latin-700-normal.woff",
    "b8": "bricolage-grotesque-latin-800-normal.woff",
    "mo": "fragment-mono-latin-400-normal.woff",
}
_ff = {}
def tw(key, s, size, ls=0.0):
    s = str(s); k = (key, int(round(size)))
    if k not in _ff:
        _ff[k] = ImageFont.truetype(os.path.join(FONTS, FONT_FILES[key]), int(round(size)))
    return _ff[k].getlength(s) + ls * max(0, len(s) - 1)

def wrap(text, key, size, maxw):
    lines, cur = [], ""
    for wd in str(text).split():
        t = (cur + " " + wd).strip()
        if tw(key, t, size) > maxw and cur:
            lines.append(cur); cur = wd
        else:
            cur = t
    if cur: lines.append(cur)
    return lines

# ── primitives ──
def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def _lum(hx):
    hx = hx.lstrip("#")
    r, g, b = (int(hx[i:i+2], 16) / 255 for i in (0, 2, 4))
    return .2126*r + .7152*g + .0722*b

def shade(hx, f):
    hx = hx.lstrip("#")
    c = [int(hx[i:i+2], 16) for i in (0, 2, 4)]
    c = [min(255, int(v*f)) if f <= 1 else int(v + (255-v)*(f-1)) for v in c]
    return "#" + "".join(f"{v:02X}" for v in c)

def poly(pts):
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "Z"

def card(w, h, title=None, sub=None, rx=18, fill=None):
    fill = BG if fill is None else fill   # read BG at CALL time (theme-aware)
    s = (f'<defs><linearGradient id="topglow" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".045"/>'
         f'<stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>'
         f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="{rx}" fill="{fill}" stroke="{LINE}"/>'
         f'<rect x="1" y="1" width="{w-2}" height="80" rx="{rx}" fill="url(#topglow)" opacity=".5"/>')
    if title:
        s += f'<text x="32" y="48" class="b fade" font-weight="700" font-size="21" fill="{TEXT}">{esc(title)}</text>'
    if sub:
        s += f'<text x="{w-32}" y="47" text-anchor="end" class="m fade" font-size="11.5" letter-spacing="1" fill="{DIM}">{esc(sub)}</text>'
    return s

def icon(slug, x, y, size, color=None):
    ic = ICONS.get(slug)
    if not ic:
        return f'<g transform="translate({x} {y})"><rect width="{size}" height="{size}" rx="{size*0.22:.0f}" fill="{LINE}"/></g>'
    col = color or ("#" + ic["hex"] if ic.get("hex") else TEXT)
    if _lum(col) < 0.18:
        col = TEXT
    return f'<g transform="translate({x} {y}) scale({size/24:.4f})"><path d="{ic["d"]}" fill="{col}"/></g>'

def star(cx, cy, r, fill, n=5, inner=.45):
    pts = []
    for k in range(2*n):
        a = math.pi*k/n - math.pi/2
        rr = r if k % 2 == 0 else r*inner
        pts.append(f"{cx+rr*math.cos(a):.1f} {cy+rr*math.sin(a):.1f}")
    return f'<path d="M{"L".join(pts)}Z" fill="{fill}"/>'

def iso_bar(x, y, w, d, h, col):
    a = [(x, y), (x+w, y+w*.5), (x+w, y+w*.5-h), (x, y-h)]
    b = [(x+w, y+w*.5), (x+w+d, y+w*.5-d*.5), (x+w+d, y+w*.5-d*.5-h), (x+w, y+w*.5-h)]
    t = [(x, y-h), (x+w, y+w*.5-h), (x+w+d, y+w*.5-d*.5-h), (x+d, y-d*.5-h)]
    return (f'<path d="{poly(a)}" fill="{shade(col,.62)}"/><path d="{poly(b)}" fill="{shade(col,.42)}"/>'
            f'<path d="{poly(t)}" fill="{shade(col,1.15)}"/>')

def streaks(days):
    longest = run = 0; ls = le = start = None
    for d, c in days:
        if c:
            run += 1; start = start or d
            if run > longest: longest, ls, le = run, start, d
        else:
            run, start = 0, None
    cur = 0; cs = ce = None
    for i, (d, c) in enumerate(reversed(days)):
        if c == 0 and i == 0: continue
        if c == 0: break
        cur += 1; cs = d; ce = ce or d
    return cur, cs, ce, longest, ls, le

def fmt(d):
    return dt.date.fromisoformat(d).strftime("%b %d") if d else "—"

# ── shared animation CSS (fonts remapped to Google Fonts) ──
BASE_CSS = """
.b{font-family:'Bricolage Grotesque',system-ui,sans-serif}.m{font-family:'Fragment Mono',ui-monospace,monospace}
.rise{animation:rise .9s cubic-bezier(.16,1,.3,1) both}@keyframes rise{from{opacity:0;transform:translateY(16px)}}
.fade{animation:fade 1s ease both}@keyframes fade{from{opacity:0}}
.pop{transform-box:fill-box;transform-origin:center;animation:pop .7s cubic-bezier(.34,1.56,.64,1) both}@keyframes pop{from{opacity:0;transform:scale(.3)}}
.blink{animation:blink 1.1s steps(1) infinite}@keyframes blink{50%{opacity:0}}
.breathe{animation:breathe 2.4s ease-in-out infinite}@keyframes breathe{50%{opacity:.35}}
.grow{transform-box:fill-box;transform-origin:left;animation:grow 1.3s cubic-bezier(.16,1,.3,1) both}@keyframes grow{from{transform:scaleX(0)}}
.shine{animation:shine 6s ease-in-out infinite}@keyframes shine{0%,55%{transform:translateX(-120%)}85%,100%{transform:translateX(220%)}}
"""
REDUCED = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"

def load_data():
    return json.loads(open(os.path.join(ROOT, "st.json"), encoding="utf-8").read())

ST = load_data()

def svg(w, h, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" preserveAspectRatio="xMidYMid meet" style="display:block;max-width:{w}px">{body}</svg>'
