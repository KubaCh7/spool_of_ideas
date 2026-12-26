"""Pojazdy, statki i samoloty: 951-975. x = przod, spod na stole."""
from .podpieranie import podparte
from .domowe import *  # noqa: F403
from .mechanizmy import oska
from .pojazdy import brim_osie, bryla_boczna, kola, os_z_kolami, tunel

ZM = {**TYL, "wall_loops": "4"}
LEKKI = {**TYL, "wall_loops": "3", "sparse_infill_density": "10%"}
MALE = (" Małe części, nie dla dzieci do 3 lat.", " Small parts, not for children under 3.")
KOL = (" Koła wciskasz na ośki przez nadwozie.", " Push the wheels onto the axles through the body.")
N = lambda t, h, w, x=0.0, y=0.0, k=0.0: przes(zmiesc(t, h, w), x, y, k)
WY = np.array([[0, 0, 1, 0], [1, 0, 0, 0], [0, 1, 0, 0]], float)


def jedz(m, X, y=13.6, r=9.0, sz=8.0, z=5.2, wneka=True):
    """Wycina nadkola i tunele na osie; zwraca (nadwozie, czesci kol, kola do widoku)."""
    q = r + 1.6
    for x in X:
        n = Polygon([(x - q, -1), (x - q, z + q * .5), (x - q * .5, z + q), (x + q * .5, z + q), (x + q, z + q * .5), (x + q, -1)])
        if wneka:
            m -= przod(n, y - .6, 90) + przod(n, -90, -y + .6)
        m -= tunel(x, z)
    return m, kola(len(X), r, sz, y), suma(os_z_kolami(x, z, y, r, sz) for x in X)


def okna(L, y0, gl=1.2):
    """Wglebione szyby po obu bokach: L = wielokaty (x, z)."""
    g = gladko(unary_union(L), .6)
    return przod(g, y0 - gl, y0 + 9) + przod(g, -y0 - 9, -y0 + gl)


def _koj(nr, os_):
    return dict(osobne=brim_osie(os_))


# ---------- kolej ----------
def _kolo_kol(r=9.0, pin=0.0):
    """Kolo kolejowe z obrzezem, z czopem korbowodu (pin = promien wykorbienia)."""
    m = obrot([(0, 0), (r + 1.6, 0), (r + 1.6, 1.4), (r, 2.2), (r, 6), (0, 6)], 72) - walec(2.93, -1, 5, n=8)
    m -= suma(prism(przes(P(r * .58, 0, r * .16, 16), 0, 0, k), 4.6, 9) for k in range(30, 390, 60)) if not pin else Manifold()
    return m + (oska(2.4, pin, 0, 5.9, 1.9) if pin else Manifold())


def _zderzak(m, x, s):
    return m


@dom(951, "Parowóz 15 cm: korbowody ruszają się razem z kołami. Trzy osie, sześć kół." + MALE[0], "A 15 cm steam engine whose rods move with the wheels. Three axles, six wheels." + MALE[1], kam=(-58, 24), zmiany=LEKKI)
def lokomotywa():
    X, zo, y = (-26, 0, 26), 5.0, 14.0
    m = klocek(-62, 58, -13, 13, 0, 13)
    ko = Manifold.batch_hull([bok(P(0, 30, 13.4, 64), -30, 52), klocek(-30, 52, -7, 7, 12.8, 13)])
    m += ko + bok(P(0, 30, 11.6, 64), 51.9, 56)
    m += Manifold.batch_hull([klocek(-62, -30, -17, 17, 14, 15), klocek(-62, -30, -13, 13, 10, 11)]) + klocek(-62, -30, -17, 17, 14.9, 52) - klocek(-59, -33, -14, 14, 26, 60) - klocek(-70, -60, -10, 10, 26, 60)
    m -= przod(gladko(Polygon([(-56, 32), (-36, 32), (-36, 42), (-46, 50), (-56, 42)]), 1), -40, 40)
    m += walec(4.6, 40, 58, 40, 0, r2=6.6, n=48) - walec(3.4, 50, 70, 40, 0, n=32) + walec(5.6, 40, 47, 10, 0, r2=4, n=48) + Manifold.sphere(4, 24).translate((10, 0, 47)) + walec(3.2, 40, 47, -14, 0, r2=2, n=32)
    m += Manifold.batch_hull([klocek(57, 58, -13, 13, 0, 9), klocek(66, 67, -2, 2, 0, 2)])
    m -= suma(tunel(x, zo) for x in X) + klocek(-70, -57, -1.8, 1.8, -1, 5)
    da = fazowany(R(38, 42, 3), 0, 3, .8) + prism(R(25.4, 27.4, 1).difference(R(21, 23, 1)), 2.9, 6)
    k = _kolo_kol(9.0, 5.0)
    o = drazek(2 * y + 8.6, 2.9)
    kb = prism(gladko(unary_union([box(-26, -2.2, 26, 2.2)] + [P(x, 0, 3.8) for x in X]), .5).difference(unary_union([P(x, 0, 2.12) for x in X])), 0, 2.4)
    f = np.radians(-50)
    w = m + da.rotate((180, 0, 0)).translate((-46, 0, 55))
    for s in (-1, 1):
        for x in X:
            w += k.rotate((0, 0, np.degrees(f) if s < 0 else 180 - np.degrees(f))).rotate((90 if s < 0 else -90, 0, 0)).translate((x, s * y, zo))
        w += kb.rotate((90 if s < 0 else -90, 0, 0)).translate((5 * np.cos(f), s * (y + 6.1), zo + 5 * np.sin(f) * (1 if s < 0 else 1)))
    w += suma(o.rotate((0, 0, 90)).translate((x, 0, zo - 2.7)) for x in X)
    return [("parowoz|engine", m), ("dach|roof", da)] + wiele("kolo|wheel", k, 6) + wiele("os|axle", o, 3) + wiele("korbowod|rod", kb, 2), w.translate((0, 0, 6))


@dom(952, "Węglarka, cysterna i wagon osobowy po 8 cm. Spinasz je haczykami, także z parowozem 951." + MALE[0], "A coal car, a tanker and a passenger car, 8 cm each. They hook together and to engine 951." + MALE[1], kam=(-58, 26), zmiany=LEKKI)
def wagoniki():
    zo, y, L = 5.0, 14.0, 80.0
    k, o = _kolo_kol(8.0), drazek(2 * 14.0 + 8.6, 2.9)
    X = (-24, 24)
    rama = klocek(-L / 2, L / 2, -13, 13, 0, 13) - suma(tunel(x, zo) for x in X) - klocek(-L / 2 - 1, -L / 2 + 5, -1.8, 1.8, -1, 5) - klocek(L / 2 - 5, L / 2 + 1, -1.8, 1.8, -1, 5)
    rama -= suma(walec(1.7, 4.9, 12, s * (L / 2 - 3), 0, n=16) for s in (-1, 1))
    rozs = lambda w: Manifold.batch_hull([klocek(-L / 2, L / 2, -13, 13, 12.9, 13), klocek(-L / 2, L / 2, -w, w, 13 + w - 13, 14 + w - 13)])
    we = rama + rozs(17) + Manifold.batch_hull([klocek(-L / 2, L / 2, -17, 17, 17, 18), klocek(-L / 2, L / 2, -18, 18, 34, 35)]) - Manifold.batch_hull([klocek(-L / 2 + 2, L / 2 - 2, -14.6, 14.6, 19, 19.1), klocek(-L / 2 + 2, L / 2 - 2, -16, 16, 35, 35.1)])
    q = np.random.default_rng(3)
    we += Manifold.batch_boolean([Manifold.sphere(q.uniform(3.6, 6), 6).rotate(tuple(q.uniform(0, 90, 3))).translate((q.uniform(-32, 32), q.uniform(-10, 10), q.uniform(24, 29))) for _ in range(50)] + [klocek(-37, 37, -14, 14, 18, 25)], OpType.Add)
    cy = rama + Manifold.batch_hull([bok(P(0, 28, 15, 64), -L / 2 + 3, L / 2 - 3), klocek(-L / 2 + 3, L / 2 - 3, -9, 9, 12.9, 13)]) + walec(5, 40, 47, n=32) + walec(6, 46.9, 49, n=32)
    os_ = rama + rozs(17) + klocek(-L / 2, L / 2, -17, 17, 16.9, 48) + bok(Polygon([(-17, 47.9), (17, 47.9), (12, 53), (-12, 53)]), -L / 2, L / 2)
    os_ -= okna([Polygon([(-34 + 14.4 * i, 30), (-24 + 14.4 * i, 30), (-24 + 14.4 * i, 39), (-27 + 14.4 * i, 43), (-31 + 14.4 * i, 43), (-34 + 14.4 * i, 39)]) for i in range(5)], 17, 1.4)
    h = prism(gladko(box(-9, -1.4, 9, 1.4), .3), 0, 1.4) + suma(walec(1.5, 1.3, 7, s * 6, 0, n=16) for s in (-1, 1))
    kk = suma(k.rotate((90 if s < 0 else -90, 0, 0)).translate((x, s * y, zo)) for x in X for s in (-1, 1)) + suma(o.rotate((0, 0, 90)).translate((x, 0, zo - 2.7)) for x in X)
    L_ = [("weglarka|coal_car", we), ("cysterna|tanker", cy), ("osobowy|passenger_car", os_)]
    return L_ + wiele("kolo|wheel", k, 12) + wiele("os|axle", o, 6) + wiele("sprzeg|coupling", h, 3), suma((m + kk).translate((88 * (i - 1), 0, 5)) for i, (_, m) in enumerate(L_))


@dom(953, "Tramwaj 18 cm. Dwie pary drzwi wsuwają się od góry w prowadnice i jeżdżą na boki." + KOL[0], "An 18 cm tram. Two pairs of doors drop into guides and slide sideways." + KOL[1], kam=(-58, 22), zmiany=LEKKI, osobne=brim_osie(3))
def tramwaj():
    y = 18.0
    g = Polygon([(-90, 3), (90, 3), (90, 22), (84, 46), (-84, 46), (-90, 22)])
    m = bryla_boczna(gladko(g, 2), y, 1)
    m -= okna([box(a, 25, b, 40) for a, b in ((-83, -62), (-12, 12), (62, 83))], y) + bok(gladko(box(-13, 25, 13, 39), 1), 82, 99) - klocek(60, 86.4, -20, 20, 20, 44) + bok(gladko(box(-13, 25, 13, 39), 1), -99, -82) - klocek(-86.4, -60, -20, 20, 20, 44)
    m, kz, kw = jedz(m, (-73, 0, 73), 11.6, 7.0, 6.0, 4.6)
    m += Manifold.batch_hull([prism(R(150, 26, 4), 45.9, 46), prism(R(140, 16, 4), 50, 51)])
    # drzwi po obu bokach: szyna dolna i gorna z 45-stopniowym podcieciem
    dr = []
    for s in (-1, 1):
        for x0 in (-46.0, 26.0):
            m -= klocek(x0, x0 + 20, min(s * (y - 3.2), s * (y + 9)), max(s * (y - 3.2), s * (y + 9)), 7, 42) + klocek(x0 - 10, x0 + 30, min(s * (y - 3.2), s * (y - 1.4)), max(s * (y - 3.2), s * (y - 1.4)), 7, 60)
    d = prism(gladko(box(0, 0, 9.7, 36), .4), 0, 1.4) - prism(gladko(box(2, 16, 7.7, 31), .8), .7, 9) + prism(box(4, 7, 5.6, 14), 1.3, 2.6)
    w = m + kw
    for s in (-1, 1):
        for x0 in (-46.0, 26.0):
            for i in (0, 1):
                e = d.transform(XZ) if s < 0 else d.mirror((1, 0, 0)).translate((9.7, 0, 0)).transform(XZ).mirror((0, 1, 0))
                w += e.translate((x0 + 10.1 * i + .1 + (4 if i else -4) * (x0 < 0), s * (y - 3.1), 7.1))
    # w srodku dachu szczelina od gory, wiec dach bedzie osobna listwa
    return [("tramwaj|tram", m)] + wiele("drzwi|door", d, 8) + kz, w


