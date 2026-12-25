"""51-60: czolgi, auta i maszyny. x do przodu, z = 0 na stole."""
from .wspolne import *  # noqa: F403
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent / "czolg-maciek"))
import czolg as C  # noqa: E402

OSK, LO = 2.8, .25                     # promien oski, luz w tunelu


def kolo(r=9.0, sz=8.0, dl=None, bieznik=18):
    """Kolo lezace zewnetrzna strona na stole; dl = dlugosc oski wystajacej z kola (albo gniazdo na wcisk)."""
    m = fazowany(P(0, 0, r, 96), 0, sz, .8)
    if bieznik:
        k = unary_union([przes(box(r - .8, -.75, r + 1, .75), 0, 0, 360 / bieznik * i) for i in range(bieznik)])
        m -= prism(k, -1, sz * .42) + prism(affinity.rotate(k, 180 / bieznik, origin=(0, 0)), sz * .58, sz + 1)
    m -= prism(unary_union([przes(P(r * .5, 0, r * .13, 24), 0, 0, 60 * i) for i in range(6)]), -1, 1.4) + prism(P(0, 0, r * .77).difference(P(0, 0, r * .69)), -1, .8)
    if dl:
        return m + walec(OSK, sz - .1, sz + dl - .8) + walec(OSK, sz + dl - .8, sz + dl, r2=OSK - .6) + walec(OSK + 1.2, sz - .01, sz + .35)
    m -= walec(OSK + .12, sz - min(6.5, sz - 1.4), sz + 4) + walec(OSK + .12, sz - .6, sz + .01, r2=OSK + .7)
    q = OSK - .15 + .5
    return m + suma(walec(.5, 1.2, sz - 1.0, q * np.cos(a), q * np.sin(a), n=24) for a in np.radians((45, 135, 225, 315)))


def tunel(x, z, y=60.0, r=OSK + LO):
    return przod(P(x, z, r).union(Polygon([(x - r * .7, z + r * .71), (x + r * .7, z + r * .71), (x + .6, z + r * 1.25), (x - .6, z + r * 1.25)])), -y, y)


def os_z_kolami(x, z, y, r=9.0, sz=8.0):
    """Do obrazka: komplet kol na osi, wewnetrzna strona kola na |y| = y."""
    return kolo(r, sz, 2 * y + sz - 1.8).rotate((-90, 0, 0)).translate((x, -y - sz, z)) + kolo(r, sz).rotate((90, 0, 0)).translate((x, y + sz, z))


def kola(n, r, sz, y):
    """Czesci: n par kol."""
    out = []
    for i in range(n):
        out += [(f"kolo_z_oska_{i + 1}|wheel_with_axle_{i + 1}", kolo(r, sz, 2 * y + sz - 1.8)), (f"kolo_{i + 1}|wheel_{i + 1}", kolo(r, sz))]
    return out


brim_osie = lambda n: {f"kolo_z_oska_{i + 1}|wheel_with_axle_{i + 1}": BRIM for i in range(n)}
WCISK = ("Przełóż koło z ośką przez nadwozie i wciśnij drugie koło do oporu. Bez kleju. Obwódkę (brim) z kół najpierw oderwij.", "Push the wheel with the axle through the body and press the other wheel on all the way. No glue. Tear the brim off the wheels first.")


def bryla_boczna(g, y, f=1.0):
    """Profil (x, z) wyciagniety w poprzek od -y do y, ze scietymi krawedziami bokow."""
    return fazowany(g, 0, 2 * y, f).transform(XZ).translate((0, y, 0))


@projekt(51, "drugi-czolg", "second-tank", 12, osobne={"lufa|barrel": BRIM, "zatrzask|latch": BRIM}, kam=(-48, 24),
         uz=("Składa się tak samo jak czołg MACIEK: lufa pionowo w wieżyczkę, połóż ją do przodu, postaw wieżyczkę na kadłubie i wciśnij zatrzask, aż kliknie. Wieżyczka obraca się o 360 stopni i klika.", "It assembles like the MACIEK tank: barrel upright into the turret, lay it forward, put the turret on the hull and press the latch in until it clicks. The turret turns 360 degrees and clicks."))
