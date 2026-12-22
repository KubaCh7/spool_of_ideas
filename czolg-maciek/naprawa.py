"""Zestaw naprawczy do pierwszej wersji czolgu (tej z okraglymi dziurkami z boku).
Zastepuje kawalki filamentu i klej: wszystko wciska sie na wcisk. Wymiary w mm.

python naprawa.py  ->  naprawa.3mf
"""
import numpy as np
import trimesh
from shapely.geometry import LineString, Point, box
from shapely.ops import unary_union

from czolg import OUT, Manifold, cyl, prism, rnd, to_trimesh

# wymiary pierwszej wersji
GNIAZDO_R, GNIAZDO_PLASKO, GNIAZDO_GL = 2.72, 2.02, 5.5    # dziura w ksztalcie D pod wiezyczka
DZIURKI = 3.675                                            # dziurki w kadlubie: od osi kolka
OS_R = 1.0                                                 # promien wszystkich dziurek


def kolek(wcisk, znak):
    """Jak stary kolek, ale z zeberkami, ktore zgniataja sie w gniezdzie. Naciecia na stopie = numer."""
    p = cyl(3.45, 3.7, 0, 0.3) + cyl(3.7, 3.7, 0.3, 5.45) + cyl(2.6, 2.6, 1, 8.5)
    d = Point(0, 0).buffer(2.55, 48).intersection(box(-9, -9, 1.85, 9))
    zebra = [Point((GNIAZDO_R + wcisk - 0.4) * np.cos(a), (GNIAZDO_R + wcisk - 0.4) * np.sin(a)).buffer(0.4, 16)
             for a in np.radians([90, 135, 180, 225, 270])]
    zebra.append(Point(GNIAZDO_PLASKO + wcisk - 0.4, 0).buffer(0.4, 16))
    p += prism(d, 8.4, 13.7) + prism(unary_union([d] + zebra), 8.4, 12.4)
    p += Manifold.batch_hull([prism(unary_union([d] + zebra), 12.39, 12.4), prism(d.buffer(-0.35), 13.69, 13.7)])
    for k in range(znak):
        a = np.radians(25 * k)
        p -= cyl(0.5, 0.5, -1, 6, 3.8 * np.cos(a), 3.8 * np.sin(a), 24)
    return p


def pret(x, y0, y1, luk, szer=1.7):
    """Lekko wygiety pret: sprezynuje w dziurce i sam nie wypada."""
    t = np.linspace(0, 1, 40)
    linia = LineString(np.c_[x + luk * np.sin(np.pi * t), y0 + (y1 - y0) * t])
    return linia.buffer(szer / 2, cap_style=2).union(Point(x, y1).buffer(szer / 2 - 0.25))


def plaski(g, h=1.6):
    """Plaska czesc ze scietymi krawedziami, zeby weszla w okragla dziurke."""
    f, w = 0.4, []
    for k in range(4):                                     # schodki co 0,1 mm
        w += [prism(g.buffer(-(f - 0.1 * k)), 0.1 * k, 0.1 * k + 0.1), prism(g.buffer(-(f - 0.1 * k)), h - 0.1 * k - 0.1, h - 0.1 * k)]
    return Manifold.batch_boolean(w + [prism(g, f, h - f)], OP_ADD)


def spinka(luk):
    """Dwa prety naraz: blokuja kolek w kadlubie."""
    return plaski(unary_union([pret(-DZIURKI, -11.5, 6.4, -luk), pret(DZIURKI, -11.5, 6.4, luk), rnd(box(-5.6, -12.6, 5.6, -11.0), 0.3)]))


def oska(luk):
    """Os lufy z lebkiem."""
    return plaski(pret(0, -7.9, 4.5, luk).union(rnd(box(-1.7, -9.1, 1.7, -7.55), 0.3)))


from manifold3d import OpType  # noqa: E402

OP_ADD = OpType.Add
CZESCI = [("kolek_1", kolek(0.05, 1), (-20, 12)), ("kolek_2", kolek(0.12, 2), (-20, 0)), ("kolek_3", kolek(0.2, 3), (-20, -12)),
          ("spinka_luzna", spinka(0.3), (0, 3)), ("spinka_ciasna", spinka(0.5), (20, 3)),
          ("oska_luzna", oska(0.2), (36, 2)), ("oska_ciasna", oska(0.35), (50, 2))]

if __name__ == "__main__":
    scene = trimesh.Scene()
    for n, m, (x, y) in CZESCI:
        cz = [q for q in m.simplify(0.003).decompose() if q.volume() > 0.05]
        assert len(cz) == 1, f"{n}: {len(cz)} czesci"
        t = to_trimesh(cz[0])
        print(n, t.extents.round(2), "szczelny", t.is_watertight)
        scene.add_geometry(t.apply_translation((x, y, -t.bounds[0][2])), geom_name=n)
    scene.export(OUT / "naprawa.3mf")