@dom(954, "Autobus 14 cm z dwóch pięter i dachu. W środku siedzenia i schodki, piętra wchodzą jedno na drugie." + KOL[0], "A 14 cm bus made of two decks and a roof, with seats and stairs inside. The decks stack onto each other." + KOL[1], kam=(-56, 26), zmiany=LEKKI, osobne=brim_osie(2))
def autobus():
    y, A = 21.0, 140.0
    ob = R(A, 2 * y, 6)
    sc = lambda h, okz: prism(ob, 0, h) - prism(ob.buffer(-2), 2, 99) - suma(przod(gladko(box(-60 + 21 * i, okz, -44 + 21 * i, okz + 13), .1).union(Polygon()), -99, 99) for i in range(6))
    lp = prism(ob.buffer(-2.1).difference(ob.buffer(-3.7)), 0, 1)
    sied = lambda x, yy: klocek(x, x + 9, yy, yy + 12, 1.9, 9) + klocek(x, x + 2.2, yy, yy + 12, 1.9, 17)
    dol = prism(ob, 0, 36) - prism(ob.buffer(-2), 14, 99) - suma(przod(Polygon([(-62 + 21 * i, 19), (-46 + 21 * i, 19), (-46 + 21 * i, 26), (-51 + 21 * i, 31), (-57 + 21 * i, 31), (-62 + 21 * i, 26)]), -99, 99) for i in range(6))
    dol += suma(sied(x, s * 12.6 - 6).translate((0, 0, 12)) for x in (-26, -6, 14, 34) for s in (-1, 1)) + suma(klocek(-66 + 5 * i, -61 + 5 * i, 6, 18.4, 13.9, 17 + 4 * i) for i in range(6))
    dol -= bok(Polygon([(-15, 19), (15, 19), (15, 30), (11, 33), (-11, 33), (-15, 30)]), 60, 90)
    dol, kz, kw = jedz(dol, (-40, 42), 15.0, 8.0, 7.0, 4.6)
    ga = prism(ob, 0, 24) - prism(ob.buffer(-2), 2, 99) - suma(przod(Polygon([(-62 + 21 * i, 8), (-46 + 21 * i, 8), (-46 + 21 * i, 15), (-51 + 21 * i, 20), (-57 + 21 * i, 20), (-62 + 21 * i, 15)]), -99, 99) for i in range(6)) - bok(Polygon([(-15, 8), (15, 8), (15, 17), (11, 20), (-11, 20), (-15, 17)]), 60, 90)
    ga += suma(sied(x, s * 12.6 - 6) for x in (-20, 0, 20, 40) for s in (-1, 1))
    ga -= klocek(-64, -34, 5.4, 18.6, -1, 9)
    # polaczenie: rant na gorze dolu i pietra wchodzi w stopien od spodu
    st_ = prism(ob.buffer(1).difference(ob.buffer(-1.05)), -1, 1.4)
    rant = lambda z: prism(ob.buffer(-1.1).difference(ob.buffer(-2)), z - .1, z + 1.3)
    dol += rant(36)
    ga = ga - prism(ob.buffer(-1.0).difference(ob.buffer(-2.4)), -1, 1.5) + rant(24)
    da = fazowany(ob, 0, 3.4, .8) - prism(ob.buffer(-1.0).difference(ob.buffer(-2.4)), 2.0, 9)
    return [("dol|lower_deck", dol), ("pietro|upper_deck", ga), ("dach|roof", da)] + kz, dol + kw + ga.translate((0, 0, 36)) + da.rotate((180, 0, 0)).translate((0, 0, 24 + 36 + 14 + 3.4))


# ---------- robocze ----------
@dom(955, "Traktor 9 cm z dużymi tylnymi kołami i przyczepa, której skrzynia się przechyla." + KOL[0], "A 9 cm tractor with large rear wheels and a trailer with a tipping box." + KOL[1], kam=(-58, 24), zmiany=LEKKI)
def traktor():
    m = bryla_boczna(gladko(Polygon([(-24, 4), (40, 4), (42, 20), (38, 26), (2, 28), (-24, 28)]), 1.4), 9, 1)
    kab = Manifold.batch_hull([klocek(-24, 4, -14, 14, 27, 28), klocek(-22, 1, -12, 12, 49, 50)]) + Manifold.batch_hull([klocek(-24, 4, -14, 14, 27, 28), klocek(-24, 4, -9, 9, 22, 23)])
    kab -= okna([Polygon([(-20, 31), (0, 31), (-2, 46), (-18, 46)])], 14, 3) + bok(gladko(box(-9, 32, 9, 46), 1), -30, -21) + bok(gladko(box(-9, 32, 9, 46), 1), 0, 20)
    m += kab + walec(2, 25, 46, 26, 0, n=24) + klocek(-34, -23, -5, 5, 4, 8) - walec(2.2, 0, 20, -29, 0, n=24)
    m -= suma(klocek(41 - 3, 50, -6, 6, 8 + 3 * i, 9.4 + 3 * i) for i in range(4))
    m -= tunel(-12, 13.0) + tunel(30, 7.0)
    from .pojazdy import kolo
    kt = [("kolo_tyl_1|rear_wheel_1", kolo(16, 10, 2 * 9.4 + 10 - 1.8 - 0, 22)), ("kolo_tyl_2|rear_wheel_2", kolo(16, 10, None, 22))]
    kp = [("kolo_przod_1|front_wheel_1", kolo(10, 7, 2 * 9.4 + 7 - 1.8)), ("kolo_przod_2|front_wheel_2", kolo(10, 7))]
    kk = lambda x, z, y, a, b, sz: a.rotate((-90, 0, 0)).translate((x, -y - sz, z)) + b.rotate((90, 0, 0)).translate((x, y + sz, z))
    w = (m + kk(-12, 13.0, 9.4, kt[0][1], kt[1][1], 10) + kk(30, 7.0, 9.4, kp[0][1], kp[1][1], 7)).translate((0, 0, 3))
    # przyczepa
    p = klocek(-34, 34, -9, 9, 4, 12) + klocek(33, 56, -2.4, 2.4, 4, 8) - walec(2.2, 0, 20, 53, 0, n=24) - tunel(-8, 7.0)
    p += suma(przod(gladko(Polygon([(-34, 11), (-24, 11), (-26, 21), (-32, 21)]), 1), min(s * 5, s * 9), max(s * 5, s * 9)) for s in (-1, 1)) - przod(P(-29, 16.4, 2.5), -20, 20)
    s_ = Manifold.batch_hull([klocek(-34, 34, -16, 16, 0, 1), klocek(-37, 36, -19, 19, 22, 22.1)]) - Manifold.batch_hull([klocek(-32, 32, -14, 14, 2, 2.1), klocek(-40, 34, -17, 17, 22.1, 22.2)])
    s_ -= klocek(-34.06, -23.94, -4.66, 4.66, -1, 9)
    za = przod(gladko(Polygon([(-34, 2), (-24, 2), (-24, .1), (-26.4, -8), (-31.6, -8), (-34, .1)]), .4), -4.6, 4.6) - przod(P(-29, -4.6, 2.5), -20, 20)
    p += klocek(24, 32, -4, 4, 11.9, 20.2)
    wo = walec(2.45, 0, 19, n=32)
    from .pojazdy import kolo as K2
    pk = [("kolo_przyczepy_1|trailer_wheel_1", K2(10, 7, 2 * 9.4 + 7 - 1.8)), ("kolo_przyczepy_2|trailer_wheel_2", K2(10, 7))]
    f = 28
    w += (p + kk(-8, 7.0, 9.4, pk[0][1], pk[1][1], 7) + (s_ + za).translate((29, 0, 4.6)).rotate((0, -f, 0)).translate((-29, 0, 16.4)) + wo.rotate((90, 0, 0)).translate((-29, 9.5, 16.4))).translate((-82, 0, 3)) + walec(2, 7, 20, -29, 0)
    sw = walec(4, 0, 2, n=24) + walec(2.05, 1.9, 12, n=24)
    return [("traktor|tractor", m), ("przyczepa|trailer", p), ("skrzynia|box", s_), ("zawias|hinge", za.rotate((90, 0, 0))), ("os_skrzyni|box_pin", wo), ("sworzen|hitch_pin", sw)] + kt + kp + pk, w


def _szof(x0, x1, y, h, sk=8):
    """Kabina ciezarowki: prostokatna ze scieta szyba."""
    g = gladko(Polygon([(x0, 3), (x1, 3), (x1, h * .5), (x1 - sk, h), (x0, h)]), 1.4)
    m = bryla_boczna(g, y, 1)
    m -= okna([Polygon([(x0 + 5, h * .52), (x1 - 4, h * .52), (x1 - sk - 1, h - 5), (x0 + 5, h - 5)])], y)
    return m - klocek(x1 - 1, x1 + 5, -y + 5, y - 5, 8, 10) - klocek(x1 - 1, x1 + 5, -y + 5, y - 5, 12, 14)


