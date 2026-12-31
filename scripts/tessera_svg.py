"""Illustrations for the TesseraSense page. Every figure is a generic, public
explanation (concrete, rooms, waves, synthetic curves). Nothing here shows the
real sensor, its layout, signal paths, processing or data."""
import math, random, re, hashlib
from tessera_iso import Scene, building, overlays, details

STEEL, MUTED, TEXT, TEAL, BLUE, LINE, PANEL = "#8b98a5", "#9aa3ae", "#e8eaed", "#5cc8a8", "#6fa8dc", "#2b343c", "#121a21"
CONC = "#3a434b"


class Lang:
    def __init__(self, he): self.he = he
    def __call__(self, he, en): return he if self.he else en
    @property
    def dir(self): return ' direction="rtl"' if self.he else ''


def svg(L, vb, body, title, desc, cls="", extra_defs="", origin=(0, 0)):
    w, h = vb
    k = hashlib.md5((title + cls).encode()).hexdigest()[:6]
    tid = "t" + k
    out = (f'<svg class="{cls}" viewBox="{origin[0]} {origin[1]} {w} {h}" role="img" aria-labelledby="{tid}" xmlns="http://www.w3.org/2000/svg" '
            f'font-family="inherit"><title id="{tid}">{title}</title><desc>{desc}</desc>'
            f'<defs><pattern id="hatch" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
            f'<rect width="7" height="7" fill="#2a3239"/><line x1="0" y1="0" x2="0" y2="7" stroke="#3c464f" stroke-width="2.2"/></pattern>'
            f'<pattern id="hatchB" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(-45)">'
            f'<line x1="0" y1="0" x2="0" y2="6" stroke="{BLUE}" stroke-opacity=".55" stroke-width="1.6"/></pattern>'
            f'<marker id="ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{STEEL}"/></marker>'
            f'<marker id="arT" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{TEAL}"/></marker>'
            f'{extra_defs}</defs>{body}</svg>')
    return re.sub(r'(url\(#|id=")(hatchB|hatch|arT|ar)([")])', lambda m: m.group(1) + m.group(2) + "-" + k + m.group(3), out)


def t(L, x, y, s, size=15, fill=TEXT, anchor="middle", weight=500, extra=""):
    """anchor is visual: 'start' = text runs to the right of x, 'end' = to the left."""
    if L.he and anchor in ("start", "end"):
        anchor = "end" if anchor == "start" else "start"
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}"{L.dir}{extra}>{s}</text>'


def tag(L, x, y, s, fill=MUTED):
    """small caption inside a figure, e.g. 'illustration'"""
    return t(L, x, y, s, 12.5, fill, "middle", 500, ' letter-spacing=".02em"')


# ---------------------------------------------------------------- hero
def hero(L):
    s = Scene(27, 560, 272)
    building(s)
    void_pt, area_pt = overlays(s, None)
    details(s)
    vx, vy = void_pt
    ax, ay = area_pt
    lab = []
    # leader to the void
    lx, ly = vx + 250, vy - 150
    lab.append(f'<polyline points="{vx:.0f},{vy:.0f} {vx+60:.0f},{ly:.0f} {lx:.0f},{ly:.0f}" fill="none" stroke="#8ae6cd" stroke-width="1.2"/>')
    lab.append(f'<circle cx="{vx:.0f}" cy="{vy:.0f}" r="4" fill="#8ae6cd"/>')
    lab.append(t(L, lx + 10, ly - 10, L("חלל מוסתר", "Hidden void"), 25, TEXT, "start", 600))
    lab.append(t(L, lx + 10, ly + 20, L("האם יש בו מישהו?", "Is anyone inside?"), 19, "#a9e9d6", "start", 500))
    # area label
    lab.append(t(L, ax - 30, ay - 26, L("אזור מועמד לחיפוש", "Candidate search area"), 21, "#9cc6ec", "end", 600))
    body = s.svg() + '<rect x="150" width="980" height="640" filter="url(#tsGrain)" opacity=".14"/>' + "".join(lab)
    # badge
    badge = (f'<g class="ts-badge" transform="translate(696 18)"><rect width="430" height="42" rx="21" fill="#0c1218" fill-opacity=".85" stroke="#3b4a55"/>'
             + t(L, 215, 27, L("המחשת חזון · לא תוצאה של מערכת קיימת", "Vision illustration · not a result of an existing system"), 16.5, "#c3ccd4", "middle", 500) + '</g>')
    defs = ('<radialGradient id="tsSky" cx="45%" cy="40%" r="75%"><stop offset="0" stop-color="#16242f"/><stop offset="1" stop-color="#0c1116" stop-opacity="0"/></radialGradient>'
            '<radialGradient id="tsGround" gradientUnits="userSpaceOnUse" cx="640" cy="440" r="470"><stop offset="0" stop-color="#18222a"/><stop offset=".65" stop-color="#121a20" stop-opacity=".8"/><stop offset="1" stop-color="#0e1317" stop-opacity="0"/></radialGradient>'
            '<linearGradient id="tsSlope" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff" stop-opacity="0.06"/><stop offset="1" stop-color="#000" stop-opacity="0.35"/></linearGradient>'
            '<radialGradient id="tsWarm"><stop offset="0" stop-color="#e8a55a" stop-opacity="0.22"/><stop offset="1" stop-color="#e8a55a" stop-opacity="0"/></radialGradient>'
            '<filter id="tsBlur" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="10"/></filter>' + _iso_defs())
    title = L("המחשת חזון: חתך של מבנה שקרס", "Vision illustration: cut-away of a collapsed building")
    desc = L("חתך איזומטרי של בניין שחלקו קרס. בין לוחות הבטון שנפלו מסומן חלל מוסתר, וסביב ההריסות אזור מועמד לחיפוש. זו המחשה של סוג המידע שהמוצר העתידי נועד לתת, לא תוצאה של מערכת קיימת.",
             "Isometric cut-away of a partly collapsed building. A hidden void between fallen concrete slabs is marked, and a candidate search area surrounds the rubble. It illustrates the kind of information the future product is meant to give; it is not a result of an existing system.")
    return svg(L, (980, 640), f'<rect width="1360" height="640" fill="url(#tsSky)"/>{body}{badge}', title, desc, "ts-scene", defs, (150, 0))


def cover_svg():
    """Label-free scene for the cover / og image."""
    s = Scene(27, 560, 272)
    building(s); overlays(s, None); details(s)
    L = Lang(False)
    defs = hero(L).split("<defs>")[1].split("</defs>")[0]
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="160 0 1040 640" width="1600" height="985"><defs>{defs}</defs>'
            f'<rect x="0" width="1360" height="640" fill="#0f1214"/><rect width="1360" height="640" fill="url(#tsSky)"/>{s.svg()}</svg>')


