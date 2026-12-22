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
NAPIS_DL, NAPIS_WYS, NAPIS_GLEB = 33.0, 8.0, 0.8
OCZKO_R = 2.1           # promien otworu na kolko
LUZ = 0.3               # luz czesci ruchomych na strone
LUZ_BEBNA = 0.12        # luz lufy miedzy policzkami (mniej = ciezej chodzi)
OSKA_D = 2.0            # otwory na kawalki filamentu 1,75
# -------------------
W = 12.3                # polowa szerokosci czolgu
GAS = 5.2               # szerokosc gasienicy
Z_GAS = 9.6             # gora gasienic
POKLAD = 13.6
OBROT_X = 2.0           # srodek wiezyczki
KOLEK_R, STOPA_R = 2.6, 3.7
GNIAZDO = 5.5           # jak gleboko kolek wchodzi w wiezyczke
BLOK_Z = 11.6           # wysokosc filamentow blokujacych kolek
BLOK_X = KOLEK_R + 0.2 + 0.875
OS_X, OS_Z = 7.7, 4.4   # oska lufy wzgledem wiezyczki
BEBEN_R, BEBEN_W = 3.4, 5.8
LUFA_R, LUFA_PLASKO = 2.2, 1.75
WIEZA_H = 9.0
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
TRACK = rnd(Polygon([(-17.5, 0), (17.5, 0), (24, 6), (24, 7.2), (21, 9.6), (-21, 9.6), (-24, 7.2), (-24, 6)]), 1.1)
WHEELS = [(x, 4.75, 3.45) for x in (-14.8, -7.4, 0, 7.4, 14.8)] + [(-20.4, 6.3, 2.1), (20.4, 6.3, 2.1)]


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
        n = affinity.translate(affinity.rotate(box(-0.55, -0.65, 0.55, 0.65), a, origin=(0, 0)), p.x, p.y)
        if p.y < 6.6 and abs(a) > 3:                                      # dolne skosy: naciecia tylko z bokow, ciagly srodek
            t -= side(n, y_out - 1, y_out + 0.9) + side(n, y_in - 0.9, y_in + 1)    # trzyma ogniwa, nic nie startuje w powietrzu
        elif p.y < Z_GAS - 0.1:                                           # pod blotnikiem bez rowkow
            t -= side(n, y_out - 1, y_in + 1)
        k += step
    d = 1.6                                                                # wneka na kola, sufit 45 stopni
    well = TRACK.buffer(-1.5)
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


def oczko():
    """Ucho na kolko na srodku tylnej plyty; spod skosny, zeby drukowalo sie bez podpor."""
    x, z, ro, a = -24.6, 11.4, OCZKO_R + 1.9, np.radians(35)
    px, pz = x - ro * np.sin(a), z - ro * np.cos(a)                        # styczna pod 35 stopni
    g = Point(x, z).buffer(ro, 48)
    g = g.union(Polygon([(px, pz), (-20.6, pz - (-20.6 - px) * np.tan(a)), (-19, 6), (-19, 12.5), (x, z + ro)]))
    return side(g.difference(Point(x, z).buffer(OCZKO_R, 48)), -2, 2)


