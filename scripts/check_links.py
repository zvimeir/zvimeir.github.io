"""Check internal links, fragments and image candidates in a static Astro build."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit, unquote

ROOT = Path("dist")
SITE = "https://zvimeir.github.io/"
class Page(HTMLParser):
    def __init__(self, file):
        super().__init__()
        self.ids = set()
        self.links = []
        self.feed(file.read_text(encoding="utf8"))

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.add(a["id"])
        for key in ("href", "src", "poster"):
            if a.get(key):
                self.links.append(a[key])
        if a.get("srcset"):
            self.links.extend(x.strip().split()[0] for x in a["srcset"].split(","))
        if a.get("property") == "og:image":
            self.links.append(a["content"])

pages = {file: Page(file) for file in ROOT.rglob("*.html")}
if not pages:
    raise SystemExit("No HTML in dist")
errors = []
for file, page in pages.items():
    base = SITE + file.relative_to(ROOT).as_posix()
    for link in page.links:
        url = urlsplit(urljoin(base, link))
        if url.hostname != urlsplit(SITE).hostname:
            continue
        target = ROOT / unquote(url.path.lstrip("/"))
        if target.is_dir():
            target /= "index.html"
        if not target.is_file() or (url.fragment and target in pages
                                    and unquote(url.fragment) not in pages[target].ids):
            errors.append(f"{file} -> {link}")
for error in errors:
    print(error)
print(f"{len(pages)} pages, {len(errors)} broken internal links")
raise SystemExit(bool(errors))
