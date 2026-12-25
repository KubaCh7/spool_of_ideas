"""91-100: ozdoby i prezenty."""
import sys
from pathlib import Path
from .wspolne import *  # noqa: F403
from .pojazdy import teren

TU = Path(__file__).resolve().parent
sys.path.insert(0, str(TU.parent.parent / "lampion-kwiaty"))
import lampion as Lm  # noqa: E402

LED = ("Tylko świeczka LED o średnicy 38 mm, prawdziwy ogień stopi plastik.", "LED tea light only, 38 mm in diameter. A real flame will melt the plastic.")


def gwiazda(x, y, r, n=5, k=.42):
    return Polygon([(x + (r if i % 2 == 0 else r * k) * np.cos(np.pi / 2 + np.pi * i / n), y + (r if i % 2 == 0 else r * k) * np.sin(np.pi / 2 + np.pi * i / n)) for i in range(2 * n)])


def choinka(x, y, h):
    w = h * .24
    return unary_union([Polygon([(x - w * (1 - .22 * i), y + h * (.12 + .25 * i)), (x + w * (1 - .22 * i), y + h * (.12 + .25 * i)), (x, y + h * (.55 + .225 * i))]) for i in range(3)] + [box(x - .9, y, x + .9, y + h * .2)])


@projekt(91, "lampion-gory-i-gwiazdy", "mountains-and-stars-lantern", 20, kam=(-70, 14), tyl=False,
         uz=(LED[0] + " Postaw ją w kółku na podstawce i nałóż klosz. Przenoś, trzymając za podstawkę.", LED[1] + " Put it in the ring on the base and place the shade over it. Hold the base when you move it."))
def lampion_gory():
    def gory():
        s = Lm.Laka()
        O = Lm.OBWOD
        for k in range(2):
            x = k * O / 2
            przed = []                                                     # gory od najblizszej: grzbiet i linia sniegu jako szczeliny
            for a, h, w in ((52, 52, 44), (118, 55, 46), (20, 62, 40), (86, 64, 42)):
                L = lambda t: (x + a - w / 2 * t, 25 + (h - 25) * (1 - t))
                Q = lambda t: (x + a + w / 2 * t, 25 + (h - 25) * (1 - t))
                gr = LineString([L(.92), L(0), Q(.92)]).buffer(1.1, cap_style=2, join_style=2)
                yl = L(.34)[1]
                xl, xq = L(.34)[0] + 2.6, Q(.34)[0] - 2.6
                d = (xq - xl) / 4
                dach = lambda u, v: LineString([(u, yl - 3.2), ((u + v) / 2, yl + .8), (v, yl - 3.2)]).buffer(.75, cap_style=2, join_style=2)
                sn = unary_union([dach(xl, xl + 2 * d - 1.5), dach(xl + 2 * d + 1.5, xq)])     # dwa daszki, bo zygzak mialby wiszace zeby
                for q in (gr, sn):
                    q = q.difference(unary_union(przed)) if przed else q
                    for c in getattr(q, "geoms", [q]):
                        if c.area > 6:
                            s.add(c)
                przed.append(Polygon([(x + a - w / 2 - 6, 18), (x + a, h + 8), (x + a + w / 2 + 6, 18)]))
            for a, h in ((4, 13), (12, 9.5), (33, 10), (42, 14), (50, 10.5), (76, 10), (83, 14), (113, 9.6), (120, 13.6), (127, 10)):
                s.add(choinka(x + a, 9, h))
            s.add(P(x + 70, 68, 7.4, 48).difference(P(x + 73.4, 65.4, 6.8, 48)))
            for a, y, r in ((8, 66, 3.4), (22, 73, 2.6), (40, 64, 3.8), (52, 74, 2.8), (86, 73, 3.2), (98, 71, 2.4), (112, 63, 3.8), (122, 74, 2.8), (134, 62, 2.6), (1, 54, 2.4), (44, 53, 2.2), (80, 57, 2.4), (118, 53, 2.2)):
                s.add(gwiazda(x + a, y, r))
        return s.dziury
    st, sl = Lm.laka, Lm.leaf
    Lm.laka = gory
    Lm.leaf = lambda d, w: gwiazda(0, d * .5, d * .44, 4, .36) if d == 25 else sl(d, w)
    try:
        k = Lm.klosz()
    finally:
        Lm.laka, Lm.leaf = st, sl
    k = max(k.simplify(.005).decompose(), key=lambda q: q.volume())
    p = Lm.podstawka()
    return [("klosz|shade", k), ("podstawka|base", p)], p + k.translate((0, 0, 3))


