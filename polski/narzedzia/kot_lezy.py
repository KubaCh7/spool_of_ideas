"""Kot chlebek, na ktorym telefon lezy: ekran do gory, lekko pochylony, dolem w lewo. Wtyczka wystaje za kota, wiec pasuje kazdy kabel.
python kot_lezy.py  -> ../kot-lezy-telefon/kot_lezy_telefon.3mf i ../../english/loaf-cat-phone-bed/loaf_cat_phone_bed.3mf
Uklad: x w strone patrzacego, y w prawo, z w gore. Wymiary w mm."""
from pathlib import Path

import numpy as np
from manifold3d import Manifold

import kot_telefon as K
from bryly import prism, zapisz
from rzezba import Rzezba

TU = Path(__file__).resolve().parent
SZER = 80.0            # miejsce na szerokosc telefonu: 71,5 i etui
KAT = 20.0             # pochylenie ekranu w strone patrzacego
PRAWA = 42.5           # tu konczy sie telefon od strony glowy
P0 = np.array([35.0, 0, 15.0])         # przednia dolna krawedz telefonu
GL = np.array([15.0, 72.5, 40.0])      # srodek glowy
q = np.radians(KAT)
W, N = np.array([-np.cos(q), 0, np.sin(q)]), np.array([np.sin(q), 0, np.cos(q)])      # w poprzek telefonu, w gore od plecow


def kot(krok=.4):
    m = Rzezba((-56, -102, -2), (54, 108, 82), krok)

    def tulow(X, Y, Z):
        c, r = (-4, -4, 14), (47, 74, 41)
        return ((np.abs((X - c[0]) / r[0]) ** 3 + np.abs((Y - c[1]) / r[1]) ** 4.5 + np.abs((Z - c[2]) / r[2]) ** 3) ** (1 / 3) - 1) * 41
    m.funkcja(tulow, (-56, -80, -2), (48, 74, 58))
    s = K.SKALA
    m.elipsa(GL, (13.5 * s, 15.5 * s, 12.5 * s), 8)
    m.elipsa((17, 72, 14), (25, 24, 22), 8)

    def wytnij(w0, w1, n0, n1, y0, y1, zaokr, k):
        c = P0 + W * (w0 + w1) / 2 + N * (n0 + n1) / 2 + np.array([0, (y0 + y1) / 2, 0])
        m.klocek(c, ((w1 - w0) / 2, (y1 - y0) / 2, (n1 - n0) / 2), zaokr, k, np.c_[W, (0, 1, 0), N], True)
    wytnij(0, SZER, 0, 90, -160, PRAWA, .8, 0)                                     # plecy telefonu leza plasko
    wytnij(-60, 4, 5.5, 90, -160, PRAWA - 1, 2, 3.0)                               # przednia krawedz nizsza niz telefon
    wytnij(SZER - 4, 150, 7.0, 90, -160, PRAWA - 1, 2, 3.0)
    wytnij(-1.8, 2, .6, 30, -66, 8, .8, .8)                                        # przyciski z boku nie sa wcisniete
    wytnij(3, 40, -4.6, 2, -9, PRAWA + 1, 2, 1.0)                                  # miejsce na wystajacy aparat
    # ogon owiniety dolem wokol zadu
    t = np.linspace(0, 1, 50)
    from scipy.interpolate import CubicSpline
    k = np.array([(-42, -58), (-30, -84), (0, -92), (30, -84), (45, -62), (47, -44)])
    c = CubicSpline(np.linspace(0, 1, len(k)), k)(t)
    m.linia([(x, y, 5.0) for x, y in c], np.interp(t, [0, .2, 1], [6.5, 6.8, 5.4]), .8)
    K.buzia(m, GL)
    m.sciana(0)
    return m.bryla(.015)


def telefon(szer=71.5, dl=149.6, gr=7.95, r=11.0):
    """Atrapa do podgladu i pomiarow: (telefon, ekran, aparat)."""
    import shapely.geometry as sg
    g = sg.box(r, PRAWA - 1 - dl + r, szer - r, PRAWA - 1 - r).buffer(r)
    U = np.c_[W, (0, 1, 0), N, P0]
    kam = sum((Manifold.cylinder(4, 7, 7, 48).translate((x, PRAWA - 1 - y, -3.4)) for x, y in ((13.5, 11.5), (13.5, 28.5))), Manifold())
    return [m.transform(U) for m in (Manifold.batch_hull([prism(g.buffer(-.8), 0, .1), prism(g, .8, gr - .8), prism(g.buffer(-.8), gr - .1, gr)]), prism(g.buffer(-2), gr - .1, gr + .12), kam)]


if __name__ == "__main__":
    k = kot()
    print([round(v, 1) for v in k.bounding_box()], round(k.volume() / 1000), "cm3")
    for f, n in ((TU.parent / "kot-lezy-telefon/kot_lezy_telefon.3mf", "kot"), (TU.parent.parent / "english/loaf-cat-phone-bed/loaf_cat_phone_bed.3mf", "cat")):
        f.parent.mkdir(exist_ok=True)
        zapisz(f, [(n, k, (0, 0))])