@dom(956, "Śmieciarka 13 cm. Ramię z tyłu łapie kubeł i podnosisz je palcem." + KOL[0], "A 13 cm garbage truck. The arm at the back grabs the bin and you lift it with a finger." + KOL[1], kam=(-122, 24), zmiany=LEKKI, osobne=brim_osie(3))
def smieciarka():
    y = 19.0
    m = _szof(34, 66, y, 44) + bryla_boczna(gladko(Polygon([(-52, 14), (32, 14), (32, 52), (-34, 52), (-52, 40)]), 2), y, 1) + klocek(-52, 36, -11, 11, 3, 15) + Manifold.batch_hull([klocek(-52, 32, -11, 11, 6, 7), klocek(-52, 32, -y + 1, y - 1, 14, 15)])
    m -= klocek(-60, -42, -13, 13, 20, 36) + okna([box(-26 + 14 * i, 22, -17 + 14 * i, 44) for i in range(4)], y, .8)
    m += suma(przod(P(-55, 24, 5).union(box(-55, 19, -48, 29)).union(Polygon([(-55, 19), (-48, 19), (-48, 12)])), min(s * 13.4, s * 18), max(s * 13.4, s * 18)) for s in (-1, 1)) - przod(P(-55, 24, 2.45), -30, 30)
    m, kz, kw = jedz(m, (50, -18, -38), 13.6, 8.0, 7.0, 4.8)
    a = prism(gladko(unary_union([P(0, 0, 5), box(-3, -20, 3, 0), box(-3, -23, 12, -18), box(8, -23, 12, -12)]), .8).difference(P(0, 0, 2.7)), 0, 5)
    r = klocek(0, 5, 0, 1, 0, 1)
    ram = bok(gladko(unary_union([P(0, 0, 5), Polygon([(-3, 0), (3, 0), (3, -22), (-3, -22)])]), .6), -12.8, -8.8)
    prof = gladko(unary_union([P(0, 0, 5), box(-3.4, -22, 3.4, 0), box(-16, -22, 3.4, -18), box(-16, -22, -13, -13)]), .7).difference(P(0, 0, 2.72))
    ra = prism(prof, 0, 25.4) - klocek(-9, 3.5, -17.9, 9, 5, 20.4) - klocek(-20, -3.41, -30, 9, 5, 20.4)
    o = drazek(35.6, 2.4)
    ku = Manifold.batch_hull([prism(R(14, 14, 2), 0, .1), prism(R(18, 18, 2), 24, 24.1)]) - Manifold.batch_hull([prism(R(11, 11, 1), 1.6, 1.7), prism(R(15, 15, 1), 24.1, 24.2)])
    w = m + kw + ra.transform(XZ).translate((-55, 12.7, 24)) + o.rotate((0, 0, 90)).translate((-55, 0, 24 - 2.2)) + ku.translate((-74, 0, 0))
    return [("nadwozie|body", m), ("ramie|arm", ra.rotate((90, 0, 0))), ("os_ramienia|arm_axle", o), ("kubel|bin", ku)] + kz, w


@dom(957, "Wóz 14 cm. Drabina obraca się na wieżyczce, podnosi i wysuwa o 8 cm." + KOL[0], "A 14 cm fire truck. The ladder turns on its turret, lifts and slides out by 8 cm." + KOL[1], kam=(-56, 26), zmiany=LEKKI, osobne=brim_osie(2))
def straz():
    y = 18.0
    m = _szof(36, 70, y, 42) + bryla_boczna(gladko(box(-66, 13, 37, 34), 1.4), y, 1) + klocek(-66, 40, -11, 11, 3, 14) + Manifold.batch_hull([klocek(-66, 37, -11, 11, 5, 6), klocek(-66, 37, -y + 1, y - 1, 13, 14)])
    m -= okna([box(-58 + 18.4 * i, 17, -43 + 18.4 * i, 30) for i in range(5)], y, .8) + walec(4.22, 20, 60, -42, 0, n=48)
    m += klocek(42, 60, -12, -4, 41.9, 45) + klocek(42, 60, 4, 12, 41.9, 45)
    m, kz, kw = jedz(m, (48, -40), 12.6, 9.0, 8.0, 5.2)
    wi = walec(11, 0, 5, n=64) + suma(przod(gladko(Polygon([(-9, 4), (9, 4), (5, 20), (-5, 20)]), 1), min(s * 6.6, s * 9.6), max(s * 6.6, s * 9.6)) for s in (-1, 1)) - przod(P(0, 14, 2.45), -20, 20)
    wt = walec(5.6, 0, 1.4, n=32) + walec(4.0, 1.3, 12, n=48)
    wi -= walec(4.1, -1, 3.8, n=48)
    cz = walec(4.0, 0, 16, n=48)
    L = 88.0
    la = klocek(-8, L, -6.2, 6.2, 0, 7) - klocek(-9, L + 1, -4.0, 4.0, 1.6, 9) - prism(unary_union([box(4 + 9 * i, -3, 9 + 9 * i, 3) for i in range(9)]), -1, 9)
    la = la + Manifold.batch_hull([klocek(-8, L, -6.2, -3.6, 6.9, 7), klocek(-8, L, -6.2, -4.0, 5.6, 5.7)]) + Manifold.batch_hull([klocek(-8, L, 3.6, 6.2, 6.9, 7), klocek(-8, L, 4.0, 6.2, 5.6, 5.7)]) - przod(P(0, 3.4, 2.45), -20, 20)
    lb = prism(box(0, -3.7, L, 3.7).difference(unary_union([box(6 + 9 * i, -2, 11 + 9 * i, 2) for i in range(9)])), 0, 3.2)
    o = drazek(19, 2.4)
    w = m + kw + (wi + (la + lb.translate((38, 0, 1.8))).translate((0, 0, -3.4)).rotate((0, -24, 0)).translate((0, 0, 14)) + o.rotate((0, 0, 90)).translate((0, 0, 14 - 2.2))).rotate((0, 0, 18)).translate((-42, 0, 34.1))
    return [("nadwozie|body", m), ("wiezyczka|turret", wi), ("czop|pivot", cz), ("drabina_dol|ladder_base", la), ("drabina_gora|ladder_slide", lb), ("os_drabiny|ladder_axle", o)] + kz, w


@dom(958, "Dźwig 13 cm. Korbką nawijasz sznurek, a haczyk jedzie w górę. Wieża się obraca." + KOL[0], "A 13 cm crane. Wind the string with the crank and the hook goes up. The tower turns." + KOL[1], kam=(-54, 24), zmiany=LEKKI, osobne=brim_osie(3))
def dzwig():
    y = 18.0
    m = _szof(36, 66, y, 34, 6) + bryla_boczna(gladko(box(-60, 13, 37, 22), 1), y, 1) + klocek(-60, 40, -11, 11, 3, 14) + Manifold.batch_hull([klocek(-60, 37, -11, 11, 5, 6), klocek(-60, 37, -y + 1, y - 1, 13, 14)]) - walec(4.22, 9, 60, -22, 0, n=48)
    m, kz, kw = jedz(m, (46, -18, -42), 12.6, 8.0, 7.0, 4.8)
    wi = fazowany(R(40, 34, 4), 0, 5, .8) - walec(4.1, -1, 3.8, n=48)
    bk = gladko(Polygon([(-18, 4), (18, 4), (14, 30), (4, 32), (-14, 24)]), 1)
    wi += suma(przod(bk, min(s * 9, s * 13), max(s * 9, s * 13)) for s in (-1, 1)) - przod(unary_union([P(8, 25, 2.45), P(-10, 16, 3.3)]), -30, 30)
    cz = walec(4.0, 0, 12, n=48)
    L = 104.0
    bo = gladko(Polygon([(-6, -8.7), (13, -8.7), (34, -4.4), (L + 4, -4.4), (L + 4, 4.4), (34, 4.4), (13, 8.7), (-6, 8.7)]), 1)
    wy = prism(bo, 0, 10) - przod(P(0, 5, 2.45), -20, 20) - suma(przod(Polygon([(14 + 14 * i, 2.4), (24 + 14 * i, 2.4), (19 + 14 * i, 7.6)]), -20, 20) for i in range(6)) - klocek(L - 6, L + 9, -1.2, 1.2, -1, 20) - klocek(-9, L + 9, -1.0, 1.0, 9.0, 20)
    o = drazek(26, 2.4)
    be = walec(3.1, 0, 29, n=48) - walec(1, -20, 20, n=8).rotate((90, 0, 0)).translate((0, 0, 14)) + walec(6.4, 0, 2.6, n=32)
    ko = fazowany(gladko(box(-6, -6, 20, 6), 5), 0, 5, .6) - walec(2.95, -1, 4, n=32) + walec(3, 4.9, 14, 14, 0, n=24)
    be = walec(6.4, 0, 2.6, n=32) + walec(3.1, 2.5, 34, n=48) - walec(1, -20, 20, n=8).rotate((90, 0, 0)).translate((0, 0, 17)) + suma(klocek(2.6, 3.35, -.4, .4, 30, 34).rotate((0, 0, 120 * i)) for i in range(3))
    ko = fazowany(gladko(box(-6, -6, 20, 6), 5), 0, 5.4, .6) - walec(3.2, 1.4, 9, n=32) + walec(3, 5.3, 14, 14, 0, n=24)
    h = profil(gladko(unary_union([krzywa2([(0, 14), (0, 6), (6, 0), (0, -6), (-6, -1)], 40).buffer(1.9), P(0, 16, 4.4)]), .4).difference(P(0, 16, 1.6)), 5, .6)
    w = m + kw
    gor = wi + wy.translate((0, 0, -5)).rotate((0, -34, 0)).translate((8, 0, 25)) + o.rotate((0, 0, 90)).translate((8, 0, 25 - 2.2)) + be.rotate((90, 0, 0)).translate((-10, 15.8, 16)) + ko.rotate((-90, 0, 0)).rotate((0, 200, 0)).translate((-10, -19.8, 16))
    x1, z1 = 8 + L * np.cos(np.radians(34)), 25 + L * np.sin(np.radians(34))
    gor += walec(.6, z1 - 50, z1, x1, 0, n=8) + h.transform(XZ).translate((x1, 2.5, z1 - 66))
    return [("nadwozie|body", m), ("wieza|tower", wi), ("czop|pivot", cz), ("wysiegnik|boom", wy), ("os_wysiegnika|boom_axle", o), ("beben|drum", be), ("korbka|crank", ko), ("hak|hook", h)] + kz, w + gor.translate((-22, 0, 22.1))


@dom(959, "Walec 11 cm. Przedni bęben jest pełny i ciężki, a przód skręca.", "An 11 cm road roller. The front drum is solid and heavy, and the front steers.", kam=(-58, 24), zmiany=LEKKI)
def walec_drogowy():
    from .pojazdy import kolo
    r = 15.0
    t = bryla_boczna(gladko(Polygon([(-46, 9), (4, 9), (13, 18), (13, 24), (0, 26), (-4, 34), (-46, 34)]), 1.4), 13, 1) - tunel(-26, 13.4)
    t += suma(walec(1.8, 33, 62, x, s * 10.6, n=20) for x in (-40, -8) for s in (-1, 1)) + klocek(-34, -20, -7, 7, 33.9, 40) + klocek(-36, -32, -7, 7, 33.9, 50)
    t -= walec(4.25, 0, 60, 7, 0, n=48)
    da = fazowany(affinity.translate(R(44, 32, 3), -24, 0), 0, 3, .8) - suma(walec(1.95, 1, 9, x, s * 10.6, n=20) for x in (-40, -8) for s in (-1, 1))
    f = gladko(unary_union([box(-6, 24, 34, 32), box(28, 8, 36, 30), P(32, 13, 7)]), 1.4)
    p = klocek(-1, 14, -9, 9, 25, 32) + klocek(10, 16, -23, 23, 25, 32)
    # widelki leza plasko: ramiona schodza w dol, wiec drukuja sie do gory nogami
    p = prism(gladko(box(-2, -9, 16, 9).union(box(10, -23, 46, 23)).difference(box(16, -18.2, 60, 18.2)), 1), 0, 7)
    p = p + suma(klocek(26, 40, min(s * 18.2, s * 23), max(s * 18.2, s * 23), 0, 24) for s in (-1, 1)) - przod(P(33, 18, 3.0), -30, 30) + walec(4.05, 6.9, 18, 7, 0, n=48)
    be = walec(r, 0, 35.6, n=128) - walec(3.05, -1, 60, n=32) - prism(P(0, 0, r - 3).difference(P(0, 0, 6)), -1, .8)
    o = walec(2.95, 0, 46, n=32)
    kt = [("kolo_1|wheel_1", kolo(13, 9, 2 * 13.4 + 9 - 1.8, 20)), ("kolo_2|wheel_2", kolo(13, 9, None, 20))]
    w = t + da.rotate((180, 0, 0)).translate((0, 0, 65)) + p.rotate((180, 0, 0)).translate((0, 0, 32.4)) + be.rotate((90, 0, 0)).translate((33, 17.8, 14.4)) + o.rotate((90, 0, 0)).translate((33, 23, 14.4)) + kt[0][1].rotate((-90, 0, 0)).translate((-26, -13.4 - 9, 13.4)) + kt[1][1].rotate((90, 0, 0)).translate((-26, 13.4 + 9, 13.4))
    return [("tyl|rear", t), ("dach|roof", da), ("widelki|fork", p), ("beben|drum", be), ("os_bebna|drum_axle", o)] + kt, w


