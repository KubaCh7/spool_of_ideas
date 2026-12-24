"""Balbo: dwustronny brelok z twarza maine coona, BALBO na bokach. Wymiary w mm.

Dwie IDENTYCZNE polowki bez kleju: spina je klin na jaskolczy ogon wsuwany od gory
miedzy oczkami, a klin ma na koncu wlasne oczko: kolko od kluczy przechodzi przez wszystkie trzy.
pip install numpy scipy shapely trimesh manifold3d matplotlib lxml networkx
python balbo.py  ->  balbo_keychain_balbo_brelok.3mf (2 polowki, 2 kolki i klin)
"""
import sys
from pathlib import Path
import numpy as np
import trimesh
from manifold3d import CrossSection, Manifold, Mesh
from matplotlib.font_manager import FontProperties
from matplotlib.textpath import TextPath
from scipy.interpolate import splev, splprep
from scipy.ndimage import gaussian_filter, gaussian_filter1d
from shapely import affinity
from shapely.geometry import LineString, Point, Polygon, box
from shapely.geometry.polygon import orient
from shapely.ops import unary_union

# ---- do zmiany ----
NAPIS = "BALBO"
NAPIS_DL = 25.0         # dlugosc napisu wzdluz boku
NAPIS_WYS = 4.2         # wysokosc liter (scianka ma ok. 6 mm)
NAPIS_GLEB = 0.7
BOK_OD, BOK_DO = -0.6, 27.0   # gladki kawalek boku: policzek i ucho (y)
KOLEK_D, KOLEK_GL = 4.0, 3.0  # kolki ustalajace: srednica i glebokosc w polowce
KOLKI = [(-9.0, -7.0), (9.0, -7.0)]
KOLEK_LUZ = 0.1         # luz kolka na strone
ZEBRO = 0.05            # o tyle zeberka klina sa za duze i zgniataja sie przy wciskaniu (wiecej = ciasniej)
KLIN_LUZ = 0.12         # luz klina na strone (mniej = ciasniej)
OCZKO_GR = 3.8          # grubosc oczka w jednej polowce
BAZA = 3.0              # grubosc przy krawedzi
OCZKO_OTWOR = 4.5       # srednica otworu na kolko
# -------------------
GRID = 0.15
OCZKO = (0, 17.4)
OUT = Path(__file__).parent


# ---------- 2D ----------
def curve(pts, n=40):
    """Gladka krzywa przez punkty."""
    pts = np.array(pts, float)
    tck, _ = splprep(pts.T, s=0, k=min(3, len(pts) - 1))
    return np.array(splev(np.linspace(0, 1, n), tck)).T


def path(*segs):
    return Polygon(np.vstack([curve(s) if len(s) > 2 else np.array(s, float) for s in segs])).buffer(0)


def mirror(g):
    return affinity.scale(g, -1, 1, origin=(0, 0))


def both(g):
    return unary_union([g, mirror(g)])


def stroke(pts, w0, w1=None):
    """Kreska o zmiennej grubosci (w0 na poczatku, w1 na koncu)."""
    w1 = w0 if w1 is None else w1
    c = curve(pts, 30)
    w = np.linspace(w0, w1, len(c)) / 2
    discs = [Point(p).buffer(r) for p, r in zip(c, w)]
    return unary_union([unary_union([a, b]).convex_hull for a, b in zip(discs, discs[1:])])


def outline():
    half = path(
        [(0, 13.6), (3, 13.8), (6.2, 14.6)],
        [(6.2, 14.6), (7.6, 19.6), (10.8, 24.6), (15.2, 28.4)],           # ucho, wewnetrzna krawedz
        [(15.2, 28.4), (16.6, 31.2), (19.2, 34.6)],                       # pedzelek
        [(19.2, 34.6), (19.4, 31.4), (18.8, 28.2)],
        [(18.8, 28.2), (20.6, 22.5), (21.3, 16.5), (20.4, 10.5)],         # ucho, zewnetrzna krawedz
        [(20.4, 10.5), (21.3, 5), (23.6, -1.5)],                          # policzek
        [(23.6, -1.5), (21.4, -2.8)],
        [(21.4, -2.8), (22.4, -5.5), (23.0, -8.5)],                       # kosmyki kryzy
        [(23.0, -8.5), (19.9, -9.0)],
        [(19.9, -9.0), (20.0, -12), (19.6, -14.8)],
        [(19.6, -14.8), (16.3, -14.2)],
        [(16.3, -14.2), (15.6, -17), (14.0, -19.8)],
        [(14.0, -19.8), (11.0, -18.2)],
        [(11.0, -18.2), (9.6, -20.8), (7.4, -23.0)],
        [(7.4, -23.0), (5.0, -20.8)],
        [(5.0, -20.8), (3.0, -23.0), (0, -25.0)],
        [(0, -25.0), (0, 13.6)],
    )
    g = both(half.buffer(0.01))
    g = g.buffer(-0.6).buffer(1.2).buffer(-0.6)                           # zaokraglone czubki i wciecia
    return Polygon(g.exterior).simplify(0.01)


