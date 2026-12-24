"""Okragly obrazek z polnymi kwiatami na stojaku: czarna wycinanka do postawienia. Wymiary w mm.

pip install numpy shapely trimesh manifold3d matplotlib lxml networkx
python obrazek.py  ->  flower_picture_obrazek.3mf (obrazek i stojak)
"""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "narzedzia"))
from bryly import KWIATY, LineString, Manifold, Point, Polygon, affinity, box, fazowany, obrys, platek, prism, relief, unary_union, zapisz  # noqa: E402

R, RAMKA, GRUB = 75.0, 5.0, 3.0       # promien, szerokosc ramki, grubosc
ZIEMIA = -56.0                        # wysokosc "trawy"
NOGA, NOGA_GL = 46.0, 9.0             # wypust w stojak
LUZ = 0.15
# kwiat: rodzaj, (x, y) glowki, promien, skad rosnie, obrot
GLOWKI = [("stokrotka", (-31, 12), 17, -14, 5), ("wisnia", (28, 27), 15, 12, 10), ("slonecznik", (-2, 43), 18.5, -1, 0),
          ("roza", (44, -9), 13, 24, 0), ("wisnia", (-51, -14), 10.5, -25, 30), ("stokrotka", (10, -4), 11, 5, 0)]
KLOSY = [((-24, 47), -8, 1), ((55, 18), 18, -1), ((-48, 24), -20, 1), ((22, 58), 8, -1)]


def krzywa(x0, x1, y1, n=50):
    """Lodyga: z ziemi prosto w gore, potem wychyla sie do glowki."""
    t = np.linspace(0, 1, n)
    p = np.array([(x0, ZIEMIA - 6), (x0, ZIEMIA + .45 * (y1 - ZIEMIA)), (x0 + .55 * (x1 - x0), ZIEMIA + .75 * (y1 - ZIEMIA)), (x1, y1)], float)
    b = np.c_[(1 - t) ** 3, 3 * t * (1 - t) ** 2, 3 * t ** 2 * (1 - t), t ** 3]
    return LineString(b @ p)


def lisc(l, gdzie, strona, dl, szer):
    p = l.interpolate(gdzie, normalized=True)
    q = l.interpolate(gdzie + .02, normalized=True)
    kat = np.degrees(np.arctan2(q.y - p.y, q.x - p.x)) - 90 - strona * 48
    return affinity.translate(affinity.rotate(platek(-1, dl, szer, 1), kat, origin=(0, 0)), p.x, p.y)


def obrazek():
    kolo = Point(0, 0).buffer(R, 160)
    wnetrze = Point(0, 0).buffer(R - RAMKA, 160)
    plasko = [kolo.difference(wnetrze), wnetrze.intersection(box(-R, -R, R, ZIEMIA))]
    wypukle, liscie = Manifold(), []
    for i in range(33):                                                    # trawa
        x = -46 + 92 * i / 32
        zd = platek(0, 9 + 5 * np.sin(i * 2.4), 3.0, 1)
        plasko.append(affinity.translate(affinity.rotate(zd, 14 * np.sin(i * 1.7), origin=(0, 0)), x, ZIEMIA - 1.5))
    for i, (n, (x, y), r, x0, obr) in enumerate(GLOWKI):
        l = krzywa(x0, x, y)
        plasko.append(l.buffer(1.15))
        for g, s in ((.30, 1), (.46, -1)):
            liscie.append(lisc(l, g + .03 * (i % 3), s if i % 2 else -s, r * .95, r * .36))
        k = [(affinity.translate(affinity.rotate(p, obr, origin=(0, 0)), x, y), q) for p, q in KWIATY[n](r)]
        plasko.append(obrys(k).buffer(.3))
        wypukle += relief(k, GRUB - .3, 1.3, .5)
    for (x, y), x0, s in KLOSY:                                            # klosy trawy
        l = krzywa(x0, x, y)
        plasko.append(l.buffer(.9))
        for j in range(9):
            for k in (-1, 1):
                liscie.append(lisc(l, .70 + .032 * j, k, 5.6 - .25 * j, 2.7))
    g = unary_union(plasko + liscie).intersection(kolo)
    g = g.buffer(.35, 8).buffer(-.35, 8)                                   # zalewa szparki wezsze niz dysza
    noga = box(-NOGA / 2, -R - NOGA_GL + 3, NOGA / 2, -R + 6)
    g = unary_union([g, noga])
    m = prism(g, 0, GRUB) + wypukle
    m += prism(kolo.difference(wnetrze).buffer(-1.2), GRUB - .1, GRUB + .8).trim_by_plane((0, 1, 0), -R + 6)
    return m


def stojak():
    a, b, h = 41.0, 23.0, 12.0
    t = np.linspace(0, 2 * np.pi, 160, endpoint=False)
    c, s = np.cos(t), np.sin(t)
    g = Polygon(np.c_[a * np.sign(c) * abs(c) ** .5, b * np.sign(s) * abs(s) ** .5])
    m = Manifold.batch_hull([prism(g.buffer(-.6), 0, .01), prism(g, .6, h - 2), prism(g.buffer(-.6), h - .61, h - .6), prism(g.buffer(-2), h - .01, h)])
    # dol obrazka jest okragly: dno rowka tylko pod wypustem, wyzej miejsce na luk ramki
    w = GRUB / 2 + LUZ
    m -= prism(box(-NOGA / 2 - .3, -w, NOGA / 2 + .3, w), h - NOGA_GL, h + 1)
    for x in (-15, 0, 15):                                                 # zeberka na wcisk
        for y in (-1, 1):
            m += prism(Polygon([(x - .8, y * (w + .1)), (x, y * (w - .3)), (x + .8, y * (w + .1))]), h - NOGA_GL - .1, h - 1)
    return m


if __name__ == "__main__":
    zapisz(Path(__file__).parent / "flower_picture_obrazek.3mf", [("obrazek", obrazek(), (0, 0)), ("stojak", stojak(), (0, -108))])
