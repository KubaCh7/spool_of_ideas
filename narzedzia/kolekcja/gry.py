"""Gry i lamiglowki. Wymiary w mm. Kazda funkcja zwraca liste (nazwa, bryla, (x, y)[, liczba kawalkow])."""
import sys
from functools import lru_cache
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from bryly import Manifold, bez_wysepek, Point, LineString, Polygon, affinity, box, fazowany, napis, prism, uloz, unary_union  # noqa: E402
import trimesh  # noqa: E402

ZL = (1 + 5 ** .5) / 2


def kosc(wierzch, r, wys, etykiety=None):
    """Foremna kosc wpisana w kule r, z cyframi na scianach (przeciwlegle sumuja sie do n+1)."""
    v = np.array(wierzch, float)
    v *= r / np.linalg.norm(v[0])
    t = trimesh.convex.convex_hull(v)
    fc = []
    for n in t.face_normals:
        if not any(np.dot(n, q) > .999 for q in fc):
            fc.append(n)
    fc = np.array(fc)
    m = Manifold.hull_points(v)
    numery, wolny = {}, 1
    for i in np.argsort(-fc @ np.array([.3, .5, .81])):
        if i not in numery:
            p = int(np.argmin(fc @ fc[i]))
            a, b = (wolny, len(fc) + 1 - wolny) if wolny % 2 else (len(fc) + 1 - wolny, wolny)
            numery[i], numery[p] = a, b
            wolny += 1
    dol = fc[int(np.argmin(fc[:, 2]))]
    for i, n in enumerate(fc):
        d = max(v @ n)
        na = v[np.isclose(v @ n, d, atol=1e-4)]
        g = na - na.mean(0)
        y = g[0] / np.linalg.norm(g[0])                                    # gora cyfry w strone wierzcholka
        x = np.cross(y, n)
        cy = napis(str(numery[i]), wys)
        cy = affinity.translate(cy, 0, -wys / 2)
        if str(numery[i]) in "69" and len(fc) > 6:
            cy = cy.union(box(-wys * .3, -wys * .5 - 1.5, wys * .3, -wys * .5 - .7))
        for w in [q for p in getattr(cy, "geoms", [cy]) for q in p.interiors]:       # mostek w 0, 6, 8, 9: srodek nie jest luzna wysepka
            c = Polygon(w).centroid
            cy = cy.difference(box(c.x - .35, c.y, c.x + .35, wys))
        gl, os = .7, n
        if .1 < n @ dol < .99:                                             # sciany pochylone w dol: ciecie poziomo i lekko w gore, zeby krawedz cyfry nie wisiala
            gl, os = .4, n - (n @ dol) * dol
            os = os / np.linalg.norm(os) - .12 * dol
            os = os / (os @ n)
        k = prism(cy, -gl, 2)
        M = np.c_[x, y, os, na.mean(0)]
        m -= k.transform(M)
    o = np.cross(dol, [0, 0, -1.0])                                       # poloz na scianie
    s, c = np.linalg.norm(o), -dol[2]
    if s < 1e-9:
        return m
    k = o / s
    K = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]])
    return m.transform(np.c_[np.eye(3) + s * K + (1 - c) * K @ K, np.zeros(3)])


def kosci():
    w = lambda *a: [np.array(p) for p in a]
    osm = w((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))
    szes = [(a, b, c) for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)]
    dwun = szes + [q for a in (-1, 1) for b in (-1, 1) for q in ((0, a / ZL, b * ZL), (a / ZL, b * ZL, 0), (a * ZL, 0, b / ZL))]
    dwud = [q for a in (-1, 1) for b in (-1, 1) for q in ((0, a, b * ZL), (a, b * ZL, 0), (a * ZL, 0, b))]
    s = Manifold.sphere(12.6, 96)
    czesci = [("k6", kosc(szes, 14.7, 9) ^ s, (0, 0)), ("k8", kosc(osm, 15.5, 6.5), (30, 0)), ("k12", kosc(dwun, 14.5, 5.2), (0, 32)), ("k20", kosc(dwud, 15.5, 4.6), (32, 32))]
    return uloz([(n, bez_wysepek(k, .12), p) for n, k, p in czesci], 70)


