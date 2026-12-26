"""Wspolne klocki dla modeli: wyciaganie ksztaltow, napisy, kwiaty, zapis 3MF. Wymiary w mm.

Kwiat to lista (ksztalt, poziom): wypukle platki od najnizszych do najwyzszych, srodek w (0, 0).
"""
import numpy as np
import trimesh
from manifold3d import CrossSection, Manifold, OpType
from matplotlib.font_manager import FontProperties
from matplotlib.textpath import TextPath
from shapely import affinity
from shapely.geometry import LineString, Point, Polygon, box
from shapely.geometry.polygon import orient
from shapely.ops import unary_union


# manifold3d liczy leniwie i przy wielu warstwach potrafi zostawic czesci niepolaczone: licz od razu po kazdym dzialaniu
def _od_razu(op):
    def f(a, b):
        a.num_tri(), b.num_tri()
        r = op(a, b)
        r.num_tri()
        return r
    return f


for _n in ("add", "sub", "xor"):
    _f = _od_razu(getattr(Manifold, f"__{_n}__"))
    setattr(Manifold, f"__{_n}__", _f)
    setattr(Manifold, f"__i{_n}__", _f)


# ---------- bryly ----------
def prism(g, z0, z1):
    out = Manifold()
    for p in getattr(g, "geoms", [g]):
        if p.geom_type == "Polygon" and p.area > 1e-3:
            p = orient(p, 1.0)
            out += Manifold.extrude(CrossSection([np.array(r.coords)[:-1] for r in (p.exterior, *p.interiors)]), z1 - z0)
    return out.translate((0, 0, z0))


def poduszka(g, z0, z1, r):
    """Wypukly ksztalt z zaokraglona gora."""
    h = [prism(g, z0, z0 + 0.01)]
    for a in np.linspace(0, np.pi / 2, 7):
        q = g.buffer(-r * (1 - np.cos(a)))
        if not q.is_empty:
            h.append(prism(q, z1 - r + r * np.sin(a) - 0.01, z1 - r + r * np.sin(a)))
    return Manifold.batch_hull(h)


def fazowany(g, z0, z1, f=0.5):
    """Plaska plytka ze scieta dolna i gorna krawedzia (schodki co 0,1)."""
    m = prism(g, z0 + f, z1 - f)
    n = max(1, round(f / 0.1))
    for i in range(n):
        q = g.buffer(-f * (1 - (i + 0.5) / n))
        m += prism(q, z0 + f * i / n, z0 + f * (i + 1) / n + 0.04) + prism(q, z1 - f * (i + 1) / n - 0.04, z1 - f * i / n)
    return m


def to_trimesh(m):
    g = m.simplify(0.003).to_mesh()
    t = trimesh.Trimesh(g.vert_properties[:, :3], g.tri_verts, process=False)
    t.merge_vertices(digits_vertex=5)
    return t


def zapisz(sciezka, czesci):
    """czesci: (nazwa, bryla, (x, y) na stole[, z ilu ruchomych kawalkow])."""
    scene = trimesh.Scene()
    for nazwa, m, (x, y), *ile in czesci:
        n = len([k for k in m.decompose() if k.volume() > 0.05])
        assert n == (ile[0] if ile else 1), f"{nazwa}: {n} kawalkow"
        t = to_trimesh(m)
        assert t.is_watertight, nazwa
        b = t.bounds
        t.apply_translation((x - (b[0][0] + b[1][0]) / 2, y - (b[0][1] + b[1][1]) / 2, -b[0][2]))
        # zaokraglenie jak w pliku; trojkaty, ktore przy tym znikaja, wypadaja zamiast otwierac siatke
        t = trimesh.Trimesh(t.vertices.round(4), t.faces)
        f = t.faces
        t.update_faces((f[:, 0] != f[:, 1]) & (f[:, 1] != f[:, 2]) & (f[:, 0] != f[:, 2]))
        print(f"  {nazwa}: {t.extents.round(1)}, {t.volume / 1000:.1f} cm3")
        scene.add_geometry(t, geom_name=nazwa)
    scene.export(sciezka)


