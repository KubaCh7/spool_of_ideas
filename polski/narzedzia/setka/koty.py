"""41-50: koty."""
from functools import lru_cache
import fidgety as F
import ozdoby as O
from rzezba import Rzezba
from .wspolne import *  # noqa: F403

LEZY = np.array([[0, 0, 1, 0], [1, 0, 0, 0], [0, 1, 0, 0]], float)


def spod(k, wiersze, cx, cy):
    """Napis na spodzie wokol punktu (cx, cy): (tekst, najwieksza szerokosc, wysokosc, linia pisma)."""
    for t, sz, wys, y in wiersze:
        g = napis(t, wys)
        g = affinity.scale(g, min(1, sz / (g.bounds[2] - g.bounds[0])), 1, origin=(0, 0))
        g = affinity.translate(affinity.scale(affinity.translate(g, 0, y), 1, -1, origin=(0, 0)), cx, cy)
        assert (prism(g.buffer(.5), .05, .07) - k).volume() < 1e-3, f"napis {t} wystaje"
        k -= prism(g, -1, .6)
    return k


@lru_cache
def chlebek(zly=False, krok=.25, fun=None):
    """Kot chlebek jako pole odleglosci, przodem do +x. zly: polozone uszy, wsciekle oczy, najezony grzbiet."""
    E, sk = O.elipsa, O.sklej

    def f(X, Y, Z):
        q = lambda c, r: ((np.abs((X - c[0]) / r[0]) ** 2.8 + np.abs((Y - c[1]) / r[1]) ** 2.8 + np.abs((Z - c[2]) / r[2]) ** 2.8) ** (1 / 2.8) - 1) * min(r)
        d = sk(q((-3, 0, 14), (31, 18.5, 16)), E(X, Y, Z, (17, 0, 32), (13.5, 15.5, 12.5)), 5)
        for s in (-1, 1):
            t = np.clip((Z - 37) / (52 - 37), 0, 1)
            wy, wx = (7.0, -7.0) if zly else (2.6, -2.0)
            u = (np.sqrt(((X - 15 - wx * t) / .72) ** 2 + (Y - s * (8.2 + wy * t)) ** 2 + (np.maximum(Z - 52 + 4 * zly, 0) + np.maximum(37 - Z, 0)) ** 2) - 7.6 + 6.5 * t ** .9) * .68
            d = sk(sk(d, u, 1.8), E(X, Y, Z, (25, s * 8, 6), (8.5, 6, 6)), 2)
        a = np.linspace(-2.6, -.75, 41)
        p = [(-3 + 33 * np.cos(w), 21 * np.sin(w), 5.2) for w in a]
        og = O.kapsula(X, Y, Z, p[0], p[1], 4.75)
        for i in range(1, 40):
            og = np.minimum(og, O.kapsula(X, Y, Z, p[i], p[i + 1], 4.75))
        return sk(d, og, 1.0)

    m = Rzezba((-40, -28, 0), (38, 28, 56), krok)
    X, Y, Z = np.meshgrid(*[(m.lo[i] + m.k * np.arange(m.n[i])).astype(np.float32) for i in range(3)], indexing="ij")
    m.d = f(X, Y, Z).astype(np.float32)

    def przod(y, z):
        t = np.linspace(40, 12, 561)
        v = m.wart(np.c_[t, np.full(561, y), np.full(561, z)])
        i = np.argmax(v < 0)
        return t[i - 1] + (t[i] - t[i - 1]) * v[i - 1] / (v[i - 1] - v[i])
    u, w, t = np.linspace(-1, 1, 17), np.linspace(0, np.pi, 15), np.linspace(0, 1, 14)
    if zly:
        oko = [([(3.2 + 6.8 * q, 34.0 + 3.6 * q) for q in t], .8 + 0 * t), ([(4.0 + 5.4 * q, 33.4 - 1.6 * np.sin(np.pi * q) + 2.6 * q) for q in t], .55 + 0 * t),
               ([(6.7, 34.4), (6.7, 33.0)], np.r_[.55, .55])]
        pysk = [([(0, 28.3), (0, 27.6)] + [(4.4 * q, 27.6 - 2.6 * q ** 2) for q in t], np.full(16, .6)), ([(2.0, 26.8), (2.5, 25.0), (3.0, 26.4)], np.r_[.4, .3, .4])]
    else:
        oko = [([(6.6 + 3.3 * q, 32.7 + 1.9 * q * q) for q in u], .62 + .14 * (1 - u ** 2))]
        pysk = [([(0, 28.3), (0, 27.9)] + [(1.75 - 1.75 * np.cos(q), 27.9 - 1.25 * np.sin(q)) for q in w], np.r_[.5, .5, np.linspace(.55, .45, 15)])]
    wasy = [([(9.4 + 5 * q, 29.5 + 1.2 * q - .2 * np.sin(np.pi * q)) for q in t], .55 - .2 * t), ([(9.4 + 5 * q, 27.2 - .5 * q - .2 * np.sin(np.pi * q)) for q in t], .55 - .2 * t)]
    ro = [(np.array([(przod(y, z) - .1, y, z) for y, z in pk]), r) for pk, r in oko + pysk + wasy]
    nos = przod(0, 30.3) + .1
    for pk, r in ro:
        for s in (-1, 1):
            m.linia(pk * (1, s, 1), r, .15, True)
    for q in np.linspace(0, 1, 9):
        m.elipsa((nos - 1.7 * q, 0, 30.4 - 1.9 * q), (1.5 - .5 * q, 2.0 - 1.1 * q, 1.4 - .6 * q), .4 if q == 0 else .1)
    if zly:                                                                # najezona siersc na grzbiecie
        for i, x in enumerate(np.linspace(2, -25, 8)):
            z = np.interp(0, *zip(*sorted((float(m.wart([[x, 0, h]])[0]), h) for h in np.linspace(24, 40, 65))))
            m.kapsula((x, 0, z - 3), (x - 2.0, 0, z + 5.2 - .25 * abs(i - 3)), 3.0, .7, .6)
    if fun:
        fun(m)
    m.sciana(1.6)
    k = m.bryla(.01)
    return k.translate((0, 0, -k.bounding_box()[2]))


