"""Skladany stojak na telefon z kotkiem: przod z uchwytem, noga i sruba z nakretka. Bez kleju, bez podpor.
python stojak_kotek.py  -> ../stojak-kotek/stojak_kotek.3mf i ../../english/kitten-phone-stand/kitten_phone_stand.3mf
python stojak_kotek.py lekki  -> wersja lekka: ../stojak-kotek/lekkie/ i ../../english/kitten-phone-stand/light/
Uklad stojaka: x w prawo, y w gore po plycie, z do patrzacego; y=0 to polka pod telefonem, z=0 to plecy telefonu. Wymiary w mm."""
import sys
from pathlib import Path

import numpy as np
from manifold3d import CrossSection, Manifold
from scipy.interpolate import splev, splprep
from shapely import affinity
from shapely.geometry import LineString, Point, Polygon, box
from shapely.ops import unary_union

from bryly import fazowany, prism, skret, szesciokat, zapisz

TU = Path(__file__).resolve().parent
# ---- do zmiany ----
B = 78.0               # szerokosc przodu
KIESZEN = 15.0         # miejsce na grubosc telefonu z etui
WARGA = 6.5            # wysokosc haczykow przed ekranem
H = 104.0              # wysokosc osi zawiasu nad polka
NOGA = 100.0           # dlugosc nogi od osi
# -------------------
G, GN = 4.6, 4.2       # grubosc przodu i nogi
R = 10.0               # promien walka zawiasu
LZ, UCHO = .2, 5.0     # luz nogi na strone, grubosc ucha
D, SKOK, E = 10.0, 2.0, .55      # gwint
HEX, KN = 14.0, 7.5    # szesciokat nakretki (plaskie), grubosc pokretel
GNI = 2.8              # glebokosc gniazda nakretki w uchu
RYS, PUSTY = .8, 0.0   # glebokosc rysunku; promien pustego srodka walka (0: pelny)
LEKKI = "lekki" in sys.argv[1:]
if LEKKI:
    B, H, NOGA, G, GN, R, UCHO, D, HEX, KN, GNI, RYS, PUSTY = 70.0, 94.0, 90.0, 3.2, 3.0, 8.4, 4.2, 8.0, 11.6, 6.5, 2.3, .6, 6.4
SK = B / 78
OS = (H, -R)           # os zawiasu w (y, z)
CALE = B + 2 * (LZ + UCHO)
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


def przod():
    y, z = OS
    zew = gladko(unary_union([box(-G, -G, H, 0), box(-G, -G, 0, KIESZEN + 3.6), box(-G, KIESZEN, WARGA, KIESZEN + 3.6)]), 1.2)
    zew = zew.intersection(box(-G, -G, H, 40).buffer(-5).buffer(5, 32).union(box(-G, 5, 20, 40)))             # duzy luk z tylu na dole
    zew = zew.difference(box(-1.4, 3.6, .1, 8.8))                                    # rowek: boczne przyciski nie sa wciskane
    wal = P(y, z, R, 96)
    zew = unary_union([zew, wal, box(y - 6, -G, y, 0)])
    m = wzdluz(zew, -B / 2, B / 2) - wzdluz(P(y, z, D / 2 + .3), -B, B)
    if PUSTY:                                                                        # pusty srodek walka, scianki pod 45 stopni
        r, a = D / 2 + .3, B / 2 - 7
        m -= Manifold.revolve(CrossSection([[(0, -a), (r, -a), (PUSTY, -a + PUSTY - r), (PUSTY, a - PUSTY + r), (r, a), (0, a)]]), 96).rotate((0, 90, 0)).translate((0, y, z))
    # przerwa miedzy haczykami i okno na wtyczke, gorne scianki pod 45 stopni (druk na boku)
    w = Polygon([(-13, .02), (13, .02), (13 + WARGA + 1, WARGA + 1), (-14 - WARGA, WARGA + 1)])
    m -= prism(w, KIESZEN - 1.5, 40)
    ok = Polygon([(-8, 3.4), (8, 3.4), (10, 5.4), (10, 11), (8, 13), (-8, 13), (-10, 11), (-10, 5.4)])
    m -= prism(affinity.scale(ok, 1, -1, origin=(0, 0)), -20, 1).rotate((-90, 0, 0)).trim_by_plane((0, -1, 0), -.5)     # (x, z) przez polke
    for x in np.array((-24, -19, -14, 14, 19, 24)) * SK:                                            # szczeliny jak w oryginale
        m -= prism(kreska([(x, 13.5), (x, 24)], 2.2), -20, 5)
    m -= prism(affinity.translate(affinity.scale(rysunek(), SK, SK, origin=(0, 0)), 0, 1.5 if SK == 1 else 3), -RYS, 5)
    return m