def tangram():
    a, l, r = 84.0, .25, 3.0
    q = a / 4
    p = [[(0, 0), (4, 0), (2, 2)], [(0, 0), (2, 2), (0, 4)], [(4, 0), (4, 2), (3, 1)], [(2, 2), (3, 1), (4, 2), (3, 3)],
         [(1, 3), (2, 2), (3, 3)], [(0, 4), (1, 3), (3, 3), (2, 4)], [(4, 2), (4, 4), (2, 4)]]
    p = [Polygon(x) for x in p]
    assert abs(sum(x.area for x in p) - 16) < 1e-9 and abs(unary_union(p).area - 16) < 1e-9
    tacka = fazowany(box(-r, -r, a + r, a + r).buffer(-2).buffer(2, 8), 0, 6.4, .8) - prism(box(-.25, -.25, a + .25, a + .25), 1.6, 9)
    tacka -= Manifold.cylinder(9, 9, 9, 64, True).translate((a / 2, -r - 1, 6))
    out = [("tacka", tacka, (0, 0))]
    for i, x in enumerate(p):
        g = affinity.scale(x, q, q, origin=(0, 0)).buffer(-l, join_style=2)
        c = g.centroid
        out.append((f"klocek_{i + 1}", fazowany(g, 0, 5.0, .6), (a + 12 + (c.x * 1.3), c.y * 1.3 - a / 2 * 1.3)))
    return uloz(out)


