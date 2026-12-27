"""Stojak na telefon z USB-C: dlugi kot chlebek, telefon stoi mu w grzbiecie jak tost, ogon podpiera plecy telefonu.
python kot_telefon.py  -> ../kot-na-telefon/kot_na_telefon.3mf i ../../english/loaf-cat-phone-stand/loaf_cat_phone_stand.3mf
Uklad: x w strone patrzacego, y w prawo, z w gore. Wymiary w mm."""
import sys
from pathlib import Path

import numpy as np
from manifold3d import Manifold, OpType

from bryly import zapisz
from rzezba import Rzezba

TU = Path(__file__).resolve().parent
# ---- telefon (iPhone 17: 71,5 x 149,6 x 7,95) ----
SZER = 79.0            # miejsce na szerokosc: telefon 71,5 i etui
GRUB = 15.0            # miejsce na grubosc: telefon 7,95 i etui; przednia krawedz nie dotyka szyby
WARGA = 2.5            # o tyle przod wystaje ponad spod telefonu: mniej niz ramka ekranu z etui
KAT = 15.0             # odchylenie od pionu
WYS = 48.0             # wysokosc spodu telefonu nad stolem: tyle, zeby kabel skrecal lagodnym lukiem (promien 1,8 cm)
# ---- wtyczka USB-C ----
WT_SZER, WT_GRUB, WT_DL = 14.0, 12.0, 27.0
KABEL = 5.4            # szczelina na kabel z tylu: wtyczka przez nia nie wypadnie
SKOS = 29.6            # gdzie na dnie gniazda zaczynaja sie skosy srodkujace telefon
# ---- widelki: klin od tylu, ktory zaciska wtyczke z bokow ----
WZ = (26.0, 32.0)      # wysokosc tunelu przy zewnetrznej scianie, dalej daszek 45 stopni
WX, WY, WT = (-4.0, 28.0), 12.5, np.tan(np.radians(8))
SKALA = 1.75           # glowa wzgledem malego kota chlebka

# ---- kieszonki z tylu na dodatkowe lapki (osobny plik, na wcisk) ----
KY, KW_, KZ, KX = 25.0, 7.0, (2.6, 8.2), -14.0     # y, szerokosc, od-do wysokosci, jak gleboko
LAPA = 48.0                                        # o tyle lapka wystaje za kota

q = np.radians(KAT)
T, N = np.array([-np.sin(q), 0, np.cos(q)]), np.array([np.cos(q), 0, np.sin(q)])
P0 = np.array([8.0, 0, WYS])
GL = np.array([13.0, 71.0, 55.0])      # srodek glowy


def pudlo(a0, a1, b0, b1, y0, y1):
    """Klocek w ukladzie telefonu: a wzdluz telefonu w gore, b od plecow do ekranu, y w bok."""
    m = Manifold.cube((b1 - b0, y1 - y0, a1 - a0)).translate((b0, y0, a0))
    return m.transform(np.c_[N, (0, 1, 0), T, P0])


def ogon():
    """Wychodzi z zadu po lewej, idzie za telefonem i dotyka go plasko w polowie wysokosci."""
    a = np.linspace(0, 1, 60)
    p = [(0, -47), (22, -46), (46, -33), (66, -14), (82, -3), (94, 0)]            # (wzdluz telefonu, y)
    s = np.linspace(0, 1, len(p))
    from scipy.interpolate import CubicSpline
    k = CubicSpline(s, np.array(p))(a)
    r = np.interp(a, [0, .3, 1], [10.5, 8.2, 6.6])
    return [P0 + T * (u - 14) + N * (2.2 - R) + np.array([0, y, 0]) for (u, y), R in zip(k, r)], r


