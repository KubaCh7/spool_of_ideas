"""Ozdoby. Wymiary w mm. Kazda funkcja zwraca liste (nazwa, bryla, (x, y)[, liczba kawalkow])."""
import sys
from pathlib import Path
import numpy as np
from manifold3d import Mesh
from skimage.measure import marching_cubes
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from bryly import Manifold, Point, Polygon, affinity, box, fala, napis, obrot, prism, skret  # noqa: E402

from rzezba import Rzezba  # noqa: E402


def z_pola(f, lo, hi, krok=.6):
    """Bryla z funkcji odleglosci: srodek tam, gdzie f < 0."""
    osie = [np.arange(a - 2 * krok, b + 2 * krok, krok) for a, b in zip(lo, hi)]
    X, Y, Z = np.meshgrid(*osie, indexing="ij")
    v = f(X, Y, Z)
    v[[0, -1]] = v[:, [0, -1]] = v[:, :, [0, -1]] = 5
    p, t, _, _ = marching_cubes(v.astype(np.float32), 0.0)
    p = p * krok + np.array([o[0] for o in osie])
    m = Manifold(Mesh(p.astype(np.float32), t.astype(np.uint32)))
    if m.volume() < 0:
        m = Manifold(Mesh(p.astype(np.float32), t[:, ::-1].astype(np.uint32)))
    assert m.volume() > 0, m.status()
    return m.simplify(.02)


def elipsa(X, Y, Z, c, r):
    k = np.sqrt(((X - c[0]) / r[0]) ** 2 + ((Y - c[1]) / r[1]) ** 2 + ((Z - c[2]) / r[2]) ** 2)
    return (k - 1) * min(r)


def kapsula(X, Y, Z, a, b, r):
    a, b = np.array(a, float), np.array(b, float)
    d = b - a
    t = np.clip(((X - a[0]) * d[0] + (Y - a[1]) * d[1] + (Z - a[2]) * d[2]) / (d @ d), 0, 1)
    return np.sqrt((X - a[0] - t * d[0]) ** 2 + (Y - a[1] - t * d[1]) ** 2 + (Z - a[2] - t * d[2]) ** 2) - r


def sklej(a, b, k=4.0):
    h = np.clip(.5 + .5 * (b - a) / k, 0, 1)
    return b * (1 - h) + a * h - k * h * (1 - h)


def kaczka():
    def f(X, Y, Z):
        E = lambda c, r: elipsa(X, Y, Z, c, r)
        d = E((0, 0, 15), (27, 20, 17))
        d = sklej(d, E((-22, 0, 25), (9, 8, 6)), 8)                        # kuper
        d = sklej(d, E((9, 0, 41), (14, 13.5, 13.5)), 5)
        for s in (-1, 1):
            d = sklej(d, E((-4, s * 18, 18), (14, 4.5, 8.5)), 1.5)
        dz = sklej(E((22, 0, 39.5), (9.5, 7, 3.2)), kapsula(X, Y, Z, (18, 0, 33), (24, 0, 37), 2.6), 3)
        d = sklej(d, dz, 1.2)
        for s in (-1, 1):
            d = np.minimum(d, E((18.6, s * 8.0, 45.5), (2.6, 2.6, 2.9)))
        return np.maximum(d, 2.0 - Z)
    return [("kaczka", z_pola(f, (-34, -25, 1), (34, 25, 57)).rotate((0, 0, -90)), (0, 0))]


def podpisz(k, wiersze):
    """Wglebiony napis na spodzie, w lustrze (czyta sie po odwroceniu kota). wiersze: (tekst, najwieksza szerokosc, wysokosc liter, linia pisma)."""
    q = k.bounding_box()
    for tekst, szer, wys, y in wiersze:
        g = napis(tekst, wys)
        g = affinity.scale(g, min(1, szer / (g.bounds[2] - g.bounds[0])), 1, origin=(0, 0))
        g = affinity.translate(affinity.scale(affinity.translate(g, -1.6, y), 1, -1, origin=(0, 0)), (q[0] + q[3]) / 2, (q[1] + q[4]) / 2)
        zapas = prism(g.buffer(.6), .05, .07) - k
        assert zapas.volume() < 1e-3, f"napis {tekst} wystaje poza spod: {zapas.volume() / .02:.2f} mm2"
        k -= prism(g, -1, .6)
    return k


