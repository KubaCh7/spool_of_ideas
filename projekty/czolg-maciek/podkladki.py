"""Podkladki pod wiezyczke: do juz zlozonego czolgu, gdy wiezyczka lata luzno. Wymiary w mm.

Wsuwa sie jedna z boku, miedzy wiezyczke a kadlub, bez rozbierania.
pip install numpy shapely trimesh manifold3d lxml networkx
python podkladki.py  ->  shims_podkladki.3mf
"""
from pathlib import Path
import numpy as np
import trimesh
from manifold3d import CrossSection, Manifold
from shapely.geometry import Point, Polygon
from shapely.geometry.polygon import orient

GRUBOSCI = (0.3, 0.4, 0.5, 0.6)   # tyle dziurek, ktora z kolei: 1 = najciensza
R_ZEW = 8.2                       # chowa sie cala pod wiezyczka przy kazdym obrocie
R_WEW = 2.95                      # na trzon zatrzasku
USTA = 3.7                        # wezsze niz trzon (4.0): wskakuje i nie wypada
OUT = Path(__file__).parent


def ksztalt(dziurki=0):
    g = Point(0, 0).buffer(R_ZEW, 96).difference(Point(0, 0).buffer(R_WEW, 64))
    u = USTA / 2
    g = g.difference(Polygon([(-u, 0), (-u, -3.2), (-3.4, -R_ZEW - 1), (3.4, -R_ZEW - 1), (u, -3.2), (u, 0)]))
    g = g.buffer(-0.3).buffer(0.6, 16).buffer(-0.3)
    for i in range(dziurki):
        a = np.radians(90 + 17 * (i - (dziurki - 1) / 2))
        g = g.difference(Point(5.6 * np.cos(a), 5.6 * np.sin(a)).buffer(0.55, 24))
    return g


def podkladka(grubosc, dziurki=0):
    g = orient(ksztalt(dziurki), 1.0)
    return Manifold.extrude(CrossSection([np.array(r.coords)[:-1] for r in (g.exterior, *g.interiors)]), grubosc)


if __name__ == "__main__":
    scene = trimesh.Scene()
    for i, t in enumerate(GRUBOSCI):
        m = podkladka(t, i + 1).to_mesh()
        t3 = trimesh.Trimesh(m.vert_properties[:, :3], m.tri_verts, process=True)
        print(t, t3.extents.round(2), "szczelna", t3.is_watertight)
        scene.add_geometry(t3.apply_translation((22 * i, 0, 0)), geom_name=f"podkladka_{i + 1}")
    scene.export(OUT / "shims_podkladki.3mf")
