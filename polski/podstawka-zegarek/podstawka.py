"""Podstawka przeciw przewracaniu pod stojak "Modern Apple Watch Charging Stand" (LemonArts). Wymiary w mm.

Stojak zapada sie w gniazdo wyciete pod jego spod, a plaskie widelki wsuniete z prawej trzymaja go od gory.
Konce widelek klikaja za lewa scianka; zeby je wyjac, sciska sie je palcami. Drukuja sie na plask, wiec zginaja sie wzdluz warstw. Z tylu podstawka opada, zeby zapiety pasek zegarka o nia nie zahaczal.
Tylko dokladka: stojaka tu nie ma, jest sam obrys. Uklad: x w bok, y w tyl, z=0 to stol.
Logo, napis i ksztalt podstawy bierze z ../stojak-watch/stojak.py.
pip install numpy shapely trimesh manifold3d matplotlib svgpathtools lxml networkx
python podstawka.py  ->  podstawka.3mf (podstawka i widelki)
"""
import sys
from pathlib import Path
import numpy as np
import trimesh
from manifold3d import CrossSection, Manifold
from shapely import affinity
from shapely.geometry import Point, Polygon, box
from shapely.geometry.polygon import orient
from shapely.ops import unary_union

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "stojak-watch"))
from stojak import prism as prism_wiele, squircle, znak  # noqa: E402

# ---- do zmiany ----
PRZOD, TYL, BOK = 53.0, 33.0, 41.0   # jak daleko siega podstawka od srodka stojaka
WYS = 15.0              # wysokosc; stojak zapada sie o WYS - DNO
LUZ = 0.35              # luz stojaka w gniezdzie na strone
LUZ_W = 0.25            # luz widelek w szczelinach na strone
GLEB = 1.6              # glebokosc grawerowania
# -------------------
DNO = 2.0                # grubosc pod stojakiem
SZER = 21.0              # pol szerokosci stojaka
WX = 31.0                # tu koncza sie scianki: z prawej lebek, z lewej zaczepy
WS, WG, ZAB = 5.0, 3.2, 0.9          # pol szerokosci widelek, grubosc, zaczep
OSW = -11.65             # srodek luku stojaka (y)
WZ = DNO + 11.3 - np.sqrt((7.7 - 0.05) ** 2 - WS ** 2)      # spod widelek: krawedzie tuz nad wnetrzem luku
OUT = Path(__file__).parent


# spod stojaka z boku (y, z), zmierzony z modelu po calej szerokosci: luk przodu przechodzacy w srodkowa noge, i tylna noga
PRZOD_S = [(-23.74, 10.82), (-23.59, 9.1), (-23.29, 7.72), (-22.76, 6.23), (-22.24, 5.15), (-21.41, 3.86), (-20.5, 2.76), (-19.45, 1.76), (-18.17, 0.82), (-16.66, 0),
           (-6.64, 0), (-5.29, 0.74), (-3.93, 1.73), (-2.88, 2.72), (-1.9, 3.9), (-1.22, 4.95), (6.32, 18)]
TYL_S = (19.24, 23.74)


def cross(g):
    g = orient(g, 1.0)
    return CrossSection([np.array(r.coords)[:-1] for r in (g.exterior, *g.interiors)])


def prism(g, z0, z1):
    return Manifold.extrude(cross(g), z1 - z0).translate((0, 0, z0))


def wzdluz_x(g, x0, x1):
    """Ksztalt (y, z) wyciagniety od x0 do x1."""
    return Manifold.extrude(cross(g), x1 - x0).rotate((90, 0, 0)).rotate((0, 0, 90)).translate((x0, 0, 0))


def gniazdo(luz):
    """Wszystko, co jest nad spodem stojaka: dlatego wchodzi prosto z gory. Luz jest rowny z kazdej strony, a stoi prosto na dnie."""
    przod = Polygon(PRZOD_S + [(6.32, 60), (-23.74, 60)]).buffer(luz, 32)
    tyl = box(TYL_S[0], 0, TYL_S[1], 60).buffer(luz, join_style=2)
    return [affinity.translate(g.intersection(box(-60, 0, 60, 40)), 0, DNO) for g in (przod, tyl)]


