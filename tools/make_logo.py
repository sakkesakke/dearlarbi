"""Generate the Dear Larbi logo set as clean SVG (text converted to paths)."""
import math
import sys
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

FONTS = Path(sys.argv[1])
OUT = Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)

BLUE = "#3f6fc4"
BLUE_DEEP = "#22407a"
YELLOW = "#f2c230"
INK = "#18233a"
WHITE = "#ffffff"


def heart_path(cx, cy, s):
    """Rounded heart centred on (cx, cy), width ~ 2s."""
    return (
        f"M{cx:.2f} {cy + s*0.95:.2f}"
        f"C{cx - s*0.2:.2f} {cy + s*0.78:.2f} {cx - s*1.05:.2f} {cy + s*0.2:.2f} {cx - s*1.0:.2f} {cy - s*0.3:.2f}"
        f"C{cx - s*0.96:.2f} {cy - s*0.82:.2f} {cx - s*0.32:.2f} {cy - s*0.98:.2f} {cx:.2f} {cy - s*0.48:.2f}"
        f"C{cx + s*0.32:.2f} {cy - s*0.98:.2f} {cx + s*0.96:.2f} {cy - s*0.82:.2f} {cx + s*1.0:.2f} {cy - s*0.3:.2f}"
        f"C{cx + s*1.05:.2f} {cy + s*0.2:.2f} {cx + s*0.2:.2f} {cy + s*0.78:.2f} {cx:.2f} {cy + s*0.95:.2f}Z"
    )


def flower(cx, cy, R, petal=BLUE, ring=WHITE, center=YELLOW, mono=None, small=False):
    """Five-petal forget-me-not. R = outer radius."""
    pr = R * 0.36          # petal radius
    dist = R - pr          # petal centre distance
    parts = []
    fill = mono or petal
    for i in range(5):
        a = math.radians(-90 + i * 72)
        px, py = cx + dist * math.cos(a), cy + dist * math.sin(a)
        parts.append(f'<circle cx="{px:.2f}" cy="{py:.2f}" r="{pr:.2f}" fill="{fill}"/>')
    # fill the gap between petals so the flower reads as one shape
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="{dist*0.95:.2f}" fill="{fill}"/>')
    if mono:
        # knock-out heart for single-colour use
        parts.append(f'<path d="{heart_path(cx, cy + R*0.02, R*0.24)}" fill="{ring}"/>')
    elif small:
        parts.append(f'<circle cx="{cx}" cy="{cy}" r="{R*0.30:.2f}" fill="{ring}"/>')
        parts.append(f'<circle cx="{cx}" cy="{cy}" r="{R*0.19:.2f}" fill="{center}"/>')
    else:
        parts.append(f'<circle cx="{cx}" cy="{cy}" r="{R*0.33:.2f}" fill="{ring}"/>')
        parts.append(f'<path d="{heart_path(cx, cy + R*0.02, R*0.2)}" fill="{center}"/>')
    return "".join(parts)


def text_path(font_file, text, size, x, y, tracking=0.0):
    """Return (svg path d, advance width) for text set at baseline y."""
    f = TTFont(font_file)
    gs = f.getGlyphSet()
    cmap = f.getBestCmap()
    upm = f["head"].unitsPerEm
    scale = size / upm
    hmtx = f["hmtx"]
    kern = {}
    d_all = []
    pen_x = x
    prev = None
    for ch in text:
        gname = cmap[ord(ch)]
        if prev and (prev, gname) in kern:
            pen_x += kern[(prev, gname)] * scale
        pen = SVGPathPen(gs)
        tp = TransformPen(pen, (scale, 0, 0, -scale, pen_x, y))
        gs[gname].draw(tp)
        d_all.append(pen.getCommands())
        pen_x += hmtx[gname][0] * scale + tracking * size
        prev = gname
    return " ".join(d_all), pen_x - x


def svg(w, h, body, title):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" '
        f'width="{w:.0f}" height="{h:.0f}" role="img" aria-labelledby="t">'
        f'<title id="t">{title}</title>{body}</svg>\n'
    )


ITAL = FONTS / "fraunces-latin-400-italic.woff"
BOLD = FONTS / "fraunces-latin-600-normal.woff"

# --- mark only -------------------------------------------------------
(OUT / "mark.svg").write_text(svg(512, 512, flower(256, 256, 240), "Dear Larbi"))
(OUT / "mark-mono.svg").write_text(svg(512, 512, flower(256, 256, 240, mono=INK), "Dear Larbi"))
(OUT / "mark-white.svg").write_text(svg(512, 512, flower(256, 256, 240, mono=WHITE, ring=BLUE_DEEP), "Dear Larbi"))

# favicon: simplified centre (dot) so it stays crisp at 16px
(OUT / "favicon.svg").write_text(svg(64, 64, flower(32, 32, 31, small=True), "Dear Larbi"))

# app icon: flower on soft blue tile
tile = f'<rect width="1024" height="1024" rx="224" fill="#eef3fc"/>' + flower(512, 512, 360)
(OUT / "app-icon.svg").write_text(svg(1024, 1024, tile, "Dear Larbi"))


# --- horizontal lockup -------------------------------------------------
def lockup(color_text=INK, color_dear=BLUE, mono=None, ring=WHITE, petal=BLUE):
    size = 96
    base = 104
    mark = flower(64, 64, 60, petal=petal, mono=mono, ring=ring)
    d1, w1 = text_path(ITAL, "Dear", size, 150, base)
    gap = size * 0.24
    d2, w2 = text_path(BOLD, "Larbi", size, 150 + w1 + gap, base, tracking=-0.01)
    width = 150 + w1 + gap + w2 + 8
    body = (mark + f'<path d="{d1}" fill="{mono or color_dear}"/>'
            f'<path d="{d2}" fill="{mono or color_text}"/>')
    return svg(width, 132, body, "Dear Larbi")


(OUT / "logo.svg").write_text(lockup())
(OUT / "logo-white.svg").write_text(lockup(color_text=WHITE, color_dear="#bcd0f5", petal="#8fb0ef"))
(OUT / "logo-mono.svg").write_text(lockup(mono=INK))

# --- stacked lockup ----------------------------------------------------
size = 110
d1, w1 = text_path(ITAL, "Dear", size, 0, 0)
d2, w2 = text_path(BOLD, "Larbi", size, 0, 0)
gap = size * 0.24
total = w1 + gap + w2
W = max(total, 300) + 40
x0 = (W - total) / 2
d1, _ = text_path(ITAL, "Dear", size, x0, 420)
d2, _ = text_path(BOLD, "Larbi", size, x0 + w1 + gap, 420)
body = flower(W / 2, 150, 130) + f'<path d="{d1}" fill="{BLUE}"/><path d="{d2}" fill="{INK}"/>'
(OUT / "logo-stacked.svg").write_text(svg(W, 470, body, "Dear Larbi"))

print("ok", sorted(p.name for p in OUT.iterdir()))