def obrot(punkty, n=128):
    """Bryla obrotowa z profilu (promien, z)."""
    return Manifold.revolve(CrossSection([np.array(orient(Polygon(punkty), 1.0).exterior.coords)[:-1]]), n)


def skret(g, h, stopnie, skala=1.0, co=0.4):
    """Ksztalt wyciagniety w gore ze skretem."""
    out = Manifold()
    for p in getattr(g, "geoms", [g]):
        p = orient(p, 1.0)
        out += Manifold.extrude(CrossSection([np.array(r.coords)[:-1] for r in (p.exterior, *p.interiors)]), h, max(1, int(h / co)), stopnie, (skala, skala))
    return out


def fala(r, e, n, k=360):
    """Kolo z n lagodnymi garbami."""
    a = np.linspace(0, 2 * np.pi, k, endpoint=False)
    rr = r + e * np.cos(n * a)
    return Polygon(np.c_[rr * np.cos(a), rr * np.sin(a)])


def luz(a, b, zasieg=2.0):
    """Najmniejsza odleglosc miedzy brylami."""
    return a.min_gap(b, zasieg)


def uloz(czesci, szer=215.0, odstep=5.0):
    """Rozklada czesci na stole w rzedach: (nazwa, bryla) -> (nazwa, bryla, (x, y))."""
    x = y = rzad = 0.0
    out = []
    for nazwa, m, *_ in czesci:
        b = m.bounding_box()
        w, h = b[3] - b[0], b[4] - b[1]
        if x and x + w > szer:
            x, y, rzad = 0.0, y + rzad + odstep, 0.0
        out.append((nazwa, m, (x + w / 2, y + h / 2)))
        x, rzad = x + w + odstep, max(rzad, h)
    assert y + rzad < 245, "nie miesci sie na stole"
    return out


def szesciokat(r):
    """Szesciokat wpisany w kolo r, z lekko zaokraglonymi rogami."""
    a = np.radians(np.arange(0, 360, 60))
    return Polygon(np.c_[r * np.cos(a), r * np.sin(a)]).buffer(-1.5).buffer(1.5, 12)


# ---------- napisy ----------
def napis(tekst, wys, waga="bold"):
    """Napis o wysokosci wielkich liter wys, wysrodkowany w poziomie, linia pisma na y=0."""
    tp = TextPath((0, 0), tekst, size=100, prop=FontProperties(family=["Inter", "DejaVu Sans"], weight=waga))
    g = Polygon()
    for r in tp.to_polygons():
        g = g.symmetric_difference(Polygon(r).buffer(0))
    k = wys / 72.7
    g = affinity.scale(g, k, k, origin=(0, 0))
    return affinity.translate(g, -(g.bounds[0] + g.bounds[2]) / 2, 0)


# ---------- kwiaty ----------
def platek(r0, r1, w, ostry=0.0):
    """Platek od promienia r0 do r1, szerokosc w; ostry 0..1: okragly albo spiczasty czubek."""
    t = np.linspace(0, 1, 40)
    s = np.sin(np.pi * t ** 0.75) ** (0.55 + 0.75 * ostry)
    y = r0 + (r1 - r0) * t
    return Polygon(np.r_[np.c_[w / 2 * s, y], np.c_[-w / 2 * s, y][::-1]]).buffer(0).convex_hull


def wieniec(p, n, faza=0.0):
    return [affinity.rotate(p, 360 / n * (i + faza), origin=(0, 0)) for i in range(n)]


def stokrotka(r):
    return [(p, 0) for p in wieniec(platek(.2 * r, r, .40 * r), 12)] + [(Point(0, 0).buffer(.29 * r, 32), 1)]


def slonecznik(r):
    return ([(p, 0) for p in wieniec(platek(.3 * r, r, .36 * r, 1), 14)] + [(p, 1) for p in wieniec(platek(.3 * r, .84 * r, .32 * r, 1), 14, .5)]
            + [(Point(0, 0).buffer(.42 * r, 40), 2)])


