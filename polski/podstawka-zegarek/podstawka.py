"""Podstawka przeciw przewracaniu pod stojak "Modern Apple Watch Charging Stand" (LemonArts). Wymiary w mm.

Stojak zapada sie w gniazdo wyciete pod jego spod, a bolec wsuniety z boku trzyma go od gory. Bolec ma duzy luz, a gdy dojdzie
do konca, opada na podciecie i sam nie wyjdzie. Z tylu podstawka opada, zeby zapiety pasek zegarka o nia nie zahaczal.
Tylko dokladka: stojaka tu nie ma, jest sam obrys. Uklad: x w bok, y w tyl, z=0 to stol.
Logo, napis i ksztalt podstawy bierze z ../stojak-watch/stojak.py.
pip install numpy shapely trimesh manifold3d matplotlib svgpathtools lxml networkx
python podstawka.py  ->  podstawka.3mf (podstawka i bolec)
"""
import sys
from pathlib import Path
import numpy as np
import trimesh
from manifold3d import CrossSection, Manifold
from shapely import affinity
from shapely.geometry import LineString, Point, Polygon, box
from shapely.geometry.polygon import orient
from shapely.ops import unary_union

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "stojak-watch"))
from stojak import prism as prism_wiele, squircle, znak  # noqa: E402

# ---- do zmiany ----
PRZOD, TYL, BOK = 53.0, 33.0, 41.0   # jak daleko siega podstawka od srodka stojaka
WYS = 15.0              # wysokosc; stojak zapada sie o WYS - DNO
LUZ = 0.5               # luz stojaka w gniezdzie na strone
LUZ_B = 0.4             # luz bolca w otworach na strone
GLEB = 1.6              # glebokosc grawerowania
# -------------------
DNO = 2.0                # grubosc pod stojakiem
SZER = 21.0              # pol szerokosci stojaka
RB, FB = 2.8, 0.5        # promien bolca i sciecie, na ktorym lezy w druku
XG, XK = 31.0, 28.5      # wneka na lebek z prawej, koniec bolca z lewej
OPAD = 0.6               # o tyle bolec opada na koncu i zaczepia o scianke
OSB = (-11.8, DNO + 3.5 + 0.3 + RB)   # os bolca na miejscu (y, z); 3,5 to wierzch luku stojaka od srodka
OUT = Path(__file__).parent


def spod():
    """Dolna czesc stojaka z boku (y, z): luk przodu, srodkowa i tylna noga. Zmierzone z modelu stojaka."""
    c, r = np.array([-11.8, 11.3]), 12.0
    luk = Point(c).buffer(r, 96).intersection(box(-40, 0, 40, 40))
    n, k = np.array([-np.sqrt(3) / 2, .5]), 22 * np.array([.5, np.sqrt(3) / 2])
    boki = [Polygon([c + q * r * n, c + q * r * n + k, c + k, c]) for q in (1, -1)]
    return affinity.translate(unary_union([luk, *boki, box(19.2, 0, 23.7, 30)]), 0, DNO)


def cross(g):
    g = orient(g, 1.0)
    return CrossSection([np.array(r.coords)[:-1] for r in (g.exterior, *g.interiors)])


def prism(g, z0, z1):
    return Manifold.extrude(cross(g), z1 - z0).translate((0, 0, z0))


def wzdluz_x(g, x0, x1):
    """Ksztalt (y, z) wyciagniety od x0 do x1."""
    return Manifold.extrude(cross(g), x1 - x0).rotate((90, 0, 0)).rotate((0, 0, 90)).translate((x0, 0, 0))


def gniazdo(luz):
    """Wszystko, co jest nad spodem stojaka: dlatego wchodzi prosto z gory."""
    out = []
    for y0, y1 in ((-60, 16), (16, 60)):
        q = spod().intersection(box(y0, -5, y1, 80)).buffer(luz, 32)
        q = q.intersection(box(y0, DNO, y1, 90))                          # stoi prosto na dnie
        a, _, b, _ = q.bounds
        b = min(b, 4.5) if y0 < 0 else b                                   # dalej w tyl srodkowa noga jest juz nad podstawka
        pkt = [(y, q.intersection(LineString([(y, -5), (y, 90)])).bounds[1]) for y in np.linspace(a + 1e-3, b - 1e-3, 240)]
        out.append(Polygon(pkt + [(b, 90), (a, 90)]).buffer(0))
    return out