# ---------- auta ----------
@dom(960, "Bolid 13 cm z wielkimi spojlerami i odkrytymi kołami." + KOL[0], "A 13 cm racing car with big wings and open wheels." + KOL[1], kam=(-50, 26), osobne=brim_osie(2), zmiany=LEKKI)
def bolid():
    m = Manifold.batch_hull([klocek(-46, 20, -7, 7, 2, 3), klocek(-44, 10, -6, 6, 15, 16), klocek(60, 62, -4, 4, 2, 7), klocek(20, 22, -7, 7, 2, 13)])
    m += suma(Manifold.batch_hull([klocek(-34, 14, min(s * 6, s * 14), max(s * 6, s * 14), 2, 3), klocek(-30, 8, min(s * 6, s * 13), max(s * 6, s * 13), 10, 11)]) for s in (-1, 1))
    m += Manifold.batch_hull([klocek(-44, -4, -2.6, 2.6, 15, 16), klocek(-14, -6, -2.2, 2.2, 24, 25)]) + Manifold.batch_hull([klocek(54, 66, -20, 20, 2, 3), klocek(54, 58, -20, 20, 4.4, 5)]) + suma(klocek(52, 68, s * 20 - 1.2, s * 20 + 1.2, 2, 11) for s in (-1, 1))
    m -= Manifold.batch_hull([klocek(-4, 12, -4.6, 4.6, 8, 9), klocek(-5, 16, -5, 5, 18, 19)])
    m += Manifold.batch_hull([Manifold.sphere(3.9, 24).translate((1, 0, 12)), walec(3, 7.6, 7.7, 1, 0, n=24)]) + suma(klocek(-52, -40, min(s * 14, s * 16), max(s * 14, s * 16), 2, 30) for s in ()) 
    sp = klocek(-62, -46, -17, -15, 2, 34) + klocek(-62, -46, 15, 17, 2, 34)
    m += klocek(-62, -44, -15.1, 15.1, 2, 4) + sp + suma(klocek(-60, -44, min(s * 1, s * 3), max(s * 1, s * 3), 2, 16) for s in (-1, 1))
    m -= tunel(-34, 6.4) + tunel(40, 6.4)
    # tylne skrzydlo to osobna deseczka na wcisk
    m -= suma(klocek(-60.1, -47.9, min(s * 14, s * 16), max(s * 14, s * 16), 29, 31.15) for s in (-1, 1))
    sk = prism(gladko(box(-6, -15.9, 6, 15.9), .3), 0, 2)
    from .pojazdy import kolo
    y = 15.4
    k1 = [("kolo_z_oska_1|wheel_with_axle_1", kolo(10.4, 11, 2 * y + 11 - 1.8, 0)), ("kolo_1|wheel_1", kolo(10.4, 11, None, 0)), ("kolo_z_oska_2|wheel_with_axle_2", kolo(10.4, 9, 2 * y + 9 - 1.8, 0)), ("kolo_2|wheel_2", kolo(10.4, 9, None, 0))]
    kk = lambda x, a, b, sz: a.rotate((-90, 0, 0)).translate((x, -y - sz, 6.4)) + b.rotate((90, 0, 0)).translate((x, y + sz, 6.4))
    return [("nadwozie|body", m), ("skrzydlo|rear_wing", sk)] + k1, (m + sk.translate((-54, 0, 29.1)) + kk(-34, k1[0][1], k1[1][1], 11) + kk(40, k1[2][1], k1[3][1], 9)).translate((0, 0, 4))


@dom(961, "Kabriolet 13 cm z płetwami, chromowanym przodem i siedzeniami. Biały rant opony domalujesz markerem." + KOL[0], "A 13 cm convertible with fins, a wide grille and seats. Paint the white tyre stripe with a marker." + KOL[1], kam=(-50, 26), osobne=brim_osie(2), zmiany=LEKKI)
def kabriolet():
    y = 21.0
    g = gladko(Polygon([(-66, 6), (-62, 3), (60, 3), (64, 7), (64, 14), (58, 19), (18, 21), (-28, 20), (-66, 17)]), 1.6)
    m = bryla_boczna(g, y, 2)
    m += suma(przod(gladko(Polygon([(-34, 18), (-72, 27), (-68, 17), (-62, 14)]), .8), min(s * 17, s * 20.4), max(s * 17, s * 20.4)) for s in (-1, 1))
    m -= Manifold.batch_hull([prism(affinity.translate(R(44, 30, 5), -6, 0), 11, 11.1), prism(affinity.translate(R(48, 34, 6), -6, 0), 22, 22.1)])
    m += suma(Manifold.batch_hull([klocek(x, x + 11, -14, 14, 10.9, 14), klocek(x - 4, x, -14, 14, 10.9, 21)]) for x in (-4,)) + klocek(-26, -20, -14, 14, 10.9, 20) + Manifold.batch_hull([klocek(16, 18, -16, 16, 19, 20), klocek(10, 11.4, -14, 14, 29, 30)])
    m += obrot([(2.4, 0), (4.2, 0), (4.2, 1.6), (2.4, 1.6)], 32).rotate((0, -50, 0)).translate((12.0, -7, 18.6))
    m -= suma(klocek(62.8, 70, -14, 14, 7 + 2.6 * i, 8.2 + 2.6 * i) for i in range(3)) + suma(walec(2.4, 0, 9, n=24).rotate((0, 90, 0)).translate((62.8, s * 17.33, 12.47)) for s in (-1, 1))
    m += klocek(62, 67, -19, 19, 3, 6) + klocek(-70, -64, -19, 19, 3, 8.4)
    m = podparte(m)
    m, kz, kw = jedz(m, (-38, 38), 14.4, 9.0, 7.6, 5.2)
    return [("nadwozie|body", m)] + kz, m + kw


@dom(962, "Kamper 12 cm. Dach podnosisz na dwóch podpórkach, a w środku jest łóżko i stolik." + KOL[0], "A 12 cm camper. The roof lifts on two props and inside are a bed and a table." + KOL[1], kam=(-56, 26), osobne=brim_osie(2), zmiany=LEKKI)
def kamper():
    y = 22.0
    g = gladko(Polygon([(-58, 4), (56, 4), (60, 10), (59, 26), (52, 44), (-58, 44)]), 2)
    m = bryla_boczna(g, y, 1.4) - prism(affinity.translate(R(100, 2 * y - 5, 4), -4, 0), 16, 60)
    m -= suma(przod(Polygon([(x - 9, 27), (x + 9, 27), (x + 9, 35), (x + 5, 39), (x - 5, 39), (x - 9, 35)]), -40, 40) for x in (-38, -12, 14, 38)) + bok(Polygon([(-15, 27), (15, 27), (15, 35), (11, 39), (-11, 39), (-15, 35)]), 40, 90)
    m += klocek(-54, -24, -19.6, 19.6, 15.9, 22) + Manifold.batch_hull([klocek(-53, -44, -17, 17, 21.9, 22), klocek(-52, -45, -16, 16, 25, 26)]) + klocek(-4, 8, 6, 19.6, 15.9, 25) + suma(klocek(28, 38, s * 10 - 6, s * 10 + 6, 15.9, 22) + klocek(28, 30.4, s * 10 - 6, s * 10 + 6, 15.9, 33) for s in (-1, 1))
    m -= suma(walec(3.0, 0, 9, n=24).rotate((0, 90, 0)).translate((58, s * 16, 16)) for s in (-1, 1)) + okna([box(-56, 14.4, 50, 15.6)], y, .8)
    m, kz, kw = jedz(m, (-34, 36), 15.4, 9.0, 7.6, 5.2)
    X0, X1 = -54, 46
    d = Manifold.batch_hull([prism(affinity.translate(R(108, 2 * y, 5), -4, 0), 0, 3), prism(affinity.translate(R(98, 2 * y - 10, 5), -4, 0), 7, 8)]) - Manifold.batch_hull([prism(affinity.translate(R(100, 2 * y - 8, 4), -4, 0), -.1, 0), prism(affinity.translate(R(92, 2 * y - 16, 4), -4, 0), 5.6, 5.7)])
    d = d
    # dach: plaski, z rantem wchodzacym w nadwozie
    d = fazowany(affinity.translate(R(108, 2 * y, 5), -4, 0), 0, 4, 1.2) + prism(affinity.translate(R(99.4, 2 * y - 5.6, 4).difference(R(95, 2 * y - 10, 3)), -4, 0), 3.9, 8)
    po = prism(gladko(unary_union([box(-1.6, 0, 1.6, 26), box(-4, 22, 4, 26), box(-4, 0, 4, 4)]), .4), 0, 34)
    po = prism(gladko(box(-17, 0, 17, 24), 1).difference(gladko(box(-12, 4, 12, 19), 2)), 0, 2.2)
    w = m + kw + d.rotate((180, 0, 0)).translate((0, 0, 4 + 44 + 16)) + po.transform(WY).translate((-49, 0, 40)) + po.transform(WY).translate((40, 0, 40))
    return [("nadwozie|body", m), ("dach|roof", d)] + wiele("podporka|prop", po, 2) + kz, w


