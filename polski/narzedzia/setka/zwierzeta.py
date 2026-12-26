"""Zwierzaki: 976-1000."""
from functools import lru_cache
from .podpieranie import podparte
from .domowe import *  # noqa: F403
from .fidgety import F
from .koty import chlebek
from .mechanizmy import oska

ZM = {**TYL, "wall_loops": "4"}
LEKKI = {**TYL, "wall_loops": "3", "sparse_infill_density": "10%"}
RAZ = (" Wychodzi z drukarki w całości, pierwszy raz ruszaj delikatnie.", " It prints in one piece; move it gently the first time.")
MALE = (" Małe części, nie dla dzieci do 3 lat.", " Small parts, not for children under 3.")
N = lambda t, h, w, x=0.0, y=0.0, k=0.0: przes(zmiesc(t, h, w), x, y, k)
kula = lambda x, y, z, a, b=None, c=None, n=48: Manifold.sphere(1, n).scale((a, b or a, c or b or a)).translate((x, y, z))


def kap(p, q, r, r2=None, n=24):
    """Kapsula: dwie kule w otoczce."""
    return Manifold.batch_hull([kula(*p, r, n=n), kula(*q, r2 or r, n=n)])


def oczka(x, y, z, r=1.7, gl=.6):
    """Wypukle oczy z wglebieniem dookola: dodaj pierwsze, odejmij drugie."""
    return suma(kula(x, s * y, z, r, n=20) for s in (-1, 1))


def nogi(L, r=4.0, d=16.0, k=.25):
    """Lapy do plaskich zwierzakow: (x, kat w przod)."""
    return [LineString([(x, s * 5), (x + d * .4 * f, s * (5 + d * .6)), (x + d * f, s * (5 + d))]).buffer(r, 12) for x, f in L for s in (-1, 1)]


def palce(L, r=4.0, d=16.0, pr=1.6, dl=5.0):
    """Palce na koncach lap."""
    out = []
    for x, f in L:
        for s in (-1, 1):
            c = np.array([x + d * f, s * (5 + d)])
            for k in (-40, 0, 40):
                a = np.radians(k + (20 if f > 0 else -20)) + (np.pi / 2 if s > 0 else -np.pi / 2) * .75
                out.append(LineString([tuple(c), tuple(c + (r + dl - 2) * np.array([np.cos(a), np.sin(a)]))]).buffer(pr, 8))
    return out


def grzbiet(j, x0, x1, t, krok=7.0, f=None):
    """Luski na grzbiecie, omijaja stawy."""
    d, ost = [], -999
    for x in np.arange(x0, x1, .5):
        if F.wolne(x, j, 3.6) and x - ost >= krok:
            ost = x
            d.append((x, f(x)))
    return d


# ---------- ruchome ----------
@dom(976, "Aksolotl 20 cm: ogon na stawach, sześć pierzastych skrzeli i uśmiech." + RAZ[0], "A 20 cm axolotl with a jointed tail, six feathery gills and a smile." + RAZ[1], kam=(-60, 44), tyl=False)
def aksolotl():
    t = 10.0
    g = F.sylwetka([(-108, 1.6), (-96, 4.4), (-70, 7), (-46, 8.4), (-24, 12.5), (0, 13.5), (20, 11.5), (30, 12), (42, 18.5), (56, 18), (68, 13), (75, 5)])
    skr = []
    for s in (-1, 1):
        for k, (x, y, a, d) in enumerate(((38, 15, 118, 24), (47, 17, 92, 25), (56, 15, 66, 22))):
            q = np.radians(a)
            v = np.array([np.cos(q), s * np.sin(q)])
            p = np.array([x, s * y])
            skr.append(LineString([tuple(p), tuple(p + v * d)]).buffer(2.4, 8))
            for u in np.linspace(.45, 1, 4):
                w = np.array([-v[1], v[0]])
                for z in (-1, 1):
                    skr.append(LineString([tuple(p + v * d * u), tuple(p + v * (d * u + 3) + w * z * 4.4)]).buffer(1.1, 6))
    L = [(-20, -.3), (18, .5)]
    j = [(-92, .7), (-78, .85), (-62, .95), (-45, 1.05), (-6, 1.25), (28, 1.15)]
    pl = lambda x: Manifold.batch_hull([prism(box(x - 3.2, -.8, x + 3.2, .8), t - .3, t), prism(box(x - 2.4, -.5, x + 2.4, .5), t + 4.4, t + 4.6)])
    d = grzbiet(j, -100, 24, t, 9.4, pl)
    us = prism(LineString([(66 - .06 * y * y + 4, y) for y in np.linspace(-9, 9, 20)]).buffer(.6), t - .5, t + 1.0)
    gl = kula(56, 0, t - 2, 17, 16, 7.4).trim_by_plane((0, 0, 1), t - .4)
    gl = gl - (prism(LineString([(67.4 - .05 * y * y, y) for y in np.linspace(-8, 8, 20)]).buffer(.6), 0, 40) - kula(56, 0, t - 2, 16.2, 15.2, 6.6)) + suma(kula(62, s * 9.4, t + 2.6, 1.7, n=20) for s in (-1, 1))
    m, n = F.ruchomy(unary_union([g, *skr, *nogi(L, 3.8, 13), *palce(L, 3.8, 13, 1.4, 4)]), j, t, d + [(56, gl)])
    return [("aksolotl|axolotl", podparte(m), n)]


@dom(977, "Jamnik 22 cm na ośmiu stawach, wygina się w literę U." + RAZ[0], "A 22 cm dachshund with eight joints that bends into a U." + RAZ[1], kam=(-60, 44), tyl=False)
def jamnik():
    t = 11.0
    g = F.sylwetka([(-112, 2), (-100, 3.4), (-84, 4.2), (-70, 7), (-60, 11.5), (-40, 12), (20, 12), (34, 12.5), (46, 11), (56, 10), (62, 12.5), (74, 13), (84, 8.5), (98, 7), (106, 4)])
    us = [gladko(Polygon([(64, s * 9), (74, s * 11), (72, s * 24), (62, s * 28), (57, s * 20)]), 2) for s in (-1, 1)]
    L = [(-58, -.25), (32, .35)]
    j = [(-96, .75), (-78, .85), (-44, 1.2), (-27, 1.25), (-10, 1.25), (8, 1.25), (50, 1.15)]
    gl = Manifold.batch_hull([kula(70, 0, t - 2, 12, 12, 8), kula(97, 0, t - 3, 6.4, 6, 5.4)]).trim_by_plane((0, 0, 1), t - .4) + kula(103, 0, t + .6, 2.6, 3, 2.2, n=20) + suma(kula(78, s * 7.6, t + 3.8, 1.8, n=20) for s in (-1, 1))
    ucho = suma(prism(gladko(q.buffer(-1.6), 1), t - .3, t + 1.2) for q in us)
    ob = prism(unary_union([LineString([(41, y), (41.4, 0)]).buffer(1) for y in (-9, 9)]), t - .3, t + 1.0) + walec(3.2, t - .3, t + 1.4, 41, 0, n=32)
    d = [(70, gl), (66, ucho), (40.5, ob)] + grzbiet(j, -66, 30, t, 99, lambda x: walec(.1, t - 1, t - .9, x, 0, n=6))
    m, n = F.ruchomy(unary_union([g, *us, *nogi(L, 4.6, 11), *palce(L, 4.6, 11, 1.7, 3)]), j, t, d)
    return [("jamnik|dachshund", m, n)]


@dom(978, "Jaszczurka 23 cm z grzebieniem łusek i przyssawkami na palcach." + RAZ[0], "A 23 cm lizard with a crest of scales and pads on its toes." + RAZ[1], kam=(-60, 44), tyl=False)
def jaszczurka():
    t = 9.0
    g = F.sylwetka([(-122, 1), (-104, 2.8), (-80, 4.4), (-54, 6.4), (-34, 9.5), (-6, 13), (20, 11.5), (36, 8.4), (46, 8), (56, 12.4), (70, 12), (84, 7), (90, 3.4)])
    L = [(-24, -.7), (28, .7)]
    j = [(-108, .62), (-95, .7), (-81, .78), (-66, .86), (-50, .95), (-34, 1.05), (4, 1.25), (43, 1.05)]
    pd = [Point(x + 16 * f + (5.6) * np.cos(a), s * (5 + 16) + 5.6 * np.sin(a)).buffer(2.0, 10) for x, f in L for s in (-1, 1) for k in (-40, 0, 40) for a in (np.radians(k + (20 if f > 0 else -20)) + (np.pi / 2 if s > 0 else -np.pi / 2) * .75,)]
    lu = lambda x: Manifold.batch_hull([prism(box(x - 2, -1.1, x + 2, 1.1), t - .3, t), prism(box(x - 2.4, -.3, x - 1.6, .3), t + 3.4 + 2 * np.exp(-((x - 5) / 40) ** 2), t + 3.6 + 2 * np.exp(-((x - 5) / 40) ** 2))])
    gl = Manifold.batch_hull([kula(62, 0, t - 2, 12, 12, 6.6), kula(84, 0, t - 3, 5, 4.6, 4)]).trim_by_plane((0, 0, 1), t - .4) + suma(kula(66, s * 9, t + 2.4, 3.2, n=24) + kula(67.4, s * 9.8, t + 4.0, 1.5, n=16) for s in (-1, 1)) - suma(kula(86.6, s * 1.8, t + .6, .7, n=10) for s in (-1, 1))
    m, n = F.ruchomy(unary_union([g, *nogi(L, 3.4, 16), *palce(L, 3.4, 16, 1.3, 5), *pd]), j, t, grzbiet(j, -112, 52, t, 6.2, lu) + [(66, gl)])
    return [("jaszczurka|lizard", podparte(m), n)]


