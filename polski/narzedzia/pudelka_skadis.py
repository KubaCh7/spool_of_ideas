"""Haki na pudelka (iPhone, Watch, AirPods, MacBook) na tablice IKEA SKADIS: otwory 5 x 15 mm, co 40 mm, rzedy co 20 mm z przesunieciem 20.

Kazde pudelko stoi na dwoch hakach drukowanych na plask (warstwy ida wzdluz sily, bez podpor).
Przekroj: y od tablicy do przodu (tablica to -5..0), z w gore. python pudelka_skadis.py -> ../pudelka-skadis/haki_skadis.3mf"""
from pathlib import Path
import numpy as np
from bryly import Polygon, prism, zapisz

TABL, LUZ = 5.0, .5                  # grubosc tablicy, luz za nia
HAK = 4.2                            # szerokosc zeba w otworze 5 mm
SZYJA, OPAD = 5.5, 6.5               # wysokosc szyjki i ile zab zachodzi za tablice: razem 12, bo otwor ma okragle konce
SKOS = .05                           # dno opada do tylu, wiec pudelko samo opiera sie o tablice
SZ, GR, WYS = 22.0, 4.0, 14.0        # spod szyjki nad dnem, grubosc plecow, wysokosc noska
SZER = 6.0                           # szerokosc haka
MIEJSCE = {"iphone": 36, "watch": 45, "airpods": 56, "pudelko": 60}     # na grubosc pudelka
MACBOOK = 90
gladko = lambda p, r=.7: p.buffer(-r).buffer(2 * r).buffer(-r)


def zab(z=0.0):
    """Czesc, ktora wchodzi w otwor: szyjka i zab za tablica. Spod szyjki na wysokosci z."""
    t = -TABL - LUZ
    return Polygon([(.5, z), (t, z), (t, z - OPAD), (t - 2.6, z - OPAD), (t - 4.2, z - OPAD + 2), (t - 4.2, z + SZYJA - 2), (t - 2.2, z + SZYJA), (.5, z + SZYJA)])


def hak(g):
    y1, e = GR + g, SKOS * g
    p = Polygon([(0, -6), (GR + 2, -6), (y1 + 3, e - 3.2), (y1 + 3, e + WYS), (y1, e + WYS), (y1, e), (GR, 0), (GR, SZ + SZYJA + 2), (0, SZ + SZYJA + 2)])
    return prism(gladko(p), 0, SZER) + prism(zab(SZ), 0, HAK)


def ramie_macbook():
    """Kratownica z dwoma zebami, potrzebne dwa."""
    g, gr, gora = MACBOOK, 5.0, 19.5
    y1, e = gr + g, gora + SKOS * g
    p = Polygon([(0, -50), (gr, -50), (gr, -20), (y1 + 4, e - 6), (y1 + 4, e + 15), (y1, e + 15), (y1, e), (gr, gora), (gr, gora + 4), (0, gora + 4)])
    n = lambda y: -20 + (e - 6 + 20) * (y - gr) / (g + 4) + 5.2             # gora dolnego preta
    t = lambda y: gora + SKOS * (y - gr) - 4.2                             # dol gornego preta
    okna = [Polygon([(gr + 1.5, n(gr + 1.5)), (gr + 1.5, t(gr + 1.5)), (31, t(31)), (31, n(31))]), Polygon([(35, n(35)), (35, t(35)), (75, t(75)), (75, n(75))])]
    p = gladko(p)
    for o in okna:
        p = p.difference(o.buffer(-1).buffer(1))
    return prism(p, 0, 8) + prism(zab(), 0, HAK) + prism(zab(-40), 0, HAK)


def wieszak():
    """Haczyk na karte."""
    p = Polygon([(0, -12), (3.2, -12), (3.2, 0), (24, 2), (28, 7.5), (25.5, 9), (22.5, 5), (3.2, 5), (3.2, 8), (0, 8)])
    return prism(gladko(p, .5), 0, SZER) + prism(zab(), 0, HAK)


STOL = {                               # srodek x, y, obrot: wszystko na jednym stole, odstepy 4 mm
    "ramie_lewe": (54.3, 44.5, 0), "ramie_prawe": (75.3, 44.5, 180), "haczyk_na_karte": (132.8, 10.4, 180),
    "pudelko_hak_1": (167.3, 17.8, 180), "pudelko_hak_2": (176.3, 41.8, 180), "airpods_hak_1": (189.3, 65.8, 180),
    "airpods_hak_2": (111.3, 83.8, 180), "watch_hak_1": (204.8, 89.8, 180), "watch_hak_2": (39.8, 92.8, 0),
    "iphone_hak_1": (26.4, 104.8, 180), "iphone_hak_2": (131.3, 107.8, 180), "iphone_hak_3": (74.3, 119.8, 0),
    "iphone_hak_4": (173.3, 125.8, 0), "iphone_hak_5": (191.3, 128.8, 180), "iphone_hak_6": (53.4, 131.8, 180),
}


def czesc(n):
    if n.startswith("ramie"):
        return ramie_macbook()
    return wieszak() if n == "haczyk_na_karte" else hak(MIEJSCE[n.split("_")[0]])


if __name__ == "__main__":
    zapisz(Path(__file__).resolve().parent.parent / "pudelka-skadis" / "haki_skadis.3mf",
           [(n, czesc(n).rotate((0, 0, r)), (x, y)) for n, (x, y, r) in STOL.items()])