def noga():
    """Uklad jak zlozony stojak: os w (0, 0), noga idzie w dol za przodem."""
    m = Manifold()
    pl = box(-CALE / 2, -NOGA, CALE / 2, -R + .4).buffer(-5).buffer(5, 24)
    m += fazowany(pl, -R, -R + GN, .8)
    k = R * (np.sqrt(2) - 1)
    ucho = unary_union([P(0, 0, R, 96), Polygon([(-34, -R + .8), (-33.2, -R), (k, -R), (-34, -R + GN - .8)])]).convex_hull      # gladko przechodzi w noge
    t = (D / 2 + .35) / np.sqrt(2)
    lza = P(0, 0, D / 2 + .35).union(Polygon([(-t, t), (t, t), (0, 2 * t)])).buffer(0)
    for s in (-1, 1):
        a, b = sorted((s * (B / 2 + LZ), s * CALE / 2))
        m += wzdluz(ucho, a, b)
    m -= wzdluz(P(0, 0, R + .7, 96), -B / 2 - LZ, B / 2 + LZ)
    m -= wzdluz(lza, -60, 60)
    m -= wzdluz(szesciokat(HEX / np.sqrt(3) + .2), CALE / 2 - GNI, 60)       # gniazdo nakretki
    return m - prism(affinity.translate(lapa(2.6 if SK == 1 else 2.9), 0, -.56 * NOGA), -20, 5)


def pokretlo():
    zab = unary_union([P(0, 0, R + .6)]).difference(unary_union([P((R + 1.6) * np.cos(t), (R + 1.6) * np.sin(t), 1.5) for t in np.linspace(0, 2 * np.pi, 20, endpoint=False)]))
    return fazowany(gladko(zab, .3), 0, KN, .8) - prism(affinity.scale(lapa(.082 * R), -1, 1, origin=(0, 0)), -1, .6)


def sruba():
    L = KN + CALE + KN - 2.5
    m = pokretlo() + Manifold.cylinder(L - 9 - KN + .1, D / 2 - .2, D / 2 - .2, 64).translate((0, 0, KN - .1))
    m += Manifold.cylinder(1.2, D / 2 + .1, D / 2 - .2, 64).translate((0, 0, KN - .01))
    g = skret(P(E, 0, D / 2 - E - .15), 9, 360 * 9 / SKOK, co=.12)
    return m + (g ^ (Manifold.cylinder(7.6, 9, 9, 64) + Manifold.cylinder(1.41, D / 2 + .1, D / 2 - 1.3, 64).translate((0, 0, 7.59)))).translate((0, 0, L - 9))


def nakretka():
    m = pokretlo() + fazowany(szesciokat(HEX / np.sqrt(3)), KN - .5, KN + GNI - .4, .3)
    m -= skret(P(E, 0, D / 2 - E + .2), KN + 1.5, 360 * (KN + 1.5) / SKOK, co=.12).translate((0, 0, 1.5))
    return m - Manifold.cylinder(1.2, D / 2 - .8, D / 2 + .5, 64).translate((0, 0, KN + GNI - 1.5))


def zloz(kat):
    """Zlozony stojak, noga odchylona o kat od przodu. Zwraca (przod, noga, sruba, nakretka) w ukladzie przodu."""
    y, z = OS
    na = lambda m: m.rotate((kat, 0, 0)).translate((0, y, z))
    s = sruba().rotate((0, 90, 0)).translate((-CALE / 2 - KN, 0, 0))
    n = nakretka().rotate((0, 0, 30)).rotate((0, -90, 0)).translate((CALE / 2 + KN, 0, 0))
    return przod(), na(noga()), na(s), na(n)


def na_stole():
    """Przod na boku, twarza do kamery P2S; noga plasko, pokretla na wierzchu lezacym na plycie."""
    p = przod().transform(np.array([[0, 0, -1, 0], [0, 1, 0, 0], [1, 0, 0, B / 2]], float))
    return p, noga().translate((0, 0, R)), sruba(), nakretka()


if __name__ == "__main__":
    p, n, s, k = na_stole()
    for f, N in ((TU.parent / ("stojak-kotek/lekkie/stojak_kotek_lekki.3mf" if LEKKI else "stojak-kotek/stojak_kotek.3mf"), ("przod", "noga", "sruba", "nakretka")), (TU.parent.parent / ("english/kitten-phone-stand/light/kitten_phone_stand_light.3mf" if LEKKI else "english/kitten-phone-stand/kitten_phone_stand.3mf"), ("front", "leg", "bolt", "nut"))):
        f.parent.mkdir(exist_ok=True)
        zapisz(f, [(N[0], p, (62, 0)), (N[1], n, (-10, -10)), (N[2], s, (-36, 64)), (N[3], k, (6, 64))])