EYE = path([(3.8, -1.3), (5.9, 2.1), (9.2, 3.5), (13.2, 2.2)],
           [(13.2, 2.2), (11.6, -1.0), (8.4, -2.6), (3.8, -1.3)])
PUPIL = affinity.scale(Point(8.7, 0.4).buffer(1, 32), 1.15, 4.2)
NOSE = path([(-3.0, -4.7), (0, -4.2), (3.0, -4.7)],
            [(3.0, -4.7), (2.0, -6.5), (0, -7.6)],
            [(0, -7.6), (-2.0, -6.5), (-3.0, -4.7)])
EAR_IN = path([(8.9, 15.6), (10.6, 20.6), (16.6, 26.8)],
              [(16.6, 26.8), (18.6, 21), (18.2, 13.8)],
              [(18.2, 13.8), (13.5, 13.4), (8.9, 15.6)])

STRIPES = both(unary_union([
    stroke([(1.7, 12.6), (1.9, 9.5), (1.3, 6.0)], 1.0, 0.8),              # "M" na czole
    stroke([(5.2, 12.9), (5.0, 9.8), (3.4, 6.6)], 1.2, 0.8),
    stroke([(9.0, 11.6), (9.4, 9.2), (8.0, 7.0)], 1.2, 0.8),
    stroke([(20.6, 3.4), (17.6, 1.6), (15.0, 1.6)], 1.2, 0.8),            # policzki
    stroke([(21.0, -2.8), (17.6, -3.2), (14.4, -2.0)], 1.2, 0.8),
]))
FUR = both(unary_union([
    stroke([(19.6, -8.6), (17.2, -7.6), (14.8, -7.4)], 1.1, 0.7),         # kryza
    stroke([(16.0, -13.8), (14.2, -12.2), (12.2, -11.4)], 1.1, 0.7),
    stroke([(11.0, -17.8), (10.0, -16.0), (8.6, -14.8)], 1.1, 0.7),
    stroke([(5.0, -20.6), (4.7, -19.4), (4.0, -18.4)], 1.1, 0.7),
]))
MOUTH = both(unary_union([
    stroke([(0, -7.4), (0, -8.8), (0, -10.4)], 0.9),
    stroke([(0, -10.4), (2.4, -12.1), (5.6, -11.7)], 0.9, 0.7),
]))
SPOTS = both(unary_union([Point(p).buffer(0.42) for p in
                          [(4.2, -7.9), (6.2, -7.5), (4.8, -9.7), (6.9, -9.3)]]))
EAR_HAIR = both(unary_union([
    stroke([(9.6, 14.6), (12.2, 17.4), (13.8, 21.0)], 1.5, 0.8),
    stroke([(11.4, 13.4), (14.2, 16.2), (15.9, 20.4)], 1.5, 0.8),
    stroke([(13.6, 12.4), (16.2, 15.0), (17.4, 18.2)], 1.4, 0.8),
]))


# ---------- rzezba (mapa wysokosci) ----------
def bump(X, Y, cx, cy, rx, ry, h, p=1.0, rot=0.0):
    """Gladka kopula: h na srodku, 0 na brzegu elipsy."""
    a = np.radians(rot)
    dx, dy = X - cx, Y - cy
    u, v = dx * np.cos(a) + dy * np.sin(a), -dx * np.sin(a) + dy * np.cos(a)
    r2 = np.clip((u / rx) ** 2 + (v / ry) ** 2, 0, 1)
    return h * (1 - r2) ** p


