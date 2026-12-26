"""Rosliny, balkon, piwnica i garaz: 502-550."""
from .domowe import *  # noqa: F403

ZM = {**TYL, "wall_loops": "4"}
MOC = {**TYL, "wall_loops": "6", "sparse_infill_density": "25%"}
WK = (" Przykręcasz na wkręty 4 mm z kołkami.", " Fix it with 4 mm screws and wall plugs.")
NIE = (" Na wydruku jeszcze niesprawdzone.", " Not yet tested on a real print.")


def _donica(g0, h, sk=1.32, s=1.6, dno=2.4, odplyw=True, skr=0.0):
    """Doniczka z dowolnego obrysu, rozszerza sie ku gorze."""
    m = skret(g0, h, skr, sk, 1.0) - skret(g0.buffer(-s), h, skr, sk, 1.0).translate((0, 0, dno)) ^ klocek(-300, 300, -300, 300, 0, h)
    if odplyw:
        m -= suma(walec(2.6, -1, 9, 16 * np.cos(q), 16 * np.sin(q), n=20) for q in np.radians(range(0, 360, 60))) + walec(2.6, -1, 9, n=20)
    return m


@dom(502, "Na roślinę w doniczce 9-10 cm. Ma otwory na wodę, więc postaw ją na spodku z zestawu.", "For a plant in a 9 to 10 cm pot. It has drain holes, so stand it on the saucer that comes with it.", kam=(-60, 24), tyl=False)
def geometryczna():
    n = 9
    a = lambda r, z, k: [(r * np.cos(2 * np.pi * (i + k) / n), r * np.sin(2 * np.pi * (i + k) / n), z) for i in range(n)]
    f = lambda d: Manifold.hull_points(np.array(a(36 - d, 0, 0) + a(56 - d, 46, .5) + a(50 - d, 104, 0)))
    w = Manifold.hull_points(np.array(a(33.6, 2.4, 0) + a(53.6, 46.6, .5) + a(47.6, 104.1, 0)))
    m = f(0) - w - suma(walec(2.6, -1, 9, 14 * np.cos(q), 14 * np.sin(q), n=20) for q in np.radians(range(0, 360, 72)))
    sp = obrot([(0, 0), (50, 0), (56, 12), (54.2, 12.4), (48.6, 1.8), (0, 1.8)], n)
    return [("doniczka|pot", m), ("spodek|saucer", sp)], sp + m.translate((0, 0, 2))


@dom(503, "Kocia głowa 11 cm, liście wyrastają między uszami. Bez otworów: to osłonka na doniczkę 9 cm.", "An 11 cm cat head with leaves growing between the ears. No drain holes: it is a cover for a 9 cm pot.", kam=(-84, 18), tyl=False)
def kot_doniczka():
    r = 56.0
    k = Manifold.batch_hull([walec(40, 0, .1, n=96), walec(54, 22, 22.1, n=96), walec(r, 46, 60, n=96), walec(52, 92, 92.1, n=96)])
    ucho = lambda s: Manifold.batch_hull([Manifold.sphere(3, 16).translate((s * 40, -14, 118)), klocek(s * 34 - 14, s * 34 + 14, -30, -2, 80, 84)])
    m = k + ucho(-1) + ucho(1)
    m -= Manifold.batch_hull([walec(37, 2, 2.1, n=96), walec(51.4, 22, 22.1, n=96), walec(r - 2.4, 46, 60, n=96), walec(49.4, 93, 93.1, n=96)]) + walec(49.4, 92, 160, n=96)
    tw = unary_union([krzywa2([(s * 30, 58), (s * 22, 52), (s * 14, 58)], 30).buffer(1.2) for s in (-1, 1)] + [Polygon([(-4, 46), (4, 46), (0, 41)]).buffer(.8), krzywa2([(-9, 36), (-4.5, 33), (0, 38), (4.5, 33), (9, 36)], 40).buffer(1.0)] + [LineString([(s * 26, 42 + d), (s * 46, 44 + 2.6 * d)]).buffer(.8) for s in (-1, 1) for d in (-3, 3)])
    return [("oslonka|planter", m - (przod(tw, -90, 0) - Manifold.batch_hull([walec(39, 0, .1, n=96), walec(52.8, 22, 22.1, n=96), walec(r - 1.1, 46, 60, n=96), walec(50.8, 92, 92.1, n=96)])))]


@dom(504, "Na doniczkę do 9 cm. Plecy są płaskie, wisi na jednym wkręcie 4 mm." + NIE[0], "For a pot up to 9 cm wide. The back is flat and it hangs on one 4 mm screw." + NIE[1], kam=(-56, 22), tyl=False)
def scienna_don():
    g = lambda r: P(0, 0, r, 96).intersection(box(-99, -99, 99, r * .62))
    m = Manifold.batch_hull([prism(g(30), 0, .1), prism(affinity.translate(g(54), 0, -14.9), 92, 92.1)]) - Manifold.batch_hull([prism(g(28), 2.2, 2.3), prism(affinity.translate(g(52), 0, -14.9), 92.1, 92.2)])
    y = 30 * .62
    m += przod(gladko(Polygon([(-24, 0), (24, 0), (40, 92), (12, 118), (-12, 118), (-40, 92)]), 8), y - 3.4, y)
    m -= przod(P(0, 104, 4.7).union(box(-2.3, 104, 2.3, 111)).union(P(0, 111, 2.3)), 0, 99)
    return [("doniczka|planter", m)]


