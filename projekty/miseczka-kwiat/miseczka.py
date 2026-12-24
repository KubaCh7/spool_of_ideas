"""Miseczka w ksztalcie kwiatu na bizuterie, klucze albo cukierki. Wymiary w mm.

pip install numpy shapely trimesh manifold3d matplotlib lxml networkx
python miseczka.py  ->  flower_bowl_miseczka.3mf
"""
import sys
from pathlib import Path
import numpy as np
from manifold3d import Mesh
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "narzedzia"))
from bryly import KWIATY, Manifold, relief, zapisz  # noqa: E402

R_DOL, R_GORA, H = 32.0, 52.0, 36.0
SCIANKA, DNO = 2.2, 2.4
PLATKI, FALA, SKRET = 8, 0.17, 14.0   # liczba platkow, glebokosc fali, skret w stopniach


def miseczka():
    s = np.linspace(0, 1, 60)
    promien = lambda q: R_DOL + (R_GORA - R_DOL) * q ** 1.15
    prof = [(0, 0)] + [(promien(0) * k, 0) for k in (.25, .5, .75, .97)]             # (promien, z) od srodka spodu, po zewnatrz
    prof += [(promien(q), .5 + (H - .5) * q) for q in s]
    for a in np.linspace(0, np.pi, 9)[1:-1]:                                          # okragly brzeg
        prof.append((promien(1) - SCIANKA / 2 * (1 - np.cos(a)), H + SCIANKA / 2 * np.sin(a)))
    z = DNO + (H - DNO) * s[::-1]
    prof += [(promien((q - .5) / (H - .5)) - SCIANKA - 3 * max(0, 1 - (q - DNO) / 4) ** 2, q) for q in z]
    prof += [(prof[-1][0] * k, DNO) for k in (.75, .5, .25)] + [(0, DNO)]
    n, V = 480, []
    th = np.linspace(0, 2 * np.pi, n, endpoint=False)
    for r, h in prof[1:-1]:
        q = min(1, h / H)
        a = th + np.radians(SKRET) * q
        f = np.abs(np.cos(PLATKI / 2 * th)) ** .7 - .55
        rr = r + r * FALA * q ** .8 * f if h > 0 else np.full(n, r)
        if 0 < r < R_DOL - 3 and h <= DNO:
            rr = np.full(n, r)
        V.append(np.c_[rr * np.cos(a), rr * np.sin(a), np.full(n, h)])
    m = len(V)
    V = np.vstack(V + [[[0, 0, 0]], [[0, 0, DNO]]])
    F = []
    j = np.arange(n)
    k = (j + 1) % n
    for i in range(m - 1):
        F += [np.c_[i * n + j, i * n + k, (i + 1) * n + k], np.c_[i * n + j, (i + 1) * n + k, (i + 1) * n + j]]
    F += [np.c_[np.full(n, m * n), k, j], np.c_[np.full(n, m * n + 1), (m - 1) * n + j, (m - 1) * n + k]]
    out = Manifold(Mesh(V.astype(np.float32), np.vstack(F).astype(np.uint32)))
    assert out.volume() > 0, out.status()
    return out + relief(KWIATY["stokrotka"](21), DNO - .4, 1.8, .8)


if __name__ == "__main__":
    zapisz(Path(__file__).parent / "flower_bowl_miseczka.3mf", [("miseczka", miseczka(), (0, 0))])