def height(X, Y):
    A = np.abs(X)
    h = BAZA + bump(X, Y, 0, -2.0, 27, 27, 2.6, 1.5)                      # glowa
    h += bump(A, Y, 8.6, 5.6, 8.0, 4.2, 0.9, 1.6, rot=6)                  # luki brwiowe
    h += bump(X, Y, 0, 0.5, 4.4, 11.0, 1.4, 1.5)                          # grzbiet nosa
    muzzle = np.maximum(bump(A, Y, 3.9, -9.2, 6.2, 5.0, 2.6),             # pysk
                        bump(X, Y, 0, -13.8, 5.4, 4.4, 1.9))              # broda
    h += np.maximum(muzzle, bump(X, Y, 0, -6.0, 4.6, 4.4, 1.7))
    h += bump(A, Y, 14.6, -5.5, 7.0, 7.5, 0.7, 1.5)                       # policzki
    return h


# ---------- 3D ----------
def cross(g):
    polys = [orient(p, 1.0) for p in ([g] if g.geom_type == "Polygon" else g.geoms)]
    rings = []
    for p in polys:
        rings.append(np.array(p.exterior.coords)[:-1])
        rings += [np.array(i.coords)[:-1] for i in p.interiors]
    return CrossSection(rings)


def rnd(g, r):
    return g.buffer(-r).buffer(r, 24)


def prism(g, z0, z1):
    return Manifold.extrude(cross(g), z1 - z0).translate((0, 0, z0))


def relief(offset):
    """Bryla pod powierzchnia twarzy, podniesiona o offset."""
    xs = np.arange(-26, 26 + GRID, GRID)
    ys = np.arange(-28, 36 + GRID, GRID)
    X, Y = np.meshgrid(xs, ys)
    Z = gaussian_filter(height(X, Y), 0.3 / GRID) + offset
    ny, nx = X.shape
    n = nx * ny
    v = np.vstack([np.c_[X.ravel(), Y.ravel(), Z.ravel()],
                   np.c_[X.ravel(), Y.ravel(), np.full(n, -1.0)]])
    i = np.arange(n).reshape(ny, nx)
    a, b, c, d = (q.ravel() for q in (i[:-1, :-1], i[:-1, 1:], i[1:, 1:], i[1:, :-1]))
    f = [np.c_[a, b, c], np.c_[a, c, d], np.c_[a, c, b] + n, np.c_[a, d, c] + n]
    rim = np.concatenate([i[0, :], i[1:, -1], i[-1, -2::-1], i[-2:0:-1, 0]])
    r2 = np.roll(rim, -1)
    f += [np.c_[rim, rim + n, r2 + n], np.c_[rim, r2 + n, r2]]
    m = Manifold(Mesh(v.astype(np.float32), np.vstack(f).astype(np.uint32)))
    assert not m.is_empty(), m.status()
    return m


def text_flat(width):
    tp = TextPath((0, 0), NAPIS, size=300,
                  prop=FontProperties(family=["Inter", "DejaVu Sans"], weight="bold"))
    g = Polygon()
    for ring in tp.to_polygons():
        g = g.symmetric_difference(Polygon(ring).buffer(0))
    x0, y0, x1, y1 = g.bounds
    s = width / (x1 - x0)
    g = affinity.scale(affinity.translate(g, -(x0 + x1) / 2, -(y0 + y1) / 2), s, s, origin=(0, 0))
    return g


def face():
    """Sama twarz: bryla z plaskim spodem na z=0 i jej obrys."""
    sil = outline()
    ring_c = OCZKO
    # plaska gora: strop nad glowa klina opiera sie na obu sciankach i drukuje bez podpor
    w = GLOWA_R + GLOWA_LUZ + 1.6
    lug = unary_union([rnd(box(-w, 12, w, OCZKO_Y1), 1.4), Polygon([(-w, 16), (w, 16), (w + 0.8, 12), (-w - 0.8, 12)])])
    lug = lug.buffer(1).buffer(-1)
    full = unary_union([sil, lug]).buffer(0.8).buffer(-0.8)

    surf = relief(0)

    def cut(region, depth):
        """Obniz powierzchnie w obszarze region o depth."""
        return prism(region, -2, 20) - relief(-depth)

    body = prism(full, 0, 20) ^ surf
    ears = both(EAR_IN)
    body -= cut(ears.difference(EAR_HAIR), 1.3)
    body -= cut(unary_union([STRIPES, FUR]), 0.9)
    body -= cut(MOUTH, 1.1)
    body -= cut(SPOTS, 0.7)
    body += prism(NOSE, 1, 20) ^ relief(1.0)

    # oczy na wylot, zrenica zostaje jako mostek
    rim = both(EYE.buffer(1.0)).difference(both(EYE))
    body += prism(rim, 1, 20) ^ relief(0.6)
    body -= prism(both(EYE.difference(PUPIL)), -1, 20)

    body += prism(lug.difference(sil.buffer(-0.02)), 0, OCZKO_GR + 0.02)
    body -= prism(Point(ring_c).buffer(OCZKO_OTWOR / 2, 64), -1, 20)
    body = body.simplify(0.01).trim_by_plane((0, 0, 1), 0.02).translate((0, 0, -0.02))
    return body, full, box(-7, 13, 7, 26).difference(sil.buffer(-0.02))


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

    g = text_flat(NAPIS_DL)
    h = g.bounds[3] - g.bounds[1]
    g = affinity.scale(g, 1, NAPIS_WYS / h, origin=(0, 0)).buffer(0.04)
    solid = Manifold.extrude(cross(g), 2 + NAPIS_GLEB).translate((0, 0, -NAPIS_GLEB)).refine_to_length(0.4)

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


