"""Run with the sibling checkout, Pillow, NumPy, SciPy and Segoe UI Semibold.

Writes the English charts and Hebrew copies (*.he.webp) for the Hebrew page.
"""
from pathlib import Path
from runpy import run_path

from PIL import Image, ImageDraw, ImageFont

from hebrew import visual

ROOT = Path(__file__).resolve().parents[1]
source = ROOT.parent / "acceptance-sampling-classic/src/acceptance_sampling/oc_curve.py"
oc_curve = run_path(str(source))["oc_curve"]
OUT = ROOT / "public/acceptance-sampling-classic"
MINT, ORANGE, WHITE = "#5cc8a8", "#e07a4f", "#e7efef"


def risks(n, ac):
    # One percentage point per step, including zero.
    _, acceptance = oc_curve(n, ac, max_defective_rate=0.06, points=7)
    return 1 - acceptance[1], acceptance[6]


def chart(name, title, rows, maximum, legend=("Reject a 1% defective lot",
                                           "Accept a 6% defective lot"), he=False):
    image = Image.new("RGB", (2000, 1000), "#171b1f")
    draw = ImageDraw.Draw(image)

    def label(x, y, text, size, color=WHITE, anchor="lm"):
        font = ImageFont.truetype("seguisb.ttf", size * 2)
        draw.text((2*x, 2*y), text, color, font, anchor=anchor)

    if he:
        # Right to left: title and legend start at the right edge.
        label(958, 46, visual(title), 35, anchor="rm")
        for x, color, text in [(958, MINT, legend[0]), (497, ORANGE, legend[1])]:
            draw.rectangle((2*x-34, 191, 2*x, 225), color)
            label(x-28, 103, visual(text), 28, color, "rm")
    else:
        label(42, 46, title, 35)
        for x, color, text in [(42, MINT, legend[0]), (503, ORANGE, legend[1])]:
            draw.rectangle((2*x, 191, 2*x+34, 225), color)
            label(x+28, 103, text, 28, color)
    for i in range(5):
        x = 180 + i*163
        draw.line((2*x, 308, 2*x, 876), "#394349", 3)
        label(x, 465, f"{maximum*i/4:g}%", 24, "#b0bbc4", "mm")
    for i, (key, n, ac) in enumerate(rows):
        y = 200 + i*96
        label(42, y, key, 29)
        for offset, risk, color in zip((-19, 19), risks(n, ac), (MINT, ORANGE)):
            end = round(180 + 652*risk*100/maximum)
            center = y + offset
            draw.rectangle((360, 2*center-23, 2*end, 2*center+23), color)
            label(end+12, center, f"{risk:.2%}", 26, color)
    image.resize((1000, 500), Image.Resampling.LANCZOS).save(
        OUT / f"{name}{'.he' if he else ''}.webp", quality=94, method=6)


if __name__ == "__main__":
    chart("cutoff", "Inspect 86 items. How many can be defective?",
          [(f"Ac = {ac}", 86, ac) for ac in (1, 2, 3)], 28)
    chart("sample-size", "Allow up to 2 defective items. How many to inspect?",
          [(f"n = {n}", n, 2) for n in (81, 86, 89)], 28)
    he_legend = ("דחייה של אצווה עם 1% פגומים", "קבלה של אצווה עם 6% פגומים")
    chart("cutoff", "בודקים 86 פריטים. כמה מהם מותר שיהיו פגומים?",
          [(f"Ac = {ac}", 86, ac) for ac in (1, 2, 3)], 28, he_legend, he=True)
    chart("sample-size", "מתירים עד 2 פגומים. כמה פריטים לבדוק?",
          [(f"n = {n}", n, 2) for n in (81, 86, 89)], 28, he_legend, he=True)