@dom(963, "Motocykl 12 cm: przód skręca, koła się kręcą, stoi na nóżce." + MALE[0], "A 12 cm motorcycle: the front steers, the wheels spin and it stands on its kickstand." + MALE[1], kam=(-58, 22), zmiany=ZM)
def motocykl():
    from .pojazdy import kolo
    r = 17.0
    g = gladko(unary_union([Polygon([(-8, 12), (16, 10), (22, 20), (12, 28), (-12, 26)]), Polygon([(-30, 30), (-22, 27), (14, 30), (30, 42), (26, 50), (8, 48), (0, 40), (-32, 38)]), LineString([(-32, 17), (-4, 18)]).buffer(4), LineString([(20, 20), (31, 45)]).buffer(3.4), P(-32, 17, 5.4), Polygon([(-34, 30), (-46, 40), (-44, 43), (-28, 38)])]), 1)
    m = prism(g, 0, 12) - klocek(-60, -13.6, -9, 29, 3, 13) - walec(2.75, -1, 20, -32, 17, n=32)
    m = m.translate((0, 0, -6)).transform(XZ)
    gl = (30.0, 0, 45.0)
    # glowka ramy: pionowa tulejka 
    m += walec(6.0, 37, 51, 33, 0, n=48) - walec(3.95, 0, 90, 33, 0, n=32) - klocek(28, 60, -9, 9, 51, 60) - klocek(27, 60, -9, 9, 0, 37)
    m += klocek(-9, -4, -9, 0, 11, 14) + Manifold.batch_hull([klocek(-8, -4, -8, -6, 10, 14), klocek(-10, -6, -16, -14, 0, 1)])
    x0 = 33 + 9
    wi = gladko(unary_union([box(-8, -9, 8, 9)]), 2)
    fr = prism(gladko(box(-6, -8.6, 14, 8.6), 3), 0, 4) + walec(2.8, 3.9, 21, n=32) + suma(klocek(4, 14, min(s * 4.6, s * 8.6), max(s * 4.6, s * 8.6), 3.9, 6) for s in ())
    w2 = prism(gladko(unary_union([P(0, 0, 5), Polygon([(-4, 0), (4, 0), (-3, 30), (-11, 30)])]), 1).difference(P(0, 0, 2.75)), 0, 17.2) - klocek(-20, 20, -9, 25.6, 4.3, 12.9)
    # widelec drukowany na boku, z trzpieniem w gore
    w2 -= klocek(-9.62, -4.38, 20, 40, 5.88, 11.32)
    tr = klocek(-9.6, -4.4, 25.7, 52, 5.9, 11.3)
    ki = prism(gladko(unary_union([box(-26, -3, 26, 3), P(0, 0, 6.4)]), 1).difference(box(-2.68, -2.78, 2.68, 2.78)), 0, 5)
    k = obrot([(2.72, 0), (13.6, 0), (15, 1.2), (17, 3), (17, 5), (15, 6.8), (13.6, 8), (2.72, 8)], 96) - prism(unary_union([przes(P(8.4, 0, 2.6, 24), 0, 0, 60 * i) for i in range(6)]), -1, 9)
    k = k.scale((1, 1, .7))
    o1, o2 = drazek(12, 2.62), drazek(17.4, 2.62)
    wf = (w2 + tr).translate((0, 0, -8.6)).transform(XZ)
    w = m + wf.translate((33 + 7, 0, 17)).translate((0, 0, 0)) + ki.rotate((0, 0, 90)).translate((33, 0, 17 + 45.6)) + k.rotate((90, 0, 0)).translate((-32, 2.8, 17)) + k.rotate((90, 0, 0)).translate((40, 2.8, 17)) + o1.rotate((0, 0, 90)).translate((-32, 0, 14.6)) + o2.rotate((0, 0, 90)).translate((40, 0, 14.6))
    dr = m
    return [("rama|frame", m.rotate((-90, 0, 0))), ("widelec|fork", w2.rotate((-90, 0, 0))), ("trzpien|stem", tr), ("kierownica|handlebar", ki)] + wiele("kolo|wheel", k, 2) + [("os_tyl|rear_axle", o1), ("os_przod|front_axle", o2)], w


@dom(964, "Skuter 11 cm, płaski w przekroju, na małej podstawce. Koła się kręcą." + MALE[0], "An 11 cm scooter on a small base. The wheels spin." + MALE[1], kam=(-62, 20), zmiany=ZM)
def skuter():
    g = gladko(unary_union([Polygon([(-44, 26), (-40, 16), (-14, 14), (-8, 10), (16, 10), (24, 18), (34, 62), (28, 64), (16, 22), (-4, 20), (-8, 34), (-46, 36)]), Polygon([(-44, 36), (-8, 34), (-6, 42), (-44, 42)]), Polygon([(24, 58), (38, 60), (40, 68), (28, 72), (22, 66)]), Polygon([(16, 14), (44, 12), (46, 20), (34, 26), (22, 20)])]), 1.6)
    c = prism(g, 0, 16)
    r = 11.0
    X = (-30.0, 34.0)
    c = fazowany(g, 0, 16, 2.4)
    for x in X:
        c = c - (walec(r + 1.4, 4, 12, x, 11, n=64) + klocek(x - r - 1.4, x + r + 1.4, -9, 11, 4, 12)) - walec(2.75, -1, 30, x, 11, n=32) + (Manifold())
        c += prism(gladko(P(x, 11, 5.6).union(Polygon([(x - 5, 11), (x + 5, 11), (x + 9, 24), (x - 9, 24)])), .1).difference(P(x, 11, 2.75)), 0, 3.7)
    # druga polowka jest lustrem pierwszej: dwie czesci na wcisk
    pol = Manifold()
    ob = g
    for x in X:
        ob = ob.union(P(x, 11, 5.6)).union(Polygon([(x - 5, 11), (x + 5, 11), (x + 8, 24), (x - 8, 24)]))
    ob = gladko(ob, .6)
    pl = fazowany(ob, 0, 9, 2).trim_by_plane((0, 0, -1), -8)
    for x in X:
        pl -= walec(r + 1.4, 3.8, 20, x, 11, n=64) + walec(2.62, 1.2, 20, x, 11, n=8)
    K = [(-26.0, 38.0), (29.5, 60.0), (4.0, 15.0)]
    A = pl - suma(walec(1.9, 2.4, 20, x, y, n=16) for x, y in K)
    B = pl.mirror((0, 0, 1)).rotate((0, 0, 0))
    B = pl.mirror((1, 0, 0)) - suma(walec(1.9, 2.4, 20, -x, y, n=16) for x, y in K)
    ko = walec(1.82, 0, 11, n=16)
    k = obrot([(2.8, 0), (r - 2, 0), (r, 2), (r, 6), (r - 2, 8), (2.8, 8)], 72)
    o = walec(2.55, 0, 13.4, n=8)
    ki = profil(gladko(unary_union([box(-15, -2.4, 15, 2.4), P(-13, 0, 3.4), P(13, 0, 3.4)]), .6), 5, .8)
    st_ = fazowany(R(92, 34, 8), 0, 4, .8)
    st_ += klocek(-7, 15, -4, 4, 3.9, 9.9)
    w0 = A.transform(XZ).translate((0, 8.05, 0)) + B.transform(np.array([[-1, 0, 0, 0], [0, 0, 1, -8.05], [0, 1, 0, 0]], float)) + suma(k.rotate((90, 0, 0)).translate((x, 4, 11)) for x in X)
    return [("polowa_1|half_1", A), ("polowa_2|half_2", B)] + wiele("kolo|wheel", k, 2) + wiele("os|axle", o, 2) + wiele("kolek|pin", ko, 3) + [("kierownica|handlebar", ki), ("podstawka|base", st_)], w0.translate((0, 0, 4 - 0)) + st_.translate((0, 0, 0)) + ki.rotate((0, 0, 90)).translate((31, 0, 70 + 4 + 0))


# ---------- woda ----------
def _kadlub(L, B, H, dziob=.55, dno=.62, s=0.0):
    """Kadlub: dno mniejsze od pokladu, dziob z przodu (+x)."""
    def ob(k, b):
        p = [(-L / 2 * k, -b), (L / 2 * dziob * k - L * .1, -b), (L / 2 * k * .8, -b * .6), (L / 2 * k, 0), (L / 2 * k * .8, b * .6), (L / 2 * dziob * k - L * .1, b), (-L / 2 * k, b)]
        return gladko(Polygon(p).buffer(-s), min(3.0, b * .3))
    return Manifold.batch_hull([prism(ob(.86, B / 2 * dno), 0, .1), prism(ob(1, B / 2), H - .1, H)])


@dom(965, "Żaglówka 14 cm. Maszt i dwa żagle wchodzą na wcisk. W wannie dociąż dno monetą.", "A 14 cm sailing boat. The mast and two sails press in. Weigh the bottom down with a coin in the bath.", kam=(-60, 18), zmiany=LEKKI)
def zaglowka():
    k = _kadlub(140, 44, 22) - (_kadlub(134, 38, 22) ^ klocek(-52, 4, -30, 30, 7, 60))
    k -= walec(3.05, 4, 60, 14, 0, n=8) + przod(Polygon([(20, 18), (62, 18), (62, 30), (20, 30)]), -.75, .75) - klocek(60, 99, -9, 9, 0, 99)
    k += klocek(6, 22, -7, 7, 3, 22) - walec(3.05, 4, 60, 14, 0, n=8)
    ma = drazek(142, 3.0)
    g1 = gladko(Polygon([(0, 0), (56, 0), (4, 108), (0, 110)]), 1)
    z1 = prism(g1, 0, 1.4) + suma(klocek(-7.6, 1, y, y + 6, 0, 6.4) - walec(3.15, -40, 40, n=8).rotate((90, 0, 0)).translate((-3.6, y, 3.4)) for y in (4, 90))
    z2 = prism(gladko(Polygon([(0, 0), (40, 0), (0, 92)]), 1).union(box(4, -3.6, 36, 1)), 0, 1.4)
    w = k + ma.rotate((0, -90, 0)).translate((14 + 2.8, 0, 4 + 71)) + z1.mirror((1, 0, 0)).transform(XZ).translate((14 - 3.6, 3.4, 30)) + z2.transform(XZ).translate((20.4, .7, 22))
    return [("kadlub|hull", k), ("maszt|mast", ma), ("grot|mainsail", z1), ("fok|jib", z2)], w


