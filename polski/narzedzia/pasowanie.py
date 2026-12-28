"""Pasowanie czesci: sklada projekt tak jak na obrazku, probuje przesunac kazda czesc w szesciu kierunkach i poszerza za ciasne gniazda.
Zmierzone na wydrukach z P2S (PLA, dysza 0,4): 0,10 mm na strone nie wchodzi, 0,12 wchodzi z oporem, 0,35 juz lata.
Trzeba zaimportowac przed modelami, bo kazda bryla podstawowa dostaje tu numer, po ktorym odnajduje sie czesc w zlozeniu.
python pasowanie.py [numer ...]  -> raport, nic nie zapisuje"""
import itertools
import re
import sys

import numpy as np
from manifold3d import Manifold, OpType

CIASNO, CEL = .26, .14                      # ponizej tylu mm luzu w sumie czesc jest za ciasna; tyle dostaje na strone
POMIN = re.compile(r"srub|nakret|gwint|korek|wkret|zeb|tryb|krzywk|waz|sprez|lancuch|ogniw")          # gwinty i zazebienia: na obrazku obrocone o kawalek zeba
KSZTALT = {}


def _numer(f):
    def g(*a, **k):
        m = f(*a, **k).as_original()
        if m.num_tri():
            q = m.bounding_box()
            KSZTALT[m.original_id()] = (round(m.volume(), 2), round(m.surface_area(), 2), m.num_tri(), *[round(q[i + 3] - q[i], 2) for i in range(3)], *[round(v, 2) for v in q[:3]])
        return m
    return staticmethod(g)


for _n in () if getattr(Manifold, "_ponumerowane", False) else ("extrude", "cylinder", "cube", "sphere", "revolve", "batch_hull", "hull_points"):
    setattr(Manifold, _n, _numer(getattr(Manifold, _n)))
Manifold._ponumerowane = True


def _runy(m):
    g = m.to_mesh()
    return [(int(i), np.vstack([np.array(t, float), [0, 0, 0, 1]])) for i, t in zip(g.run_original_id, np.array(g.run_transform, float).reshape(-1, 3, 4)) if i > 0]


def miejsca(czesci, zlozenie):
    """[(numer czesci, bryla na miejscu, macierz)] odczytane z historii bryly zlozenia."""
    W, WK, out, grupy = {}, {}, [], {}
    for i, t in _runy(zlozenie):
        W.setdefault(i, []).append(t)
        WK.setdefault(KSZTALT.get(i), []).append(t)
    for j, (_, m) in enumerate(czesci):
        grupy.setdefault(round(m.volume(), 2), []).append(j)
    po = lambda i: W.get(i) or WK.get(KSZTALT.get(i, 0), [])
    for v, G in grupy.items():
        m, kand, ile = czesci[G[0]][1], [], 0
        for i, t in sorted(_runy(m), key=lambda q: len(po(q[0])) or 999)[:6]:
            for w in po(i):
                A = w @ np.linalg.inv(t)
                if abs(abs(np.linalg.det(A[:3, :3])) - 1) < .02 and not any(np.abs(A - k).max() < .01 for k in kand):
                    kand.append(A)
            if len(kand) >= len(G) + 14:
                break
        for A in kand:
            p = m.transform(A[:3])
            if (p - zlozenie).volume() < .004 * v + .3:
                out.append((G[0], p, A))
                ile += 1
            if ile >= max(len(G), 4):
                break
    return out


def swoboda(a, b, kroki=(.05, .08, .11, .13, .16, .2, .3, .5, 1.0)):
    """(objetosc wspolna, {os: (w plus, w minus)}): o ile mozna przesunac b, zanim zahaczy o a; 9 = nic nie blokuje."""
    n0, w = (a ^ b).volume(), {}
    for o in range(3):
        r = []
        for s in (1, -1):
            z = 9.
            for d in kroki:
                v = [0, 0, 0]
                v[o] = s * d
                if (a ^ b.translate(v)).volume() > n0 + .02 + .25 * d:
                    z = d
                    break
            r.append(z)
        w[o] = tuple(r)
    return n0, w


