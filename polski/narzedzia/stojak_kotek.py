"""Skladany stojak na telefon z kotkiem. Kat ustawia sie plynnie, a pokretlo klinuje noge na stozku. Bez kleju, bez podpor.
python stojak_kotek.py  -> ../stojak-kotek/stojak_kotek.3mf i ../../english/kitten-phone-stand/kitten_phone_stand.3mf
Uklad stojaka: x w prawo, y w gore po plycie, z do patrzacego; y=0 to polka pod telefonem, z=0 to plecy telefonu. Wymiary w mm."""
from pathlib import Path

import numpy as np
from manifold3d import CrossSection, Manifold
from scipy.interpolate import splev, splprep
from shapely import affinity
from shapely.geometry import LineString, Point, Polygon, box
from shapely.ops import unary_union

from bryly import fazowany, napis, prism, skret, zapisz

TU = Path(__file__).resolve().parent
# ---- do zmiany ----
B = 70.0               # szerokosc przodu
KIESZEN = 15.0         # miejsce na grubosc telefonu z etui
WARGA = 6.5            # wysokosc haczykow przed ekranem
H = 96.0               # wysokosc osi zawiasu nad polka
NOGA = 92.0            # dlugosc nogi od osi
# -------------------
G, GN = 3.2, 3.2       # grubosc przodu i nogi
R = 12.0               # promien walka zawiasu
SK = B / 78            # skala rysunku
D, SKOK, E = 11.0, 3.0, .7       # gwint: gruby, zeby starczyl jeden obrot
RS, HS, SS = 9.8, 2.4, np.tan(np.radians(25))            # stozek: promien u podstawy, wysokosc, pochylenie (25 stopni od osi)
POZIOMY = {0: 0, 1: 40, 2: 60, 3: 80, 4: 100, 5: 120}    # cyfra: kat miedzy przodem a noga
UP, UL = 6.0, 4.2      # ucho ze stozkiem (prawe) i ucho na kolku (lewe)
LUZ = 2.8              # z lewej: tyle miejsca, zeby noga weszla na stozek
XL, XP = -B / 2 - LUZ, B / 2 + .5                        # wewnetrzne scianki uszu
WSK = -40              # gdzie na uchu jest strzalka (stopnie od gory w strone patrzacego, noga zlozona)
RK = 7.4               # promien kolka
OS = (H, -R)           # os zawiasu w (y, z)
P = lambda x, y, r, n=48: Point(x, y).buffer(r, n)
gladko = lambda g, r: g.buffer(r, 16).buffer(-2 * r, 16).buffer(r, 16)


def wzdluz(g, x0, x1):
    """Ksztalt (y, z) wyciagniety wzdluz x."""
    return prism(g, x0, x1).transform(np.array([[0, 0, 1, 0], [1, 0, 0, 0], [0, 1, 0, 0]], float))


def krzywa(pkt, n=160):
    p = np.array(pkt + pkt[:1], float)
    t, _ = splprep(p.T, s=0, per=1)
    return Polygon(np.array(splev(np.linspace(0, 1, n), t)).T).buffer(0)


def kreska(pkt, w):
    p = np.array(pkt, float)
    if len(p) > 2:
        t, _ = splprep(p.T, s=0, k=min(3, len(p) - 1))
        p = np.array(splev(np.linspace(0, 1, 50), t)).T
    return LineString(p).buffer(w / 2, 12)


def el(x, y, a, b, k=0):
    return affinity.translate(affinity.rotate(affinity.scale(P(0, 0, 1), a, b), k, origin=(0, 0)), x, y)


def kwiatek(x, y, r, n=5, faza=0.0):
    pl = [affinity.translate(affinity.rotate(el(r * .62, 0, r * .4, r * .27), 360 * i / n + faza, origin=(0, 0)), x, y) for i in range(n)]
    return unary_union(pl).difference(P(x, y, r * .24))


def motyl(x, y, s, k):
    g = unary_union([el(-2.3, 1.7, 2.5, 1.7, 40), el(2.3, 1.7, 2.5, 1.7, 140), el(-1.7, -1.5, 1.7, 1.2, -40), el(1.7, -1.5, 1.7, 1.2, 220)])
    g = g.difference(kreska([(0, -2.6), (0, 2.4)], 1.5)).union(kreska([(0, -2.4), (0, 2.0)], .7))
    g = g.union(kreska([(0, 1.8), (-1.3, 4.6)], .55)).union(kreska([(0, 1.8), (1.3, 4.6)], .55))
    return affinity.translate(affinity.rotate(affinity.scale(g, s, s, origin=(0, 0)), k, origin=(0, 0)), x, y)


