"""Czolg MACIEK: brelok. Wiezyczka 360 stopni, lufa gora/dol. Wymiary w mm.

pip install numpy shapely trimesh manifold3d matplotlib lxml networkx
python czolg.py  ->  czolg_maciek.3mf (wszystkie czesci na stole) + osobne STL
Osie: x = przod, y = lewy bok, z = gora.
"""
import sys
from pathlib import Path
import numpy as np
import trimesh
from manifold3d import CrossSection, Manifold
from matplotlib.font_manager import FontProperties
from matplotlib.textpath import TextPath
from shapely import affinity
from shapely.geometry import Point, Polygon, box
from shapely.geometry.polygon import orient

# ---- do zmiany ----
NAPIS = "MACIEK"
NAPIS_DL, NAPIS_WYS, NAPIS_GLEB = 45.0, 5.2, 0.8
OCZKO_R = 2.4           # promien otworu na kolko
LUZ = 0.3               # luz czesci ruchomych na strone
LUZ_BEBNA = 0.12        # luz lufy miedzy policzkami (mniej = ciezej chodzi)
OSKA_D = 2.0            # otwor na oske z filamentu 1,75
# -------------------
COKOL = 7.5             # wysokosc cokolu z napisem
W = 15.0                # polowa szerokosci czolgu
GAS = 6.0               # szerokosc gasienicy
Z_GAS = COKOL + 11.0    # gora gasienic
POKLAD = 23.5
OBROT_X = 3.0           # srodek wiezyczki
KOLEK_R = 3.0
GNIAZDO = 6.0           # jak gleboko kolek wchodzi w wiezyczke
LUZ_PION = 0.25         # luz wiezyczki w pionie
OS_X, OS_Z = 8.8, 5.2   # oska lufy wzgledem wiezyczki
BEBEN_R, BEBEN_W = 4.0, 7.0
LUFA_R, LUFA_PLASKO = 2.5, 2.0
OUT = Path(__file__).parent


def cross(g):
    polys = [orient(p, 1.0) for p in ([g] if g.geom_type == "Polygon" else g.geoms)]
    rings = []
    for p in polys:
        rings.append(np.array(p.exterior.coords)[:-1])
        rings += [np.array(i.coords)[:-1] for i in p.interiors]
    return CrossSection(rings)


def prism(g, z0, z1):
    return Manifold.extrude(cross(g), z1 - z0).translate((0, 0, z0))


def side(g, y0, y1):
    """Profil (x, z) wyciagniety w poprzek czolgu od y0 do y1."""
    return Manifold.extrude(cross(g), y1 - y0).rotate((90, 0, 0)).translate((0, y1, 0))


def cyl(r0, r1, z0, z1, x=0, y=0, n=96):
    return Manifold.cylinder(z1 - z0, r0, r1, n).translate((x, y, z0))


def cube(x0, x1, y0, y1, z0, z1):
    return Manifold.cube((x1 - x0, y1 - y0, z1 - z0)).translate((x0, y0, z0))


def rnd(g, r):
    return g.buffer(-r).buffer(r, 16)


def loft(a, za, b, zb):
    return Manifold.batch_hull([prism(a, za, za + 0.01), prism(b, zb - 0.01, zb)])


def napis():
    tp = TextPath((0, 0), NAPIS, size=300, prop=FontProperties(family=["Inter", "DejaVu Sans"], weight="bold"))
    g = Polygon()
    for ring in tp.to_polygons():
        g = g.symmetric_difference(Polygon(ring).buffer(0))
    x0, y0, x1, y1 = g.bounds
    g = affinity.translate(g, -(x0 + x1) / 2, -(y0 + y1) / 2)
    return affinity.scale(g, NAPIS_DL / (x1 - x0), NAPIS_WYS / (y1 - y0), origin=(0, 0))


# ---------- kadlub ----------
TRACK = affinity.translate(rnd(Polygon([(-19.5, 0), (19.5, 0), (26.5, 6.4), (26.5, 8), (23, 11), (-23, 11), (-26.5, 8), (-26.5, 6.4)]), 1.2), 0, COKOL)
WHEELS = [(x, COKOL + 5.2, 3.95) for x in (-16.8, -8.4, 0, 8.4, 16.8)] + [(-22.9, COKOL + 7.1, 2.4), (22.9, COKOL + 7.1, 2.4)]