@projekt(41, "purrmageddon-na-plecach", "purrmageddon-on-its-back", 12, kam=(-60, 38),
         uz=("Na plecach, czyli na spodzie, ma napis. Przetrzyj płytę przed drukiem, bo napis drukuje się na samym stole.", "It has text on its back, which is the bottom of the print. Wipe the plate before printing, the text prints directly on it."))
def na_plecach(en=False):
    m = Rzezba((-46, -30, 0), (52, 30, 42), .28)
    m.elipsa((-4, 0, 12.5), (29, 19.5, 15.5))
    m.elipsa((26, 0, 14), (15, 16.5, 13.5), 5)
    for s in (-1, 1):
        m.kapsula((34, s * 9, 7.5), (46.5, s * 14.5, 6.6), 7.0, 1.5, 2.2)       # uszy leza na stole
        m.kapsula((8, s * 11, 18), (13, s * 9.5, 31), 5.2, 4.4, 2.0)              # przednie lapki w gore
        m.kapsula((-20, s * 12, 15), (-23, s * 13, 30), 7.5, 5.0, 2.5)            # tylne
        for c, r in (((13, s * 9.5, 35.0), .5), ((-23, s * 13, 34.6), .55)):
            for d in (-1.6, 1.6):
                m.linia([(c[0] + 3.4, c[1] + d, c[2] - 3.2), (c[0] + .6, c[1] + d, c[2] + .3)], r, .1, True)
    a = np.linspace(0, 1, 20)
    m.linia([(-30 - 10 * np.sin(2.2 * q), -4 - 20 * q, 5.4) for q in a], 5.0 - 1.0 * a, 1.2)
    gora = lambda x, y: float(np.interp(0, *zip(*sorted((float(m.wart([[x, y, z]])[0]), z) for z in np.linspace(12, 40, 113)))))
    li = lambda pk, r: m.linia([(x, y, gora(x, y) - .1) for x, y in pk], r, .1, True)
    t = np.linspace(0, 1, 14)
    for s in (-1, 1):                                                      # mina na wierzchu glowy, brzuch w strone -x
        li([(27.5 + 2.0 * (2 * q - 1) ** 2, s * (6.8 + 3.2 * (2 * q - 1))) for q in t], .62)
        li([(22.2 - 1.3 * np.sin(np.pi * q), s * 3.5 * q) for q in t], .5)
        li([(23.4 + 1.2 * q, s * (9 + 4.4 * q)) for q in t], .42)
        li([(21.0 - .6 * q, s * (9 + 4.2 * q)) for q in t], .42)
    m.elipsa((24.4, 0, gora(24.4, 0) + .1), (1.3, 1.9, .9), .3)
    li([(-2 - 10 * q, 0) for q in t], .4)
    m.sciana(2.4)
    k = m.bryla(.01)
    k = k.translate((0, 0, -k.bounding_box()[2]))
    k = spod(k, (("CALL ME" if en else "MÓW NA MNIE", 26.0, 3.6, 4.6), ("PURRMAGEDDON", 38.0, 6.0, -3.6), ("meowwwwwww" if en else "miauuuuuuuu", 24.0, 3.2, -9.0)), -4, 0)
    return [("kot|cat", bez_wysepek(k.rotate((0, 0, -90)), .12))]