def _przegub_na(m, a, x, y, kat, s, t):
    """Dokleja ruchoma czesc a (z bolcem w zerze, w strone +x) do m w punkcie (x, y): gniazdo w m."""
    j = F.staw(s, t)
    o = lambda q: q.rotate((0, 0, kat)).translate((x, y, 0))
    wol = prism(j["otulina"], -1, t + 9)
    c = max((a - wol).decompose(), key=lambda q: q.volume()) + j["bolec"]
    return (m + o(j["gniazdo"])) - o(j["dziura"]), o(c)


@dom(979, "Krab 15 cm: ramiona i szczypce na ośmiu stawach, szczypce się zamykają." + RAZ[0], "A 15 cm crab with eight joints in the arms and claws; the claws close." + RAZ[1], kam=(-72, 42), tyl=False)
def krab():
    t = 10.0
    ci = gladko(affinity.scale(P(0, 0, 1, 96), 34, 24).difference(Polygon([(-5, 22), (5, 22), (0, 30)])), 1)
    od = [LineString([(s * 26, y), (s * 44, y - 8), (s * 50, y - 20)]).buffer(2.4, 8) for s in (-1, 1) for y in (4, -5, -13)]
    m = fazowany(gladko(unary_union([ci, *od]), 1), 0, t, 1)
    m += kula(0, -1, t - 3, 29, 20, 8).trim_by_plane((0, 0, 1), t - .4) + suma(walec(2.2, t - 1, t + 7, s * 8, 18, n=24) + kula(s * 8, 18, t + 8, 3.4, n=24) for s in (-1, 1))
    m -= prism(LineString([(x, 9.4 - .02 * (81 - x * x) - 0) for x in np.linspace(-9, 9, 20)]).buffer(.6), t + 1.4, 40) - Manifold()
    m += suma(kula(x, y, t + 3.6 - .004 * (x * x + y * y), 1.6, n=16) for x, y in ((-14, -4), (-6, -10), (6, -10), (14, -4), (0, -3)))
    ile = 1
    ruch = Manifold()
    for s in (-1, 1):
        f = lambda q: q if s > 0 else q.mirror((1, 0, 0))
        g1 = prism(gladko(LineString([(0, 0), (12, 4), (24, 4)]).buffer(5.4), 1), 0, t)
        sz = fazowany(gladko(unary_union([P(10, 0, 9), Polygon([(6, 8), (16, 12), (36, 8), (38, 5), (26, 3), (18, -1)])]).difference(unary_union([Polygon([(24 + 4 * i, 1.4), (27 + 4 * i, 1.4), (25.5 + 4 * i, 5.4)]) for i in range(3)])), .5), 0, t, 1)
        pa = fazowany(gladko(unary_union([LineString([(0, 0), (14, -3), (24, 1)]).buffer(3.4)]), .6), 0, t, 1)
        # najpierw palec do szczypiec, potem szczypce do ramienia, ramie do ciala
        A, B = _przegub_na(sz, pa, 14, -4.5, -8, .9, t)
        C, D = _przegub_na(g1, A, 25, 4, 48, .95, t)
        B = B.rotate((0, 0, 48)).translate((25, 4, 0))
        base = m if s > 0 else m.mirror((1, 0, 0))
        base, E_ = _przegub_na(base, C, 27, 15, 24, 1.05, t)
        q = lambda w: w.rotate((0, 0, 24)).translate((27, 15, 0))
        m = base if s > 0 else base.mirror((1, 0, 0))
        ruch += f(E_ + q(D) + q(B))
        ile += 3
    return [("krab|crab", m + ruch, ile)]


@dom(980, "Gąsienica 18 cm z ośmiu kulek, z czułkami i nóżkami." + RAZ[0], "An 18 cm caterpillar made of eight balls, with feelers and little legs." + RAZ[1], kam=(-62, 40), tyl=False)
def gasienica():
    t = 9.0
    X = np.arange(-77, 78, 22.0)
    g = unary_union([affinity.scale(P(x, 0, 1), 11.4, 12.5) for x in X[:-1]] + [P(X[-1] + 3, 0, 15), box(-77, -5, 77, 5)] + [LineString([(x + dx, s * 9), (x + dx + 1, s * 15)]).buffer(2, 8) for x in X[:-1] for dx in (-4, 4) for s in (-1, 1)])
    j = [(x + 9.6, 1.0) for x in X[:-1]]
    d = [(x, kula(x - .8, 0, t - 2, 6.2, 11, 8.4).trim_by_plane((0, 0, 1), t - .4) ^ prism(box(x - 5.6, -20, x + 4.4, 20), 0, 60)) for x in X[:-1]] + [(X[-1], kula(X[-1] + 6, 0, t - 2, 11.4, 14, 11).trim_by_plane((0, 0, 1), t - .4))]
    xg = X[-1] + 5
    gl = suma(kula(xg + 9.6, s * 5.6, t + 4.4, 2.0, n=20) + kap((xg + 1, s * 6, t + 6), (xg - 1, s * 10, t + 19), 1.5, 1.3, 12) + kula(xg - 1, s * 10, t + 20, 2.4, n=16) for s in (-1, 1))
    m, n = F.ruchomy(g, j, t, d + [(X[-1], gl)])
    return [("gasienica|caterpillar", m, n)]


@dom(981, "Pancernik 16 cm z ośmiu płyt na zawiasach. Rozprostowany stoi na nogach, a zwinięty robi się kulą." + RAZ[0], "A 16 cm armadillo of eight hinged plates. Flat it stands on its feet, curled it becomes a ball." + RAZ[1], kam=(-58, 28), tyl=False, zmiany=ZM)
def pancernik():
    n, p = 8, 15.0
    rz, c = 4.0, .4
    out = Manifold()
    H = [13, 21, 26, 28.5, 28.5, 26, 21, 14]
    for i in range(n):
        x0, x1 = p * i, p * (i + 1)
        h0, h1 = H[i], (H[i + 1] if i < n - 1 else 6)
        w0, w1 = 11 + h0 * .62, 11 + h1 * .62
        pr = lambda w, h: gladko(Polygon([(-w, 0), (w, 0), (w, h * .42), (w * .72, h * .82), (w * .3, h), (-w * .3, h), (-w * .72, h * .82), (-w, h * .42)]), 1.4)
        xa, xb = x0 + (.35 if i else 0), x1 - .35
        m = Manifold.batch_hull([bok(pr(w0, h0), xa, xa + .1), bok(pr(w1 * .98, h1 * .98), xb - .1, xb)])
        m += Manifold.batch_hull([bok(pr(w0 + .9, h0 + .9), xb - 5.6, xb - 5.5), bok(pr(w0 * .5 + w1 * .5 + .9, (h0 + h1) / 2 + .9), xb - 1.6, xb - 1.5)]) ^ klocek(xa, xb, -60, 60, 0, 60)
        # zawias: walek z tylu, gniazdo z przodu, os y na wysokosci rz
        if i < n - 1:
            m -= przod(P(x1, rz, rz + c + .1, 32).union(box(x1, -1, x1 + 20, rz)).union(Polygon([(x1 - 3.2, rz + 3.2), (x1 + 1, rz + 7.4), (x1 + 1, rz)])), -6.4 - c, 6.4 + c)
            m += suma(przod(P(x1, rz, rz, 32).union(box(x1 - 6, 0, x1, 2 * rz)).intersection(box(x1 - 9, .0, x1 + 9, 20)), min(s * (6.4 + c), s * 11), max(s * (6.4 + c), s * 11)) for s in (-1, 1))
            m += suma(walec(2.7, 0, 2.7, r2=.05, n=32).rotate((90 * s, 0, 0)).translate((x1, s * (6.4 + c + .05), rz)) for s in (-1, 1))
        if i:
            m -= przod(P(x0, rz, rz + c + .1, 32).union(box(x0 - 20, -1, x0, rz)), -11 - c, 11 + c)
            m += przod(P(x0, rz, rz, 32).union(box(x0, 0, x0 + 6, 2 * rz)).union(box(x0 + .35, rz, x0 + 6, 2 * rz + 1)), -6.4, 6.4) - suma(walec(2.7 + 1.42 * c, 0, 2.7 + 1.42 * c, r2=.05, n=32).rotate((90 * s, 0, 0)).translate((x0, s * (6.4 + c + .05), rz)) for s in (-1, 1))
        if i == n - 1:
            m += Manifold.batch_hull([bok(pr(11, 9), x1 - 2, x1 - 1), bok(pr(3, 5), x1 + 19, x1 + 20)]) + suma(kula(x1 + 6, s * 5.0, 6.6, 1.7, n=16) + Manifold.batch_hull([kula(x1 - 11, s * 8, 12.4, 2.4, n=16), kula(x1 - 13, s * 11.4, 19, 2.0, n=16)]) for s in (-1, 1))
        if i == 0:
            m += Manifold.batch_hull([bok(pr(8, 8), 0, 1), bok(pr(1.6, 2.4), -26, -25)])
        out += glowna(m)
    return [("pancernik|armadillo", out, n)], out


