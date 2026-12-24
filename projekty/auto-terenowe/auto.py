"""Terenowka z krecacymi sie kolami, skladana na wcisk. Wymiary w mm.

Uklad: x do przodu, y w bok, z=0 to spod nadwozia.
pip install numpy shapely trimesh manifold3d matplotlib lxml networkx
python auto.py                    ->  car_auto.3mf (bez napisu na tablicach)
python auto.py plik.3mf NAPIS     ->  z napisem na tablicach
"""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "narzedzia"))
from bryly import Manifold, Point, Polygon, affinity, box, fazowany, napis, prism, unary_union, zapisz  # noqa: E402

OS_X, OS_Z = 26.0, 4.6              # osie kol
KOLO_R, KOLO_SZ = 9.0, 8.0
OSKA_R, LUZ_OSKI = 2.8, 0.25        # oska i jej luz w tunelu na strone
WCISK = 0.15                        # o tyle zeberka w kole sa ciasniejsze niz oska
PB = 18.5                           # polowa szerokosci nadwozia
KOLO_Y = 12.6                       # wewnetrzna strona kola


def bok(g, y0, y1):
    """Profil (x, z) wyciagniety w poprzek auta."""
    return prism(g, 0, y1 - y0).rotate((90, 0, 0)).translate((0, y1, 0))


def przod(g, x0, x1):
    """Profil (y, z) wyciagniety wzdluz auta."""
    return prism(g, 0, x1 - x0).rotate((90, 0, 0)).rotate((0, 0, 90)).translate((x0, 0, 0))


def cube(x0, x1, y0, y1, z0, z1):
    return Manifold.cube((x1 - x0, y1 - y0, z1 - z0)).translate((x0, y0, z0))


def nadkole(r, x):
    k = r * .5
    return Polygon([(x - r, -1), (x - r, OS_Z + k), (x - k, OS_Z + r), (x + k, OS_Z + r), (x + r, OS_Z + k), (x + r, -1)])


def nadwozie(tekst=""):
    m = bok(Polygon([(-40, 0), (40, 0), (41, 1), (41, 15.5), (39, 17.5), (-41, 17.5), (-41, 1)]), -PB, PB)
    # kabina: przod i boki lekko pochylone
    dol, gora = box(-41, -PB + .6, 13, PB - .6), box(-39.8, -PB + 2.8, 7.5, PB - 2.8)
    m += Manifold.batch_hull([prism(dol, 17, 17.51), prism(gora.buffer(-1).buffer(1, 8), 32.4, 32.5), prism(gora.buffer(-1), 33.4, 33.5)])
    # szyby: wneki 0.9 mm rownolegle do scian
    kat = np.degrees(np.arctan2(2.2, 15))
    for s in (-1, 1):
        for x0, x1, sk in ((-37.8, -25.2, 0), (-23, -10.4, 0), (-8.2, 6.0, 3.4)):
            g = Polygon([(x0, 19.4), (x1 + sk, 19.4), (x1, 30.2), (x0, 30.2)]).buffer(-.8).buffer(.8, 6)
            w = bok(g, -.9, 3).translate((0, 0, -17.5)).rotate((kat, 0, 0)).translate((0, PB - .6, 17.5))
            m -= w if s > 0 else w.mirror((0, 1, 0))
    kp = np.degrees(np.arctan2(5.5, 16))
    m -= przod(box(-14.2, 1.8, 14.2, 13.6).buffer(-1).buffer(1, 6), -.9, 3).rotate((0, -kp, 0)).translate((13, 0, 17.5))
    kt = np.degrees(np.arctan2(1.2, 15))
    m -= przod(box(-12.5, 2, 12.5, 13).buffer(-1).buffer(1, 6), -4, .9).rotate((0, kt, 0)).translate((-41, 0, 17.5))
    # nadkola
    for x in (-OS_X, OS_X):
        for s in (-1, 1):
            a, b = sorted((s * (PB - 1), s * (PB + 2.4)))
            m += bok(nadkole(KOLO_R + 3.4, x).intersection(box(-60, 0, 60, 60)), a, b)
    for x in (-OS_X, OS_X):
        for s in (-1, 1):
            a, b = sorted((s * (KOLO_Y - .7), s * 40))
            m -= bok(nadkole(KOLO_R + 1.3, x), a, b)
    # progi miedzy kolami
    for s in (-1, 1):
        a, b = sorted((s * (PB - 1), s * (PB + 1.8)))
        m += cube(-OS_X + KOLO_R + 3.4, OS_X - KOLO_R - 3.4, a, b, 0, 2.4)
    # drzwi, klamki, maska
    for s in (-1, 1):
        for x in (-24.1, -9.3, 9.6):
            a, b = sorted((s * (PB - .5), s * (PB + 1)))
            m -= cube(x - .3, x + .3, a, b, 3.5 if x > -20 and x < 5 else 15.2, 17.0)
        for x in (-20.5, -5.7):
            a, b = sorted((s * (PB - .2), s * (PB + .7)))
            m += cube(x, x + 4, a, b, 14.2, 15.2)
    for y in (-11.5, 11.5):
        m -= cube(14.5, 39, y - .3, y + .3, 17, 19)
    m += Manifold.batch_hull([prism(box(17, -6.5, 38, 6.5), 17.4, 17.41), prism(box(18, -5.5, 37, 5.5), 18.3, 18.4)])
    # atrapa, reflektory
    m -= cube(40.1, 45, -8.5, 8.5, 7.6, 14.6)
    for y in np.arange(-7.4, 7.5, 2.96):
        m += cube(39.9, 41, y - .7, y + .7, 7.5, 14.7)
    for y in (-13.3, 13.3):
        k = Manifold.cylinder(1.2, 3.3, 3.0, 48) - Manifold.cylinder(2, 2.2, 2.4, 48).translate((0, 0, .7))
        m += k.rotate((0, 90, 0)).translate((40.9, y, 11.2))
    # zderzaki z tablicami
    zp = prism(box(40, -19, 46, 19).buffer(-1).buffer(1, 6), 0, 6.2)
    zt = prism(box(-46.5, -19, -40, 19).buffer(-1).buffer(1, 6), 0, 6.2)
    m += zp + zt
    if tekst:
        t = affinity.translate(napis(tekst, 4.2), 0, 1.0)
        assert t.bounds[2] < 17, "napis za dlugi"
        m -= przod(t, 45.3, 50)
        m -= przod(affinity.scale(t, -1, 1, origin=(0, 0)), -50, -45.8)
    # kolo zapasowe stoi na tylnym zderzaku
    z = Manifold.cylinder(4.6, 7.6, 7.6, 72) - Manifold.cylinder(2, 4.4, 5.0, 72).translate((0, 0, 3.8)) + Manifold.cylinder(5.4, 2.2, 1.8, 6)
    m += z.rotate((0, -90, 0)).translate((-40.9, 0, 6.1 + 7.5))
    for y in (-15.8, 15.8):                                                 # tylne swiatla
        m += cube(-41.7, -40.9, y - 1.3, y + 1.3, 9, 14)
    # bagaznik dachowy
    for y in (-11.5, 11.5):
        m += cube(-37, 3, y - .8, y + .8, 33.3, 35.6)
    for x in np.linspace(-36.2, 2.2, 7):
        m += cube(x - .8, x + .8, -11.5, 11.5, 33.3, 34.7)
    for x in (-OS_X, OS_X):                                                 # tunele na oski
        r = OSKA_R + LUZ_OSKI
        g = Point(x, OS_Z).buffer(r, 48).union(Polygon([(x - r * .7, OS_Z + r * .71), (x + r * .7, OS_Z + r * .71), (x + .6, OS_Z + r * 1.25), (x - .6, OS_Z + r * 1.25)]))
        m -= bok(g, -40, 40)
    return m