@projekt(92, "miasto-noca", "city-at-night", 20, kam=(-72, 18),
         uz=("Oba panele wsuwasz w szczeliny podstawy, a między nie kładziesz pasek LED (szerokość do 12 mm) albo dwie świeczki LED. Światło wychodzi przez okna.", "Slide both panels into the slots of the base and lay an LED strip (up to 12 mm wide) or two LED tea lights between them. The light comes out through the windows."))
def miasto():
    rng = np.random.default_rng(5)

    def panel(wys, x0, x1, ks):
        g, ok, x = [], [], x0
        while x < x1 - 9:
            w = min(float(rng.integers(15, 30)), x1 - x)
            if x1 - x - w < 12:
                w = x1 - x
            h = float(rng.uniform(.55, 1) * wys)
            b = box(x, 0, x + w, h)
            t = rng.integers(0, 4)
            if t == 0:
                b = b.union(Polygon([(x, h - .1), (x + w, h - .1), (x + w / 2, h + w * .5)]))
            elif t == 1:
                b = b.union(box(x + w * .25, h - 1, x + w * .75, h + 7)).union(box(x + w / 2 - .9, h, x + w / 2 + .9, h + 17))
            elif t == 2:
                b = b.union(Polygon([(x, h - .1), (x + w, h - .1), (x + w, h + 7)]))
            g.append(b)
            n = max(2, int((w - 3.4) // 5.4))
            for i in range(n):
                for j in range(int((h - 13) // 7.6)):
                    if rng.random() < ks:
                        xx = x + w / 2 + (i - (n - 1) / 2) * 5.4
                        ok.append(box(xx - 1.6, 11 + 7.6 * j, xx + 1.6, 11 + 7.6 * j + 4.4))
            x += w
        q = unary_union(g + [box(x0, 0, x1, 9)])
        return prism(q.difference(unary_union(ok)), 0, 2.0)
    a, b = panel(46, -98, 98, .62), panel(76, -98, 98, .55)
    m = fazowany(R(212, 62, 8), 0, 9, 1.0)
    for y in (-21, 21):
        m -= klocek(-98.2, 98.2, y - 1.12, y + 1.12, 3, 20)
    m -= prism(R(190, 34, 5), 2.4, 20) + klocek(80, 90, 10, 60, 4.4, 20)
    st = lambda q, y: q.rotate((90, 0, 0)).translate((0, y + 1, 3))
    return [("podstawa|base", m), ("panel_przod|front_panel", a), ("panel_tyl|back_panel", b)], m + st(a, -21) + st(b, 21)


@projekt(93, "kwiat-w-doniczce", "flower-in-a-pot", 16, kam=(-78, 16),
         uz=("Wciśnij łodygę w ziemię, a kwiat na jej czubek. Nie trzeba podlewać.", "Press the stem into the soil and the flower onto its tip. No watering needed."))
def kwiat():
    n = 10
    zew = obrot([(0, 0), (21, 0), (22, 1), (27.3, 31.4), (30, 34.5), (30.5, 36), (30.5, 43), (29.5, 44), (0, 44)], n)
    m = zew - obrot([(0, 38), (26.5, 38), (27.5, 50), (0, 50)], n)
    zi = suma(Manifold.sphere(1, 12).scale((3.2, 3.2, 2.2)).translate((r * np.cos(a), r * np.sin(a), 37.8)) for r, a in [(6 + 17 * ((i * .618) % 1), i * 2.4) for i in range(36)])
    m += zi
    m -= klocek(-3.6, 3.6, -2.35, 2.35, 12, 60)
    lod = LineString([(0, 0), (0, 40), (4, 70), (2, 100), (0, 118)]).buffer(2.6, 12).union(box(-3.5, -25, 3.5, 3))
    li = [przes(platek(0, 38, 15, 1), 1.0, 30, -58), przes(platek(0, 32, 13, 1), 3.4, 58, 54)]
    zyl = unary_union([przes(LineString([(0, 4), (0, 33)]).buffer(.4), 1.0, 30, -58), przes(LineString([(0, 4), (0, 27)]).buffer(.4), 3.4, 58, 54)])
    s = fazowany(gladko(unary_union([lod, *li]), .8), 0, 4.5, .8) - prism(zyl, 3.9, 9)
    s += prism(box(-2.6, 116, 2.6, 126), 0, 4.5)
    k = relief(KWIATY["slonecznik"](33), 0, 2.6, 2.2)
    k += prism(P(0, 0, 13), 0, 2) - suma(Manifold.sphere(1.1, 10).translate((2.3 * np.sqrt(i) * np.cos(i * 2.4), 2.3 * np.sqrt(i) * np.sin(i * 2.4), 7.6)) for i in range(30))
    kw = k
    # kwiat drukuje sie przodem do gory; gniazdo to osobna klamra wciskana w dwa otwory z tylu
    ot = suma(walec(2.1, -1, 2.6, x, 0) for x in (-9, 9))
    kw -= ot
    kl = fazowany(R(25, 10, 2), 0, 7.4, .5) - klocek(-2.78, 2.78, -9, 9, -1, 4.6) + suma(walec(2.1, 7.3, 9.6, x, 0) for x in (-9, 9))
    wid = m + s.rotate((90, 0, 0)).translate((0, 2.25, 38))
    zz = 38 + 121
    T = lambda q, y: q.rotate((90, 0, 0)).translate((0, y, zz))
    wid += T(kw, -5.2) + T(kl, 2.2)
    return [("doniczka|pot", m), ("lodyga|stem", s), ("kwiat|flower", kw), ("klamra|clip", kl)], wid


@projekt(94, "bukiet-tulipanow", "tulip-bouquet", 16, kam=(-65, 14), tyl=False,
         uz=("Pięć tulipanów. Główkę nabij na łodygę. Pasują do skręconego wazonu z tego repo.", "Five tulips. Push each head onto its stem. They fit the twisted vase from this repo."))
def tulipany():
    def glowa(sk):
        h, N = 38.0, 60
        a = np.linspace(0, 2 * np.pi, 180, endpoint=False)
        w = []
        for i in range(N):
            z0, z1 = h * i / N, h * (i + 1) / N
            t = (z0 + z1) / 2 / h
            r = 4.6 + 9.6 * np.sin(np.pi * min(1, .06 + t * .92)) ** .62 - 3.4 * t ** 3
            f = 1 + .13 * t * np.abs(np.cos(1.5 * (a + sk * t)))
            g = Polygon(np.c_[r * f * np.cos(a), r * f * np.sin(a)])
            if t > .06:
                rw = unary_union([LineString([(0, 0), (40 * np.cos(q), 40 * np.sin(q))]).buffer(.35 + 9 * max(0, t - .74)) for q in np.radians((60, 180, 300)) - sk * t])
                g = g.difference(rw.difference(P(0, 0, r - 1.1 if t < .74 else 0.01)))
            if t > .8:
                g = g.difference(P(0, 0, max(.1, (t - .8) * 5 * (r - 1.8))))
            w.append(prism(g, z0, z1 + .01))
        return suma(w) - klocek(-2.42, 2.42, -2.42, 2.42, -1, 13) - Manifold.batch_hull([klocek(-2.42, 2.42, -2.42, 2.42, 12.9, 13), klocek(-.2, .2, -.2, .2, 15.4, 15.5)])
    out, wid = [], Manifold()
    for i in range(5):
        k = 1 if i % 2 else -1
        dl = 158 - 7 * (i % 3)
        li = Polygon([(0, 18), (k * 7, 34), (k * 17, 70), (k * 21, 96 - 4 * i), (k * 12, 78), (k * 2, 58)])
        s = unary_union([box(-2.3, 0, 2.3, dl), gladko(li, 1).buffer(.8)])
        s = fazowany(gladko(s, .5).union(box(-2.3, dl - 14, 2.3, dl)), 0, 4.6, .6)
        g = glowa(.5 * k + .1 * i)
        out += [(f"glowka_{i + 1}|head_{i + 1}", g), (f"lodyga_{i + 1}|stem_{i + 1}", s)]
        wid += (s.translate((0, 0, -2.3)).rotate((90, 0, 0)) + g.translate((0, 0, dl - 12.6))).rotate((0, (i - 2) * 9, 0)).rotate((6 * (-1) ** i, 0, 0)).translate(((i - 2) * 9, 7 * (-1) ** i, 0))
    return out, wid


@projekt(95, "pudelko-z-platkami", "petal-box", 16, kam=(-60, 34),
         uz=("Zawiasy drukują się od razu. Podnieś wszystkie płatki do góry, włóż prezent i załóż wieczko: trzyma je razem. Po zdjęciu wieczka ścianki rozkładają się jak kwiat.", "The hinges print in place. Lift all the petals, put the gift inside and put the lid on: it holds them together. Take it off and the walls fall open like a flower."))
def platki():
    a0, c, rz, t = 29.0, .4, 2.5, 3.0                                      # apotema denka, luz, promien zawiasu, grubosc
    x0 = a0 + 3.1
    szesc = lambda ap: Polygon([(ap / np.cos(np.pi / 6) * np.cos(q), ap / np.cos(np.pi / 6) * np.sin(q)) for q in np.radians(np.arange(30, 390, 60))])
    m = fazowany(szesc(a0), 0, t, .5) - prism(plaski(KWIATY["wisnia"](16), 1.0), t - .7, 9)
    out = Manifold()
    zy = lambda y0, y1: walec(rz, y0, y1, n=32).rotate((-90, 0, 0)).translate((x0, 0, rz)).trim_by_plane((0, 0, 1), 0)
    st = lambda r, y0, y1, r2: walec(r, y0, y1, r2=r2, n=32).rotate((-90, 0, 0)).translate((x0, 0, rz))
    for i in range(6):
        d = zy(-7, 7) + klocek(a0 - 2, x0, -7, 7, 0, t)
        d += st(1.75, 6.9, 8.9, .35) + st(.35, -8.9, -6.9, 1.75)
        m += (d - klocek(x0 + .4, x0 + 9, -7.1, 7.1, -1, .01)).rotate((0, 0, 60 * i))
        pl = Polygon([(x0 + 2.9, -16.4), (x0 + 38, -16.4), (x0 + 44, -9), (x0 + 46, 0), (x0 + 44, 9), (x0 + 38, 16.4), (x0 + 2.9, 16.4)])
        p = fazowany(gladko(pl, 1), 0, t, .5)
        zo = affinity.translate(affinity.rotate(plaski(KWIATY["stokrotka"](11), .9), 90, origin=(0, 0)), x0 + 23, 0)
        p -= prism(zo, t - .7, 9)
        for s in (-1, 1):
            y0, y1 = sorted((s * (7 + c), s * 14.6))
            p += zy(y0, y1) + klocek(x0, x0 + 5, y0, y1, 0, t)
            gn = walec(2.08, 7 + c - .01, 9.0 + c, r2=.65, n=32) if s > 0 else walec(.65, -9.0 - c, -7 - c + .01, r2=2.08, n=32)
            p -= gn.rotate((-90, 0, 0)).translate((x0, 0, rz))
        out += p.rotate((0, 0, 60 * i))
    assert luz(m, out) > .22, luz(m, out)
    zl = szesc(x0 + rz + .45)
    w = fazowany(zl.buffer(1.7, join_style=1), 0, 10, .7).trim_by_plane((0, 0, -1), -9.3) - prism(zl, 1.8, 30)
    w -= prism(affinity.scale(plaski(KWIATY["slonecznik"](27), 1.0), -1, 1, origin=(0, 0)), -1, .8)
    return [("pudelko|box", m + out, 7), ("wieczko|lid", w)], m + out + w.rotate((180, 0, 0)).translate((118, 0, 9.3))


@projekt(96, "drzewko-na-bizuterie", "jewellery-tree", 20, kam=(-62, 22),
         uz=("Wsuń obie połówki drzewka w siebie i wciśnij w krzyż na talerzyku. Kolczyki wieszasz w dziurkach i na gałązkach, resztę kładziesz na talerzyku.", "Slide the two halves of the tree into each other and press them into the cross in the dish. Hang earrings in the holes and on the branches and lay the rest in the dish."))
def drzewko():
    def pol(z):
        rng = np.random.default_rng(3 + z)
        g = [Polygon([(-7, 0), (7, 0), (4.4, 40), (3, 118), (-3, 118), (-4.4, 40)])]
        for i in range(6):
            for s in (-1, 1):
                y, l = 36 + 14.5 * i + 5 * (s > 0) + 3 * z, 45 - 5 * i + float(rng.uniform(-3, 3))
                pk = [(0, y), (s * l * .5, y + l * .28), (s * l, y + l * .42)]
                g.append(unary_union([LineString(pk[:2]).buffer(2.7), LineString(pk[1:]).buffer(2.1), LineString([pk[2], (pk[2][0] + s * 2.4, pk[2][1] + 5)]).buffer(1.9)]))
                for k in (.45, .8):
                    x = s * l * k
                    g.append(przes(platek(0, 14, 9.4, .7), x, y + l * .3 * k * 1.6, s * (-24 if k < .6 else -52)))
        q = gladko(unary_union(g).buffer(.01), .6)
        dz = [P(s * (45 - 5 * i) * .62, 36 + 14.5 * i + 5 * (s > 0) + 3 * z + (45 - 5 * i) * .31, .95, 12) for i in range(6) for s in (-1, 1)]
        q = q.union(box(-9, -5, 9, 4)).difference(unary_union(dz))
        return q
    a = pol(0).difference(box(-1.62, 60, 1.62, 200))
    b = pol(1).difference(box(-1.62, -20, 1.62, 60))
    a, b = (max(getattr(q, "geoms", [q]), key=lambda k: k.area) for q in (a, b))
    A, B = (prism(q, 0, 3.0) for q in (a, b))
    t = Manifold.batch_hull([prism(fala(46, 1.7, 12), 0, .1), prism(fala(51.6, 2.0, 12), 13, 13.1)]) - Manifold.batch_hull([prism(fala(44.4, 1.7, 12), 1.8, 1.9), prism(fala(50.2, 2.0, 12), 13.2, 13.3)])
    t += obrot([(0, 1.5), (13.5, 1.5), (12.4, 8), (0, 8)], 64)
    for q in (0, 90):
        t -= klocek(-9.15, 9.15, -1.6, 1.6, 2.6, 20).rotate((0, 0, q))
    wid = t + A.rotate((90, 0, 0)).translate((0, 1.5, 7.8)) + B.rotate((90, 0, 0)).rotate((0, 0, 90)).translate((-1.5, 0, 7.8))
    return [("talerzyk|dish", t), ("drzewko_1|tree_1", A), ("drzewko_2|tree_2", B)], wid


@projekt(97, "ramka-w-kwiaty", "flower-photo-frame", 20, kam=(72, 18),
         uz=("Zdjęcie 10 x 15 cm wsuwasz od góry w prowadnice z tyłu. Nóżkę wciśnij w szczelinę na dole pleców.", "A 10 x 15 cm photo slides in from the top into the rails at the back. Press the leg into the slot at the bottom of the back."))
def ramka():
    W, H = 130.0, 180.0
    zew = R(W, H, 7)
    okno = R(93, 143, 2)
    m = prism(zew, 0, 3.2) - prism(okno, -1, 9)
    m -= Manifold.batch_hull([prism(R(97, 147, 3), -.01, 0), prism(okno, 1.9, 2)])
    kw = []
    for x, y, r, n, k in ((-46, 68, 17, "slonecznik", 0), (47, 66, 14, "stokrotka", 10), (-50, 40, 9, "wisnia", 20), (22, 79, 8, "wisnia", 0), (-14, 80.5, 7.4, "stokrotka", 5), (48, 38, 8.6, "roza", 0), (46, -68, 17, "roza", 0), (-47, -67, 14, "wisnia", 14), (17, -80, 8, "stokrotka", 0), (-16, -80.5, 7.6, "roza", 0), (51, -39, 8.6, "stokrotka", 0), (-51, -41, 8, "slonecznik", 0)):
        kw.append((przes(plaski(KWIATY[n](r), .9), x, y, k), przes(obrys(KWIATY[n](r)), x, y, k)))
    for y in (-14, 12):
        for s in (-1, 1):
            li = przes(platek(0, 17, 8, 1), s * 56, y, s * 8)
            kw.append((li.difference(LineString([(s * 56, y), (s * 56 - s * 2, y + 16)]).buffer(.45)), li))
    m -= prism(unary_union([o.buffer(.9).difference(p) for p, o in kw]).intersection(zew.buffer(-1.2)).difference(R(98.5, 148.5, 3)), -1, .8)
    # tyl: prowadnice na zdjecie 102 x 152
    for s in (-1, 1):
        g = Polygon([(s * 51.6, 3.1), (s * 57, 3.1), (s * 57, 7.4), (s * 48.2, 7.4), (s * 48.2, 7.0), (s * 51.6, 4.1)])
        m += przod(g, -76, 78)
    m += bok(Polygon([(-76.4, 3.1), (-82, 3.1), (-82, 7.4), (-73.2, 7.4), (-73.2, 7.0), (-76.4, 4.1)]), -57, 57)
    m += klocek(-9, 9, -89, -76.5, 3.1, 11) - klocek(-2.15, 2.15, -90, -78, 5.0, 20)
    n = Polygon([(0, 0), (10.6, 0), (10.6, 4), (58, 0), (62, 0), (62, 4), (10, 78), (4, 78), (4, 14), (0, 11)])
    n = gladko(n.difference(gladko(Polygon([(13, 9), (49, 6), (13, 58)]), 1)), .4)
    n = prism(n, 0, 4.1)
    wid = m.rotate((90, 0, 0)).translate((0, 0, 90)) + n.transform(np.array([[0, 0, -1, 2.05], [-1, 0, 0, -5.4], [0, 1, 0, 1]], float))
    return [("ramka|frame", m), ("nozka|leg", n)], wid


@projekt(98, "sniezynki-na-okno", "window-snowflakes", 20, kam=(-88, 60), tyl=False,
         uz=("Sześć śnieżynek po 72 mm, każda ma oczko na nitkę. Na szybie przy grzejniku PLA może się wygiąć, więc powieś je wyżej.", "Six snowflakes, 72 mm each, with an eyelet for a thread. PLA can bend on a window right above a radiator, so hang them higher up."))
def sniezynki():
    out = []
    for i in range(6):
        rng = np.random.default_rng(20 + i)
        r = 33.0
        g = [LineString([(0, 0), (r, 0)]).buffer(1.25)]
        for k in range(3 + i % 2):
            x = 8 + (r - 11) * k / (2 + i % 2)
            l = float(rng.uniform(5, 12)) * (1 if k else .8) * (1 - .25 * (x > 26))
            a = np.radians(60 if i % 3 else 45)
            for s in (-1, 1):
                e = (x + l * np.cos(a), s * l * np.sin(a))
                g.append(LineString([(x, 0), e]).buffer(1.0))
                if i in (1, 4) and l > 7:
                    g.append(P(e[0], e[1], 1.8, 16))
                if i in (2, 5):
                    g.append(LineString([(x + l * .5 * np.cos(a), s * l * .5 * np.sin(a)), (x + l * .5 * np.cos(a) + 3.6, s * l * .5 * np.sin(a))]).buffer(.85))
        if i % 2 == 0:
            g.append(gwiazda(r, 0, 3.4, 6, .55))
        else:
            g.append(Polygon([(r - 3, 0), (r, 3), (r + 3.4, 0), (r, -3)]))
        ram = unary_union(g)
        q = unary_union([affinity.rotate(ram, 60 * j + 30, origin=(0, 0)) for j in range(6)])
        q = q.union(Polygon([(rr * np.cos(np.radians(60 * j)), rr * np.sin(np.radians(60 * j))) for j in range(6) for rr in (6.5 + 1.2 * (i % 3),)]))
        if i % 3 != 1:
            q = q.difference(gwiazda(0, 0, 4.4, 6, .5))
        h = [LineString([(rr * np.cos(np.radians(60 * j)), rr * np.sin(np.radians(60 * j))) for j in range(7)]).buffer(1.0) for rr in (13 + 2.4 * (i % 4),)]
        q = q.union(unary_union(h)).union(P(0, r + 4.4, 3.4)).difference(P(0, r + 4.8, 1.5))
        out.append((f"sniezynka_{i + 1}|snowflake_{i + 1}", prism(q.buffer(-.2).buffer(.4).buffer(-.2), 0, 2.0)))
    return out


@projekt(99, "gory-w-skali", "scale-mountain", 12, kam=(-120, 34),
         uz=("Wycinek Tatr 4 x 4 km w skali 1:36 000: Rysy (2503 m) i Morskie Oko. Wysokość jest w tej samej skali co reszta, nic nie jest podciągnięte. Dane wysokości: Terrain Tiles (Mapzen, AWS Open Data).", "A 4 x 4 km piece of the Tatra Mountains at a scale of 1:36,000: Rysy (2503 m) and the Morskie Oko lake. Heights use the same scale as everything else, nothing is exaggerated. Elevation data: Terrain Tiles (Mapzen, AWS Open Data)."))
def gory():
    from scipy.ndimage import gaussian_filter, map_coordinates
    d = np.load(TU / "dane" / "rysy.npz")
    h, mpx = gaussian_filter(d["h"].astype(float), .8), float(d["m"])
    a = 110.0
    sk = a / ((h.shape[0] - 1) * mpx)                                      # mm na metr
    n = h.shape[0] - 1

    def f(X, Y):
        return 4.0 + (map_coordinates(h, [(.5 - Y / a) * n, (X / a + .5) * n], order=1, mode="nearest") - h.min()) * sk
    m = teren(a, a, f, .4)
    assert abs(m.bounding_box()[5] - 4 - (h.max() - h.min()) * sk) < 1
    m -= prism(affinity.scale(unary_union([affinity.translate(napis("RYSY", 13), 0, 4), affinity.translate(napis("2503 m", 9), 0, -14)]), -1, 1, origin=(0, 0)), -1, .6)
    return [("gory|mountain", m)]


@projekt(100, "zegar-scienny", "wall-clock", 20, kam=(-90, 62), tyl=False,
         uz=("Tarcza 230 mm. Potrzebny jest kwarcowy mechanizm ze śrubą do 8 mm i wskazówkami do około 95 mm, za kilkanaście złotych. Przekładasz go od tyłu przez środek i dokręcasz nakrętką.", "The face is 230 mm. You need a quartz movement with a shaft of up to 8 mm and hands up to about 95 mm long. Put it through the middle from the back and tighten its nut."))
def zegar():
    r = 115.0
    kr = P(0, 0, r, 200)
    dz = siatka(kr, 26, 3.4, 1.15, 7)
    pola = [R(66, 66, 8)]
    cy = []
    for i in range(12):
        q = np.pi / 2 - 2 * np.pi * (i or 12) / 12
        x, y = 88 * np.cos(q), 88 * np.sin(q)
        t = affinity.translate(napis(str(i or 12), 19), 0, -9.5)
        cy.append(przes(t, x, y))
        pola.append(P(x, y, 17.5))
    pola.append(P(0, 0, r).difference(P(0, 0, r - 7)))
    m = prism(kr.difference(dz.difference(unary_union(pola))), 0, 2.4)
    m += prism(unary_union(cy), 2.3, 4.6) + prism(kr.difference(P(0, 0, r - 3.2, 200)), 2.3, 5.2)
    for i in range(60):
        if i % 5:
            q = 2 * np.pi * i / 60
            m += prism(przes(box(-1.6, -.6, 1.6, .6), (r - 5.4) * np.cos(q), (r - 5.4) * np.sin(q), np.degrees(q)), 2.3, 3.4)
    m -= walec(4.1, -1, 9) + walec(2.0, -1, 9, 0, 105.6)
    m = max(m.decompose(), key=lambda k: k.volume())
    return [("tarcza|face", m)]