def track():
    """Prawa gasienica; zewnetrzna strona patrzy w -y."""
    y_out, y_in = -W, -W + GAS
    t = side(TRACK, y_out, y_in + 0.5)
    ring, k = TRACK.exterior, 0.0
    step = ring.length / round(ring.length / 2.5)
    while k < ring.length - 0.1:                                          # ogniwa
        p, q = ring.interpolate(k), ring.interpolate((k + 0.1) % ring.length)
        a = np.degrees(np.arctan2(q.y - p.y, q.x - p.x))
        a = (a + 90) % 180 - 90
        if p.y < COKOL + 6.5 and 10 < abs(a) < 70:                         # dolne skosy: zabki nie zwisaja
            a = np.sign(a) * 100
        n = affinity.translate(affinity.rotate(box(-0.55, -0.65, 0.55, 0.65), a, origin=(0, 0)), p.x, p.y)
        if p.y < Z_GAS - 0.1:                                             # pod blotnikiem bez rowkow
            t -= side(n, y_out - 1, y_in + 1)
        k += step
    d = 1.8                                                                # wneka na kola, sufit 45 stopni
    well = TRACK.buffer(-1.7)
    deep = well.intersection(affinity.translate(well, 0, -d))
    t -= Manifold.batch_hull([side(well, y_out - 0.1, y_out + 0.01), side(deep, y_out + d - 0.01, y_out + d)])
    for x, z, r in WHEELS:
        w = cyl(r, r - 0.6, -0.5, d - 0.1)
        if r > 3:
            w -= cyl(r - 1.5, r - 1.1, d - 0.8, d + 1)
            w += cyl(1.3, 1.0, 0, d - 0.1, n=6)
        else:
            w -= cyl(0.8, 0.9, d - 0.8, d + 1, n=6)
        t += w.rotate((90, 0, 0)).translate((x, y_out + d, z))
    return t


def hull():
    # cokol z napisem i oczkiem
    base = rnd(box(-28, -16, 28, 16), 2)
    lug = Point(-32.3, 0).buffer(OCZKO_R + 2.8, 48).union(box(-32.3, -OCZKO_R - 2.8, -27, OCZKO_R + 2.8))
    h = loft(base.buffer(-0.3), 0, base, 0.3) + prism(base, 0.3, COKOL - 0.5) + loft(base, COKOL - 0.5, base.buffer(-0.5), COKOL)
    h += loft(lug.buffer(-0.3), 0, lug, 0.3) + prism(lug, 0.3, 4.2)
    h -= cyl(OCZKO_R, OCZKO_R, -1, 9, -32.3)
    txt = side(affinity.translate(napis(), 0, COKOL / 2 - 0.1), -17, -16 + NAPIS_GLEB)
    h -= txt + txt.rotate((0, 0, 180))

    right = track()
    h += right + right.mirror((0, 1, 0))
    yi = W - GAS + 0.2
    c = COKOL
    h += side(Polygon([(-19, c - 1), (19.5, c - 1), (19.5, c), (26.3, c + 8), (24.4, Z_GAS + 1), (-24.4, Z_GAS + 1), (-25.0, c + 7), (-19, c)]), -yi, yi)
    # blotniki
    for y in (-1, 1):
        a, b = sorted((y * (W + 0.2), y * (yi - 1)))
        h += loft(rnd(box(-23, a, 23, b), 0.8), Z_GAS - 0.4, rnd(box(-24.4, a, 24.4, b), 0.8), Z_GAS + 0.9)
    # pochyly pancerz
    lo, hi = box(-24.2, -13.6, 24.2, 13.6), box(-21.5, -10.6, 16.5, 10.6)
    h += loft(lo, Z_GAS + 0.8, hi, POKLAD)

    # beczki paliwa na bokach z tylu
    for y in (-1, 1):
        drum = cyl(1.6, 2.1, 0, 0.5, n=48) + cyl(2.1, 2.1, 0.5, 9.5, n=48) + cyl(2.1, 1.6, 9.5, 10, n=48)
        for k in (3, 6.4):
            drum -= cyl(3, 3, k, k + 0.6, n=48) - cyl(1.75, 1.75, k - 1, k + 2, n=48)
        h += drum.rotate((0, 90, 0)).translate((-20.5, y * 13.0, Z_GAS + 2.6))
        # skrzynka z przodu na blotniku
        a, b = sorted((y * 14.4, y * 10.5))
        h += prism(box(3, a, 10, b), Z_GAS, Z_GAS + 2.6)

    # krata silnika
    for x in np.arange(-19.8, -13, 1.9):
        h -= cube(x, x + 0.95, -6.5, 6.5, POKLAD - 0.8, POKLAD + 1)
    # przednia plyta: wlaz kierowcy, km, reflektor
    dx, dz = 24.2 - 16.5, POKLAD - Z_GAS - 0.8
    ang = np.degrees(np.arctan2(dz, dx))

    def glacis(m, t, y):
        return m.rotate((0, ang, 0)).translate((16.5 + dx * t, y, POKLAD - dz * t))
    h += glacis(loft(rnd(box(-2.6, -3, 2.6, 3), 0.5), -0.6, rnd(box(-2.1, -2.5, 2.1, 2.5), 0.5), 0.9), 0.47, 4.2)
    h -= glacis(cube(-1.3, -0.4, -1.8, 1.8, 0.3, 3), 0.47, 4.2)
    h += glacis(cyl(2.2, 1.5, -0.6, 1.2), 0.5, -4.6) + glacis(cyl(0.9, 0.9, 0, 2.2, n=24), 0.5, -4.6)
    for y in (-9.7, 9.7):
        h += glacis(cyl(1.6, 1.4, -0.6, 1.3), 0.62, y)
    # rury wydechowe z tylu
    for y in (-5, 5):
        h += (cyl(1.5, 1.3, -2, 1.2) - cyl(0.7, 0.8, 0.2, 2)).rotate((0, -55, 0)).translate((-22.7, y, Z_GAS + 3))

    # przelot na kolek od spodu, stozek zamiast plaskiego sufitu
    r = KOLEK_R + LUZ
    h -= cyl(KOLEK_R + 2.4, KOLEK_R + 2.4, -1, 16, OBROT_X)
    h -= cyl(KOLEK_R + 2.4, r, 16, 16 + 2.4 - LUZ, OBROT_X) + cyl(r, r, 18, POKLAD + 1, OBROT_X)
    return h


