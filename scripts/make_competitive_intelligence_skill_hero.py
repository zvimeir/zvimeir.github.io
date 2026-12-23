"""Render with Pillow and Windows fonts."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

S = 3
im = Image.new("RGB", (1600*S, 900*S), "#e1efff")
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


# Match the fictional Capabilities and Sources sheets in the story.
ink, blue = "#122956", "#2549d9"
for x in range(0, 1600, 40):
    for y in range(10, 900, 40):
        box(x, y, 4, 4, 2, "#b4c9e7")

box(105, 194, 860, 550, 34, "#b6caef")
box(90, 175, 860, 550, 34, ink)
box(90, 271, 860, 454, 34, "white")
box(90, 259, 860, 52, 0, "white")
for x, name in zip([237, 513, 790], ["Product", "SAML SSO", "Audit log"]):
    label(x, 217, name, 36, "white")
rows = [("Yes", "90 days", "#06745b"), ("Partial", "30 days", "#934900"),
        ("Unknown", "Unknown", "#556381"), ("No", "14 days", "#b42853")]
for i, (status, days, color) in enumerate(rows):
    y = 318 + 115*i
    if i:
        line([(120, y-57), (920, y-57)], "#dbe4f5", 2)
    label(237, y, f"P0{i+1}", 44, ink)
    label(513, y, status, 41, color)
    if not i:
        box(666, 274, 248, 90, 18, blue)
    label(790, y, days, 41, ink if i else "white")

# Trace P01's retention value to its source record.
line([(912, 319), (1065, 319)], blue, 8)
box(985, 307, 24, 24, 12, blue)
box(1060, 247, 425, 360, 25, "#9eb7ee")
box(1044, 229, 425, 360, 25, "#89a5eb")
box(1028, 211, 425, 360, 25, blue)
box(1065, 249, 216, 59, 12, "#ffdf66")
label(1173, 277, "Source  S01", 33, ink)
label(1065, 365, "Amber", 63, "white", "segoeuib", "lm")
label(1065, 433, "demo guide", 48, "white", "seguisb", "lm")
line([(1067, 490), (1409, 490)], "#94b4ff", 5)
line([(1067, 517), (1300, 517)], "#94b4ff", 5)

out = Path(__file__).resolve().parents[1] / "public/competitive-intelligence-skill/hero.webp"
out.parent.mkdir(parents=True, exist_ok=True)
im.resize((1600, 900), Image.Resampling.LANCZOS).save(out, quality=94)
