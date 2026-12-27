"""Render with Pillow and Windows fonts. Pass --he for the mirrored Hebrew copy."""
import sys
from math import cos, pi, sin
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from hebrew import visual

HE = "--he" in sys.argv

S = 3
im = Image.new("RGB", (1600*S, 900*S), "#ffac8c")
d = ImageDraw.Draw(im)


def pt(*values):
    if HE:  # mirror left and right for the right-to-left copy
        values = [1600-v if i % 2 == 0 else v for i, v in enumerate(values)]
        if len(values) == 4:
            values = [min(values[0], values[2]), values[1], max(values[0], values[2]), values[3]]
    return tuple(round(v*S) for v in values)


def box(x, y, w, h, r, color):
    d.rounded_rectangle(pt(x, y, x+w, y+h), r*S, color)


def line(points, color, width=3):
    d.line([pt(*p) for p in points], color, width*S, joint="curve")


def label(x, y, text, size, color, face="seguisb", anchor="mm"):
    if HE:
        text = visual(TEXT.get(text, text))
        face = {"georgia": "davidbd", "georgiai": "davidbd"}.get(face, face)
        anchor = {"l": "r", "r": "l"}.get(anchor[0], anchor[0]) + anchor[1]
    font = ImageFont.truetype(face+".ttf", size*S)
    d.text(pt(x, y), text, color, font, anchor=anchor)


TEXT = {"Maya, join us!": "מאיה, מחכים לך!", "Dana": "דנה", "Noam": "נועם",
        "18 June": "18 ביוני", "Reception   18:30": "קבלת פנים   18:30",
        "Ceremony   19:30": "חופה   19:30"}

# English rendering of invite/config.json, with an illustrative SMS.
wine, cream, rose = "#642038", "#fff7df", "#cf4650"


def flower(x, y, r, color):
    for i in range(8):
        a = i*pi/4
        cx, cy = x+.63*r*cos(a), y+.63*r*sin(a)
        d.ellipse(pt(cx-.38*r, cy-.38*r, cx+.38*r, cy+.38*r), color)
    d.ellipse(pt(x-r*.27, y-r*.27, x+r*.27, y+r*.27), "#ffbd46")


for x, y, r, color in [(55, 70, 224, rose), (306, 40, 104, cream),
                        (1525, 755, 265, rose), (1380, 880, 124, cream),
                        (1460, 55, 123, "#ffaf54"), (140, 880, 157, "#ffaf54")]:
    flower(x, y, r, color)

box(153, 311, 707, 294, 55, wine)
d.polygon([pt(201, 554), pt(153, 656), pt(313, 592)], wine)
label(209, 393, "Maya, join us!", 66, cream, "georgia", "lm")
label(210, 513, "example.org/invite", 49, "#ffcb8d", "seguisb", "lm")
line([(211, 550), (646, 550)], "#ffcb8d")
box(183, 235, 144, 76, 36, cream)
label(255, 272, "SMS", 37, wine)
box(798, 88, 530, 774, 76, "#cc6b58")
box(778, 65, 530, 774, 76, wine)
box(796, 83, 494, 738, 60, cream)
box(973, 102, 140, 22, 11, wine)
flower(1043, 206, 53, rose)
label(1043, 328, "Dana", 91, wine, "georgia")
label(1043, 412, "&", 59, rose, "georgiai")
label(1043, 495, "Noam", 91, wine, "georgia")
line([(905, 584), (1181, 584)], rose)
label(1043, 637, "18 June", 44, wine)
label(1043, 702, "Reception   18:30", 34, wine)
label(1043, 754, "Ceremony   19:30", 34, wine)

out = Path(__file__).resolve().parents[1] / ("public/wedding-invite-kit/hero" + (".he" if HE else "") + ".webp")
out.parent.mkdir(parents=True, exist_ok=True)
im.resize((1600, 900), Image.Resampling.LANCZOS).save(out, quality=94)