# ---------- klin ----------
KLIN_A, KLIN_B, KLIN_Z = 1.9, 3.0, 1.9    # polowa szerokosci przy linii styku i w glebi, glebokosc w polowce
GLOWA_R, GLOWA_LUZ = 3.8, 0.15                                             # oczko na koncu klina
GLOWA_Y0, GLOWA_Y1 = 14.2, 23.4                                            # spod (opiera sie o kota) i czubek, wystaje do chwytania
OCZKO_Y1 = 21.9                                                            # gora oczek polowek
KLIN_GORA = GLOWA_Y0 + 0.6
KLIN_DOL = -17.0


def wzdluz_y(pts, y0, y1):
    """Profil (x, z) wyciagniety od y0 do y1."""
    return Manifold.extrude(cross(Polygon(pts)), y1 - y0).rotate((90, 0, 0)).translate((0, y1, 0))


def klin():
    """Przekroj muszki; na z=0 linia styku polowek. Sam klin wchodzi luzno, siedzi na zeberkach."""
    a, b, z = KLIN_A - 0.05, KLIN_B - 0.05, KLIN_Z
    pts = [(-b, -z), (b, -z), (a, 0), (b, z), (-b, z), (-a, 0)]
    m = wzdluz_y(pts, KLIN_DOL + 0.3, KLIN_GORA)
    # sciety czubek latwo trafia w rowek
    waski = wzdluz_y([(x * 0.8, q * 0.85) for x, q in pts], KLIN_DOL + 0.3, KLIN_DOL + 0.31)
    czubek = [Manifold.batch_hull([wzdluz_y(q, KLIN_DOL + 1.8, KLIN_DOL + 1.81), wzdluz_y([(x * 0.8, z2 * 0.85) for x, z2 in q], KLIN_DOL + 0.3, KLIN_DOL + 0.31)])
              for q in ([(-b, -z), (b, -z), (a, 0), (-a, 0)], [(-a, 0), (a, 0), (b, z), (-b, z)])]
    m = (m ^ Manifold.cube((20, 60, 20)).translate((-10, KLIN_DOL + 1.8, -10))) + czubek[0] + czubek[1]
    k = (b - a) / z
    n = np.hypot(1, k)
    wys = KLIN_LUZ + 0.05 / n + ZEBRO                                      # prostopadle do skosu: luz + zgniot
    for sx in (-1, 1):
        for sz in (-1, 1):
            def zebro(h):
                q = [(a + k * 0.75 - 0.3, 0.75), (a + k * 0.75, 0.75), (a + k * 1.05 + h / n, 1.05 - h * k / n), (a + k * 1.35, 1.35), (a + k * 1.35 - 0.3, 1.35)]
                return [(sx * x, sz * y) for x, y in q]
            m += Manifold.batch_hull([wzdluz_y(zebro(0.01), KLIN_GORA - 15, KLIN_GORA - 14.99), wzdluz_y(zebro(wys), KLIN_GORA - 11, KLIN_GORA - 1)])
    y = GLOWA_Y1 - GLOWA_R
    glowa = unary_union([box(-GLOWA_R, GLOWA_Y0, GLOWA_R, y), Point(0, y).buffer(GLOWA_R, 48)])
    glowa = rnd(glowa, 0.4).difference(Point(OCZKO).buffer(OCZKO_OTWOR / 2, 48))
    f = 0.3                                                                # sciete krawedzie: gladko wchodzi i bez "slonia"
    return m + prism(glowa.buffer(-f), -z, z) + prism(glowa, f - z, z - f)


