"""Lampion "laka noca" na swieczke LED: 4 azurowe scianki z kwiatami, podstawa i gora. Wymiary w mm.

pip install numpy scipy shapely trimesh manifold3d lxml networkx
python lampion.py  ->  lampion.3mf (wszystkie czesci na jednym stole)
"""
from pathlib import Path
import numpy as np
import trimesh
from manifold3d import CrossSection, Manifold, OpType
from scipy.interpolate import splev, splprep
from shapely import affinity
from shapely.geometry import Point, Polygon, box
from shapely.geometry.polygon import orient
from shapely.ops import unary_union

# ---- do zmiany ----
SWIECZKA_D = 38.0       # srednica swieczki LED
L, H = 72.0, 100.0      # szerokosc i wysokosc scianki
LUZ = 0.2               # luz scianki w rowku na strone
# -------------------
T = 2.4                 # grubosc ramki scianki
RAMA_X, RAMA_Y = 4.0, 6.5
ROWEK = 3.0
S = L + T               # scianki sklada sie "w wiatrak"
BOK = S + 5.6           # bok podstawy
OUT = Path(__file__).parent
G_LODYGA, G_PLATEK, G_SRODEK = 1.6, 2.2, 3.0


# ---------- rysowanie ----------
def curve(pts, n=40):
    pts = np.array(pts, float)
    tck, _ = splprep(pts.T, s=0, k=min(3, len(pts) - 1))
    return np.array(splev(np.linspace(0, 1, n), tck)).T


def stroke(pts, w0, w1=None):
    w1 = w0 if w1 is None else w1
    c = curve(pts)
    discs = [Point(p).buffer(w / 2, 12) for p, w in zip(c, np.linspace(w0, w1, len(c)))]
    return unary_union([unary_union(d).convex_hull for d in zip(discs, discs[1:])])


def place(g, x, y, rot=0.0, s=1.0):
    return affinity.translate(affinity.rotate(affinity.scale(g, s, s, origin=(0, 0)), rot, origin=(0, 0)), x, y)


def leaf(length, width):
    """Lisc wzdluz +y, z podstawa w (0, 0)."""
    t = np.linspace(0, 1, 30)
    w = width / 2 * np.sin(np.pi * t ** 0.8)
    return Polygon(np.r_[np.c_[w, t * length], np.c_[-w, t * length][::-1]]).buffer(0.35).buffer(0)


def ring(shape, n, start=0.0):
    return unary_union([affinity.rotate(shape, start + 360 * k / n, origin=(0, 0)) for k in range(n)])