@projekt(42, "purrmageddon-obudzony", "purrmageddon-awake", 12, kam=(-110, 22),
         uz=("Ten sam rozmiar co śpiący, więc można postawić je obok siebie. Na spodzie ma krótki napis.", "The same size as the sleeping one, so you can put them side by side. There is a short text on the bottom."))
def obudzony(en=False):
    k = O.podpisz(chlebek(True), (("WHO WOKE ME?" if en else "KTO MNIE OBUDZIŁ?", 40.0, 4.2, 1.0), ("PURRMAGEDDON", 42.0, 6.8, -8.2)))
    return [("kot|cat", k.rotate((0, 0, -90)))]


def sylwetki():
    """Cztery pozy z boku: (obrys, rowki)."""
    el = lambda x, y, a, b: affinity.translate(affinity.scale(P(0, 0, 1), a, b, origin=(0, 0)), x, y)
    ucho = lambda x, y, k: przes(Polygon([(-3.6, 0), (3.6, 0), (.6, 8)]), x, y, k)
    oko = lambda x, y: LineString([(x + 2 * np.cos(a), y + 1.5 * np.sin(a)) for a in np.linspace(np.pi, 2 * np.pi, 10)]).buffer(.45)
    was = lambda x, y: unary_union([LineString([(x, y + d), (x + 5, y + 2 * d)]).buffer(.35) for d in (-.8, .8)])
    A = unary_union([gladko(box(-24, 0, 20, 20).buffer(-9).buffer(9), .1), box(-20, 0, 18, 9).buffer(-1).buffer(1), P(15, 21, 10), ucho(9.5, 28, 14), ucho(19, 28.5, -14), LineString([(-20, 3.6), (-29, 3.6)]).buffer(3.6)])
    B = unary_union([el(-2, 14, 13, 14), box(-13, 0, 14, 10).buffer(-2).buffer(2), el(3, 30, 9.6, 9), ucho(-2.5, 36, 14), ucho(7.5, 36.5, -14), LineString([(8, 14), (12, 3.4)]).buffer(3.4), LineString([(-10, 3.4), (-19, 4), (-23, 10)]).buffer(3.2)])
    C = unary_union([LineString([(-17, 18), (-8, 23), (4, 22), (14, 18)]).buffer(7), LineString([(-17, 16), (-18, 3.4)]).buffer(3.4), LineString([(13, 16), (14, 3.4)]).buffer(3.4), LineString([(-10, 18), (-9, 3.4)]).buffer(3.2), LineString([(6, 18), (6, 3.4)]).buffer(3.2),
                     P(23, 24, 8.4), ucho(18.4, 30, 14), ucho(26.6, 30.2, -14), LineString([(-22, 20), (-29, 27), (-27, 34)]).buffer(2.8)])
    D = unary_union([el(0, 9, 26, 9), box(-22, 0, 26, 7).buffer(-2).buffer(2), P(25, 9.5, 9.2), ucho(20.5, 16, 18), ucho(29.5, 16, -14), LineString([(-22, 4), (-33, 3.4)]).buffer(3.2)])
    out = []
    for g, (x, y) in ((A, (18, 20)), (B, (6, 30)), (C, (25.5, 23.6)), (D, (28, 9.4))):
        g = gladko(g.intersection(box(-60, 0, 60, 60)), .9)
        out.append((g, unary_union([oko(x - 3.4, y), P(x + 4.6, y - 2.4, .8), was(x - 7.5, y - 4)])))
    return out