def hanoi():
    s = 45.0
    g = box(-1.5 * s, -22.5, 1.5 * s, 22.5).buffer(-10).buffer(10, 32)
    m = fazowany(g, 0, 5, 1.0)
    for x in (-s, 0, s):
        m += Manifold.cylinder(33.0, 3.8, 3.8, 64).translate((x, 0, 4.9)) + Manifold.cylinder(1.6, 3.8, 2.4, 64).translate((x, 0, 37.85)) + Manifold.cylinder(1.6, 5.4, 3.8, 64).translate((x, 0, 4.9))
    out = [("podstawa", m, (0, 0))]
    for i in range(6):
        r = 21.5 - 2.4 * i
        d = fazowany(Point(0, 0).buffer(r, 96), 0, 4.8, 1.0) - Manifold.cylinder(20, 4.3, 4.3, 64, True) - Manifold.cylinder(1.9, 6.1, 4.2, 64).translate((0, 0, -.01))
        out.append((f"krazek_{i + 1}", d, (-46 + 46 * (i % 3), 50 + 44 * (i // 3))))
    return uloz(out)


def kolko_krzyzyk():
    k, a = 26.0, 90.0
    m = fazowany(box(-a / 2, -a / 2, a / 2, a / 2).buffer(-6).buffer(6, 24), 0, 5, .8)
    for x in (-k, 0, k):
        for y in (-k, 0, k):
            m -= prism(box(x - 11.4, y - 11.4, x + 11.4, y + 11.4).buffer(-2).buffer(2, 12), 2.2, 9)
    out = [("plansza", m, (0, 0))]
    o = Point(0, 0).buffer(10.4, 64).difference(Point(0, 0).buffer(5.6, 48))
    x = unary_union([LineString([(-7.4, -7.4 * s), (7.4, 7.4 * s)]).buffer(2.7, 16) for s in (-1, 1)])
    for i in range(5):
        out.append((f"kolko_{i + 1}", fazowany(o, 0, 6, .8), (60 + 24, -48 + 24 * i)))
        out.append((f"krzyzyk_{i + 1}", fazowany(x, 0, 6, .8), (60 + 50, -48 + 24 * i)))
    return uloz(out)


SOMA = [[(0, 0, 0), (1, 0, 0), (0, 1, 0)], [(0, 0, 0), (1, 0, 0), (2, 0, 0), (0, 1, 0)], [(0, 0, 0), (1, 0, 0), (2, 0, 0), (1, 1, 0)], [(0, 0, 0), (1, 0, 0), (1, 1, 0), (2, 1, 0)],
        [(0, 0, 0), (1, 0, 0), (0, 1, 0), (1, 0, 1)], [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 1, 1)], [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)]]


def soma():
    a, l = 16.0, .12
    out = []
    for i, k in enumerate(SOMA):
        m = Manifold()
        for z in (0, 1):
            g = unary_union([box(x * a, y * a, x * a + a, y * a + a) for x, y, q in k if q == z])
            if not g.is_empty:
                g = g.buffer(-l, join_style=2)
                zostaje = unary_union([box(x * a, y * a, x * a + a, y * a + a) for x, y, q in k if q == 1])
                m += fazowany(g, z * a, z * a + a - l, .8) if z == 0 else prism(g.buffer(-.8, join_style=2), a - 1.2, a + 1) + fazowany(g, a - l, 2 * a - l, .8)
        out.append((f"klocek_{i + 1}", m, (58 * (i % 3), 42 * (i // 3))))
    return uloz(out)


PENTO = {"F": "110 011 010", "I": "11111", "L": "1000 1111", "N": "1100 0111", "P": "11 11 10", "T": "111 010 010", "U": "101 111", "V": "100 100 111", "W": "100 110 011", "X": "010 111 010", "Y": "0100 1111", "Z": "110 010 011"}


@lru_cache
def uklad_pentomino(w=10, h=6):
    """Jedno rozwiazanie 6x10, szukane na bieco."""
    formy = {}
    for n, s in PENTO.items():
        b = [(x, y) for y, r in enumerate(s.split()) for x, c in enumerate(r) if c == "1"]
        zb = set()
        for f in range(2):
            for _ in range(4):
                b = [(-y, x) for x, y in b]
                q = sorted((y, x) for x, y in b)
                y0, x0 = q[0]
                zb.add(tuple((x - x0, y - y0) for y, x in q))
            b = [(-x, y) for x, y in b]
        formy[n] = sorted(zb)
    pole, wyn = {}, {}

    def szukaj():
        for y in range(h):
            for x in range(w):
                if (x, y) not in pole:
                    for n in "IXVWTZULNFYP":
                        if n in wyn:
                            continue
                        for f in formy[n]:
                            c = [(x + dx, y + dy) for dx, dy in f]
                            if all(0 <= p < w and 0 <= q < h and (p, q) not in pole for p, q in c):
                                for k in c:
                                    pole[k] = n
                                wyn[n] = c
                                if szukaj():
                                    return True
                                for k in c:
                                    del pole[k]
                                del wyn[n]
                    return False
        return True
    assert szukaj()
    return wyn


def pentomino():
    a, l = 10.0, .2
    u = uklad_pentomino()
    tacka = fazowany(box(-3, -3, 103, 63).buffer(-2).buffer(2, 8), 0, 6.6, .8) - prism(box(-.25, -.25, 100.25, 60.25), 1.6, 9)
    tacka -= Manifold.cylinder(9, 9, 9, 64, True).translate((50, -4, 6))
    out = [("tacka", tacka, (0, 0))]
    for i, (n, c) in enumerate(u.items()):
        g = unary_union([box(x * a, y * a, x * a + a, y * a + a) for x, y in c]).buffer(-l, join_style=2)
        out.append((f"klocek_{n}", fazowany(g, 0, 5.4, .6), (-75 + 50 * (i % 4), 66 + 42 * (i // 4))))
    return uloz(out)


PROJEKTY = {f.__name__: f for f in (kosci, tangram, hanoi, kolko_krzyzyk, soma, pentomino)}