@dom(982, "Stonoga 23 cm: dwadzieścia ruchomych segmentów i czterdzieści nóg." + RAZ[0], "A 23 cm centipede with twenty moving segments and forty legs." + RAZ[1], kam=(-62, 42), tyl=False)
def stonoga():
    t = 7.0
    n, p = 20, 11.2
    X = np.array([-p * (n - 1) / 2 + p * i for i in range(n)])
    g = unary_union([affinity.scale(P(x, 0, 1), 6.6, 7.4 - 1.6 * abs(i - 9.5) / 9.5) for i, x in enumerate(X)] + [box(X[0], -3, X[-1], 3), P(X[-1] + 3, 0, 8)] + [LineString([(x - 1.6, s * 4), (x - 2.6, s * 12), (x - 5.4, s * 16)]).buffer(1.2, 6) for x in X for s in (-1, 1)] + [LineString([(X[-1] + 8, s * 4), (X[-1] + 14, s * 9), (X[-1] + 13, s * 13)]).buffer(1.2, 6) for s in (-1, 1)] + [LineString([(X[0] - 3, s * 2), (X[0] - 13, s * 6)]).buffer(1.2, 6) for s in (-1, 1)])
    j = [(x + 4.6, .62) for x in X[:-1]]
    d = [(x, kula(x - .1, 0, t - 2, 1.5, 5.6 - 1.4 * abs(i - 9.5) / 9.5, 4.4, n=24).trim_by_plane((0, 0, 1), t - .4)) for i, x in enumerate(X)]
    d += [(X[-1] + 1, suma(kula(X[-1] + 7, s * 3.4, t + .8, 1.4, n=16) for s in (-1, 1)))]
    m, k = F.ruchomy(g, j, t, d)
    return [("stonoga|centipede", m, k)]


@dom(983, "Lis 21 cm z puszystym ogonem na czterech stawach." + RAZ[0], "A 21 cm fox with a fluffy tail on four joints." + RAZ[1], kam=(-60, 44), tyl=False)
def lis():
    t = 10.0
    og = [(-112, 1.4), (-104, 6), (-92, 10.4), (-76, 13), (-60, 11.4), (-46, 6), (-38, 5.4), (-28, 11), (-8, 12.5), (14, 11), (24, 8.6), (30, 9), (38, 17), (48, 18), (60, 12), (76, 4.4), (80, 2.6)]
    g = F.sylwetka(og)
    us = [Polygon([(34, s * 12), (47, s * 16), (33, s * 31)]).buffer(1.0, 8) for s in (-1, 1)]
    L = [(-22, -.3), (14, .5)]
    j = [(-96, 1.0), (-80, 1.15), (-63, 1.1), (-46, .95), (-6, 1.2), (28, 1.05)]
    fu = lambda x: suma(prism(LineString([(x - 2.2, s * (3 + 3 * k)), (x + 1.4, s * (4.4 + 3 * k)), (x - 1.2, s * (6 + 3 * k))]).buffer(.6), t - .4, t + .9) for s in (-1, 1) for k in (0, 1))
    d = [(x, fu(x)) for x in (-104, -88, -71, -54) if F.wolne(x, j, 1)] + grzbiet(j, -34, 20, t, 8, lambda x: prism(LineString([(x, -5), (x + 2.4, 0), (x, 5)]).buffer(.8), t - .4, t + .9))
    gl = Manifold.batch_hull([kula(48, 0, t - 2, 14, 16, 8), kula(77, 0, t - 2.4, 3.4, 3.2, 3.4)]).trim_by_plane((0, 0, 1), t - .4) + kula(79.4, 0, t + .8, 2.2, n=20)
    gl += suma(prism(gladko(q.buffer(-2.2), .6), t - .3, t + 1.0) for q in us)
    gl -= suma(prism(LineString([(54 + 1.6 * q * q, s * (6 + 2.6 * q)) for q in np.linspace(-1, 1, 10)]).buffer(.6), t - 0, 60) - Manifold.batch_hull([kula(48, 0, t - 2, 13.2, 15.2, 7.2), kula(77, 0, t - 2.4, 2.6, 2.4, 2.6)]) for s in (-1, 1))
    m, n = F.ruchomy(unary_union([g, *us, *nogi(L, 4.2, 14), *palce(L, 4.2, 14, 1.5, 2.6)]), j, t, d + [(48, gl)])
    return [("lis|fox", m, n)]


@dom(984, "Płaszczka o rozpiętości 22 cm: skrzydła zginają się na ośmiu stawach, ogon na czterech." + RAZ[0], "A 22 cm wide ray whose wings bend on eight joints." + RAZ[1], kam=(-80, 44), tyl=False)
def plaszczka():
    t = 7.0
    # wzdluz x jest rozpietosc skrzydel; glowa w -y, ogon w +y
    x = np.linspace(-108, 108, 121)
    a = np.abs(x) / 108
    prz = -40 * (1 - a ** 1.5) ** 1.0 - 2 + 10 * a ** 2
    tyl_ = 30 * (1 - a) ** 1.4 + 16 * a ** 2 * 0 + 4 * (1 - a) + 11 * a ** 2
    g = Polygon(np.r_[np.c_[x, prz], np.c_[x, tyl_][::-1]]).buffer(0).buffer(1.5)
    og = Polygon([(-4, 24), (4, 24), (2.4, 84), (0, 104), (-2.4, 84)]).buffer(.8)
    pl = [Polygon([(s * 4, -40), (s * 11, -41), (s * 10, -55), (s * 6, -56)]).buffer(1, 8) for s in (-1, 1)]
    j = [(-86, .8), (-66, .95), (-46, 1.05), (-25, 1.15), (25, 1.15), (46, 1.05), (66, .95), (86, .8)]
    L = [s_ for s_ in j]
    d = [(0, kula(0, -8, t - 2, 15, 28, 8).trim_by_plane((0, 0, 1), t - .4) + suma(kula(s * 12, -24, t + 1.4, 2.2, n=20) for s in (-1, 1)))]
    lin = lambda xx: suma(prism(LineString([(xx - .4 * np.sign(xx) * q, -18 + 9 * q) for q in range(4)]).buffer(.6), t - .4, t + .7) for _ in (0,))
    d += [(q, lin(q) ^ prism(g.buffer(-3), 0, 60)) for q in (-96, -76, -56, 56, 76, 96)]
    m, n = F.ruchomy(unary_union([g, og, *pl]), j, t, d)
    return [("plaszczka|ray", m, n)]