def hull():
    right = track()
    h = right + right.mirror((0, 1, 0))
    yi = W - GAS + 0.2
    h += side(Polygon([(-17.5, 0), (17.5, 0), (23.6, 7), (22.2, Z_GAS + 1), (-22.2, Z_GAS + 1), (-22.8, 6.2)]), -yi, yi)
    # blotniki
    for y in (-1, 1):
        a, b = sorted((y * (W + 0.2), y * (yi - 1)))
        h += loft(rnd(box(-21, a, 21, b), 0.6), Z_GAS - 0.4, rnd(box(-22.2, a, 22.2, b), 0.6), Z_GAS + 0.8)
    # pochyly pancerz
    lo, hi = box(-22, -11.2, 22, 11.2), box(-19, -8.8, 14.5, 8.8)
    h += loft(lo, Z_GAS + 0.7, hi, POKLAD)

    # beczki paliwa na bokach z tylu
    for y in (-1, 1):
        drum = cyl(1.3, 1.75, 0, 0.45, n=48) + cyl(1.75, 1.75, 0.45, 8, n=48) + cyl(1.75, 1.3, 8, 8.45, n=48)
        for k in (2.5, 5.3):
            drum -= cyl(3, 3, k, k + 0.6, n=48) - cyl(1.4, 1.4, k - 1, k + 2, n=48)
        h += drum.rotate((0, 90, 0)).translate((-17.5, y * 10.6, Z_GAS + 2.2))

    # krata silnika
    for x in np.arange(-17.6, -11.5, 1.8):
        h -= cube(x, x + 0.9, -5.5, 5.5, POKLAD - 0.8, POKLAD + 1)
    # przednia plyta: wlaz kierowcy, km, reflektory
    dx, dz = 22 - 14.5, POKLAD - Z_GAS - 0.7
    ang = np.degrees(np.arctan2(dz, dx))

    def glacis(m, t, y):
        return m.rotate((0, ang, 0)).translate((14.5 + dx * t, y, POKLAD - dz * t))
    h += glacis(loft(rnd(box(-2.2, -2.5, 2.2, 2.5), 0.4), -0.6, rnd(box(-1.8, -2.1, 1.8, 2.1), 0.4), 0.8), 0.47, 3.4)
    h -= glacis(cube(-1.1, -0.3, -1.5, 1.5, 0.25, 3), 0.47, 3.4)
    h += glacis(cyl(1.8, 1.3, -0.6, 1.0), 0.5, -3.6) + glacis(cyl(0.8, 0.8, 0, 1.9, n=24), 0.5, -3.6)
    for y in (-8.0, 8.0):
        h += glacis(cyl(1.35, 1.2, -0.6, 1.1), 0.6, y)
    # tyl: oczko na kolko, po bokach rury wydechowe
    h += oczko()
    for y in (-5.4, 5.4):
        h += (cyl(1.35, 1.2, -1.5, 1.1) - cyl(0.65, 0.7, 0.2, 2)).rotate((0, -50, 0)).translate((-20.4, y, Z_GAS + 2.3))

    # napis na spodzie, lustrzany: czyta sie po odwroceniu czolgu
    t = napis()
    for q in list(t.geoms):                                                # mostek w "A", zeby srodek nie byl luzna wysepka
        for i in q.interiors:
            c = Polygon(i).centroid
            t = t.difference(box(c.x - 0.45, q.bounds[1] - 1, c.x + 0.45, c.y))
    h -= prism(affinity.scale(t, -1, 1, origin=(0, 0)), -1, NAPIS_GLEB)

    # studnia na kolek (od gory, spod zostaje pelny) i dwa przeloty na filament, ktory go blokuje
    h -= cyl(STOPA_R + LUZ, STOPA_R + LUZ, KOLEK_Z - 0.4, POKLAD + 1, OBROT_X)
    for x in (-BLOK_X, BLOK_X):
        h -= side(Point(OBROT_X + x, BLOK_Z).buffer(OSKA_D / 2, 24), -20, 7)
    return h


# ---------- kolek trzymajacy wiezyczke ----------
KOLEK_L = 14.0
KOLEK_Z = POKLAD + GNIAZDO - KOLEK_L                                       # dol kolka po zlozeniu
STOPA_H = BLOK_Z - 0.875 - 0.22 - KOLEK_Z                                  # 0,22 mm luzu w pionie


def d_profile(r, flat):
    return Point(0, 0).buffer(r, 48).intersection(box(-9, -9, flat, 9))


def pin():
    """Szeroka stopa na stole; gora scieta w D, zeby po sklejeniu krecila sie z wiezyczka."""
    p = cyl(STOPA_R - 0.25, STOPA_R, 0, 0.3) + cyl(STOPA_R, STOPA_R, 0.3, STOPA_H)
    zd = KOLEK_L - GNIAZDO
    p += cyl(KOLEK_R, KOLEK_R, 1, zd) + prism(d_profile(KOLEK_R, 1.9), zd - 0.1, KOLEK_L - 0.4)
    return p + prism(d_profile(KOLEK_R - 0.3, 1.6), KOLEK_L - 0.5, KOLEK_L)


# ---------- wiezyczka ----------
def barrel_profile(r):
    """Kolo ze scietym spodem: lufa lezy plasko na stole."""
    return Point(0, 0).buffer(r, 32).intersection(box(-20, -LUFA_PLASKO, 20, 20))


def along_x(g, x0, x1):
    """Profil (y, z) wyciagniety wzdluz x."""
    m = Manifold.extrude(cross(g), x1 - x0)
    return m.rotate((90, 0, 0)).rotate((0, 0, 90)).translate((x0, 0, 0))


