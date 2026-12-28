"""Organizer na polke w szafce 50 x 35 cm: stojak na zeszyty i ksiazki, dwa pojemniki wysuwane jak szuflady i jeden z tylu. Wymiary w mm.
Kazda rzecz to jedna czesc, nic sie nie sklada. python organizer_szafka.py -> ../organizer-szafka/*.3mf i ../../english/cabinet-organizer/*.3mf
Uklad: x w prawo, y w glab, z w gore."""
from pathlib import Path

import numpy as np
from manifold3d import Manifold, OpType
from shapely.geometry import Point, Polygon, box
from shapely.ops import unary_union

from bryly import prism, zapisz
from organizer_parapet import romby

TU = Path(__file__).resolve().parent
# ---- do zmiany ----
POLKA_W, POLKA_D = 500.0, 350.0        # wnetrze polki
MIEJSCA = 4                            # ile przegrod na zeszyty
H_STOJAK, H_PRZOD = 104.0, 54.0        # wysokosc stojaka z tylu i z przodu
H_POJ = 80.0                           # wysokosc pojemnikow
# -------------------
LUZ = 3.0                              # odstep miedzy czesciami i od scianek polki
SW, SD = 244.0, 238.0                  # stojak: szerokosc i glebokosc (plyta drukarki ma 256)
PW = (POLKA_W - SW - 4 * LUZ) / 2      # pojemnik: szerokosc
PD = 240.0
TW, TD = 2 * PW + LUZ, POLKA_D - PD - 2 * LUZ - 4        # pojemnik z tylu
S1, S2 = 0.87, 1.3                     # scianka na dwie i na trzy linie dyszy
YZ = lambda m, x: m.transform(np.array([[0, 0, 1, x], [1, 0, 0, 0], [0, 1, 0, 0]], float))
XZ = lambda m, y: m.transform(np.array([[1, 0, 0, 0], [0, 0, -1, y], [0, 1, 0, 0]], float))


def daszek(q, top):
    """Oczko sciete na plasko u gory dostaje daszek 45 stopni, zeby druk nie wisial."""
    x0, y0, x1, y1 = q.bounds
    if y1 < top - .05:
        return q
    r = (x1 - x0) / 2
    return q.intersection(Polygon([(x0, y0), (x1, y0), (x1, top - r), ((x0 + x1) / 2, top), (x0, top - r)])).buffer(0)


def scianka(dl, h, gr, dol=7.0, gora=6.0, bok=9.0, a=32.0, p=3.2, prof=None):
    """Kratka w ramce, w ukladzie (wzdluz, wysokosc). prof: wielokat obrysu, gdy gora jest skosna."""
    ob = prof or box(0, 0, dl, h)
    wn = ob.buffer(-gora, join_style=2).intersection(box(bok, dol, dl - bok, h))
    dz = [q.intersection(wn) for q in romby(bok, dol, dl - bok, lambda x: h, a=a, p=p, k=1.3)]
    dz = [q for q in dz if q.area > 40]
    return prism(ob.difference(unary_union(dz)), 0, gr)


def dno(w, d, gr, r=6.0, a=28.0, p=4.0):
    ob = box(0, 0, w, d).buffer(-r).buffer(r, 16)
    dz = unary_union([q for q in romby(9, 9, w - 9, lambda x: d - 9, a=a, p=p, k=1.0) if q.area > 30])
    return prism(ob.difference(dz), 0, gr), ob


def stojak():
    """Zeszyty i ksiazki stoja na dlugim boku, grzbietem do przodu; sciana z tylu usztywnia przegrody."""
    m, ob = dno(SW, SD, 1.0, 4.0)
    prof = Polygon([(0, 0), (0, H_PRZOD), (70, H_STOJAK), (SD, H_STOJAK), (SD, 0)]).buffer(-5).buffer(5, 16).union(box(0, 0, SD, 20))
    k = (SW - S2) / MIEJSCA
    L = [XZ(scianka(SW, H_STOJAK, S2), SD)]
    for i in range(MIEJSCA + 1):
        x = i * k
        L.append(YZ(scianka(SD, H_STOJAK, S2, prof=prof), x))
        c = min(max(x + S2 / 2, 4), SW - 4)                                # slupek z przodu, zeby cienka przegroda sie nie giela
        L.append(prism(box(c - 4, 0, c + 4, S2 + .4).intersection(ob), 0, H_PRZOD - 6))
        L.append(prism(box(c - 4, 0, c + 4, SD).intersection(ob), 0, 1.0))             # pelny pas pod przegroda
        if 0 < i < MIEJSCA:                                                 # skosy u nasady, na calej glebokosci przy scianie
            L.append(YZ(prism(Polygon([(SD - 14, 0), (SD, 0), (SD, 14)]), 0, 8), x + S2 / 2 - 4))
    return Manifold.batch_boolean([m] + L, OpType.Add) ^ prism(ob, 0, 200)