def przody(k, en=False, tylko=None):
    """Pomysly na pusty przod pod telefonem: nazwa -> kot z dodatkiem."""
    import shapely.geometry as sg
    from shapely import affinity
    from shapely.ops import unary_union

    from bryly import napis, prism
    from setka.koty import chlebek
    from setka.podpieranie import podparte
    LEZY = np.array([[0, 0, 1, 0], [1, 0, 0, 0], [0, 1, 0, 0]], float)             # rysunek (y, z) na przodzie
    bryla = lambda g: prism(g, 14, 60).transform(LEZY)
    wryj = lambda g, h=1.4: k - (bryla(g) - k.translate((-h, 0, 0)))
    w = {"gladki": k}
    # 1. male kocie spi pod telefonem
    w["kocie"] = k + chlebek().scale((.86, .86, .86)).translate((46, -12, 0))
    # 2. tacka na drobiazgi
    o = unary_union([sg.box(0, -44, 40, 22), sg.box(20, -36, 74, 14)]).convex_hull.buffer(-9).buffer(16)
    w["tacka"] = k + (prism(o, 0, 15) - prism(o.buffer(-2.4), 2.2, 30))
    # 3. laka z kwiatow
    def kwiat(y, z, r, n, a=0):
        q = np.radians(np.arange(n) * 360 / n + a)
        g = unary_union([affinity.rotate(affinity.translate(affinity.scale(sg.Point(0, 0).buffer(1), r * .52, r * .30), r * .66, 0), np.degrees(x), origin=(0, 0)) for x in q])
        return affinity.translate(g.difference(sg.Point(0, 0).buffer(r * .26)).union(sg.Point(0, 0).buffer(r * .16)), y, z)
    lod = lambda y0, z0, y1, z1, b: sg.LineString([(y0 + (y1 - y0) * t + b * np.sin(np.pi * t), z0 + (z1 - z0) * t) for t in np.linspace(0, 1, 14)]).buffer(.75)
    lis = lambda y, z, a, r=7: affinity.translate(affinity.rotate(affinity.translate(sg.Point(0, 0).buffer(1).intersection(sg.Point(1.1, 0).buffer(1.35)) if 0 else affinity.scale(sg.Point(0, 0).buffer(1), r / 2, r / 6), r / 2, 0), a, origin=(0, 0)), y, z)
    kw = [(-44, 31, 8, 6, 2), (-27, 19, 7, 5, -2), (-12, 34, 9.5, 8, 2), (5, 20, 7.5, 6, -2), (19, 33, 8, 5, 2), (33, 18, 6.5, 6, -1)]
    g = unary_union([kwiat(y, z, r, n, 90) for y, z, r, n, _ in kw] + [lod(y + b, 3, y, z - r * 1.18 - .4, b) for y, z, r, n, b in kw] + [lis(y + b * 1.2, 8, a) for y, z, r, n, b in kw for a in (35, 145)])
    w["kwiaty"] = wryj(g)
    # 4. klebek welny
    c, R = (47, -14, 16.5), 17.5
    kl = Manifold.sphere(R, 64)
    ni = Manifold.revolve(__import__("manifold3d").CrossSection.circle(1.25, 16).translate((R - .1, 0)), 72)
    for os_, kat, ile in (((1, 0, 0), 62, 5), ((0, 1, 0), 75, 5), ((1, 0, 0), -35, 4)):
        for i in range(ile):
            u = (i - (ile - 1) / 2) * 5.4
            s_ = np.sqrt(max(R ** 2 - u ** 2, 1)) / R
            kl += ni.scale((s_, s_, 1)).translate((0, 0, u)).rotate(tuple(kat * np.array(os_)))
    kula_ = kl
    kl = kl.translate(c).trim_by_plane((0, 0, 1), 0)
    t = np.linspace(0, 1, 40)
    p = [np.array([50 + 8 * np.sin(5 * a), 0 + 58 * a, 1.1]) for a in t]
    kl += Manifold.batch_boolean([Manifold.batch_hull([Manifold.sphere(1.5, 12).translate(a), Manifold.sphere(1.5, 12).translate(b)]) for a, b in zip(p, p[1:])], OpType.Add).trim_by_plane((0, 0, 1), 0)
    pod = lambda m: podparte(podparte(podparte(m, .16, pierwsza=.2), .2), .16, pierwsza=.2)                                  # obie wysokosci warstwy
    if not tylko or "klebek" in tylko:
        w["klebek"] = pod(k + kl)
    # 5. napis
    def pismo(wys, y, z):
        g = napis("MEOW" if en else "MIAU", wys)
        b = g.bounds
        return affinity.translate(g.buffer(.3), y - (b[0] + b[2]) / 2, z - (b[1] + b[3]) / 2)
    w["miau"] = wryj(pismo(17 if en else 20, -8, 25), 1.8)
    # 6. naciecia jak na bochenku
    soc = sg.Point(0, 14).buffer(20, 48).intersection(sg.Point(0, -14).buffer(20, 48))
    w["bochenek"] = wryj(unary_union([affinity.translate(affinity.rotate(affinity.scale(soc, 1.15, .75), 58, origin=(0, 0)), y, 26) for y in (-46, -27, -8, 11, 30)]), 2.2)
    # 7. wszystko naraz: napis, tacka i klebek
    o = unary_union([sg.box(0, -26, 40, 40), sg.box(20, -20, 70, 34)]).convex_hull.buffer(-9).buffer(14)
    kk = kula_.scale((.8, .8, .8)).translate((45, -44, 13.2)).trim_by_plane((0, 0, 1), 0)
    if not tylko or "wszystko" in tylko:
        w["wszystko"] = pod((k - (bryla(pismo(13 if en else 15, -6, 35)) - k.translate((-1.8, 0, 0)))) + (prism(o, 0, 15) - prism(o.buffer(-2.4), 2.2, 30)) + kk)
    return w