@projekt(43, "wieza-kotow", "cat-stack", 20, kam=(-75, 24),
         uz=("Stawiajcie po kolei jednego kota na drugim. Kto zawali wieżę, ten przegrywa. Osiem kotów w czterech pozach.", "Take turns putting one cat on top of another. Whoever knocks the tower down loses. Eight cats in four poses."))
def wieza_kotow():
    out, B = [], []
    for i, (g, r) in enumerate(sylwetki()):
        m = fazowany(g, 0, 15, 1.0) - prism(r, 14.3, 20)
        m -= prism(r, -1, .7)
        B.append(m)
        out += [(f"kot_{i + 1}{q}|cat_{i + 1}{q}", m) for q in "ab"]
    st = lambda m, x, z: m.rotate((90, 0, 0)).translate((x, 7.5, z))
    wid = st(B[3], -36, 0) + st(B[0], 34, 0) + st(B[2], -34, 20.6) + st(B[1], 33, 34.6)
    return out, wid


@projekt(44, "ruchomy-kot", "articulated-cat", 16, kam=(-60, 45), tyl=False,
         uz=("Wychodzi z drukarki już złożony. Za pierwszym razem poruszaj każdym stawem delikatnie, aż puści.", "It comes off the printer already assembled. The first time, move every joint gently until it breaks free."))
def ruchomy_kot():
    t = 10.0
    g = F.sylwetka([(-104, 3.2), (-96, 4.4), (-60, 5.0), (-44, 6.4), (-34, 13), (-14, 14), (6, 12.5), (20, 10), (27, 9.0), (31, 14), (40, 18), (50, 16), (57, 10), (60, 4)])
    nogi = [LineString([(x, s * 8), (x + 3, s * 17), (x + 10, s * 21)]).buffer(5.0, 16) for x in (-31, 11) for s in (-1, 1)]
    uszy = [Polygon([(33, s * 13), (46, s * 15), (32, s * 27)]).buffer(1.0, 8) for s in (-1, 1)]
    j = [(-90, .8), (-76, .85), (-62, .9), (-47, .95), (-10, 1.25), (22, 1.1)]
    d = []
    gl = Manifold.sphere(1, 64).scale((15, 16.5, 8)).translate((43, 0, t - 1.5)).trim_by_plane((0, 0, 1), t - .4)
    r = []
    for s in (-1, 1):
        r += [LineString([(44.5 + 1.8 * q * q, s * (7 + 3 * q)) for q in np.linspace(-1, 1, 14)]).buffer(.55), LineString([(51.2, 0), (52.6, s * 1.8), (51.8, s * 3.6)]).buffer(.5)]
    gl -= prism(unary_union(r), 0, 40) - Manifold.sphere(1, 64).scale((14.2, 15.7, 7.2)).translate((43, 0, t - 1.5))
    gl += Manifold.sphere(1, 32).scale((1.7, 2.1, 1.5)).translate((50.2, 0, t + 5.1))
    d.append((43, gl))
    for x in (-40, -34, -28, -22, 3, 9):
        if F.wolne(x, j, 1.5):
            d.append((x, prism(LineString([(x, -7), (x + 2.6, 0), (x, 7)]).buffer(.9), t - .5, t + .9)))
    m, n = F.ruchomy(unary_union([g, *nogi, *uszy]), j, t, d)
    return [("kot|cat", m, n)]