def drugi_czolg():
    st, C.NAPIS = C.NAPIS, "PANCERNIK"
    try:
        h = C.hull()
    finally:
        C.NAPIS = st
    # kanciasta nadbudowa, wysokie fartuchy nad gasienicami, skrzynia z tylu
    nad = przod(Polygon([(-20.5, 9.4), (17.5, 9.4), (17.5, 11.2), (15.2, 13.6), (-20.5, 13.6)]), -11.6, 11.6)
    for s in (-1, 1):
        ob = Polygon([(-19, 6.8), (-17, 4.8), (-9, 4.8), (-8.4, 5.4), (-7.8, 4.8), (1.4, 4.8), (2, 5.4), (2.6, 4.8), (12, 4.8), (16, 8.8), (16, 12.2), (-19, 12.2)])
        for i in range(4):                                                 # fartuch schodzi pod skosem, zeby nie wisial
            a, b = sorted((s * 11.4, s * (12.5 + .25 * i)))
            nad += przod(ob.intersection(box(-30, 4.8 + .3 * i, 30, 40)), a, b)
    st = walec(C.STUDNIA_R + 4.6, 5, 20, C.OBROT_X)
    h = h + (nad - st - klocek(-17.6, -11.4, -5.6, 5.6, 12.8, 20))
    w = C.turret()
    rdz = walec(9.0, -1, 20)
    d = Manifold.batch_hull([prism(box(-17, -8.6, 1, 8.6).buffer(-1.5).buffer(1.5), 0, .1), prism(box(-17, -9.6, 1, 9.6).buffer(-1.5).buffer(1.5), 3.2, 3.3), prism(box(-16.2, -9.0, 0, 9.0).buffer(-1.5).buffer(1.5), 8.9, 9)])
    w = w + (d - rdz) + suma(klocek(-13, -5, min(s * 9, s * 11), max(s * 9, s * 11), 3.2, 6.4) ^ (walec(30, -1, 30)) for s in (-1, 1))
    w += walec(2.6, 8.9, 10.6, -12, 0, r2=2.2, n=8) + klocek(-16.2, -15.4, -7, 7, 8.9, 10)
    w = max(w.decompose(), key=lambda q: q.volume())
    b = C.barrel()
    b += C.along_x(C.barrel_profile(1.95).intersection(box(-9, -C.LUFA_PLASKO, 9, 9)), 24, 33).translate((0, 0, C.LUFA_PLASKO)) + C.along_x(C.barrel_profile(2.7), 31.5, 37).translate((0, 0, C.LUFA_PLASKO))
    b -= klocek(33.2, 34.6, 1.5, 9, -1, 9) + klocek(33.2, 34.6, -9, -1.5, -1, 9)
    z = C.latch()
    wid = h + (w + b.translate((0, 0, -C.LUFA_PLASKO)).rotate((0, -6, 0)).translate((C.OS_X, 0, C.OS_Z))).translate((C.OBROT_X, 0, C.POKLAD)) + C.latch_in_place()
    return [("kadlub|hull", h), ("wiezyczka|turret", w), ("lufa|barrel", b), ("zatrzask|latch", z)], wid


@projekt(52, "transporter-opancerzony", "armoured-carrier", 16, osobne=brim_osie(4), kam=(-50, 24),
         uz=(WCISK[0] + " Wieżyczkę wciśnij kołkiem w dach, obraca się.", WCISK[1] + " Press the turret into the roof by its pin, it turns."))
def transporter():
    X, z, y = (-33, -11.5, 10, 31.5), 5.0, 13.0
    g = Polygon([(-46, 7), (-43, 2.5), (38, 2.5), (52, 13), (50, 15), (30, 21), (-44, 21), (-47, 16)])
    m = przod(g, -y + .6, y - .6)
    m += Manifold.batch_hull([przod(Polygon([(-43.4, 4.6), (41, 4.6), (41, 5), (-43.6, 5)]), -12.3, 12.3), przod(Polygon([(-47, 12), (51, 12), (50, 15), (-46, 15)]), -19.5, 19.5), przod(Polygon([(-43, 21), (28, 21), (28, 21.5), (-43, 21.5)]), -11.5, 11.5)])
    for x in X:
        k = 9.0 * .5 + .6
        r = 10.2
        n = Polygon([(x - r, -1), (x - r, z + k), (x - k, z + r), (x + k, z + r), (x + r, z + k), (x + r, -1)])
        m -= przod(n, y - .5, 40) + przod(n, -40, -y + .5) + tunel(x, z)
    kp = lambda x, y0, a, b: Manifold.batch_hull([prism(affinity.translate(R(a, b, 1.2), x, y0), 21.2, 21.3), prism(affinity.translate(R(a - 1, b - 1, 1), x, y0), 22.9, 23)])
    m += kp(21, 5, 9, 7) + kp(21, -5, 9, 7) + kp(-24, 5.5, 13, 8) + kp(-24, -5.5, 13, 8)
    for s in (-1, 1):
        m += walec(1.8, 0, 2.2, r2=1.5, n=32).rotate((0, 65, 0)).translate((45, s * 12, 16.2))
        m -= suma(walec(1.3, -1, 1.4, n=20).rotate((s * 58, 0, 0)).translate((q, -s * 16.4, 18.2)) for q in (-34, -26, -18))
    m -= walec(3.15, 15, 30, 2, 0)
    w = Manifold.batch_hull([prism(P(0, 0, 8.4, 8), 0, .1), prism(P(-1, 0, 5.6, 8), 6.4, 6.5)])
    lu = Polygon([(-1.6, 1.4), (1.6, 1.4), (1.6, 3.6), (.7, 4.8), (-.7, 4.8), (-1.6, 3.6)])
    w += bok(lu, 4, 20) + bok(Polygon([(-2.2, 1.0), (2.2, 1.0), (2.2, 5.0), (-2.2, 5.0)]), 3, 9)
    w += bok(Polygon([(-1.6, 1.4), (1.6, 1.4), (1.2, .0), (-1.2, 0)]), 3, 20)
    w -= walec(2.35, -1, 4.4)
    pin = walec(2.2, 0, 10.4) + walec(3.0, 0, 5.4) + walec(2.4, 10.3, 10.4)
    wid = m + suma(os_z_kolami(x, z, y, 9, 7) for x in X) + w.translate((2, 0, 21.6))
    return [("nadwozie|body", m), ("wiezyczka|turret", w), ("kolek|pin", pin)] + kola(4, 9, 7, y), wid