def buzia(m, GL):
    """Uszy, lapki i pyszczek na rzezbie m, ktora ma juz glowe w GL; wspolne dla kota stojacego i lezacego."""
    s, Y0 = SKALA, GL[1]
    for b in (-1, 1):
        # ucho: splaszczony stozek z zaokraglonym czubkiem
        def ucho(X, Y, Z, b=b):
            x, y, z = (X - GL[0]) / s + 17, (Y - GL[1]) / s, (Z - GL[2]) / s + 32
            t = np.clip((z - 37) / 15, 0, 1)
            return (np.sqrt(((x - 15 + 2 * t) / .72) ** 2 + (y - b * (7.6 + 2.8 * t)) ** 2 + (np.maximum(z - 50, 0) + np.maximum(37 - z, 0)) ** 2) - 7.8 + 6.0 * t ** 1.1) * .68 * s
        m.funkcja(ucho, GL + (-34, b * 15 - 32, -14), GL + (28, b * 15 + 32, 48), 7)
        m.elipsa((GL[0] + 21, Y0 + b * 12.5, 7), (12, 9, 9), 3)                            # lapki
    # buzia: rowki z malego kota, rzutowane na wieksza glowe
    def przod(y, z):
        t = np.linspace(52, 10, 841)
        v = m.wart(np.c_[t, np.full(841, y), np.full(841, z)])
        i = np.argmax(v < 0)
        return t[i - 1] + (t[i] - t[i - 1]) * v[i - 1] / (v[i - 1] - v[i])
    na = lambda y, z: (GL[1] + s * y, GL[2] + s * (z - 32))
    u, w, t = np.linspace(-1, 1, 21), np.linspace(0, np.pi, 17), np.linspace(0, 1, 16)
    ry = [([(6.6 + 3.3 * v, 32.7 + 1.9 * v * v) for v in u], .62 + .14 * (1 - u ** 2)),
          ([(0, 28.3), (0, 27.9)] + [(1.75 - 1.75 * np.cos(v), 27.9 - 1.25 * np.sin(v)) for v in w], np.r_[.5, .5, np.linspace(.55, .45, 17)]),
          ([(9.4 + 4.2 * v, 29.5 + 1.0 * v) for v in t], .5 - .15 * t), ([(9.4 + 4.2 * v, 27.2 - .4 * v) for v in t], .5 - .15 * t)]
    lin = []
    for pk, r in ry:
        for b in (-1, 1):
            lin.append(([(przod(*na(b * y, z)) - .1, *na(b * y, z)) for y, z in pk], np.asarray(r) * s))
    nos = przod(*na(0, 30.3)) + .1
    for pk, r in lin:
        m.linia(np.array(pk), r, .2, True)
    for v in np.linspace(0, 1, 9):
        m.elipsa((nos - 1.7 * s * v, GL[1], GL[2] + s * (-1.6 - 1.9 * v)), ((1.5 - .5 * v) * s, (2.0 - 1.1 * v) * s, (1.4 - .6 * v) * s), .4 if v == 0 else .1)
    for b in (-1, 1):
        for d in (-3.2, 3.2):                                                      # palce
            x = przod(Y0 + b * 12.5 + d, 6)
            m.linia([(x - .2, Y0 + b * 12.5 + d, 3), (x - .6, Y0 + b * 12.5 + d, 9)], [.8, .5], .2, True)


