"""Rzezbione figurki. Kazda funkcja zwraca liste (nazwa, bryla, (x, y)[, liczba kawalkow])."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from bryly import bez_wysepek  # noqa: E402
from rzezba import Rzezba, baza, jedn  # noqa: E402

LP = (-1, 1)


def luk(pkt, n=24):
    """Gladka krzywa (Catmull-Rom) przez punkty; kolumny za trzecia to np. promien."""
    p = np.array(pkt, float)
    p = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]])
    out = []
    for i in range(1, len(p) - 2):
        for t in np.linspace(0, 1, n, endpoint=False):
            a, b, c, d = p[i - 1:i + 3]
            out.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(out + [p[-2]])


def maine_coon():
    """Siedzacy maine coon."""
    m = Rzezba((-38, -35, 0), (32, 28, 82), .3)
    # tulow, zad, lapy
    m.elipsa((-9, 0, 16), (16.5, 13, 17))
    m.elipsa((-4, 0, 27), (12.5, 11, 15), 6)
    m.elipsa((2, 0, 37), (10.5, 10.5, 12), 6)
    for s in LP:
        m.elipsa((-5, s * 11.5, 13), (14.5, 8.8, 13.5), 1.6)                    # udo
        m.elipsa((9, s * 13.5, 3.6), (10, 5.0, 4.6), 2.5)                 # tylna lapa
        m.linia([(6, s * 6, 31), (11.5, s * 6, 19), (13.0, s * 5.8, 5)], [7, 5.4, 4.6], 3)
        m.elipsa((16.2, s * 6.0, 3.6), (6.8, 5.2, 4.6), 2)                # przednia lapa
    m.elipsa((8, 0, 22), (5, 5, 16), 4)                                   # wypelnienie miedzy lapami
    m.elipsa((7.5, 0, 35), (10, 11.5, 12), 4)                             # kryza
    m.elipsa((11.5, 0, 31), (6.5, 7.5, 10), 3)
    # ogon: puszysty, owiniety przy prawym boku az pod przednie lapy
    og = luk([(-20, 4, 9, 6), (-27, -6, 8, 7.2), (-22, -17, 7.6, 8), (-8, -22.5, 7.4, 8), (8, -21.5, 7, 7.6), (20, -15, 6, 6.2), (24.5, -7, 4.6, 4.2), (24.5, -2, 3.6, 2.2)], 7)
    m.linia(og[:, :3], og[:, 3], 1.6)
    # glowa
    g = np.array((9.0, 0, 53.5))
    G = lambda x, y, z: g + (x, y, z)
    m.elipsa(g, (12, 12.6, 11), 3)
    for s in LP:
        m.elipsa(G(1, s * 6.8, -4.5), (8.5, 6.4, 6.5), 3)                 # policzki
        m.elipsa(G(8.6, s * 5.2, 5.9), (3.2, 4.4, 2.0), 2.5)              # luk brwiowy
    m.linia([G(7, 0, 5), G(11.5, 0, 1.0), G(14.6, 0, -2.6)], [3.2, 2.3, 2.1], 1.6)   # nos
    m.elipsa(G(11.2, 0, -6.4), (5.2, 5.0, 4.4), 2)                        # kufa
    m.elipsa(G(10.5, 0, -10.2), (4.4, 3.7, 2.8), 1.5)                     # broda
    m.elipsa(G(6, 0, -13.5), (7, 7, 6), 4)
    uszy = []
    for s in LP:
        a, b = G(-1.0, s * 7.6, 6.0), G(-2.5, s * 11.6, 20.0)
        os = jedn(b - a)
        przod = jedn(np.array((1.0, s * .55, 0)) - os * (np.array((1.0, s * .55, 0)) @ os))
        bok = np.cross(os, przod)
        H = np.linalg.norm(b - a)
        uszy.append((a, os, bok, przod))

        def ucho(X, Y, Z, d=0.0, gl=0.0):
            p = [X - a[0], Y - a[1], Z - a[2]]
            t, u, v = (sum(p[i] * w[i] for i in range(3)) for w in (os, bok, przod))
            v = v - gl
            q = np.clip(t / H, -.3, 1)
            sz = 7.8 * np.sqrt(np.clip(1 - q, 0, 1.3)) * (1 - .25 * np.clip(q, 0, 1)) - d
            gr = 4.6 * np.clip(1 - .72 * q, .2, 1.2) - d
            w = np.sqrt((u / np.maximum(sz, .15)) ** 2 + (v / np.maximum(gr, .15)) ** 2)
            return np.maximum((w - 1) * np.minimum(np.maximum(sz, .2), np.maximum(gr, .2)) * .85, np.maximum(t - H, -t - 4))
        lo, hi = np.minimum(a, b) - 9, np.maximum(a, b) + 9
        m.funkcja(ucho, lo, hi, 1.2)
        m.funkcja(lambda X, Y, Z: ucho(X, Y, Z, 1.5, 3.0), lo + (0, 0, 14.5), hi, .6, True)
        m.linia([b - os * 2.5, b + os * 1.0 + (0, s * .2, 0), b + os * 3.0 + (-.4, s * .6, 0)], [1.5, 1.05, .5], .6)    # pedzelek
    m.sciana(0)

    # futro: kierunki
    ogon = og[:, :3]
    st = jedn(np.gradient(ogon, axis=0))

    def przy_ogonie(p):
        o = np.linalg.norm(p[:, None] - ogon[None], axis=2)
        i = o.argmin(1)
        return o[np.arange(len(p)), i] - og[i, 3], i

    def pole(p):
        x, y, z = p.T
        v = np.stack([-.25 * np.ones(len(p)), .25 * np.sign(y) * np.minimum(np.abs(y) / 6, 1), -np.ones(len(p))], -1)
        glowa = z > g[2] - 9 - .35 * (x - g[0])
        r = p - G(13.5, 0, -1)
        v[glowa] = (jedn(r) * (1, 1.3, 1) + (-.6, 0, -.12))[glowa]
        czub = glowa & (z > g[2] + 5)
        v[czub] = np.stack([-np.ones(len(p)), .1 * np.sign(y), -.2 * np.ones(len(p))], -1)[czub]
        tyl = glowa & (x < g[0] - 5) & (z <= g[2] + 5)
        v[tyl] = np.stack([-.3 * np.ones(len(p)), .1 * np.sign(y), -np.ones(len(p))], -1)[tyl]
        ud = (z < 26) & (np.abs(y) > 8) & (x > -26)
        v[ud] += (.35, 0, 0)
        w, i = przy_ogonie(p)
        t = w < 2.4
        if t.any():                                                       # na ogonie wlosy ida do konca i rozchodza sie na boki
            q = jedn(p - ogon[i])
            v[t] = (st[i] + q * .1 + (0, 0, .25) * np.sign(p[:, 2:] - ogon[i][:, 2:]))[t]
        return v
    lico = lambda p: (p[:, 0] > g[0] + 6.0) & (p[:, 2] > g[2] - 9.5 - .3 * (p[:, 0] < g[0] + 10)) & (p[:, 2] < g[2] + 5) & (np.abs(p[:, 1]) < 9.5)
    lapki = lambda p: ((p[:, 2] < 8.5) & (p[:, 0] > 11) & (przy_ogonie(p)[0] > 1)) | ((p[:, 2] < 6) & (p[:, 0] > 2) & (przy_ogonie(p)[0] > 1))
    ucho_ = lambda p: (p[:, 2] > g[2] + 8.5) & (np.abs(p[:, 1]) > 3)
    dol = lambda p: p[:, 2] < .9

    # kepki: wystajace pasma na kryzie, policzkach i ogonie
    rng = np.random.default_rng(4)
    kep = m.punkty(4.6, lambda p: ~dol(p) & ~lico(p) & ~lapki(p) & ~ucho_(p), 3)
    n = m.normalna(kep)
    v = jedn(pole(kep))
    v = jedn(v - n * np.sum(v * n, -1, keepdims=True))
    w, _ = przy_ogonie(kep)
    for p, nn, vv, ww in zip(kep, n, v, w):
        kryza = p[2] > 20 and p[0] > 1 and p[2] < g[2] - 6
        L = 9 if kryza or ww < 1 else 5.5
        h = 1.0 if kryza else .7 if ww < 1 else .1 if p[2] > g[2] - 6 else .4
        q = p + vv * L * .5
        b = m.rzut(p + vv * L, 3)[0]
        m.linia([p - nn * .9, (p + q) / 2 + nn * h * .5 - nn * .8, m.rzut(q, 3)[0] + nn * (h - .9), b - nn * .25], [1.1, 1.75, 1.5, .5], .7)
    # rowki wlosow
    m.futro(m.punkty(1.25, lambda p: ~dol(p) & ~lico(p) & ~lapki(p) & ~ucho_(p), 5), pole, 6.5, .46, .16, 5, 6, .1)
    m.futro(m.punkty(1.15, lambda p: (lico(p) & (p[:, 0] < g[0] + 9.5) | (p[:, 2] > g[2] + 4) & ~ucho_(p)), 7), pole, 2.6, .34, .05, 3, 8)
    m.futro(m.punkty(1.5, lambda p: ucho_(p) & (m.normalna(p)[:, 0] < .1), 9), lambda p: np.tile((0., 0, 1), (len(p), 1)), 3.5, .36, .05, 3, 10)

    for a, os, bok, przod in uszy:                                        # wlosy w uszach
        for i in range(7):
            u = -4.6 + 1.5 * i
            h = 10 - .45 * abs(i - 3) ** 1.6
            m.linia([a + bok * u * .85 + os * .5 + przod * 1.0, a + bok * u + os * h * .5 + przod * .3, a + bok * u * .72 + os * h - przod * 1.1], [1.1, .85, .4], .3)

    # pyszczek
    for s in LP:
        o = G(9.2, s * 5.0, .6)
        ks = jedn(np.array((1.0, s * .34, .05)))
        R = baza((0, s * 1.0, .28), ks)
        m.elipsa(o + ks * .6, (4.0, 3.3, 2.2), .4, R, True)               # oczodol
        m.elipsa(o - ks * .9, (3.6, 3.1, 3.0), 0, R)                      # galka
        for znak, dd in ((1, .75), (-1, .55)):                            # powieki
            q = [o + R @ np.array((3.9 * np.cos(a), znak * 3.0 * np.sin(a) ** .85, .9 * np.sin(a) + .2)) for a in np.linspace(.02, np.pi - .02, 14)]
            m.linia(q, dd, .3)
        z = o - ks * .9 + ks * 2.95
        m.linia([z + R @ np.array((.0, t, -abs(t) * .28)) for t in np.linspace(-2.1, 2.1, 7)], [.3, .5, .62, .68, .62, .5, .3], 0, True)   # zrenica
        m.elipsa(G(13.6, s * 2.5, -6.2), (3.5, 2.9, 2.7), .8)             # poduszki wasow
        for i, (a, b) in enumerate(((.6, .7), (.1, -.5), (1.4, -.2), (1.0, -1.6))):
            m.elipsa(G(16.6 - .5 * a, s * (2.2 + a), -6.0 + b), (.4,) * 3, 0, None, True)
        for i, (dz, dl) in enumerate(((1.3, 9), (-.2, 10), (-1.7, 9))):   # wasy lezace na policzku
            t = np.linspace(0, 1, 9)
            q = m.rzut(np.c_[g[0] + 14 - 9.5 * t, s * (5.2 + dl * .75 * t), g[2] - 5.6 + dz * (1 + 1.2 * t) - 1.5 * t * t], 10)
            m.linia(q, np.linspace(.5, .3, 9), .15)
    m.elipsa(G(16.5, 0, -2.5), (1.7, 2.3, 1.2), .3)
    m.elipsa(G(16.5, 0, -3.3), (1.6, 1.3, 1.3), .5)                      # nosek
    for s in LP:
        m.elipsa(G(17.9, s * 1.35, -3.3), (.7, .5, .4), 0, None, True)
        m.linia([G(17.4, 0, -5.8), G(17.2, s * .9, -7.3), G(16.4, s * 2.6, -8.3), G(14.6, s * 4.3, -8.2)], [.42, .45, .45, .3], 0, True)
    m.linia([G(18.0, 0, -3.8), G(17.4, 0, -6.0)], .4, 0, True)
    # palce i pazurki
    for s in LP:
        for c, r, ys, x0 in (((16.2, s * 6.0, 3.6), 6.8, (-1.75, 0, 1.75), 22.4), ((9, s * 13.5, 3.6), 10, (-1.7, 0, 1.7), 18.5)):
            if s < 0 and x0 < 20:
                continue
            for y in ys:
                q = m.rzut([(x0 + .5 - .22 * y * y - t * 4.6, c[1] + y * (1 - .1 * t), 1.2 + 6.2 * t) for t in np.linspace(0, 1, 7)], 8)
                m.linia(q, [.55, .6, .6, .55, .45, .35, .2], 0, True)
    m.sciana(0)
    m.bez_wiszacych()
    return [("maine_coon", bez_wysepek(m.bryla(.015), .16).rotate((0, 0, -90)), (0, 0))]


PROJEKTY = {f.__name__: f for f in (maine_coon,)}