@dom(505, "Trzy stopnie na doniczki do 9 cm: 0, 5 i 10 cm. Półki wciskasz na boki.", "Three steps for pots up to 9 cm wide: 0, 5 and 10 cm. The shelves press onto the sides.", kam=(-56, 24))
def trzy_doniczki():
    b = Polygon([(0, 0), (112, 0), (112, 98), (56, 98), (56, 48), (0, 48)]).difference(gladko(Polygon([(10, 10), (46, 10), (46, 36), (10, 36)]), 5)).difference(gladko(Polygon([(66, 10), (100, 10), (100, 86), (66, 86)]), 5))
    b = prism(b.union(box(18, 46, 38, 50.4)).union(box(74, 96, 94, 100.4)), 0, 4.4)
    g = R(230, 56, 6)
    p = prism(g.difference(siatka(g, 18, 4, 1.1, 6).difference(unary_union([box(s * 96 - 9, -40, s * 96 + 9, 40) for s in (-1, 1)]))), 0, 2.4) + prism(box(-112, -28, 112, -26.2).union(box(-112, 26.2, 112, 28)), 0, 7)
    p -= suma(klocek(s * 96 - 2.3, s * 96 + 2.3, -10.13, 10.13, -1, 5) for s in (-1, 1))
    return wiele("bok|side", b, 2) + wiele("polka|shelf", p, 2), suma(stoi(b, s * 96 - 2.2) for s in (-1, 1)) + p.translate((0, 28, 48)) + p.translate((0, 84, 98))


def _pet(h, dol=0.0):
    """Gwint wewnetrzny na butelke PET 28 mm, do odejmowania."""
    return skret(P(.55, 0, 13.6, 64), h, 360 * h / 2.7, co=.2).translate((0, 0, dol))


@dom(507, "Nakręcasz na butelkę PET (gwint 28 mm): siedem drobnych otworów zmienia ją w konewkę. Mały otwór z boku wpuszcza powietrze.", "Screws onto a PET bottle (28 mm thread): seven tiny holes turn it into a watering can. A small side hole lets air in.", kam=(-55, 26), tyl=False, zmiany=ZM)
def konewka():
    m = fazowany(fala(18, .6, 24), 0, 14, .8) + walec(18, 13.9, 34, r2=26, n=64) + walec(26, 33.9, 36, n=64)
    m -= _pet(12, -.5) + walec(12.4, 11, 16, n=64) + walec(12.4, 15.9, 33.6, r2=23.6, n=64)
    m -= suma(walec(.9, 30, 40, r * np.cos(q), r * np.sin(q), n=10) for r, k in ((0, 1), (9, 6), (17, 11)) for q in np.linspace(0, 2 * np.pi, k, endpoint=False))
    d = m.rotate((180, 0, 0)).translate((0, 0, 36))
    return wiele("koncowka|rose", d, 2), d + m.translate((64, 0, 0))


@dom(508, "Sześć obręczy na patyk 6 mm (`D`). Otwarta obręcz obejmuje łodygę i nie wrzyna się w nią.", "Six rings for a 6 mm stick (`D`). The open ring goes around the stem without cutting in.", kam=(-65, 40), tyl=False)
def pedy():
    D = 6.0
    g = P(0, 0, 19).difference(P(0, 0, 16.4)).difference(Polygon([(0, 0), (30, 6), (30, -6)])).union(P(-22.6, 0, D / 2 + 2.6)).difference(P(-22.6, 0, D / 2 + .05)).difference(Polygon([(-22.6, 0), (-32, 5), (-32, -5)]))
    m = prism(gladko(g, .5), 0, 7)
    return wiele("obrecz|ring", m, 6), rowno([m] * 6, 52, 3, 44)


@dom(510, "Dwadzieścia klipsów: jedna strona łapie sznurek do 4 mm, druga łodygę do 14 mm.", "Twenty clips: one side grips a cord up to 4 mm, the other a stem up to 14 mm.", kam=(-68, 44), tyl=False)
def klipsy_ped():
    g = P(0, 0, 9).difference(P(0, 0, 7.2)).difference(Polygon([(0, 0), (20, 6), (20, -6)])).union(P(-10.6, 0, 3.8)).difference(P(-10.6, 0, 1.9)).difference(Polygon([(-10.6, 0), (-18, 2.4), (-18, -2.4)]))
    m = prism(gladko(g, .3), 0, 6)
    return wiele("klips|clip", m, 20), rowno([m] * 20, 30, 7, 24)


@dom(511, "Na szklankę o średnicy 65-90 mm. Pestka awokado leży w wianku, a jej spód dotyka wody. Kiełek pojawia się po 3-6 tygodniach.", "For a glass 65 to 90 mm wide. The avocado seed sits in the ring with its bottom in the water. The sprout takes 3 to 6 weeks.", kam=(-60, 34), tyl=False)
def pestka():
    g = P(0, 0, 50, 96).difference(P(0, 0, 45.4, 96)).union(P(0, 0, 20, 64)).union(unary_union([przes(box(0, -2.4, 48, 2.4), 0, 0, 60 * i) for i in range(6)])).difference(P(0, 0, 15.5, 64))
    m = prism(gladko(g, 1.4), 0, 2.6) + obrot([(15.5, 0), (17.6, 0), (20, 12), (18, 12)], 64) + suma(klocek(29.5, 31.1, -4, 4, 2, 9).rotate((0, 0, 60 * i)) for i in range(6))
    return [("szalka|seed_ring", m)]