def kot(krok=.4, lekki=False):
    """lekki: do druku z dwiema sciankami; cienki kanalik w ogonie robi w nim dodatkowe scianki, zeby sie nie ulamal."""
    m = Rzezba((-52, -64, -2), (46, 106, 156), krok)

    def tulow(X, Y, Z):
        c, r = (-7, 8, 23), (41, 72, 43)
        return ((np.abs((X - c[0]) / r[0]) ** 3 + np.abs((Y - c[1]) / r[1]) ** 5 + np.abs((Z - c[2]) / r[2]) ** 3) ** (1 / 3) - 1) * 39
    m.funkcja(tulow, (-52, -66, -2), (40, 84, 70))
    m.elipsa((-6, -36, 23), (41, 24, 31), 6)                                       # zad
    p, r = ogon()
    m.linia(p, r, 0)
    m.elipsa(p[0] + (0, 3, -6), (13, 13, 14), 6)
    s = SKALA
    m.elipsa(GL, (13.5 * s, 15.5 * s, 12.5 * s), 8)
    m.elipsa((18, 70, 20), (24, 23, 28), 8)                                        # piers pod glowa
    buzia(m, GL)
    # telefon: gladkie gniazdo, wszystkie krawedzie zaokraglone; przed szyba nic nie wystaje
    def wytnij(a0, a1, b0, b1, y0, y1, zaokr, w):
        c = P0 + T * (a0 + a1) / 2 + N * (b0 + b1) / 2 + np.array([0, (y0 + y1) / 2, 0])
        m.klocek(c, ((b1 - b0) / 2, (y1 - y0) / 2, (a1 - a0) / 2), zaokr, w, np.c_[N, (0, 1, 0), T], True)
    wytnij(13, 190, 0, 60, -95, -30, 3, 5.0)                                       # nasada ogona bez ostrego zalamania
    # dno gniazda ma skosy 45 stopni pod zaokraglone rogi: telefon w etui i bez zjezdza po nich na srodek, prosto na wtyczke
    def gniazdo(X, Y, Z):
        x, z_ = X - P0[0], Z - P0[2]
        a_, b_ = x * T[0] + z_ * T[2], x * N[0] + z_ * N[2]
        return np.maximum.reduce(np.broadcast_arrays(-a_, -b_, b_ - GRUB, np.abs(Y) - SZER / 2, (np.abs(Y) - a_ - SKOS) / np.sqrt(2)))
    m.funkcja(gniazdo, (-50, -42, 40), (30, 42, 158), 0, True)
    wytnij(WARGA, 190, GRUB - 2, 90, -SZER / 2 + 1, SZER / 2 - 1, 2, 3.0)
    wytnij(-3.2, 4, 2.0, GRUB - .4, -24, 24, 1.2, .8)                              # rowek pod telefonem: glosnik nie jest zatkany
    m.sciana(0)
    k = m.bryla(.015)
    # gniazdo wtyczki i szczelina na kabel do tylu
    k -= pudlo(-WT_DL, 1, -1.5, WT_GRUB - 1.5, -WT_SZER / 2, WT_SZER / 2)
    x1 = (P0 + N * (WT_GRUB - 1.5) - T * WT_DL)[0]
    k -= Manifold.batch_hull([Manifold.cube((x1 + 60, KABEL, 1)).translate((-60, -KABEL / 2, WYS - WT_DL + 1.5)), Manifold.cube((x1 - 6 + 60, KABEL, 1)).translate((-60, -KABEL / 2, 2.4))])
    k -= Manifold.cube((60 + P0[0] - 4, KABEL, 90)).translate((-60, -KABEL / 2, 2.4)) ^ pudlo(-60, 40, -90, .5, -9, 9)
    t = lambda Y: [(0, WZ[0]), (Y, WZ[0]), (Y, WZ[1]), (0, WZ[1] + Y)]
    for b in (-1, 1):                                                              # tunele na widelki, z przodu coraz wezsze
        pl = lambda x, Y: [(x, b * y_, z_) for y_, z_ in t(Y)]
        k -= Manifold.hull_points(np.array(pl(-70, WY) + pl(WX[0], WY), float)) + Manifold.hull_points(np.array(pl(WX[0] - .01, WY) + pl(WX[1], WY - (WX[1] - WX[0]) * WT), float))
    k -= sum((Manifold.cube((KX + 70, KW_, KZ[1] - KZ[0])).translate((-70, b * KY - KW_ / 2, KZ[0])) for b in (-1, 1)), Manifold())
    if lekki:
        o = [np.r_[p[0][:2], -1]] + [q_ + N * -1.2 for q_ in p[4:-3:4]]
        k -= Manifold.batch_boolean([Manifold.batch_hull([Manifold.sphere(.35, 8).translate(a), Manifold.sphere(.35, 8).translate(b)]) for a, b in zip(o, o[1:])], OpType.Add)
    return max(k.decompose(), key=lambda v: v.volume())


