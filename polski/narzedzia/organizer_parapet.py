"""Organizer na parapet, jedna czesc. Przegrody pod nozyczki, miarke, czolowke, chusteczki i drobiazgi. Wymiary w mm.

python organizer_parapet.py -> ../organizer-parapet/organizer_parapet.3mf"""
from pathlib import Path
import numpy as np
from bryly import Polygon, box, prism, zapisz

W = 240.0                              # szerokosc
S = 0.87                               # scianka: dwie linie dyszy 0,4
DNO = 0.8
PRZOD, TYL = 19.0, 43.0                # wysokosc z przodu i z tylu, miedzy nimi skos
RZEDY = [                              # od przodu: (glebokosc, [(nazwa, szerokosc), ...]); ostatnia w rzedzie bierze reszte
    (30, [("chusteczki", 114), ("drobiazgi", 0)]),
    (56, [("miarka", 74), ("czolowka", 104), ("male", 0)]),
    (40, [("sciereczki", 122), ("prawa", 0)]),
]
D = sum(g for g, _ in RZEDY) + S * (len(RZEDY) + 1)
PELNE_DNO = {"drobiazgi", "male", "srubokret", "dlugopisy", "nozyczki"}   # male rzeczy by wypadly, a ostre rysowalyby parapet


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


def romby(x0, z0, x1, zg, a=15.0, p=2.6, k=1.45):
    """Siatka rombow miedzy z0 a zg(x), przycieta do ramki. Boki strome, wiec bez podpor; p = grubosc zeberka."""
    ram = Polygon([(x0, z0), (x1, z0), (x1, zg(x1)), (x0, zg(x0))])
    h, dx, dz = a * k, a + p * 1.22, (a * k) + p * 1.75
    out, sx = [], (x0 + x1) / 2
    for r in range(-1, 60):
        for i in range(-40, 41):
            x, z = sx + i * dx + (r % 2) * dx / 2, z0 + h / 2 + r * dz / 2
            q = Polygon([(x - a / 2, z), (x, z - h / 2), (x + a / 2, z), (x, z + h / 2)]).intersection(ram)
            if q.area > 12:
                out.append(q)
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
        if n not in PELNE_DNO:
            x0, y0, x1, y1 = b
            for r in romby(x0 + 3, y0 + 3, x1 - 3, lambda x: y1 - 3, 17, 2.8, 1.2):
                m -= prism(r, -1, DNO + 1)
    B, R = 4.0, 3.2                     # pelny pas przy dnie i rant u gory
    for r in romby(10, B, W - 10, lambda x: PRZOD - R, 11, 2.6):
        m -= prism(r, -1, S + .2).transform(XZ)
    for r in romby(10, B, W - 10, lambda x: TYL - R):
        m -= prism(r, D - S - .2, D + 1).transform(XZ)
    for r in romby(10, B, D - 10, lambda y: z(y) - R, 13):
        for a, c in ((-1, S + .2), (W - S - .2, W + 1)):
            m -= prism(r, a, c).transform(YZ)
    y = S
    for g, r in RZEDY[:-1]:             # sciany miedzy rzedami
        y += g
        for q in romby(6, B, W - 6, lambda x, y=y: z(y) - R, 13):
            m -= prism(q, y - .2, y + S + .2).transform(XZ)
        y += S
    return m


if __name__ == "__main__":
    for n, b in przegrody():
        print(f"  {n}: {b[2] - b[0]:.0f} x {b[3] - b[1]:.0f}")
    zapisz(Path(__file__).resolve().parent.parent / "organizer-parapet" / "organizer_parapet.3mf", [("organizer", organizer(), (0, 0))])