def rysunek():
    """Wlasny rysunek: kotek wacha stokrotke. Zwraca ksztalt do wglebienia."""
    glowa = el(11.5, 68, 13.4, 11.2)
    uszy = [Polygon([(1.2, 73), (1.6, 86.5), (11, 78.6)]), Polygon([(13, 78.8), (22.6, 86), (23.8, 71)])]
    tulow = krzywa([(6, 60), (4.2, 50), (3.4, 41), (4.6, 36), (13, 35), (22, 35), (26.2, 39.5), (25.4, 48), (20.8, 56), (17, 61)])
    ogon = kreska([(23, 38), (29.5, 37), (33, 42), (31.2, 48.5), (33.6, 53)], 4.4)
    kot = gladko(unary_union([glowa, tulow, *uszy]), .9).union(gladko(ogon, .5))
    kot = kot.difference(kreska([(24.9, 49.5), (26.9, 43), (24.6, 38.6)], .8))            # szpara miedzy ogonem a zadem
    wyp = [affinity.scale(uszy[0], .5, .5, origin=(4.4, 78)), affinity.scale(uszy[1], .5, .5, origin=(20.2, 77.6))]
    for x, y, a, b, k in ((3.9, 67.4, 3.3, 4.2, 6), (13.6, 67.0, 3.9, 4.5, -4)):           # oczy: bialko, zrenica, blysk
        o = el(x, y, a, b, k)
        z = el(x - .6, y + .1, a * .66, b * .72, k)
        wyp += [o.difference(z), P(x - 1.2, y + 1.5, .95)]
    wyp += [gladko(Polygon([(5.9, 62.4), (8.1, 62.4), (7.0, 61.0)]).buffer(.35), .1), kreska([(4.7, 60.4), (5.8, 59.4), (7.0, 60.3), (8.2, 59.4), (9.4, 60.4)], .6)]
    wyp += [kreska([(17.8, 62.6), (21.6, 63)], .6), kreska([(17.6, 60.8), (21, 60)], .6)]
    wyp += [kreska([(8.6, 46), (8.2, 40), (8.6, 36.6)], .7), kreska([(13.4, 47), (13.6, 41), (12.8, 36.6)], .7), kreska([(18.6, 36.8), (17.2, 41), (20, 44.8), (23, 45)], .7)]
    kot = kot.difference(unary_union(wyp))
    was = [kreska([(-3.2, 63.6), (-6.4, 64.6)], .6), kreska([(-3.2, 61.6), (-6.4, 61.0)], .6)]
    szp = unary_union([kreska([(-18.5, 60), (-18.5 + 10 * np.cos(t), 60 + 10 * np.sin(t))], .6) for t in np.radians(27 + 36 * np.arange(10))])
    st = [kwiatek(-18.5, 60, 9.6, 10, 9).difference(szp), P(-18.5, 60, 1.5), kreska([(-18.5, 50.5), (-18.0, 44), (-18.6, 35.4)], 1.3),
          el(-14.0, 41.2, 5.0, 1.75, 48), el(-22.6, 40.4, 4.6, 1.7, 130)]
    dol = [kwiatek(x, y, r, 5, f) for x, y, r, f in ((-31, 36.6, 3.4, 10), (-25.6, 34.0, 2.9, 40), (-11.4, 34.4, 3.2, 0), (-4.6, 35.8, 3.5, 25), (17.5, 31.2, 2.9, 15), (24.4, 31.8, 3.3, 50), (31.4, 33.4, 3.0, 0))]
    mot = [motyl(-20.5, 76, 1.05, 14), motyl(-9.0, 83, .75, -22)]
    return unary_union([kot, *was, *st, *dol, *mot]).buffer(-.02)


def lapa(s):
    pod = krzywa([(0, 3.2), (4.6, .4), (6.4, -4.4), (3.4, -6.6), (0, -5.6), (-3.4, -6.6), (-6.4, -4.4), (-4.6, .4)])
    return affinity.scale(unary_union([pod] + [el(x, y, a, b, k) for x, y, a, b, k in ((-7.6, 4, 2.1, 3, 24), (-2.9, 7.8, 2.2, 3.3, 7), (2.9, 7.8, 2.2, 3.3, -7), (7.6, 4, 2.1, 3, -24))]), s, s, origin=(0, 0))


