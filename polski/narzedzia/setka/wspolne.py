"""Wspolne klocki dla setki pomyslow i rejestr projektow. Wymiary w mm.

Kazda funkcja z @projekt zwraca liste czesci [("nazwa PL|nazwa EN", bryla[, z ilu ruchomych kawalkow])],
albo (czesci, bryla zlozona do obrazka). Czesci leza tak, jak sie drukuja."""
import sys
from pathlib import Path
import numpy as np
sys.path[:0] = [str(Path(__file__).resolve().parent.parent), str(Path(__file__).resolve().parent.parent / "kolekcja")]
from bryly import (KWIATY, CrossSection, LineString, Manifold, OpType, Point, Polygon, affinity, bez_wysepek, box, fala, fazowany, luz, napis,  # noqa: E402,F401
                   obrot, obrys, orient, plaski, platek, poduszka, prism, relief, skret, szesciokat, to_trimesh, unary_union, wieniec)

REJESTR = {}
TYL = {"seam_position": "back"}
BRIM = {"brim_type": "outer_only", "brim_width": "4"}
XZ = np.array([[1, 0, 0, 0], [0, 0, -1, 0], [0, 1, 0, 0]], float)          # profil (x, z), wyciagniety w -y
YZ = np.array([[0, 0, 1, 0], [1, 0, 0, 0], [0, 1, 0, 0]], float)          # profil (y, z), wyciagniety w +x


def projekt(nr, pl, en, warstwa=20, zmiany=None, osobne=None, kam=(-60, 28), tyl=True, uz=("", ""), widoczne=None):
    def f(fun):
        REJESTR[nr] = dict(fun=fun, pl=pl, en=en, warstwa=warstwa, zmiany=TYL if zmiany is None else zmiany, osobne=osobne or {}, kam=kam, tyl=tyl, uz=uz)
        return fun
    return f


# ---------- skroty ----------
def R(w, d, r=2.0, n=16):
    """Prostokat w x d ze srodkiem w zerze i zaokraglonymi rogami."""
    return box(-w / 2, -d / 2, w / 2, d / 2).buffer(-r).buffer(r, n)


def P(x, y, r, n=48):
    return Point(x, y).buffer(r, n)


def przes(g, x, y, kat=0.0):
    return affinity.translate(affinity.rotate(g, kat, origin=(0, 0)), x, y)


def gladko(g, r=.7):
    return g.buffer(-r).buffer(2 * r, 12).buffer(-r, 12)


def bok(g, x0, x1):
    """Profil (y, z) wyciagniety wzdluz x."""
    return prism(g, x0, x1).transform(YZ)


def przod(g, y0, y1):
    """Profil (x, z) wyciagniety wzdluz y."""
    return prism(g, -y1, -y0).transform(XZ)


def walec(r, z0, z1, x=0.0, y=0.0, r2=None, n=64):
    return Manifold.cylinder(z1 - z0, r, r if r2 is None else r2, n).translate((x, y, z0))


def klocek(x0, x1, y0, y1, z0, z1):
    return Manifold.cube((x1 - x0, y1 - y0, z1 - z0)).translate((x0, y0, z0))


def suma(L):
    return Manifold.batch_boolean(list(L), OpType.Add)


def pudlo(g, h, s=1.3, dno=1.2, f=.6):
    """Otwarte pudelko o obrysie g."""
    return fazowany(g, 0, h + 5, f).trim_by_plane((0, 0, -1), -h) - prism(g.buffer(-s, 12), dno, h + 9)


