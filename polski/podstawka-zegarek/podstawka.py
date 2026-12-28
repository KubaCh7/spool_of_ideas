"""Podstawka przeciw przewracaniu pod stojak "Modern Apple Watch Charging Stand" (LemonArts). Wymiary w mm.

Jedna czesc: stojak wklada sie z gory w gniazdo wyciete pod jego punkty styku (zaokraglony przod i dwie stopy z tylu).
Gniazdo ma spadek do tylu, wiec srodek ciezkosci z zegarkiem wypada za przednia krawedzia.
Tylne stopy chwytaja dwie sprezyste blaszki: stoja od samego stolu, wiec zginaja sie wzdluz warstw i nie pekaja.
Tylko dokladka: stojaka tu nie ma, jest sam obrys miejsc styku. Uklad: x w bok, y w tyl, z=0 to stol.
Logo, napis i ksztalt podstawy bierze z ../stojak-watch/stojak.py.
pip install numpy shapely trimesh manifold3d matplotlib svgpathtools lxml networkx
python podstawka.py  ->  podstawka.3mf
"""
import sys
from pathlib import Path
import numpy as np
import trimesh
from manifold3d import CrossSection, Manifold, OpType
from shapely import affinity
from shapely.geometry import LineString, Point, Polygon, box
from shapely.geometry.polygon import orient
from shapely.ops import unary_union

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "stojak-watch"))
from stojak import prism as prism_wiele, squircle, znak  # noqa: E402

# ---- do zmiany ----
PRZOD, TYL, BOK = 57.0, 34.0, 41.0   # jak daleko siega podstawka od srodka stojaka
SPADEK = 10.0           # o ile stopni stojak odchyla sie do tylu
LUZ = 0.5               # luz stojaka w gniezdzie na strone
GLEB = 1.6              # glebokosc grawerowania
DOCISK = 0.6            # o tyle blaszki sie uginaja (mm): mniej = lzej wchodzi, 0 = nie trzymaja
# -------------------
WYS, DNO = 4.6, 1.8      # grubosc plyty i dno pod stopami
SZER = 21.0              # pol szerokosci stojaka
SCIANA = 4.0             # scianki gniazda po bokach
BLASZKA, WB = 1.4, 8.0   # grubosc i wysokosc blaszki
OUT = Path(__file__).parent


def stopy():
    """Dolna czesc stojaka z boku (y, z): luk przodu i tylna noga. Zmierzone z modelu stojaka."""
    c, r = (-11.8, 11.3), 12.0
    luk = Point(c).buffer(r, 96).intersection(box(-40, 0, 40, 40))
    n = np.array([-np.sqrt(3) / 2, .5])                                             # przednia scianka, 60 stopni
    a = np.array(c) + r * n
    sciana = Polygon([a, a + 12 * np.array([.5, np.sqrt(3) / 2]), np.array(c) + 12 * np.array([.5, np.sqrt(3) / 2]), c])
    b = np.array(c) - r * n
    srodek = Polygon([b, b + 20 * np.array([.5, np.sqrt(3) / 2]), np.array(c) + 20 * np.array([.5, np.sqrt(3) / 2]), c])
    return unary_union([luk, sciana, srodek, box(19.2, 0, 23.7, 26)])


def pochyl(g):
    """Obrot o spadek i ustawienie tak, zeby pieta stala na dnie."""
    g = affinity.rotate(g, -SPADEK, origin=(0, 0))
    return affinity.translate(g, 0, DNO + LUZ - affinity.rotate(stopy(), -SPADEK, origin=(0, 0)).bounds[1])


def cross(g):
    g = orient(g, 1.0)
    return CrossSection([np.array(r.coords)[:-1] for r in (g.exterior, *g.interiors)])


def prism(g, z0, z1):
    return Manifold.extrude(cross(g), z1 - z0).translate((0, 0, z0))


def wzdluz_x(g, x0, x1):
    """Ksztalt (y, z) wyciagniety od x0 do x1."""
    m = Manifold()
    for p in getattr(g, "geoms", [g]):
        m += Manifold.extrude(cross(p), x1 - x0).rotate((90, 0, 0)).rotate((0, 0, 90)).translate((x0, 0, 0))
    return m


def gniazdo(luz):
    """Przod: wszystko, co jest nad spodem stojaka. Stojak wchodzi z gory, wzdluz tylnej nogi."""
    q = stopy().intersection(box(-60, -5, 16, 80)).buffer(luz, 32)
    a, _, b, _ = q.bounds
    pkt = [(y, q.intersection(LineString([(y, -5), (y, 80)])).bounds[1]) for y in np.linspace(a + 1e-3, b - 1e-3, 260)]
    return pochyl(Polygon(pkt + [(b, 90), (a, 90)]).buffer(0))