def wisnia(r):
    p = Point(0, .60 * r).buffer(.385 * r, 32)
    p = unary_union([p, Point(0, .2 * r).buffer(.1 * r)]).convex_hull
    return [(q, 0) for q in wieniec(p, 5)] + [(Point(0, 0).buffer(.2 * r, 32), 1)]


def roza(r):
    out = []
    for i, (n, d, q) in enumerate(((5, .56, .44), (5, .38, .36), (4, .23, .27), (3, .11, .17))):
        out += [(affinity.scale(Point(0, d * r).buffer(q * r, 32), 1.12, 1), i) for _ in range(1)]
        out[-1:] = [(p, i) for p in wieniec(out[-1][0], n, .5 * i)]
    return out


KWIATY = {"stokrotka": stokrotka, "wisnia": wisnia, "slonecznik": slonecznik, "roza": roza}


def obrys(kwiat):
    return unary_union([p for p, _ in kwiat])


def plaski(kwiat, rowek, na_zakladke=False):
    """Kwiat jako plaskie pola rozdzielone rowkami; wyzsze platki przykrywaja nizsze.
    Platki z jednego poziomu dziela sie po rowno albo zachodza na siebie jak w rozy (na_zakladke)."""
    pola, zakryte = [], Polygon()
    for poziom in sorted({i for _, i in kwiat}, reverse=True):
        rowne = [p for p, i in kwiat if i == poziom]
        nizej = zakryte
        for p in rowne:
            q = p.difference((zakryte if na_zakladke else nizej).buffer(rowek))
            if len(rowne) > 1 and not na_zakladke:
                a, b = np.arctan2(p.centroid.y, p.centroid.x), np.pi / len(rowne)
                klin = [(500 * np.cos(a + k * b), 500 * np.sin(a + k * b)) for k in (-1, 0, 1)]
                q = q.intersection(Polygon([(0, 0)] + klin).buffer(-rowek / 2))
            pola.append(q)
            zakryte = zakryte.union(p)
    return unary_union(pola).buffer(-0.25).buffer(0.25)


def relief(kwiat, z0, h, skok):
    """Wypukly kwiat; kazdy poziom o skok wyzej."""
    m = Manifold()
    for p, i in kwiat:
        b = p.bounds
        m += poduszka(p, z0, z0 + h + skok * i, min(h * .9, .3 * min(b[2] - b[0], b[3] - b[1])))
    return m


def bez_wysepek(m, h, sciezka=.42):
    """Scina to, co przy warstwie h zaczyna sie w powietrzu (Studio chce wtedy podpory): kazda wyspa przekroju musi lezec na nizszej warstwie."""
    t = to_trimesh(m)
    dol = t.bounds[0][2]
    zz = dol + np.r_[.1, np.arange(.2 + h / 2, t.extents[2], h)]
    poprz, noze = None, []
    for z, s in zip(zz, t.section_multiplane((0, 0, 0), (0, 0, 1), zz)):
        if s is None:
            continue
        surowe = unary_union([Polygon(q.exterior, q.interiors) for q in s.polygons_full])
        zostaje = []
        for k in getattr(surowe, "geoms", [surowe]):                      # cale wyspy
            if poprz is None or k.intersects(poprz):
                zostaje.append(k)
            else:
                noze.append(prism(k.buffer(.08), z - h / 2 - .01, z + h / 2 + .01))
        g = unary_union(zostaje)
        for o in (.5, .4, .3, .2):                                                # i takie, ktore od reszty oddziela przesmyk cienszy niz sciezka
            r = g.buffer(-sciezka * o, 4).buffer(sciezka * o, 4)
            zle = [k for k in getattr(r, "geoms", [r]) if poprz is not None and not k.is_empty and not k.intersects(poprz)]
            for k in zle:
                noze.append(prism(k.buffer(.08), z - h / 2 - .01, z + h / 2 + .01))
                g = g.difference(k.buffer(.08))
        poprz = g
    if not noze:
        return m
    m = (m - Manifold.batch_boolean(noze, OpType.Add)).simplify(.01)
    return Manifold.batch_boolean([k for k in m.decompose() if k.volume() > .05], OpType.Add)
