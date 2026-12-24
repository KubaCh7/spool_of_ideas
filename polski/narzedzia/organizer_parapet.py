"""Organizer na parapet, jedna czesc. Przegrody pod nozyczki, miarke, czolowke, chusteczki i drobiazgi. Wymiary w mm.

python organizer_parapet.py -> ../organizer-parapet/organizer_parapet.3mf"""
from pathlib import Path
import numpy as np
from bryly import Polygon, box, prism, zapisz

W = 240.0                              # szerokosc
S = 0.87                               # scianka: dwie linie dyszy 0,4
DNO = 1.0
PRZOD, TYL = 30.0, 64.0                # wysokosc z przodu i z tylu, miedzy nimi skos
RZEDY = [                              # od przodu: (glebokosc, [(nazwa, szerokosc), ...]); ostatnia w rzedzie bierze reszte
    (30, [("chusteczki", 114), ("drobiazgi", 0)]),
    (56, [("miarka", 74), ("czolowka", 104), ("male", 0)]),
    (40, [("sciereczki", 122), ("prawa", 0)]),
]
D = sum(g for g, _ in RZEDY) + S * (len(RZEDY) + 1)
AZUR_DNO = {"miarka", "czolowka", "sciereczki"}


def przegrody():
    y = S
    for g, r in RZEDY:
        x = S
        for i, (n, w) in enumerate(r):
            w = w or W - S - x
            if n == "prawa":            # z tylu nozyczki, z przodu dwa miejsca na srubokret, noz, dlugopisy
                p = (w - S) / 2
                yield "srubokret", (x, y, x + p, y + 21.7)
                yield "dlugopisy", (x + p + S, y, x + w, y + 21.7)
                yield "nozyczki", (x, y + 21.7 + S, x + w, y + g)
            else:
                yield n, (x, y, x + w, y + g)
            x += w + S
        y += g + S


def romby(x0, z0, x1, zg, a=21.0, h=30.0, p=5.0):
    """Romby w scianie: boki strome, wiec drukuja sie bez podpor. zg(x) = wysokosc gornej krawedzi."""
    out, dx, dz = [], a + p * 1.25, h + p * 1.7
    n = int((x1 - x0 + dx - a) // dx)
    s = x0 + (x1 - x0 - (n * dx - (dx - a))) / 2
    for r in range(12):
        for i in range(n if r % 2 == 0 else n - 1):
            x, z = s + a / 2 + i * dx + (r % 2) * dx / 2, z0 + h / 2 + r * dz / 2
            if z + h / 2 <= min(zg(x - a / 2), zg(x + a / 2)):
                out.append(Polygon([(x - a / 2, z), (x, z - h / 2), (x + a / 2, z), (x, z + h / 2)]))
    return out


def organizer():
    z = lambda y: PRZOD + (TYL - PRZOD) * y / D
    XZ = np.array([[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0]], float)
    YZ = np.array([[0, 0, 1, 0], [1, 0, 0, 0], [0, 1, 0, 0]], float)
    m = prism(box(0, 0, W, D).buffer(-9).buffer(9, 24), 0, TYL + 1)
    m ^= prism(Polygon([(-1, -1), (D + 1, -1), (D + 1, z(D + 1)), (-1, z(-1))]), -1, W + 1).transform(YZ)
    zew = box(S, S, W - S, D - S).buffer(-(9 - S)).buffer(9 - S, 24)
    for n, b in przegrody():
        g = box(*b).buffer(-2.5).buffer(2.5, 8).intersection(zew)
        m -= prism(g, DNO, TYL + 5)
        if n in AZUR_DNO:
            x0, y0, x1, y1 = b
            for r in romby(x0 + 6, y0 + 5, x1 - 6, lambda x: y1 - 5):
                m -= prism(r, -1, DNO + 1)
    for r in romby(12, 6, W - 12, lambda x: PRZOD - 5, 13, 19, 4.5):
        m -= prism(r, -1, S + .2).transform(XZ)
    for r in romby(12, 6, W - 12, lambda x: TYL - 6):
        m -= prism(r, D - S - .2, D + 1).transform(XZ)
    for r in romby(12, 6, D - 12, lambda y: z(y) - 5, 13, 19, 5):
        for a, c in ((-1, S + .2), (W - S - .2, W + 1)):
            m -= prism(r, a, c).transform(YZ)
    y = S
    for g, r in RZEDY[:-1]:             # sciany miedzy rzedami
        y += g
        for q in romby(12, 6, W - 12, lambda x, y=y: z(y) - 4, *((13, 19, 5) if y < 40 else (21, 30, 5))):
            m -= prism(q, y - .2, y + S + .2).transform(XZ)
        y += S
    return m


if __name__ == "__main__":
    for n, b in przegrody():
        print(f"  {n}: {b[2] - b[0]:.0f} x {b[3] - b[1]:.0f}")
    zapisz(Path(__file__).resolve().parent.parent / "organizer-parapet" / "organizer_parapet.3mf", [("organizer", organizer(), (0, 0))])
