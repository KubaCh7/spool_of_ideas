"""Stojak z kotkiem, wersja z przekladnia: krecisz jednym pokretlem po lewej, a stojak idzie w gore albo w dol i sam trzyma.
python stojak_kotek_przekladnia.py  -> ../stojak-kotek/stojak_kotek_pokretlo.3mf i ../../english/kitten-phone-stand/kitten_phone_stand_knob.3mf
Przekladnia cykloidalna w osi zawiasu: mimosrod pokretla toczy podwojne kolo (6 i 10 fal) po wiencu w walku (7 zebow) i w ramieniu nogi (11 zebow).
Jeden obrot pokretla to 21,8 stopnia. Czop mimosrodu ma duzo wiekszy promien niz mimosrod, wiec tarcie nie puszcza jej od strony nogi.
python stojak_kotek_przekladnia.py drobny  -> dodatek: samo ramie, kolo i pokretlo z wiencem 9 zebow, obrot pokretla to wtedy 13,3 stopnia. Reszta czesci pasuje bez zmian.
python stojak_kotek_przekladnia.py gladki  -> wersja bez wzorow (stojak_gladki_pokretlo.3mf); czesci pasuja do siebie nawzajem.
Uklad jak w stojak_kotek.py: x w prawo, y w gore po plycie, z do patrzacego. Wymiary w mm."""
import sys
from pathlib import Path

import numpy as np
from manifold3d import CrossSection, Manifold
from shapely import affinity
from shapely.geometry import Point, Polygon, box
from shapely.ops import unary_union

from bryly import fazowany, napis, prism, zapisz
from stojak_kotek import G, KIESZEN, POZIOMY, SK, WARGA, WSK, B, D, H, gladko, gwint, koniec, kreska, lapa, rysunek, wzdluz

TU = Path(__file__).resolve().parent
P = lambda x, y, r, n=64: Point(x, y).buffer(r, n)
R = 13.0                                   # promien walka i ramienia
RP, GN, NOGA = 11.0, 3.2, 92.0             # promien prawego ucha, grubosc i dlugosc nogi
OS = (H, -R)
MIM = .8                                   # mimosrod
ZA, RA, FA = 7, 8.0, 1.5                   # wieniec w walku: zeby, promien, promien zeba
DROBNY = "drobny" in sys.argv[1:]
GLADKI = "gladki" in sys.argv[1:]           # bez kotka, kwiatkow i lapek
ZB, RB, FB = (9, 10.3, 1.5) if DROBNY else (11, 10.3, 1.4)      # wieniec w ramieniu
LA, LB = .11, .11                          # luz na bok
CZOP, WALEK = 6.3, 3.4                     # promien czopu mimosrodu i walka pokretla
X0 = -B / 2                                # lewy koniec walka
PIASTA = 2.5                               # tyle wystaje z walka czop, na ktorym obraca sie ramie
XA, XB, XC = X0 + 4.0, X0 - PIASTA, X0 - 10.7      # dno wienca w walku, koniec piasty, zewnetrzna scianka ramienia
XW = (X0 + 14.0, X0 + 11.4)                # widelki
RK, UP = 7.4, 4.2                          # kolek z prawej, grubosc prawego ucha
PRZEL = 1 - ZA / (ZA - 1) * (ZB - 1) / ZB  # obrot ramienia na obrot pokretla (ujemny: w druga strone)


def wieniec(z, r, f, sciana):
    """Otwor z okraglymi zebami."""
    a = 2 * np.pi * np.arange(z) / z
    return P(0, 0, sciana).difference(unary_union([P(r * np.cos(t), r * np.sin(t), f, 24) for t in a]))


def fala(z, r, f, luz):
    """Kolo o z-1 falach: to, czego nie zamiecie wieniec toczacy sie wokol niego."""
    n, a = z - 1, 2 * np.pi * np.arange(z) / z
    w = []
    for t in np.linspace(0, 2 * np.pi, 240, endpoint=False):
        x, y = r * np.cos(a) - MIM * np.cos(t), r * np.sin(a) - MIM * np.sin(t)
        c, s = np.cos(t / n), np.sin(t / n)                                          # kolo obraca sie o -t/n
        w += [P(px, py, f + luz, 12) for px, py in zip(x * c - y * s, x * s + y * c)]
        # reszta fal wynika z symetrii, wiec wystarczy zamiesc i powielic
    m = unary_union(w)
    m = unary_union([affinity.rotate(m, 360 * k / n, origin=(0, 0)) for k in range(n)])
    g = P(0, 0, r).difference(m)
    return max(getattr(g, "geoms", [g]), key=lambda q: q.area).simplify(.005)


