"""Lampion "laka noca" na swieczke LED: klosz z jednego kawalka z wycietymi kwiatami i podstawka. Wymiary w mm.

Bez kleju i bez papieru: swiatlo wychodzi przez kwiaty i rysuje je na scianach i suficie.
pip install numpy scipy shapely trimesh manifold3d lxml networkx
python lampion.py  ->  lantern_lampion.3mf (klosz i podstawka na jednym stole)
"""
from pathlib import Path
import numpy as np
import trimesh
from manifold3d import CrossSection, Manifold, OpType
from scipy.interpolate import PchipInterpolator, splev, splprep
from shapely import affinity
from shapely.geometry import Point, Polygon, box
from shapely.geometry.polygon import orient
from shapely.ops import unary_union

# ---- do zmiany ----
SWIECZKA_D = 38.0       # srednica swieczki LED
SCIANKA = 2.0           # grubosc klosza
LUZ = 0.6               # luz klosza na podstawce (na strone)
MOSTEK = 1.3            # najwezszy pasek plastiku miedzy dziurami
# -------------------
# zewnetrzny ksztalt klosza (z, promien); kopula najwyzej ok. 45 stopni, wiec bez podpor
PROFIL = [(0, 42.0), (18, 44.5), (42, 46.0), (66, 44.5), (82, 38.5), (96, 27.0), (108, 14.0), (112, 9.8)]
H = PROFIL[-1][0]
R0 = 44.0
OBWOD = 2 * np.pi * R0
OUT = Path(__file__).parent
promien = PchipInterpolator(*zip(*PROFIL))


# ---------- rysowanie ----------
def curve(pts, n=40):
    pts = np.array(pts, float)
    tck, _ = splprep(pts.T, s=0, k=min(3, len(pts) - 1))
    return np.array(splev(np.linspace(0, 1, n), tck)).T


def stroke(pts, w0, w1=None):
    w1 = w0 if w1 is None else w1
    c = curve(pts)
    discs = [Point(p).buffer(w / 2, 8) for p, w in zip(c, np.linspace(w0, w1, len(c)))]
    return unary_union([unary_union(d).convex_hull for d in zip(discs, discs[1:])])


def place(g, x, y, rot=0.0):
    return affinity.translate(affinity.rotate(g, rot, origin=(0, 0)), x, y)


def leaf(length, width):
    """Lisc wzdluz +y, z podstawa w (0, 0)."""
    t = np.linspace(0, 1, 30)
    w = width / 2 * np.sin(np.pi * t ** 0.8)
    return Polygon(np.r_[np.c_[w, t * length], np.c_[-w, t * length][::-1]]).buffer(0.3).buffer(0)


def ring(shape, n, start=0.0):
    return [affinity.rotate(shape, start + 360 * k / n, origin=(0, 0)) for k in range(n)]


def klin_platka(n, r):
    """Miejsce na jeden z n platkow, z polowa mostka po obu stronach."""
    a = np.pi / n
    return Polygon([(0, 0), (2 * r * np.sin(a), 2 * r * np.cos(a)), (0, 3 * r), (-2 * r * np.sin(a), 2 * r * np.cos(a))]).buffer(-MOSTEK / 2 - 0.02)