@dom(985, "Kościotrup 20 cm z jedenastu części na klik. Ręce, łokcie, kolana i głowa się kręcą, dziurka na nitkę u góry.", "A 20 cm skeleton of eleven parts that click together. Arms, elbows, knees and head all turn, with a hole for a string.", kam=(-86, 30), tyl=False, zmiany=ZM)
def szkielet():
    kosc = lambda L, r=2.4, e=4.6: gladko(unary_union([box(-r, -L, r, 0), P(-e * .45, 1, e * .72), P(e * .45, 1, e * .72), P(-e * .45, -L - 1, e * .72), P(e * .45, -L - 1, e * .72)]), .8)
    h = 3.0
    def cz(g, dz=(), pi=()):
        m = prism(g.difference(unary_union([P(x, y, 2.35) for x, y in dz])) if dz else g, 0, h)
        return m + suma(oska(h, x, y, h - .1, 2.1) for x, y in pi)
    cz_ = gladko(unary_union([affinity.scale(P(0, 14, 1, 64), 15, 14), box(-8, -4, 8, 8), P(0, -4.6, 4.6)]), 1)
    cz_ = cz_.difference(unary_union([P(-6, 13, 4), P(6, 13, 4), Polygon([(-1.8, 5), (1.8, 5), (0, 8.6)]), P(0, 24.4, 1.6)] + [box(-5.4 + 3.4 * i - .4, -1.4, -5.4 + 3.4 * i + .4, 3) for i in range(4)]))
    gl = cz(cz_, dz=[(0, -5)])
    ze = unary_union([box(-2.4, -40, 2.4, 6), P(0, 5.4, 4.8)] + [affinity.scale(P(0, -8.6 - 7 * i, 1, 48), 17 - 1.6 * i, 5).difference(affinity.scale(P(0, -8.6 - 7 * i, 1, 48), 14 - 1.6 * i, 2.6)) for i in range(4)] + [LineString([(-20, 1), (0, -3), (20, 1)]).buffer(2.2), P(-20, 1, 4.8), P(20, 1, 4.8), P(0, -42, 4.8)])
    tu = cz(gladko(ze, .5), pi=[(0, 5.4), (-20, 1), (20, 1), (0, -42)])
    mi = unary_union([P(0, 0, 4.8), affinity.scale(P(0, -7, 1, 48), 15, 9).difference(unary_union([P(-6, -8, 3), P(6, -8, 3)])), P(-11, -13, 4.8), P(11, -13, 4.8)])
    mi = prism(gladko(mi, .6).difference(P(0, 0, 2.35)), 0, h) + suma(oska(h, s * 11, -13, h - .1, 2.1) for s in (-1, 1))
    ra = cz(kosc(24), dz=[(0, 0)], pi=[(0, -24)])
    dl = gladko(unary_union([kosc(22), P(0, -26, 4)] + [LineString([(0, -26), (6.4 * np.sin(a), -26 - 9 * np.cos(a))]).buffer(1.3) for a in (-.7, -.25, .2, .65)]), .4)
    pr = cz(dl, dz=[(0, 0)])
    ud = cz(kosc(30, 2.8, 5), dz=[(0, 0)], pi=[(0, -30)])
    lyd = cz(gladko(unary_union([kosc(28, 2.6, 5), Polygon([(-5, -27), (14, -33), (14, -36), (-5, -36)])]), 1), dz=[(0, 0)])
    q = h + .15
    w = tu + gl.translate((0, 5.4 + 5, q)) + mi.translate((0, -42, q))
    for s, a, b in ((-1, -60, -120), (1, 35, 20)):
        r = ra + pr.rotate((0, 0, b)).translate((0, -24, q))
        w += r.rotate((0, 0, a)).translate((s * 20, 1, q))
        n = ud + (lyd if s > 0 else lyd.mirror((1, 0, 0))).rotate((0, 0, -8 * s)).translate((0, -30, q))
        w += n.rotate((0, 0, 9 * s)).translate((s * 11, -55, 2 * q))
    return [("czaszka|skull", gl), ("tulow|ribcage", tu), ("miednica|pelvis", mi)] + wiele("ramie|upper_arm", ra, 2) + wiele("przedramie|forearm", pr, 2) + wiele("udo|thigh", ud, 2) + [("lydka_lewa|shin_left", lyd), ("lydka_prawa|shin_right", lyd.mirror((1, 0, 0)))], w


# ---------- figurki ----------
@dom(986, "Żaba 5 cm siedzi na liściu 13 cm, a liść to miseczka na pierścionki.", "A 5 cm frog sits on a 13 cm leaf that doubles as a ring dish.", kam=(-60, 34), zmiany=LEKKI)
def zaba():
    l = gladko(P(0, 0, 62, 128).difference(Polygon([(0, 0), (90, 16), (90, -16)])), 5)
    m = prism(l, 0, 2.6) + prism(l.difference(l.buffer(-3)), 2.5, 9) + prism(unary_union([LineString([(0, 0), (56 * np.cos(a), 56 * np.sin(a))]).buffer(.9) for a in np.radians(range(36, 325, 32))]).intersection(l), 2.5, 3.6)
    x = -22.0
    f = kula(x, 0, 15, 20, 17, 13.5) + kula(x + 13, 0, 23, 13.5, 14.5, 10) + suma(kula(x + 13, s * 8.6, 33, 5.2, n=32) for s in (-1, 1))
    f += suma(kula(x - 6, s * 15, 11, 13, 7.4, 10) + kap((x - 4, s * 19, 4), (x + 12, s * 21, 4), 4, 3.4) + kap((x + 12, s * 11, 14), (x + 19, s * 14, 4.6), 4, 3.2) for s in (-1, 1))
    f += suma(kap((x + 19, s * 14, 3.4), (x + 19 + 7 * np.cos(a), s * 14 + 7 * np.sin(a), 3.0), 1.9, 1.7, 12) + kap((x + 12, s * 21, 3.4), (x + 12 + 7 * np.cos(a), s * 21 + 7 * np.sin(a), 3.0), 1.9, 1.7, 12) for s in (-1, 1) for a in (-.6, 0, .6))
    f -= suma(kula(x + 17.6, s * 9.4, 34, 2.0, n=20) for s in (-1, 1)) + (prism(LineString([(x + 8, -16), (x + 22, -10), (x + 28, 0), (x + 22, 10), (x + 8, 16)]).buffer(6), 21.2, 22.4) - kula(x + 13, 0, 23, 12.7, 13.7, 9.2) - klocek(-200, x + 8, -90, 90, 0, 90))
    f += suma(kula(x - 10 + 7 * i, s * (6 + i), 27.6 - 1.6 * abs(i - 1), 1.8, n=16) for i in range(3) for s in (-1, 1))
    return [("zaba|frog", m + f.trim_by_plane((0, 0, 1), 2))]


@dom(987, "Sowa 8 cm. Siada na krawędzi półki do 20 mm (`T`), szpony zachodzą od przodu.", "An 8 cm owl. It sits on the edge of a shelf up to 20 mm thick (`T`) with its claws over the front.", kam=(-68, 20), zmiany=LEKKI)
def sowa():
    T = 20.0
    m = Manifold.batch_hull([kula(0, 0, 30, 25, 20, 30), walec(17, 0, .1, n=64)]).trim_by_plane((0, 0, 1), 0) + kula(0, -1, 60, 23, 19, 17) + suma(Manifold.batch_hull([kula(s * 14, 0, 68, 6, n=20), kula(s * 21, 0, 82, 1.4, n=12)]) for s in (-1, 1))
    m += suma(kula(s * 9.4, -15.6, 62, 9, 4.6, 9) for s in (-1, 1)) - suma(obrot([(6.4, 0), (7.4, 0), (7.4, 9), (6.4, 9)], 48).rotate((90, 0, 0)).translate((s * 9.4, -18, 62)) for s in (-1, 1)) + suma(kula(s * 9.4, -19.4, 62, 3.4, 2, 3.4, n=24) for s in (-1, 1)) + Manifold.batch_hull([kula(0, -19, 57.6, 2.4, n=16), kula(0, -22, 53, .8, n=10), kula(0, -17, 53, 1.6, n=10)])
    m += suma(Manifold.batch_hull([kula(s * 23, 0, 40, 5, 12, 12), kula(s * 17.4, 4, 3.4, 2.4, 5, 4)]) for s in (-1, 1))
    # piorka na brzuchu
    for r in range(5):
        for i in range(-3 + (r > 3), 4 - (r > 3)):
            xx = i * 6.4 + (r % 2) * 3.2
            q = 1 - (xx / 26) ** 2 - ((44 - 6.6 * r - 30) / 31) ** 2
            if q > .12:
                y = -20 * np.sqrt(q)
                m += Manifold.batch_hull([kula(xx, y + .6, 44 - 6.6 * r, 2.4, 1.2, 1.4, n=12), kula(xx, y + 1.2, 40.6 - 6.6 * r, .8, .8, .8, n=8)])
    m = podparte(m.trim_by_plane((0, 0, 1), 0))
    # hak: plytka schodzi z przodu polki; druk na wcisk, osobno
    m -= klocek(-10.65, 10.65, -12, 10, -1, 4.2)
    h = bok(unary_union([box(-14 - 3.4, 0, 11.9, 4.0), box(-17.4, -T * .8, -14 - .2 + 0, 4.0), box(-17.4, -T * .8, -14.2, 0)]), -15, 15)
    pa = suma(kap((s * 8 + d, -16.4, 3), (s * 8 + d, -18.6, -8), 2.2, 1.6, 12) for s in (-1, 1) for d in (-4.4, 0, 4.4))
    h = prism(unary_union([box(-17.6, 0, 11.9, 4.0), box(-17.6, -T * .8, -14.2, 4.0)]), 0, 30) + suma(prism(gladko(box(-20.2, -10, -17.5, 3), 1), z, z + 3.6) for z in (4, 9.4, 14.8 - 9, 17, 22.4))
    h = prism(unary_union([box(-19.6, 0, 9.9, 4.0), box(-19.6, -T * .8, -17.2, 4.0)]), 0, 21) + suma(Manifold.batch_hull([prism(box(-19.7, -10, -19.5, 3), z, z + 5), prism(box(-22.4, -8, -19.5, 2), z + 1.8, z + 3.2)]) for z in (.4, 5.4, 10.6, 15.6))
    w = m + h.transform(np.array([[0, 0, 1, -10.5], [1, 0, 0, 0], [0, 1, 0, .1]], float))
    return [("sowa|owl", m), ("szpony|claws", h)], w.translate((0, 0, 18))


