"""Isometric cut-away of a partly collapsed building, for the TesseraSense hero.
Generic public illustration only: concrete, voids and a candidate search area.
Generic scene only; nothing in it describes a real system."""
import math, random

C30 = math.cos(math.pi / 6)
V = (1 / math.sqrt(3),) * 3            # towards the viewer
L = (-0.45, 0.25, 0.86)                 # light: upper left
_n = math.sqrt(sum(c * c for c in L)); L = tuple(c / _n for c in L)


def sub(a, b): return tuple(x - y for x, y in zip(a, b))
def dot(a, b): return sum(x * y for x, y in zip(a, b))
def cross(a, b): return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
def norm(a):
    n = math.sqrt(dot(a, a)) or 1
    return tuple(x / n for x in a)
def mix(c1, c2, t):
    a = [int(c1[i:i+2], 16) for i in (1, 3, 5)]
    b = [int(c2[i:i+2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x + (y - x) * t):02x}" for x, y in zip(a, b))
def shade(base, k):
    k = max(0.0, min(1.6, k))
    return mix("#000000", base, k) if k <= 1 else mix(base, "#ffffff", k - 1)


class Scene:
    def __init__(self, s, ox, oy, flip=False):
        self.s, self.ox, self.oy, self.flip = s, ox, oy, flip
        self.items = []  # (order, svg)

    def p(self, pt):
        x, y, z = pt
        sx = (x - y) * C30 * self.s
        if self.flip: sx = -sx
        return (self.ox + sx, self.oy + (x + y) * 0.5 * self.s - z * self.s)

    def pts(self, poly):
        return " ".join(f"{a:.1f},{b:.1f}" for a, b in map(self.p, poly))

    def solid(self, verts, faces, base, order, edge=None, amb=0.36, op=1):
        c = tuple(sum(v[i] for v in verts) / len(verts) for i in range(3))
        out = []
        for f in faces:
            poly = [verts[i] for i in f]
            n = norm(cross(sub(poly[1], poly[0]), sub(poly[2], poly[0])))
            fc = tuple(sum(v[i] for v in poly) / len(poly) for i in range(3))
            if dot(n, sub(fc, c)) < 0: n = tuple(-x for x in n)
            if dot(n, V) <= 1e-6: continue
            k = amb + 0.75 * max(0, dot(n, L))
            col = shade(base, k)
            ed = edge or shade(base, k * 0.7)
            out.append((dot(fc, V), f'<polygon points="{self.pts(poly)}" fill="{col}" stroke="{ed}" stroke-width="0.6" stroke-linejoin="round"{f" opacity={op!r}" if op != 1 else ""}/>'))
        out.sort()
        self.items.append((order, "".join(s for _, s in out)))

    def box(self, x0, y0, z0, x1, y1, z1, base, order, **kw):
        v = [(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0),
             (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)]
        self.solid(v, BOX, base, order, **kw)

    def raw(self, order, svg): self.items.append((order, svg))

    def svg(self):
        return "".join(s for _, s in sorted(self.items, key=lambda t: t[0]))


BOX = [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
CONC, CONC2, WALL, DARK = "#7b848b", "#6a737a", "#858d93", "#4a5259"


def tilted_slab(sc, x0, x1, y0, y1, zl, zr, t, base, order):
    """Slab hinged at x1 (height zr) sloping down to x0 (height zl)."""
    v = [(x0, y0, zl), (x1, y0, zr), (x1, y1, zr), (x0, y1, zl),
         (x0, y0, zl + t), (x1, y0, zr + t), (x1, y1, zr + t), (x0, y1, zl + t)]
    sc.solid(v, BOX, base, order)


def building(sc, seed=7, labels=None):
    rnd = random.Random(seed)
    s = sc
    s.raw(0, f'<polygon points="{s.pts([(-4,-4,0),(19,-4,0),(19,13,0),(-4,13,0)])}" fill="url(#tsGround)"/>')
    grid = []
    for i in range(-4, 20, 2):
        grid.append(f'<polyline points="{s.pts([(i,-4,0),(i,13,0)])}"/>')
    for j in range(-4, 14, 2):
        grid.append(f'<polyline points="{s.pts([(-4,j,0),(19,j,0)])}"/>')
    s.raw(1, f'<g stroke="#5cc8a8" stroke-opacity="0.06" stroke-width="1" fill="none">{"".join(grid)}</g>')
    s.raw(2, f'<polygon points="{s.pts([(-0.6,-0.6,0),(15.5,-0.8,0),(16,9.6,0),(-0.6,8.4,0)])}" fill="#030507" opacity="0.6" filter="url(#tsBlur)"/>')
    T = 0.38
    for _ in range(22):   # back rubble
        x = rnd.uniform(8, 15); y = rnd.uniform(-1.8, -0.1)
        s.box(x, y, 0, x + rnd.uniform(.3, 1.0), y + rnd.uniform(.3, .8), rnd.uniform(.12, .6), rnd.choice([CONC, CONC2, WALL]), 3 + (x + y) / 100)
    X0, X1, Y0, Y1 = 0, 8, 0, 7
    for lvl, z in enumerate((0, 3, 6, 9)):
        o = 10 + lvl * 10
        s.box(X0, Y0, z - T if z else 0, X1, Y1, z if z else T, CONC, o)
        if z == 9: continue
        top = z + 3 - T; zb = z if z else T
        for wx in (0, 2.4, 4.8):
            s.box(wx, Y0, zb, wx + 1.0, Y0 + 0.22, top, WALL, o + 1)
        s.box(X0, Y0, zb + 2.0, X1, Y0 + 0.22, top, WALL, o + 1.1)
        s.box(X0, Y0, zb, X1, Y0 + 0.22, zb + 0.8, WALL, o + 1.05)
        s.box(X0, Y0 + 0.22, zb, X0 + 0.22, Y1, top, WALL, o + 1.2)
        for cx in (3.9, 7.55):
            for cy in (0.25, 3.5, 6.55):
                s.box(cx, cy, zb, cx + 0.4, cy + 0.4, top, CONC2, o + 2 + (cx + cy) / 100)
        s.box(0.2, 3.55, zb, 3.9, 3.8, top, WALL, o + 2.5)
        for _ in range(2):
            fx = rnd.uniform(0.6, 6.6); fy = rnd.uniform(4.2, 6.0)
            s.box(fx, fy, zb, fx + rnd.uniform(.5, 1.0), fy + rnd.uniform(.35, .6), zb + rnd.uniform(.3, .75), "#5f676e", o + 3 + (fx + fy) / 100)
    # collapse side x 8..13
    s.box(8.0, 0.2, 1.1, 12.6, 6.9, 1.1 + T, CONC2, 50)
    for _ in range(16):
        x = rnd.uniform(8.2, 12.8); y = rnd.uniform(6.3, 7.1)
        s.box(x, y, 0, x + rnd.uniform(.3, .8), y + rnd.uniform(.3, .7), rnd.uniform(.4, 1.2), rnd.choice([CONC, CONC2]), 51 + (x + y) / 100)
    tilted_slab(s, 8.0, 13.2, 0.1, 6.95, 6 - T, 1.5, T, CONC, 55)
    tilted_slab(s, 8.0, 13.8, 0.0, 7.0, 9 - T, 3.6, T, CONC, 60)
    bars = []
    for yy in (0.8, 1.9, 3.0, 4.1, 5.2, 6.3):
        for zz, dz in ((9 - T / 2, 0.85), (6 - T / 2, 0.7)):
            a = s.p((8.0, yy, zz)); b = s.p((8.6, yy + 0.12, zz - dz))
            bars.append(f'<path d="M{a[0]:.1f} {a[1]:.1f} Q{(a[0]+b[0])/2:.1f} {(a[1]+b[1])/2 - 5:.1f} {b[0]:.1f} {b[1]:.1f}"/>')
    s.raw(66, f'<g stroke="#3a3430" stroke-width="1.3" fill="none" stroke-linecap="round">{"".join(bars)}</g>')
    for _ in range(54):   # front rubble
        x = rnd.uniform(7.5, 16.5); y = rnd.uniform(7.0, 9.8)
        if x > 13.6: y = rnd.uniform(-0.6, 9.6)
        s.box(x, y, 0, x + rnd.uniform(.25, 1.0), y + rnd.uniform(.25, .9), rnd.uniform(.12, .8), rnd.choice([CONC, CONC2, WALL, "#7d766e"]), 70 + (x + y) / 100)
    tilted_slab(s, 14.2, 16.4, 2.0, 4.4, 1.5, 0.0, 0.25, CONC2, 71.5)
    tilted_slab(s, 9.0, 11.4, 7.6, 8.8, 1.0, 0.0, 0.22, CONC, 72.2)
    return s


def overlays(s, lab):
    """Vision overlay: one hidden void, one candidate search area. Labels only."""
    a1 = [(8.6, 0.8, 1.55), (8.6, 0.8, 4.9), (12.4, 0.8, 2.0), (12.4, 0.8, 1.55)]
    a2 = [(x, 6.2, z) for x, _, z in a1]
    P = s.pts
    g = [f'<polygon points="{P(a1)}" fill="#5cc8a8" fill-opacity="0.10"/>',
         f'<polygon points="{P(a2)}" fill="#5cc8a8" fill-opacity="0.18"/>']
    for a, b in zip(a1, a2):
        g.append(f'<polyline points="{P([a, b])}"/>')
    s.raw(68, f'<g stroke="#8ae6cd" stroke-width="1.4" stroke-dasharray="5 4">{"".join(g)}</g>')
    area = [(7.2, -1.2, 0.02), (17.0, -1.2, 0.02), (17.0, 10.2, 0.02), (7.2, 10.2, 0.02)]
    s.raw(4, f'<polygon points="{P(area)}" fill="#3a78b5" fill-opacity="0.10" stroke="#78b0e3" stroke-opacity="0.7" stroke-width="1.3" stroke-dasharray="2 5" stroke-linecap="round"/>')
    return s.p((9.6, 6.2, 2.6)), s.p((17.0, 10.2, 0.02))


def details(s, seed=3):
    """Cracks on the leaning slabs, dust, a warm work light and fog."""
    rnd = random.Random(seed)
    T = 0.38
    out = []
    def on_roof(x, y):  # top surface of the leaning roof slab
        return (x, y, (9 - T) + (3.6 - (9 - T)) * (x - 8.0) / 5.8 + T + 0.01)
    def on_mid(x, y):
        return (x, y, (6 - T) + (1.5 - (6 - T)) * (x - 8.0) / 5.2 + T + 0.01)
    for f, xr in ((on_roof, (8.3, 13.4)), (on_mid, (12.2, 13.0))):
        for _ in range(5 if f is on_roof else 2):
            x, y = rnd.uniform(*xr), rnd.uniform(0.4, 6.6)
            pts = [f(x, y)]
            for _ in range(rnd.randint(3, 6)):
                x += rnd.uniform(-0.2, 0.6); y += rnd.uniform(-0.7, 0.7)
                x = min(max(x, 8.1), xr[1]); y = min(max(y, 0.2), 6.8)
                pts.append(f(x, y))
            out.append(f'<polyline points="{s.pts(pts)}"/>')
    s.raw(61, f'<g stroke="#2c3237" stroke-width="1.1" fill="none" stroke-linejoin="round" opacity="0.85">{"".join(out)}</g>')
    # slope shading on the roof slab
    q = [(8.0, 0.0, 9.0), (13.8, 0.0, 3.98), (13.8, 7.0, 3.98), (8.0, 7.0, 9.0)]
    s.raw(62, f'<polygon points="{s.pts(q)}" fill="url(#tsSlope)"/>')
    # warm work light from the front right
    c = s.p((15.5, 9.0, 0))
    s.raw(3, f'<ellipse cx="{c[0]:.0f}" cy="{c[1]:.0f}" rx="260" ry="120" fill="url(#tsWarm)"/>')
    dust = []
    for _ in range(70):
        x, y, z = rnd.uniform(7.5, 16), rnd.uniform(-1, 10), rnd.uniform(0.2, 6)
        a, b = s.p((x, y, z))
        dust.append(f'<circle cx="{a:.0f}" cy="{b:.0f}" r="{rnd.uniform(.6, 1.7):.1f}" opacity="{rnd.uniform(.12, .4):.2f}"/>')
    s.raw(90, f'<g fill="#d8d2c4">{"".join(dust)}</g>')
