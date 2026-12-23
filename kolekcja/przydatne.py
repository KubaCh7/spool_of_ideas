"""Rzeczy uzytkowe. Wymiary w mm. Kazda funkcja zwraca liste (nazwa, bryla, (x, y)[, liczba kawalkow])."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "narzedzia"))
from bryly import Manifold, Point, LineString, Polygon, affinity, box, fala, fazowany, obrot, prism, skret, unary_union  # noqa: E402


def stojak_telefon():
    sz, g = 52.0, 2.3
    p0, p1, p2, top = (9.6, 21.0), (6.1, 12.4), (20, 6.7), (54, 90)
    linie = [[p0, p1, p2, top], [p1, (2, g), (86, g), (43, 63)], [p2, (22, g)]]
    r = unary_union([LineString(q).buffer(g, 12) for q in linie])
    r = r.buffer(2, 12).buffer(-2, 12)
    m = fazowany(r, 0, sz, .6)
    # okno na wtyczke: przez dno kolyski i przednia nozke, z daszkiem 45 stopni; warga z przodu zostaje cala
    okno = Polygon([(9.4, 9.0), (18.2, 5.0), (19.5, 12), (11.5, 16)]).union(Polygon([(-4, 6.2), (9.8, 6.2), (19, 5.2), (12, 13), (8.2, 9.8), (-4, 9.8)]))
    z = sz / 2 - 8
    m -= prism(okno, z, z + 13)
    for i in range(24):
        q = okno.intersection(affinity.translate(okno, .2 * i, 0)).buffer(-.12 * i)
        if not q.is_empty:
            m -= prism(q, z + 13 + .2 * i - .01, z + 13.2 + .2 * i)
    return [("stojak", m, (0, 0))]


def klips():
    dl = 115.0
    pret = prism(Point(0, 3.0).buffer(3.3, 48).intersection(box(-9, 0, 9, 9)), 0, dl)
    pret = pret.rotate((90, 0, 0)).translate((0, dl, 0))
    pret += fazowany(box(-7, -7, 7, 1).buffer(-2).buffer(2, 12), 0, 5.4, .6)
    o = Point(0, 5.4).buffer(5.7, 64).intersection(box(-9, .3, 9, 20)).difference(Point(0, 5.4).buffer(3.65, 48)).difference(Polygon([(-2.5, 5.4), (2.5, 5.4), (3.6, 20), (-3.6, 20)]))
    rura = prism(o, 0, dl - 3).rotate((90, 0, 0)).translate((0, dl - 3, 0))
    return [("pret", pret, (0, 0)), ("rura", rura, (22, 0))]


def pudelko():
    g, lead = fala(21.6, 1.0, 4), 28.0
    h, sz = 38.0, 9.0
    rad = 27.0
    rowki = unary_union([Point((rad + .55) * np.cos(a), (rad + .55) * np.sin(a)).buffer(1.25, 12) for a in np.linspace(0, 2 * np.pi, 40, endpoint=False)])
    zew = Point(0, 0).buffer(rad, 128)
    m = fazowany(zew, 0, h, 1.0) - prism(rowki, 4, h - 4)
    gw = skret(g, sz, 360 * sz / lead, co=.3) ^ obrot([(0, 0), (24, 0), (24, sz - 1.4), (21.2, sz), (0, sz)])
    m += gw.translate((0, 0, h - .02))
    m -= obrot([(0, 2.4), (17.5, 2.4), (18.8, 3.7), (18.8, h + 20), (0, h + 20)])
    w = fazowany(zew, 0, sz + 3.6, 1.0) - prism(rowki, 3, sz + 8) - skret(g.buffer(.36), sz + 1.6, 360 * (sz + 1.6) / lead, co=.3).translate((0, 0, 2.6))
    zl = w.rotate((180, 0, 0)).translate((0, 0, h + sz + 3.6))             # sprawdzenie: jest kat, przy ktorym pokrywka siedzi bez kolizji
    assert min((zl.rotate((0, 0, a)) ^ m).volume() for a in range(0, 90, 3)) < .05
    return [("pudelko", m, (0, 0)), ("pokrywka", w, (60, 0))]


def kubek():
    h = 96.0

    def b(q, w):
        d = skret(q, w / 2, 32, co=.5)
        return d + d.mirror((0, 1, 0)).rotate((0, 0, 32)).translate((0, 0, w / 2 - .01))
    osm = lambda d: Polygon([((40 - d) * np.cos(a), (40 - d) * np.sin(a)) for a in np.linspace(0, 2 * np.pi, 9)[:-1]]).buffer(-3).buffer(3, 16)
    zew, wew = b(osm(0), h), b(osm(2.5), h)
    return [("kubek", zew - wew.trim_by_plane((0, 0, 1), 3.0) - prism(Point(0, 0).buffer(60), h - .1, h + 5), (0, 0))]


def karty():
    kat = 38
    pr = [(92, 0), (128, 0), (129, 1), (129, 24), (128, 25), (117.5, 25), (117.5, 19), (105, 19), (105, 13), (93, 13), (92, 12)]
    m = obrot(pr, 720)
    t = np.tan(np.radians(16))
    for r, z in ((97, 13), (109.5, 19), (121, 25)):
        m -= obrot([(r - 9 * t, z - 9), (r - 9 * t + 1.25, z - 9), (r + 1.25 + .8 * t + .5, z + .8 + .01), (r + .8 * t - .5, z + .8 + .01)], 720)
    a = np.radians(kat)
    klin = Polygon([(0, 0), (300 * np.cos(a), -300 * np.sin(a)), (400, 0), (300 * np.cos(a), 300 * np.sin(a))])
    m ^= prism(klin.intersection(Point(0, 0).buffer(129.5, 256)).difference(Point(0, 0).buffer(91.5, 256)).buffer(-4).buffer(4, 24), -1, 40)
    return [("trzymak", m.rotate((0, 0, 90)), (0, 0))]


def kable():
    m = fazowany(box(-46, -16, 46, 16).buffer(-7).buffer(7, 32), 0, 17, 1.2)
    for i in range(5):
        x = -34 + 17 * i
        r = 3.4 if i < 4 else 4.2
        q = Point(x, 9.6).buffer(r, 32).union(Polygon([(x - r * .68, 9.6), (x + r * .68, 9.6), (x + r * .68, 15), (x + r + 1.2, 18), (x - r - 1.2, 18), (x - r * .68, 15)]))
        m -= prism(q, -40, 40).rotate((90, 0, 0))
    return [("organizer", m, (0, 0))]


def stojak_sluchawki():
    gr, sz = 18.0, 28.0
    pod = affinity.scale(Point(0, 0).buffer(1, 128), 56, 48)
    b = fazowany(pod, 0, 7, 1.4) + Manifold.batch_hull([prism(box(-22, -17, 22, 17).buffer(-5).buffer(5, 16), 6.5, 6.6), prism(box(-19, -14, 19, 14).buffer(-5).buffer(5, 16), 17, 17.1)])
    w = .15
    b -= prism(box(-sz / 2 - w, -gr / 2 - w, sz / 2 + w, gr / 2 + w), 2.4, 30)
    for x in (-9, 0, 9):
        for s in (-1, 1):
            b += prism(Polygon([(x - .9, s * (gr / 2 + w + .1)), (x, s * (gr / 2 - .15)), (x + .9, s * (gr / 2 + w + .1))]), 2.3, 15.5)
    # slupek lezy na plecach: obrys od przodu
    h = 222.0
    luk = Point(0, h - 78).buffer(78, 128)
    glowa = luk.intersection(box(-37, h - 40, 37, h + 1)).difference(Point(0, h - 78).buffer(66, 128))
    konce = unary_union([Point(s * 36.5, h - 9.5).buffer(6.5, 32) for s in (-1, 1)])
    trzon = Polygon([(-sz / 2, 0), (sz / 2, 0), (sz / 2, 40), (10, 90), (10, h - 40), (22, h - 9), (-22, h - 9), (-10, h - 40), (-10, 90), (-sz / 2, 40)])
    g = unary_union([glowa, konce, trzon]).buffer(5, 24).buffer(-5, 24).difference(LineString([(0, 48), (0, 78)]).buffer(5, 24))
    g = unary_union([g, box(-sz / 2, 0, sz / 2, 20)])
    return [("podstawa", b, (0, 0)), ("slupek", fazowany(g, 0, gr, .8), (105, 60))]


PROJEKTY = {f.__name__: f for f in (stojak_telefon, klips, pudelko, kubek, karty, kable, stojak_sluchawki)}
