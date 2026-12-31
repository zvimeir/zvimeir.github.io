"""Render the text-free project cover from the repository root."""
from pathlib import Path

from PIL import Image, ImageDraw

S = 3
im = Image.new("RGB", (1600*S, 900*S), "#0f1214")
d = ImageDraw.Draw(im, "RGBA")
mint, pale, amber = "#5cc8a8", "#e8eaed", "#e0b860"


def pt(*values):
    return tuple(round(v*S) for v in values)


def box(x, y, w, h, radius, fill, edge=None, width=3):
    d.rounded_rectangle(pt(x, y, x+w, y+h), radius*S, fill, edge, width*S)


def line(points, color, width=3):
    d.line([pt(*p) for p in points], color, width*S, joint="curve")


def dot(x, y, radius, fill, edge=None, width=3):
    d.ellipse(pt(x-radius, y-radius, x+radius, y+radius), fill, edge, width*S)


# Open ledger, with a curved gutter and uneven pen strokes.
box(127, 295, 480, 335, 23, "#285b50", mint)
for side in (-1, 1):
    def page(u, v):
        return 367 + side*u, 290 + v - 25*(1-(1-u/160)**2)

    outline = [page(u, v) for v, step in [(0, 1), (300, -1)]
               for u in (range(222) if step == 1 else reversed(range(222)))]
    d.polygon([pt(*p) for p in outline], pale if side == 1 else "#cad2d7")
    for i in range(7):
        y = 47 + 36*i
        line([page(u, y) for u in range(18, 206)], "#a5b3bc", 2)
        for start, length in [(28, 96-i%3*12), (153, 39)]:
            line([page(start+j, y-10-(j*7+i*5+side*j*j)%14)
                  for j in range(0, length, 5)], "#475862", 4)
line([(367, 290), (367, 590)], "#96a7af", 4)
box(505, 266, 20, 75, 2, amber)
line([(657, 450), (781, 450)], mint, 9)
line([(744, 413), (781, 450), (744, 487)], mint, 9)

# Three aligned layers.
for y in (131, 357, 583):
    box(850, y, 584, 186, 26, "#192126", "#405159")
    if y < 583:
        line([(1142, y+186), (1142, y+226)], "#427669", 5)

# Product cards and shopping cart.
for i, color in enumerate([mint, amber, pale]):
    x = 887 + i*123
    box(x, 161, 104, 126, 13, "#29353b")
    box(x+20, 258, 64, 6, 3, "#94a4af")
    if i == 0:
        dot(x+52, 208, 25, color)
    elif i == 1:
        box(x+29, 186, 46, 46, 8, color)
    else:
        d.polygon([pt(x+52, 181), pt(x+80, 231), pt(x+24, 231)], color)
line([(1281, 184), (1301, 184), (1319, 246), (1381, 246)], mint, 8)
line([(1308, 201), (1393, 201), (1381, 230), (1315, 230)], mint, 7)
for x in (1325, 1375):
    dot(x, 266, 8, mint)

# Trend and a suggested action.
for i, h in enumerate([32, 59, 45, 76, 65, 97]):
    x = 906+i*56
    box(x, 512-h, 32, h, 5, "#37685e")
line([(922, 455), (978, 427), (1034, 441), (1090, 406),
      (1146, 418), (1202, 388)], mint, 6)
dot(1202, 388, 11, amber)
box(1260, 389, 130, 98, 18, amber)
d.polygon([pt(1281, 480), pt(1281, 509), pt(1315, 480)], amber)
line([(1297, 436), (1317, 456), (1355, 417)], "#192126", 8)

# Inventory rows.
for i in range(4):
    y = 611+i*39
    box(891, y, 502, 32, 5, "#263239")
    box(904, y+8, 16, 16, 4, [mint, pale, amber, mint][i])
    for x, w in [(940, 117+i%3*27), (1170, 44+i*7), (1310, 51-i*5)]:
        box(x, y+12, w, 8, 4, "#97a7b0")
for x in (1140, 1279):
    line([(x, 611), (x, 760)], "#101619", 5)

out = Path("public/ai360/hero.webp")
out.parent.mkdir(exist_ok=True)
im.resize((1600, 900), Image.Resampling.LANCZOS).save(out, quality=94)
