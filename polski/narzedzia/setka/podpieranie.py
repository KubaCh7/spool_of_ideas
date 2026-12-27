"""Usuwa wyspy, czyli miejsca, ktore w danej warstwie zaczynaja sie w powietrzu (broda, ucho, lokiec figurki).
Zasada ta sama co w Bambu Studio: wyspa nie dotyka niczego w warstwie nizej. Pod kazda wchodzi maly skos z najblizszego miejsca."""
import numpy as np
from manifold3d import Manifold
from shapely.geometry import Point, Polygon, box
from shapely.ops import nearest_points

from .wspolne import prism

W = .42


def przekroj(m, z):
    g = Polygon()
    for q in sorted((Polygon(p) for p in m.slice(z).to_polygons() if len(p) > 2), key=lambda q: -q.area):
        g = g.symmetric_difference(q.buffer(0))
    return g.intersection(g.buffer(-W / 2).buffer(W))


def _czesci(g):
    return [q for q in getattr(g, "geoms", [g]) if q.geom_type == "Polygon" and not q.is_empty]


def podparte(m, h=.2, obroty=6, stromo=1.0, pierwsza=None):
    """pierwsza: grubosc pierwszej warstwy, gdy jest inna niz h."""
    for _ in range(obroty):
        z0, z1 = m.bounding_box()[2], m.bounding_box()[5]
        Z = np.arange(z0 + h / 2, z1, h) if pierwsza is None else np.r_[z0 + pierwsza / 2, np.arange(z0 + pierwsza + h / 2, z1, h)]
        P = [przekroj(m, z) for z in Z]
        dod = []
        for i in range(1, len(Z)):
            for q in _czesci(P[i]):
                if q.area >= 100 or q.buffer(-.1 * W).is_empty or q.buffer(.1 * W).intersects(P[i - 1]):
                    continue
                c = q.representative_point()
                gora = prism(q.buffer(.25), Z[i] - h / 2, Z[i] + h / 2)
                if Z[i] - z0 < 1.6:                                      # tuz nad stolem: prosto w dol
                    dod.append(prism(q.buffer(.25), z0, Z[i] + h / 2))
                    continue
                for k in range(1, i + 1):
                    d = P[i - k]
                    if d.is_empty:
                        continue
                    n = nearest_points(d, c)[0]
                    if n.distance(c) <= stromo * k * h:
                        s = d.buffer(-.6)
                        p = nearest_points(s, Point(n))[0] if not s.is_empty and s.distance(n) < 1.2 else n
                        dod.append(Manifold.batch_hull([gora, prism(box(p.x - .7, p.y - .7, p.x + .7, p.y + .7), Z[i - k] - h / 2, Z[i - k] + h / 2)]))
                        break
                else:                                                    # nic w poblizu: nozka do stolu
                    dod.append(prism(q.buffer(.6), z0, Z[i] + h / 2))
        if not dod:
            break
        m = m + Manifold.batch_boolean(dod, __import__("manifold3d").OpType.Add)
    return m
