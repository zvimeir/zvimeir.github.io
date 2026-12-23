"""Run with Python, Pillow, NumPy, SciPy and the sibling source checkout."""
from pathlib import Path
from runpy import run_path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
source = ROOT.parent / "acceptance-sampling-classic/src/acceptance_sampling/oc_curve.py"
oc_curve = run_path(str(source))["oc_curve"]
rates, probs = oc_curve(86, 2, max_defective_rate=0.10, points=501)
assert [round(100 * probs[i], 1) for i in (50, 300)] == [94.4, 11.2]

S = 3
bg, mint, muted, orange = "#171b1f", "#5cc8a8", "#9aa3ae", "#e07a4f"
im = Image.new("RGB", (1600*S, 900*S), bg)
draw = ImageDraw.Draw(im)


def scaled(coords):
    return tuple(round(v*S) for v in coords)


def line(points, color, width):
    draw.line([scaled(p) for p in points], color, width*S, joint="curve")


def label(x, y, value, size, color, anchor="mm"):
    font = ImageFont.truetype("seguisb.ttf", size*S)
    draw.text(scaled((x, y)), value, font=font, fill=color, anchor=anchor)


# Lift the lower right of the lot as one group, leaving four corners behind.
sample = [(c, r) for r in range(9) for c in range(10)
          if not (c in (0, 9) and r in (0, 8))]
assert len(sample) == 86
for r in range(14):
    for c in range(16):
        x, y = 110 + c*34, 170 + r*34
        color = "#38434b" if (c-6, r-5) in sample else "#75818c"
        draw.rounded_rectangle(scaled((x, y, x+24, y+24)), 5*S, color)

draw.rounded_rectangle(scaled((325, 351, 713, 705)), 32*S, "#1e302f", mint, 3*S)
for c, r in sample:
    x, y = 366 + c*34, 392 + r*34
    if (c, r) in ((3, 2), (7, 6)):
        draw.ellipse(scaled((x-16, y-16, x+16, y+16)), orange)
        for d in (-7, 7):
            line([(x-7, y-d), (x+7, y+d)], bg, 5)
    else:
        draw.rounded_rectangle(scaled((x-12, y-12, x+12, y+12)), 5*S, mint)

label(377, 107, "n = 86 · Ac = 2", 46, "#e7efef")
points = [(880 + p*6100, 691 - a*450) for p, a in zip(rates, probs)]
for pct in (0, 50, 100):
    y = 691 - pct*4.5
    line([(880, y), (1490, y)], "#354047", 3)
    label(860, y, f"{pct}%", 29, muted, "rm")
line([(880, 241), (880, 691), (1490, 691)], "#697681", 4)
for i in (50, 300, 500):
    x, y = points[i]
    for top in range(round(y), 691, 17):
        line([(x, top), (x, min(top+9, 691))], "#73858a", 3)
    label(x, 730, f"{i//50}%", 31, muted)
line(points, mint, 10)
for i, name, color in [(50, "AQL", mint), (300, "LQL", orange)]:
    x, y = points[i]
    draw.ellipse(scaled((x-18, y-18, x+18, y+18)), color, bg, 5*S)
    label(x+32, y-19, name, 38, color, "lm")

out = ROOT / "public/acceptance-sampling-classic/hero.webp"
im.resize((1600, 900), Image.Resampling.LANCZOS).save(out, quality=90, method=6)
print(out, Image.open(out).size, out.stat().st_size)