@dom(512, "Sześć komór 5 x 5 cm. Dna są luźne: popychasz je palcem od spodu i sadzonka wychodzi z całą bryłą ziemi.", "Six 5 x 5 cm cells with loose floors: push one from below and the seedling comes out with its soil.", kam=(-60, 34), tyl=False)
def rozsada():
    m = Manifold()
    a = Manifold.batch_hull([prism(R(46, 46, 5), 0, .1), prism(R(55, 55, 5), 54, 54.1)]) - Manifold.batch_hull([prism(R(43.6, 43.6, 4), -.1, 0), prism(R(52.6, 52.6, 4), 54.1, 54.2)]) + prism(R(45, 45, 4).difference(R(34, 34, 3)), 0, 1.2)
    for i in range(6):
        m += a.translate(((i % 3 - 1) * 55, (i // 3 - .5) * 55, 0))
    m += prism(R(170, 116, 6).difference(unary_union([affinity.translate(R(53, 53, 4), (i % 3 - 1) * 55, (i // 3 - .5) * 55) for i in range(6)])), 52, 54.1) ^ prism(R(165.5, 110.5, 5), 0, 60)
    d = prism(R(42.6, 42.6, 3.6).difference(unary_union([P(x, y, 1.6, 12) for x in (-12, 0, 12) for y in (-12, 0, 12)])), 0, 1.6)
    return [("tacka|tray", m)] + wiele("dno|floor", d, 6), m + suma(d.translate(((i % 3 - 1) * 55, 90, 0)) for i in range(3))


@dom(513, "Na krawędź skrzynki do 6 mm (`T`). Butelkę wieszasz za spust. Dwie sztuki.", "For a planter edge up to 6 mm thick (`T`). The bottle hangs by its trigger. You get two.", kam=(-50, 26), tyl=False, zmiany=ZM)
def zraszacz():
    T = 6.0
    m = zawieszka(T, 10, 34, unary_union([krzywa2([(-1, -2), (-14, -8), (-26, -4), (-32, 8)], 40).buffer(3.4), Polygon([(-1, 0), (-14, -8), (-1, -10)])]), 26)
    return wiele("hak|hook", m, 2), stoi(m) + stoi(m, 60)


@dom(514, "Na barierkę 40 mm (`B`) i skrzynkę do 18 cm szerokości. Jeden plik to jeden wspornik, wydrukuj dwa. Razem do 8 kg z ziemią, a skrzynkę zawsze wieszaj do środka balkonu i zabezpiecz opaską. PETG albo ASA." + NIE[0], "For a 40 mm railing (`B`) and boxes up to 18 cm wide. One file is one bracket, print two. Up to 8 kg with soil. Always hang the box on the inside of the balcony and secure it with a cable tie. PETG or ASA." + NIE[1], kam=(-46, 24), zmiany={**TYL, "wall_loops": "8", "sparse_infill_density": "35%"})
def skrzynka_bal():
    B = 40.5
    g = unary_union([box(-8, -130, 0, 8), box(-8, 0, B + 8, 8), box(B, -40, B + 8, 8), box(-192, -130, 0, -121), box(-192, -130, -184, -92), Polygon([(-8, -34), (-8, -52), (-60, -123), (-84, -123)])])
    m = profil(gladko(g, 2), 24, 2)
    A = np.array([[0, 0, 1, 0], [1, 0, 0, 0], [0, 1, 0, 0]], float)
    return [("wspornik|bracket", m)], m.transform(A) + m.transform(A).translate((160, 0, 0))


@dom(515, "Na barierkę do 42 mm (`B`) i donicę dowolnej średnicy: przewlekasz pasek albo gumę przez oczko. Dwie sztuki, PETG.", "For a railing up to 42 mm (`B`) and any pot: thread a strap or elastic through the eye. You get two, PETG.", kam=(-60, 34), tyl=False, zmiany=MOC)
def wiatr():
    B = 42.0
    g = P(0, 0, B / 2 + 5, 96).difference(P(0, 0, B / 2 + .2, 96)).difference(Polygon([(0, 0), (60, 34), (60, -34)])).union(affinity.translate(R(16, 40, 5), -B / 2 - 10, 0)).difference(affinity.translate(R(5, 28, 2.2), -B / 2 - 12, 0)).difference(P(0, 0, B / 2 + .2, 96))
    m = fazowany(gladko(g, 1), 0, 24, 1.6)
    return wiele("klips|clip", m, 2), m + m.translate((80, 0, 0))


@dom(516, "Trzy sześciokątne ramki 12 cm łączone w plaster. Do środka wkładasz pocięte łodygi, szyszki i drewno. Powieś w słońcu, pod daszkiem.", "Three 12 cm hexagon frames that join into a honeycomb. Fill them with cut stems, cones and wood. Hang them in the sun under a roof.", kam=(-70, 20), tyl=False)
def owady():
    a = szesciokat(52)
    m = prism(a, 0, 70) - prism(a.buffer(-2), 3, 99) - prism(siatka(a.buffer(-10), 18, 5, 1.1, 2), -1, 9)
    x = gladko(unary_union([box(-6, 1.05, 6, 3.2), box(-6, -3.2, 6, -1.05), box(4, -3.2, 6, 3.2)]), .3)
    k = prism(x, 0, 14)
    s60 = 104.0
    wid = suma(m.rotate((90, 0, 0)).translate(p) for p in ((0, 0, 0), (s60 * np.cos(np.pi / 3), 0, s60 * np.sin(np.pi / 3)), (s60, 0, 0)))
    return wiele("ramka|frame", m, 3) + wiele("klips|clip", k, 4), wid


@dom(517, "Tacka 10 cm z odpływem, cztery słupki i daszek. PETG albo ASA na dwór. Czyść gorącą wodą co tydzień, żeby ptaki nie chorowały.", "A 10 cm tray with drain holes, four posts and a roof. PETG or ASA outdoors. Clean it with hot water weekly to keep birds healthy.", kam=(-55, 18), tyl=False)
def karmnik():
    t = fazowany(R(100, 100, 12), 0, 21, 1).trim_by_plane((0, 0, -1), -20) - prism(R(96, 96, 10), 2.4, 40)
    X = [(sx * 39, sy * 39) for sx in (-1, 1) for sy in (-1, 1)]
    t += suma(walec(8, 2, 20, x, y, n=32) - walec(5.15, 2.4, 30, x, y, n=8) for x, y in X) - suma(walec(1.6, -1, 9, x, y, n=12) for x in (-16, 0, 16) for y in (-16, 0, 16))
    d = Manifold.batch_hull([prism(R(140, 140, 10), 0, 2), prism(R(20, 20, 4), 60, 61)]) - Manifold.batch_hull([prism(R(136.4, 136.4, 9), -.1, 1.9), prism(R(16, 16, 3), 57.6, 58)])
    d += suma((walec(9, 0, 56, x, y, n=32) ^ Manifold.batch_hull([prism(R(139, 139, 10), 0, 2), prism(R(20, 20, 4), 60, 61)])) - walec(5.15, -1, 12, x, y, n=8) for x, y in X)
    d += przod(P(0, 66, 9).difference(P(0, 67, 4.6)).union(box(-9, 56, 9, 62)).difference(P(0, 67, 4.6)), -3, 3)
    s_ = drazek(118, 5.0)
    return [("tacka|tray", t)] + wiele("slupek|post", s_, 4) + [("daszek|roof", d)], t + d.translate((0, 0, 108)) + suma(s_.rotate((0, 90, 0)).translate((x - 4.6, y, 61.4)) for x, y in X)


@dom(518, "Miska 16 cm z kamykami z plastiku: pszczoły siadają na nich i piją, a nie toną. Wodę wymieniaj codziennie. PETG.", "A 16 cm dish with printed pebbles: bees land on them and drink without drowning. Change the water daily. PETG.", kam=(-60, 34), tyl=False, zmiany=ZM)
def pszczoly():
    m = obrot([(0, 0), (70, 0), (80, 20), (78, 21), (68.6, 2.4), (0, 2.4)], 128)
    q = np.random.default_rng(4)
    K, i = [], 0
    while len(K) < 26 and i < 2000:
        i += 1
        x, y, r = q.uniform(-62, 62), q.uniform(-62, 62), q.uniform(6, 12)
        if np.hypot(x, y) < 64 - r and all(np.hypot(x - a, y - b) > (r + c) * .92 for a, b, c in K):
            K.append((x, y, r))
    return [("poidelko|dish", m + suma(Manifold.sphere(r, 20).scale((1, 1, 1.05)).translate((x, y, 5)).trim_by_plane((0, 0, 1), 1) for x, y, r in K))]


@dom(519, "Szerokość 5 cm, długość 21 cm. Zębaty brzeg rozcina worek z ziemią.", "5 cm wide and 21 cm long. The toothed edge opens the bag of soil.", kam=(-60, 30), tyl=False, zmiany=MOC)
def lopatka():
    r = 27.0
    m = (walec(r, 0, 118, n=96) - walec(r - 2.6, 3, 130, n=96)) - klocek(-60, 60, 4, 60, 26, 200)
    m -= bok(Polygon([(-40, 130), (-40, 92), (10, 130)]), -60, 60)
    m += walec(r, 0, 3, n=96)
    ra = Manifold.batch_hull([walec(13, 0, 1, n=48), walec(15, 40, 41, n=48), walec(12, 92, 93, n=48)]) - walec(3, -40, 40, n=16).rotate((90, 0, 0)).translate((0, 0, 84))
    ra += walec(8, 92.9, 104, n=8)
    m += obrot([(0, 2.9), (12, 2.9), (10.6, 14), (0, 14)], 48)
    m -= walec(8.15, -1, 11.4, n=8)
    return [("lyzka|scoop", m), ("raczka|handle", ra)], (m.translate((0, 0, 93)) + ra).rotate((90, 0, 0)).translate((0, 0, 27))


@dom(520, "Dziesięć kołków co 5 cm: wciskasz w ziemię i masz równe dołki 12 mm.", "Ten pegs 5 cm apart: press it into the soil for even 12 mm holes.", kam=(-60, 30), tyl=False)
def siew():
    m = fazowany(R(236, 74, 10), 0, 4, .8) - prism(siatka(R(226, 64, 8), 22, 6, 1.1, 4).difference(unary_union([P(-100 + 50 * i, s * 22, 9) for i in range(5) for s in (-1, 1)])), -1, 9)
    m += suma(walec(5.4, 3.9, 16, -100 + 50 * i, s * 22, r2=2, n=32) for i in range(5) for s in (-1, 1))
    u = profil(unary_union([krzywa2([(-40, 2), (-32, 26), (0, 34), (32, 26), (40, 2)], 60).buffer(6), box(-50, 0, -30, 6), box(30, 0, 50, 6)]).intersection(box(-99, -3.8, 99, 99)), 20, 3)
    m -= suma(klocek(s * 40 - 10.1, s * 40 + 10.1, -10.1, 10.1, -1, 9) for s in (-1, 1))
    return [("plytka|plate", m), ("raczka|handle", u)], m.rotate((180, 0, 0)).translate((0, 0, 20)) + u.transform(XZ).translate((0, 10, 16))


@dom(521, "Dwanaście przegródek z miesiącami, na torebki 8 x 12 cm.", "Twelve compartments with months for 8 x 12 cm packets.", kam=(-58, 34), tyl=False)
def nasiona(en=False):
    M = "JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split() if en else "STY LUT MAR KWI MAJ CZE LIP SIE WRZ PAŹ LIS GRU".split()
    m = pudlo(R(100, 222, 6), 74, 1.4, 1.2)
    for i in range(12):
        y = -110 + 18.3 * i
        if i:
            m += klocek(-49.4, 49.4, y - .6, y + .6, .5, 72)
        z = przod(gladko(box(-14, 60, 14, 90), 4), y + .6 - .0, y + 2.4) if i else przod(gladko(box(-14, 60, 14, 90), 4), y + .2, y + 2.0)
        x = -30 + 30 * (i % 3)
        m += (z - przod(affinity.translate(zmiesc(M[i], 8, 24), 0, 81), y - 5, (y if i else y - .4) + 1.2)).translate((x, 0, 0))
    return [("pudelko|box", m)]


@dom(522, "Kreski co 2 mm deszczu, do 40 mm. Lejek ma dwa razy większą średnicę niż rurka, więc 1 mm deszczu to 4 mm w środku. PETG, wbij w ziemię.", "Marks every 2 mm of rain up to 40 mm. The funnel is twice as wide as the tube, so 1 mm of rain fills 4 mm. PETG, push it into the soil.", kam=(-60, 14), tyl=False, zmiany=ZM)
def deszcz():
    ri = 17.0
    Ro = 2 * ri
    z0 = 6.0
    r = walec(ri + 1.8, 0, z0 + 166, n=96) - walec(ri, z0, 300, n=96)
    lej = obrot([(ri, z0 + 165.9), (ri + 1.8, z0 + 165.9), (Ro + 1.8, z0 + 184), (Ro + 1.8, z0 + 196), (Ro, z0 + 196), (Ro, z0 + 184.8)], 128)
    kr = suma(klocek(6 if i % 5 else 2, 14, -40, -ri - 1.2, z0 + 8 * i - .35, z0 + 8 * i + .35) for i in range(1, 21))
    m = r + lej - (kr ^ (walec(ri + 3, 0, 300, n=96) - walec(ri + 1.2, 0, 300, n=96)))
    return [("deszczomierz|gauge", m)]


@dom(523, "Na stół do 30 mm (`T`). Osiem klipsów, PETG lepiej znosi słońce.", "For tables up to 30 mm thick (`T`). Eight clips; PETG copes better with the sun.", kam=(-55, 32), tyl=False, zmiany=ZM)
def obrus():
    T = 30.0
    g = unary_union([box(-3.4, -3, 0, T + 3), Polygon([(-3.4, T), (30, T - 1.6), (34, T + 2), (30, T + 1.8), (-3.4, T + 3.4)]), Polygon([(-3.4, -3.4), (30, -1.8), (34, -2), (30, 1.6), (-3.4, 0)])])
    m = profil(gladko(g, .6), 20, .8)
    return wiele("klips|clip", m, 8), rowno([m.transform(LEZY)] * 8, 34, 4, 52)


@dom(524, "Na barierkę do 45 mm (`B`), kubek do 86 mm. PETG. Zawsze wieszaj do środka balkonu.", "For a railing up to 45 mm wide (`B`) and a mug up to 86 mm. PETG. Always hang it on the inside of the balcony.", kam=(-52, 28), zmiany=ZM)
def kubek_bal():
    B = 45.0
    h = profil(unary_union([box(-5, -74, 0, 5), box(-5, 0, B + 5, 5), box(B, -46, B + 5, 5), P(B + .2, -43, 1.2), box(-100, -62, 0, -57), Polygon([(-5, -74), (-5, -59), (-84, -59)])]).union(box(-80, -59, -62, -54.6)).union(box(-34, -59, -16, -54.6)), 6)
    k = obrot([(0, 0), (47, 0), (47, 40), (45, 40), (45, 2.4), (0, 2.4)], 128)
    k -= suma(klocek(s * 20 - 3.1, s * 20 + 3.1, y - 9.12, y + 9.12, -1, 5) for s in (-1, 1) for y in (-23, 23)) + bok(Polygon([(-9, 12), (9, 12), (9, 60), (-9, 60)]), 20, 60)
    return wiele("hak|hook", h, 2) + [("miseczka|cup", k)], suma(stoi(h, s * 20 - 3) for s in (-1, 1)) + k.translate((0, -48, -57))


@dom(525, "Sześć nóżek 2 cm pod donicę dowolnej wielkości. Trzy wystarczą na małą.", "Six 2 cm feet for a pot of any size. Three are enough for a small one.", kam=(-60, 32), tyl=False, zmiany=MOC)
def nozki_don():
    m = Manifold.batch_hull([prism(R(52, 30, 8), 0, 2), prism(R(44, 22, 6), 20, 21)]) + klocek(-22, -17, -11, 11, 19, 27)
    return wiele("nozka|foot", m, 6), rowno([m] * 6, 66, 3, 44)


# ---------- piwnica i garaz ----------
@dom(527, "Hak trzyma podłużnicę drabiny do 68 mm (`G`) i nie pozwala jej zjechać po ścianie. PETG, trzy wkręty 5 mm z kołkami. Ciężar i tak stoi na podłodze.", "Holds a ladder rail up to 68 mm (`G`) so it can't slide along the wall. PETG, three 5 mm screws with plugs. The weight still rests on the floor.", kam=(-50, 26), zmiany={**TYL, "wall_loops": "7", "sparse_infill_density": "30%"})
def drabina():
    m = jot(70, 46, 110, 44, 7)
    return [("hak|hook", m)], jot_stoi(m)


@dom(528, "Dwa zatrzaski na trzonek 30-35 mm (`Q` to promień)." + WK[0], "Two clips for a 30 to 35 mm handle (`Q` is the radius)." + WK[1], kam=(-60, 34), zmiany=MOC)
def lopata():
    Q = 16.8
    m = obejma(Q, 30)
    return wiele("klips|clip", m, 2), m + m.translate((90, 0, 0))


@dom(529, "Narty wsuwasz między kołki od dołu, czubki trzymają je na górze. Szerokość pod wiązaniem do 95 mm (`S`)." + WK[0] + NIE[0], "Slide the skis between the pegs from below; the tips hold them up. Up to 95 mm wide at the waist (`S`)." + WK[1] + NIE[1], kam=(-52, 26), zmiany=MOC)
def narty():
    S_ = 95.0
    m = fazowany(R(S_ + 60, 70, 10), 0, 7, 1)
    k = (walec(17, -7, 10, r2=12, n=64) + walec(12, 0, 88)).trim_by_plane((0, 0, 1), -6).rotate((-10, 0, 0))
    m += suma(k.translate((s * (S_ / 2 + 13), 0, 5)) for s in (-1, 1))
    m = m.trim_by_plane((0, 0, 1), 0)
    m -= suma(walec(2.6, -1, 20, x, y, n=24) + walec(2.6, 4.2, 7.1, x, y, r2=5.4, n=32) for x in (-30, 30) for y in (-24, 24))
    return [("wieszak|hanger", m)], m.rotate((90, 0, 0))


@dom(530, "Dwa haki, płozy do 40 mm (`G`). PETG." + WK[0] + NIE[0], "Two hooks for runners up to 40 mm (`G`). PETG." + WK[1] + NIE[1], kam=(-50, 24), zmiany={**TYL, "wall_loops": "7", "sparse_infill_density": "30%"})
def sanki():
    m = jot(42, 40, 100, 36, 7)
    return wiele("hak|hook", m, 2), jot_stoi(m) + jot_stoi(m, 200)


@dom(531, "Wieszasz za płozę albo za ramę kółek. Dwa kołki, każdy na jedną łyżwę." + WK[0], "Hang them by the blade or by the wheel frame. Two pegs, one per skate." + WK[1], kam=(-56, 26), zmiany=MOC)
def rolki():
    m = haki(170, [-48, 48], 74, 60, 8, sruby=[-76, 76])
    return [("wieszak|hanger", m)], m.rotate((90, 0, 0))


@dom(532, "Dwanaście numerów z ramką na karteczkę 56 x 30 mm. Na taśmę dwustronną.", "Twelve numbers with a frame for a 56 x 30 mm card. Fix them with double-sided tape.", kam=(-78, 50), tyl=False)
def pudla():
    out = []
    for i in range(12):
        m = fazowany(R(76, 56, 5), 0, 1.6, .3) + prism(zmiesc(str(i + 1), 14, 30).buffer(.001), 1.5, 2.6).translate((-22, 18, 0))
        r = affinity.translate(box(-32, -17, 32, 17), 0, -9)
        m += prism(r.difference(affinity.translate(box(-28.4, -15.4, 40, 40), 0, -9)).intersection(r), 1.5, 2.6) + prism(box(-32, -26, 32, -20).union(box(-32, -26, -26, 8)), 2.5, 3.6) - prism(affinity.translate(box(-28.4, -15.4, 40, 40), 0, -9), 1.6, 2.5)
        out.append((f"etykieta_{i + 1:02d}|label_{i + 1:02d}", m))
    return out, rowno([m for _, m in out], 82, 4, 66)


@dom(533, "Na folię i pudło do 6 mm. Dwanaście sztuk.", "For a sheet and a box edge up to 6 mm. You get twelve.", kam=(-65, 40), tyl=False, zmiany=ZM)
def folia_mal():
    g = unary_union([box(-3, 0, 0, 34), box(6, 4, 9, 34), box(-3, 30, 9, 34), P(5.6, 7, 1.4), Polygon([(6, 5), (9, 5), (13, 0), (11, -1)])])
    m = profil(gladko(g, .4), 22, .6)
    return wiele("klips|clip", m, 12), rowno([m.transform(LEZY)] * 12, 32, 6, 30)


@dom(535, "Na pas 25 mm (`W`). Haczyk zaczepiasz w szczelinie i nawijasz pas na korbkę palcem. Mieści 5 m.", "For a 25 mm strap (`W`). Hook the end into the slot and wind with a finger in the dimple. Holds 5 m.", kam=(-60, 32), tyl=False)
def pasy():
    W = 25.0
    a = fazowany(P(0, 0, 46, 96).difference(unary_union([P(26 * np.cos(q), 26 * np.sin(q), 8) for q in np.radians((90, 210, 330))])), 0, 4, .8) + walec(11, 3.9, 4 + W + 2, n=64) - walec(6.1, -1, 60, n=8) - klocek(-1.8, 1.8, -20, 20, 8, 60)
    b = fazowany(P(0, 0, 46, 96).difference(unary_union([P(26 * np.cos(q), 26 * np.sin(q), 8) for q in np.radians((90, 210, 330))])), 0, 4, .8) + walec(6.0, 3.9, 24, n=8)
    return [("polowa_1|half_1", a), ("polowa_2|half_2", b)], a + b.rotate((180, 0, 0)).translate((0, 0, W + 10.2))


@dom(536, "Na bęben do 6 kg: wisi na ramie. PETG, trzy wkręty 5 mm z kołkami." + NIE[0], "For a cable reel up to 6 kg, hung by its frame. PETG, three 5 mm screws with plugs." + NIE[1], kam=(-50, 24), zmiany={**TYL, "wall_loops": "8", "sparse_infill_density": "35%"})
def beben():
    m = jot(46, 40, 120, 50, 9)
    return [("hak|hook", m)], jot_stoi(m)


@dom(537, "Cztery tabliczki na opony: LP, PP, LT, PT. Oczko wchodzi na opaskę zaciskową.", "Four tyre tags: FL, FR, RL and RR. A cable tie goes through the eye.", kam=(-78, 48), tyl=False)
def opony(en=False):
    T = ("FL", "FR", "RL", "RR") if en else ("LP", "PP", "LT", "PT")
    out = []
    for i, t in enumerate(T):
        g = R(78, 50, 8).difference(affinity.translate(R(16, 5, 2), 0, 19))
        out.append((f"tabliczka_{i + 1}|tag_{i + 1}", profil(g, 3.2, .5) - prism(affinity.translate(zmiesc(t, 24, 60), 0, -4), 2.3, 9)))
    return out, rowno([m for _, m in out], 88, 2, 60)


@dom(539, "Kulka 5 cm, stożek na sufit i zaczep na sznurek. Zawieś tak, żeby dotykała szyby dokładnie wtedy, gdy auto stoi dobrze.", "A 5 cm ball, a ceiling cone and a cord stop. Hang it so it touches the windscreen exactly when the car is in place.", kam=(-60, 20), tyl=False)
def parking():
    k = Manifold.sphere(25, 72).translate((0, 0, 23)).trim_by_plane((0, 0, 1), 0) - walec(1.8, -1, 60, n=16) - walec(5, -1, 7, n=32) - walec(5, 6.9, 10, r2=1.8, n=32)
    s_ = obrot([(0, 0), (24, 0), (24, 4), (8, 22), (0, 22)], 96) - walec(1.8, -1, 40, n=16) - walec(6, -1, 8, n=32) - suma(walec(2.2, -1, 20, x, 0, n=24) + walec(4.6, 4, 30, x, 0, n=32) for x in (-16, 16))
    z = profil(R(26, 12, 5).difference(unary_union([P(-7, 0, 1.7), P(7, 0, 1.7)])), 4, .6)
    return [("kulka|ball", k), ("podsufitka|ceiling_cone", s_), ("regulator|cord_stop", z)], k + s_.rotate((180, 0, 0)).translate((0, 0, 170)) + z.rotate((90, 0, 0)).translate((7, 0, 120)) + walec(1.0, 40, 160, n=8)


@dom(540, "Dwa odcinki po 22 cm z karbami, które się uginają. Na róg 90 stopni, na taśmę albo wkręty. To ochrona lakieru, a nie zderzak.", "Two 22 cm sections with ribs that give a little. For 90 degree corners, with tape or screws. It protects paint, it is not a bumper.", kam=(-45, 24), tyl=False)
def slupek():
    zew = Polygon([(0, 0), (60, 0), (60, -4), (14, -13), (0, -16), (-11, -11), (-16, 0), (-13, 14), (-4, 60), (0, 60)])
    m = prism(gladko(zew, 2).difference(gladko(zew.buffer(-1.9), 1)).union(box(0, 0, 60, 1.9).union(box(-1.9, 0, 0, 60)).union(box(0, -1.9, 60, 0))), 0, 220)
    m += prism(unary_union([LineString([(0, 0), (-8, -8)]).buffer(.9), LineString([(24, 0), (24, -10)]).buffer(.9), LineString([(0, 24), (-10, 24)]).buffer(.9)]).intersection(gladko(zew, 2)), 0, 220)
    m = m ^ prism(Polygon([(-60, -60), (90, -60), (90, 0), (0, 0), (0, 90), (-60, 90)]), -1, 300)
    return wiele("oslona|guard", m, 2), m


@dom(541, "Dwa głębokie haki na zwinięte kable, krokodylki zapinasz o ich brzeg." + WK[0], "Two deep hooks for the coiled cables; clip the clamps onto their edges." + WK[1], kam=(-52, 26), zmiany=MOC)
def rozruch():
    m = jot(56, 40, 90, 40, 6)
    return wiele("hak|hook", m, 2), jot_stoi(m) + jot_stoi(m, 170)


@dom(542, "Osiem haczyków na siatkę bagażnikową, na jeden wkręt." + WK[0], "Eight hooks for a cargo net, one screw each." + WK[1], kam=(-60, 30), tyl=False, zmiany=MOC)
def siatka_hak():
    m = fazowany(P(0, 0, 17, 64).union(P(0, 16, 9)), 0, 5, .8)
    m += bok(gladko(unary_union([krzywa2([(-6, 3), (-8, 14), (-2, 23), (6, 31)], 40).buffer(3), Polygon([(-12, 4), (0, 4), (-6, 14)])]), .8), -5, 5)
    m -= walec(2.3, -1, 9, 0, 16, n=24) + walec(2.3, 2.8, 5.05, 0, 16, r2=4.6, n=32)
    return wiele("hak|hook", m, 8), rowno([m.rotate((90, 0, 0))] * 8, 46, 4, 60)


@dom(543, "Obejma na pompkę 35-45 mm i cztery otwory na końcówki. Wężyk owijasz dookoła." + WK[0], "A ring for a 35 to 45 mm pump and four holes for nozzles. The hose wraps around it." + WK[1], kam=(-56, 26), zmiany=ZM)
def pompki():
    g = affinity.translate(R(200, 78, 10), 0, -39).union(box(-100, -9, 100, 0)).difference(affinity.translate(P(0, 0, 23, 96), -66, -40)).difference(Polygon([(-66, -40), (-84, -100), (-48, -100)])).difference(unary_union([P(-18 + 24 * i, -28, 6 + .8 * i) for i in range(4)]))
    m = fazowany(gladko(g, 2), 0, 8, 1) + klocek(-100, 100, -5, 0, 7, 48) + suma(bok(Polygon([(-4, 7), (-40, 7), (-4, 44)]), x, x + 4) for x in (-36, 74))
    m -= suma(wkret(x, 36, -9, 1) for x in (-60, 0, 60))
    return [("polka|shelf", m)], m.rotate((0, 180, 0))


@dom(544, "Dziesięć szczelin na klucze od 6 do 24 mm, podpisanych. Listwa leży albo wisi.", "Ten labelled slots for spanners from 6 to 24 mm. Lay the rail flat or hang it.", kam=(-62, 34), tyl=False, zmiany={**TYL, "wall_loops": "3", "sparse_infill_density": "10%"})
def klucze_pl():
    S_ = [6, 8, 10, 11, 12, 13, 14, 17, 19, 22]
    m = Manifold.batch_hull([fazowany(R(230, 58, 8), 0, 12, 1), klocek(-113, 113, 2, 27, 30, 32)])
    x, nr = -108.0, []
    for s in S_:
        t = 3.4 + s * .24
        cx = x + 10
        m -= klocek(cx - t / 2, cx + t / 2, 0, 40, 10, 60)
        nr.append(affinity.translate(zmiesc(str(s), 7, 15), cx, 0))
        x += 21.8
    kat = np.degrees(np.arctan2(19, 30))
    return [("listwa|rail", m - prism(unary_union(nr), -1, 6).rotate((kat, 0, 0)).translate((0, -14, 21.4)))]


@dom(545, "Na półkę 18 mm (`T`) i latarkę do 30 mm (`D`). Świeci prosto w dół na blat.", "For an 18 mm shelf (`T`) and a torch up to 30 mm wide (`D`). It points straight down at the bench.", kam=(-50, 26), zmiany=ZM)
def latarka_polka():
    T, D = 18.0, 30.0
    m = profil(unary_union([box(0, -4, 4, T + 4), box(0, T, 52, T + 4), box(0, -4, 46, 0), P(44, .2, 1.3)]), 34, .8)
    return [("klips|clip", m), ("obejma|ring", prism(gladko(P(0, 0, D / 2 + 3.4, 64).union(box(D / 2, -12, D / 2 + 9.2, 12)).difference(P(0, 0, D / 2 + .1, 64)).difference(Polygon([(0, 0), (-40, 26), (-40, -26)])).difference(box(D / 2 + 5.05, -8, D / 2 + 9.3, 8)).union(Polygon([(D / 2 + 9.2, 12), (D / 2 + 9.2, 6), (D / 2 + 7.4, 8), (D / 2 + 7.4, 12)])).union(Polygon([(D / 2 + 9.2, -12), (D / 2 + 9.2, -6), (D / 2 + 7.4, -8), (D / 2 + 7.4, -12)])), .2), 0, 24))], stoi(m)


@dom(546, "Pudełko 9 x 5 cm z wiekiem na wcisk i miejscem na magnes 20 x 3 mm pod spodem. To schowek, a nie sejf: nie chowaj w nim klucza do mieszkania pod wycieraczką.", "A 9 x 5 cm box with a press-on lid and a seat for a 20 x 3 mm magnet. It hides a key, it doesn't lock it: don't leave your house key under the mat.", kam=(-60, 34), tyl=False)
def klucz_zap():
    m, v = z_wiekiem(86, 44, 16, dno=4.2)
    m -= walec(10.15, -1, 3.1, 0, 0, n=64)
    return [("pudelko|box", m), ("wieko|lid", v)], m + v.translate((30, 0, 20.4))


@dom(547, "Trzy haki z szerokim końcem, warkocz nie zsuwa się." + WK[0], "Three hooks with a wide end so the braid stays on." + WK[1], kam=(-58, 26), zmiany=MOC)
def czosnek():
    m = haki(200, [-64, 0, 64], 44, 40, 6, sruby=[-32, 32])
    return [("listwa|rail", m)], m.rotate((90, 0, 0))


@dom(548, "Na butelki do 85 mm. Jeden moduł to dwie butelki leżące, kolejne łączysz kołkami. Trzy poziomy najwyżej." + NIE[0], "For bottles up to 85 mm wide. One module holds two lying bottles and the next one plugs in with pins. Three levels at most." + NIE[1], kam=(-64, 20), tyl=False, zmiany={**TYL, "wall_loops": "5"})
def wina():
    D = 88.0
    g = box(-98, 0, 98, 62).difference(unary_union([P(s * 48, 62 + 6, D / 2 + 2, 96) for s in (-1, 1)])).difference(unary_union([P(s * 48, -10, D / 2 - 19, 96) for s in (-1, 1)])).difference(gladko(Polygon([(-8, 6), (8, 6), (0, 34)]), 1))
    m = profil(gladko(g, 1.6), 18, 1.4)
    m -= suma((walec(3.1, -1, 11, n=8).rotate((-90, 0, 0)).translate((x, 0, 9)) + walec(3.1, 0, 12, n=8).rotate((-90, 0, 0)).translate((x, 51, 9))) for x in (-92.6, 92.6))
    p = drazek(19, 3.0)
    return wiele("stojak|rack", m, 2) + wiele("kolek|pin", p, 4), suma(m.transform(XZ).translate((0, y, z)) for y in (0, 150) for z in (0, 62))


@dom(549, "Obejma na rulon 14-16 cm (`D`) z dwóch półkoli spinanych zatrzaskiem. Na jeden dywan wydrukuj plik dwa razy.", "A band for a 14 to 16 cm roll (`D`), made of two half rings that snap together. Print the file twice for one rug.", kam=(-60, 26), tyl=False)
def dywan():
    D = 150.0
    r = D / 2
    g = P(0, 0, r + 3, 160).difference(P(0, 0, r, 160)).intersection(box(-200, 0, 200, 200))
    a = g.union(Polygon([(r + 2, 0), (r + 9, 0), (r + 9, 12), (r + 2, 24)])).difference(box(r + 3.4, -1, r + 6.0, 4)).difference(box(r + 1.8, 4, r + 6.0, 7.4)).union(Polygon([(-r - 2, 0), (-r - 9, 0), (-r - 9, 12), (-r - 2, 24)])).union(unary_union([box(-r - 5.8, -7.0, -r - 3.6, .1), Polygon([(-r - 3.7, -7.0), (-r - 2.1, -6.4), (-r - 3.7, -4.4)])]))
    m = prism(a, 0, 20)
    return wiele("polowa|half", m, 2), (m + m.rotate((0, 0, 180))).rotate((90, 0, 0)) + (m + m.rotate((0, 0, 180))).rotate((90, 0, 0)).translate((0, 160, 0))


@dom(550, "Dwanaście zawieszek od A do L: spinasz gałęzie z jednego piętra i za rok składasz choinkę w parę minut.", "Twelve tags from A to L: bundle the branches of one tier and next year the tree goes up in minutes.", kam=(-75, 48), tyl=False)
def choinka():
    out = []
    for i, z in enumerate("ABCDEFGHIJKL"):
        k = affinity.scale(unary_union([Polygon([(-17, 0), (17, 0), (0, 18)]), Polygon([(-14, 10), (14, 10), (0, 26)]), Polygon([(-10, 20), (10, 20), (0, 34)]), box(-3, -6, 3, 1)]), 1.15, 1.15, origin=(0, 0))
        g = k.union(P(0, 42, 6)).difference(P(0, 42, 3))
        out.append((f"zawieszka_{z}|tag_{z}", profil(gladko(g, .8), 2.8, .4) - prism(affinity.translate(zmiesc(z, 13, 14), 0, 11), 2.0, 9)))
    return out, rowno([m for _, m in out], 46, 6, 62)
