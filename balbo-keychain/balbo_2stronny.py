"""Balbo dwustronny: ta sama twarz z obu stron, BALBO na bokach.

Dwie IDENTYCZNE polowki do sklejenia (plaskim do plaskiego).
python balbo_2stronny.py  ->  balbo_2stronny.3mf (obie polowki), balbo_2stronny_polowka.stl (drukuj x2)
"""
import sys
import numpy as np
import trimesh
from scipy.ndimage import gaussian_filter1d
from manifold3d import Manifold
from shapely import affinity
from shapely.geometry import LineString, Point

import balbo_keychain as b

# ---- do zmiany ----
NAPIS_DL = 25.0         # dlugosc napisu wzdluz boku
NAPIS_WYS = 4.2         # wysokosc liter (scianka ma ok. 6 mm)
NAPIS_GLEB = 0.7
BOK_OD, BOK_DO = -0.6, 27.0   # gladki kawalek boku: policzek i ucho (y)
KOLEK_D, KOLEK_GL = 2.0, 3.0  # otwory na kawalki filamentu 1,75
KOLKI = [(0, 8.0), (0, -13.8)]
OCZKO_GR = 2.0          # grubosc oczka w jednej polowce
# -------------------


def side_text(full):
    """Napis owiniety wokol prawej scianki; z=0 to linia sklejenia."""
    pts = np.array(full.exterior.coords)
    # lekko wygladzona kopia scianki: bez ostrego zalamania ucho/policzek
    pts = pts[(pts[:, 0] > 15) & (pts[:, 1] > BOK_OD - 2) & (pts[:, 1] < BOK_DO + 1.2)]
    line = LineString(pts[np.argsort(pts[:, 1])])
    raw = np.array([line.interpolate(s).coords[0] for s in np.arange(0, line.length, 0.1)])
    wall = LineString(gaussian_filter1d(raw, 10, axis=0, mode="nearest"))
    s0, s1 = (wall.project(Point(20.5, y)) for y in (BOK_OD, BOK_DO))
    mid = (s0 + s1) / 2

    g = b.text_flat(NAPIS_DL)
    h = g.bounds[3] - g.bounds[1]
    g = affinity.scale(g, 1, NAPIS_WYS / h, origin=(0, 0)).buffer(0.04)
    solid = Manifold.extrude(b.cross(g), 2 + NAPIS_GLEB).translate((0, 0, -NAPIS_GLEB)).refine_to_length(0.4)

    def at(s):
        p = wall.interpolate(s)
        return np.array([p.x, p.y])

    def wrap(v):
        s, t, n = v
        s += mid
        tan = at(s + 0.6) - at(s - 0.6)
        tan /= np.linalg.norm(tan)
        x, y = at(s) + n * np.array([tan[1], -tan[0]])                     # normalna na zewnatrz
        return x, y, t

    return solid.warp(wrap)


def half():
    body, full, lug = b.face()
    body -= b.prism(lug, OCZKO_GR, 20)
    text = side_text(full)
    body -= text
    body -= text.rotate((0, 180, 0))                                       # drugi bok
    for x, y in KOLKI:
        body -= b.prism(Point(x, y).buffer(KOLEK_D / 2, 32), -1, KOLEK_GL)
    return body


def to_trimesh(m):
    g = m.to_mesh()
    return trimesh.Trimesh(g.vert_properties[:, :3], g.tri_verts, process=True)


if __name__ == "__main__":
    h = half()
    parts = [p for p in h.decompose() if p.volume() > 0.5]
    assert len(parts) == 1, f"polowka rozpadla sie na {len(parts)} czesci"
    h = parts[0]
    m = to_trimesh(h)
    print("polowka", m.extents.round(1), "| szczelna", m.is_watertight, "| trojkaty", len(m.faces))
    print("calosc grubosc", round(2 * m.extents[2], 1))
    m.export(b.OUT / "balbo_2stronny_polowka.stl")
    scene = trimesh.Scene()
    for name, x in (("polowka_1", -27), ("polowka_2", 27)):
        scene.add_geometry(m.copy().apply_translation((x, 0, 0)), geom_name=name)
    scene.export(b.OUT / "balbo_2stronny.3mf")
    if len(sys.argv) > 1:                                                  # zlozony, tylko do podgladu
        to_trimesh(h + h.rotate((0, 180, 0))).export(sys.argv[1])