class Laka:
    """Dziury na rozwinietym obwodzie klosza. Pierwszenstwo ma to, co dodane wczesniej."""

    def __init__(self):
        self.dziury = []

    def add(self, *shapes):
        """Dodaje dziury, a miedzy nimi i wczesniejszymi zostawia mostek."""
        for g in shapes:
            for d in self.dziury:
                for dx in (-OBWOD, 0, OBWOD):
                    q = affinity.translate(d, dx, 0)
                    if g.distance(q) < MOSTEK:
                        g = g.difference(q.buffer(MOSTEK, 8))
            g = g.buffer(-0.45).buffer(0.45, 8)
            self.dziury += [p for p in getattr(g, "geoms", [g]) if p.area > 2.2]

    def stokrotka(self, x, y, r, n=11, rot=0.0):
        """Platki az do srodka, w srodku pelne oczko z kropka."""
        r0 = r * 0.36
        w = 2 * np.pi * (r0 + (r - r0) * 0.55) / n - MOSTEK
        self.add(place(Point(0, 0).buffer(r0 - MOSTEK - 0.2), x, y))
        self.add(*[place(q, x, y, rot) for q in ring(affinity.translate(leaf(r - r0, w), 0, r0).intersection(klin_platka(n, r)), n)])

    def kosmos(self, x, y, r, n=8, rot=0.0):
        """Szerokie platki; brzeg bez zabkow, bo te zaczynalyby sie w powietrzu."""
        a = np.pi / n
        r0 = r * 0.27
        tip = [(r * np.sin(q) * k, r * np.cos(q) * k) for q, k in zip(np.linspace(a, -a, 7), (0.84, 0.94, 0.985, 1.0, 0.985, 0.94, 0.84))]
        p = Polygon([(-r0 * np.sin(a), r0), (r0 * np.sin(a), r0)] + tip)
        self.add(place(Point(0, 0).buffer(r0 - MOSTEK * 0.8), x, y))
        self.add(*[place(q, x, y, rot) for q in ring(p.intersection(klin_platka(n, r)), n)])

    def tulipan(self, x, y, r, rot=0.0):
        mid = Polygon(np.vstack([curve([(0, -0.8), (0.4, -0.1), (0.36, 0.55), (0, 1.12)]), curve([(0, 1.12), (-0.36, 0.55), (-0.4, -0.1), (0, -0.8)])])).buffer(0)
        bok = Polygon(np.vstack([curve([(0, -1), (0.68, -0.72), (0.9, 0.05), (0.82, 1.0)]), [(0, 0.2)]])).buffer(0)
        self.add(*[place(affinity.scale(g, r * s, r, origin=(0, 0)), x, y, rot) for g, s in ((mid, 1), (bok, 1), (bok, -1))])

    def motyl(self, x, y, s, rot=0.0):
        up = Polygon(curve([(0.1, 0.1), (0.35, 0.75), (0.95, 0.98), (1.05, 0.5), (0.7, 0.1), (0.1, 0.02)])).buffer(0)
        dn = Polygon(curve([(0.1, -0.05), (0.6, -0.1), (0.82, -0.4), (0.5, -0.85), (0.2, -0.5), (0.1, -0.12)])).buffer(0)
        for m in (-1, 1):
            self.add(*[place(affinity.translate(affinity.scale(g, s * m, s, origin=(0, 0)), m * 0.5, 0), x, y, rot) for g in (up, dn)])

    def lodyga(self, *pts, w=1.7, liscie=()):
        """Lodyga od dolu; liscie: (gdzie 0..1, strona, dlugosc)."""
        c = curve(pts, 101)
        self.add(stroke(pts, w + 0.3, w))
        for at, sd, ln in liscie:
            i = int(at * 100)
            d = c[min(i + 2, 100)] - c[max(i - 2, 0)]
            self.add(place(leaf(ln, ln * 0.36), *c[i], np.degrees(np.arctan2(d[1], d[0])) - 90 - sd * 40))

    def trawa(self, *zdzbla):
        for x, h, dx in zdzbla:
            self.add(place(leaf(h, 2.8), x, 9, -dx))

    def kropki(self, *pts):
        self.add(*[Point(x, y).buffer(r) for x, y, r in pts])


def laka():
    """Dwa razy ten sam zestaw szesciu kwiatow (138 mm), na przeciwnych stronach klosza."""
    s = Laka()
    for x in (0, OBWOD / 2):
        s.stokrotka(x + 20, 57, 15.5, 12)
        s.kosmos(x + 66, 55, 14, 8, 8)
        s.tulipan(x + 43.5, 41, 9.5, 4)
        s.stokrotka(x + 112.5, 58, 14.5, 11, 6)
        s.tulipan(x + 90, 43.5, 9.5, -4)
        s.kosmos(x + 128, 31.5, 9, 7)
        s.motyl(x + 89, 68, 7.5, 14)
        s.motyl(x + 43, 66, 7, -14)
        s.tulipan(x + 6, 33.5, 5.8, 2)
        s.lodyga((x + 24, 9), (x + 25, 24), (x + 21, 40), liscie=((0.35, 1, 12), (0.55, -1, 10)))
        s.lodyga((x + 43, 9), (x + 42, 18), (x + 43, 30), liscie=((0.3, 1, 11), (0.3, -1, 9)))
        s.lodyga((x + 64, 9), (x + 63, 24), (x + 66, 38), liscie=((0.45, 1, 13), (0.35, -1, 11)))
        s.lodyga((x + 88, 9), (x + 87, 20), (x + 89, 33), liscie=((0.25, 1, 14), (0.4, -1, 13)))
        s.lodyga((x + 107, 9), (x + 108, 26), (x + 112.5, 42), liscie=((0.35, 1, 11), (0.55, -1, 12)))
        s.lodyga((x + 126.5, 9), (x + 128, 21), liscie=())
        s.lodyga((x + 6.5, 9), (x + 6, 26), liscie=((0.4, 1, 9),))
        s.trawa((x + 14.5, 13, 6), (x + 34.5, 12, -6), (x + 54, 12, 5), (x + 75.5, 14, -5), (x + 98.5, 13, 5), (x + 119, 12, -6), (x + 136.5, 12, 3))
        s.kropki((x + 1.5, 66, 1.6), (x + 131, 51, 1.7), (x + 137.5, 47, 1.2), (x + 54.5, 73, 1.3), (x + 76.5, 73, 1.3), (x + 100, 75, 1.2), (x + 32, 74, 1.4), (x + 126.5, 73, 1.6), (x + 0.5, 48, 1.4))
    return s.dziury