def pary(M):
    for (i, a, A), (j, b, B) in itertools.combinations(M[:12], 2):
        p, q = a.bounding_box(), b.bounding_box()
        if not any(p[t] - .3 > q[t + 3] or q[t] - .3 > p[t + 3] for t in range(3)):
            yield ((i, a, A), (j, b, B)) if a.volume() >= b.volume() else ((j, b, B), (i, a, A))


def dosun(a, b, ile=3.0):
    """Na obrazku czesc bywa wsunieta o wlos za gleboko: szuka najblizszego ustawienia bez nachodzenia."""
    if (a ^ b).volume() < .3:
        return b, 0
    p, q = a.bounding_box(), b.bounding_box()
    for d in (.1, .2, .3, .5, .7, 1.0, 1.4, 2.0, ile):
        for o in range(3):
            for s in (1, -1):
                v = [0, 0, 0]
                v[o] = s * d
                c = b.translate(v)
                if (a ^ c).volume() < .1:
                    # ma nadal siedziec w gniezdzie, a nie obok
                    r = c.bounding_box()
                    if all(min(p[t + 3], r[t + 3]) - max(p[t], r[t]) > .5 for t in range(3)):
                        return c, d
    return None, None


def ciasne(w):
    return [o for o, r in w.items() if max(r) < 9 and sum(r) < CIASNO + .05]


def popraw(czesci, zlozenie):
    """Zwraca (nowe czesci, opis zmian). czesci: [(nazwa, bryla, ...)]."""
    cz = [(q[0].split("|")[0], q[1]) for q in czesci]
    M, ciecia, opis = miejsca(cz, zlozenie), {}, []
    luzne, uklady = {}, set()
    for (i, a, A), (j, b, B) in pary(M):
        na, nb = cz[i][0], cz[j][0]
        uklad = (i, j, *(np.linalg.inv(A) @ B).round(1).ravel())
        if uklad in uklady or luzne.get((i, j), 0) > 1:                    # to samo miejsce w kolejnej kopii albo para juz sprawdzona
            continue
        uklady.add(uklad)
        if i == j or POMIN.search(na) or POMIN.search(nb) or re.match(r"kol[oka]", na) and re.match(r"kol[oka]", nb):
            continue
        b, d = dosun(a, b)
        if b is None:
            opis.append(f"? {na}+{nb} nachodzi")
            luzne[i, j] = luzne.get((i, j), 0) + 1
            continue
        T = ciasne((w := swoboda(a, b)[1]))
        if not T:
            luzne[i, j] = luzne.get((i, j), 0) + 1
            continue
        ruchy = [np.eye(3)[T].T @ np.array(s) * CEL if T else np.zeros(3) for s in itertools.product((-1, 0, 1), repeat=len(T))]
        c = Manifold.batch_boolean([b.translate(tuple(r)) for r in ruchy], OpType.Add)
        ciecia.setdefault(i, []).append(c.transform(np.linalg.inv(A)[:3]))
        opis.append(f"{na}+{nb} {'/'.join('xyz'[o] for o in T)} {min(sum(w[o]) for o in T):.2f}")
    nowe = list(czesci)
    for i, L in ciecia.items():
        m = cz[i][1]
        n = m - Manifold.batch_boolean(L, OpType.Add)
        d = [k for k in n.decompose() if k.volume() > .05]
        if len(d) != len([k for k in m.decompose() if k.volume() > .05]) or n.volume() < .96 * m.volume():
            opis.append(f"ODRZUCONE {cz[i][0]}: {len(d)} kawalkow, {n.volume() / m.volume():.3f}")
            continue
        for k, (_, q) in enumerate(cz):
            if abs(q.volume() - m.volume()) < .01:
                nowe[k] = (czesci[k][0], n, *czesci[k][2:])
    return nowe, opis


if __name__ == "__main__":
    import pasowanie
    from setka import REJESTR
    for n in [int(a) for a in sys.argv[1:]]:
        c, z = REJESTR[n]["fun"]()[:2]
        print(n, pasowanie.popraw(c, z)[1], flush=True)