def kot(napis_na_spodzie=(("MÓW NA MNIE", 34.0, 3.8, 1.4), ("PURRMAGEDDON", 42.0, 6.8, -7.2), ("miauuuuuuuu", 28.0, 3.4, -12.4))):
    def f(X, Y, Z):
        E = lambda c, r: elipsa(X, Y, Z, c, r)
        q = lambda c, r: ((np.abs((X - c[0]) / r[0]) ** 2.8 + np.abs((Y - c[1]) / r[1]) ** 2.8 + np.abs((Z - c[2]) / r[2]) ** 2.8) ** (1 / 2.8) - 1) * min(r)
        d = q((-3, 0, 14), (31, 18.5, 16))
        d = sklej(d, E((17, 0, 32), (13.5, 15.5, 12.5)), 5)
        for s in (-1, 1):                                                 # uszy: pelne stozki z zaokraglonym czubkiem
            def ucho(x0, y0, z0, z1, r0, r1):
                t = np.clip((Z - z0) / (z1 - z0), 0, 1)
                return (np.sqrt(((X - x0 + 2.0 * t) / .72) ** 2 + (Y - s * (y0 + 2.6 * t)) ** 2 + (np.maximum(Z - z1, 0) + np.maximum(z0 - Z, 0)) ** 2) - r0 - (r1 - r0) * t ** .9) * .68
            d = sklej(d, ucho(15, 8.2, 37, 52, 7.6, 1.1), 1.8)
            d = sklej(d, E((25, s * 8, 6), (8.5, 6, 6)), 2)                # lapki
        a = np.linspace(-2.6, -.75, 41)                                   # ogon owiniety przy boku, gladki: karby robily na gorze kropki ze szwow
        p = [(-3 + 33 * np.cos(w), 21 * np.sin(w), 5.2) for w in a]
        ogon = kapsula(X, Y, Z, p[0], p[1], 4.75)
        for i in range(1, 40):
            ogon = np.minimum(ogon, kapsula(X, Y, Z, p[i], p[i + 1], 4.75))
        d = sklej(d, ogon, 1.0)
        return d

    m = Rzezba((-40, -28, 0), (38, 28, 56), .25)
    X, Y, Z = np.meshgrid(*[(m.lo[i] + m.k * np.arange(m.n[i])).astype(np.float32) for i in range(3)], indexing="ij")
    m.d = f(X, Y, Z).astype(np.float32)

    # mina: liczona po jednej stronie i odbijana, wiec jest rowna
    def przod(y, z):
        t = np.linspace(40, 12, 561)
        v = m.wart(np.c_[t, np.full(561, y), np.full(561, z)])
        i = np.argmax(v < 0)
        return t[i - 1] + (t[i] - t[i - 1]) * v[i - 1] / (v[i - 1] - v[i])
    u, w, t = np.linspace(-1, 1, 17), np.linspace(0, np.pi, 15), np.linspace(0, 1, 14)
    rowki = [([(6.6 + 3.3 * q, 32.7 + 1.9 * q * q) for q in u], .62 + .14 * (1 - u ** 2)),                                   # oko
             ([(0, 28.3), (0, 27.9)] + [(1.75 - 1.75 * np.cos(q), 27.9 - 1.25 * np.sin(q)) for q in w], np.r_[.5, .5, np.linspace(.55, .45, 15)]),   # pyszczek
             ([(9.4 + 5 * q, 29.5 + 1.2 * q - .2 * np.sin(np.pi * q)) for q in t], .55 - .2 * t),                             # wasy
             ([(9.4 + 5 * q, 27.2 - .5 * q - .2 * np.sin(np.pi * q)) for q in t], .55 - .2 * t)]
    rowki = [(np.array([(przod(y, z) - .1, y, z) for y, z in pkt]), r) for pkt, r in rowki]
    nos = przod(0, 30.3) + .1
    for pkt, r in rowki:
        for s in (-1, 1):
            m.linia(pkt * (1, s, 1), r, .15, True)
    for q in np.linspace(0, 1, 9):                                        # spod noska schodzi skosem w glab pyska: nie wisi, wiec nie chce podpory
        m.elipsa((nos - 1.7 * q, 0, 30.4 - 1.9 * q), (1.5 - .5 * q, 2.0 - 1.1 * q, 1.4 - .6 * q), .4 if q == 0 else .1)
    m.sciana(1.2)
    k = m.bryla(.008)
    k = k.translate((0, 0, -k.bounding_box()[2]))
    return [("KOT_WERSJA_POLSKA", podpisz(k, napis_na_spodzie).rotate((0, 0, -90)), (0, 0))]    # mina do przodu stolu: szew z ustawienia "back" idzie po plecach


def kot_en():
    """Ten sam kot, napis na spodzie po angielsku."""
    k = kot((("CALL ME", 34.0, 3.8, 1.4), ("PURRMAGEDDON", 42.0, 6.8, -7.2), ("meowwwwwww", 28.0, 3.4, -12.4)))
    return [("LOAF_CAT_ENGLISH_VERSION", k[0][1], (0, 0))]


def kot_3x():
    """Dodatkowy: ten sam kot, 3 razy wiekszy w kazda strone."""
    return [("KOT_3x_DODATKOWY", kot()[0][1].scale((3, 3, 3)), (0, 0))]


def kot_3x_en():
    return [("LOAF_CAT_3x_EXTRA", kot_en()[0][1].scale((3, 3, 3)), (0, 0))]