class Scianka:
    """Zbiera ksztalty na trzech wysokosciach i dziury na wylot."""

    def __init__(self):
        self.low, self.mid, self.top, self.holes = [], [], [], []

    def stem(self, *pts, w=1.7, leaves=()):
        """Lodyga od dolu; leaves: (gdzie 0..1, strona, dlugosc)."""
        self.low.append(stroke(pts, w + 0.3, w - 0.2))
        c = curve(pts, 101)
        for at, sd, ln in leaves:
            i = int(at * 100)
            d = c[min(i + 2, 100)] - c[max(i - 2, 0)]
            a = np.degrees(np.arctan2(d[1], d[0])) - 90
            lf = leaf(ln, ln * 0.34)
            vein = stroke([(0, ln * 0.28), (0, ln * 0.8)], 0.9, 0.7)
            self.low.append(place(lf, *c[i], a - sd * 42))
            if ln > 11:
                self.holes.append(place(vein, *c[i], a - sd * 42))

    def grass(self, *blades):
        for x, h, dx in blades:
            self.low.append(stroke([(x, 3), (x + dx * 0.25, h * 0.55), (x + dx, h)], 2.2, 1.0))

    def daisy(self, x, y, r, n=13, rot=0.0):
        p = affinity.translate(leaf(r * 0.8, max(3.2 * r / n - 1.3, 1.5)), 0, r * 0.2)
        self.mid += [place(ring(p, n), x, y, rot), place(Point(0, 0).buffer(r * 0.42), x, y)]
        self.top.append(place(Point(0, 0).buffer(r * 0.30, 24), x, y))

    def cosmos(self, x, y, r, n=8, rot=0.0):
        a = np.pi / n * 0.74
        tip = [(r * np.sin(q) * k, r * np.cos(q) * k) for q, k in zip(np.linspace(a, -a, 7), (0.88, 0.99, 0.93, 1.0, 0.93, 0.99, 0.88))]
        p = Polygon([(-0.9, r * 0.1), (0.9, r * 0.1)] + tip).buffer(0.3)
        slit = stroke([(0, r * 0.45), (0, r * 0.78)], 0.9, 0.8)
        self.mid += [place(ring(p, n), x, y, rot), place(Point(0, 0).buffer(r * 0.34), x, y)]
        self.holes.append(place(ring(slit, n), x, y, rot))
        self.top.append(place(Point(0, 0).buffer(r * 0.22, 24), x, y))

    def poppy(self, x, y, r, rot=0.0):
        """Mak z boku: szeroki kielich z pofalowanym brzegiem."""
        edge = curve([(-1.0, 0.62), (-0.72, 0.98), (-0.38, 0.86), (0.02, 1.08), (0.4, 0.88), (0.74, 1.0), (1.0, 0.6)])
        bowl = curve([(1.0, 0.6), (0.86, 0.12), (0.42, -0.22), (0, -0.3), (-0.42, -0.22), (-0.86, 0.12), (-1.0, 0.6)])
        g = Polygon(np.vstack([edge, bowl])).buffer(0)
        cuts = [stroke(np.array(q) * r, 1.1, 0.8) for q in
                ([(-0.36, 0.62), (-0.34, 0.25), (-0.16, -0.02)], [(0.38, 0.64), (0.36, 0.25), (0.17, -0.02)],
                 [(-0.74, 0.62), (-0.68, 0.32), (-0.5, 0.1)], [(0.75, 0.62), (0.69, 0.32), (0.51, 0.1)],
                 [(0.01, 0.8), (0.0, 0.5), (0.0, 0.24)])]
        self.mid.append(place(affinity.scale(g, r, r, origin=(0, 0)), x, y, rot))
        self.holes += [place(c, x, y, rot) for c in cuts]
        self.top.append(place(Point(0, -0.2 * r).buffer(r * 0.17), x, y, rot))

    def pod(self, x, y, r=3.4, rot=0.0):
        """Makowka."""
        g = affinity.scale(Point(0, 0).buffer(r), 0.88, 1).union(box(-r * 0.75, r * 0.75, r * 0.75, r * 1.25).buffer(0.4))
        self.mid.append(place(g, x, y, rot))
        self.holes.append(place(stroke([(0, -r * 0.45), (0, r * 0.4)], 0.9), x, y, rot))

    def tulip(self, x, y, r, rot=0.0):
        side = Polygon(np.vstack([curve([(0, -1), (0.62, -0.72), (0.8, 0.05), (0.72, 1.0)]), curve([(0.72, 1.0), (0.3, 0.55), (0.02, 0.1)]), [(0, -1)]])).buffer(0)
        g = unary_union([side, affinity.scale(side, -1, 1, origin=(0, 0)),
                         Polygon(np.vstack([curve([(-0.5, 0.0), (-0.32, 0.6), (0, 1.08)]), curve([(0, 1.08), (0.32, 0.6), (0.5, 0.0)]), [(0, -0.9)]])).buffer(0)])
        self.mid.append(place(affinity.scale(g, r, r, origin=(0, 0)).buffer(0.3), x, y, rot))
        for m in (-1, 1):
            self.holes.append(place(stroke(np.array([(m * 0.5, 0.42), (m * 0.42, 0.0), (m * 0.16, -0.5)]) * r, 1.0, 0.8), x, y, rot))

    def lavender(self, x0, x1, h, n=7, w=2.7):
        c = curve([(x0, 3), ((x0 + x1) / 2 - 0.8, h * 0.5), (x1, h)], 101)
        self.low.append(stroke([(x0, 3), ((x0 + x1) / 2 - 0.8, h * 0.5), (x1, h)], 1.8, 1.3))
        for k in range(n):
            p = c[max(100 - int(k * 510 / h), 0)]
            for m in (-1, 1):
                self.mid.append(place(leaf(4.8, w), *p, -m * 38))
        self.mid.append(place(leaf(5, w), *c[99]))

    def fern(self, *pts, n=9, ln=8.0):
        c = curve(pts, 101)
        self.low.append(stroke(pts, 1.9, 1.1))
        for k in range(n):
            i = int(22 + k * 74 / n)
            d = c[min(i + 2, 100)] - c[i - 2]
            a = np.degrees(np.arctan2(d[1], d[0])) - 90
            q = ln * (1 - 0.62 * k / n)
            for m in (-1, 1):
                self.low.append(place(leaf(q, q * 0.2 + 0.4), *c[i], a - m * 55))

    def butterfly(self, x, y, s, rot=0.0):
        up = Polygon(np.vstack([curve([(0, 0.05), (0.35, 0.75), (0.95, 0.98), (1.05, 0.5), (0.7, 0.05), (0, -0.05)])])).buffer(0)
        dn = Polygon(np.vstack([curve([(0, 0.0), (0.6, -0.02), (0.82, -0.4), (0.5, -0.85), (0.15, -0.5), (0, -0.1)])])).buffer(0)
        wing = unary_union([up, dn])
        g = unary_union([wing, affinity.scale(wing, -1, 1, origin=(0, 0)), stroke([(0, 0.45), (0, -0.6)], 0.2, 0.12)])
        self.mid.append(place(affinity.scale(g, s, s, origin=(0, 0)), x, y, rot))
        for m in (-1, 1):
            hole = unary_union([place(leaf(0.52 * s, 0.26 * s), m * 0.36 * s, 0.26 * s, -m * 48), Point(m * 0.45 * s, -0.36 * s).buffer(0.13 * s)])
            self.holes.append(place(hole, x, y, rot))
        self.top.append(place(affinity.scale(Point(0, 0).buffer(1), 0.09 * s, 0.5 * s), x, y, rot))

    def layers(self):
        """(ksztalt, wysokosc) od najnizszej."""
        pole = box(0, 0, L, H)
        rama = pole.difference(box(RAMA_X, RAMA_Y, L - RAMA_X, H - RAMA_Y).buffer(-3).buffer(3))
        okno = box(RAMA_X, RAMA_Y, L - RAMA_X, H - RAMA_Y)
        holes = unary_union(self.holes).intersection(okno)
        low = unary_union(self.low + self.mid + self.top).intersection(pole).difference(holes)
        low = unary_union([low, rama]).buffer(0.25).buffer(-0.25)            # zaokragla ostre katy
        mid = unary_union(self.mid + self.top).intersection(okno).difference(holes).intersection(low)
        top = unary_union(self.top).intersection(okno).intersection(low)
        return [(low, G_LODYGA), (rama, T), (mid, G_PLATEK), (top, G_SRODEK)]


