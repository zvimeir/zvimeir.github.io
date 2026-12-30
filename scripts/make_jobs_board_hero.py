"""Render with Pillow and Windows fonts. Pass --he for the mirrored Hebrew copy.

Illustration only: no real company names or job data. Hundreds of careers
pages on one side, a four-step filter in the middle, one board on a phone.
"""
import random
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from hebrew import visual

HE = "--he" in sys.argv
S = 3
W, H = 1600, 900
dark, panel, edge = "#0f1214", "#171b1f", "#2f3a40"
mint, mint_bg, muted, ink = "#5cc8a8", "#143029", "#9aa3ae", "#e8eaed"
amber = "#e0b45c"

im = Image.new("RGB", (W*S, H*S), dark)
d = ImageDraw.Draw(im)

TEXT = {
    "502 companies · 6 job boards": "502 חברות · 6 לוחות דרושים",
    "Rules": "כללים", "Score": "ציון", "Review": "סקירה", "Careful read": "קריאה מעמיקה",
    "One board": "לוח אחד", "fits": "מתאימה", "borderline": "גבולית",
    "open 3 days": "פתוחה 3 ימים", "open 9 days": "פתוחה 9 ימים", "open 1 day": "פתוחה יום אחד",
}


def pt(*values):
    if HE:  # mirror left and right for the right-to-left copy
        values = [W-v if i % 2 == 0 else v for i, v in enumerate(values)]
        if len(values) == 4:
            values = [min(values[0], values[2]), values[1], max(values[0], values[2]), values[3]]
    return tuple(round(v*S) for v in values)


def box(x, y, w, h, r, fill, outline=None, width=2):
    d.rounded_rectangle(pt(x, y, x+w, y+h), r*S, fill, outline, width*S if outline else 0)


def label(x, y, text, size, color, face="seguisb", anchor="mm"):
    if HE:
        text = visual(TEXT.get(text, text))
        face = {"seguisb": "arialbd", "segoeui": "arial"}.get(face, face)
        anchor = {"l": "r", "r": "l"}.get(anchor[0], anchor[0]) + anchor[1]
    d.text(pt(x, y), text, color, ImageFont.truetype(face+".ttf", size*S), anchor=anchor)


# Left: a wall of careers pages, a few of them holding an opening that fits.
random.seed(7)
cols, rows, cw, ch, gap = 11, 10, 40, 52, 10
x0, y0 = 70, 210
fits = {(2, 1), (7, 3), (4, 6), (9, 8), (1, 8)}
for r in range(rows):
    for c in range(cols):
        x, y = x0 + c*(cw+gap), y0 + r*(ch+gap)
        hit = (c, r) in fits
        box(x, y, cw, ch, 5, mint_bg if hit else panel, mint if hit else edge, 2)
        box(x+5, y+6, cw-10, 6, 3, mint if hit else "#3a454c")
        for k in range(3):
            lw = random.choice((18, 22, 26, 30))
            box(x+5, y+19+k*9, lw, 4, 2, "#9fd9c6" if hit else "#283238")
label(x0 + (cols*(cw+gap)-gap)/2, 160, "502 companies · 6 job boards", 34, ink)

# Middle: four filter steps, each narrower than the last.
fx, fy = 690, 250
steps = ["Rules", "Score", "Review", "Careful read"]
for i, name in enumerate(steps):
    inset = i*18
    box(fx+inset, fy+i*112, 300-2*inset, 84, 14, mint_bg if i == 3 else panel, mint if i == 3 else edge, 2)
    label(fx+150, fy+i*112+42, name, 28 if i < 3 else 25, ink)
    if i < 3:
        d.polygon([pt(fx+150-12, fy+i*112+90), pt(fx+150+12, fy+i*112+90), pt(fx+150, fy+i*112+104)], mint)
# Arrows in and out.
d.line([pt(640, 520), pt(676, 520)], mint, 4*S)
d.polygon([pt(676, 508), pt(676, 532), pt(690, 520)], mint)
d.line([pt(1006, 520), pt(1080, 520)], mint, 4*S)
d.polygon([pt(1080, 506), pt(1080, 534), pt(1096, 520)], mint)

# Right: the board on a phone, with blank cards (no names on purpose).
px, py, pw, ph = 1130, 120, 400, 700
box(px, py, pw, ph, 46, "#0b0d0f", edge, 3)
box(px+16, py+16, pw-32, ph-32, 34, panel)
label(px+pw/2, py+76, "One board", 34, ink)
cards = [("fits", "open 3 days", mint), ("fits", "open 1 day", mint), ("borderline", "open 9 days", amber)]
for i, (tag, age, color) in enumerate(cards):
    cy = py+130 + i*178
    box(px+40, cy, pw-80, 152, 18, "#1d2328", edge, 2)
    box(px+64, cy+26, 170, 16, 8, "#55626b")
    box(px+64, cy+56, 230, 12, 6, "#3a454c")
    box(px+64, cy+78, 150, 12, 6, "#3a454c")
    box(px+64, cy+106, 130, 30, 15, "#143029" if color == mint else "#33291a")
    label(px+129, cy+121, tag, 19, color)
    label(px+pw-64, cy+121, age, 19, muted, "segoeui", "rm")

out = Path(__file__).resolve().parents[1] / ("public/jobs-board/hero" + (".he" if HE else "") + ".webp")
out.parent.mkdir(parents=True, exist_ok=True)
im.resize((W, H), Image.Resampling.LANCZOS).save(out, quality=92)
print(out)