def gyroid():
    a, k = 25.0, 2 * np.pi / 21

    def f(X, Y, Z):
        X, Y, Z = X + 9.81, Y + 5.82, Z + 1.75                    # przesuniecie, przy ktorym nic nie zaczyna sie w powietrzu
        g = np.sin(k * X) * np.cos(k * Y) + np.sin(k * Y) * np.cos(k * Z) + np.sin(k * Z) * np.cos(k * X)
        return np.abs(g) / (k * 1.5) - 1.15
    b = a + 1
    m = z_pola(f, (-b, -b, -b), (b, b, b), .55) ^ Manifold.cube((2 * a, 2 * a, 2 * a), True)
    return [("gyroid", max(m.decompose(), key=lambda q: q.volume()), (0, 0))]


def menger():
    a = 46.8
    m = Manifold.cube((a, a, a))
    for n in (3, 9):
        u = a / n
        g = Polygon()
        for i in range(n):
            for j in range(n):
                if i % 3 == 1 and j % 3 == 1:
                    g = g.union(box(i * u, j * u, (i + 1) * u, (j + 1) * u))
        d = prism(g, -1, a + 1)
        m = m - d - d.rotate((90, 0, 0)).translate((0, a, 0)) - d.rotate((0, -90, 0)).translate((a, 0, 0))
    return [("menger", m, (0, 0))]


def wazon():
    h = 125.0
    pr = lambda z: 1 + .30 * np.sin(np.pi * (z / h) ** .8 * .95) - .10 * (z / h)

    def b(d, z0):
        co, st = .5, Manifold()
        zz = np.append(np.arange(z0, h + 1e-6, co), [])
        th = np.linspace(0, 2 * np.pi, 360, endpoint=False)
        V = []
        for z in zz:
            r = (27 + 2.2 * np.abs(np.cos(5 * th)) ** .6) * pr(z) - d
            w = th + np.radians(70) * z / h
            V.append(np.c_[r * np.cos(w), r * np.sin(w), np.full(360, z)])
        n, m = 360, len(V)
        V = np.vstack(V + [[[0, 0, zz[0]]], [[0, 0, zz[-1]]]])
        j = np.arange(n)
        k = (j + 1) % n
        F = [np.c_[np.full(n, m * n), k, j], np.c_[np.full(n, m * n + 1), (m - 1) * n + j, (m - 1) * n + k]]
        for i in range(m - 1):
            F += [np.c_[i * n + j, i * n + k, (i + 1) * n + k], np.c_[i * n + j, (i + 1) * n + k, (i + 1) * n + j]]
        return Manifold(Mesh(V.astype(np.float32), np.vstack(F).astype(np.uint32)))
    zew, wew = b(0, 0), b(2.0, 3.0)
    return [("wazon", (zew - (wew + prism(Point(0, 0).buffer(20), h - 5, h + 5))), (0, 0))]


def rakieta():
    z = np.linspace(0, 1, 60)
    kad = [(0, 0), (6.5, 0), (7.4, 4), (6.0, 9), (11.5, 16)] + [(11.5 + 5.5 * np.sin(np.pi * q ** .9) * (1 - .25 * q) - 11.5 * q ** 3.2, 16 + 92 * q) for q in z[1:-1]] + [(.6, 108), (0, 108.4)]
    m = obrot(kad, 160)
    for zz, r in ((36, 17.2), (78, 13.9)):                                # obrecze
        m += obrot([(r - 6, zz - 2.2), (r - 1.4, zz - 2.2), (r + .3, zz - .5), (r + .3, zz + .5), (r - 1.4, zz + 2.2), (r - 6, zz + 2.2)], 160) ^ obrot([(0, 0)] + [(p + .9, q) for p, q in kad[4:-2]] + [(0, 109)], 160)
    for i in range(4):
        pl = Polygon([(5, 22), (13, 46), (20, 34), (27, 16), (28.5, 0), (24.5, 0), (20, 11), (12, 17)]).buffer(-.6).buffer(.6, 8)
        m += prism(pl, -1.7, 1.7).rotate((90, 0, 0)).rotate((0, 0, 45 + 90 * i)).trim_by_plane((0, 0, 1), 0)
    for zz, r, w in ((60, 5.2, 16.6), (48, 3.2, 17.2)):                   # okna
        o = Manifold.cylinder(1.5, r + 1.6, r + 1.0, 64) - Manifold.cylinder(3, r, r, 64).translate((0, 0, .6))
        m += (Manifold.cylinder(6, r + 1.6, r + 1.6, 64).translate((0, 0, -5.9)) + o).rotate((90, 0, 0)).translate((0, -w + .5, zz))
    return [("rakieta", m, (0, 0))]


PROJEKTY = {f.__name__: f for f in (kaczka, kot, kot_en, kot_3x, kot_3x_en, gyroid, menger, wazon, rakieta)}
