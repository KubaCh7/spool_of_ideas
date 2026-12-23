"""Rzeczy uzytkowe. Wymiary w mm. Kazda funkcja zwraca liste (nazwa, bryla, (x, y)[, liczba kawalkow])."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "narzedzia"))
from bryly import Manifold, Point, LineString, Polygon, affinity, box, fala, fazowany, obrot, prism, skret, unary_union  # noqa: E402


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


def kable():
    m = fazowany(box(-46, -16, 46, 16).buffer(-7).buffer(7, 32), 0, 17, 1.2)
    for i in range(5):
        x = -34 + 17 * i
        r = 3.4 if i < 4 else 4.2
        q = Point(x, 9.6).buffer(r, 32).union(Polygon([(x - r * .68, 9.6), (x + r * .68, 9.6), (x + r * .68, 15), (x + r + 1.2, 18), (x - r - 1.2, 18), (x - r * .68, 15)]))
        m -= prism(q, -40, 40).rotate((90, 0, 0))
    return [("organizer", m, (0, 0))]


PROJEKTY = {f.__name__: f for f in (klips, pudelko, kubek, kable)}