# ---------- 3D ----------
def cross(g):
    rings = []
    for p in (orient(q, 1.0) for q in ([g] if g.geom_type == "Polygon" else g.geoms) if q.geom_type == "Polygon"):
        rings += [np.array(x.coords)[:-1] for x in (p.exterior, *p.interiors)]
    return CrossSection(rings)


def prism(g, z0, z1):
    return Manifold.extrude(cross(g.simplify(0.01)), z1 - z0).translate((0, 0, z0))


def nawin(g):
    """Zamienia plaski ksztalt (dlugosc obwodu, wysokosc) w dziure prostopadla do osi klosza."""
    m = prism(g, 0, 1).refine_to_length(1.2)

    def w(v):
        a, r = v[:, 0] / R0, promien(np.clip(v[:, 1], 0, H)) + 3 - 9 * (1 - v[:, 2])
        return np.c_[r * np.cos(a), r * np.sin(a), v[:, 1]]

    return m.warp_batch(w)


def obrot(prof):
    return CrossSection([np.array(prof, float)]).revolve(256)


def klosz():
    z = np.linspace(0, H, 90)
    r = promien(z)
    sk = np.sqrt(1 + promien(z, 1) ** 2)                                   # rowna grubosc takze na kopule
    m = obrot(np.r_[np.c_[r, z], np.c_[r - SCIANKA * sk, z][::-1]])
    m += obrot([(38.8, 0), (42.3, 0), (43, 0.7), (43, 3.2), (42.3, 4.2), (39.8, 5.2), (39.8, 5)])   # mocniejszy dol
    dziury = [nawin(g) for g in laka()]
    # kopula: kwiat, ktory rysuje sie na suficie
    n = 12
    for k in range(n):
        x = k * OBWOD / n
        dziury.append(nawin(affinity.translate(leaf(25, 13), x, 81)))
    return m - Manifold.batch_boolean(dziury, OpType.Add)


def podstawka():
    """Kwiatek z kolnierzem w srodku klosza i gniazdem na swieczke."""
    a = np.linspace(0, 2 * np.pi, 721)[:-1]
    f = Polygon(np.c_[np.cos(a), np.sin(a)] * (45.5 + 5.5 * np.abs(np.sin(6 * a)) ** 0.7)[:, None]).buffer(-1.2).buffer(2.4).buffer(-1.2)
    m = Manifold.batch_boolean([prism(f.buffer(-0.5 + 0.25 * k), 0.25 * k, 3.0) for k in range(3)], OpType.Add)
    wn = 38.8 - LUZ
    m += obrot([(wn - 2, 2.9), (wn, 2.9), (wn, 5.0), (wn - 0.8, 6.0), (wn - 2, 6.0)])
    r = SWIECZKA_D / 2 + 0.6
    return m + obrot([(r, 2.9), (r + 1.8, 2.9), (r + 1.8, 6.0), (r + 0.6, 6.0), (r, 5.4)])


def to_trimesh(m):
    g = m.to_mesh()
    return trimesh.Trimesh(g.vert_properties[:, :3], g.tri_verts, process=True)


if __name__ == "__main__":
    scene = trimesh.Scene()
    for n, m, x in (("klosz", klosz(), -52), ("podstawka", podstawka(), 52)):
        czesci = [q for q in m.simplify(0.005).decompose() if q.volume() > 0.05]
        assert len(czesci) == 1, f"{n}: {len(czesci)} czesci"
        t = to_trimesh(czesci[0])
        print(n, t.extents.round(1), "szczelny", t.is_watertight, "trojkaty", len(t.faces))
        scene.add_geometry(t.apply_translation((x, 0, -t.bounds[0][2])), geom_name=n)
    scene.export(OUT / "lantern_lampion.3mf")