def rowek():
    """Miejsce na klin w jednej polowce: od gory miedzy oczkami, u dolu dziurka do wypchniecia."""
    c, a, b, z = KLIN_LUZ, KLIN_A, KLIN_B, KLIN_Z
    k = (b - a) / z
    d = c * np.hypot(1, k)                                                 # luz prostopadle do skosu
    top = z + 0.2
    g = wzdluz_y([(-a - d + k, -1), (a + d - k, -1), (a + d + k * top, top), (-a - d - k * top, top)], KLIN_DOL, 40)
    g += wzdluz_y([(-a - d - 0.3, -0.01), (a + d + 0.3, -0.01), (a + d + k * 0.3, 0.3), (-a - d - k * 0.3, 0.3)], KLIN_DOL, 40)
    otwor = Manifold.cylinder(20, 1.1, 1.1, 24).rotate((90, 0, 0)).translate((0, KLIN_DOL + 0.5, 0))
    # kieszen na oczko klina, otwarta od gory
    w = GLOWA_R + GLOWA_LUZ
    g += prism(box(-w, GLOWA_Y0 - 0.15, w, 40), -1, top) + prism(box(-w - 0.3, GLOWA_Y0 - 0.45, w + 0.3, 40), -1, 0.3)
    # otwor w stropie w dwoch krokach: kazda warstwa mostu ma sie na czym oprzec
    r, (_, y) = OCZKO_OTWOR / 2, OCZKO
    g += prism(box(-w, y - r, w, y + r), top - 0.01, top + 0.2) + prism(box(-r, y - r, r, y + r), top + 0.19, top + 0.4)
    return g + otwor


def half():
    body, full, lug = face()
    body -= prism(lug, OCZKO_GR, 20)
    text = side_text(full)
    body -= text
    body -= text.rotate((0, 180, 0))                                       # drugi bok
    r = OCZKO_OTWOR / 2                                                    # sfazowany otwor: kolko latwiej wchodzi
    body -= Manifold.cylinder(1.01, r, r + 0.4, 64).translate((*OCZKO, OCZKO_GR - 0.4))
    for x, y in KOLKI:
        body -= prism(Point(x, y).buffer(KOLEK_D / 2 + KOLEK_LUZ, 48), -1, KOLEK_GL)
    return body - rowek()


def kolek():
    """Walec ze scietymi koncami; dwa takie nie daja polowkom sie przesuwac."""
    r, h, f = KOLEK_D / 2, 2 * KOLEK_GL - 0.5, 0.4
    return (Manifold.cylinder(f, r - f, r, 48) + Manifold.cylinder(h - 2 * f, r, r, 48).translate((0, 0, f))
            + Manifold.cylinder(f, r, r - f, 48).translate((0, 0, h - f)))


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
    scene = trimesh.Scene()
    for name, x in (("polowka_1", -36), ("polowka_2", 36)):
        scene.add_geometry(m.copy().apply_translation((x, 0, 0)), geom_name=name)
    scene.add_geometry(to_trimesh(klin()).apply_translation((0, 0, KLIN_Z)), geom_name="klin")
    for i, y in enumerate((32, 43), 1):
        scene.add_geometry(to_trimesh(kolek()).apply_translation((0, y, 0)), geom_name=f"kolek_{i}")
    scene.export(OUT / "balbo_keychain_balbo_brelok.3mf")
    # cztery komplety na jednym plate: polowki w dwoch rzedach, kliny i kolki miedzy nimi
    kl = to_trimesh(klin()).apply_translation((0, 0, KLIN_Z))
    kl.apply_translation(-kl.bounds.mean(axis=0) * [1, 1, 0]).apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2, (0, 0, 1)))
    scene = trimesh.Scene()
    for i in range(4):
        x = (i - 1.5) * 54
        czesci = [("polowka_1", m, x, 48), ("polowka_2", m, x, -48), ("klin", kl, x, -7), ("kolek_1", to_trimesh(kolek()), x - 10, 8), ("kolek_2", to_trimesh(kolek()), x + 10, 8)]
        for name, t, px, py in czesci:
            t = t.copy()
            t.apply_translation(np.array([px, py, 0]) - t.bounds.mean(axis=0) * [1, 1, 0])
            scene.add_geometry(t, geom_name=f"{name}_nr{i + 1}")
    scene.export(OUT / "balbo_keychain_x4_balbo_brelok_x4.3mf")
    if len(sys.argv) > 1:                                                  # zlozony, tylko do podgladu
        to_trimesh(h + h.rotate((0, 180, 0))).export(sys.argv[1])