def teren(w, d, f, krok=1.0, dol=0.0):
    """Bryla o plaskim spodzie i gorze z = f(x, y)."""
    xs, ys = np.arange(-w / 2, w / 2 + .01, krok), np.arange(-d / 2, d / 2 + .01, krok)
    X, Y = np.meshgrid(xs, ys, indexing="ij")
    Z = np.maximum(f(X, Y), dol + .8)
    n, k = X.shape
    v = np.r_[np.c_[X.ravel(), Y.ravel(), Z.ravel()], np.c_[X.ravel(), Y.ravel(), np.full(n * k, dol)]].astype(np.float32)
    i = np.arange(n * k).reshape(n, k)
    a, b, c, e = i[:-1, :-1].ravel(), i[1:, :-1].ravel(), i[1:, 1:].ravel(), i[:-1, 1:].ravel()
    N = n * k
    t = [np.c_[a, b, c], np.c_[a, c, e], np.c_[a, c, b] + N, np.c_[a, e, c] + N]
    for r, odw in ((i[:, 0], 0), (i[-1, :], 0), (i[::-1, -1], 0), (i[0, ::-1], 0)):
        p, q = r[:-1], r[1:]
        t += [np.c_[p + N, q + N, q], np.c_[p + N, q, p]]
    from manifold3d import Mesh
    m = Manifold(Mesh(v, np.concatenate(t).astype(np.uint32)))
    assert m.volume() > 0, m.status()
    return m


@projekt(53, "okop-pod-czolg", "tank-diorama", 16, kam=(-55, 34),
         uz=("Na środku jest równa droga szerokości 27 mm, więc stanie na niej każdy z czołgów z tego repo.", "There is a level road, 27 mm wide, in the middle, so any of the tanks from this repo can stand on it."))
def okop():
    rng = np.random.default_rng(7)
    fal = [(rng.uniform(.05, .32) * np.cos(a), rng.uniform(.05, .32) * np.sin(a), rng.uniform(0, 6.3), rng.uniform(.25, .9)) for a in rng.uniform(0, 6.3, 26)]
    leje = [(-41, 30, 9, 3.6), (38, -30, 11, 4.2), (44, 27, 6, 2.6), (-12, 33, 5, 2.2)]

    def f(X, Y):
        z = 6.5 + sum(h * np.sin(a * X + b * Y + p) for a, b, p, h in fal)
        z += 3.5 * np.exp(-((X + 38) ** 2 + (Y + 26) ** 2) / 300) + 2.6 * np.exp(-((X - 8) ** 2 + (Y - 30) ** 2) / 420)
        dr = np.abs(Y + 3 * np.sin(X / 26))
        t = np.clip((dr - 14.5) / 7, 0, 1)
        z = 5.0 * (1 - t) + z * t
        for s in (-1, 1):                                                  # koleiny
            z -= .7 * np.exp(-((dr - 9.7) / 1.9) ** 4) * (s > 0) * (.75 + .25 * np.sign(np.sin(X * 2.4)))
        for x, y, r, g in leje:
            q = np.hypot(X - x, Y - y) / r
            z += np.where(q < 1, -g * (1 - q ** 2), 1.3 * np.exp(-((q - 1.12) / .22) ** 2))
        ok = np.abs(Y + 31 + 2.5 * np.sin(X / 9)) / 2.6                     # okop
        z -= np.where((np.abs(X + 6) < 26), 3.4 * np.clip(1.5 - ok, 0, 1), 0)
        return z
    m = teren(118, 78, f, .7)
    rog = fazowany(R(116, 76, 7), 0, 30, .8)
    m = m ^ rog
    for x, y, k in ((22, 31, 10), (30, 34, -20), (-52, 6, 70)):            # zapory przeciwczolgowe i pniaki
        m += Manifold.batch_hull([prism(przes(R(7, 7, .5), x, y, k), 2, 3), prism(przes(R(1.6, 1.6, .3), x, y, k), 15, 15.2)])
    for i in range(7):
        x = -29 + 7.6 * i
        m += walec(1.5, 3, 11.5, x, -24.4 + 2.5 * np.sin(x / 9) * -1, r2=1.1, n=8)
    return [("okop|diorama", m)]