def siatka(g, a=14.0, p=2.4, k=1.2, ramka=3.0):
    """Rombowe dziury w obszarze g: do odejmowania. a = szerokosc rombu, p = zeberko."""
    w = g.buffer(-ramka)
    if w.is_empty:
        return w
    x0, y0, x1, y1 = w.bounds
    h, dx, dy = a * k, a + p * 1.25, a * k + p * 1.6
    out = []
    for r in range(int((y1 - y0) / dy * 2) + 3):
        for i in range(-1, int((x1 - x0) / dx) + 2):
            x, y = (x0 + x1) / 2 + (i - int((x1 - x0) / dx) // 2) * dx + (r % 2) * dx / 2, (y0 + y1) / 2 + (r - int((y1 - y0) / dy)) * dy / 2
            q = Polygon([(x - a / 2, y), (x, y - h / 2), (x + a / 2, y), (x, y + h / 2)]).intersection(w)
            if q.area > .12 * a * h:
                out.append(q)
    return unary_union(out)


def grawer(m, tekst, wys, x, y, z, gl=.6, kat=0.0):
    """Napis wciety od gory na wysokosci z, wysrodkowany w (x, y)."""
    return m - prism(przes(affinity.translate(napis(tekst, wys), 0, -wys / 2), x, y, kat), z - gl, z + 5)


def wypukly(tekst, wys, x, y, z, h=.8, kat=0.0):
    return prism(przes(affinity.translate(napis(tekst, wys), 0, -wys / 2), x, y, kat), z - .02, z + h)


def symbol(znak, a):
    """Znaczek z czcionki DejaVu wpisany w kwadrat a x a ze srodkiem w zerze."""
    from matplotlib.font_manager import FontProperties
    from matplotlib.textpath import TextPath
    g = Polygon()
    for r in TextPath((0, 0), znak, size=100, prop=FontProperties(family="DejaVu Sans")).to_polygons():
        if len(r) > 3:
            g = g.symmetric_difference(Polygon(r).buffer(0))
    x0, y0, x1, y1 = g.bounds
    k = a / max(x1 - x0, y1 - y0)
    return affinity.scale(affinity.translate(g, -(x0 + x1) / 2, -(y0 + y1) / 2), k, k, origin=(0, 0))


def obrotowe(r, h, stozek=1.1, c=.4):
    """Tarczka uwieziona w otworze, drukowana razem z reszta: (tarczka, dziura). Pogrubiona w polowie wysokosci."""
    t = obrot([(0, 0), (r - stozek, 0), (r, h / 2), (r - stozek, h), (0, h)], 96)
    d = obrot([(0, -1), (r - stozek + c + .3, -1), (r - stozek + c + .3, 0), (r - stozek + c, .3), (r + c, h / 2), (r - stozek + c, h), (r - stozek + c, h + 9), (0, h + 9)], 96)
    return t, d


def wtyk(r, h, x=0.0, y=0.0, z=0.0, nac=1.2):
    """Kolek na wcisk, rozciety, ze scietym czubkiem."""
    m = walec(r, 0, h - .6) + walec(r, h - .6, h, r2=r - .5)
    return (m - klocek(-nac / 2, nac / 2, -r - 1, r + 1, h * .35, h + 1)).translate((x, y, z))


def poloz(m):
    """Stawia bryle na stole, srodek w zerze."""
    b = m.bounding_box()
    return m.translate((-(b[0] + b[3]) / 2, -(b[1] + b[4]) / 2, -b[2]))


def rozloz(czesci, bok_stolu=244.0, odstep=4.0):
    """Uklada czesci na stole. Obraca o 90 stopni dopiero wtedy, gdy inaczej sie nie mieszcza. Zwraca [(nazwa, bryla, (x, y)[, ile])]."""
    for obracaj in (False, True):
        zaj, out = [], {}
        r = []
        for i, (n, m, *ile) in enumerate(czesci):
            b = m.bounding_box()
            r.append((i, b[3] - b[0] + odstep, b[4] - b[1] + odstep))
        for i, w, h in sorted(r, key=lambda q: (-max(q[1], q[2]), -q[1] * q[2])):
            naj = None
            for obr in ((False, True) if obracaj else (False,)):
                a, c = (h, w) if obr else (w, h)
                for x in sorted({0.0} | {q[2] for q in zaj}):
                    for y in sorted({0.0} | {q[3] for q in zaj}):
                        if x + a <= bok_stolu + odstep and y + c <= bok_stolu + odstep and not any(x < q[2] - .01 and x + a > q[0] + .01 and y < q[3] - .01 and y + c > q[1] + .01 for q in zaj):
                            k = (max(y + c, max([q[3] for q in zaj], default=0)), y, x)
                            if naj is None or k < naj[0]:
                                naj = (k, x, y, a, c, obr)
            if naj is None:
                break
            _, x, y, a, c, obr = naj
            zaj.append((x, y, x + a, y + c))
            n, m, *ile = czesci[i]
            out[i] = (n, m.rotate((0, 0, 90)) if obr else m, (x + (a - odstep) / 2, y + (c - odstep) / 2), *ile)
        if len(out) == len(czesci):
            return [out[i] for i in range(len(czesci))]
    raise AssertionError("nie miesci sie na stole")


def rowno(L, dx, kol=4, dy=None):
    """Kilka bryl obok siebie, do obrazka."""
    return suma(m.translate(((i % kol) * dx, -(i // kol) * (dy or dx), 0)) for i, m in enumerate(L))


def z_wiekiem(w, d, h, s=2.2, dno=1.2, gr=2.4):
    """Pudelko o wnetrzu w x d x h z wiekiem wsuwanym od strony +x. Zwraca (pudelko, wieko)."""
    H = dno + h + gr
    g = lambda c, z0, z1: Polygon([(-d / 2 - 1.3 - c, z0), (d / 2 + 1.3 + c, z0), (d / 2 + .1 + c, z1), (-d / 2 - .1 - c, z1)])
    m = fazowany(R(w + 2 * s, d + 2 * s, 2.5), 0, H + 3, .6).trim_by_plane((0, 0, -1), -H) - klocek(-w / 2, w / 2, -d / 2, d / 2, dno, H + 5)
    m -= bok(g(.18, H - gr - .15, H + .01), -w / 2 - .2, w / 2 + s + 5)
    L = w + s + .2                                                         # wieko lezy do gory nogami szersza strona na stole
    v = bok(g(0, 0, gr), -L / 2, L / 2)
    v -= suma(klocek(L / 2 - 9 - 3 * i, L / 2 - 7.6 - 3 * i, -9, 9, gr - .8, gr + 1) for i in range(3))
    for s2 in (-1, 1):                                                     # garbek trzyma wieko zamkniete
        m += walec(.45, H - gr - .1, H - .3, w / 2 - 3, s2 * (d / 2 + .95), n=12)
        v -= walec(.7, -1, gr + 1, -L / 2 + (w - 2.8), s2 * (d / 2 + .75), n=12)
    return m, v


def kosz(w, d, h, r=10.0, s=.87, dno=.8, a=13.0, p=2.6, dno_siatka=True, sciany=True):
    """Lekkie pudelko z kratki."""
    g = R(w, d, r)
    m = prism(g, 0, h) - prism(g.buffer(-s, 16), dno, h + 1)
    if dno_siatka:
        m -= prism(siatka(g, a + 3, p + .2, 1.1, 5), -1, dno + .1)
    if sciany:
        q = siatka(box(-w / 2 + r, 1, w / 2 - r, h), a, p, 1.45, 3)
        m -= przod(q, -d / 2 - 1, -d / 2 + s + .1) + przod(q, d / 2 - s - .1, d / 2 + 1)
        q = siatka(box(-d / 2 + r, 1, d / 2 - r, h), a, p, 1.45, 3)
        m -= bok(q, -w / 2 - 1, -w / 2 + s + .1) + bok(q, w / 2 - s - .1, w / 2 + 1)
    return m