# ---------------------------------------------------------------- 01 need: three question figures
def q_wall(L):
    b = [f'<rect width="360" height="220" fill="{PANEL}"/>',
         f'<rect x="0" y="176" width="360" height="44" fill="#161f26"/>',
         f'<rect x="150" y="30" width="34" height="146" fill="url(#hatch)" stroke="#4a555e"/>',
         f'<rect x="184" y="30" width="160" height="146" fill="#0a0f13"/>',
         f'<rect x="184" y="30" width="160" height="146" fill="none" stroke="#2b343c"/>',
         t(L, 264, 120, "?", 64, TEAL, "middle", 600, ' opacity=".9"'),
         f'<path d="M40 150 l40 0" stroke="{STEEL}" stroke-width="2" marker-end="url(#ar)"/>',
         f'<path d="M40 112 l40 0" stroke="{STEEL}" stroke-width="2" stroke-opacity=".5" marker-end="url(#ar)"/>',
         tag(L, 80, 200, L("כאן אנחנו", "We are here")), tag(L, 264, 200, L("המחשה: חדר בלי קשר עין", "Illustration: a room with no line of sight"))]
    if L.he:  # mirror geometry so "we" stand on the reading start side
        b = [f'<g transform="translate(360 0) scale(-1 1)">' + "".join(b[:5]) + "".join(b[6:8]) + "</g>",
             t(L, 96, 120, "?", 64, TEAL, "middle", 600, ' opacity=".9"'),
             tag(L, 280, 200, "כאן אנחנו"), tag(L, 96, 200, "המחשה: חדר בלי קשר עין")]
    return svg(L, (360, 220), "".join(b), L("קיר וחדר שאין אליו קשר עין", "A wall and a room with no line of sight"),
               L("מבחוץ אין קשר עין לחדר שמאחורי הקיר, ולא רואים אם יש בו מישהו.", "From outside there is no line of sight into the room behind the wall, so you can't see whether anyone is there."), "ts-fig")


def q_map(L):
    rnd = random.Random(4)
    b = [f'<rect width="360" height="220" fill="{PANEL}"/>']
    # site grid
    for i in range(0, 361, 24):
        b.append(f'<line x1="{i}" y1="0" x2="{i}" y2="220" stroke="#1c252d"/>')
    for j in range(0, 221, 24):
        b.append(f'<line x1="0" y1="{j}" x2="360" y2="{j}" stroke="#1c252d"/>')
    b.append('<polygon points="60,40 300,30 320,170 200,190 50,175" fill="url(#hatch)" stroke="#55606a"/>')
    zones = [((95, 75, 58, 38), .45), ((215, 120, 60, 34), .28), ((160, 60, 40, 26), .15)]
    for (cx, cy, rx, ry), op in zones:
        b.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{BLUE}" fill-opacity="{op}" stroke="{BLUE}" stroke-opacity=".8" stroke-dasharray="3 4"/>')
    b.append(t(L, 95, 81, L("להתחיל כאן?", "Start here?"), 14, TEXT, "middle", 600))
    b.append(tag(L, 180, 210, L("מפת אתר הרס (המחשה)", "Map of a collapse site (illustration)")))
    return svg(L, (360, 220), "".join(b), L("מפת אתר עם אזורי עדיפות", "Site map with priority areas"),
               L("מפה של אתר הרס, ועליה אזורים שבהם כדאי אולי להתחיל לחפש.", "A collapse site map with areas where searching might start."), "ts-fig")