@projekt(45, "kocia-zakladka", "cat-bookmark", 12, kam=(-88, 62), tyl=False,
         uz=("Pasek wkładasz między kartki, na zewnątrz zostaje głowa i łapki. Dwie sztuki: jedna śpi, druga patrzy.", "The strip goes between the pages, the head and paws stay outside. You get two: one asleep, one watching."))
def zakladka():
    out = []
    for i, spi in enumerate((True, False)):
        gl = affinity.scale(P(0, 0, 1), 17, 13.5).buffer(0)
        uszy = unary_union([Polygon([(s * 15.6, 4), (s * 13.5, 21), (s * 3.5, 11.5)]).buffer(1, 8) for s in (-1, 1)])
        lapy = unary_union([przes(affinity.scale(P(0, 0, 1), 5.2, 4.6), s * 8.5, -14.5) for s in (-1, 1)])
        pas = R(24, 128, 5)
        g = unary_union([gladko(unary_union([gl, uszy]), 1.0), lapy, affinity.translate(pas, 0, -70)])
        m = prism(g, 0, 1.0) + prism(gladko(unary_union([gl, uszy]), 1.0).buffer(-.5), .9, 1.5) + prism(lapy.buffer(-.4), .9, 1.7)
        f = [Polygon([(-1.8, -2.2), (1.8, -2.2), (0, -4)]).buffer(.4)]
        for s in (-1, 1):
            f += [LineString([(s * 7 + 3.2 * q, 1 + (2.0 * q * q if spi else 0)) for q in np.linspace(-1, 1, 12)]).buffer(.5)] if spi else [przes(affinity.scale(P(0, 0, 1), 2.9, 3.2), s * 7, 1.4).difference(przes(affinity.scale(P(0, 0, 1), .9, 2.4), s * 7, 1.4))]
            f += [LineString([(0, -4.2), (s * 2, -6.2), (s * 4, -5.2)]).buffer(.4), LineString([(s * 11, -2.6), (s * 16, -1.8)]).buffer(.35), LineString([(s * 11, -4.8), (s * 15.6, -5.8)]).buffer(.35)]
            f += [LineString([(s * 8.5 + d, -18.4), (s * 8.5 + d, -15.6)]).buffer(.35) for d in (-1.6, 1.6)]
        m -= prism(unary_union(f), 1.0, 5)
        for y in (-40, -58, -76, -94, -112):                               # slady lapek na pasku
            q = unary_union([affinity.scale(P(0, 0, 1), 2.6, 2.1)] + [P(2.9 * np.cos(a), .4 + 3.4 * np.sin(a), .95, 16) for a in np.radians((35, 72, 108, 145))])
            m -= prism(przes(q, 4 if (y // 18) % 2 else -4, y, -12), .5, 5)
        out.append((f"zakladka_{'spi' if spi else 'patrzy'}|bookmark_{'asleep' if spi else 'watching'}", m))
    return out


@projekt(46, "kot-na-dlugopis", "pen-holding-cat", 12, kam=(-125, 24),
         uz=("Długopis kładziesz w rynience na grzbiecie, za głową. Mieści grubość do 12 mm.", "Lay the pen in the groove on its back, behind the head. Fits pens up to 12 mm thick."))
def kot_dlugopis():
    k = chlebek().scale((1.2, 1.2, 1.2))
    b = k.bounding_box()
    m = k - (Manifold.cylinder(90, 6.4, 6.4, 64, True).rotate((90, 0, 0)) + klocek(-6.4, 6.4, -45, 45, 0, 30)).translate((-17, 0, 35.0))
    assert b[5] > 40
    return [("kot|cat", m.rotate((0, 0, -90)))]


@projekt(47, "skarbonka-chlebek", "loaf-cat-money-box", 20, kam=(-118, 26),
         uz=("Monety wchodzą przez szczelinę na grzbiecie (28 x 3,4 mm), a wyjmujesz je od spodu, wykręcając korek palcami.", "Coins go in through the slot on its back (28 x 3.4 mm) and come out at the bottom when you pull the plug out."))
def skarbonka():
    def wnetrze(m):
        X, Y, Z = np.meshgrid(*[(m.lo[i] + m.k * np.arange(m.n[i])).astype(np.float32) for i in range(3)], indexing="ij", sparse=True)
        dach = (Z + 1.05 * np.maximum(np.abs(Y) - 1.2, 0) + 1.05 * np.maximum(np.maximum(X - 8, -22 - X), 0) - 26.5) * .69
        wn = np.maximum(np.maximum(m.d + 1.15, dach), 2.6 - Z)
        m.d = np.maximum(m.d, -wn).astype(np.float32)
        szcz = np.maximum(np.maximum(np.abs(X + 7) - 7.0, np.abs(Y) - .85), 20 - Z)
        m.d = np.maximum(m.d, -szcz).astype(np.float32)
        otw = np.maximum(np.sqrt((X + 5) ** 2 + Y ** 2) - 9.0, Z - 8)
        m.d = np.maximum(m.d, -otw).astype(np.float32)
    k = chlebek(krok=.3, fun=wnetrze).scale((2, 2, 2))
    kor = walec(20.5, 0, 1.6) + obrot([(0, 1.5), (17.75, 1.5), (17.75, 4), (18.15, 4.8), (17.6, 6), (0, 6)], 96) - obrot([(0, 3), (15.8, 3), (15.8, 9), (0, 9)], 96)
    kor -= klocek(-9, 9, -1, 1, -1, .9)
    kor -= suma(klocek(12, 22, -.8, .8, 1.7, 9).rotate((0, 0, a)) for a in range(0, 360, 45))
    k -= walec(21, -1, 1.7, -10, 0)
    return [("kot|cat", k.rotate((0, 0, -90))), ("korek|plug", kor)], k.rotate((0, 0, -90))


@projekt(48, "koci-klin-do-drzwi", "cat-door-wedge", 20, zmiany={**TYL, "wall_loops": "4"}, kam=(50, 22),
         uz=("Wsuń cienki koniec pod drzwi. Rośnie od 2 do 22 mm, więc pasuje do większości szpar. Drukowany na boku, żeby się nie rozwarstwiał.", "Push the thin end under the door. It rises from 2 to 22 mm, so it fits most gaps. Printed on its side so the layers don't split."))
def klin():
    g, r = sylwetki()[0]
    k = 1.15
    kot = affinity.scale(g, -k, k, origin=(0, 0))
    ro = affinity.scale(r, -k, k, origin=(0, 0))
    w = Polygon([(-70, 0), (50, 0), (50, 20), (44, 22), (-6, 22), (-70, 2)])
    dx, dy = 22, 21
    p = gladko(unary_union([w, affinity.translate(kot, dx, dy)]), .7)
    for i in range(14):
        p = p.difference(P(-62 + 8 * i, -.6, 1.3, 12))
    p = p.difference(gladko(Polygon([(-20, 5), (38, 5), (38, 15), (-2, 15)]), 1.5))
    m = fazowany(p, 0, 36, 1.0)
    m -= prism(affinity.translate(ro, dx, dy), 35.3, 40) + prism(affinity.translate(ro, dx, dy), -1, .7)
    return [("klin|wedge", m)], m.transform(LEZY)


@projekt(49, "zawieszka-na-klamke", "door-hanger", 20, kam=(-88, 58), tyl=False,
         uz=("Otwór 62 mm wchodzi na klamkę od boku. Napis jest po polsku, wersja angielska leży w folderze english.", "The 62 mm hole slips onto the handle from the side. The text is in English, the Polish version is in the polski folder."))
def zawieszka_klamka(en=False):
    g = R(92, 216, 12).difference(P(0, 62, 31, 96)).difference(Polygon([(0, 78), (60, 84), (60, 66), (0, 60)]))
    m = fazowany(gladko(g, 2), 0, 2.4, .5)
    s, r = sylwetki()[0]
    s, r = (affinity.translate(affinity.scale(q, 1.32, 1.32, origin=(0, 0)), 3, -34) for q in (s, r))
    m += prism(s, 2.3, 3.6) + prism(s.buffer(-1), 3.5, 4.2)
    m -= prism(r, 3.4, 9)
    for i, (x, y, w) in enumerate(((-26, 4, 7), (-18, 12, 9), (-7, 21, 11.5))):
        m += wypukly("z" if i < 2 else "Z", w, x, y, 2.4, 1.0, 12)
    m += wypukly("DO NOT WAKE" if en else "NIE BUDZIĆ", 9.0 if en else 10.5, 0, -58, 2.4, 1.0)
    m += wypukly("the beast" if en else "bestii", 11, 0, -78, 2.4, 1.0)
    return [("zawieszka|hanger", m)]


@projekt(50, "kocia-miarka-wzrostu", "cat-growth-chart", 20, kam=(-80, 58), tyl=False,
         uz=("Pięć pasków po 20 cm łączysz na zatrzaski w jeden, od 80 do 180 cm. Pierwszy zawieś tak, żeby jego dolna krawędź była 80 cm od podłogi (dwa otwory na gwoździki). Kota wciśnij na suwak: przesuwa się po pasku i wskazuje wzrost łapą.", "Five 20 cm strips lock together into one, from 80 to 180 cm. Hang the first one so its lower edge is 80 cm above the floor (two holes for small nails). Press the cat onto the slider: it moves along the strip and points at the height with its paw."))
def miarka_wzrostu():
    out, B = [], []
    czop = Polygon([(-5, -.1), (-8, 8), (8, 8), (5, -.1)])
    for i in range(5):
        g = box(-17, 0, 17, 200)
        if i < 4:
            g = g.union(affinity.translate(gladko(czop, .4), 0, 199.9))
        if i:
            g = g.difference(affinity.translate(czop.buffer(.15), 0, 0).union(box(-5.2, -1, 5.2, .1)))
        dz = siatka(box(-16, 12, 6, 198), 13, 3, 1.2, 2.5).difference(unary_union([box(-20, y - 9, 8, y + 9) for y in (0, 100, 200)]))
        g = g.difference(dz)
        for y in (30, 170):
            g = g.union(P(-7, y, 4.2)).difference(P(-7, y, 1.5))
        m = prism(g, 0, 2.0)
        zn = [box(17 - (10 if c % 10 == 0 else 7.5 if c % 5 == 0 else 4.6), c * 10 - .35, 18, c * 10 + .35) for c in range(1, 20)]
        m -= prism(unary_union(zn), 1.4, 5)
        for c, y in ((80 + 20 * i, 6.5), (90 + 20 * i, 100)):
            m = grawer(m, str(c), 7, -5, y if c % 20 else 14 if i else 6, 2.0, .7)
        B.append(m)
        out.append((f"pasek_{80 + 20 * i}|strip_{80 + 20 * i}", m))
    s, r = sylwetki()[1]
    kot = fazowany(gladko(s.union(LineString([(6, 20), (22, 20)]).buffer(2.6)), .5), 0, 4.4, .7)
    kot -= prism(r, 3.7, 9)
    kot -= suma(klocek(x - 1.35, x + 1.35, 6 - .16, 18.16, -1, 9) for x in (-7, 5))
    c = box(-19.6, -1.6, 19.6, 4.6).difference(box(-17.4, 0, 17.4, 2.5)).difference(box(-13.5, 2, 13.5, 9)).union(box(-8.2, -5.7, -5.8, -1)).union(box(3.8, -5.7, 6.2, -1))
    suw = prism(gladko(c, .3), 0, 12)
    out += [("kot|cat", kot), ("suwak|slider", suw)]
    wid = suma(b.translate((44 * i, 0, 0)) for i, b in enumerate(B)) + (kot.translate((0, -12, 2.0 + 1.7)) + suw.rotate((-90, 0, 0)).translate((0, -6, 2.4))).translate((44, 90, 0))
    return out, wid