def kolo(z_oska):
    """Lezy zewnetrzna strona na stole."""
    g = Point(0, 0).buffer(KOLO_R, 96)
    kostki = unary_union([affinity.rotate(box(KOLO_R - .8, -.75, KOLO_R + 1, .75), 360 / 18 * i, origin=(0, 0)) for i in range(18)])
    m = fazowany(g, 0, KOLO_SZ, .8)
    m -= prism(kostki, -1, 3.4) + prism(affinity.rotate(kostki, 10, origin=(0, 0)), KOLO_SZ - 3.4, KOLO_SZ + 1)
    otwory = [affinity.rotate(Point(4.4, 0).buffer(1.15, 24), 60 * i, origin=(0, 0)) for i in range(6)]
    m -= prism(unary_union(otwory), -1, 1.4) + prism(Point(0, 0).buffer(6.9, 64).difference(Point(0, 0).buffer(6.2, 64)), -1, .8)
    if z_oska:
        dl = 2 * KOLO_Y + 6.2                                               # przechodzi przez auto i wchodzi w drugie kolo
        m += Manifold.cylinder(dl - .8 + .1, OSKA_R, OSKA_R, 64).translate((0, 0, KOLO_SZ - .1))
        m += Manifold.cylinder(.8, OSKA_R, OSKA_R - .6, 64).translate((0, 0, KOLO_SZ + dl - .8))
        return m + Manifold.cylinder(.35, OSKA_R + 1.2, OSKA_R + 1.2, 48).translate((0, 0, KOLO_SZ - .01))
    m -= Manifold.cylinder(10, OSKA_R + .12, OSKA_R + .12, 64).translate((0, 0, KOLO_SZ - 6.5))
    m -= Manifold.cylinder(.61, OSKA_R + .12, OSKA_R + .7, 64).translate((0, 0, KOLO_SZ - .6))
    for a in np.radians((45, 135, 225, 315)):
        r = OSKA_R - WCISK + .5
        m += Manifold.cylinder(5.6, .5, .5, 24).translate((r * np.cos(a), r * np.sin(a), KOLO_SZ - 6.6))
    return m


def zlozone(tekst=""):
    m = [nadwozie(tekst)]
    for x in (-OS_X, OS_X):
        m.append(kolo(True).rotate((-90, 0, 0)).translate((x, -KOLO_Y - KOLO_SZ, OS_Z)))
        m.append(kolo(False).rotate((90, 0, 0)).translate((x, KOLO_Y + KOLO_SZ, OS_Z)))
    return m


if __name__ == "__main__":
    plik = sys.argv[1] if len(sys.argv) > 1 else Path(__file__).parent / "car_auto.3mf"
    zapisz(plik, [("nadwozie", nadwozie(*sys.argv[2:3]), (0, 0))] + [(f"kolo_{'z_oska' if i % 2 else 'bez_oski'}_{i // 2 + 1}", kolo(i % 2 == 1), (-39 + 26 * i, 42)) for i in range(4)])