def turret():
    def half(p):
        return Polygon(p + [(x, -y) for x, y in reversed(p)])
    h = WIEZA_H
    base = rnd(half([(11.6, 5.2), (5, 8.8), (-5, 8.8), (-11.8, 5.6)]), 2.2)
    top = rnd(half([(9.4, 4.2), (3.8, 6.7), (-4.2, 6.7), (-9.9, 4.3)]), 1.7)
    t = loft(base.buffer(-0.4), 0, base, 0.4) + loft(base, 0.4, base, 1.8) + loft(base, 1.8, top, h)
    # wiezyczka dowodcy, wlaz ladowniczego, wentylatory
    t += cyl(3.0, 2.8, h - 0.5, h + 1.7, -3.6, 2.9) - cyl(2.0, 2.0, h + 1.2, h + 3, -3.6, 2.9) + cyl(1.45, 1.3, h + 1, h + 2, -3.6, 2.9, 48)
    t += cyl(2.2, 2.0, h - 0.5, h + 0.8, -3.6, -3.5)
    for y in (-3.6, 3.6):
        t += cyl(1.1, 0.8, h - 0.5, h + 0.8, 3.0, y, 48)

    t -= prism(d_profile(KOLEK_R + 0.12, 2.02), -1, GNIAZDO)               # gniazdo kolka
    t -= cyl(KOLEK_R + 0.5, KOLEK_R, -0.01, 0.5)
    w = BEBEN_W / 2 + LUZ_BEBNA                                            # szczelina na beben lufy
    t -= cube(OS_X - BEBEN_R - 0.3, 20, -w, w, -1, OS_Z + BEBEN_R + 0.3)
    t -= side(Point(OS_X, OS_Z).buffer(OSKA_D / 2, 24), -20, w + 2.2)       # oska: przelot z prawej, slepo z lewej
    return t


def barrel():
    """Lufa do druku: plaski spod na z=0, oska w x=0."""
    w = BEBEN_W / 2
    drum = Point(0, 0).buffer(BEBEN_R, 48).intersection(box(-9, -LUFA_PLASKO, 9, 9))
    b = side(drum, -w, w)
    b += Manifold.batch_hull([along_x(barrel_profile(2.8), 2.0, 2.1), along_x(barrel_profile(LUFA_R), 7, 7.1)])
    b += along_x(barrel_profile(LUFA_R), 2, 21)
    b += along_x(barrel_profile(2.75), 19.5, 24.5)                         # hamulec wylotowy
    for s in (-1, 1):
        a, c = sorted((s * 1.7, s * 9))
        b -= cube(21.2, 22.4, a, c, -9, 9)
    b -= along_x(Point(0, 0).buffer(1.1, 24), 20.5, 30)
    b -= side(Point(0, 0).buffer(OSKA_D / 2 - 0.05, 24), -9, 9)
    return b.translate((0, 0, LUFA_PLASKO))


# ---------- skladanie i zapis ----------
def gun(elev):
    return barrel().translate((0, 0, -LUFA_PLASKO)).rotate((0, -elev, 0)).translate((OS_X, 0, OS_Z))


def top(rot=0.0, elev=0.0, lift=0.0):
    """Wiezyczka z lufa na miejscu."""
    return (turret() + gun(elev)).rotate((0, 0, rot)).translate((OBROT_X, 0, POKLAD + lift))


def pin_in_place(lift=0.0):
    return pin().translate((OBROT_X, 0, KOLEK_Z + lift))


def to_trimesh(m):
    g = m.to_mesh()
    return trimesh.Trimesh(g.vert_properties[:, :3], g.tri_verts, process=True)


if __name__ == "__main__":
    scene = trimesh.Scene()
    for name, m, pos in (("kadlub", hull(), (0, 0, 0)), ("wiezyczka", turret(), (-14, 36, 0)),
                         ("lufa", barrel(), (14, 28, 0)), ("kolek", pin(), (24, 48, 0))):
        parts = [p for p in m.simplify(0.005).trim_by_plane((0, 0, 1), 0.002).translate((0, 0, -0.002)).decompose() if p.volume() > 0.05]
        assert len(parts) == 1, f"{name}: {len(parts)} czesci"
        t = to_trimesh(parts[0])
        print(name, t.extents.round(1), "szczelny", t.is_watertight, "trojkaty", len(t.faces))
        t.export(OUT / f"czolg_{name}.stl")
        scene.add_geometry(t.copy().apply_translation(pos), geom_name=name)
    scene.export(OUT / "czolg_maciek.3mf")
    if len(sys.argv) > 1:                                                  # zlozony, tylko do podgladu: plik, obrot, lufa
        to_trimesh(hull() + top(float(sys.argv[2]), float(sys.argv[3]))).export(sys.argv[1])