def lapka(k):
    """Tylna lapka z jezykiem do kieszonki, w polozeniu przy kocie (strona -y). Druk do gory nogami: palce na stole."""
    import shapely.geometry as sg
    from bryly import prism
    y, h = -KY, KZ[1] - .2
    pol = max((sg.Polygon(p) for p in k.slice(4).to_polygons()), key=lambda g: g.area).buffer(0)
    x = pol.intersection(sg.box(-99, y - 5, 0, y - KW_ / 2 - .3)).bounds[0]                 # tu konczy sie kot
    g = sg.LineString([(x - 9, y), (x - LAPA + 13, y)]).buffer(11).union(sg.Point(x - LAPA + 12.5, y).buffer(12.5))
    m = Manifold.batch_hull([prism(g.buffer(-1.2), 0, .1), prism(g, 1.2, h - 1.6), prism(g.buffer(-1.6), h - .1, h)])
    m += prism(sg.box(x - 12, y - 8, x + 4, y + 8).buffer(1.5), 0, h)
    m -= k.translate((-.35, 0, 0)) + k                                                     # przylega do kraglego tylu
    m = max(m.decompose(), key=lambda v: v.volume())
    w = KW_ / 2 - .2
    m += Manifold.batch_hull([Manifold.cube((KX - 1.5 - (x - 14), 2 * w, h - KZ[0] - .15)).translate((x - 14, y - w, KZ[0] + .15)), Manifold.cube((KX - .4 - (x - 14), 2 * w - 1.6, 2.6)).translate((x - 14, y - w + .8, KZ[0] + 1.4))])
    for b in (-1, 1):                                                                      # garbek z lagodnym najazdem w obie strony: trzyma, a daje sie wyciagnac palcami
        m += Manifold.batch_hull([Manifold.cube((d_, .01, h - KZ[0] - .15), True).translate((x + 9, y + b * (w + e_), (h + KZ[0] + .15) / 2)) for d_, e_ in ((9.0, -.05), (1.6, .3))])
    for d in (-5, 0, 5):                                                                   # palce
        m -= Manifold.batch_hull([Manifold.sphere(.8, 12).translate((x - LAPA + 1 + abs(d) * .35, y + d, h)), Manifold.sphere(.6, 12).translate((x - LAPA + 9, y + d, h))]) if d else Manifold()
    return m