@projekt(54, "sportowe-auto-z-lat-70", "70s-sports-car", 12, osobne=brim_osie(2), kam=(-48, 24), uz=WCISK)
def sportowe():
    z, y, X = 5.2, 13.6, (-29, 29)
    g = Polygon([(-49, 5), (-47, 2.4), (45, 2.4), (52, 5.4), (52.5, 7.2), (24, 14.4), (-46, 17.2), (-50, 14)])
    m = Manifold.batch_hull([przod(g, -20, 20), przod(Polygon([(-49, 5), (52, 5), (51, 7), (-48, 9)]), -21.4, 21.4)])
    kab = Manifold.batch_hull([prism(box(-30, -18.6, 26, 18.6), 13.5, 13.6), prism(box(-19, -13.4, 3, 13.4).buffer(-1.5).buffer(1.5), 24.4, 24.5), prism(box(-17, -12, 1, 12), 25.1, 25.2)])
    m += kab
    pop = lambda q, h0, h1: q.trim_by_plane((0, 0, 1), h0).trim_by_plane((0, 0, -1), -h1)
    skor = Manifold.batch_hull([prism(box(-29, -17.7, 25, 17.7), 13.5, 13.6), prism(box(-18.2, -12.5, 2.2, 12.5).buffer(-1.2).buffer(1.2), 24.4, 24.5)])
    szy = pop(kab.scale((1.02, 1.02, 1)) - skor, 15.4, 23.2)               # szyby cofniete o grubosc skorupy
    szy -= klocek(-60, 60, -30, 30, 0, 40) ^ (klocek(-9.6, -7.8, -30, 30, 0, 40) + przod(Polygon([(12.4, 13), (14.6, 13), (3.0, 25), (1.0, 25)]), -30, 30) + przod(Polygon([(-24.4, 13), (-22, 13), (-16.4, 25), (-18.6, 25)]), -30, 30))
    m -= szy
    for x in X:
        k, r = 10.6 * .5, 10.6
        n = Polygon([(x - r, -1), (x - r, z + k), (x - k, z + r), (x + k, z + r), (x + r, z + k), (x + r, -1)])
        m += przod(n.buffer(1.7).intersection(box(-90, 2.4, 90, 40)), -22.4, -19) + przod(n.buffer(1.7).intersection(box(-90, 2.4, 90, 40)), 19, 22.4)
        m -= przod(n, y - .6, 40) + przod(n, -40, -y + .6) + tunel(x, z)
    for i in range(6):                                                     # zaluzje na klapie silnika
        m += przod(Polygon([(-46 + 3.4 * i, 15), (-43.4 + 3.4 * i, 15), (-43.4 + 3.4 * i, 17.4), (-46 + 3.4 * i, 18.6)]), -11, 11)
    for s in (-1, 1):
        m -= klocek(49.6, 60, min(s * 9, s * 17), max(s * 9, s * 17), 5.6, 6.8) + klocek(-60, -48.4, min(s * 8, s * 18), max(s * 8, s * 18), 10.2, 13)
        m += przod(Polygon([(-49, 14), (-43, 14), (-46, 24), (-51, 24)]), min(s * 14, s * 15.8), max(s * 14, s * 15.8))
        m -= przod(Polygon([(-7, 8.5), (3, 8.5), (3, 11), (-5, 11)]), min(s * 20.4, s * 30), max(s * 20.4, s * 30))
    m += przod(Polygon([(-54, 22.6), (-43, 22.6), (-43, 23.8), (-55, 25.2)]), -17, 17) + przod(Polygon([(-49, 14), (-43, 14), (-46, 24), (-51, 24)]), -.9, .9)
    return [("nadwozie|body", m)] + kola(2, 9, 8, y), m + suma(os_z_kolami(x, z, y) for x in X)


@projekt(55, "auto-na-gumke", "rubber-band-car", 20, osobne=brim_osie(2), kam=(-50, 34),
         uz=(WCISK[0] + " Gumkę recepturkę zaczep o hak z przodu, drugi koniec o ząbek na tylnej osi. Zakręć tylnymi kołami do tyłu, postaw i puść.", WCISK[1] + " Loop a rubber band over the hook at the front and its other end over the peg on the rear axle. Wind the rear wheels backwards, put it down and let go."))
def gumka():
    y = 21.0
    g = gladko(Polygon([(-58, -20), (50, -20), (58, -10), (58, 10), (50, 20), (-58, 20)]), 3)
    okno = gladko(box(-52, -11, 36, 11), 3)
    m = fazowany(g, 0, 4, .8) - prism(okno, -1, 9)
    m -= prism(siatka(box(-34, 11.5, 30, 20), 11, 2.2, 1, 1.4).union(siatka(box(-34, -20, 30, -11.5), 11, 2.2, 1, 1.4)), -1, 9)
    X = (-44, 42)
    for x in X:
        for s in (-1, 1):
            b = przod(Polygon([(x - 7, 0), (x + 7, 0), (x + 5, 11.5), (x - 5, 11.5)]).buffer(0), min(s * 13, s * 20), max(s * 13, s * 20))
            m += b
        m -= tunel(x, 6)
    m += klocek(33, 40, -11.4, 11.4, 0, 4) + walec(2.6, 3.9, 9, 36.5, 0) + walec(2.6, 7.6, 9, 36.5, 0, r2=4.0)
    m += przod(Polygon([(-14, 3.9), (22, 3.9), (12, 12), (-4, 14)]), -14, -11.4) + przod(Polygon([(-14, 3.9), (22, 3.9), (12, 12), (-4, 14)]), 11.4, 14)
    r1, sz = 15.0, 7.0
    oska = lambda r, zab: kolo(r, sz, 2 * y + sz - 1.8, 0) + (klocek(-1.3, 1.3, 0, 5.4, sz + y - 2, sz + y + 2) if zab else Manifold())
    par = lambda r, x, z, zab: oska(r, zab).rotate((-90, 0, 0)).translate((x, -y - sz, z)) + kolo(r, sz, None, 0).rotate((90, 0, 0)).translate((x, y + sz, z))
    wid = m + par(r1, X[0], 6, True) + par(10.5, X[1], 6, False)
    # zabek na osi musi przejsc przez tunel: rowek w dol
    for s in (-1, 1):
        m -= klocek(X[0] - 1.7, X[0] + 1.7, min(s * 12, s * 21), max(s * 12, s * 21), -1, 6)
    return [("rama|frame", m), ("kolo_z_oska_1|wheel_with_axle_1", oska(r1, True)), ("kolo_1|wheel_1", kolo(r1, sz, None, 0)), ("kolo_z_oska_2|wheel_with_axle_2", oska(10.5, False)), ("kolo_2|wheel_2", kolo(10.5, sz, None, 0))], wid