def podstawka():
    obrys = affinity.translate(squircle(BOK, (PRZOD + TYL) / 2), 0, (TYL - PRZOD) / 2)
    r = 2.4                                                                # zaokraglona gorna krawedz
    h = [prism(obrys.buffer(-0.6), 0, 0.01), prism(obrys, 0.6, 0.61)]
    for a in np.linspace(0, np.pi / 2, 12):
        z = WYS - r + r * np.sin(a)
        h.append(prism(obrys.buffer(-r * (1 - np.cos(a))), z - 0.01, z))
    m = Manifold.batch_hull(h)
    # siodlo pod zaokraglony przod: warga z przodu, lagodny zjazd z tylu
    przod = gniazdo(LUZ)
    y0 = przod.bounds[0]
    szczyt = pochyl(Point(-22.0, 4.8)).y
    zjazd = pochyl(Point(-3.4, 2.4))
    s = Polygon([(y0 - 8.5, 0), (y0 - 8.5, WYS), (y0 - 2.8, szczyt), (y0 + 3, szczyt), (zjazd.x, zjazd.y), (zjazd.x + 2.5, zjazd.y), (zjazd.x + 9, WYS), (zjazd.x + 9, 0)]).buffer(-1).buffer(1, 16)
    s = s.union(box(y0 - 8.5, 0, zjazd.x + 9, WYS - .5))
    k, w = SZER + LUZ, SZER + LUZ + SCIANA
    rog = lambda a, b, r: prism(box(-w, a, w, b).buffer(-r).buffer(r, 24), 0, 40)          # zaokraglone naroza widziane z gory
    m += rog(y0 - 8.5, zjazd.x + 9, 7) ^ Manifold.batch_boolean([wzdluz_x(s.intersection(box(-90, 0, 90, z)), -w + d, w - d) for z, d in [(WYS + .4, 0)] + [(szczyt - 1.6 + 1.6 * np.sin(a), 1.6 * (1 - np.cos(a))) for a in np.linspace(0, np.pi / 2, 8)]], OpType.Add)
    # z tylu: scianka przed stopami, po bokach mocowania blaszek
    nad = lambda g: g.intersection(box(-90, 0, 90, 90))
    t0, t1 = 23.7 + .5, 23.7 + .5 + BLASZKA                                # blaszka w ukladzie stojaka
    ya, yb = pochyl(Point(14.2, 0)).x, pochyl(Point(t1 + 1.6, WB)).x
    m += rog(ya, yb + 6, 4) ^ wzdluz_x(nad(pochyl(Polygon([(14.2, -9), (15.0, WB - 1), (16, WB), (18.9, WB), (19, WB - 1), (19, -9)]))), -w, w)
    for q in (-1, 1):
        a, b = sorted((q * k, q * w))
        m += rog(ya, yb, 2.5) ^ wzdluz_x(nad(pochyl(Polygon([(18, -9), (18, WB), (t1, WB), (t1 + 1.6, WB - 1.6), (t1 + 1.6, -9)]))), a, b)
    m -= wzdluz_x(przod, -k, k)
    for d in np.arange(.2, 1.21, .2):                                      # rant prowadzi stojak do srodka
        m -= wzdluz_x(box(y0 + 1, szczyt - 1.2 + d, zjazd.x, 90), -k - d, k + d)
    # stopy; pod blaszka i za nia szczelina na wylot, zeby mogla sie uginac
    m -= wzdluz_x(pochyl(Polygon([(18.95, -LUZ), (18.95, WB - 1.2), (17.7, WB + .1), (17.7, 60), (t1 + 1.3, 60), (t1 + 1.3, -20), (23.75, -20), (23.75, -LUZ)])), -k, k)
    for q in (-1, 1):
        a, b = sorted((q * 4.4, q * (k + .5)))
        m += wzdluz_x(nad(pochyl(box(t0, -20, t1, WB))), a, b)
        for i in range(7):                                                 # garb na stope, zaokraglony, z gory skos
            h = (DOCISK + .5) * np.cos(np.radians(15 * i))
            c, e = sorted((q * 6.6 - 2.2 * np.sin(np.radians(15 * i)), q * 6.6 + 2.2 * np.sin(np.radians(15 * i))))
            if i:
                m += wzdluz_x(nad(pochyl(Polygon([(t0 + .1, -20), (t0 - h, -20), (t0 - h, WB - 2.6), (t0 + .1, WB - .4)]))), c, e)
    m -= Manifold.cube((6.4, 60, 20)).translate((-3.2, zjazd.x + 9.5, 1.6))                     # rowek na kabel
    return m - prism_wiele(affinity.translate(znak(), 0, -PRZOD + 13), WYS - GLEB, WYS + 1)


def to_trimesh(m):
    g = m.to_mesh()
    return trimesh.Trimesh(g.vert_properties[:, :3], g.tri_verts, process=True)


if __name__ == "__main__":
    m = podstawka()
    assert len(m.decompose()) == 1
    t = to_trimesh(m)
    print("podstawka", t.extents.round(1), "szczelna", t.is_watertight, round(t.volume / 1000, 1), "cm3")
    scene = trimesh.Scene()
    scene.add_geometry(t, geom_name="podstawka")
    scene.export(OUT / "podstawka.3mf")