@dom(988, "Wieloryb 16 cm z otworem 30 mm na grzbiecie: wstawiasz tam sześć długopisów.", "A 16 cm whale with a 30 mm opening on its back that holds six pens.", kam=(-60, 24), zmiany=LEKKI)
def wieloryb():
    m = Manifold.batch_hull([kula(18, 0, 34, 46, 36, 34), kula(-34, 0, 30, 20, 16, 16)]) + kap((-40, 0, 32), (-66, 0, 52), 13, 6.4)
    m += suma(Manifold.batch_hull([kula(-66, 0, 54, 6, 6, 4), kula(-78, s * 24, 62, 6, 8, 2.6), kula(-66, s * 16, 58, 6, 6, 3)]) for s in (-1, 1)) + suma(Manifold.batch_hull([kula(20, s * 32, 22, 9, 4, 5), kula(4, s * 50, 7.2, 8, 6, 3)]) for s in (-1, 1))
    m = m.trim_by_plane((0, 0, 1), 6)
    m -= walec(15.4, 12, 90, 14, 0, n=64) + suma(Manifold.batch_hull([kula(47, s * 24.6, 36, 3.0, n=24), kula(47, s * 24.6, 40, .4, n=8)]) for s in (-1, 1))
    m += obrot([(15.3, 59.6), (19, 64), (20, 66), (17.4, 69.4), (15.3, 69)], 64).translate((14, 0, 0))
    # bruzdy na brzuchu i usmiech
    sk = Manifold.batch_hull([kula(18, 0, 34, 44.9, 34.9, 32.9), kula(-34, 0, 30, 18.9, 14.9, 14.9)])
    ro = suma(klocek(-10, 90, y - .7, y + .7, 0, 21) for y in np.arange(-28, 29, 7)) + (Manifold.batch_hull([klocek(24, 90, -60, 60, 24, 25.4), klocek(10, 11, -60, 60, 27, 28.4)]))
    m -= ro - sk
    m -= walec(15.4, 12, 90, 14, 0, n=64)
    return [("wieloryb|whale", podparte(glowna(m)).translate((0, 0, -6)))]


@dom(989, "Słoń 10 cm: telefon do 12 mm z etui opiera się o czoło, a trąba podtrzymuje go od dołu.", "A 10 cm elephant: a phone up to 12 mm thick leans on its forehead while the trunk holds the bottom.", kam=(-50, 24), zmiany=LEKKI)
def slon():
    m = kula(-34, 0, 40, 36, 27, 28) + kula(4, 0, 54, 24, 23, 25)
    m += suma(Manifold.batch_hull([walec(10.4, 0, 1, x, s * 15, n=40), walec(11.6, 34, 35, x, s * 15, n=40)]) for x in (-54, -16) for s in (-1, 1))
    m += suma(Manifold.batch_hull([kula(-4, s * 20, 60, 5, 4, 20), kula(-10, s * 44, 62, 3, 6, 17), kula(-8, s * 38, 42, 3, 6, 8)]) for s in (-1, 1)) + kap((-68, 0, 48), (-76, 0, 26), 2.4, 2.2, 12)
    # traba: schodzi do podlogi, wychodzi w przod i zadziera sie jako haczyk
    pk = [(22, 0, 50), (32, 0, 34), (36, 0, 18), (44, 0, 9.5), (56, 0, 9), (64, 0, 14), (66, 0, 21)]
    rr = [11, 9.4, 8.4, 8.2, 7.8, 7, 6]
    m += suma(kap(a, b, r1, r2) for a, b, r1, r2 in zip(pk, pk[1:], rr, rr[1:]))
    m += suma(kap((18, s * 12, 42), (34, s * 16, 36), 3, 1.8, 16) for s in (-1, 1)) + suma(kula(21.6, s * 12.6, 62, 2.4, n=20) for s in (-1, 1))
    # plaskie oparcie na telefon: pochylona szczelina miedzy czolem a koncem traby
    te = klocek(0, 13, -60, 60, 0, 160).rotate((0, -18, 0)).translate((46.5, 0, 15.6))
    m -= te
    m += Manifold.batch_hull([klocek(-60, -10, -4, 4, 0, 1), klocek(-62, -6, -23, 23, 24, 25)]) + Manifold.batch_hull([klocek(-16, -6, -3, 3, 8, 9), klocek(-10, 14, -15, 15, 36, 37)])
    m -= suma(obrot([(19.6 - 0 * i, 0), (30, 0), (30, .9), (19.6, .9)], 48).translate((0, 0, 0)) for i in ())
    m = m.trim_by_plane((0, 0, 1), 0)
    m += klocek(30, 60, -9, 9, 0, 3)
    return [("slon|elephant", podparte(glowna(m)))]


@dom(990, "Lew 8 cm z grzywą ze szczelin: wsuwasz karteczki 76 x 76 mm albo złożone listki nad głową.", "An 8 cm lion whose mane is a ring of slots: tuck in sticky notes or folded slips above its head.", kam=(-66, 20), zmiany=LEKKI)
def lew():
    m = kula(0, 14, 24, 20, 26, 24) + kula(0, 34, 18, 18, 14, 18)
    m += suma(Manifold.batch_hull([walec(7.4, 0, 1, s * 11, -8, n=32), kula(s * 10, -2, 26, 7, n=24)]) + kula(s * 11, -14, 4, 8, 9, 5.6) + kula(s * 18, 34, 9, 8, 13, 10) for s in (-1, 1)) + kap((14, 44, 6), (34, 34, 5), 3.2, 3, 16) + kula(36, 32, 5.2, 5.6, 6.4, 5.6)
    gr = fazowany(gladko(fala(34, 2.2, 14), .8), 0, 22, 2).transform(XZ).translate((0, 6, 52))
    m += gr + przod(Polygon([(-15, 0), (15, 0), (31, 34), (-31, 34)]), -14, 6)
    # szczeliny promieniowe
    for a in range(40, 141, 10):
        m -= klocek(23, 60, -13, 3, -.75, .75).rotate((0, -a, 0)).translate((0, 0, 52))
    m += kula(0, -14, 50, 21, 12, 20) + suma(kula(s * 5.6, -25, 43.6, 6.4, 4.4, 5) for s in (-1, 1)) + Manifold.batch_hull([kula(-3.4, -27.6, 49, 1.6, n=12), kula(3.4, -27.6, 49, 1.6, n=12), kula(0, -28, 45.6, 1.2, n=12)]) + suma(kula(s * 8.6, -23.4, 54.6, 2.4, n=20) for s in (-1, 1)) + suma(kula(s * 21, -12, 71, 6.4, 4, 6.4) for s in (-1, 1))
    m -= suma(kula(s * 5 + d, -29.2, 43 + e, .7, n=8) for s in (-1, 1) for d, e in ((-2, 0), (0, 1.6), (2, 0)))
    return [("lew|lion", podparte(glowna(m.trim_by_plane((0, 0, 1), 2.4))))]


