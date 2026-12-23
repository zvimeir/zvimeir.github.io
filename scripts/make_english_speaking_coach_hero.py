"""Render with Pillow and Windows fonts."""
from math import cos, exp, pi, sin
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

S = 3
im = Image.new("RGB", (1600*S, 900*S), "#16103f")
d = ImageDraw.Draw(im)


def pt(*values):
    return tuple(round(v*S) for v in values)


def box(x, y, w, h, r, color):
    d.rounded_rectangle(pt(x, y, x+w, y+h), r*S, color)


def line(points, color, width=3):
    d.line([pt(*p) for p in points], color, width*S, joint="curve")


def label(x, y, text, size, color, face="seguisb", anchor="mm"):
    font = ImageFont.truetype(face+".ttf", size*S)
    d.text(pt(x, y), text, color, font, anchor=anchor)


# Minimal pair from coach/learning.py. The waveform is illustrative.
aqua, pink = "#48f4ff", "#ff84d7"
for y in range(900):
    t = sin(pi*y/900)**2
    line([(0, y), (1600, y)], (22+round(30*t), 16+round(12*t), 63+round(53*t)), 1)

for i in range(101):
    x = 50 + 15*i
    u = abs(x-800)
    envelope = sum(h*exp(-((u-pos)/w)**2) for pos, h, w in
                   [(550, 68, 68), (368, 145, 85 if x < 800 else 130), (145, 45, 34)])
    h = 5 + envelope*(.75 + .19*sin(i*2.1) + .11*cos(i*.7))
    box(x-5, 475-h, 10, h*2, 5, aqua if x < 800 else pink)

for x, vowel, sound, color in [(425, "i", "/\u026a/", aqua), (1175, "ee", "/i/", pink)]:
    font = ImageFont.truetype("segoeuib.ttf", 172*S)
    parts = ["sh", vowel, "p"]
    widths = [font.getlength(p)/S for p in parts]
    left = x - sum(widths)/2
    for part, width in zip(parts, widths):
        label(left, 269, part, 172, color if part == vowel else "white", "segoeuib", "ls")
        left += width
    box(x-96, 666, 192, 103, 51, color)
    label(x, 714, sound, 65, "#191344", "segoeuib")
line([(800, 145), (800, 756)], "#7368a9", 2)

out = Path(__file__).resolve().parents[1] / "public/english-speaking-coach/hero.webp"
out.parent.mkdir(parents=True, exist_ok=True)
im.resize((1600, 900), Image.Resampling.LANCZOS).save(out, quality=94)
