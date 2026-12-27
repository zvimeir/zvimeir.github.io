"""Run from the repo root with Python, Pillow >=10.1 and PyYAML."""
from pathlib import Path
import re, json, yaml
from PIL import Image, ImageDraw, ImageFont, ImageOps

root = Path("public")
og = root / "og"
variants = root / "responsive"
for folder in (og, variants):
    folder.mkdir(exist_ok=True)
dark, mint = "#0f1214", "#5cc8a8"

def mark(size):
    im = Image.new("RGBA", (size, size))
    draw = ImageDraw.Draw(im)
    draw.rounded_rectangle((0, 0, size-1, size-1), size*.27, mint)
    draw.text((size/2, size*.48), "ZM", dark, ImageFont.load_default(size=int(size*.46)), anchor="mm")
    return im

icon = mark(360)
icon.save(root / "favicon.ico", sizes=[(32,32)])
icon.resize((180,180), Image.Resampling.LANCZOS).save(root / "apple-touch-icon.png")
home = Image.new("RGB", (1200,630), dark)
home.paste(icon.resize((180,180)), (225,225), icon.resize((180,180)))
ImageDraw.Draw(home).text((460,309), "Zvi Meir", "#e8eaed", ImageFont.load_default(size=134), anchor="lm")
home.save(og / "home.jpg", quality=94)

images = set()
for path in Path("src/content/projects").glob("*/*.md"):
    _, header, body = path.read_text(encoding="utf8").split("---",2)
    data = yaml.safe_load(header)
    images.update(re.findall(r'<img [^>]*src="(/[^"]+)"',body))
    for key in ("logo","heroSrc","coverSrc"):
        if data.get(key):
            images.add(data[key])
    if "cover" in data:
        images.update([data["cover"]["src"],data["hero"]["src"]])
        cover = data["cover"]["src"]
        name = path.stem
    elif "coverSrc" in data:
        cover = data["coverSrc"]
        name = path.stem + "-he"
    else:
        continue
    im = Image.open(root / cover[1:]).convert("RGB")
    ImageOps.pad(im,(1200,630),color=dark).save(og / (name+".jpg"),quality=91)

manifest = {}
for src in sorted(images):
    im = Image.open(root / src[1:])
    choices = []
    widths = (48,96,144) if "logo" in src else (192,400,800,1200)
    for width in widths:
        if width >= im.width:
            break
        out = variants / (src[1:].replace("/","-").rsplit(".",1)[0]+f"-{width}.webp")
        im.resize((width,round(im.height*width/im.width)),Image.Resampling.LANCZOS).save(out,quality=88)
        choices.append(f"/responsive/{out.name} {width}w")
    choices.append(f"{src} {im.width}w")
    manifest[src] = dict(width=im.width,height=im.height,srcset=", ".join(choices))
Path("src/images.json").write_text(json.dumps(manifest,indent=2)+"\n", encoding="utf8")