@projekt(56, "mysliwiec", "fighter-jet", 16, kam=(-125, 38),
         uz=("Skrzydła drukują się od razu na zawiasach. Za pierwszym razem poruszaj nimi delikatnie, aż puszczą. Potem składają się do tyłu.", "The wings print on their hinges. Move them gently the first time until they break free. Then they fold back."))
def mysliwiec():
    import fidgety as F
    t = 9.0
    kad = gladko(Polygon([(-52, 7), (-50, 11), (-8, 12), (14, 11), (30, 6), (58, 1.4), (58, -1.4), (30, -6), (14, -11), (-8, -12), (-50, -11), (-52, -7)]), 1)
    st = unary_union([Polygon([(-34, s * 9), (-46, s * 27), (-55, s * 27), (-52, s * 9)]) for s in (-1, 1)])
    m = fazowany(kad, 0, t, 1.6) + fazowany(gladko(kad.intersection(box(-60, -30, -30, 30)).union(st), .8), 0, 3.2, .7)
    m += Manifold.batch_hull([prism(affinity.translate(affinity.scale(P(0, 0, 1), 15, 5.2), 16, 0), t - 2, t - 1.9), prism(affinity.translate(affinity.scale(P(0, 0, 1), 7, 1.8), 14, 0), t + 5, t + 5.1)])
    m += przod(Polygon([(-8, t - 1), (-24, t + 2.4), (-52, t + 2.4), (-52, t - 1)]), -4.5, 4.5)
    for s in (-1, 1):
        m += przod(Polygon([(-28, t - 1), (-42, t + 14), (-52, t + 14), (-50, t - 1)]), s * 7 - .9, s * 7 + .9)
        m -= walec(3.43, -1, 5, n=48).rotate((0, 90, 0)).translate((-56, s * 5.63, 4.41))
        m += walec(2.37, 0, 3, n=48).rotate((0, 90, 0)).translate((-52.53, s * 5.63, 4.41))
    # zawiasy skrzydel: beczka w gniezdzie, plaszczyzna z = 0..tz
    tz, L = 5.0, .4
    out = Manifold()
    for s in (-1, 1):
        px, py = -2.0, s * 14.0
        r = 5.6
        b = obrot([(0, 0), (r - 1, 0), (r, tz / 2), (r - 1, tz), (0, tz)], 64)
        d = obrot([(0, -1), (r - 1 + L + .25, -1), (r - 1 + L + .25, 0), (r - 1 + L, .3), (r + L, tz / 2), (r - 1 + L, tz), (r - 1 + L, tz + 20), (0, tz + 20)], 64)
        skr = Polygon([(-4.2, 0), (4.2, 0), (5, 14), (-10, 52), (-18, 52), (-12, 10)])
        skr = affinity.scale(gladko(skr, .8), 1, s, origin=(0, 0))
        w = b + (fazowany(skr, 0, 3.4, .7) - walec(r - 1.2, -1, 9))
        gn = P(px, py, r + L + 2.4)
        m += fazowany(gn.union(box(px - 8, min(0, py), px + 8, max(0, py))), 0, tz + .8, .8)
        kat = unary_union([affinity.rotate(skr.buffer(.45), k * s, origin=(0, 0)) for k in range(0, 45, 3)])
        m -= d.translate((px, py, 0)) + prism(affinity.translate(kat, px, py).difference(P(px, py, 2)), -1, 30) ^ klocek(-90, 90, min(s * 6.5, s * 90), max(s * 6.5, s * 90), -1, 30)
        out += w.translate((px, py, 0))
    m = max(m.decompose(), key=lambda q: q.volume())
    assert luz(m, out) > .25, luz(m, out)
    return [("mysliwiec|jet", m + out, 3)]


@projekt(57, "smiglowiec", "helicopter", 16, osobne={"os_wirnika|rotor_shaft": BRIM, "os_smigla|tail_shaft": BRIM}, kam=(-55, 22),
         uz=("Wciśnij ogon w gniazdo z tyłu kadłuba. Płozy wciśnij w rowki od spodu, a wirnik nałóż na ośkę i wciśnij ją w dach. Kręci się od dmuchnięcia.", "Press the tail into the socket at the back of the body. Press the skids into the slots underneath, put the rotor on its shaft and press it into the roof. It spins when you blow on it."))