def os_x(m, x):
    """Bryla wzdluz +z -> wzdluz -x, poczatek w x. Kat w przekroju (y, z) zachowany."""
    return m.transform(np.array([[0, 0, -1, x], [0, 1, 0, 0], [1, 0, 0, 0]], float))


def na_walku(g, kat, x, gl=.6):
    """Plaski ksztalt wyciety w powierzchni walka; kat od gory w strone patrzacego."""
    return prism(g, R - gl, R + 2).rotate((kat - 90, 0, 0)).translate((x, 0, 0))


def przod():
    y, z = OS
    zew = gladko(unary_union([box(-G, -G, H, 0), box(-G, -G, 0, KIESZEN + 3.6), box(-G, KIESZEN, WARGA, KIESZEN + 3.6)]), 1.2)
    zew = zew.intersection(box(-G, -G, H, 40).buffer(-5).buffer(5, 32).union(box(-G, 5, 20, 40)))
    zew = zew.difference(box(-1.4, 3.6, .1, 8.8))
    zew = unary_union([zew, P(y, z, R, 96), box(y - 6, -G, y, 0)])
    m = wzdluz(zew, -B / 2, B / 2) + wzdluz(P(y, z, R - 2.35, 96), XB, X0 + 1)
    # w srodku: z prawej gwint kolka, dalej pusto, z lewej lozysko pokretla i wieniec; scianki pod 45 stopni (druk lewa strona do gory)
    r, c, b, a = D / 2 - .6, R - 2, WALEK + .2, B / 2 - 11
    w = Manifold.revolve(CrossSection([[(0, XA - 1), (b, XA - 1), (b, X0 + 23), (c, X0 + 23 + c - b), (c, a - c + r), (r, a), (r, B / 2 + 1), (0, B / 2 + 1)]]), 96).rotate((0, 90, 0))
    w += gwint(.2, 12).rotate((0, 90, 0)).translate((B / 2 - 11.5, 0, 0)) + Manifold.cylinder(1.21, D / 2 - .8, D / 2 + .45, 64).rotate((0, 90, 0)).translate((B / 2 - 1.2, 0, 0))
    w += wzdluz(wieniec(ZA, RA, FA, 8.5), XB - 1, XA)
    w += Manifold.cube((XW[0] - XW[1], 10.4, 40)).translate((XW[1], -5.2, -36))                     # szczelina na widelki, od tylu
    w += prism(Polygon([(XW[1] + .01, -3), (XW[1] + .01, 3), (XW[1] - 3, 0)]), -36, 4)                  # daszek, zeby druk nie wisial
    for n, kat in POZIOMY.items():
        g = napis(str(n), 3.5)
        g = affinity.translate(g, -(g.bounds[0] + g.bounds[2]) / 2, -(g.bounds[1] + g.bounds[3]) / 2)
        w += na_walku(g, WSK + kat, X0 + 5.6) + na_walku(box(-1.2, -.35, 1.9, .35), WSK + kat, X0 + .9)
    for kat in (50, 70, 90, 110):
        w += na_walku(box(-1.2, -.3, .4, .3), WSK + kat, X0 + .9)
    m -= w.translate((0, y, z))
    m -= prism(Polygon([(-13, .02), (13, .02), (14 + WARGA, WARGA + 1), (-14 - WARGA, WARGA + 1)]), KIESZEN - 1.5, 40)
    ok = Polygon([(-8, 3.4), (8, 3.4), (10, 5.4), (10, 11), (8, 13), (-8, 13), (-10, 11), (-10, 5.4)])
    m -= prism(affinity.scale(ok, 1, -1, origin=(0, 0)), -20, 1).rotate((-90, 0, 0)).trim_by_plane((0, -1, 0), -.5)
    if GLADKI:
        return m
    for x in np.array((-24, -19, -14, 14, 19, 24)) * SK:
        m -= prism(kreska([(x, 13.5), (x, 24)], 2.2), -20, 5)
    return m - prism(affinity.translate(affinity.scale(rysunek(), SK, SK, origin=(0, 0)), 0, 2), -.6, 5)


def ramie():
    """Lewe ucho nogi z wiencem i szyna, w ktora wsuwa sie plyta nogi. Os w (0, 0), noga zlozona w dol."""
    g = gladko(P(0, 0, R, 96).union(box(-66, -R, 0, -RP + GN + 2.2)), 1.0).union(P(0, 0, R, 96))
    m = wzdluz(g, XC, X0 - .3)
    m -= wzdluz(wieniec(ZB, RB, FB, 10.9), XC - 1, X0) + wzdluz(P(0, 0, 10.85, 96), XB - .2, X0)
    m -= wzdluz(box(-80, -RP - .12, -14.5, -RP + GN + .12), X0 - 6.5, X0)
    return m - na_walku(Polygon([(X0 - 1.1, 0), (X0 - 5.0, 2.3), (X0 - 5.0, -2.3)]), WSK, 0, .8)


