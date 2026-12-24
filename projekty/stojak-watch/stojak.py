"""Stojak na Apple Watch z logo i napisem WATCH, w jednym kawalku. Wymiary w mm.

Uklad: x w bok, y w tyl, z=0 stol. y=0 to srodek ladowarki.
pip install numpy shapely trimesh manifold3d matplotlib svgpathtools lxml networkx
python stojak.py [czcionka.otf]  ->  watch_stand_stojak.3mf
"""
import sys
from pathlib import Path
import numpy as np
import trimesh
from manifold3d import CrossSection, Manifold
from matplotlib.font_manager import FontProperties
from matplotlib.textpath import TextPath
from shapely import affinity
from shapely.geometry import Point, Polygon, box
from shapely.geometry.polygon import orient
from shapely.ops import unary_union
from svgpathtools import parse_path

# ---- do zmiany ----
R_LAD, GL_LAD = 14.0, 6.0      # promien i glebokosc gniazda ladowarki (28 mm)
SZER, PRZOD, TYL = 82.0, 50.0, 27.0
GRUB = 8.0                     # grubosc podstawy
NAPIS = "WATCH"
WYS_LITER, GLEB = 8.5, 1.6     # wysokosc liter i glebokosc grawerowania
# -------------------
CZCIONKA = "/usr/share/fonts/opentype/inter/Inter-Medium.otf"
KAT = np.radians(60)           # pochylenie tarczy
WYS = GRUB + 33.0              # wysokosc srodka ladowarki; tyle, zeby zapiety pasek nie dotykal podstawy
PLECY, LICO, RANT = -4.4, 1.5, 4.2   # warstwy tarczy wzdluz jej osi
R_TARCZY, SZYJA = 21.0, 30.0
OUT = Path(__file__).parent
# ksztalt jablka: Simple Icons (CC0); znak towarowy Apple Inc.
JABLKO = "M12.152 6.896c-.948 0-2.415-1.078-3.96-1.04-2.04.027-3.91 1.183-4.961 3.014-2.117 3.675-.546 9.103 1.519 12.09 1.013 1.454 2.208 3.09 3.792 3.039 1.52-.065 2.09-.987 3.935-.987 1.831 0 2.35.987 3.96.948 1.637-.026 2.676-1.48 3.676-2.948 1.156-1.688 1.636-3.325 1.662-3.415-.039-.013-3.182-1.221-3.22-4.857-.026-3.04 2.48-4.494 2.597-4.559-1.429-2.09-3.623-2.324-4.39-2.376-2-.156-3.675 1.09-4.61 1.09z M15.53 3.83c.843-1.012 1.4-2.427 1.245-3.83-1.207.052-2.662.805-3.532 1.818-.78.896-1.454 2.338-1.273 3.714 1.338.104 2.715-.688 3.559-1.701"


def prism(g, z0, z1):
    parts = []
    for p in getattr(g, "geoms", [g]):
        p = orient(p, 1.0)
        parts.append(Manifold.extrude(CrossSection([np.array(r.coords)[:-1] for r in (p.exterior, *p.interiors)]), z1 - z0))
    return Manifold.batch_boolean(parts, _ADD).translate((0, 0, z0)) if len(parts) > 1 else parts[0].translate((0, 0, z0))


from manifold3d import OpType  # noqa: E402
_ADD = OpType.Add


def squircle(a, b, n=5.0, k=240):
    t = np.linspace(0, 2 * np.pi, k, endpoint=False)
    c, s = np.cos(t), np.sin(t)
    return Polygon(np.c_[a * np.sign(c) * abs(c) ** (2 / n), b * np.sign(s) * abs(s) ** (2 / n)])


def na_tarcze(m):
    """Lokalnie: x w bok, y w gore po skosie, z na zewnatrz (do przodu)."""
    return m.rotate((np.degrees(KAT), 0, 0)).translate((0, 0, WYS))


def jablko():
    out = []
    for sub in parse_path(JABLKO).continuous_subpaths():
        pts = [seg.point(t) for seg in sub for t in np.linspace(0, 1, 16, endpoint=False)]
        out.append(Polygon([(p.real, -p.imag) for p in pts]).buffer(0))
    return unary_union(out)


def litery(czcionka):
    fp, x, out = FontProperties(fname=czcionka), 0.0, []
    for ch in NAPIS:
        g = None
        for p in sorted((Polygon(q) for q in TextPath((0, 0), ch, size=100, prop=fp).to_polygons()), key=lambda p: -p.area):
            g = p if g is None else g.symmetric_difference(p)
        para = NAPIS[NAPIS.index(ch) - 1:NAPIS.index(ch) + 1] if out else ""
        x += {"WA": -9, "AT": -7}.get(para, 6) if out else 0           # odstepy: podciecie przy skosnych literach
        out.append(affinity.translate(g, x - g.bounds[0], 0))
        x = out[-1].bounds[2]
    return unary_union(out)