@dom(991, "Jeż 9 cm z czterdziestoma otworami 2,4 mm na wykałaczki. Kolce możesz potem zjeść razem z oliwkami.", "A 9 cm hedgehog with forty 2.4 mm holes for toothpicks.", kam=(-52, 26), tyl=False, zmiany=LEKKI)
def jez():
    m = kula(-8, 0, 16, 34, 26, 28) + Manifold.batch_hull([kula(16, 0, 15, 17, 17, 16), kula(42, 0, 13, 4.4, n=24)]) + kula(43.6, 0, 13.6, 3.5, n=24)
    m += suma(kula(31, s * 7.6, 20.6, 2.2, n=20) + kula(17, s * 13, 28, 5, 3, 5) + kula(18, s * 12, 3, 8, 5, 4.4) + kula(-22, s * 14, 3, 8, 5, 4.4) for s in (-1, 1))
    m = m.trim_by_plane((0, 0, 1), 0)
    L = [(e, a + (15 if i % 2 else 0)) for i, (e, k) in enumerate(((28, 9), (46, 9), (64, 8), (82, 5))) for a in np.linspace(62 if e < 80 else 0, 298 if e < 80 else 288, k)]
    dz = []
    for e, a in L:
        v = np.array([np.cos(np.radians(e)) * np.cos(np.radians(a)), np.cos(np.radians(e)) * np.sin(np.radians(a)), np.sin(np.radians(e))])
        q = 1 / np.sqrt((v[0] / 34) ** 2 + (v[1] / 26) ** 2 + (v[2] / 28) ** 2)
        dz.append(walec(1.2, q - 9, q + 5, n=10).rotate((0, 90 - e, 0)).rotate((0, 0, a)).translate((-8, 0, 16)))
    m -= suma(dz) + (prism(LineString([(34, -9), (40, -4), (41, 0), (40, 4), (34, 9)]).buffer(3), 9.0, 9.9) - Manifold.batch_hull([kula(16, 0, 15, 16.2, 16.2, 15.2), kula(42, 0, 13, 3.6, n=24)]))
    m = podparte(m)
    ko = []
    for (e, a) in L:
        v = np.array([np.cos(np.radians(e)) * np.cos(np.radians(a)), np.cos(np.radians(e)) * np.sin(np.radians(a)), np.sin(np.radians(e))])
        q = 1 / np.sqrt((v[0] / 34) ** 2 + (v[1] / 26) ** 2 + (v[2] / 28) ** 2)
        ko.append(walec(1.1, q - 6, q + 26, r2=.3, n=8).rotate((0, 90 - e, 0)).rotate((0, 0, a)).translate((-8, 0, 16)))
    return [("jez|hedgehog", m)], m + suma(ko)


@dom(992, "Leniwiec 11 cm zwisa z górnej krawędzi monitora do 30 mm (`T`).", "An 11 cm sloth hangs from the top edge of a monitor up to 30 mm thick (`T`).", kam=(-68, 16), zmiany=LEKKI)
def leniwiec():
    T = 30.0
    # figurka plaska z tylu, wypukla z przodu, drukowana na plecach
    g = lambda *a, **k: kula(*a, **k)
    m = g(0, -34, 0, 21, 28, 15) + g(0, 0, 0, 18.5, 16.5, 14) + suma(kap((s * 14, -20, 2), (s * 25, 8, 2), 6.4, 6) + kap((s * 25, 8, 2), (s * 21, 30, 2), 6, 5.4) + kap((s * 12, -54, 2), (s * 19, -66, 2), 7, 6) for s in (-1, 1))
    m += suma(kap((s * 21 + d, 32, 2), (s * 21 + d, 40, 4), 1.9, 1.5, 12) for s in (-1, 1) for d in (-3.8, 0, 3.8))
    m = m.trim_by_plane((0, 0, 1), 0)
    tw = g(0, -1, 3, 15, 12.6, 12.4).trim_by_plane((0, 0, 1), 0)
    m += tw + suma(Manifold.batch_hull([g(s * 5, 1, 14.0, 3.6, 3, 1.4, n=20), g(s * 11, -3, 10.6, 2.6, 2, 1.4, n=16)]) for s in (-1, 1)) + g(0, -4.4, 15.4, 3.2, 2.2, 1.8, n=20)
    m -= suma(g(s * 5.2, 1, 15.6, 1.1, n=12) for s in (-1, 1)) + (prism(LineString([(-5, -7.4), (0, -9.4), (5, -7.4)]).buffer(.6), 9, 30) - g(0, -1, 3, 14.2, 11.8, 11.6))
    # hak osobno, na wcisk w plecy
    h, sz, na = hak_plytki(T, 24, 20, gr=5.0)
    m -= klocek(-12.12, 12.12, 24 - .06 - 10, 24 + 3.46 - 10, -1, 5.1)
    be = prism(gladko(box(-26, 8, 26, 24), 3), 0, 6)
    m = m + be - klocek(-12.12, 12.12, 13.94, 17.46, -1, 9)
    h2, sz2, na2 = hak_plytki(T, 24, 20, gr=6.0)
    w = m
    hw = h2.transform(np.array([[0, 0, 1, -12], [0, 1, 0, 14], [-1, 0, 0, 0]], float))
    return [("leniwiec|sloth", m), ("hak|hook", h2)], (m + hw).rotate((90, 0, 0)).translate((0, 0, 74))


@dom(993, "Pingwin 8 cm na okrągłym spodzie. W środku jest otwór 24 mm na monety albo śrubki: z obciążeniem zawsze wstaje.", "An 8 cm penguin on a round base. A 24 mm hole takes coins or bolts: once weighted it always stands back up.", kam=(-64, 18), zmiany={**TYL, "wall_loops": "2", "sparse_infill_density": "5%"})
def pingwin():
    r = 26.0
    b = Manifold.sphere(r, 96).translate((0, 0, r)).trim_by_plane((0, 0, -1), -r)
    # dol i gora osobno: dol drukuje sie plaska strona na stole
    gora = Manifold.batch_hull([walec(r, 0, .1, n=96), kula(0, 0, 20, 23, 22, 16), kula(0, 0, 36, 17, 17, 17)]).trim_by_plane((0, 0, 1), 0)
    gora += suma(Manifold.batch_hull([kula(s * 23.4, 1, 22, 3, 7, 7), kula(s * 31, 3, 2.6, 2.4, 4, 2.6)]) for s in (-1, 1)) + Manifold.batch_hull([kula(-3, -16, 37.4, 2.2, n=16), kula(3, -16, 37.4, 2.2, n=16), kula(0, -22, 38.6, 1.4, n=12)])
    gora = gora.trim_by_plane((0, 0, 1), 0)
    brz = przod(gladko(unary_union([affinity.scale(P(0, 12, 1, 64), 17, 20), P(-6.4, 37, 7.4), P(6.4, 37, 7.4)]), 2), -60, 0)
    sk = Manifold.batch_hull([walec(r - .9, -1, .1, n=96), kula(0, 0, 20, 22.1, 21.1, 15.1), kula(0, 0, 36, 16.1, 16.1, 16.1)])
    gora -= (brz - sk) - Manifold.batch_hull([kula(-3, -16, 37.4, 2.2, n=16), kula(3, -16, 37.4, 2.2, n=16), kula(0, -22, 38.6, 1.4, n=12)])
    gora += suma(kula(s * 6.4, -15.2, 40.6, 2.3, n=20) for s in (-1, 1))
    gora -= walec(12.05, -1, 6, n=64)
    dol = b
    d = b.mirror((0, 0, 1)).translate((0, 0, r))                           # plaskim na stol
    d = d - walec(12.05, -1, 13, n=64) - Manifold.batch_hull([walec(12.05, 12.9, 13, n=64), walec(3, 22, 22.1, n=64)])
    kr = walec(11.95, 0, 9, n=64) - walec(9.8, 1.6, 20, n=64)
    st_ = Manifold()
    return [("gora|top", gora), ("dol|bottom", d), ("korek|plug", kr)], gora.translate((0, 0, r)) + b