@dom(966, "Statek 17 cm z trzema masztami, żaglami i flagą z czaszką. Żagle nasuwasz na maszty.", "A 17 cm ship with three masts, sails and a skull flag. The sails slide onto the masts.", kam=(-60, 18), zmiany=LEKKI)
def piraci():
    k = _kadlub(170, 48, 30, .6) - (_kadlub(164, 43, 30) ^ klocek(-34, 40, -40, 40, 22, 60))
    k += Manifold.batch_hull([klocek(-84, -40, -23, 23, 29, 30), klocek(-86, -42, -20, 20, 44, 45)]) - Manifold.batch_hull([klocek(-81, -44, -20, 20, 40, 40.1), klocek(-83, -44.4, -17.4, 17.4, 45, 45.1)]) + (_kadlub(170, 48, 30, .6).trim_by_plane((1, 0, 0), 46).trim_by_plane((0, 0, 1), 29).scale((1, .96, 1)).translate((0, 0, .9)))
    k -= suma(przod(R(7, 7, 1), -40, 40).translate((-30 + 17 * i, 0, 15)) for i in range(4)) - _kadlub(166, 42, 30, .6)
    X = (-60, 4, 56)
    H = {-60: 40, 4: 22, 56: 30}
    k -= suma(walec(2.62, H[x] - 14, 90, x, 0, n=8) for x in X)
    k += bok(P(0, 0, .1), 0, .1)
    ma = [walec(2.55, 0, 88, n=8), walec(2.55, 0, 112, n=8), walec(2.55, 0, 86, n=8)]
    def zagiel(w, h):
        l = [(np.sin(t) * 40, np.cos(t) * 40 - 40) for t in np.linspace(-w / 80, w / 80, 20)]
        z = prism(LineString(l).buffer(.6, cap_style=2), 0, h)
        return z + prism(P(0, 2.9, 4.2).difference(P(0, 2.9, 2.72)).union(box(-1.4, -.4, 1.4, 1).difference(P(0, 2.9, 2.72))), 0, h)
    Z = [zagiel(40, 26), zagiel(52, 30), zagiel(40, 26)]
    fl = prism(gladko(box(3, 0, 34, 20), .4), 0, 1.2) - prism(unary_union([P(18, 12, 5), box(15.4, 5, 20.6, 9)]).difference(unary_union([P(16, 12, 1.3), P(20, 12, 1.3)])), .7, 9) + klocek(-3.6, 3.4, 0, 8, 0, 6) - walec(2.7, -40, 40, n=8).rotate((90, 0, 0)).translate((0, 0, 3))
    w = k
    for x, m, z in zip(X, ma, Z):
        b = H[x] - 14
        w += m.translate((x, 0, b))
        for i, zz in enumerate((20, 52)):
            w += z.rotate((0, 0, 90)).translate((x + 2.9, 0, b + zz + (4 if x == 4 else 0) + (7 * (x == 4)) * i))
    w += fl.rotate((90, 0, 0)).mirror((1, 0, 0)).translate((4, 3, 22 - 14 + 102))
    return [("kadlub|hull", k)] + [(f"maszt_{i + 1}|mast_{i + 1}", m.rotate((0, 0, 0))) for i, m in enumerate(ma)] + [(f"zagiel_{i + 1}_{j}|sail_{i + 1}_{j}", z) for i, z in enumerate(Z) for j in (1, 2)] + [("flaga|flag", fl)], w


@dom(967, "Łódź 14 cm z obracanym peryskopem i śrubą, która się kręci. Kadłub z dwóch połówek na kołki.", "A 14 cm submarine with a turning periscope and a spinning propeller. The hull is two pegged halves.", kam=(-60, 20), zmiany=LEKKI)
def podwodna():
    k = Manifold.batch_hull([Manifold.sphere(18, 64).translate((46, 0, 0)), Manifold.sphere(18, 64).translate((-10, 0, 0)), Manifold.sphere(5, 32).translate((-66, 0, 0))])
    k += Manifold.batch_hull([prism(affinity.translate(R(36, 14, 6), 14, 0), 10, 11), prism(affinity.translate(R(28, 12, 5.6), 13, 0), 33, 34)]) + przod(gladko(Polygon([(-70, 0), (-48, 0), (-54, 20), (-68, 20)]), 1), -2, 2) + prism(gladko(Polygon([(-70, -20), (-58, -20), (-46, 0), (-58, 20), (-70, 20)]), 1), -2, 2)
    k -= suma(walec(4.4, 14, 30, n=48).rotate((90 * s, 0, 0)).translate((x, 0, 2)) - walec(3.2, 14, 17.2, n=48).rotate((90 * s, 0, 0)).translate((x, 0, 2)) for x in (-6, 14, 34) for s in (-1, 1)) + walec(2.7, 20, 60, 18, 0, n=32) + walec(2.7, -90, -52, n=32).rotate((0, 90, 0)).translate((0, 0, 0))
    k -= suma(walec(1.95, -9, 9, n=16).rotate((90, 0, 0)).translate((x, 0, z)) for x, z in ((-34, 0), (50, 0), (14, 24)))
    # podzial pionowy wzdluz: kazda polowka lezy plasko przecieciem na stole
    P1 = k.trim_by_plane((0, 1, 0), 0).rotate((90, 0, 0))
    P2 = k.trim_by_plane((0, -1, 0), 0).rotate((-90, 0, 0))
    pe = prism(gladko(unary_union([box(0, 0, 4.6, 30), box(0, 26, 11, 31)]), .5), 0, 4.6)
    pe = walec(2.5, 0, 26, n=32) + Manifold.batch_hull([walec(2.5, 25.9, 26, n=32), klocek(-2.5, 8, -2.5, 2.5, 31, 36), klocek(-2.5, 3, -2.5, 2.5, 28, 29)])
    sr = walec(6, 0, 4, n=32) + suma(Manifold.batch_hull([klocek(3, 4, -2.4, 2.4, -.7, .7).rotate((38, 0, 0)), klocek(16, 17, -4, 4, -.7, .7).rotate((38, 0, 0))]).translate((0, 0, 2.6)).rotate((0, 0, 90 * i)) for i in range(4)) + walec(2.45, 3.9, 16, n=32)
    sr = sr.trim_by_plane((0, 0, 1), 0)
    ko = walec(1.88, 0, 16, n=16)
    st_ = klocek(-24, 24, -14, 14, 0, 4) + suma(bok(gladko(box(-14, 0, 14, 16), .1).difference(P(0, 24, 18.3)), x - 3, x + 3) for x in (-18, 18))
    return [("polowa_1|half_1", P1.rotate((0, 0, 0)) if P1.bounding_box()[2] > -.01 else P1.rotate((180, 0, 0))), ("polowa_2|half_2", P2 if P2.bounding_box()[2] > -.01 else P2.rotate((180, 0, 0))), ("peryskop|periscope", pe), ("sruba|propeller", sr), ("stojak|stand", st_)] + wiele("kolek|pin", ko, 3), k.translate((12, 0, 24)) + pe.translate((30, 0, 24 + 21)) + sr.rotate((0, 90, 0)).translate((12 - 75, 0, 24)) + st_


@dom(968, "Lotniskowiec 23 cm z wyspą i sześcioma samolocikami po 2,4 cm." + MALE[0], "A 23 cm carrier with an island and six 2.4 cm planes." + MALE[1], kam=(-58, 28), zmiany=LEKKI)
def lotniskowiec():
    dno = gladko(Polygon([(-112, -14), (70, -14), (106, 0), (70, 14), (-112, 14)]), 3)
    pk = gladko(Polygon([(-115, -24), (20, -34), (70, -30), (112, -18), (112, 8), (80, 26), (-115, 26)]), 2)
    m = Manifold.batch_hull([prism(dno, 0, .1), prism(dno.buffer(2), 8, 8.1)]) + Manifold.batch_hull([prism(dno.buffer(2), 8, 8.1), prism(pk, 26, 26.1)]) + prism(pk, 26, 29)
    m -= prism(unary_union([affinity.rotate(box(-110 + 22 * i, -.6, -96 + 22 * i, .6), -5, origin=(0, 0)) for i in range(10)]).union(LineString([(-110, -20), (100, -8)]).buffer(.4)).union(LineString([(-110, 8), (104, 0)]).buffer(.4)), 28.3, 40)
    m += m + Manifold.batch_hull([klocek(-20, 26, 13, 24, 28.9, 29), klocek(-14, 22, 14, 23, 41, 42)]) + klocek(-6, 14, 15, 22, 41.9, 48) + walec(1.8, 47, 66, 4, 18.5, n=16)
    p = prism(gladko(unary_union([Polygon([(-11, -1.6), (12, -1.2), (14, 0), (12, 1.2), (-11, 1.6)]), Polygon([(-5, 0), (3, 0), (-4, 10), (-8, 10)]), Polygon([(-5, 0), (3, 0), (-4, -10), (-8, -10)]), Polygon([(-11, 0), (-7, 0), (-11, 5), (-13, 5)]), Polygon([(-11, 0), (-7, 0), (-11, -5), (-13, -5)])]), .15), 0, 1.6)
    p += Manifold.batch_hull([klocek(-9, 11, -1.4, 1.4, 1.5, 1.6), klocek(-6, 6, -.8, .8, 3.8, 4)]) + suma(przod(Polygon([(-12.6, 1.5), (-7, 1.5), (-11, 6.4), (-13, 6.4)]), s * 1.4 - .5, s * 1.4 + .5) for s in (-1, 1))
    w = m + suma(p.rotate((0, 0, k)).translate((x, y, 29)) for x, y, k in ((-92, 14, -60), (-74, 14, -60), (-56, 14, -60), (-38, 16, -60), (60, -14, -5), (10, -20, -5)))
    return [("okret|ship", m)] + wiele("samolot|plane", p, 6), w


# ---------- powietrze i kosmos ----------
def _rura(L, r, dziob=1.6, ogon=2.4, n=48):
    """Kadlub samolotu wzdluz x, przod w +x, os w zerze."""
    return Manifold.batch_hull([bok(P(0, 0, r, n), -L / 2 + r * ogon, L / 2 - r * dziob), Manifold.sphere(r * .5, 32).translate((L / 2 - r * .5, 0, -r * .1)), Manifold.sphere(r * .3, 24).translate((-L / 2 + r * .3, 0, r * .45))])


@dom(969, "Samolot 18 cm, skrzydła i ogon na wcisk, na pochylonym stojaku.", "An 18 cm airliner with press-fit wings and tail on an angled stand.", kam=(-58, 22), zmiany=ZM)
def pasazerski():
    r = 9.4
    k = _rura(180, r)
    s1 = gladko(Polygon([(-16, 0), (22, 0), (-22, 78), (-32, 78)]), 1)
    sz = klocek(-16.12, 22.12, -40, 40, -20, -2.35)
    brz = (k ^ klocek(-15.9, 21.9, -40, 40, -20, -4.8)).translate((0, 0, 2.4)).rotate((180, 0, 0))
    k -= sz + przod(box(-84.1, 3, -61.9, 40), -1.12, 1.12) - klocek(-120, -87.9, -40, 40, 0, 9)
    k -= suma(przod(R(2, 2.6, .8), -20, 20).translate((-52 + 5.4 * i, 0, 3)) for i in range(22)) - bok(P(0, 0, r - .7, 48), -90, 90)
    # kadlub drukuje sie z dwoch polowek przecietych poziomo pod oknami? przeciecie w osi, obie plasko
    G = k.trim_by_plane((0, 0, 1), 0)
    D = k.trim_by_plane((0, 0, -1), 0).rotate((180, 0, 0))
    X = [(-50.0, 0), (52.0, 0)]
    G -= suma(walec(1.95, -1, 5.6, x, y, n=16) for x, y in X)
    D -= suma(walec(1.95, -1, 5.6, x, y, n=16) for x, y in X) + walec(3.0, 0, 30, 0, 0, n=8)
    skr = prism(s1.union(affinity.scale(s1, 1, -1, origin=(0, 0))), 0, 2.5)
    skr = skr + klocek(-15.9, 21.9, -8.6, 8.6, 0, 2.5) + brz - walec(3.1, -1, 20, 0, 0, n=8) + suma(Manifold.batch_hull([bok(P(s * 30, 2.6, 4.0, 32).intersection(box(-99, 0, 99, 99)), -4, 14), klocek(-6, 16, s * 30 - 3, s * 30 + 3, 0, .1)]) for s in (-1, 1))
    st_ = prism(gladko(Polygon([(-84, 3), (-62, 3), (-74, 34), (-86, 34)]), 1).union(box(-84, 33, -76, 36)), 0, 2)
    st_ = st_.translate((84, -3, 0))
    sg = Polygon([(-94, 0), (-72, 0), (-88, 26), (-96, 26)])
    po = prism(gladko(sg.union(affinity.scale(sg, 1, -1, origin=(0, 0))), .8).difference(box(-84.1, -1.05, -75.9, 1.05)), 0, 1.9)
    ko = walec(1.88, 0, 10.6, n=16)
    ba = fazowany(P(0, 0, 32, 96), 0, 5, 1) - walec(3.02, 1, 20, n=8)
    pr = drazek(66, 2.95)
    m = k + skr.rotate((180, 0, 0)).translate((0, 0, -2.4)) + st_.transform(XZ).translate((-84, 1, 3)) + po.translate((0, 0, 34.05))
    w = m.translate((0, 0, 0)).rotate((0, -14, 0)).translate((0, 0, 66)) + ba + pr.rotate((0, -90, 0)).translate((2.7, 0, 34))
    return [("kadlub_gora|fuselage_top", G), ("kadlub_dol|fuselage_bottom", D), ("skrzydla|wings", skr), ("statecznik|fin", st_), ("ogon|tailplane", po), ("podstawa|base", ba), ("pret|rod", pr)] + wiele("kolek|pin", ko, 2), w