def pojemnik(w, d, h, uchwyt=True, przegroda=False):
    m, ob = dno(w, d, .8, 8.0, a=20, p=3.4)
    sk = prism(ob, 0, h) - prism(ob.buffer(-S1), -1, h + 1)
    dz = []
    for dl, ob_, przes in ((w, "x", (0, d)), (d, "y", (0, w))):
        pola = [daszek(q, h - 7) for q in romby(12, 7, dl - 12, lambda x: h - 7, a=25, p=2.8, k=1.3)]
        pola = [q for q in pola if q.area > 30]
        for j, t in enumerate(przes):
            q = unary_union(pola)
            if ob_ == "x" and j == 0 and uchwyt:                            # z przodu wyciecie na palce w pelnej ramce
                q = q.difference(box(w / 2 - 34, h - 32, w / 2 + 34, h))
            if q.is_empty:
                continue
            b = prism(q, 0, 4)
            dz.append(XZ(b, t + 2) if ob_ == "x" else YZ(b, t - 2))
    m += sk - Manifold.batch_boolean(dz, OpType.Add)
    if uchwyt:
        g = box(w / 2 - 28, h - 24, w / 2 + 28, h + 9).buffer(-9).buffer(9, 24)
        m -= XZ(prism(g, 0, 4), 2)
    # wzmocniony rant od srodka, pod spodem skos 45 stopni
    ra = lambda c, z0, z1: prism(ob.difference(ob.buffer(-S1 - c)), z0, z1)
    r = Manifold.batch_boolean([ra(.2 * i, h - 3 + .2 * i, h - 2.8 + .2 * i + .01) for i in range(6)] + [ra(1.1, h - 1.8, h)], OpType.Add)
    if uchwyt:
        r -= XZ(prism(box(w / 2 - 34, 0, w / 2 + 34, h + 9), 0, 5), 4)
    m += r
    if przegroda:                                                           # niska scianka w poprzek, dzieli na przod i tyl
        m += XZ(scianka(w - 1, h * .6, S1, a=25, p=2.8), d * .55).translate((.5, 0, 0)) ^ prism(ob, 0, h)
    return m


def zestaw():
    return {"stojak": stojak(), "pojemnik_1": pojemnik(PW, PD, H_POJ), "pojemnik_2": pojemnik(PW, PD, H_POJ, przegroda=True), "pojemnik_tyl": pojemnik(TW, TD, H_POJ, uchwyt=False)}


def na_polce(b):
    """Ustawienie na polce, lewy przedni rog w (0, 0)."""
    x = LUZ + SW + LUZ
    return {"stojak": b["stojak"].translate((LUZ, POLKA_D - SD - 2, 0)), "pojemnik_1": b["pojemnik_1"].translate((x, 4, 0)), "pojemnik_2": b["pojemnik_2"].translate((x + PW + LUZ, 4, 0)),
            "pojemnik_tyl": b["pojemnik_tyl"].translate((x, 4 + PD + LUZ, 0))}


if __name__ == "__main__":
    b = zestaw()
    for n, m in b.items():
        q = m.bounding_box()
        print(n, len(m.decompose()), [round(q[i + 3] - q[i], 1) for i in range(3)], round(m.volume() / 1000, 1), "cm3")
    PL, EN = TU.parent / "organizer-szafka", TU.parent.parent / "english/cabinet-organizer"
    PL.mkdir(exist_ok=True)
    EN.mkdir(exist_ok=True)
    sr = lambda m: (0, 0)
    for f, L in ((PL / "stojak_na_zeszyty.3mf", [("stojak", "stojak", (0, 0))]), (EN / "notebook_rack.3mf", [("rack", "stojak", (0, 0))]),
                 (PL / "dwa_pojemniki.3mf", [("pojemnik_1", "pojemnik_1", (-PW / 2 - 1.5, 0)), ("pojemnik_2", "pojemnik_2", (PW / 2 + 1.5, 0))]),
                 (EN / "two_bins.3mf", [("bin_1", "pojemnik_1", (-PW / 2 - 1.5, 0)), ("bin_2", "pojemnik_2", (PW / 2 + 1.5, 0))]),
                 (PL / "pojemnik_z_tylu.3mf", [("pojemnik_tyl", "pojemnik_tyl", (0, 0))]), (EN / "back_bin.3mf", [("back_bin", "pojemnik_tyl", (0, 0))])):
        zapisz(f, [(n, b[k], xy) for n, k, xy in L])