def znak(czcionka=CZCIONKA):
    t = litery(czcionka)
    k = WYS_LITER / 72.7
    t = affinity.scale(t, k, k, origin=(0, 0))
    j = jablko()
    k = WYS_LITER * 1.32 / (j.bounds[3] - j.bounds[1])
    j = affinity.scale(j, k, k, origin=(0, 0))
    j = affinity.translate(j, -2.0 - j.bounds[2], WYS_LITER * -0.08 - j.bounds[1])
    g = unary_union([j, affinity.translate(t, -t.bounds[0], 0)])
    b = g.bounds
    return affinity.translate(g, -(b[0] + b[2]) / 2, -WYS_LITER / 2)


def stojak(czcionka=CZCIONKA):
    sr = (TYL - PRZOD) / 2
    obrys = affinity.translate(squircle(SZER / 2, (PRZOD + TYL) / 2), 0, sr)
    r = 3.0                                                              # zaokraglona gorna krawedz
    h = [prism(obrys.buffer(-0.6), 0, 0.01), prism(obrys, 0.6, 0.61)]
    for a in np.linspace(0, np.pi / 2, 14):
        z = GRUB - r + r * np.sin(a)
        h.append(prism(obrys.buffer(-r * (1 - np.cos(a))), z - 0.01, z))
    m = Manifold.batch_hull(h)

    dol = -(WYS - GRUB) / np.sin(KAT)                                    # tu szyja wchodzi w podstawe
    f = Point(0, 0).buffer(R_TARCZY, 96).union(box(-SZYJA / 2, dol - 6, SZYJA / 2, 0))
    f = f.buffer(12, 48).buffer(-12, 48)                                 # miekkie przejscie szyi w tarcze
    faza = 1.0
    t = prism(f.buffer(-faza), PLECY, PLECY + 0.01)
    warstwy = [(PLECY, -faza), (PLECY + faza, 0), (LICO - faza, 0), (LICO, -faza)]
    t = Manifold()
    n = 5
    for (z0, d0), (z1, d1) in zip(warstwy, warstwy[1:]):
        k = 1 if d0 == d1 else n
        for i in range(k):
            t += prism(f.buffer(d0 + (d1 - d0) * (i + .5) / k), z0 + (z1 - z0) * i / k - .001, z0 + (z1 - z0) * (i + 1) / k)
    t += Manifold.cylinder(RANT - LICO + 1, 19.2, 16.0, 160).translate((0, 0, LICO - 1))
    t = na_tarcze(t)
    t = t.trim_by_plane((0, 0, 1), 1.0)
    m += t
    # lagodne wejscie szyi w podstawe
    y0, y1 = [np.cos(KAT) * dol - n_ * np.sin(KAT) + n_ * np.cos(KAT) / np.tan(KAT) * -1 for n_ in (LICO, PLECY)]
    for h0 in np.arange(0, 4, .2):
        o = 4 - np.sqrt(16 - (4 - h0 - .1) ** 2)
        s = (h0 + .1) / np.tan(KAT)
        m += prism(box(-SZYJA / 2 + 1, y0 + s, SZYJA / 2 - 1, y1 + s).buffer(o + .01, 16), GRUB - .01 + h0, GRUB + h0 + .2)

    gn = Manifold.cylinder(GL_LAD + 1, R_LAD, R_LAD, 160).translate((0, 0, RANT - GL_LAD))
    gn += Manifold.cylinder(1.21, R_LAD - .2, R_LAD + 1, 160).translate((0, 0, RANT - 1.2 + .4))
    gn += Manifold.cylinder(20, 10.2, 10.2, 120).translate((0, 0, -12))     # wtyczka przechodzi na wylot
    gn += prism(box(-3.5, -18.5, 3.5, 0).union(Point(0, -18.5).buffer(3.5, 32)), -12, 12)   # kabel
    m -= na_tarcze(gn)
    rowek = box(-2.2, y1 + 7, 2.2, TYL + 5).union(Point(0, y1 + 7).buffer(2.2, 24))
    m -= prism(rowek, GRUB - 4, GRUB + .01)                              # rowek na kabel z tylu
    m -= prism(affinity.translate(znak(czcionka), 0, -PRZOD + 13), GRUB - GLEB, GRUB + 1)
    return m


def to_trimesh(m):
    g = m.to_mesh()
    return trimesh.Trimesh(g.vert_properties[:, :3], g.tri_verts, process=True)


if __name__ == "__main__":
    m = stojak(*sys.argv[1:2])
    assert len(m.decompose()) == 1
    t = to_trimesh(m)
    print("stojak", t.extents.round(1), "szczelna", t.is_watertight, "objetosc cm3", round(t.volume / 1000, 1))
    scene = trimesh.Scene()
    scene.add_geometry(t, geom_name="stojak")
    scene.export(OUT / "watch_stand_stojak.3mf")