def smiglowiec():
    y = 10.5
    g = gladko(unary_union([affinity.translate(affinity.scale(P(0, 0, 1), 25, 14.5), 8, 0), box(-22, -2, 8, 14), Polygon([(-14, 13.4), (-14, 1), (-74, 8.4), (-74, 13)]), Polygon([(-66, 9), (-76, 27), (-83, 27), (-78, 9)]), box(-14, 12, 12, 18.5).buffer(-2).buffer(2)]), 1.4)
    g = g.intersection(box(-90, -12.4, 40, 40))
    k = fazowany(g.intersection(box(-19, -40, 60, 60)), 0, 2 * y, 3.0)
    k -= klocek(-30, -7.8, 3.85, 10.15, y - 3.15, y + 3.15)                # gniazdo na ogon
    og = fazowany(gladko(g.intersection(box(-90, -40, -19.2, 60)), .5), 0, 9, 1.0) + klocek(-20, -8, 4, 10, 0, 6)
    og -= walec(1.75, -1, 20, -77.5, 22)
    szy = gladko(g.buffer(-2.6).intersection(Polygon([(12, -1.4), (60, -5), (60, 40), (9, 40)])), 1)
    drz = gladko(box(-9, -8, 6, 9.6), 1)
    ob = lambda q: q.difference(q.buffer(-.6))                             # same obrysy, bo wglebiona szyba wisialaby przy druku na boku
    for a, b in ((-1, .7), (2 * y - .7, 30)):
        k -= prism(ob(szy).union(ob(drz)), a, b)
    m = k.transform(XZ).translate((0, y, 12.4))
    m -= walec(1.75, 20, 60, -1, 0)
    for x in (-6, 16):
        m -= klocek(x - 2.1, x + 2.1, -7.6, 7.6, -1, 4)
    pl = Polygon([(-8, 0), (-8, 3.4), (-14.5, -6.6), (-17.6, -6.6), (-17.6, -10.2), (-11.6, -10.2), (-6.6, -2), (6.6, -2), (11.6, -10.2), (17.6, -10.2), (17.6, -6.6), (14.5, -6.6), (8, 3.4), (7.4, 3.6), (-7.4, 3.6)])
    noga = prism(gladko(pl.difference(box(-16.2, -11, -13, -8.2)).difference(box(13, -11, 16.2, -8.2)), .3), 0, 4)
    ploza = fazowany(LineString([(-26, 0), (30, 0), (36, 5)]).buffer(1.5, 12), 0, 3.0, .4)
    n = 4
    w = unary_union([P(0, 0, 6)] + [przes(box(-3, 0, 3, 52).buffer(-1).buffer(1), 0, 0, 360 / n * i) for i in range(n)])
    w = fazowany(w, 0, 2.0, .4) + walec(6, 1.9, 5, r2=4.4)
    w -= walec(2.0, -1, 9)
    os = walec(3.6, 0, 1.4) + walec(1.55, 1.3, 14.4) + walec(1.72, 8.6, 14)
    s = fazowany(unary_union([P(0, 0, 3)] + [przes(box(-1.5, 0, 1.5, 12).buffer(-.5).buffer(.5), 0, 0, 90 * i) for i in range(4)]), 0, 1.8, .3) - walec(2.0, -1, 5)
    so = walec(3.0, 0, 1.2) + walec(1.55, 1.1, 10.4) + walec(1.72, 4.6, 10)
    wid = m + og.transform(XZ).translate((0, 3, 12.4)) + w.translate((-1, 0, 31.4)) + os.rotate((180, 0, 0)).translate((-1, 0, 38.2)) + s.rotate((90, 0, 0)).translate((-77.5, -6.2, 34.4))
    for x in (-6, 16):
        wid += noga.transform(np.array([[0, 0, 1, x - 2], [1, 0, 0, 0], [0, 1, 0, 0]], float))
    for q in (-1, 1):
        wid += ploza.transform(XZ).translate((4, q * 14.6 + 1.5, -9.6))
    return [("kadlub|body", m.translate((0, 0, -12.4)).rotate((-90, 0, 0))), ("ogon|tail", og), ("wirnik|rotor", w), ("os_wirnika|rotor_shaft", os), ("smiglo|tail_rotor", s), ("os_smigla|tail_shaft", so),
            ("noga_1|leg_1", noga), ("noga_2|leg_2", noga), ("ploza_1|skid_1", ploza), ("ploza_2|skid_2", ploza)], wid


@projekt(58, "ciezarowka-z-naczepa", "truck-and-trailer", 16, osobne=brim_osie(4), kam=(-52, 22),
         uz=(WCISK[0] + " Naczepa ma z przodu kołek, który wchodzi w siodło ciągnika, więc odpina się i skręca.", WCISK[1] + " The trailer has a pin at the front that drops into the tractor, so it unhooks and steers."))