@dom(970, "Dwupłat 11 cm: dwa płaty na czterech słupkach, śmigło kręci się na wydrukowanym czopie.", "An 11 cm biplane: two wings on four struts and a propeller spinning on a printed pin.", kam=(-52, 26), zmiany=ZM)
def dwuplat():
    g = gladko(Polygon([(-52, 14), (-50, 20), (-20, 22), (4, 25), (30, 24), (36, 20), (36, 6), (30, 2), (-10, 2), (-48, 12)]), 1.4)
    k = bryla_boczna(g, 7.4, 1.6) - Manifold.batch_hull([klocek(-12, -2, -4.4, 4.4, 15, 16), klocek(-14, 0, -5.4, 5.4, 26, 27)])
    k -= klocek(-3.1, 21.1, -20, 20, 1, 3.65) + klocek(-60, -39.9, -20, 20, 14.9, 40) + klocek(-49.7, -41.3, -1.05, 1.05, 12.4, 40) + walec(2.6, 0, 20, n=32).rotate((0, 90, 0)).translate((26, 0, 13))
    pl = lambda h: prism(gladko(box(-12, -62, 12, 62), 9), 0, 2.5) - suma(prism(R(6.12, 2.62, .5), -1, 9).translate((0, s * 44, 0)) for s in (-1, 1))
    d = pl(0)
    u = pl(0)
    sl = prism(gladko(box(-3, 0, 3, 32), .4), 0, 2.5)
    sr = prism(gladko(box(-7, 0, 7, 3.4), .1), 0, .1)
    po = prism(gladko(box(-50, -20, -40, 20), 4).difference(box(-49.7, -1.02, -41.3, 1.02)), 0, 1.9)
    fi = prism(gladko(Polygon([(0, 0), (11.6, 0), (6, 17), (-4, 17), (-6, 6)]), 1).union(box(2.5, -4.3, 10.5, 1)), 0, 1.9)
    sm = suma(Manifold.batch_hull([klocek(3, 4, -2.4, 2.4, -.7, .7).rotate((44, 0, 0)), klocek(22, 23, -3, 3, -.6, .6).rotate((36, 0, 0))]).rotate((0, 0, 180 * i)) for i in range(2)).translate((0, 0, 1.75)) + walec(5, 0, 4, n=32) + walec(2.4, 3.9, 13, n=32)
    sm = sm.trim_by_plane((0, 0, 1), 0)
    from .pojazdy import kolo
    ko = kolo(7, 4, None, 0)
    no = prism(gladko(Polygon([(-9, 0), (9, 0), (3, -13), (-3, -13)]), 1).difference(P(0, -9.4, 0.1)), 0, 2.5)
    o = walec(2.8, 0, 28, n=48)
    no = bok(gladko(Polygon([(-6, 0), (6, 0), (9, -9), (-9, -9)]), .5), -4, 4)
    nz = bok(gladko(unary_union([box(-7.3, -1, 7.3, 3), Polygon([(-7.3, 2), (7.3, 2), (12, -9), (-12, -9)])]).difference(Polygon([(-4, -1), (4, -1), (7.6, -9.1), (-7.6, -9.1)])), .4), 0, 8)
    w = k.translate((0, 0, 16)) + d.translate((9, 0, 17.1)) + u.translate((9, 0, 17.1 + 29.6)) + suma(sl.transform(XZ).translate((9, s * 44 + 1.25, 17.1)) for s in (-1, 1)) + po.translate((0, 0, 31)) + fi.transform(XZ).translate((-52, .95, 32.95)) + sm.rotate((0, -90, 0)).translate((40.6, 0, 29))
    # podwozie: jedna czesc z osia
    pw = klocek(3, 15, -6.4, 6.4, 0, 2.4) + suma(Manifold.batch_hull([klocek(6, 12, min(s * 4, s * 6.4), max(s * 4, s * 6.4), 0, 1), klocek(3.6, 14.4, min(s * 9, s * 12), max(s * 9, s * 12), 9, 16)]) for s in (-1, 1)) - tunel(9.02, 11.63, 60, 3.0).rotate((0, 0, 0))
    kz = [("kolo_z_oska|wheel_with_axle", kolo(7, 4.4, 2 * 12.4 + 4.4 - 1.8, 0)), ("kolo|wheel", kolo(7, 4.4, None, 0))]
    w += pw.rotate((180, 0, 0)).translate((0, 0, 18)) + kz[0][1].rotate((-90, 0, 0)).translate((9, -12.4 - 4.4, 6.4)) + kz[1][1].rotate((90, 0, 0)).translate((9, 12.4 + 4.4, 6.4))
    k2 = k - suma(walec(1.95, 0, 8, x, 0, n=16) for x in ())
    pw = glowna(pw + klocek(4, 14, -1.9, 1.9, -0, .1))
    return [("kadlub|fuselage", k), ("plat_dolny|lower_wing", d), ("plat_gorny|upper_wing", u)] + wiele("slupek|strut", sl, 2) + [("ogon|tailplane", po), ("statecznik|fin", fi), ("smiglo|propeller", sm), ("podwozie|gear", pw)] + kz, w


@dom(971, "Balon 10 cm z koszem na czterech prętach i oczkiem na nitkę.", "A 10 cm balloon with a basket on four rods and an eye for a thread.", kam=(-60, 14), tyl=False, zmiany={**TYL, "wall_loops": "2", "sparse_infill_density": "5%"})
def balon():
    pk = [(0, 0), (12, 0), (16, 8), (30, 30), (39, 52), (41, 66), (37, 82), (25, 96), (12, 103), (0, 105)]
    b = Manifold()
    n = 12
    b = obrot(pk, 12)
    b = obrot(pk, 96)
    b -= suma(klocek(0, 60, -.5, .5, 4, 100).rotate((0, 0, 30 * i)) for i in range(n)) - obrot([(0, 0)] + [(max(x - 1.0, 0), z) for x, z in pk[1:-1]] + [(0, 104)], 96)
    K = [(7.2 * sx, 7.2 * sy) for sx in (-1, 1) for sy in (-1, 1)]
    b -= suma(walec(1.35, -1, 7, x, y, n=12) for x, y in K)
    b += przod(P(0, 107, 4.6).difference(P(0, 107.6, 2.2)), -1.6, 1.6)
    ko = pudlo(R(22, 22, 3), 15, 1.6, 1.6, .6) + suma(walec(2.7, 1, 15, x, y, n=20) for x, y in K) - suma(walec(1.35, 7, 40, x, y, n=12) for x, y in K) - suma(przod(box(-8, 3 + 3 * i, 8, 3.8 + 3 * i), -20, -10.4) for i in range(4))
    p = drazek(30, 1.32)
    return [("balon|envelope", b), ("kosz|basket", ko)] + wiele("pret|rod", p, 4), b.translate((0, 0, 32)) + ko + suma(p.rotate((0, 90, 0)).translate((x - 1.2, y, 22)) for x, y in K)


@dom(972, "Sterowiec 16 cm z gondolą i czterema statecznikami, dwa oczka na nitkę.", "A 16 cm airship with a gondola, four fins and two eyes for a thread.", kam=(-62, 18), zmiany={**TYL, "wall_loops": "2", "sparse_infill_density": "5%"})
def sterowiec():
    pk = [(0, 0), (6, 2), (14, 12), (20, 32), (23, 60), (22, 88), (17, 122), (10, 148), (5, 158), (0, 160)]
    k = obrot(pk, 64)
    k = k.rotate((0, 90, 0)).translate((-80, 0, 0)).mirror((1, 0, 0))
    st_ = prism(gladko(Polygon([(0, 0), (26, 0), (20, 20), (4, 24), (-4, 20)]), 1), 0, 2)
    # stateczniki wsuwane w szczeliny
    sc = suma((klocek(-68.1, -43.9, 6, 40, -1.05, 1.05)).rotate((q, 0, 0)) for q in (45, 135, 225, 315))
    k -= sc
    k -= suma(klocek(x - .5, x + .5, -40, 40, -40, 40) for x in range(-30, 31, 15)) - bok(P(0, 0, 19.6, 64), -30.6, 30.6) - Manifold()
    go = klocek(-18, 18, -5, 5, 0, .1)
    go = Manifold.batch_hull([prism(R(40, 11, 4), 0, .1), prism(R(46, 13, 5), 9, 9.1)]) + klocek(-14, 14, -2, 2, 9, 14) - suma(przod(R(4, 3.4, .6), -20, 20).translate((-14 + 7 * i, 0, 5.4)) for i in range(5)) + klocek(-20, 20, -4.4, 4.4, 2, 7)
    k -= klocek(-14.1, 14.1, -2.1, 2.1, -30, -16)
    G = k.trim_by_plane((0, 0, 1), 0) + suma(przod(P(x, z, 4).difference(P(x, z + .6, 1.8)), -1.6, 1.6) for x, z in ((-34, 21.4), (34, 20.6)))
    D = k.trim_by_plane((0, 0, -1), 0).rotate((180, 0, 0))
    X = [(-50.0, 0), (0, 0), (46.0, 0)]
    dz = suma(walec(2.05, -1, 6, x, y, n=16) for x, y in X)
    ko = walec(1.95, 0, 11, n=16)
    szt = prism(gladko(Polygon([(0, 0), (24, 0), (18, 26), (2, 28), (-4, 22)]), 1), 0, 2)
    w = k + suma(szt.translate((-68, 6, -1)).rotate((q, 0, 0)) for q in (45, 135, 225, 315)) + go.translate((0, 0, -31.4))
    w += suma(przod(P(x, z, 4).difference(P(x, z + .6, 1.8)), -1.6, 1.6) for x, z in ((-34, 21.4), (34, 20.6)))
    return [("gora|top", G - dz), ("dol|bottom", D - dz), ("gondola|gondola", go)] + wiele("statecznik|fin", szt, 4) + wiele("kolek|pin", ko, 3), w.translate((0, 0, 34))