# ---------- kolek trzymajacy wiezyczke ----------
KOLEK_Z = 14.4          # wysokosc, na ktorej glowka opiera sie o stozek
KOLEK_L = POKLAD + LUZ_PION + GNIAZDO - KOLEK_Z


def d_profile(r, flat):
    return Point(0, 0).buffer(r, 48).intersection(box(-9, -9, flat, 9))


def pin():
    """Glowka na stole; gora scieta w D, zeby po sklejeniu krecila sie z wiezyczka."""
    p = cyl(KOLEK_R + 1.8, KOLEK_R + 2, 0, 0.3) + cyl(KOLEK_R + 2, KOLEK_R + 2, 0.3, 2) + cyl(KOLEK_R + 2, KOLEK_R, 2, 4)
    zd = KOLEK_L - GNIAZDO
    p += cyl(KOLEK_R, KOLEK_R, 3.9, zd) + prism(d_profile(KOLEK_R, 2.2), zd - 0.1, KOLEK_L - 0.4)
    return p + prism(d_profile(KOLEK_R - 0.3, 1.9), KOLEK_L - 0.5, KOLEK_L)


# ---------- wiezyczka ----------
def barrel_profile(r):
    """Kolo ze scietym spodem: lufa lezy plasko na stole."""
    return Point(0, 0).buffer(r, 32).intersection(box(-20, -LUFA_PLASKO, 20, 20))


def along_x(g, x0, x1):
    """Profil (y, z) wyciagniety wzdluz x."""
    m = Manifold.extrude(cross(g), x1 - x0)
    return m.rotate((90, 0, 0)).rotate((0, 0, 90)).translate((x0, 0, 0))