def noga():
    """Plyta z prawym uchem; lewy brzeg wchodzi w szyne ramienia."""
    a, b = X0 - 6.3, B / 2 + .3 + UP
    m = fazowany(box(a, -NOGA, b, -14.8).buffer(-4).buffer(4, 24).union(box(a, -40, a + 9, -14.8)), -RP, -RP + GN, .4)
    k = RP * (np.sqrt(2) - 1)
    u = unary_union([P(0, 0, RP, 96), Polygon([(-34, -RP + .4), (-33.6, -RP), (k, -RP), (-34, -RP + GN - .4)])]).convex_hull
    m += wzdluz(u, B / 2 + .3, b)
    r = RK + .3
    t = r / np.sqrt(2)
    m -= wzdluz(P(0, 0, r).union(Polygon([(-t, t), (t, t), (0, 2 * t)])).intersection(box(-20, -20, 20, r + 1.4)), 0, 60)
    okno = box(-22, -.83 * NOGA, 22, -.29 * NOGA).buffer(-9).buffer(9, 24) if GLADKI else affinity.translate(lapa(2.9), 0, -.56 * NOGA)
    return m - prism(okno, -20, 5)


def kolo():
    """Podwojne kolo przekladni; stoi na wiekszym wiencu, os w (0, 0), +z w strone walka."""
    hb, ha = XB - .1 - (XC + 2.7), XA - .2 - XB
    m = prism(fala(ZB, RB, FB, LB), 0, hb) + prism(fala(ZA, RA, FA, LA), hb - .01, hb + ha)
    b = WALEK + MIM + .2
    k, h1 = CZOP + .2 - b, hb - .4 - (CZOP + .2 - b)                                   # zwezenie w calosci w duzym kole, zeby male trzymalo sie calym przekrojem
    return m - Manifold.cylinder(h1 + .01, CZOP + .2, CZOP + .2, 96).translate((0, 0, -.01)) - Manifold.cylinder(k, CZOP + .2, b, 96).translate((0, 0, h1 - .001)) - Manifold.cylinder(40, b, b, 96)


def lapka_na_galce(s):
    return Manifold() if GLADKI else prism(affinity.scale(lapa(s), -1, 1, origin=(0, 0)), -1, .6)


def pokretlo():
    """Galka, krazek w ramieniu, czop mimosrodu i walek z rowkiem na widelki. Drukuje sie na galce."""
    g = gladko(P(0, 0, R, 96).difference(unary_union([P((R + 1.9) * np.cos(t), (R + 1.9) * np.sin(t), 3.4) for t in np.linspace(0, 2 * np.pi, 8, endpoint=False)])), .8)
    h, x = 11.0, lambda v: 11.0 + v - (XC - .3)                                      # x(v): wysokosc w druku dla polozenia v
    m = fazowany(g, 0, h, 1.0) - lapka_na_galce(.85)
    m += Manifold.cylinder(x(XC + 2.5) - h + .1, 8.65, 8.65, 96).translate((0, 0, h - .1))
    # mimosrod: gruby czop w duzym kole, stozek i cienszy czop przez male kolo
    c0, r2 = x(XC + 2.4), WALEK + MIM
    c2 = x(XB - .1) - .4 - (CZOP - r2) - .25
    c1 = x(XA - .3)
    m += (Manifold.cylinder(c2 - c0, CZOP, CZOP, 96).translate((0, 0, c0)) + Manifold.cylinder(CZOP - r2, CZOP, r2, 96).translate((0, 0, c2 - .001)) + Manifold.cylinder(c1 - c2, r2, r2, 96).translate((0, 0, c2))).translate((MIM, 0, 0))
    k = x(X0 + 19.0)
    m += Manifold.cylinder(k - c1 + .1 - .8, WALEK, WALEK, 64).translate((0, 0, c1 - .1)) + Manifold.cylinder(.81, WALEK, WALEK - .8, 64).translate((0, 0, k - .81))
    a, b, r = x(XW[1]) - .1, x(XW[0]) + .1, WALEK - .9
    kr = r + .42                                                                     # plaska krawedz na jedna linie, dalej 45 stopni
    zo = Manifold.cylinder(b - a, r, r, 48) + Manifold.cylinder(WALEK - kr + .3, kr, WALEK + .3, 48).translate((0, 0, b - a - .001))
    return m - (Manifold.cylinder(b - a + WALEK - kr, 6, 6, 48) - zo).translate((0, 0, a))