@dom(994, "Duża kaczka 9 cm i cztery małe po 3,5 cm. Idą gęsiego albo pływają w wannie krzywo, bo to PLA.", "A big 9 cm duck and four 3.5 cm ducklings, ready to walk in a line.", kam=(-60, 24), zmiany=LEKKI)
def kaczki():
    def k(s_, mala):
        m = Manifold.batch_hull([kula(0, 0, 18, 34, 22, 18), kula(-38, 0, 30, 5, 7, 4)]) + kula(20, 0, 46 if not mala else 42, 15.5 if not mala else 18) + kap((10, 0, 24), (18, 0, 38), 13, 11) + Manifold.batch_hull([kula(34 if not mala else 37, 0, 43 if not mala else 39, 4, 6.4, 2.4), kula(43 if not mala else 44, 0, 42.4 if not mala else 38.4, 3.4, 5.6, 1.6)])
        m += suma(Manifold.batch_hull([kula(-2, s * 19, 22, 16, 5, 9), kula(-24, s * 15, 27, 4, 3, 4)]) for s in (-1, 1)) + suma(kula(29 if not mala else 32, s * 8, (50 if not mala else 46), 2.6 if not mala else 3.4, n=20) for s in (-1, 1))
        for s in (-1, 1):
            for i in range(3):
                m -= klocek(-24 + 7 * i, -22.6 + 7 * i, min(s * 21.6, s * 40), max(s * 21.6, s * 40), 12, 26).rotate((0, 0, 0))
        return m.trim_by_plane((0, 0, 1), 4).translate((0, 0, -4)).scale((s_, s_, s_))
    D, M_ = k(1.0, False), k(.42, True)
    return [("kaczka|duck", D)] + wiele("kaczatko|duckling", M_, 4), D.translate((60, 0, 0)) + suma(M_.rotate((0, 0, (-1) ** i * 9)).translate((-4 - 40 * i, 3 * (-1) ** i, 0)) for i in range(4))


# ---------- koty chlebki ----------
@lru_cache(None)
def _chleb():
    """Kot chlebek jak PURRMAGEDDON, odrobine lzejszy plik."""
    return chlebek(False, .4).simplify(.03)


@dom(995, "Kot chlebek w kartonie 8 x 6 cm. Klapki są otwarte, a kot wyjmuje się z pudełka.", "A loaf cat in an 8 x 6 cm cardboard box. The flaps are open and the cat comes out.", kam=(-40, 28), zmiany=LEKKI)
def kot_pudelko():
    k = _chleb()
    b = klocek(-42, 42, -30, 30, 0, 34) - klocek(-40, 40, -28, 28, 1.6, 99)
    kl = suma(Manifold.batch_hull([klocek(-41, 41, min(s * 28, s * 30), max(s * 28, s * 30), 33, 34), klocek(-41, 41, min(s * 45, s * 47), max(s * 45, s * 47), 50, 51)]) for s in (-1, 1)) + suma(Manifold.batch_hull([klocek(min(s * 40, s * 42), max(s * 40, s * 42), -29, 29, 33, 34), klocek(min(s * 56, s * 58), max(s * 56, s * 58), -29, 29, 49, 50)]) for s in (-1, 1))
    b += kl
    b -= bok(gladko(box(-12, 18, 12, 26), 3.9), 38, 60) + bok(gladko(box(-12, 18, 12, 26), 3.9), -60, -38) + przod(unary_union([Polygon([(-34, 7), (-28, 7), (-28, 13), (-31, 16), (-34, 13)]), Polygon([(-25, 7), (-19, 7), (-19, 13), (-22, 16), (-25, 13)])]), -30.1, -29.3)
    return [("karton|box", b), ("kot|cat", k)], b + k.translate((0, 0, 1.7))


@dom(996, "Kot chlebek na ryżu, przewiązany nori. Ryż 7 x 5 cm ma ziarenka, a kota kładziesz na wierzchu.", "A loaf cat on rice, tied with nori. The 7 x 5 cm rice has real grains and the cat sits on top.", kam=(-40, 26), zmiany=LEKKI)
def kot_sushi():
    k = _chleb()
    q = np.random.default_rng(6)
    ry = Manifold.batch_hull([prism(affinity.scale(P(0, 0, 1, 64), 38, 24), 0, .1), prism(affinity.scale(P(0, 0, 1, 64), 42, 27), 6, 14), prism(affinity.scale(P(0, 0, 1, 64), 38, 23), 19, 19.1)])
    zi = []
    for i in range(210):
        a, z = q.uniform(0, 2 * np.pi), q.uniform(3, 16.4)
        f = 1 + (.0 if 6 < z < 14 else -.02 * (6 - z) if z < 6 else -.02 * (z - 14))
        zi.append(kula(0, 0, 0, 3.0, 1.35, 1.35, n=8).rotate((q.uniform(-50, 50), 0, 90)).rotate((0, 0, np.degrees(np.arctan2(np.sin(a) * 42, np.cos(a) * 27)))).translate((41.6 * f * np.cos(a), 26.6 * f * np.sin(a), z)))
    ry = (ry + Manifold.batch_boolean(zi, OpType.Add)).trim_by_plane((0, 0, 1), 0)
    ry = ry + klocek(-9, 7, -28.2, 28.2, 0, 15) ^ klocek(-60, 60, -60, 60, 0, 60)
    no = Manifold.batch_hull([k.scale((1.0, 1.05, 1.04)) ^ klocek(-8, 6, -40, 40, 0, 32)])
    ksz = k.trim_by_plane((-1, 0, 0), -6).trim_by_plane((1, 0, 0), -8)
    kk = k + (Manifold.batch_hull([ksz.trim_by_plane((0, 0, -1), -33)]).scale((1, 1.04, 1.03)) - klocek(-99, 99, -99, 99, 60, 90))
    return [("ryz|rice", ry), ("kot|cat", glowna(kk))], ry + kk.translate((-2, 0, 19.1))


@dom(997, "Kot 9 cm zwinięty w donuta, z ogonem na łapach i posypką na grzbiecie.", "A 9 cm cat curled up like a doughnut, tail over its paws and sprinkles on its back.", kam=(-60, 40), tyl=False, zmiany=LEKKI)
def kot_donut():
    R0, r = 29.0, 15.5
    m = obrot([(R0 + r * np.cos(a), 14 + r * np.sin(a)) for a in np.linspace(0, 2 * np.pi, 49)[:-1]], 128)
    a0 = np.radians(-60)
    c = np.array([R0 * np.cos(a0), R0 * np.sin(a0)])
    # glowa lezy na donucie i patrzy na zewnatrz
    gl = kula(0, 0, 0, 15, 17.5, 13.4) + suma(Manifold.batch_hull([kula(-3, s * 10, 8, 5.4, n=20), kula(-4, s * 13.4, 21, 1.4, n=12)]) for s in (-1, 1)) + kula(12.4, 0, -3, 4.6, 6.4, 4, n=32) + Manifold.batch_hull([kula(16, -1.4, -.4, 1.1, n=10), kula(16, 1.4, -.4, 1.1, n=10), kula(16.2, 0, -2, .8, n=10)])
    ry = suma(prism(LineString([(s * 6.6 + 3.2 * q, 2.4 - 1.8 * q * q) for q in np.linspace(-1, 1, 12)]).buffer(.7), 0, 40).transform(np.array([[0, 0, 1, 0], [1, 0, 0, 0], [0, 1, 0, 0]], float)) for s in (-1, 1)) - kula(0, 0, 0, 14.2, 16.7, 12.6)
    was = suma(kap((13, s * 6, -3.6 + d), (9.4, s * 15.4, -2.4 + 2.2 * d), .6, .45, 8) for s in (-1, 1) for d in (-.9, .9))
    gl = gl - ry + was
    m += gl.rotate((0, -8, 0)).rotate((0, 0, np.degrees(a0))).translate((c[0] * 1.06, c[1] * 1.06, 27))
    # ogon owiniety dookola i lapki
    og = [((R0 + 15.6) * np.cos(a), (R0 + 15.6) * np.sin(a), 6.4) for a in np.linspace(a0 - 2.4, a0 - .62, 26)]
    m += suma(kap(p, q, 6.2, 6.2, 20) for p, q in zip(og, og[1:])) + suma(kula((R0 + 17) * np.cos(a0 + d), (R0 + 17) * np.sin(a0 + d), 6, 7.4, 7.4, 6, n=32) for d in (.18, .52))
    q = np.random.default_rng(12)
    L = []
    while len(L) < 34:
        a, b = q.uniform(0, 2 * np.pi), q.uniform(35, 145)
        if abs((a - a0 + np.pi) % (2 * np.pi) - np.pi) < .72:
            continue
        p = np.array([(R0 + r * np.cos(np.radians(b))) * np.cos(a), (R0 + r * np.cos(np.radians(b))) * np.sin(a), 14 + r * np.sin(np.radians(b))])
        if any(np.linalg.norm(p - o) < 6.4 for o in L):
            continue
        L.append(p)
        v = q.uniform(0, np.pi)
        d = np.array([np.cos(v), np.sin(v), 0]) * 2.0
        m += kap(tuple(p - d), tuple(p + d), 1.15, 1.15, 10)
    return [("kot|cat", podparte(m.trim_by_plane((0, 0, 1), 1.4)))]