def ciezarowka():
    z, y, r, sz = 5.6, 11.0, 7.6, 6.4
    wn = lambda x: (lambda k, q: Polygon([(x - q, -1), (x - q, z + k), (x - k, z + q), (x + k, z + q), (x + q, z + k), (x + q, -1)]))(4.6, 9.0)

    def kolka(m, X):
        for x in X:
            m -= przod(wn(x), y - .6, 40) + przod(wn(x), -40, -y + .6) + tunel(x, z)
        return m
    c = klocek(-36, 34, -11, 11, 3, 12)
    kab = Manifold.batch_hull([przod(Polygon([(4, 3), (35, 3), (35, 24), (31, 38), (4, 40)]), -18, 18), przod(Polygon([(5, 4), (36, 4), (36, 23), (30, 41), (5, 42)]), -16, 16)])
    sz1 = przod(gladko(Polygon([(16, 23), (32.6, 23), (29.4, 35), (16, 35)]), 1), 17.2, 30) + przod(gladko(Polygon([(16, 23), (32.6, 23), (29.4, 35), (16, 35)]), 1), -30, -17.2)
    prz = prism(box(-14, 0, 14, 12).buffer(-1).buffer(1), -.9, 9).transform(np.array([[0, -np.sin(np.radians(18.4)), np.cos(np.radians(18.4)), 35.65], [1, 0, 0, 0], [0, np.cos(np.radians(18.4)), np.sin(np.radians(18.4)), 24.6]], float))
    c += kab - sz1 - prz
    for i in range(5):
        c -= klocek(35, 40, -11, 11, 8.6 + 2.6 * i, 9.9 + 2.6 * i)
    c += klocek(34, 38.4, -18, 18, 3, 6.6)
    for s in (-1, 1):
        c += walec(1.7, 11, 43, 1.4, s * 13.5, n=32) + klocek(-1.0, 5, min(s * 11.6, s * 15.4), max(s * 11.6, s * 15.4), 3, 12)
        c += klocek(-14, 0, min(s * 9, s * 15.6), max(s * 9, s * 15.6), 3, 9.6)
        c -= klocek(37, 40, min(s * 12, s * 16), max(s * 12, s * 16), 7.4, 10)
    c = kolka(c, (20, -25))
    c -= walec(3.3, 5.4, 20, -20, 0) + Manifold.batch_hull([prism(P(-20, 0, 3.3), 11, 11.1), prism(P(-20, 0, 5), 12.1, 12.2)])
    L = 118
    k = fazowany(box(0, -18, L, 18).buffer(-1.5).buffer(1.5), 0, 40, 1.2)
    for s in (-1, 1):
        for i in range(13):
            x = 7 + 8.6 * i
            k -= klocek(x, x + 3.4, min(s * 17.3, s * 30), max(s * 17.3, s * 30), 4, 36)
    k -= klocek(L - .7, L + 5, -.4, .4, 3, 37) + klocek(L - .7, L + 5, 3, 4.2, 6, 34) + klocek(L - .7, L + 5, -4.2, -3, 6, 34)
    n = k.translate((0, 0, 13)) + klocek(L - 60, L - 4, -10.4, 10.4, 2.6, 13.1)
    X2 = (12, 29)                                                          # osie naczepy od tylu
    for x in X2:
        n -= przod(wn(L - x), y - .6, 40).trim_by_plane((0, 0, -1), -13) + przod(wn(L - x), -40, -y + .6).trim_by_plane((0, 0, -1), -13) + tunel(L - x, z)
    n = n.translate((-L, 0, 0)).rotate((0, 0, 180))                         # przod naczepy w x = 0, tyl w -L... obrot: przod w +x
    b = n.bounding_box()
    n = n.translate((-b[3], 0, 0))                                         # przednia sciana w x = 0
    n -= walec(3.15, 13 - .1, 21, -13, 0)
    kol = walec(3.05, 0, 14.2) + walec(3.05, 14.1, 14.8, r2=2.5)
    wid = c + suma(os_z_kolami(x, z, y, r, sz) for x in (20, -25)) + (n + suma(os_z_kolami(-L + x, z, y, r, sz) for x in X2)).translate((-7, 0, 0))
    druk = n.rotate((180, 0, 0))                                           # naczepa drukuje sie dachem do stolu
    return [("ciagnik|tractor", c), ("naczepa|trailer", druk), ("kolek|pin", kol)] + kola(4, r, sz, y), wid


@projekt(59, "koparka", "excavator", 16, kam=(-40, 24),
         uz=("Wciśnij kołki po kolei: łyżka, ramię, wysięgnik, na końcu kabina w podwozie. Zawiasy chodzą ciasno, więc ramię zostaje tam, gdzie je ustawisz.", "Press the pins in one by one: bucket, arm, boom, and finally the cab into the tracks. The hinges are stiff, so the arm stays where you put it."))