def widelki(t0):
    """Klin na wtyczke. t0: grubosc koncowki; 3,0 lapie wtyczki 10,4-12,6 mm, 3,9 lapie 8,6-10,8 mm. Czubek w x=0, spod w z=0."""
    from shapely.geometry import box
    from bryly import prism
    h, L = WZ[1] - WZ[0] - .45, 26.0
    ks = lambda x, yi, yo: [(x, yi, 0), (x, yo, 0), (x, yo, h), (x, yi, h + yo - yi)]
    R = 9.0                                                                        # zewnetrzna krawedz czubka w spoczynku
    m = Manifold()
    for b in (-1, 1):
        u = lambda P: Manifold.hull_points(np.array([(x, b * y, z_) for x, y, z_ in P], float))
        kon = R + L * WT
        m += u(ks(0, R - t0, R) + ks(-L, R - t0, kon))                             # szczeka
        m += u(ks(-L + 2, 9.0, 11.7) + ks(-78, 9.0, 11.7))                         # sprezysta noga
    g = box(-86, -13, -77, 13).buffer(-3).buffer(4)
    m += prism(g, 0, 8) - Manifold.cylinder(20, 2.6, 2.6, 32).translate((-81.6, 0, -1))
    for b in (-1, 1):                                                              # wciecia pod palce
        m -= Manifold.cylinder(20, 5, 5, 48).translate((-81.6, b * 17.2, -1))
    return m


def podkladka(h):
    """Pod wtyczke, do gniazda: nie da jej sie schowac przy dociskaniu telefonu. Wsuwasz ja na kabel z boku."""
    from shapely.geometry import box
    from bryly import prism
    return prism(box(-(WT_GRUB - .5) / 2, -(WT_SZER - .5) / 2, (WT_GRUB - .5) / 2, (WT_SZER - .5) / 2).buffer(-1).buffer(1).difference(box(-20, -KABEL / 2, KABEL / 2, KABEL / 2)), 0, h)


def trzymak(k, en=False):
    """Czesci drukowane od razu obok kota: (nazwa, bryla, miejsce na stole)."""
    a = ("fork_10-12mm", "fork_8-10mm", "spacer_", "back_foot_") if en else ("widelki_10-12mm", "widelki_8-10mm", "podkladka_", "lapka_")
    b = k.bounding_box()
    x = (b[3] - b[0]) / 2 + 18
    l = max(lapka(k).rotate((180, 0, 90)).simplify(.01).decompose(), key=lambda v: v.volume())
    return ([(a[0], widelki(3.0).rotate((0, 0, 90)), (x, -62)), (a[1], widelki(3.9).rotate((0, 0, 90)), (x + 31, -62))]
            + [(f"{a[2]}{h}mm", podkladka(h), (x - 6 + 18 * i, -4)) for i, h in enumerate((2, 3, 5))] + [(f"{a[3]}{i + 1}", l, (x + 31 * i, 48)) for i in range(2)])


def telefon(etui=0.0):
    """Atrapa iPhone'a 17 do podgladu."""
    import shapely.geometry as sg
    from bryly import prism
    g = sg.box(-71.5 / 2 + 11, 11, 71.5 / 2 - 11, 149.6 - 11).buffer(11)
    m = Manifold.batch_hull([prism(g.buffer(-.8), 0, .1), prism(g, .8, 7.15), prism(g.buffer(-.8), 7.85, 7.95)])
    return m.transform(np.c_[(0, 1, 0), T, N, P0])


NAZWY = {"gladki": "plain", "kwiaty": "flowers", "kocie": "kitten", "tacka": "tray", "klebek": "yarn", "miau": "meow", "bochenek": "bread", "wszystko": "everything"}

if __name__ == "__main__":
    PL, EN = TU.parent / "kot-na-telefon", TU.parent.parent / "english/loaf-cat-phone-stand"
    for lekki in [q_ for q_ in (False, True) if len(sys.argv) < 2 or sys.argv[1] == ("lekkie" if q_ else "ciezsze")]:
        k = kot(lekki=lekki)
        w, we = przody(k, tylko=sys.argv[2:]), None
        for pl, en in NAZWY.items():
            if len(sys.argv) > 2 and pl not in sys.argv[2:]:
                continue
            m = w[pl]
            if pl in ("miau", "wszystko"):
                we = we or przody(k, True, sys.argv[2:])
            for f, n, q_ in ((PL / ("lekkie" if lekki else "") / f"kot_{pl}{'_lekki' * lekki}.3mf", "kot", m), (EN / ("light" if lekki else "") / f"cat_{en}{'_light' * lekki}.3mf", "cat", (we or w)[pl] if pl in ("miau", "wszystko") else m)):
                f.parent.mkdir(exist_ok=True)
                zapisz(f, [(n, q_, (0, 0))] + trzymak(q_, n == "cat"))