def przekroj_bolca(d=0.0):
    """Przekroj (y, z) wokol osi; splaszczony od gory, bo na tym boku lezy w druku."""
    return Point(0, 0).buffer(RB + d, 48).intersection(box(-9, -9, 9, RB - FB + d))


def otwor(z0, z1):
    """Otwor na bolec, ktorego os moze byc na wysokosci od z0 do z1; daszek 45 stopni, zeby druk nie wisial."""
    y, r = OSB[0], RB + LUZ_B
    g = unary_union([Point(y, z).buffer(r, 48) for z in np.linspace(z0, z1, 5)])
    t = r / np.sqrt(2)
    gora = z1 + RB - FB + LUZ_B
    return unary_union([g.intersection(box(-60, 0, 60, gora)), Polygon([(y - t, z1 + t), (y + t, z1 + t), (y, z1 + 2 * t)]).intersection(box(-60, 0, 60, gora + .5))]).buffer(0)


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
    m -= wzdluz_x(otwor(OSB[1] + OPAD, OSB[1] + OPAD + .1), 0, 60)                     # z prawej bolec wchodzi wyzej i opada
    m -= wzdluz_x(otwor(OSB[1] - .1, OSB[1] + OPAD), -XK - .8, 0)
    wn = Point(OSB[0], OSB[1]).buffer(8.6, 48)
    m -= wzdluz_x(unary_union([wn, box(OSB[0] - 8.6, OSB[1], OSB[0] + 8.6, 40)]).intersection(box(-60, 1.6, 60, 40)), XG, 60)      # wneka na lebek
    m -= prism(unary_union([box(-3.4, 2, 3.4, 60)]), 0, 40).trim_by_plane((0, 0, 1), 3.4) ^ wzdluz_x(Polygon([(2, 11), (18, 5), (60, 3.4), (60, 40), (2, 40)]), -10, 10)      # rowek na kabel
    return m - prism_wiele(affinity.translate(znak(), 0, -36.5), WYS - GLEB, WYS + 1)


def bolec():
    """Na miejscu: os wzdluz x. Lebek z prawej, pod scianka podciecie, na ktore opada."""
    p = przekroj_bolca()
    m = wzdluz_x(p, -XK + 3, XG + 1)
    m += Manifold.batch_hull([wzdluz_x(p, -XK + 2.99, -XK + 3), wzdluz_x(affinity.scale(p, .55, .55, origin=(0, 0)), -XK, -XK + .01)])
    m -= wzdluz_x(box(-9, -9, 9, -RB + OPAD + .2), SZER + LUZ - .5, XG)
    g = Point(0, 0).buffer(6.4, 64).intersection(box(-9, -9, 9, RB - FB))
    leb = Manifold.batch_hull([wzdluz_x(g.buffer(-d), XG + .3 + x, XG + .31 + x) for x, d in ((0, .6), (.6, 0), (5.4, 0), (6.2, .8))])
    return m + leb


def na_miejscu(wysun=0.0, z=0.0):
    return bolec().translate((wysun, OSB[0], OSB[1] + z))


def bolec_na_stole():
    m = bolec().rotate((180, 0, 0))
    return m.translate((0, 0, -m.bounding_box()[2]))


def to_trimesh(m):
    g = m.to_mesh()
    return trimesh.Trimesh(g.vert_properties[:, :3], g.tri_verts, process=True)


if __name__ == "__main__":
    scene = trimesh.Scene()
    for n, m, y in (("podstawka", podstawka(), 0), ("bolec", bolec_na_stole(), TYL + 13)):
        assert len(m.decompose()) == 1, n
        t = to_trimesh(m)
        print(n, t.extents.round(1), "szczelna", t.is_watertight, round(t.volume / 1000, 1), "cm3")
        scene.add_geometry(t.apply_translation((0, y, 0)), geom_name=n)
    scene.export(OUT / "podstawka.3mf")