# ---------- cztery obrazki ----------
def stokrotki():
    s = Scianka()
    s.stem((30, 3), (31, 30), (26, 66), leaves=((0.3, 1, 15), (0.52, -1, 14)))
    s.stem((46, 3), (50, 26), (51, 46), leaves=((0.45, 1, 13),))
    s.stem((17, 3), (13.5, 20), (17, 36), leaves=((0.5, -1, 9),))
    s.stem((38, 3), (41, 40), (52, 74), w=1.5, leaves=((0.72, -1, 9),))
    s.daisy(25, 75, 16, 13); s.daisy(51.5, 48, 12.5, 11, 8); s.daisy(17, 39, 9.8, 9); s.daisy(54.5, 80, 10, 9, 5)
    s.grass((8, 24, -2), (23, 25, 3), (56, 30, 4), (62, 20, 3), (35, 20, -3))
    return s


def maki():
    s = Scianka()
    s.stem((34, 3), (31, 32), (37, 68), leaves=((0.26, -1, 15), (0.42, 1, 14)))
    s.stem((20, 3), (15, 26), (18.5, 43), leaves=((0.4, -1, 9),))
    s.stem((48, 3), (54, 22), (53, 36), leaves=((0.45, 1, 10),))
    s.stem((41, 3), (45, 45), (60, 69), w=1.5)
    s.stem((26, 3), (22, 45), (12, 73), w=1.5)
    s.poppy(37.5, 72, 14.5, -4); s.poppy(18.5, 46, 11, 8); s.poppy(53, 39, 11.5, -8)
    s.pod(61.5, 72.5, 3.6, -26); s.pod(11, 76.5, 3.6, 22)
    s.grass((9, 22, -2), (60, 26, 4), (30, 18, -3), (65, 17, 1))
    return s


def tulipany():
    s = Scianka()
    s.stem((36, 3), (37, 35), (35, 64)); s.stem((20, 3), (21, 25), (17, 43)); s.stem((51, 3), (50, 28), (55, 50))
    for x, ln, r in ((33, 40, 9), (40, 34, -13), (17, 27, 11), (24, 30, -10), (48, 30, 10), (55, 28, -14)):
        s.low.append(place(leaf(ln, 6.2), x, 3, r)); s.holes.append(place(stroke([(0, ln * 0.35), (0, ln * 0.75)], 1.0, 0.8), x, 3, r))
    s.tulip(35, 73, 12.5, 3); s.tulip(16.5, 51.5, 10.5, 9); s.tulip(56, 58, 10.5, -8)
    s.lavender(28, 15.5, 84); s.lavender(44, 55, 85);
    s.stem((58, 3), (62, 18), (60.5, 33), w=1.5); s.pod(60.8, 35.5, 3.4, 6)
    return s


def kosmos():
    s = Scianka()
    s.stem((38, 3), (36, 28), (45, 60), leaves=((0.35, 1, 12),))
    s.stem((24, 3), (26, 20), (21, 38), leaves=((0.45, 1, 9),))
    s.stem((36, 3), (30, 50), (19.5, 76), w=1.5)
    s.cosmos(46, 68, 15, 8, 10); s.cosmos(20.5, 42, 11.5, 8)
    s.butterfly(18.5, 79, 10, 16)
    s.fern((54, 3), (58, 25), (54, 47), n=7, ln=10)
    s.fern((13, 3), (10, 14), (12, 26), n=4, ln=6.5)
    s.grass((44, 27, 3), (31, 20, 2), (65, 24, 2))
    return s