def stozek(luz=0.0):
    """Stozek na prawym koncu walka, os zawiasu w (0, 0). Z luzem: gniazdo w uchu, z daszkiem do druku."""
    if not luz:
        return Manifold.cylinder(HS + .5, RS + .5 * SS, RS - HS * SS, 128).rotate((0, 90, 0)).translate((B / 2 - .5, 0, 0))
    h = HS + .5                                                                       # dno gniazda nie dotyka stozka
    m = Manifold.cylinder(h + 1, RS + SS, RS - h * SS, 128).rotate((0, 90, 0)).translate((B / 2 - 1, 0, 0))
    r = RS - .5 * SS
    t = r / np.sqrt(2)
    return m + wzdluz(Polygon([(-t, t), (t, t), (0, 2 * t)]).intersection(box(-20, 0, 20, r + .8)), B / 2 - 1, B / 2 + h)


def na_walku(g, kat, x, gl=.6):
    """Plaski ksztalt wyciety w powierzchni walka: gora ksztaltu w strone tylu, kat od gory w strone patrzacego."""
    return prism(g, R - gl, R + 2).rotate((kat - 90, 0, 0)).translate((x, 0, 0))


def gwint(luz, dl):
    return skret(P(E, 0, D / 2 - E + luz), dl, 360 * dl / SKOK, co=.12)


def przod():
    y, z = OS
    zew = gladko(unary_union([box(-G, -G, H, 0), box(-G, -G, 0, KIESZEN + 3.6), box(-G, KIESZEN, WARGA, KIESZEN + 3.6)]), 1.2)
    zew = zew.intersection(box(-G, -G, H, 40).buffer(-5).buffer(5, 32).union(box(-G, 5, 20, 40)))             # duzy luk z tylu na dole
    zew = zew.difference(box(-1.4, 3.6, .1, 8.8))                                    # rowek: boczne przyciski nie sa wciskane
    zew = unary_union([zew, P(y, z, R, 96), box(y - 6, -G, y, 0)])
    m = wzdluz(zew, -B / 2, B / 2)
    # srodek walka pusty, na koncach gwinty; scianki pod 45 stopni
    r, a, c, k = D / 2 - .6, B / 2 - 11, R - 1.8, B / 2 + 1
    w = Manifold.revolve(CrossSection([[(0, -k), (r, -k), (r, -a), (c, -a + c - r), (c, a - c + r), (r, a), (r, k), (0, k)]]), 96).rotate((0, 90, 0))
    for s in (0, 180):
        w += gwint(.2, 12).rotate((0, 90, 0)).translate((B / 2 - 11.5, 0, 0)).rotate((0, 0, s))
        w += Manifold.cylinder(1.21, D / 2 - .8, D / 2 + .45, 64).rotate((0, 90, 0)).translate((B / 2 - 1.2, 0, 0)).rotate((0, 0, s))
    zw = stozek() - w - wzdluz(P(0, 0, D / 2 + .3), 0, B)
    for n, kat in POZIOMY.items():
        g = napis(str(n), 3.3)
        g = affinity.translate(g, -(g.bounds[0] + g.bounds[2]) / 2, -(g.bounds[1] + g.bounds[3]) / 2)
        w += na_walku(g, WSK + kat, B / 2 - 5.6) + na_walku(box(-1.9, -.35, 1.2, .35), WSK + kat, B / 2 - .9)
    for kat in (50, 70, 90, 110):                                                    # kreski w polowie miedzy cyframi
        w += na_walku(box(-.4, -.3, 1.2, .3), WSK + kat, B / 2 - .9)
    m = m - w.translate((0, y, z)) + zw.translate((0, y, z))
    # przerwa miedzy haczykami i okno w polce, gorne scianki pod 45 stopni (druk na boku)
    m -= prism(Polygon([(-13, .02), (13, .02), (13 + WARGA + 1, WARGA + 1), (-14 - WARGA, WARGA + 1)]), KIESZEN - 1.5, 40)
    ok = Polygon([(-8, 3.4), (8, 3.4), (10, 5.4), (10, 11), (8, 13), (-8, 13), (-10, 11), (-10, 5.4)])
    m -= prism(affinity.scale(ok, 1, -1, origin=(0, 0)), -20, 1).rotate((-90, 0, 0)).trim_by_plane((0, -1, 0), -.5)     # (x, z) przez polke
    for x in np.array((-24, -19, -14, 14, 19, 24)) * SK:
        m -= prism(kreska([(x, 13.5), (x, 24)], 2.2), -20, 5)
    return m - prism(affinity.translate(affinity.scale(rysunek(), SK, SK, origin=(0, 0)), 0, 2), -.6, 5)