@dom(973, "Prom 15 cm z otwieraną ładownią: dwie klapy na zawiasach, w środku mały satelita.", "A 15 cm shuttle with an opening cargo bay: two hinged doors and a small satellite inside.", kam=(-56, 28), zmiany=LEKKI)
def prom():
    R_ = 15.0
    ks = gladko(Polygon([(-R_, 0), (R_, 0), (R_, 14), (R_ * .72, 23), (0, 28), (-R_ * .72, 23), (-R_, 14)]), 2)
    k = Manifold.batch_hull([bok(ks, -58, 40), bok(affinity.scale(ks, .55, .5, origin=(0, 0)), 70, 71), Manifold.sphere(5, 24).translate((78, 0, 7))]).trim_by_plane((0, 0, 1), 0)
    k += prism(gladko(Polygon([(44, -R_), (-20, -R_ - 8), (-52, -46), (-66, -46), (-66, 46), (-52, 46), (-20, R_ + 8), (44, R_)]), 2), 0, 4)
    k += przod(gladko(Polygon([(-56, 17), (-34, 22), (-56, 54), (-70, 54), (-69, 31)]), 1), -2.2, 2.2) + suma(Manifold.batch_hull([bok(P(s * 9, 26, 5, 32), -58, -42), klocek(-58, -42, s * 9 - 5, s * 9 + 5, 14, 15)]) for s in (-1, 1))
    k -= suma(bok(P(y, z, 4.4, 32), -70, -55).translate((0, 0, 0)) for y, z in ((-7, 9), (7, 9), (0, 19)))
    k -= klocek(-34, 32, -11, 11, 6, 40) + klocek(-34, 32, -40, 40, 21, 40)
    k -= Manifold.batch_hull([klocek(50, 51, -8, 8, 17, 26), klocek(58, 59, -6, 6, 13, 20)]) - Manifold.batch_hull([klocek(48, 49, -8, 8, 13, 23.4), klocek(58, 59, -6, 6, 9, 16.6)])
    # zawiasy: ucha na burcie, kolek z preta
    zy, zz = 15.4, 21.0
    u = lambda x0, x1, s: bok(P(s * zy, zz, 2.6, 24).union(Polygon([(s * (zy + 2.4), zz), (s * (zy - 2.6), zz), (s * (zy - 2.6), zz - 6), (s * (zy - .4), zz - 6)])), x0, x1) - bok(P(s * zy, zz, 1.35, 16), x0 - 1, x1 + 1)
    X1 = ((-32, -27), (-3.4, 1.6), (25, 30))
    X2 = ((-21.6, -16.6), (7, 12), (19.7, 24.7))
    k += suma(u(a, b, s) for a, b in X1 for s in (-1, 1))
    dr = gladko(LineString([(zy - 2.0, 1.2), (10.6, 3.6), (.3, 6.2)]).buffer(1.2, cap_style=2), .1)
    kl = bok(dr, -33.6, 31.6) + suma(bok(P(zy, 0, 2.6, 24).union(box(zy - 3, 0, zy, 2.4)), a, b) + Manifold.batch_hull([bok(P(zy, 0, 2.6, 24).union(box(zy - 3, 0, zy, 2.4)), a, a + .1), bok(box(zy - 3.4, .8, zy - 2.6, 2.0), a - 4.9, a - 4.8)]) for a, b in X2)
    kl = kl - suma(bok(P(zy, 0, 3.1, 24).union(box(zy - 1, -4, zy + 9, 9)), a - .3, b + .3) for a, b in X1) - bok(P(zy, 0, 1.35, 16), -60, 60)
    kd = kl
    # klapa drukuje sie na koncu (na sztorc wzdluz x), profil jest staly
    kl_ = kl.rotate((0, -90, 0))
    p = drazek(63, 1.3)
    sa = klocek(-5, 5, -5, 5, 0, 12) + klocek(-24, 24, -5, 5, 0, 1.6) + walec(4, 11.9, 14, r2=6, n=32) - walec(4.6, 13, 20, r2=5, n=32)
    ot = lambda s, f: (kl if s > 0 else kl.mirror((0, 1, 0))).translate((0, -s * zy, 0)).rotate((-s * f, 0, 0)).translate((0, s * zy, zz))
    w = k + ot(1, 0) + ot(-1, 120) + suma(p.translate((0, s * zy, zz - 1.2)) for s in (-1, 1)) + sa.translate((0, 0, 8))
    return [("prom|shuttle", k), ("klapa_lewa|door_left", kl_), ("klapa_prawa|door_right", kl.mirror((0, 1, 0)).rotate((0, -90, 0)))] + wiele("pret|rod", p, 2) + [("satelita|satellite", sa)], w


@dom(974, "Łazik 12 cm na sześciu kołach. Wahacze z obu stron uginają się na nierównościach, a maszt z kamerą się obraca." + MALE[0], "A 12 cm rover on six wheels. Rockers on both sides follow bumps and the camera mast turns." + MALE[1], kam=(-52, 26), zmiany=ZM)
def lazik():
    b = fazowany(R(74, 44, 4), 0, 16, 1) - suma(walec(3.2, -40, 40, n=8).rotate((90, 0, 0)).translate((0, 0, 8)) for _ in (0,)) - walec(2.7, 6, 30, 26, 12, n=32)
    b += klocek(-34, 14, -18, 18, 15.9, 17.4) - suma(klocek(-34 + 9.6 * i, -33.4 + 9.6 * i, -18, 18, 16.6, 30) for i in range(1, 5)) - suma(klocek(-34, 14, y - .3, y + .3, 16.6, 30) for y in (-6, 6))
    r = 12.0
    # wahacz: trojkat z trzema kolkami na kola i otworem w srodku
    X = [(-44.0, 0), (0.0, 0), (44.0, 0)]
    g = gladko(unary_union([LineString([(-44, 0), (-22, 16), (0, 0)]).buffer(3.2), LineString([(-22, 16), (6, 22), (44, 0)]).buffer(3.2), P(0, 18, 5.4)] + [P(x, y, 5) for x, y in X]), .8)
    wa = prism(g.difference(P(0, 18, 3.05, 2)), 0, 5) + suma(oska(8.4, x, y, 4.9, 2.6) for x, y in X)
    k = obrot([(2.85, 0), (r - 1, 0), (r, 1), (r, 7.4), (r - 1, 8.4), (2.85, 8.4)], 72) - prism(unary_union([przes(box(r - 1, -.8, r + 1, .8), 0, 0, 20 * i) for i in range(18)]), -1, 9) - prism(unary_union([przes(P(7, 0, 1.9, 20), 0, 0, 60 * i) for i in range(6)]), -1, 9)
    o = drazek(55.6, 3.0)
    ma = walec(2.6, 0, 34, n=32) + Manifold.batch_hull([walec(2.6, 33.9, 34, n=32), klocek(-3, 6, -8, 8, 40, 48)])
    ma -= suma(walec(2.2, 0, 9, n=24).rotate((0, 90, 0)).translate((4.6, s * 4.4, 44)) for s in (-1, 1))
    an = walec(1.95, 0, 14, n=20) + obrot([(0, 13.9), (2, 13.9), (9, 20), (9, 21.4), (0, 16.4)], 48)
    b -= walec(2.05, 8, 30, 26, -12, n=20)
    zz = 20.0
    w = b.translate((0, 0, zz + 2)) + o.rotate((0, 0, 90)).translate((0, 0, zz + 10 - 2.8)) + ma.rotate((0, 0, -20)).translate((26, 12, zz + 8.4)) + an.translate((26, -12, zz + 10.4))
    for s in (-1, 1):
        q = wa.transform(XZ) if s < 0 else wa.transform(XZ) if s < 0 else wa.transform(np.array([[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0]], float))
        w += q.translate((0, s * 22.6, r)) + suma(k.rotate((90 if s < 0 else -90, 0, 0)).translate((x, s * 27.7, r)) for x, _ in X)
    return [("korpus|body", b), ("os|axle", o), ("wahacz_lewy|rocker_left", wa), ("wahacz_prawy|rocker_right", wa.mirror((1, 0, 0)))] + wiele("kolo|wheel", k, 6) + [("maszt|mast", ma), ("antena|antenna", an)], w


@dom(975, "Cztery moduły, węzeł i cztery panele słoneczne. Wszystkie złącza są takie same, więc budujesz, jak chcesz.", "Four modules, a node and four solar panels. All connectors are the same, so build it your way.", kam=(-56, 26), zmiany=LEKKI)
def stacja():
    r = 13.0
    gn = lambda: walec(5.12, -.1, 7.4, n=8)
    mo = lambda L: fazowany(P(0, 0, r, 64), 0, L, 1.6) - gn() - gn().mirror((0, 0, 1)).translate((0, 0, L)) - suma(obrot([(r - .8, z), (r + 2, z), (r + 2, z + 1.2), (r - .8, z + 1.2)], 64) for z in np.arange(9, L - 8, 9))
    M1, M2 = mo(56), mo(40)
    a = 28.0
    we = Manifold.batch_hull([klocek(-a / 2, a / 2, -a / 2 + 5, a / 2 - 5, 5, a - 5), klocek(-a / 2 + 5, a / 2 - 5, -a / 2, a / 2, 5, a - 5), klocek(-a / 2 + 5, a / 2 - 5, -a / 2 + 5, a / 2 - 5, 0, a)])
    we -= gn() + gn().mirror((0, 0, 1)).translate((0, 0, a)) + suma(walec(5.12, a / 2 - 7.4, a, n=8).rotate((0, 90, 0)).rotate((0, 0, 90 * i)).translate((0, 0, a / 2)) for i in range(4))
    zl = drazek(14.2, 5.0)
    ok = P(0, 0, 5.0, 2)
    pa = prism(gladko(box(6, -14, 74, 14), 1), 0, 2.4) - prism(unary_union([box(6 + 11.3 * i - .3, -14, 6 + 11.3 * i + .3, 14) for i in range(1, 6)] + [box(6, -.3, 74, .3)]), 1.8, 9) + bok(affinity.translate(ok, 0, 4.62).intersection(box(-9, 0, 9, 20)), -7, 0) + Manifold.batch_hull([klocek(-.1, 0, -4.6, 4.6, 0, 9), klocek(9, 10, -4.6, 4.6, 0, 2.4)])
    w = we.translate((0, 0, -a / 2)) + suma(m.rotate((0, 90, 0)).translate((x, 0, 0)) for m, x in ((M1, a / 2 + .2), (M1, -a / 2 - 56.2))) + suma(M2.rotate((90 * s, 0, 0)).translate((0, -s * (a / 2 + .2), 0)) for s in (-1, 1)) + suma(pa.translate((0, 0, -4.6)).rotate((0, 0, 180 * (s < 0))).translate((s * (a / 2 + 56.6), 0, 0)) for s in (-1, 1)) + suma(pa.translate((0, 0, -4.6)).rotate((0, 0, 90 * s)).translate((0, s * (a / 2 + 40.6), 0)) for s in (-1, 1))
    return wiele("modul_dlugi|module_long", M1, 2) + wiele("modul_krotki|module_short", M2, 2) + [("wezel|node", we)] + wiele("zlacze|connector", zl, 4) + wiele("panel|solar_panel", pa, 4), w.translate((0, 0, 16))