SCIANKI = {"stokrotki": stokrotki, "maki": maki, "tulipany": tulipany, "kosmos": kosmos}


# ---------- 3D ----------
def cross(g):
    rings = []
    for p in (orient(q, 1.0) for q in ([g] if g.geom_type == "Polygon" else g.geoms) if q.geom_type == "Polygon"):
        rings += [np.array(x.coords)[:-1] for x in (p.exterior, *p.interiors)]
    return CrossSection(rings)


def prism(g, z0, z1):
    return Manifold.extrude(cross(g.simplify(0.01)), z1 - z0).translate((0, 0, z0))


def scianka(nazwa):
    """Lezy na stole gladka strona w dol; relief kwiatow idzie na zewnatrz lampionu."""
    return Manifold.batch_boolean([prism(g, 0, h) for g, h in SCIANKI[nazwa]().layers() if not g.is_empty], OpType.Add)


def kwadrat(bok, r=0.0):
    q = box(-bok / 2, -bok / 2, bok / 2, bok / 2)
    return q.buffer(-r).buffer(r, 24) if r else q


def rowek():
    """Rowek na cztery scianki."""
    return kwadrat(S + 2 * LUZ).difference(kwadrat(S - 2 * T - 2 * LUZ))


def plyta(z):
    """Plyta z faza przy stole i u gory."""
    k = kwadrat(BOK, 5)
    return Manifold.batch_hull([prism(k.buffer(-0.5), 0, 0.01), prism(k, 0.5, z - 0.8), prism(k.buffer(-0.8), z - 0.01, z)])


def podstawa():
    z = 2.0 + ROWEK
    m = plyta(z) - prism(rowek(), 2.0, z + 1)
    r = SWIECZKA_D / 2 + 0.6
    m -= prism(kwadrat(S - 2 * T - 6, 4), 2.0, z + 1)                      # wybranie, mniej filamentu
    return m + prism(Point(0, 0).buffer(r + 1.6, 64).difference(Point(0, 0).buffer(r, 64)), 1.9, z)


def gora():
    """Gora lezy na stole wierzchem w dol; kwiat z przeswitami rzuca cien na sufit."""
    z = 2.4 + ROWEK
    m = plyta(z) - prism(rowek(), 2.4, z + 1) - prism(kwadrat(S - 2 * T - 6, 4), 2.4, z + 1)
    platek = affinity.translate(leaf(19.0, 5.8), 0, 9.5)
    maly = affinity.translate(leaf(6.5, 2.0), 0, 21)
    dziura = unary_union([ring(platek, 12), ring(maly, 12, 15), Point(0, 0).buffer(1.6)]
                         + [Point(5.6 * np.cos(k), 5.6 * np.sin(k)).buffer(0.9) for k in np.arange(8) * np.pi / 4])
    return m - prism(dziura, -1, 9)


def to_trimesh(m):
    g = m.to_mesh()
    return trimesh.Trimesh(g.vert_properties[:, :3], g.tri_verts, process=True)


def zlozony():
    """Zlozony lampion, tylko do podgladu i sprawdzenia pasowania."""
    out = {"podstawa": podstawa()}
    for k, n in enumerate(SCIANKI):
        m = scianka(n).rotate((90, 0, 0)).translate((-S / 2, -S / 2 + T, 2.0))   # lico patrzy w -y
        out[n] = m.rotate((0, 0, 90 * k))
    out["gora"] = gora().rotate((180, 0, 0)).translate((0, 0, 2.0 + H + 2.4))
    return out


if __name__ == "__main__":
    dx, dy = L + 5, H + 5
    uklad = [(n, scianka(n), p) for n, p in zip(SCIANKI, ((0, 0), (dx, 0), (2 * dx, 0), (0, dy)))]
    uklad += [("podstawa", podstawa(), (dx + BOK / 2, dy + BOK / 2)), ("gora", gora(), (dx + BOK * 1.5 + 5, dy + BOK / 2))]
    scene = trimesh.Scene()
    for n, m, (x, y) in uklad:
        czesci = [q for q in m.simplify(0.003).decompose() if q.volume() > 0.05]
        assert len(czesci) == 1, f"{n}: {len(czesci)} czesci"
        t = to_trimesh(czesci[0])
        print(n, t.extents.round(1), "szczelny", t.is_watertight, "trojkaty", len(t.faces))
        scene.add_geometry(t.apply_translation((x, y, -t.bounds[0][2])), geom_name=n)
    print("stol", scene.extents.round(1))
    scene.export(OUT / "lampion.3mf")
