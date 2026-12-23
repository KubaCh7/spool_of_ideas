"""Rzezbienie: bryla jako pole odleglosci na siatce (srodek < 0). Kazdy pedzel liczy sie tylko w swoim okienku,
wiec tysiace wlosow, pior i lusek robia sie w kilka sekund. Wymiary w mm."""
import numpy as np
from manifold3d import Manifold, Mesh
from scipy.ndimage import binary_dilation, binary_erosion, label, map_coordinates
from skimage.measure import marching_cubes


def jedn(v):
    v = np.asarray(v, float)
    return v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)


def baza(kier, norm):
    """Macierz obrotu: os x wzdluz kier, os z wzdluz norm."""
    z = jedn(norm)
    x = np.asarray(kier, float)
    x = jedn(x - z * (x @ z))
    return np.c_[x, np.cross(z, x), z]


class Rzezba:
    def __init__(self, lo, hi, krok=.3):
        self.k = krok
        self.lo = np.array(lo, float) - 3 * krok
        self.n = (np.ceil((np.array(hi, float) - self.lo) / krok) + 4).astype(int)
        self.d = np.full(self.n, 6.0, np.float32)

    # ---------- pedzle ----------
    def _pedzel(self, a, b, f, k, minus):
        i = np.clip(np.floor((np.array(a) - k - 1.5 - self.lo) / self.k).astype(int), 0, self.n)
        j = np.clip(np.ceil((np.array(b) + k + 1.5 - self.lo) / self.k).astype(int) + 1, 0, self.n)
        if np.any(j <= i):
            return
        s = tuple(slice(p, q) for p, q in zip(i, j))
        X, Y, Z = np.meshgrid(*[(self.lo[q] + self.k * np.arange(i[q], j[q])).astype(np.float32) for q in range(3)], indexing="ij", sparse=True)
        v, o = f(X, Y, Z), self.d[s]
        if minus:
            v = -v
        if k > 0:
            h = np.maximum(k - np.abs(o - v), 0) / k
            w = h * h * k * .25
            self.d[s] = np.maximum(o, v) + w if minus else np.minimum(o, v) - w
        else:
            self.d[s] = np.maximum(o, v) if minus else np.minimum(o, v)

    def elipsa(self, c, r, k=0.0, R=None, minus=False):
        c, r = np.array(c, float), np.array(r, float)
        R = np.eye(3) if R is None else np.asarray(R)
        e = np.sqrt((R ** 2) @ r ** 2)

        def f(X, Y, Z):
            p = [X - c[0], Y - c[1], Z - c[2]]
            q = [(p[0] * R[0, i] + p[1] * R[1, i] + p[2] * R[2, i]) for i in range(3)]
            a = np.sqrt(sum((q[i] / r[i]) ** 2 for i in range(3)))
            g = np.sqrt(sum((q[i] / r[i] ** 2) ** 2 for i in range(3)))
            return np.where(a < 1e-3, -r.min(), a * (a - 1) / np.maximum(g, 1e-6))
        self._pedzel(c - e, c + e, f, k, minus)

    def kapsula(self, a, b, ra, rb=None, k=0.0, minus=False):
        a, b = np.array(a, float), np.array(b, float)
        rb = ra if rb is None else rb
        d, m = b - a, max(ra, rb)
        dd = max(d @ d, 1e-9)

        def f(X, Y, Z):
            t = np.clip(((X - a[0]) * d[0] + (Y - a[1]) * d[1] + (Z - a[2]) * d[2]) / dd, 0, 1)
            return np.sqrt((X - a[0] - t * d[0]) ** 2 + (Y - a[1] - t * d[1]) ** 2 + (Z - a[2] - t * d[2]) ** 2) - ra - t * (rb - ra)
        self._pedzel(np.minimum(a, b) - m, np.maximum(a, b) + m, f, k, minus)

    def linia(self, pkt, r, k=0.0, minus=False):
        r = np.broadcast_to(r, len(pkt))
        for i in range(len(pkt) - 1):
            self.kapsula(pkt[i], pkt[i + 1], r[i], r[i + 1], k, minus)

    def klocek(self, c, pol, zaokr=.5, k=0.0, R=None, minus=False):
        """Prostopadloscian o polowkach bokow pol, z zaokraglonymi krawedziami."""
        c, pol = np.array(c, float), np.array(pol, float) - zaokr
        R = np.eye(3) if R is None else np.asarray(R)
        e = np.abs(R) @ (pol + zaokr)

        def f(X, Y, Z):
            p = [X - c[0], Y - c[1], Z - c[2]]
            q = [np.abs(p[0] * R[0, i] + p[1] * R[1, i] + p[2] * R[2, i]) - pol[i] for i in range(3)]
            return np.sqrt(sum(np.maximum(u, 0) ** 2 for u in q)) + np.minimum(np.maximum(np.maximum(q[0], q[1]), q[2]), 0) - zaokr
        self._pedzel(c - e, c + e, f, k, minus)

    def funkcja(self, f, a, b, k=0.0, minus=False):
        self._pedzel(np.array(a, float), np.array(b, float), f, k, minus)

    def sciana(self, z):
        """Plaski spod na wysokosci z."""
        self.d = np.maximum(self.d, (z - (self.lo[2] + self.k * np.arange(self.n[2]))).astype(np.float32)[None, None, :])

    # ---------- powierzchnia ----------
    def wart(self, p):
        p = np.atleast_2d(p)
        return map_coordinates(self.d, ((p - self.lo) / self.k).T, order=1, mode="nearest")

    def normalna(self, p, e=.5):
        p = np.atleast_2d(np.asarray(p, float))
        return jedn(np.stack([self.wart(p + e * q) - self.wart(p - e * q) for q in np.eye(3)], -1))

    def rzut(self, p, ile=8):
        """Dociaga punkty do powierzchni."""
        p = np.atleast_2d(np.asarray(p, float)).copy()
        for _ in range(ile):
            p -= self.normalna(p) * np.clip(self.wart(p), -2, 2)[:, None] * .9
        return p

    def punkty(self, odstep, gdzie=None, los=0, prob=60000):
        """Rowno rozrzucone punkty na powierzchni (poisson)."""
        rng = np.random.default_rng(los)
        t = np.argwhere(np.abs(self.d) < self.k * .8)
        t = t[rng.permutation(len(t))[:prob]] * self.k + self.lo
        t = self.rzut(t, 3)
        if gdzie is not None:
            t = t[gdzie(t)]
        zaj, out = {}, []
        for p in t:
            q = tuple((p // odstep).astype(int))
            if all(np.sum((p - r) ** 2) > odstep ** 2 for a in (-1, 0, 1) for b in (-1, 0, 1) for c in (-1, 0, 1) for r in zaj.get((q[0] + a, q[1] + b, q[2] + c), ())):
                zaj.setdefault(q, []).append(p)
                out.append(p)
        return np.array(out)

    def futro(self, p, pole, dl=4.0, r=.42, gl=.12, krokow=4, los=0, losowo=.18):
        """Rowki wlosow: ida po powierzchni wzdluz pola kierunkow pole(p) -> (n, 3)."""
        rng = np.random.default_rng(los)
        p = self.rzut(p, 3)
        szum = rng.normal(0, losowo, p.shape)
        d = dl * rng.uniform(.7, 1.25, len(p)) / krokow
        sl = [p]
        for _ in range(krokow):
            n = self.normalna(p)
            v = jedn(pole(p)) + szum
            v = jedn(v - n * np.sum(v * n, -1, keepdims=True))
            p = self.rzut(p + v * d[:, None], 2)
            sl.append(p)
        N = [self.normalna(q) for q in sl]
        R = np.interp(np.linspace(0, 1, krokow + 1), [0, .35, 1], [.45, 1, .25]) * r
        sl = [q + m * (R[i] - (r + gl) * R[i] / r) for i, (q, m) in enumerate(zip(sl, N))]
        for j in range(len(p)):
            self.linia([q[j] for q in sl], R, 0, True)

    def bez_wiszacych(self, czesci=3):
        """Usuwa koncowki, ktore zaczynaja sie w powietrzu (druk bez podpor): kazda wyspa przekroju musi lezec na poprzednim.
        Przekroje co 1/czesci kroku siatki."""
        e8 = np.ones((3, 3), bool)
        otwarcie = lambda m: binary_dilation(binary_erosion(m, e8), e8) & m    # tyle zostawi slicer: bez paskow cienszych niz sciezka
        poprz = None
        for i in range(self.n[2] - 1):
            w = self.d[:, :, i + 1]
            for c in range(1, czesci + 1):
                f = c / czesci
                m = (1 - f) * self.d[:, :, i] + f * w < 0
                rdzen = otwarcie(m)
                if poprz is not None and poprz.any():
                    for maska in (m, rdzen):
                        L, n = label(maska, e8)
                        pod = np.zeros(n + 1, bool)
                        pod[np.unique(L[poprz])] = True
                        zle = ~pod[L] & maska
                        if zle.any():
                            zle2 = binary_dilation(zle, e8) & ~poprz
                            w[zle2] = np.maximum(w[zle2], self.k)
                            rdzen &= ~zle2
                poprz = rdzen

    # ---------- wynik ----------
    def bryla(self, uprosc=.02, tylko_glowna=True):
        d = np.nan_to_num(self.d, nan=5.0)
        d[np.abs(d) < .02 * self.k] = .02 * self.k                        # zera na wezlach siatki psuja trojkaty
        d[[0, -1]] = d[:, [0, -1]] = d[:, :, [0, -1]] = 5
        p, t, _, _ = marching_cubes(d, 0.0)
        p = p * self.k + self.lo
        for f in (t, t[:, ::-1]):
            m = Manifold(Mesh(p.astype(np.float32), f.astype(np.uint32)))
            if m.volume() > 0:
                break
        m = m.simplify(uprosc)
        return max(m.decompose(), key=lambda q: q.volume()) if tylko_glowna else m