def widelki():
    """Trzymaja pokretlo: wchodza od tylu walka w rowek. Lezy plasko, os pokretla w (0, 0). Uszko wystaje, zeby bylo za co zlapac."""
    r = WALEK - .9
    g = box(-4.8, -R - 1.6, 4.8, 3.4).intersection(unary_union([P(0, 0, R - .4), box(-4, -R - 1.6, 4, -6)]))
    g = g.difference(unary_union([P(0, 0, r + .22), box(-r + .1, 0, r - .1, 9), Polygon([(-r - .9, 3.5), (r + .9, 3.5), (r - .1, 1.8), (-r + .1, 1.8)])]))
    g = g.difference(unary_union([Polygon([(q * 4.9, 3.5), (q * 3.9, 3.5), (q * 4.9, 1.6)]) for q in (-1, 1)]))        # skosy na czubkach
    return fazowany(g, 0, XW[0] - XW[1] - .5, .3)


def kolek():
    h = .3 + UP + .3
    g = gladko(P(0, 0, RP, 96).difference(unary_union([P((RP + 1.9) * np.cos(t), (RP + 1.9) * np.sin(t), 3.1) for t in np.linspace(0, 2 * np.pi, 8, endpoint=False)])), .8)
    return fazowany(g, 0, 5, 1.0) - lapka_na_galce(.7) + Manifold.cylinder(h + .1, RK, RK, 96).translate((0, 0, 4.9)) + koniec(9.5).translate((0, 0, 4.9 + h))


CZESCI = ("przod", "ramie", "noga", "kolo", "pokretlo", "kolek", "widelki")


def zloz(kat, bryly=None):
    """Wszystko na miejscu dla kata nogi. Kat pokretla wynika z przelozenia."""
    y, z = OS
    b = bryly or {n: globals()[n]() for n in CZESCI}
    t = kat / PRZEL                                                                   # obrot pokretla w (y, z)
    x = lambda m, v: m.transform(np.array([[0, 0, 1, v], [1, 0, 0, 0], [0, 1, 0, 0]], float))             # os druku -> +x, (x, y) druku -> (y, z)
    na = lambda m: m.translate((0, y, z))
    q = np.radians(t)
    return {"przod": b["przod"], "ramie": na(b["ramie"].rotate((kat, 0, 0))), "noga": na(b["noga"].rotate((kat, 0, 0))),
            "kolo": na(x(b["kolo"].rotate((0, 0, -t / (ZA - 1))), XC + 2.7).translate((0, MIM * np.cos(q), MIM * np.sin(q)))),
            "pokretlo": na(x(b["pokretlo"].rotate((0, 0, t)), XC - .3 - 11)),
            "kolek": na(b["kolek"].rotate((0, -90, 0)).translate((B / 2 + .3 + UP + .3 + 5, 0, 0))),
            "widelki": na(x(b["widelki"].translate((0, 0, .25)), XW[1]))}


def na_stole():
    b = {n: globals()[n]() for n in CZESCI}
    b["przod"] = b["przod"].transform(np.array([[0, 0, -1, 0], [0, -1, 0, 0], [-1, 0, 0, B / 2]], float))
    b["ramie"] = b["ramie"].transform(np.array([[0, 0, -1, 0], [0, 1, 0, 0], [1, 0, 0, -XC]], float))
    b["noga"] = b["noga"].translate((0, 0, RP))
    return b


if __name__ == "__main__":
    if DROBNY:
        b = na_stole()
        for f, N in ((TU.parent / "stojak-kotek/dodatek_drobna_regulacja.3mf", ("ramie", "kolo", "pokretlo")), (TU.parent.parent / "english/kitten-phone-stand/fine_adjustment_add_on.3mf", ("arm", "wheel", "knob"))):
            zapisz(f, [(N[0], b["ramie"], (0, 0)), (N[1], b["kolo"], (32, 20)), (N[2], b["pokretlo"], (36, -12))])
        sys.exit()
    b = na_stole()
    M = dict(przod=(72, 0), noga=(-28, -30), ramie=(34, 14), pokretlo=(-70, 50), kolek=(-40, 50), kolo=(-10, 50), widelki=(-10, 76))
    if GLADKI:
        nazwy = "stojak_gladki_pokretlo", "plain_phone_stand_knob"
    else:
        nazwy = "stojak_kotek_pokretlo", "kitten_phone_stand_knob"
    for f, n in ((TU.parent / "stojak-kotek/widelki.3mf", "widelki"), (TU.parent.parent / "english/kitten-phone-stand/clip.3mf", "clip")):
        zapisz(f, [(n, b["widelki"], (0, 0))])
    for f, N in ((TU.parent / f"stojak-kotek/{nazwy[0]}.3mf", CZESCI), (TU.parent.parent / f"english/kitten-phone-stand/{nazwy[1]}.3mf", ("front", "arm", "leg", "wheel", "knob", "pin", "clip"))):
        zapisz(f, [(n, b[c], M[c]) for n, c in zip(N, CZESCI)])