def turret():
    half = lambda p: Polygon(p + [(x, -y) for x, y in reversed(p)])
    base = rnd(half([(13.2, 6.0), (6, 10.4), (-6, 10.4), (-14, 6.6)]), 2.5)
    top = rnd(half([(10.4, 4.8), (4.5, 7.8), (-5, 7.8), (-11.6, 5.0)]), 2)
    t = loft(base.buffer(-0.4), 0, base, 0.4) + loft(base, 0.4, base, 2.2) + loft(base, 2.2, top, 10.6)
    # wiezyczka dowodcy, wlaz ladowniczego, wentylatory
    t += cyl(3.7, 3.4, 10, 12.8, -4.2, 3.4) - cyl(2.5, 2.5, 12.3, 14, -4.2, 3.4) + cyl(1.9, 1.7, 12, 13.1, -4.2, 3.4, 48)
    t += cyl(2.7, 2.4, 10, 11.6, -4.2, -4.2) + cyl(1.4, 0.9, 10, 11.6, 3.4, -4.4, 48) + cyl(1.4, 0.9, 10, 11.6, 3.4, 4.4, 48)

    t -= prism(d_profile(KOLEK_R + 0.12, 2.32), -1, GNIAZDO)               # gniazdo kolka
    t -= cyl(KOLEK_R + 0.6, KOLEK_R, -0.01, 0.6)
    w = BEBEN_W / 2 + LUZ_BEBNA                                            # szczelina na beben lufy
    t -= cube(OS_X - BEBEN_R - 0.3, 20, -w, w, -1, OS_Z + BEBEN_R + 0.3)
    t -= side(Point(OS_X, OS_Z).buffer(OSKA_D / 2, 24), -20, w + 3.0)       # oska: przelot z prawej, slepo z lewej
    return t


def barrel():
    """Lufa do druku: plaski spod na z=0, oska w x=0."""
    w = BEBEN_W / 2
    drum = Point(0, 0).buffer(BEBEN_R, 48).intersection(box(-9, -LUFA_PLASKO, 9, 9))
    b = side(drum, -w, w)
    b += Manifold.batch_hull([along_x(barrel_profile(3.3), 2.0, 2.1), along_x(barrel_profile(LUFA_R), 7.5, 7.6)])
    b += along_x(barrel_profile(LUFA_R), 2, 24)
    b += along_x(barrel_profile(3.3), 21.5, 27.5)                          # hamulec wylotowy
    for s in (-1, 1):
        a, c = sorted((s * 2.0, s * 9))
        b -= cube(23.4, 24.8, a, c, -9, 9)
    b -= along_x(Point(0, 0).buffer(1.3, 24), 22.5, 30)
    b -= side(Point(0, 0).buffer(OSKA_D / 2 - 0.05, 24), -9, 9)
    return b.translate((0, 0, LUFA_PLASKO))


# ---------- skladanie i zapis ----------
def gun(elev):
    return barrel().translate((0, 0, -LUFA_PLASKO)).rotate((0, -elev, 0)).translate((OS_X, 0, OS_Z))


def top(rot=0.0, elev=0.0, lift=0.0):
    """Wiezyczka z lufa na miejscu."""
    return (turret() + gun(elev)).rotate((0, 0, rot)).translate((OBROT_X, 0, POKLAD + lift))


def pin_in_place(lift=0.0):
    return pin().translate((OBROT_X, 0, KOLEK_Z - LUZ_PION + lift))


def to_trimesh(m):
    g = m.to_mesh()
    return trimesh.Trimesh(g.vert_properties[:, :3], g.tri_verts, process=True)


if __name__ == "__main__":
    scene = trimesh.Scene()
    for name, m, pos in (("kadlub", hull(), (0, 0, 0)), ("wiezyczka", turret(), (-12, 33, 0)),
                         ("lufa", barrel(), (10, 28, 0)), ("kolek", pin(), (16, 40, 0))):
        parts = [p for p in m.simplify(0.005).trim_by_plane((0, 0, 1), 0.002).translate((0, 0, -0.002)).decompose() if p.volume() > 0.05]
        assert len(parts) == 1, f"{name}: {len(parts)} czesci"
        t = to_trimesh(parts[0])
        print(name, t.extents.round(1), "szczelny", t.is_watertight, "trojkaty", len(t.faces))
        t.export(OUT / f"czolg_{name}.stl")
        scene.add_geometry(t.copy().apply_translation(pos), geom_name=name)
    scene.export(OUT / "czolg_maciek.3mf")
    if len(sys.argv) > 1:                                                  # zlozony, tylko do podgladu: plik, obrot, lufa
        to_trimesh(hull() + top(float(sys.argv[2]), float(sys.argv[3]))).export(sys.argv[1])