def noga():
    """Uklad jak zlozony stojak: os w (0, 0), noga idzie w dol za przodem."""
    a, b = XL - UL, XP + UP
    m = fazowany(box(a, -NOGA, b, -R + .4).buffer(-5).buffer(5, 24), -R, -R + GN, .8)
    k = R * (np.sqrt(2) - 1)
    ucho = unary_union([P(0, 0, R, 96), Polygon([(-34, -R + .8), (-33.2, -R), (k, -R), (-34, -R + GN - .8)])]).convex_hull       # gladko przechodzi w noge
    m += wzdluz(ucho, a, XL) + wzdluz(ucho, XP, b)
    m -= wzdluz(P(0, 0, R + .7, 96), XL, XP)
    for x0, x1, r in ((a - 1, XL + .5, RK + .3), (XP - .5, b + 1, D / 2 + .4)):         # otwory z daszkiem 45 stopni
        t = r / np.sqrt(2)
        m -= wzdluz(P(0, 0, r).union(Polygon([(-t, t), (t, t), (0, 2 * t)])).intersection(box(-20, -20, 20, r + 1.8)), x0, x1)
    m -= stozek(.05)
    m -= na_walku(Polygon([(XP + .8, 0), (XP + 4.6, 2.2), (XP + 4.6, -2.2)]), WSK, 0, .8)                # strzalka
    return m - prism(affinity.translate(lapa(2.9), (a + b) / 2, -.56 * NOGA), -20, 5)


def glowka(h, n=8):
    """Pokretlo z glebokimi wrebami, latwo je zlapac palcami."""
    g = gladko(P(0, 0, R, 96).difference(unary_union([P(13.9 * np.cos(t), 13.9 * np.sin(t), 3.3) for t in np.linspace(0, 2 * np.pi, n, endpoint=False)])), .8)
    return fazowany(g, 0, h, 1.0) - prism(affinity.scale(lapa(.78), -1, 1, origin=(0, 0)), -1, .6)


def koniec(dl):
    """Gwint z fazka na koncu."""
    return gwint(-.15, dl) ^ (Manifold.cylinder(dl - 1.4, 9, 9, 64) + Manifold.cylinder(1.41, D / 2 + .1, D / 2 - 1.3, 64).translate((0, 0, dl - 1.41)))


def pokretlo():
    """Prawa strona: wciska ucho nogi na stozek."""
    return glowka(13) + Manifold.cylinder(UP + 1.1, D / 2 - .15, D / 2 - .15, 64).translate((0, 0, 12.9)) + koniec(10.5).translate((0, 0, 13.9 + UP))


def kolek():
    """Lewa strona: oparty o walek, ucho nogi obraca sie na nim i przesuwa."""
    h = LUZ + UL + .3
    return glowka(5) + Manifold.cylinder(h + .1, RK, RK, 96).translate((0, 0, 4.9)) + koniec(9.5).translate((0, 0, 4.9 + h))


def zloz(kat, luzno=0.0):
    """Zlozony stojak, noga odchylona o kat od przodu; luzno: noga i pokretlo odsuniete w prawo."""
    y, z = OS
    na = lambda m: m.rotate((kat, 0, 0)).translate((luzno, y, z))
    p = pokretlo().rotate((0, -90, 0)).translate((XP + UP + 13 + luzno, y, z))
    k = kolek().rotate((0, 90, 0)).translate((-B / 2 - LUZ - UL - .3 - 5, y, z))
    return przod(), na(noga()), p, k


def na_stole():
    """Przod na boku, twarza do kamery P2S, stozek na gorze; noga plasko, pokretlo i kolek na lebku."""
    p = przod().transform(np.array([[0, 0, -1, 0], [0, 1, 0, 0], [1, 0, 0, B / 2]], float))
    return p, noga().translate((0, 0, R)), pokretlo(), kolek()


if __name__ == "__main__":
    p, n, s, k = na_stole()
    for f, N_ in ((TU.parent / "stojak-kotek/stojak_kotek.3mf", ("przod", "noga", "pokretlo", "kolek")), (TU.parent.parent / "english/kitten-phone-stand/kitten_phone_stand.3mf", ("front", "leg", "knob", "pin"))):
        f.parent.mkdir(exist_ok=True)
        zapisz(f, [(N_[0], p, (62, 0)), (N_[1], n, (-10, -10)), (N_[2], s, (-36, 64)), (N_[3], k, (6, 64))])
