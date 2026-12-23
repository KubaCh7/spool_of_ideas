"""Fidgety i zabawki ruchome. Wymiary w mm. Kazda funkcja zwraca liste (nazwa, bryla, (x, y)[, liczba kawalkow])."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "narzedzia"))
from bryly import (Manifold, Point, LineString, Polygon, affinity, box, fala, fazowany, luz, obrot, orient,  # noqa: E402
                   platek, poduszka, prism, skret, szesciokat, unary_union)

L = 0.4          # luz miedzy ruchomymi czesciami drukowanymi razem


def obrocone(m, n, faza=0.0):
    out = Manifold()
    for i in range(n):
        out += m.rotate((0, 0, faza + 360 / n * i))
    return out


def spinner():
    t = 8.0
    g = unary_union([Point(24 * np.cos(a), 24 * np.sin(a)).buffer(13, 64) for a in np.radians((90, 210, 330))] + [Point(0, 0).buffer(17, 64)])
    g = g.buffer(7, 32).buffer(-7, 32)
    m = fazowany(g, 0, t, 1.0)
    for a in np.radians((90, 210, 330)):
        o = Point(24 * np.cos(a), 24 * np.sin(a))
        for r1, r2 in ((9.0, 7.8), (4.6, 0)):                             # ozdobne rowki od gory
            m -= prism(o.buffer(r1, 48).difference(o.buffer(r2, 48)) if r2 else o.buffer(r1, 48), t - 1.0, t + 1)
    srodek = obrot([(0, 0), (8.0, 0), (10.2, 4.0), (8.6, 7.6), (8.6, 8.4), (8.0, 9), (6.2, 9), (3.5, 8.2), (0, 8.0)])
    c = L + .12
    m -= obrot([(0, -1), (8.0 + 1.5, -1), (8.0 + 1.5, .3), (10.2 + c, 4.0), (8.6 + c, 7.6), (8.6 + c, 12), (0, 12)])
    assert luz(m, srodek) > .3, luz(m, srodek)
    return [("spinner", m + srodek, (0, 0), 2)]


def zyroskop():
    h, r, s = 14.0, 31.0, 3.6
    out, poprz = Manifold(), None
    n = 0
    while r > 9:
        k = Manifold.sphere(r, 160).trim_by_plane((0, 0, 1), -h / 2).trim_by_plane((0, 0, -1), -h / 2)
        wew = r - s
        k -= Manifold.sphere(wew, 160) if wew - L > 9 else Manifold.cylinder(40, 4.5, 4.5, 6, True)
        if poprz is not None:
            assert luz(poprz, k) > .3
        out, poprz, n, r = out + k, k, n + 1, wew - L
    return [("zyroskop", out, (0, 0), n)]


def przekladnia():
    zs, zp, n, mod, t, luzz = 10, 8, 4, 1.95, 12.0, .16
    zr = zs + 2 * zp
    r, alfa = mod * zp / 2, np.radians(25)
    rb, ra, rf = r * np.cos(alfa), r + .95 * mod, r - 1.1 * mod
    inv = lambda q: np.tan(q) - q
    pol = np.pi / 2 / zp
    ys = np.linspace(max(rb, rf), ra, 14)
    kat = [pol + inv(alfa) - inv(np.arccos(min(1, rb / q))) for q in ys]
    zab = [(rf, kat[0])] + list(zip(ys, kat))
    pts = []
    for i in range(zp):
        a0 = 2 * np.pi * i / zp
        for q, k in zab:
            pts.append((q * np.cos(a0 - k), q * np.sin(a0 - k)))
        for q, k in zab[::-1]:
            pts.append((q * np.cos(a0 + k), q * np.sin(a0 + k)))
    planeta = Polygon(pts).buffer(0)
    rc = mod * (zs + zp) / 2

    def slad(przel):                                                       # slad toczacej sie planety: kola do pary bez zadnej kolizji
        k = 240 * (zs if przel > 0 else zr) // 10
        return unary_union([affinity.translate(affinity.rotate(planeta, np.degrees(a * przel), origin=(0, 0)), rc * np.cos(a), rc * np.sin(a))
                            for a in np.linspace(0, 2 * np.pi, k, endpoint=False)])
    slonce = Point(0, 0).buffer(rc - rf - .15, 128).difference(slad(1 + zs / zp)).buffer(-luzz)
    slonce = max(getattr(slonce, "geoms", [slonce]), key=lambda g: g.area)
    s2 = slad(1 - zr / zp).union(Point(0, 0).buffer(rc, 64))
    pier = Point(0, 0).buffer(rc + ra + 4.6, 128).difference(s2.buffer(luzz))
    pier = max(getattr(pier, "geoms", [pier]), key=lambda g: g.area)
    planeta = planeta.buffer(-luzz)
    tw = 32.0                                                             # skret planety na polowie wysokosci (jodelka)

    def jodla(g, st):
        d = skret(g, t / 2, st, co=.3)
        return d + d.mirror((0, 0, 1)).translate((0, 0, t))
    s = jodla(slonce, -tw * zp / zs) - Manifold.cylinder(40, 4.2, 4.2, 6, True)
    k = jodla(pier, tw * zp / zr) ^ fazowany(Point(0, 0).buffer(rc + ra + 4.6, 128), 0, t, 1.0)
    for i in range(36):
        k -= Manifold.cylinder(40, .8, .8, 12, True).rotate((0, 0, 0)).translate((rc + ra + 5.0, 0, 0)).rotate((0, 0, 10 * i))
    pl = [jodla(affinity.rotate(planeta, 360 / n * i * (1 - zr / zp), origin=(0, 0)), tw).translate((rc * np.cos(2 * np.pi * i / n), rc * np.sin(2 * np.pi * i / n), 0)) for i in range(n)]
    out = s + k
    for p in pl:
        assert (p ^ s).volume() < 1e-3 and (p ^ k).volume() < 1e-3, "zeby na siebie nachodza"
        assert luz(p, s) > .2 and luz(p, k) > .2, (luz(p, s), luz(p, k))
        out += p - Manifold.cylinder(40, 2.2, 2.2, 32, True).translate((p.bounding_box()[0] / 2 + p.bounding_box()[3] / 2, p.bounding_box()[1] / 2 + p.bounding_box()[4] / 2, 0))
    return [("przekladnia", out, (0, 0), n + 2)]


def sruba():
    g = fala(9.6, 1.2, 3)
    h = 62.0
    gw = skret(g, h, 360 * h / 26, co=.3) ^ obrot([(0, 0), (12, 0), (12, h - 3), (8.5, h), (0, h)])
    m = gw.translate((0, 0, 9.9)) + fazowany(szesciokat(20), 0, 10, 1.4)
    nak = fazowany(szesciokat(20), 0, 14, 1.4) - skret(g.buffer(.38), 16, 360 * 16 / 26, co=.3).translate((0, 0, -1)).rotate((0, 0, 0))
    return [("sruba", m, (0, 0)), ("nakretka", nak, (42, 0))]


def spirala():
    g = fala(13.5, 4.0, 5)
    lead, h, hr = 170.0, 95.0, 26.0
    b = skret(g, h, 360 * h / lead) ^ obrot([(0, 0), (16.5, 0), (18, 1.5), (18, h - 1.5), (16.5, h), (0, h)])
    r = fazowany(Point(0, 0).buffer(22.5, 128), 0, hr, 1.0) - skret(g.buffer(.5), hr + 2, 360 * (hr + 2) / lead).translate((0, 0, -1))
    for i in range(20):
        r -= Manifold.cylinder(60, 1.0, 1.0, 16, True).translate((22.9, 0, 0)).rotate((0, 0, 18 * i))
    return [("precik", b, (0, 0)), ("pierscien", r, (46, 0))]


def choinka():
    g = fala(20, 5.0, 7)
    h, tw = 88.0, 150.0
    zew = skret(g, h, tw, .06)
    sk = lambda d: skret(g.buffer(-d), h * (1 - d / 25), tw * (1 - d / 25), .06)
    wn = 2.4
    skorupa = zew - sk(wn).translate((0, 0, -.01))
    srodek = sk(wn + 1.0)
    assert luz(skorupa, srodek) > .3, luz(skorupa, srodek)
    return [("choinka", skorupa + srodek, (0, 0), 2)]


def kulka():
    z0, rz, rw, rk = -15.4, 22.0, 18.2, 13.6
    k = Manifold.sphere(rz, 160) - Manifold.sphere(rw, 160)
    k -= Manifold.cylinder(40, 9.5, 9.5, 96)
    for i in range(6):                                                    # okna z daszkiem 45 stopni
        o = Point(0, 0).buffer(7.6, 48).union(Polygon([(-5.4, 5.4), (5.4, 5.4), (0, 10.8)]))
        k -= prism(o, 0, 40).rotate((90, 0, 0)).rotate((0, 0, 60 * i))
    k = k.trim_by_plane((0, 0, 1), z0)
    sr = z0 + np.sqrt(rk ** 2 - 7.5 ** 2)
    b = Manifold.sphere(rk, 128).translate((0, 0, sr)).trim_by_plane((0, 0, 1), z0)
    assert luz(k, b) > .4, luz(k, b)
    return [("kulka", k + b, (0, 0), 2)]


def baczki():
    """Drukuja sie do gory nogami, na raczce; pod talerzem stozek 45 stopni, wiec bez podpor."""
    a = obrot([(0, 0), (3, 0), (3.4, .5), (3, 12), (3.4, 14), (17, 27.6), (19, 29.6), (19, 31.6), (17, 33.6), (3.2, 43), (1.2, 45.4), (0, 45.8)])
    for i in range(10):
        a -= Manifold.cylinder(60, 1.8, 1.8, 24).translate((19.6, 0, 0)).rotate((0, 0, 36 * i))
    g = unary_union([affinity.rotate(affinity.translate(Point(0, 0).buffer(4.2, 32), 16.0, 0), 60 * i, origin=(0, 0)) for i in range(6)] + [Point(0, 0).buffer(15.0, 64)])
    b = obrot([(0, 0), (3, 0), (3.4, .5), (3, 12), (3.4, 14), (20.4, 31), (20.4, 35), (0, 35)]) ^ prism(g, 0, 60)
    b += obrot([(0, 34.9), (13, 34.9), (3.0, 43), (1.2, 45.2), (0, 45.6)])
    return [("baczek_1", a, (0, 0)), ("baczek_2", b, (46, 0))]


def kamien():
    g = affinity.scale(Point(0, 0).buffer(1, 90), 23, 17)
    warstwy = [(2.6 * (1 - z / 3) ** 2, z) for z in np.linspace(0, 3, 9)] + [(5.2 * (1 - np.cos(a)), 4 + 5.5 * np.sin(a)) for a in np.linspace(0, np.pi / 2, 14)]
    m = Manifold.batch_hull([prism(g.buffer(-d), z, z + .01) for d, z in warstwy])
    m -= Manifold.sphere(1, 400).scale((40, 28, 40)).translate((0, 0, 5.6 + 40))
    return [("kamien", m, (0, 0))]


def lancuch():
    gr, dl, sz, n = 3.2, 21.0, 13.0, 12
    o = box(-dl / 2 + sz / 2, -.01, dl / 2 - sz / 2, .01).buffer(sz / 2, 12)
    g = o.difference(o.buffer(-gr))
    og = fazowany(g, -gr / 2, gr / 2, .5)
    krok = dl - 2 * gr - .9
    m, poprz, ogniwa = Manifold(), None, []
    for i in range(n):
        q = og.rotate((45 if i % 2 else -45, 0, 0)).translate((krok * i, 0, 0))
        ogniwa.append(q)
        if poprz is not None:
            assert luz(poprz, q) > .3, luz(poprz, q)
        poprz = q
    dol = ogniwa[0].bounding_box()[2] + .45                               # splaszczony spod trzyma sie stolu
    for q in ogniwa:
        m += q.trim_by_plane((0, 0, 1), dol)
    return [("lancuch", m, (0, 0), n)]


def jojo():
    def polowa():
        return obrot([(0, 0), (20, 0), (25, 1.6), (27, 4.5), (27, 8), (25.5, 9.6), (13, 11), (0, 11)])
    wz = unary_union([affinity.rotate(platek(6, 21, 7), 45 * i, origin=(0, 0)) for i in range(8)])
    a = polowa() - prism(wz, -1, .8)
    b = polowa() - prism(wz, -1, .8)
    a += Manifold.cylinder(2.7, 5.2, 5.2, 64).translate((0, 0, 10.9)) + Manifold.cylinder(9.2, 3.9, 3.9, 64).translate((0, 0, 13)) + Manifold.cylinder(.7, 3.9, 3.2, 64).translate((0, 0, 22.2))
    b -= Manifold.cylinder(12, 4.05, 4.05, 64).translate((0, 0, 1.6)) + Manifold.cylinder(.61, 4.05, 4.7, 64).translate((0, 0, 10.4))
    for i in range(4):
        w = np.radians(45 + 90 * i)
        b += Manifold.cylinder(8.4, .5, .5, 24).translate(((3.9 - .17 + .5) * np.cos(w), (3.9 - .17 + .5) * np.sin(w), 1.5))
    return [("polowa_z_oska", a, (0, 0)), ("polowa_z_dziura", b, (60, 0))]


def deskorolka():
    sz, tr = 27.0, 11.0
    # profil z boku: deska z zadartymi koncami i dwa wozki; drukowana na boku, wiec oski wychodza okragle
    os_ = LineString([(-49, 6.2), (-46, 4.4), (-37, .6), (-34, 0), (34, 0), (37, .6), (46, 4.4), (49, 6.2)]).buffer(1.35, 12)
    d = prism(os_, 0, sz)
    plan = Polygon([(-52, 9), (-43, 0), (43, 0), (52, 9), (52, sz - 9), (43, sz), (-43, sz), (-52, sz - 9)])
    d ^= prism(plan, -20, 20).rotate((90, 0, 0))
    for x in (-26, 26):
        w = prism(Polygon([(x - 7, 0), (x + 7, 0), (x + 3.8, -8), (x + 2.4, -9.6), (x - 2.4, -9.6), (x - 3.8, -8)]), 0, sz)
        kl = prism(Polygon([(0, 1), (sz, 1), (sz - 8, -8), (sz - 8, -12), (8, -12), (8, -8)]), -80, 80).rotate((0, 90, 0)).rotate((0, 0, 0))
        kl = Manifold.batch_hull([prism(box(-80, 0, 80, .02), 0, sz), prism(box(-80, -7.99, 80, -7.98), 8, sz - 8), prism(box(-80, -12, 80, -11.99), 8, sz - 8)])
        d += (w ^ kl) - prism(Point(x, -6.4).buffer(2.05, 32), -5, 60)
    czesci = [("deska", d, (0, 0))]
    for i in range(4):
        k = fazowany(Point(0, 0).buffer(5.0, 48), 0, 6.4, .8)
        if i % 2:
            k += Manifold.cylinder(tr + .8 + 5.2, 1.8, 1.8, 48).translate((0, 0, 6.3)) + Manifold.cylinder(.5, 1.8, 1.4, 48).translate((0, 0, 6.3 + tr + 6.0))
        else:
            k -= Manifold.cylinder(10, 1.92, 1.92, 48).translate((0, 0, 1.0))
            for a in np.radians((90, 210, 330)):
                k += Manifold.cylinder(4.8, .4, .4, 20).translate(((1.8 - .12 + .4) * np.cos(a), (1.8 - .12 + .4) * np.sin(a), .9))
        czesci.append((f"kolko_{'z_oska' if i % 2 else 'bez_oski'}_{i // 2 + 1}", k, (-27 + 18 * i, 26)))
    return czesci


# ---------- zwierzaki na stawach ----------
def staw(s, t):
    """Staw w (0,0): gniazdo na czesci z tylu (-x), bolec z szyjka na czesci z przodu (+x). s = skala."""
    r, g = 3.7 * s, 1.15
    beczka = lambda d, lo=0.0, hi=t: obrot([(0, lo - .0), (r - g + d, lo), (r + d, t / 2), (r - g + d, hi), (0, hi)], 64)
    bolec = beczka(0)
    dziura = obrot([(0, -1), (r - g + L + .25, -1), (r - g + L + .25, 0), (r - g + L + .02, .3), (r + L, t / 2), (r - g + L, t), (r - g + L, t + 9), (0, t + 9)], 64)
    rz = r + L + 1.9
    szyja = 1.55 * s
    kat = np.radians(17)
    usta = Polygon([(0, -szyja - L), (rz * 2, -szyja - L - rz * 2 * np.tan(kat)), (rz * 2, szyja + L + rz * 2 * np.tan(kat)), (0, szyja + L)])
    return dict(bolec=bolec + prism(box(0, -szyja, rz + 1.6, szyja), 0, t), dziura=dziura + prism(usta, -1, t + 9),
                rz=rz, gniazdo=fazowany(Point(0, 0).buffer(rz, 48), 0, t, .5), otulina=Point(0, 0).buffer(rz + .55, 48))


def ruchomy(obrys, stawy, t, dodatki=(), kat=15.0):
    """Zwierzak wzdluz x (glowa po stronie +x), pociety stawami [(x, skala)] od tylu do przodu.
    dodatki: (x, bryla) na gorze; doklejane do segmentu, w ktorym lezy x."""
    cialo = fazowany(obrys, 0, t, 1.0)
    st = [(x, staw(s, t)) for x, s in stawy]
    tg = np.tan(np.radians(kat))
    czesci = []
    gr = [-1e3] + [x for x, _ in stawy] + [1e3]
    for i in range(len(stawy) + 1):
        reg = box(-900, -300, 900, 300)
        if i < len(stawy):                                                 # przednia krawedz segmentu: gniazdo i skos na zginanie
            x, j = st[i]
            reg = reg.intersection(Polygon([(-900, -300), (x - tg * 300, -300), (x - .25, -j['rz'] * .4), (x - .25, j['rz'] * .4), (x - tg * 300, 300), (-900, 300)]))
        if i > 0:
            x, j = st[i - 1]
            reg = reg.intersection(Polygon([(900, -300), (x + tg * 300, -300), (x + .25, -j['rz'] * .4), (x + .25, j['rz'] * .4), (x + tg * 300, 300), (900, 300)]))
            reg = reg.difference(affinity.translate(j['otulina'], x, 0))
        m = cialo ^ prism(reg, -1, t + 1)
        for xd, d in dodatki:
            if gr[i] < xd < gr[i + 1]:
                m += d
        if i > 0:
            x, j = st[i - 1]
            m += j['bolec'].translate((x, 0, 0))
        if i < len(stawy):
            x, j = st[i]
            m = (m + j['gniazdo'].translate((x, 0, 0))) - j['dziura'].translate((x, 0, 0))
        m = max(m.decompose(), key=lambda q: q.volume())
        czesci.append(m)
    for i, (a, b) in enumerate(zip(czesci, czesci[1:])):
        x = stawy[i][0]
        assert luz(a, b) > .28, (i, luz(a, b))
        for k in (-13, 13):
            v = (a ^ b.translate((-x, 0, 0)).rotate((0, 0, k)).translate((x, 0, 0))).volume()
            assert v < .3, f"staw {i} nie zgina sie o {k}: {v}"
    out = Manifold()
    for c in czesci:
        out += c
    return out, len(czesci)


def wolne(x, stawy, zapas=2.6):
    """Czy ozdoba w x nie wejdzie na ruchomy staw."""
    return all(x < q - zapas or x > q + 3.7 * s + L + 1.9 + zapas for q, s in stawy)


def sylwetka(pkt):
    """Obrys symetryczny z polowek szerokosci [(x, y)], wygladzony."""
    x, y = np.array(pkt, float).T
    xs = np.linspace(x[0], x[-1], 300)
    t = np.interp(xs, x, y)
    k = np.ones(15) / 15
    t[7:-7] = np.convolve(t, k, "valid")
    return Polygon(np.r_[np.c_[xs, t], np.c_[xs, -t][::-1]]).buffer(-.4).buffer(.8, 8).buffer(-.4)


def oczy(x, y, z, r=1.5):
    return Manifold.sphere(r, 32).translate((x, y, z)) + Manifold.sphere(r, 32).translate((x, -y, z))


def waz():
    t = 9.0
    g = sylwetka([(-104, .8), (-88, 3.2), (-60, 5.6), (-20, 7.6), (40, 7.6), (62, 6.6), (72, 7.4), (84, 9.4), (94, 7.8), (101, 4.2), (103, 2.6)])
    j = [(-78, .78), (-65, .85), (-51, .95), (-36, 1), (-21, 1), (-6, 1), (9, 1), (24, 1), (39, 1), (54, 1), (68, .95)]
    luski = []
    for x in np.arange(-95, 60, 1.0):
        if wolne(x, j, 2.2):
            if luski and x - luski[-1][0] < 5:
                continue
            luski.append((x, poduszka(affinity.translate(affinity.rotate(box(-1.7, -1.7, 1.7, 1.7), 45, origin=(0, 0)), x, 0), t - .5, t + 1.2, 1.0)))
    luski.append((86, oczy(88, 5.0, t - .3, 1.8)))
    jezyk = LineString([(102, 0), (108, 0)]).buffer(1.0).union(LineString([(108, 0), (112, 2.4)]).buffer(.8)).union(LineString([(108, 0), (112, -2.4)]).buffer(.8))
    m, n = ruchomy(g.union(jezyk), j, t, luski)
    return [("waz", m, (0, 0), n)]


def rekin():
    t = 11.0
    g = sylwetka([(-62, 2), (-50, 4), (-30, 9), (0, 14.5), (22, 15), (40, 12), (54, 6.5), (62, 2.4)])
    ogon = Polygon([(-52, 3), (-64, 15), (-73, 21), (-68, 7), (-65, 0), (-68, -7), (-73, -21), (-64, -15), (-52, -3)]).buffer(-.8).buffer(.8, 8)
    pl = unary_union([Polygon([(20, s * 12), (3, s * 31), (-3, s * 32), (3, s * 13)]).buffer(-.8).buffer(.8, 8) for s in (-1, 1)])
    pletwa = Manifold.batch_hull([prism(affinity.scale(Point(8, 0).buffer(1, 32), 9, 1.9), t - 1, t - .9), prism(affinity.scale(Point(0, 0).buffer(1, 32), 1.5, .8), t + 12, t + 12.01)])
    j = [(-46, .85), (-30, 1.05), (-13, 1.2), (30, 1.15)]
    skrz = Manifold()
    for s in (-1, 1):
        for k in range(3):
            skrz += prism(affinity.rotate(box(-.45, -2.6, .45, 2.6), s * 14).buffer(0), t - .4, t + .5).translate((20 - 3 * k, s * 7.4, 0))
    m, n = ruchomy(unary_union([g, ogon, pl]), j, t, [(8, pletwa), (44, oczy(46, 6.2, t - .4, 1.9)), (17, skrz)])
    return [("rekin", m, (0, 0), n)]


def krokodyl():
    t = 9.0
    g = sylwetka([(-86, 1), (-60, 4.2), (-30, 8), (-14, 12.5), (18, 12.5), (30, 9.5), (40, 11.5), (52, 10.5), (62, 6.6), (80, 6.2), (87, 5.0), (90, 3)])
    nogi = []
    for x in (-9, 20):
        for s in (-1, 1):
            nogi.append(LineString([(x, s * 9), (x - 2, s * 19), (x + 1, s * 21)]).buffer(3.0, 12))
            nogi += [LineString([(x + 1, s * 21), (x + 6, s * (21 + q))]).buffer(1.2, 8) for q in (-3.4, 0, 3.4)]
    j = [(-67, .8), (-53, .95), (-38, 1.05), (-22, 1.1), (6, 1.2), (37, 1.1)]
    d = []
    for x in np.arange(-78, 33, 1.0):
        if wolne(x, j) and not (d and x - d[-1][0] < 5.4):
            for y in ((-3.4, 3.4) if x > -28 else (0,)):
                d.append((x, Manifold.cylinder(2.8, 2.3, .5, 4).translate((x, y, t - .2))))
    d += [(46, Manifold.cylinder(2.4, 3.4, 2.6, 32).translate((47, 6, t - .4)) + Manifold.cylinder(2.4, 3.4, 2.6, 32).translate((47, -6, t - .4)) + oczy(48, 6.4, t + 1.9, 2.0)), (84, oczy(85, 2.4, t - .2, 1.3))]
    zeby = unary_union([Polygon([(x - 1.6, s * 5.4), (x + 1.6, s * 5.4), (x, s * 8.8)]) for x in (66, 71, 76, 81) for s in (-1, 1)])
    m, n = ruchomy(unary_union([g, zeby] + nogi), j, t, d)
    return [("krokodyl", m, (0, 0), n)]


def osmiornica():
    t = 8.0
    ram = sylwetka([(-62, 1.2), (-52, 3.4), (-34, 5.4), (-10, 6.6), (0, 6.6)])
    j = [(-46, .72), (-35, .8), (-24, .9)]
    cialo = fazowany(ram, 0, t, 1.0)
    glowa = fazowany(Point(0, 0).buffer(17, 96), 0, t, .8)
    glowa += Manifold.sphere(1, 128).scale((16.4, 16.4, 21)).translate((0, 0, 15)).trim_by_plane((0, 0, 1), t - .5)
    glowa += Manifold.cylinder(9, 16.2, 15.6, 96).translate((0, 0, t - .5))
    for s in (-1, 1):                                                     # oczy i usmiech
        glowa += Manifold.sphere(3.0, 48).translate((14.3, s * 6.0, 19.5)) - Manifold.sphere(1.5, 32).translate((17.3, s * 6.0, 19.9))
    ust = prism(LineString([(5 * np.sin(a), -5 * np.cos(a)) for a in np.linspace(-1, 1, 20)]).buffer(.55, 8), 0, 30).rotate((90, 0, 0)).rotate((0, 0, 90)).translate((0, 0, 17.5))
    glowa -= ust - Manifold.cylinder(60, 14.9, 14.9, 96, True)
    reszta = None
    m, n = ruchomy(ram.union(Point(0, 0).buffer(6)), j, t)
    kaw = m.decompose()
    baza = max(kaw, key=lambda q: q.bounding_box()[3])
    luzne = Manifold()
    for q in kaw:
        if q.bounding_box()[3] < baza.bounding_box()[3] - .1:
            luzne += q
    out = glowa
    for i in range(8):
        out += baza.rotate((0, 0, 22.5 + 45 * i))
    for i in range(8):
        out += luzne.rotate((0, 0, 22.5 + 45 * i))
    return [("osmiornica", out, (0, 0), 1 + 8 * (n - 1))]


PROJEKTY = {f.__name__: f for f in (spinner, zyroskop, przekladnia, sruba, spirala, choinka, waz, rekin, krokodyl, osmiornica,
                                    kulka, baczki, kamien, lancuch, jojo, deskorolka)}