def koparka():
    gas = LineString([(-19, 7), (19, 7)]).buffer(7, 24)
    g1 = fazowany(gas, 0, 11, .8)
    for i in range(34):
        q = gas.exterior.interpolate(i / 34, normalized=True)
        if q.y > 1.5 or abs(q.x) < 17:                                     # bez rowka tam, gdzie luk odrywa sie od stolu
            g1 -= prism(P(q.x, q.y, .8, 8), -1, 12)
    g1 -= prism(unary_union([P(x, 7, 4.2).difference(P(x, 7, 1.6)) for x in (-19, 19)] + [P(x, 5.4, 2.3).difference(P(x, 5.4, 1)) for x in (-9, 0, 9)]), -1, 1.0)
    prawa = g1.transform(XZ)
    m = prawa.translate((0, -11, 0)) + prawa.translate((0, -11, 0)).mirror((0, 1, 0))
    m += przod(Polygon([(-13, 4), (-9, 0.0), (9, 0.0), (13, 4), (13, 12), (-13, 12)]), -11.5, 11.5) + walec(10.63, 11.9, 15) - walec(3.2, 3, 30)
    # kabina i silnik
    k = fazowany(gladko(Polygon([(-27, -17), (14, -17), (17, -13), (17, 13), (14, 17), (-27, 17), (-30, 8), (-30, -8)]), 1.5), 0, 6, .8)
    k += Manifold.batch_hull([prism(box(-29, -16, 0, 16).intersection(Polygon([(-29, -8), (-26, -16), (0, -16), (0, 16), (-26, 16), (-29, 8)])), 5.9, 6), prism(box(-26, -13, -2, 13), 17, 17.1)])
    kb = Manifold.batch_hull([prism(box(-3, 3.2, 16.5, 16.4), 5.9, 6), prism(box(-3, 3.2, 17, 16.4), 14, 14.1), prism(box(-2, 4, 11.5, 15.6), 28, 28.1)])
    kb -= przod(gladko(Polygon([(0, 14.6), (14.6, 14.6), (10.6, 26), (0, 26)]), .8), 15.4, 30)
    k += kb
    for i in range(5):
        k -= klocek(-23 + 4 * i, -21 + 4 * i, -9, 9, 16.3, 20)
    k += walec(1.8, 15, 23, -20, -10.5, n=32)
    # ucho wysiegnika obok kabiny
    for a, b in ((-1.0, 1.6), (-10.4, -7.8)):
        k += przod(gladko(Polygon([(2, 5), (17, 5), (17, 10), (12.4, 17), (7.4, 17), (2, 10)]), 1), a, b)
    k -= przod(P(10, 12, 2.0, 32), -30, 30) ^ klocek(0, 30, -12, 2.6, 0, 30)
    k -= walec(2.35, -1, 4.6)
    t = 6.4
    pr = lambda g: fazowany(gladko(g, .8), 0, t, .7)
    o = lambda g, *L: g.difference(unary_union([P(x, y, 2.0, 32) for x, y in L]))
    wys = pr(o(LineString([(0, 0), (22, 30), (52, 38)]).buffer(4.4, 16).union(LineString([(14, 20), (30, 34)]).buffer(6)), (0, 0), (52, 38)))
    # ramie: widelki na obu koncach robi grubosc: srodek pelny, konce wziete w policzki
    r2 = gladko(LineString([(0, 0), (0, -40)]).buffer(4.0, 16).union(Polygon([(-4, 0), (4, 0), (4, -34), (-4, -34)])).union(P(0, 7, 3.6)), 1)
    blacha = lambda: fazowany(o(r2, (0, 0), (0, -40)), 0, 2.4, .4)
    lyz = gladko(Polygon([(-3, 5), (5, 5), (5, -3), (12, -14), (9, -20), (-6, -17), (-9, -6)]), 1.2)
    ly = fazowany(o(lyz, (0, 0)), 0, 17, .7) - (prism(gladko(Polygon([(2, -4), (20, -22), (20, 10), (9.4, 10), (2.6, 0)]).difference(P(0, 0, 4.6)), .8).union(Polygon([(-3, -7), (8, -6), (9.4, -14), (7, -17.4), (-3, -15)])), 2, 15))
    ly -= prism(P(0, 0, 60), 5.1, 11.9) ^ prism(P(0, 0, 5.4).union(box(-6, 0, 6, 9)), 0, 30)
    kl = lambda dl: walec(3.1, 0, 1.4) + walec(1.95, 1.3, 1.3 + dl) + walec(2.1, 1.2 + dl - 2.4, 1.2 + dl - .5) + walec(2.1, 1.2 + dl - .5, 1.3 + dl, r2=1.5)
    os = walec(3.05, 0, 8.0) + walec(2.2, 0, 12.2) + walec(3.05, 0, .01)
    M = lambda q, x, z, k, y: q.rotate((0, 0, k)).transform(XZ).translate((x, y, z))
    zk, ka = 15.2, 8
    c, s_ = np.cos(np.radians(ka)), np.sin(np.radians(ka))
    ex, ez = 10 + 52 * c - 38 * s_, zk + 12 + 52 * s_ + 38 * c
    wid = m + k.translate((0, 0, zk)) + M(wys, 10, zk + 12, ka, -1.2) + M(blacha(), ex, ez, 14, 1.4) + M(blacha(), ex, ez, 14, -7.8)
    lx, lz = ex + 40 * np.sin(np.radians(14)), ez - 40 * np.cos(np.radians(14))
    wid += M(ly, lx, lz, 20, 4.1)
    return [("podwozie|tracks", m), ("kabina|cab", k), ("wysiegnik|boom", wys), ("ramie_1|arm_1", blacha()), ("ramie_2|arm_2", blacha()), ("lyzka|bucket", ly.rotate((0, 0, 74.7)).transform(XZ)), ("os_kabiny|cab_pin", os),
            ("kolek_1|pin_1", kl(12.8)), ("kolek_2|pin_2", kl(12.2)), ("kolek_3|pin_3", kl(12.2))], wid


@projekt(60, "podest-pod-auta", "display-steps", 20, kam=(-52, 26),
         uz=("Dwa stopnie 170 x 76 mm, w sam raz na auta z klocków do 16 cm długości. Boki wciskasz w szczeliny półek, bez kleju.", "Two steps, 170 x 76 mm each, right for brick cars up to 16 cm long. The sides press into the slots of the shelves, no glue."))
def podest_auta():
    g = Polygon([(0, 0), (154, 0), (154, 60), (78, 60), (78, 25), (0, 25)])
    for i in range(2):
        x, z = 78 * i, 25 + 35 * i
        g = g.union(box(x + 12, z - 1, x + 26, z + 2.4)).union(box(x + 50, z - 1, x + 64, z + 2.4))
    b = prism(g.difference(siatka(g, 22, 4.2, 1.2, 6)), 0, 2.6)
    p = R(170, 76, 6)
    wolne = unary_union([box(s * 72 - 6, -40, s * 72 + 6, 40) for s in (-1, 1)])
    pol = prism(p.difference(siatka(p, 17, 3, 1.1, 5).difference(wolne)), 0, 2.4) + klocek(-79, 79, -38, -36, 0, 5.4)
    for s in (-1, 1):
        for y0 in (-26, 12):
            pol -= klocek(s * 72 - 1.4, s * 72 + 1.4, y0 - .15, y0 + 14.15, -1, 9)
    A = np.array([[0, 0, 1, 0], [1, 0, 0, 0], [0, 1, 0, 0]], float)
    wid = suma(b.transform(A).translate((s * 72 - 1.3, 0, 0)) for s in (-1, 1)) + suma(pol.translate((0, 38 + 78 * i, 25 + 35 * i)) for i in range(2))
    return [("bok_1|side_1", b), ("bok_2|side_2", b), ("polka_1|shelf_1", pol), ("polka_2|shelf_2", pol)], wid