@dom(998, "Kot chlebek 6 cm w hełmie z przyłbicą, z tarczą i mieczem. Zbroja zdejmuje się z kota.", "A 6 cm loaf cat in a visored helmet with a shield and sword. The armour comes off.", kam=(-40, 24), zmiany=LEKKI)
def kot_rycerz():
    k = _chleb()
    # helm: skorupa dookola glowy, z otworami na uszy i twarz
    ob = lambda d: Manifold.batch_hull([kula(16, 0, 33, 14.6 + d, 16.6 + d, 13.6 + d), kula(16, 0, 24, 14 + d, 16 + d, 6)])
    h = (ob(2.2) - ob(.5)).trim_by_plane((0, 0, 1), 27)
    h -= suma(Manifold.batch_hull([walec(9.0, 36, 37, 15, s * 9, n=32), walec(7.8, 60, 61, 14, s * 11, n=32)]) for s in (-1, 1)) + klocek(20, 60, -10.4, 10.4, 20, 38.4)
    h += Manifold.batch_hull([klocek(3, 24, -1.1, 1.1, 46, 47), klocek(6, 20, -.8, .8, 53, 54)]) - ob(.5)
    st_ = klocek(27, 34, -10.5, 10.5, 27, 38.4) ^ (ob(2.2) - ob(.5))
    h += (klocek(20, 60, -10.6, 10.6, 32.6, 34.2) + klocek(20, 60, -.9, .9, 27, 38.6)) ^ (ob(2.2) - ob(.5))
    h = glowna(h).trim_by_plane((0, 0, 1), 27).translate((0, 0, -27))
    ta = gladko(Polygon([(-13, 14), (13, 14), (13, -2), (0, -18), (-13, -2)]), 2)
    t = fazowany(ta, 0, 3, .6) + prism(ta.buffer(-1.6).difference(ta.buffer(-3)), 2.9, 4) + prism(affinity.scale(unary_union([affinity.scale(P(0, -5, 1), 7, 5.6, origin=(0, -5)), P(-6.6, 1.4, 2.6), P(6.6, 1.4, 2.6), P(-2.4, 5, 2.6), P(2.4, 5, 2.6)]), .9, .9, origin=(0, 0)), 2.9, 4.2)
    mi = profil(gladko(unary_union([Polygon([(-2.6, 0), (2.6, 0), (2.2, 42), (0, 47), (-2.2, 42)]), box(-8, -3, 8, .6), box(-1.8, -13, 1.8, 0), P(0, -14, 3.2)]), .4), 4, .8)
    po = fazowany(affinity.translate(R(84, 62, 8), 2, 0), 0, 5, .8)
    po -= klocek(37.0, 40.1, -21, -6.9 + 0, 1.4, 9) + klocek(36.9, 41.1, 9, 14.4, 1.4, 9)
    ta2 = t - Manifold()
    nz = prism(box(-7, -26, 7, -13).union(box(-7, -26, 7, -15)), 0, 3)
    t = fazowany(gladko(ta.union(box(-6.9, -26, 6.9, -10)), .4), 0, 3, .3) + (t - klocek(-60, 60, -60, 60, -1, 2.9))
    mi2 = mi
    m2w = mi.transform(np.array([[0, 0, 1, 37], [1, 0, 0, 11.7], [0, -1, 0, 48.6]], float))
    tw = t.transform(np.array([[0, 0, 1, 37.05], [1, 0, 0, -14], [0, 1, 0, 27.5]], float))
    return [("kot|cat", k), ("helm|helmet", h), ("tarcza|shield", t), ("miecz|sword", mi), ("podstawka|base", po)], po + k.translate((0, 0, 5)) + h.translate((0, 0, 32)) + tw + m2w


@dom(999, "Kot chlebek 7 cm w hełmie z wizjerem i z plecakiem z tlenem. Hełm zdejmuje się.", "A 7 cm loaf cat in a helmet with a visor and an oxygen pack. The helmet comes off.", kam=(-40, 22), zmiany=LEKKI)
def kot_astro():
    k = _chleb()
    R1 = 24.0
    s_ = lambda r: kula(13, 0, 42, r, r, r, n=96)
    h = (s_(R1) - s_(R1 - 1.8)).trim_by_plane((0, 0, 1), 27)
    wz = lambda d: bok(affinity.scale(P(0, 41, 1, 64), 16.4 + d, 12 + d), 14, 60)
    h = h - wz(0) + ((s_(R1 + 1.4) - s_(R1 - .4)) ^ (wz(2.6) - wz(0))).trim_by_plane((0, 0, 1), 27)
    h += suma(walec(5, 0, 3, n=32).rotate((90 * -s, 0, 0)).translate((13, s * (R1 - .8), 42)) for s in (-1, 1)) - s_(R1 - 1.8)
    h = glowna(h).translate((0, 0, -27))
    pl = fazowany(R(13, 30, 3), 0, 28, 1.4) + suma(Manifold.batch_hull([walec(6, 27, 28, -.4, s * 8, n=32), kula(-.4, s * 8, 34, 5.2, n=32)]) for s in (-1, 1))
    pl = pl.translate((-37.5, 0, 0)) - k.translate((0, 0, 0))
    po = fazowany(affinity.translate(gladko(affinity.scale(P(0, 0, 1, 96), 54, 40), 1), -4, 0), 0, 5, 1.4)
    po -= suma(kula(x, y, 7.4, a, a, 4.4, n=32) for x, y, a in ((-40, 22, 7), (30, -28, 8), (36, 18, 6), (-44, -14, 5), (0, 33, 6)))
    return [("kot|cat", k), ("helm|helmet", h), ("plecak|pack", glowna(pl)), ("ksiezyc|moon_base", po)], po + k.translate((0, 0, 5)) + h.translate((0, 0, 32)) + glowna(pl).translate((0, 0, 5))


@dom(1000, "Kot chlebek w koronie na tronie 11 cm. Tron jest osobno, więc zmieści też PURRMAGEDDONA i inne koty do 40 mm szerokości.", "A crowned loaf cat on an 11 cm throne. The throne is separate, so PURRMAGEDDON and other cats up to 40 mm wide fit too.", kam=(-38, 22), zmiany=LEKKI)
def kot_krol():
    k = _chleb()
    A, B = 82.0, 62.0
    t = fazowany(affinity.translate(R(A + 20, B + 14, 4), 6, 0), 0, 7, 1) + fazowany(R(A, B, 4), 6.9, 26, 1)
    op = gladko(unary_union([box(-B / 2, 20, B / 2, 84), P(0, 84, 22), P(-B / 2 + 5, 86, 7), P(B / 2 - 5, 86, 7)]), 2)
    t += fazowany(op, 0, 8, 1.4).transform(WYO).translate((-A / 2 - 1, 0, 0))
    ser = affinity.translate(symbol("♥", 22), 0, 78)
    t += bok(gladko(op.buffer(-5), 1).difference(gladko(op.buffer(-6.6), 1)), -A / 2 + 6.8, -A / 2 + 8.2).trim_by_plane((0, 0, 1), 26) + bok(ser, -A / 2 + 6.8, -A / 2 + 8.4)
    t += suma(Manifold.batch_hull([klocek(-A / 2 + 4, A / 2 - 6, min(s * 24, s * 31), max(s * 24, s * 31), 25, 26), klocek(-A / 2 + 4, A / 2 - 6, min(s * 24, s * 31), max(s * 24, s * 31), 36, 42)]) + walec(5.6, 25, 44, A / 2 - 7, s * 26.6, n=40) + kula(A / 2 - 7, s * 26.6, 46, 6.4, n=32) for s in (-1, 1))
    t -= suma(bok(P(y, 16, 5).difference(P(y, 16, 3.8)), A / 2 - .8, A) for y in (-20, 0, 20))
    r = 9.0
    ko = walec(r, 0, 5, n=64) + suma(Manifold.batch_hull([klocek(r - 1.8, r, -2.6, 2.6, 4, 5), klocek(r - 1.0, r + .4, -.5, .5, 11, 11.6)]).rotate((0, 0, 60 * i)) + kula(r + .2, 0, 12, 1.4, n=12).rotate((0, 0, 60 * i)) + kula(r - .2, 0, 2.6, 1.3, n=12).rotate((0, 0, 60 * i + 30)) for i in range(6)) - walec(r - 1.8, -1, 40, n=64)
    ko = ko.trim_by_plane((0, 0, 1), 0)
    top = max(z for z in (k.bounding_box()[5],))
    return [("kot|cat", k), ("tron|throne", t), ("korona|crown", ko)], t + k.translate((0, 0, 26)) + ko.rotate((0, -4, 0)).translate((13.6, 0, 26 + 43.4))


WYO = np.array([[0, 0, 1, 0], [1, 0, 0, 0], [0, 1, 0, 0]], float)
