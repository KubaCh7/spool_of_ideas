"""Podstawka przeciw przewracaniu pod stojak "Modern Apple Watch Charging Stand" (LemonArts). Wymiary w mm.

Tylko dokladka: stojaka tu nie ma, sa same wymiary miejsc styku. Uklad: x w bok, y w tyl, z=0 to spod stojaka.
Logo, napis i ksztalt podstawy bierze z ../stojak-watch/stojak.py.
pip install numpy shapely trimesh manifold3d matplotlib svgpathtools lxml networkx
python podstawka.py  ->  stand_base_podstawka.3mf (podstawka i poprzeczka)
"""
import sys
from pathlib import Path
import numpy as np
import trimesh
from manifold3d import CrossSection, Manifold
from shapely import affinity
from shapely.geometry import MultiPoint, Point, Polygon, box
from shapely.geometry.polygon import orient

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "stojak-watch"))
from stojak import prism as prism_wiele, squircle, znak  # noqa: E402

# ---- do zmiany ----
PRZOD, TYL, BOK = 57.0, 25.0, 41.0   # jak daleko siega podstawka od srodka stojaka
LUZ = 0.35              # luz stojaka w gniezdzie na strone
LUZ_P = 0.2             # luz poprzeczki w uszach na strone
GLEB = 1.6              # glebokosc grawerowania
# -------------------
DNO, GNIAZDO = 2.2, 3.0  # grubosc pod stojakiem i glebokosc gniazda
SZER = 21.0              # pol szerokosci stojaka
# obrys stojaka przy stole: (wysokosc, przod luku, tyl luku)
LUK = [(0, -16.8, -6.5), (0.5, -17.64, -5.7), (1, -18.45, -4.89), (1.5, -19.13, -4.21), (2, -19.73, -3.61), (3, -20.72, -2.62)]
UCHO = 4.5
P = 5.0                  # bok poprzeczki
# poprzeczka lezy na skosnej (60 stopni) wewnetrznej nodze i nie daje stojakowi przechylic sie do przodu
STYK = np.array([-1.76, 13.0])
OS = STYK + (P / 2 + 0.15) * np.array([-np.sqrt(3) / 2, 0.5])
OUT = Path(__file__).parent


def cross(g):
    g = orient(g, 1.0)
    return CrossSection([np.array(r.coords)[:-1] for r in (g.exterior, *g.interiors)])


def prism(g, z0, z1):
    return Manifold.extrude(cross(g), z1 - z0).translate((0, 0, z0))


def wzdluz_x(g, x0, x1):
    """Ksztalt (y, z) wyciagniety od x0 do x1."""
    return Manifold.extrude(cross(g), x1 - x0).rotate((90, 0, 0)).rotate((0, 0, 90)).translate((x0, 0, 0))


def rnd(g, r):
    return g.buffer(-r).buffer(r, 24)


def kwadrat(bok):
    return affinity.translate(affinity.rotate(box(-bok / 2, -bok / 2, bok / 2, bok / 2), -30, origin=(0, 0)), *OS)


def podstawka():
    obrys = affinity.translate(squircle(BOK, (PRZOD + TYL) / 2), 0, (TYL - PRZOD) / 2)
    z0, r = -DNO, 2.4                                                      # r: zaokraglona gorna krawedz
    h = [prism(obrys.buffer(-0.6), z0, z0 + 0.01), prism(obrys, z0 + 0.6, z0 + 0.61)]
    for a in np.linspace(0, np.pi / 2, 12):
        z = GNIAZDO - r + r * np.sin(a)
        h.append(prism(obrys.buffer(-r * (1 - np.cos(a))), z - 0.01, z))
    m = Manifold.batch_hull(h)
    # z tylu podstawa schodzi w dol, zeby zapiety pasek sie o nia nie opieral
    m -= wzdluz_x(Polygon([(11, GNIAZDO + 0.01), (18.5, 0), (40, 0), (40, 9), (11, 9)]), -60, 60)
    m -= prism_wiele(affinity.translate(znak(), 0, -PRZOD + 13), GNIAZDO - GLEB, GNIAZDO + 1)
    for k in (-1, 1):                                                      # uszy na poprzeczke
        a, b = sorted((k * (SZER + LUZ), k * (SZER + LUZ + UCHO)))
        ksztalt = MultiPoint(list(Point(OS).buffer(6.3, 48).exterior.coords) + [(-19, 0), (11, 0)]).convex_hull
        m += Manifold.batch_hull([wzdluz_x(ksztalt.buffer(-0.7), a, b), wzdluz_x(ksztalt, a + 0.7, b - 0.7)])
    w = SZER + LUZ
    przod, tyl = [(y0 - LUZ, z) for z, y0, _ in LUK], [(y1 + LUZ, z) for z, _, y1 in LUK]
    m -= wzdluz_x(Polygon(przod + [(przod[-1][0], 9), (tyl[-1][0], 9)] + tyl[::-1]), -w, w)
    return m - wzdluz_x(kwadrat(P + 2 * LUZ_P), -40, 40)


def poprzeczka():
    """Lezy plasko; glowka z jednej strony, z drugiej dwa garby na wcisk."""
    dl = 2 * (SZER + LUZ + UCHO) + 1.5
    g = rnd(box(-3, -5, 0, 5), 1).union(box(-1.5, -P / 2, dl - 1, P / 2)).union(Polygon([(dl - 1.01, -P / 2), (dl, -P / 2 + 0.8), (dl, P / 2 - 0.8), (dl - 1.01, P / 2)]))
    x = dl - 1.5 - UCHO / 2
    for k in (-1, 1):
        g = g.union(Polygon([(x - 1.8, k * (P / 2 - 0.1)), (x - 0.5, k * (P / 2 + 0.3)), (x + 0.5, k * (P / 2 + 0.3)), (x + 1.8, k * (P / 2 - 0.1))]))
    f = 0.4
    return prism(g.buffer(-f), 0, P) + prism(g, f, P - f)


def poprzeczka_na_miejscu(wysun=0.0):
    m = poprzeczka().translate((-(SZER + LUZ + UCHO) - wysun, 0, -P / 2))
    return m.rotate((-30, 0, 0)).translate((0, *OS))


def to_trimesh(m):
    g = m.to_mesh()
    return trimesh.Trimesh(g.vert_properties[:, :3], g.tri_verts, process=True)


if __name__ == "__main__":
    scene = trimesh.Scene()
    for n, m, y in (("podstawka", podstawka(), 0), ("poprzeczka", poprzeczka().translate((-27, 0, 0)), TYL + 14)):
        assert len(m.decompose()) == 1, n
        t = to_trimesh(m)
        print(n, t.extents.round(1), "szczelna", t.is_watertight)
        scene.add_geometry(t.apply_translation((0, y, -t.bounds[0][2])), geom_name=n)
    scene.export(OUT / "stand_base_podstawka.3mf")