def podstawka():
    a, b = BOK, (PRZOD + TYL) / 2
    r, h = 9.0, [prism(affinity.translate(squircle(a - .6, b - .6), 0, (TYL - PRZOD) / 2), 0, .01)]
    for t in np.linspace(0, np.pi / 2, 24):                                # poduszka: szeroko zaokraglony wierzch
        z, d = WYS - r + r * np.sin(t), r * (1 - np.cos(t))
        h.append(prism(affinity.translate(squircle(a - d, b - d), 0, (TYL - PRZOD) / 2), z - .01, z))
    m = Manifold.batch_hull(h + [prism(affinity.translate(squircle(a, b), 0, (TYL - PRZOD) / 2), .6, .61)])
    bok = Polygon([(-90, -1), (-90, WYS + 1), (-3, WYS + 1), (-3, WYS), (1, WYS), (22, 6.6), (60, 4.6), (60, -1)])
    m ^= wzdluz_x(bok.buffer(-3, 32).buffer(3, 32), -60, 60)               # spadek do tylu, pod pasek
    k = SZER + LUZ
    for g in gniazdo(LUZ):
        m -= wzdluz_x(g, -k, k)
    for d in np.arange(.2, 1.01, .2):                                      # fazka na gorze prowadzi stojak do srodka
        m -= prism(box(-k - d, -24.3 - d, k + d, 4), WYS - 1 + d, 40)
    w, g = WS + LUZ_W, WZ + WG + LUZ_W + .05                               # szczeliny na wylot, gorne rogi sciete pod 45 stopni
    m -= wzdluz_x(affinity.translate(Polygon([(-w, WZ - LUZ_W), (w, WZ - LUZ_W), (w, g), (w - 1.2, g + 1.2), (1.2 - w, g + 1.2), (-w, g)]), OSW, 0), -60, 60)
    wn = unary_union([Point(OSW, WZ + 1.6).buffer(9.0, 48), box(OSW - 9.0, WZ + 1.6, OSW + 9.0, 40)]).intersection(box(-60, 1.6, 60, 40))
    m -= wzdluz_x(wn, WX, 60) + wzdluz_x(wn, -60, -WX)                     # wneki: z prawej lebek, z lewej miejsce na palce
    m -= prism(unary_union([box(-3.4, 2, 3.4, 60)]), 0, 40).trim_by_plane((0, 0, 1), 3.4) ^ wzdluz_x(Polygon([(2, 11), (18, 5), (60, 3.4), (60, 40), (2, 40)]), -10, 10)      # rowek na kabel
    return m - prism_wiele(affinity.translate(znak(), 0, -36.5), WYS - GLEB, WYS + 1)


def widelki():
    """Leza plasko: x wzdluz, lebek z prawej, dwa zeby z zaczepami na koncu z lewej."""
    x1 = -WX - .25                                                         # za ta linia zaczepy trzymaja scianke
    zab = Polygon([(WX, 1.7), (x1 - 4.2, 1.7), (x1 - 4.2, WS - 1.0), (x1 - 3.2, WS - .4), (x1 - .9, WS + ZAB), (x1, WS + ZAB), (x1, WS), (WX, WS)])
    leb = box(WX + .1, -8, WX + 8, 8).buffer(-1.5).buffer(1.5, 16).union(box(WX - 6, -WS, WX + 1, WS))
    g = unary_union([zab, affinity.scale(zab, 1, -1, origin=(0, 0)), leb])
    g = g.difference(Point(WX - 6, 0).buffer(1.7, 24))                     # zaokraglone dno miedzy zebami, zeby nie pekalo
    m = prism(g, .3, WG - .3) + prism(g.buffer(-.3), 0, .31) + prism(g.buffer(-.3), WG - .31, WG)
    for x in (WX + 3, WX + 5, WX + 7):                                     # karby pod palce
        m -= prism(box(x - .4, -6, x + .4, 6), WG - .6, WG + 1)
    return m


def na_miejscu(wysun=0.0, z=0.0):
    return widelki().translate((wysun, OSW, WZ + z))


def to_trimesh(m):
    g = m.to_mesh()
    return trimesh.Trimesh(g.vert_properties[:, :3], g.tri_verts, process=True)


if __name__ == "__main__":
    scene = trimesh.Scene()
    for n, m, y in (("podstawka", podstawka(), 0), ("widelki", widelki(), TYL + 14)):
        assert len(m.decompose()) == 1, n
        t = to_trimesh(m)
        print(n, t.extents.round(1), "szczelna", t.is_watertight, round(t.volume / 1000, 1), "cm3")
        scene.add_geometry(t.apply_translation((0, y, 0)), geom_name=n)
    scene.export(OUT / "podstawka.3mf")