def q_rubble(L):
    rnd = random.Random(9)
    b = [f'<rect width="360" height="220" fill="{PANEL}"/>', '<rect y="200" width="360" height="20" fill="#161f26"/>']
    slabs = [(20, 160, 330, 172, -3), (30, 118, 320, 130, 4), (40, 78, 300, 90, -5), (60, 40, 280, 52, 3)]
    for x0, y0, x1, y1, rot in slabs:
        b.append(f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="url(#hatch)" stroke="#55606a" transform="rotate({rot} 180 {y0})"/>')
    voids = [(80, 145), (210, 140), (130, 100), (250, 103), (175, 63)]
    for i, (x, y) in enumerate(voids):
        reached = i == 1
        b.append(f'<ellipse cx="{x}" cy="{y}" rx="26" ry="11" fill="#06090c" stroke="{TEAL if reached else "#34404a"}" stroke-width="{1.6 if reached else 1}"/>')
        if not reached:
            b.append(t(L, x, y + 5, "?", 14, "#7d8a96", "middle", 600))
    b.append(f'<path d="M210 0 L210 136" stroke="{TEAL}" stroke-width="2.4" stroke-dasharray="1 0"/>')
    b.append(f'<circle cx="210" cy="138" r="4" fill="{TEAL}"/>')
    b.append(tag(L, 180, 214, L("המחשה: גשוש מגיע לחלל אחד, לשאר אין גישה", "Illustration: a probe reaches one void, the rest are out of reach")))
    return svg(L, (360, 220), "".join(b), L("הריסות עם הרבה חללים", "Rubble with many voids"),
               L("חתך של הריסות עם חמישה חללים. גשוש מגיע רק לאחד מהם.", "A cross-section of rubble with five voids; a probe reaches only one."), "ts-fig")


# ---------------------------------------------------------------- 03 vision stages
def v_env(L):
    b = [f'<rect width="300" height="200" fill="{PANEL}"/>', '<rect y="170" width="300" height="30" fill="#161f26"/>',
         '<rect x="40" y="40" width="22" height="130" fill="url(#hatch)" stroke="#4a555e"/>',
         '<polygon points="62,96 250,60 252,72 62,110" fill="url(#hatch)" stroke="#4a555e"/>',
         '<rect x="130" y="140" width="50" height="30" fill="url(#hatch)" stroke="#4a555e"/>',
         f'<polygon points="62,110 252,72 252,170 62,170" fill="#06090c" opacity=".7"/>',
         f'<ellipse cx="200" cy="130" rx="34" ry="14" fill="none" stroke="{TEAL}" stroke-dasharray="4 4"/>',
         t(L, 200, 135, "?", 16, TEAL, "middle", 600)]
    return svg(L, (300, 200), "".join(b), L("סביבה פיזית", "Physical environment"), L("קיר, תקרה שקרסה וחלל מוסתר.", "A wall, a collapsed ceiling and a hidden void."), "ts-fig")


def v_sense(L):
    b = [f'<rect width="300" height="200" fill="{PANEL}"/>',
         f'<rect x="80" y="40" width="140" height="120" rx="16" fill="#18222a" stroke="{STEEL}" stroke-opacity=".6"/>',
         f'<rect x="80" y="40" width="140" height="120" rx="16" fill="url(#hatchB)" opacity=".18"/>']
    steps = [L("איסוף מידע", "Collect"), L("התמודדות עם אי־ודאות", "Handle uncertainty"), L("עיבוד לתובנה", "Turn into insight")]
    for i, s_ in enumerate(steps):
        y = 70 + i * 34
        b.append(f'<rect x="96" y="{y-16}" width="108" height="24" rx="6" fill="#0f161c" stroke="#33414b"/>')
        b.append(t(L, 150, y + 1, s_, 11.5, TEXT, "middle", 500))
    b.append(tag(L, 150, 186, L("מה המערכת עושה, לא איך היא בנויה", "What it does, not how it is built")))
    return svg(L, (300, 200), "".join(b), L("מערכת חישה, מופשטת", "Sensing system, abstract"), L("קופסה מופשטת: איסוף, התמודדות עם אי־ודאות ועיבוד לתובנה.", "An abstract box: collect, handle uncertainty, turn into insight."), "ts-fig")


def v_info(L):
    b = [f'<rect width="300" height="200" fill="{PANEL}"/>',
         f'<rect x="50" y="18" width="200" height="150" rx="14" fill="#0b1015" stroke="#3b4a55" stroke-width="2"/>',
         '<polygon points="70,40 230,36 236,140 150,150 66,144" fill="#1a232b" stroke="#47525c"/>',
         f'<ellipse cx="110" cy="80" rx="34" ry="20" fill="{BLUE}" fill-opacity=".5"/>',
         f'<ellipse cx="190" cy="112" rx="30" ry="16" fill="{BLUE}" fill-opacity=".22"/>',
         f'<ellipse cx="180" cy="62" rx="20" ry="12" fill="{BLUE}" fill-opacity=".1" stroke="{BLUE}" stroke-dasharray="3 3"/>']
    legend = [(L("עדיפות גבוהה", "High priority"), .5), (L("בינונית", "Medium"), .22), (L("לא ודאי", "Uncertain"), .1)]
    for i, (s_, op) in enumerate(legend):
        x = 40 + i * 84
        if L.he: x = 256 - i * 84
        b.append(f'<rect x="{x}" y="178" width="10" height="10" rx="2" fill="{BLUE}" fill-opacity="{op + .1}"/>')
        b.append(t(L, x + 14 if not L.he else x - 4, 187, s_, 11, MUTED, "start" if not L.he else "end", 500))
    return svg(L, (300, 200), "".join(b), L("מידע תומך החלטות", "Decision-support information"), L("תצוגה פשוטה: אזורים לפי עדיפות לחיפוש ורמת ודאות.", "A simple view: areas by search priority and certainty."), "ts-fig")


# ---------------------------------------------------------------- 05 defense: floor plan
def defense(L):
    b = [f'<rect width="560" height="360" fill="{PANEL}"/>']
    for i in range(0, 561, 28):
        b.append(f'<line x1="{i}" y1="0" x2="{i}" y2="360" stroke="#18212a"/>')
    for j in range(0, 361, 28):
        b.append(f'<line x1="0" y1="{j}" x2="560" y2="{j}" stroke="#18212a"/>')
    W = "#5b6670"
    walls = [(140, 40, 520, 52), (140, 40, 152, 320), (140, 308, 520, 320), (508, 40, 520, 320),
             (300, 52, 312, 150), (300, 196, 312, 308), (312, 170, 420, 182), (452, 170, 508, 182)]
    for x0, y0, x1, y1 in walls:
        b.append(f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="url(#hatch)" stroke="{W}"/>')
    # door gap on the outer wall
    b.append(f'<rect x="140" y="160" width="12" height="44" fill="{PANEL}"/>')
    b.append(f'<path d="M152 160 A44 44 0 0 1 196 204" fill="none" stroke="{W}" stroke-dasharray="3 3"/>')
    # unknown room
    b.append(f'<rect x="152" y="52" width="148" height="256" fill="{TEAL}" fill-opacity=".07"/>')
    b.append(t(L, 226, 190, "?", 70, TEAL, "middle", 600, ' opacity=".85"'))
    # hidden void
    b.append(f'<rect x="312" y="52" width="196" height="118" fill="url(#hatchB)"/>')
    b.append(f'<rect x="312" y="52" width="196" height="118" fill="none" stroke="{BLUE}" stroke-dasharray="5 4"/>')
    b.append(t(L, 410, 118, "?", 40, BLUE, "middle", 600))
    # team position outside: three chevrons
    for k, y in enumerate((150, 182, 214)):
        b.append(f'<path d="M{70+k%2*10} {y-8} l14 8 l-14 8" fill="none" stroke="{TEXT}" stroke-width="2.4" stroke-linejoin="round"/>')
    labels = [t(L, 80, 260, L("כוח מחוץ", "Team outside"), 14, MUTED), t(L, 80, 278, L("למבנה", "the building"), 14, MUTED),
              t(L, 226, 290, L("חדר סגור: האם יש בו מישהו?", "Closed room: anyone inside?"), 13.5, TEXT, "middle", 600),
              t(L, 410, 150, L("חלל מוסתר", "Hidden space"), 13.5, TEXT, "middle", 600),
              tag(L, 410, 250, L("המחשה רעיונית בלבד", "Concept illustration only"))]
    g = "".join(b)
    if L.he:
        g = f'<g transform="translate(560 0) scale(-1 1)">{g.replace(t(L, 226, 190, "?", 70, TEAL, "middle", 600, " opacity=\".85\""), "").replace(t(L, 410, 118, "?", 40, BLUE, "middle", 600), "")}</g>'
        labels = [t(L, 334, 190, "?", 70, TEAL, "middle", 600, ' opacity=".85"'), t(L, 150, 118, "?", 40, BLUE, "middle", 600),
                  t(L, 480, 260, "כוח מחוץ", 14, MUTED), t(L, 480, 278, "למבנה", 14, MUTED),
                  t(L, 334, 290, "חדר סגור: האם יש בו מישהו?", 13.5, TEXT, "middle", 600),
                  t(L, 150, 150, "חלל מוסתר", 13.5, TEXT, "middle", 600), tag(L, 150, 250, "המחשה רעיונית בלבד")]
    return svg(L, (560, 360), g + "".join(labels), L("מפת קומה: כוח מחוץ למבנה, חדר סגור וחלל מוסתר", "Floor plan: a team outside, a closed room and a hidden space"),
               L("מבט מלמעלה על קומה. כוח עומד מחוץ לקיר החיצוני. בחדר הסמוך יש סימן שאלה, ובהמשך חלל מוסתר.", "Top view of a floor: a team stands outside the outer wall; the next room is marked with a question mark, and beyond it a hidden space."), "ts-fig")


# ---------------------------------------------------------------- 06 challenge: waves and a synthetic signal
def wave(fn, x0, x1, y, amp, n=220):
    pts = []
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        pts.append(f"{x:.1f},{y - amp * fn(i / n):.1f}")
    return " ".join(pts)


def challenge(L):
    rnd = random.Random(2)
    b = [f'<rect width="620" height="420" fill="{PANEL}"/>']
    # scene on top half
    b.append('<rect x="260" y="24" width="26" height="170" fill="url(#hatch)" stroke="#55606a"/>')
    b.append('<rect x="420" y="120" width="70" height="74" fill="url(#hatch)" stroke="#55606a"/>')
    b.append(f'<ellipse cx="370" cy="110" rx="22" ry="40" fill="{TEAL}" fill-opacity=".12" stroke="{TEAL}" stroke-dasharray="3 3"/>')
    b.append(f'<rect x="40" y="96" width="18" height="18" rx="3" fill="{STEEL}"/>')
    for r in (40, 80, 120, 160, 200):
        b.append(f'<path d="M{49 + r * .26:.0f} {105 - r * .62:.0f} A{r} {r} 0 0 1 {49 + r * .26:.0f} {105 + r * .62:.0f}" fill="none" stroke="{STEEL}" stroke-opacity="{.55 - r / 500:.2f}"/>')
    paths = [("M58 105 L260 105", .9), ("M260 98 L120 60", .55), ("M286 105 L352 110", .5), ("M352 110 L286 140", .35),
             ("M286 150 L420 150", .45), ("M420 150 L300 180", .3)]
    for d, op in paths:
        b.append(f'<path d="{d}" stroke="{TEAL}" stroke-opacity="{op}" stroke-width="1.6" fill="none" marker-end="url(#arT)"/>')
    b.append(tag(L, 150, 214, L("מקור גל", "Wave source")))
    b.append(tag(L, 273, 214, L("קיר", "Wall")))
    b.append(tag(L, 370, 172, L("אדם?", "Person?")))
    b.append(tag(L, 455, 214, L("עצם", "Object")))
    # signal decomposition, bottom half
    rows = [(L("מה שנמדד", "What is measured"), lambda u: .9 * math.sin(u * 31) + .5 * math.sin(u * 13 + 1) + .25 * math.sin(u * 77) + .08 * math.sin(u * 6), 22, TEXT),
            (L("החזרים מהסביבה", "Reflections from surroundings"), lambda u: .9 * math.sin(u * 31) + .5 * math.sin(u * 13 + 1), 18, STEEL),
            (L("רעש", "Noise"), lambda u: math.sin(u * 77) * .6 + math.sin(u * 151) * .4, 9, "#7d8a96"),
            (L("שינוי קטן שקשור לנוכחות", "A small change linked to presence"), lambda u: math.sin(u * 6), 4, TEAL)]
    y = 262
    for name, fn, amp, col in rows:
        if L.he:
            b.append(t(L, 600, y + 5, name, 13, col, "end", 600))
            b.append(f'<polyline points="{wave(fn, 20, 420, y, amp)}" fill="none" stroke="{col}" stroke-width="1.5"/>')
        else:
            b.append(t(L, 20, y + 5, name, 13, col, "start", 600))
            b.append(f'<polyline points="{wave(fn, 200, 600, y, amp)}" fill="none" stroke="{col}" stroke-width="1.5"/>')
        y += 40
    b.append(f'<line x1="20" y1="240" x2="600" y2="240" stroke="{LINE}"/>')
    b.append(tag(L, 310, 414, L("אות סינתטי להמחשה בלבד, לא נתוני מדידה", "Synthetic signal for illustration only, not measured data")))
    return svg(L, (620, 420), "".join(b), L("גל בסביבה מורכבת, ואות סינתטי שמתפרק לרכיבים", "A wave in a cluttered space, and a synthetic signal split into parts"),
               L("למעלה: גל ממקור עובר קיר, חוזר מהקיר, מעצם ומאדם אפשרי. למטה: אות סינתטי שבו מה שנמדד הוא סכום של החזרים מהסביבה, רעש ושינוי קטן שקשור לנוכחות.",
                 "Top: a wave from a source passes a wall and reflects off the wall, an object and a possible person. Bottom: a synthetic signal where the measurement is the sum of reflections, noise and a small change linked to presence."), "ts-fig")


# ---------------------------------------------------------------- 07 research stages
def r_questions(L):
    b = [f'<rect width="480" height="300" fill="{PANEL}"/>',
         f'<rect x="140" y="28" width="200" height="54" rx="27" fill="#18222a" stroke="{STEEL}"/>',
         t(L, 240, 61, L("רעיון: לראות מעבר לקיר", "Idea: see past a wall"), 15, TEXT, "middle", 600)]
    qs = [L("מה אפשר למדוד?", "What can be measured?"), L("מה משפיע על המדידה?", "What affects it?"), L("מה צריך מי שבשטח?", "What does the field need?")]
    for i, q in enumerate(qs):
        x = 82 + i * 158
        b.append(f'<path d="M240 82 C240 130 {x} 130 {x} 168" fill="none" stroke="{TEAL}" stroke-opacity=".7" stroke-width="1.6" marker-end="url(#arT)"/>')
        b.append(f'<rect x="{x-72}" y="172" width="144" height="56" rx="10" fill="#0f161c" stroke="{TEAL}" stroke-opacity=".6"/>')
        b.append(t(L, x, 205, q, 13.5, TEXT, "middle", 500))
    b.append(tag(L, 240, 270, L("רעיון כללי ← שאלות שאפשר לבדוק בניסוי", "General idea → questions an experiment can test") if not L.he else "רעיון כללי ← שאלות שאפשר לבדוק בניסוי"))
    return svg(L, (480, 300), "".join(b), L("מרעיון לשאלות", "From an idea to questions"), L("רעיון אחד שמתפצל לשלוש שאלות שאפשר לבדוק.", "One idea split into three testable questions."), "ts-fig")


def r_generations(L):
    b = [f'<rect width="480" height="300" fill="{PANEL}"/>']
    gens = [(L("דור 1", "Gen 1"), [L("תנועה", "Motion"), L("נוכחות", "Presence")], 50),
            (L("דור 2", "Gen 2"), [L("תנועה", "Motion"), L("נוכחות", "Presence"), L("כיוון", "Direction"), L("דופק, באותו חדר", "Heart rate, same room")], 260)]
    for name, caps, x in gens:
        h = 50 + 38 * len(caps)
        b.append(f'<rect x="{x}" y="{250-h}" width="170" height="{h}" rx="12" fill="#18222a" stroke="{STEEL}" stroke-opacity=".6"/>')
        b.append(t(L, x + 85, 250 - h + 30, name, 16, TEXT, "middle", 700))
        for i, c in enumerate(caps):
            yy = 250 - h + 50 + i * 38
            new = name.endswith("2") and i >= 2
            b.append(f'<rect x="{x+10}" y="{yy}" width="150" height="28" rx="14" fill="{TEAL if new else "#0f161c"}" fill-opacity="{.18 if new else 1}" stroke="{TEAL if new else "#33414b"}"/>')
            b.append(t(L, x + 85, yy + 19, c, 11.5, TEXT, "middle", 500))
    if L.he:
        b.append(f'<path d="M250 160 L232 160" stroke="{TEAL}" stroke-width="2" marker-end="url(#arT)"/>')
        b = [b[0], f'<g transform="translate(480 0) scale(-1 1)"><g>{"".join(x for x in b[1:] if x.startswith("<rect"))}</g></g>']
        # re-add text unmirrored
        texts = []
        for name, caps, x in gens:
            mx = 480 - (x + 85)
            h = 50 + 38 * len(caps)
            texts.append(t(L, mx, 250 - h + 30, name, 16, TEXT, "middle", 700))
            for i, c in enumerate(caps):
                texts.append(t(L, mx, 250 - h + 50 + i * 38 + 19, c, 11.5, TEXT, "middle", 500))
        b += texts + [f'<path d="M250 160 L232 160" stroke="{TEAL}" stroke-width="2" marker-end="url(#arT)"/>']
    else:
        b.append(f'<path d="M226 160 L252 160" stroke="{TEAL}" stroke-width="2" marker-end="url(#arT)"/>')
    b.append(tag(L, 240, 284, L("המחשה: כל דור נבנה כדי לבדוק שאלה חדשה", "Illustration: each generation tested a new question")))
    return svg(L, (480, 300), "".join(b), L("שני דורות של מערכות ניסוי", "Two generations of test systems"),
               L("דור 1: תנועה ונוכחות. דור 2 הוסיף כיוון ודופק, בתוך אותו חדר.", "Gen 1: motion and presence. Gen 2 added direction and heart rate, inside the same room."), "ts-fig")


def r_infra(L):
    b = [f'<rect width="480" height="300" fill="{PANEL}"/>']
    layers = [L("איסוף נתונים, בכלי שבניתי", "Data capture, with my own tool"), L("הקלטות מתועדות", "Documented recordings"),
              L("כלי ניתוח", "Analysis tools"), L("השוואה בין השערות", "Comparing hypotheses")]
    for i, s_ in enumerate(layers):
        y = 30 + i * 58
        x = 60 + i * 14
        b.append(f'<rect x="{x}" y="{y}" width="{360 - i * 28}" height="44" rx="10" fill="#18222a" stroke="{TEAL if i == 3 else STEEL}" stroke-opacity="{.8 if i == 3 else .5}"/>')
        b.append(t(L, 240, y + 28, s_, 14, TEXT, "middle", 500))
        if i < 3:
            b.append(f'<path d="M240 {y+44} L240 {y+56}" stroke="{STEEL}" stroke-width="1.5" marker-end="url(#ar)"/>')
    b.append(tag(L, 240, 286, L("תשתית שעליה רצו סדרות ניסויים", "The base that ran the experiment series")))
    return svg(L, (480, 300), "".join(b), L("תשתית המחקר", "Research infrastructure"), L("ארבע שכבות: איסוף, הקלטות, ניתוח והשוואה בין השערות.", "Four layers: capture, recordings, analysis and comparing hypotheses."), "ts-fig")


def gauss(mu, sd, x0, x1, base, h, n=120):
    pts = []
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        u = (i / n) * 10
        pts.append(f"{x:.1f},{base - h * math.exp(-((u - mu) ** 2) / (2 * sd * sd)):.1f}")
    return " ".join(pts)


def r_limits(L):
    b = [f'<rect width="480" height="300" fill="{PANEL}"/>']
    panels = [(L("בתוך החדר, עם קשר עין", "Same room, line of sight"), 3.2, 6.8, 20), (L("מבעד לקיר", "Through a wall"), 4.6, 5.4, 250)]
    if L.he: panels = [(p[0], p[1], p[2], 480 - p[3] - 210) for p in panels]
    for name, m1, m2, x in panels:
        b.append(f'<rect x="{x}" y="30" width="210" height="200" rx="10" fill="#0f161c" stroke="#2b343c"/>')
        b.append(t(L, x + 105, 56, name, 13.5, TEXT, "middle", 600))
        b.append(f'<line x1="{x+14}" y1="200" x2="{x+196}" y2="200" stroke="#3a454e"/>')
        b.append(f'<polyline points="{gauss(m1, 1.0, x + 14, x + 196, 200, 110)}" fill="{STEEL}" fill-opacity=".18" stroke="{STEEL}" stroke-width="1.5"/>')
        b.append(f'<polyline points="{gauss(m2, 1.0, x + 14, x + 196, 200, 110)}" fill="{TEAL}" fill-opacity=".18" stroke="{TEAL}" stroke-width="1.5"/>')
    items = [(STEEL, L("ביקורת: בלי אדם", "Control: no person")), (TEAL, L("עם אדם", "With a person"))]
    for i, (col, s_) in enumerate(items):
        if L.he:
            x = 330 - i * 150
            b.append(f'<rect x="{x}" y="246" width="10" height="10" fill="{col}"/>' + t(L, x - 6, 255, s_, 12.5, MUTED, "end", 500))
        else:
            x = 100 + i * 170
            b.append(f'<rect x="{x}" y="246" width="10" height="10" fill="{col}"/>' + t(L, x + 16, 255, s_, 12.5, MUTED, "start", 500))
    b.append(tag(L, 240, 288, L("המחשה סינתטית של העיקרון, לא נתונים", "Synthetic illustration of the principle, not data")))
    return svg(L, (480, 300), "".join(b), L("מול ביקורת: בחדר ומבעד לקיר", "Against a control: in the room and through a wall"),
               L("שתי התפלגויות סינתטיות. בתוך החדר, 'עם אדם' ו'ביקורת' נפרדות היטב. מבעד לקיר הן כמעט חופפות.", "Two synthetic distributions. In the room, 'with a person' and 'control' separate well; through a wall they nearly overlap."), "ts-fig")


def r_next(L):
    b = [f'<rect width="480" height="300" fill="{PANEL}"/>',
         f'<rect x="40" y="30" width="250" height="230" rx="10" fill="#e8eaed" fill-opacity=".04" stroke="{STEEL}" stroke-opacity=".6"/>',
         t(L, 165, 60, L("דרישות למערכת הבאה", "Requirements for the next system"), 14, TEXT, "middle", 700)]
    reqs = [L("חומרה ותוכנה כמכלול אחד", "Hardware and software as one"), L("בלי הקלטה מוקדמת של מבנה ריק", "No prior recording of the empty site"),
            L("בלי מכשיר בצד השני", "No device on the far side"), L("נייד ונגיש כלכלית", "Portable and affordable")]
    for i, r in enumerate(reqs):
        y = 92 + i * 42
        b.append(f'<rect x="58" y="{y-12}" width="14" height="14" rx="3" fill="none" stroke="{TEAL}"/>')
        b.append(f'<path d="M61 {y-5} l3 3 l6 -7" stroke="{TEAL}" stroke-width="1.8" fill="none"/>')
        b.append(t(L, 84, y, r, 12.5, "#c9d1d9", "start", 500))
    b.append(f'<path d="M298 145 L338 145" stroke="{TEAL}" stroke-width="2" marker-end="url(#arT)"/>')
    b.append(f'<rect x="346" y="95" width="110" height="100" rx="14" fill="none" stroke="{TEAL}" stroke-dasharray="6 5"/>')
    b.append(t(L, 401, 140, L("מערכת", "Dedicated"), 13.5, TEXT, "middle", 600))
    b.append(t(L, 401, 160, L("ייעודית", "system"), 13.5, TEXT, "middle", 600))
    b.append(tag(L, 401, 215, L("בגיבוש", "Being defined")))
    g = "".join(b)
    if L.he:
        # mirror layout, keep text readable
        shapes = [x for x in b if not x.startswith("<text")]
        texts = [t(L, 315, 60, "דרישות למערכת הבאה", 14, TEXT, "middle", 700)]
        for i, r in enumerate(reqs):
            texts.append(t(L, 396, 92 + i * 42, r, 12.5, "#c9d1d9", "end", 500))
        texts += [t(L, 79, 140, "מערכת", 13.5, TEXT, "middle", 600), t(L, 79, 160, "ייעודית", 13.5, TEXT, "middle", 600), tag(L, 79, 215, "בגיבוש")]
        g = shapes[0] + f'<g transform="translate(480 0) scale(-1 1)">{"".join(shapes[1:])}</g>' + "".join(texts)
    return svg(L, (480, 300), g, L("מדרישות למערכת ייעודית", "From requirements to a dedicated system"),
               L("רשימת דרישות כללית שמובילה למערכת ייעודית שנמצאת בגיבוש.", "A general requirements list leading to a dedicated system still being defined."), "ts-fig")


# ---------------------------------------------------------------- 08 method cycle
def cycle(L, steps):
    n = len(steps)
    cx, cy, R = 210, 210, 150
    b = [f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#2b343c" stroke-width="2"/>']
    for i in range(n):
        a0 = -math.pi / 2 + 2 * math.pi * i / n
        a1 = a0 + 2 * math.pi / n
        if L.he: a0, a1 = -a0 + math.pi, -a1 + math.pi
        x0, y0 = cx + R * math.cos(a0 + (0.17 if not L.he else -0.17)), cy + R * math.sin(a0 + (0.17 if not L.he else -0.17))
        x1, y1 = cx + R * math.cos(a1 - (0.17 if not L.he else -0.17)), cy + R * math.sin(a1 - (0.17 if not L.he else -0.17))
        sweep = 1 if not L.he else 0
        b.append(f'<path d="M{x0:.1f} {y0:.1f} A{R} {R} 0 0 {sweep} {x1:.1f} {y1:.1f}" fill="none" stroke="{TEAL}" stroke-opacity=".75" stroke-width="2" marker-end="url(#arT)"/>')
    for i, s_ in enumerate(steps):
        a = -math.pi / 2 + 2 * math.pi * i / n
        if L.he: a = -a + math.pi
        x, y = cx + R * math.cos(a), cy + R * math.sin(a)
        b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="21" fill="#0f161c" stroke="{TEAL}" stroke-width="2"/>')
        b.append(t(L, f"{x:.1f}", f"{y + 6:.1f}", str(i + 1), 16, TEXT, "middle", 700))
        lx, ly = cx + (R - 56) * math.cos(a), cy + (R - 56) * math.sin(a)
        b.append(t(L, f"{lx:.1f}", f"{ly + 5:.1f}", s_, 13.5, "#c9d1d9", "middle", 600))
    return svg(L, (420, 420), "".join(b), L("מחזור המחקר", "The research cycle"), L("שבעה שלבים במעגל: " + ", ".join(steps), "Seven steps in a loop: " + ", ".join(steps)), "ts-fig ts-cyc")


# ================================================================ round 2 figures
def _iso_defs():
    return ('<filter id="tsGrain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="3"/>'
            '<feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .55 0"/><feComposite in2="SourceGraphic" operator="in"/></filter>')


def r_problem(L):
    """Stage 1: one rubble cross-section, annotated with the three questions."""
    b = [f'<rect width="480" height="300" fill="{PANEL}"/>', '<rect y="250" width="480" height="50" fill="#161f26"/>']
    slabs = [(40, 220, 440, 234, -2), (60, 176, 420, 190, 3), (80, 134, 400, 148, -4), (110, 96, 360, 110, 2)]
    for x0, y0, x1, y1, rot in slabs:
        b.append(f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="url(#hatch)" stroke="#55606a" transform="rotate({rot} 240 {y0})"/>')
    for x, y in ((130, 205), (300, 200), (200, 160), (330, 120)):
        b.append(f'<ellipse cx="{x}" cy="{y}" rx="28" ry="11" fill="#06090c" stroke="#34404a"/>')
    # wave passing into the rubble (physics)
    notes = [((300, 200), (370, 262), L("מה משפיע על המדידה?", "What affects a measurement?")),
             ((200, 160), (120, 64), L("מה אפשר בכלל למדוד?", "What can be measured at all?")),
             ((330, 120), (370, 30), L("מה צריך מי שעומד בחוץ?", "What does the team outside need?"))]
    for (px, py), (lx, ly), s_ in notes:
        b.append(f'<circle cx="{px}" cy="{py}" r="4" fill="{TEAL}"/><path d="M{px} {py} L{lx} {ly}" stroke="{TEAL}" stroke-opacity=".7"/>')
        anchor = "middle"
        b.append(f'<rect x="{lx-96}" y="{ly-15}" width="192" height="26" rx="13" fill="#0b1015" stroke="{TEAL}" stroke-opacity=".6"/>')
        b.append(t(L, lx, ly + 3, s_, 12, TEXT, anchor, 600))
    b.append(tag(L, 240, 292, L("המחשה: רעיון כללי שמתפרק לשאלות שאפשר לבדוק", "Illustration: a general idea broken into testable questions")))
    return svg(L, (480, 300), "".join(b), L("מרעיון לשאלות", "From an idea to questions"),
               L("חתך של הריסות, ועליו שלוש שאלות: מה אפשר למדוד, מה משפיע על המדידה ומה צריך הצוות בחוץ.", "A rubble cross-section annotated with three questions: what can be measured, what affects it, and what the team outside needs."), "ts-fig")


def r_bench(L):
    """Stage 3: an abstract isometric research bench. Generic blocks, no internals."""
    s = Scene(21, 250, 118)
    s.box(0, 0, 0, 11, 6, 0.45, "#4a535b", 1)
    s.box(0.6, 0.6, 0.45, 3.6, 3.2, 2.1, "#56616b", 2)                 # generic test system block
    for i in range(4):                                                  # stacked recordings
        s.box(4.6, 0.7, 0.45 + i * 0.32, 6.6, 2.5, 0.45 + i * 0.32 + 0.26, "#3c6f8f" if i % 2 else "#467e9f", 3 + i * .01)
    s.box(6.6, 3.2, 0.45, 10.2, 5.4, 0.6, "#2e353c", 4)                 # laptop base
    scr = [(6.6, 3.2, 0.6), (10.2, 3.2, 0.6), (10.2, 3.2, 3.0), (6.6, 3.2, 3.0)]
    s.raw(5, f'<polygon points="{s.pts(scr)}" fill="#0b1218" stroke="#5a6670"/>')
    pts = []
    for i in range(40):
        u = i / 39
        x = 6.9 + 3.0 * u
        z = 1.7 + 0.45 * math.sin(u * 14) * math.exp(-u * 1.5) + 0.25 * math.sin(u * 40) * 0.4
        pts.append((x, 3.2, z))
    s.raw(6, f'<polyline points="{s.pts(pts)}" fill="none" stroke="{TEAL}" stroke-width="1.6"/>')
    s.raw(6, f'<polyline points="{s.pts([(6.9, 3.2, 1.0), (9.9, 3.2, 1.0)])}" stroke="#3a4650"/>')
    links = [s.p((3.6, 2.0, 1.2)), s.p((4.6, 1.6, 1.2)), s.p((6.6, 2.0, 1.3)), s.p((7.4, 3.2, 1.3))]
    s.raw(7, f'<polyline points="{" ".join(f"{a:.0f},{c:.0f}" for a, c in links)}" fill="none" stroke="{STEEL}" stroke-dasharray="3 3"/>')
    lab = [(s.p((2.1, 0.6, 2.1)), (90, 40), L("מערכת ניסוי", "Test system")),
           (s.p((5.6, 0.7, 1.7)), (250, 22), L("הקלטות מתועדות", "Documented recordings")),
           (s.p((8.4, 3.2, 3.0)), (400, 60), L("כלי איסוף וניתוח משלי", "My own tools"))]
    out = [f'<rect width="480" height="300" fill="{PANEL}"/>', s.svg()]
    for (px, py), (lx, ly), s_ in lab:
        out.append(f'<path d="M{px:.0f} {py:.0f} L{lx} {ly + 8}" stroke="{TEAL}" stroke-opacity=".6"/>')
        out.append(t(L, lx, ly, s_, 12.5, TEXT, "middle", 600))
    out.append(f'<rect width="480" height="300" filter="url(#tsGrain)" opacity=".12"/>')
    out.append(tag(L, 240, 292, L("המחשה מופשטת של סביבת המחקר, לא הציוד בפועל", "Abstract illustration of the research setup, not the actual equipment")))
    return svg(L, (480, 300), "".join(out), L("סביבת המחקר", "The research setup"),
               L("שולחן מחקר מופשט: מערכת ניסוי כללית, ערימת הקלטות ומחשב עם גרף.", "An abstract research bench: a generic test system, a stack of recordings and a laptop showing a plot."), "ts-fig", _iso_defs())


def r_capab(L):
    """Stage 4: what worked in the room vs through a wall (qualitative, from facts)."""
    b = [f'<rect width="480" height="300" fill="{PANEL}"/>']
    caps = [L("נוכחות", "Presence"), L("תנועה", "Motion"), L("כיוון", "Direction"), L("דופק", "Heart rate")]
    panels = [(L("באותו חדר, עם קשר עין", "Same room, line of sight"), [1, 1, 1, 1], False),
              (L("מבעד לקיר", "Through a wall"), [2, 0, 0, 0], True)]
    for k, (name, on, wall) in enumerate(panels):
        x = 20 + k * 230
        if L.he: x = 250 - k * 230
        b.append(f'<rect x="{x}" y="24" width="210" height="236" rx="12" fill="#0f161c" stroke="#2b343c"/>')
        b.append(t(L, x + 105, 52, name, 14, TEXT, "middle", 700))
        if wall:
            b.append(f'<rect x="{x + 14}" y="66" width="182" height="10" fill="url(#hatch)" stroke="#55606a"/>')
        for i, c in enumerate(caps):
            y = 96 + i * 38
            st = on[i]
            fill = TEAL if st else "#1a2128"
            b.append(f'<rect x="{x + 22}" y="{y}" width="166" height="28" rx="14" fill="{fill}" fill-opacity="{.2 if st else 1}" stroke="{TEAL if st else "#2f3840"}" {"stroke-dasharray=\"3 3\"" if not st else ""}/>')
            lab = c if st != 2 else L("נוכחות: יש / אין", "Presence: yes / no")
            b.append(t(L, x + 105, y + 19, lab, 12.5, TEXT if st else "#5f6b75", "middle", 600 if st else 500))
    b.append(tag(L, 240, 288, L("המחשה איכותית של מה שעבד, לא נתוני מדידה", "Qualitative illustration of what worked, not measured data")))
    return svg(L, (480, 300), "".join(b), L("מה עבד בחדר ומה מבעד לקיר", "What worked in the room and through a wall"),
               L("באותו חדר זוהו נוכחות, תנועה, כיוון ודופק. מבעד לקיר רק יש או אין מישהו.", "In the same room: presence, motion, direction and heart rate. Through a wall: only whether someone is there."), "ts-fig")


def r_blueprint(L):
    """Stage 5: a blueprint sheet: requirements around a dashed outline of a future system."""
    b = [f'<rect width="480" height="300" fill="#0d1a26"/>']
    for i in range(0, 481, 20):
        b.append(f'<line x1="{i}" y1="0" x2="{i}" y2="300" stroke="#16304a" stroke-width="{1.2 if i % 100 == 0 else .6}"/>')
    for j in range(0, 301, 20):
        b.append(f'<line x1="0" y1="{j}" x2="480" y2="{j}" stroke="#16304a" stroke-width="{1.2 if j % 100 == 0 else .6}"/>')
    s = Scene(22, 240, 150)
    v = [(-2, -2, 0), (2, -2, 0), (2, 2, 0), (-2, 2, 0), (-2, -2, 2.4), (2, -2, 2.4), (2, 2, 2.4), (-2, 2, 2.4)]
    edges = [(0, 1), (1, 2), (2, 3), (3, 0), (4, 5), (5, 6), (6, 7), (7, 4), (0, 4), (1, 5), (2, 6), (3, 7)]
    for a, c in edges:
        hidden = 0 in (a, c) and a in (0, 3, 1) and c in (0, 1, 3, 4)
        b.append(f'<polyline points="{s.pts([v[a], v[c]])}" fill="none" stroke="{BLUE}" stroke-width="1.6" stroke-dasharray="{"2 4" if hidden else "6 4"}"/>')
    b.append(t(L, 240, 162, "?", 30, BLUE, "middle", 600))
    reqs = [((84, 52), L("חומרה ותוכנה כמכלול", "Hardware + software as one")), ((396, 52), L("בלי הקלטה של מבנה ריק", "No empty-site recording")),
            ((84, 250), L("בלי מכשיר בצד השני", "No device on the far side")), ((396, 250), L("נייד ונגיש כלכלית", "Portable and affordable"))]
    for (x, y), r in reqs:
        b.append(f'<rect x="{x-86}" y="{y-15}" width="172" height="26" rx="5" fill="#0d1a26" stroke="{BLUE}" stroke-opacity=".7"/>')
        b.append(t(L, x, y + 3, r, 11.5, "#d6e6f5", "middle", 600))
        b.append(f'<path d="M{x} {y + (12 if y < 150 else -15)} L{240 + (x - 240) * .25:.0f} {150 + (y - 150) * .3:.0f}" stroke="{BLUE}" stroke-opacity=".5"/>')
    b.append(tag(L, 240, 292, L("המחשה: דרישות בגיבוש, לא תכנון", "Illustration: requirements being defined, not a design"), "#9cc0e0"))
    return svg(L, (480, 300), "".join(b), L("מדרישות למערכת ייעודית", "From requirements to a dedicated system"),
               L("גיליון שרטוט: קווי מתאר מקווקווים של מערכת עתידית, ומסביב ארבע דרישות כלליות.", "A blueprint sheet: dashed outline of a future system surrounded by four general requirements."), "ts-fig")


def field_kit(L):
    """Principles: vision of a portable unit used on site. Generic box, no internals."""
    rnd = random.Random(11)
    s = Scene(25, 225, 92)
    s.raw(0, f'<polygon points="{s.pts([(-1,-1,0),(10,-1,0),(10,9,0),(-1,9,0)])}" fill="#141c22"/>')
    for _ in range(26):
        x, y = rnd.uniform(-0.8, 9), rnd.uniform(-0.8, 8.4)
        if 2 < x < 8 and 2 < y < 7: continue
        s.box(x, y, 0, x + rnd.uniform(.4, 1.2), y + rnd.uniform(.4, 1), rnd.uniform(.2, .9), rnd.choice(["#6a737a", "#7b848b", "#5e666d"]), 1 + (x + y) / 100)
    s.box(3, 3, 0, 6, 5, 1.6, "#2f6f78", 50)                 # portable case
    s.box(4.1, 3.85, 1.6, 4.9, 4.15, 1.95, "#1f3e44", 51)     # handle
    tab = [(6.6, 4.2, 0.05), (9.4, 4.2, 0.05), (9.4, 6.6, 0.45), (6.6, 6.6, 0.45)]
    s.raw(52, f'<polygon points="{s.pts(tab)}" fill="#0b1218" stroke="#5a6670" stroke-width="2"/>')
    def on_tab(u, v): return (6.8 + 2.4 * u, 4.4 + 2.0 * v, 0.05 + 0.4 * v + 0.02)
    zone = [on_tab(.15 + .2 * math.cos(a), .45 + .25 * math.sin(a)) for a in [i * math.pi / 8 for i in range(16)]]
    s.raw(53, f'<polygon points="{s.pts(zone)}" fill="{BLUE}" fill-opacity=".55"/>')
    zone2 = [on_tab(.65 + .15 * math.cos(a), .6 + .2 * math.sin(a)) for a in [i * math.pi / 8 for i in range(16)]]
    s.raw(53, f'<polygon points="{s.pts(zone2)}" fill="{BLUE}" fill-opacity=".22"/>')
    out = [f'<rect width="460" height="320" fill="{PANEL}"/>', s.svg(), f'<rect width="460" height="320" filter="url(#tsGrain)" opacity=".1"/>']
    a = s.p((4.5, 3, 1.6)); c = s.p((8, 6.6, 0.45))
    out.append(f'<path d="M{a[0]:.0f} {a[1]:.0f} L{a[0]-40:.0f} 44" stroke="{TEAL}" stroke-opacity=".6"/>' + t(L, a[0] - 40, 36, L("יחידה ניידת", "Portable unit"), 13, TEXT, "middle", 600))
    out.append(f'<path d="M{c[0]:.0f} {c[1]:.0f} L{c[0]+20:.0f} 290" stroke="{TEAL}" stroke-opacity=".6"/>' + t(L, c[0] + 20, 304, L("מסך שמראה איפה לחפש", "A screen that shows where to look"), 13, TEXT, "middle", 600))
    out.append(f'<g transform="translate(16 14)"><rect width="150" height="26" rx="13" fill="#0c1218" stroke="#3b4a55"/>' + t(L, 75, 18, L("המחשת חזון", "Vision illustration"), 12.5, "#c3ccd4", "middle", 500) + '</g>')
    return svg(L, (460, 320), "".join(out), L("המחשת חזון: יחידה ניידת בשטח", "Vision: a portable unit on site"),
               L("קופסה ניידת כללית על הריסות, ולידה מסך עם מפה פשוטה של אזורים לחיפוש. זו המחשת חזון, לא מוצר קיים.", "A generic portable case on rubble beside a screen with a simple map of search areas. A vision illustration, not an existing product."), "ts-fig", _iso_defs())


def worlds(L, items):
    """Four overlapping fields with TesseraSense at the intersection."""
    b = [f'<rect width="560" height="420" fill="{PANEL}"/>']
    cols = [TEAL, BLUE, "#b9a46a", STEEL]
    pos = [(205, 160), (355, 160), (205, 260), (355, 260)]
    if L.he: pos = [(355, 160), (205, 160), (355, 260), (205, 260)]
    for (x, y), col in zip(pos, cols):
        b.append(f'<circle cx="{x}" cy="{y}" r="128" fill="{col}" fill-opacity=".09" stroke="{col}" stroke-opacity=".55" stroke-width="1.5"/>')
    lp = [(120, 70), (440, 70), (120, 372), (440, 372)]
    if L.he: lp = [(440, 70), (120, 70), (440, 372), (120, 372)]
    for (x, y), (name, _), col in zip(lp, items, cols):
        b.append(t(L, x, y, name, 22, col if col != STEEL else TEXT, "middle", 700))
    b.append(f'<rect x="200" y="191" width="160" height="38" rx="19" fill="#0b1218" stroke="{TEAL}"/>')
    b.append(t(L, 280, 216, "TesseraSense", 16, "#7dd6bb", "middle", 700, ' direction="ltr"'))
    return svg(L, (560, 420), "".join(b), L("ארבעה עולמות שנפגשים", "Four worlds that meet"),
               L("ארבעה שדות חופפים: " + ", ".join(n for n, _ in items) + ". במרכז החפיפה TesseraSense.", "Four overlapping fields: " + ", ".join(n for n, _ in items) + ". TesseraSense sits where they overlap."), "ts-fig ts-wfig")
