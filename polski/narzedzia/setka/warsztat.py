"""426-600: naprawy, warsztat, montaz, rosliny, piwnica, biuro, zwierzaki."""
from .domowe import *  # noqa: F403


@dom(428, "Otwór na trzpień 6 mm ze ścięciem 4,6 mm (`D`, `S`). Zmierz suwmiarką swój trzpień, zanim wydrukujesz: ten wymiar jest w każdej pralce inny.",
     "The hole fits a 6 mm shaft with a 4.6 mm flat (`D`, `S`). Measure your shaft with a caliper first: it differs between machines.", kam=(-62, 40))
def pokretlo():
    D, S = 6.0, 4.6
    o = P(0, 0, D / 2 + .1, 48).intersection(box(-9, -9, 9, S - D / 2 + .1))
    m = fazowany(fala(20, .7, 18), 0, 20, 1.6) - prism(P(0, 0, 17.6).difference(P(0, 0, 7)).difference(unary_union([przes(box(0, -1, 30, 1), 0, 0, 60 * i) for i in range(6)])), -1, 14) - prism(o, -1, 15)
    return [("pokretlo|knob", m - klocek(-1, 1, 6, 30, 19, 30))]


@dom(432, "Cztery zaślepki na rurkę 22 mm (`D`). Wciskasz na koniec nogi. Inna rurka: zmień `D` w pliku.",
     "Four caps for a 22 mm tube (`D`). Press them onto the end of the leg. For another tube change `D` in the source.", kam=(-60, 36), tyl=False, zmiany={**TYL, "wall_loops": "4"})
def zaslepki():
    D = 22.0
    r = D / 2 + .15
    m = obrot([(0, 0), (r + 2, 0), (r + 3.6, 1.6), (r + 2.4, 30), (r + .5, 30), (r, 28), (r, 4), (0, 4)], 96) + suma(walec(.5, 4, 26, r * np.cos(q), r * np.sin(q), n=12) for q in np.radians(range(0, 360, 60)))
    return wiele("zaslepka|cap", m, 4), rowno([m] * 4, 40, 2)


@dom(438, "Na taśmę 25 mm. Drukuj z PETG: ramiona muszą się uginać, a PLA szybko pęknie. Do plecaka i torby, nie do uprzęży ani fotelika.",
     "For 25 mm webbing. Print it in PETG: the arms have to flex and PLA breaks quickly. For a backpack or a bag, not for a harness or a child seat.", kam=(-70, 46), tyl=False, zmiany={**TYL, "wall_loops": "4"})
def klamra():
    pas = lambda y: box(-13.2, y, 13.2, y + 4)
    ram = unary_union([Polygon([(s * 8.6, -30), (s * 11.4, -30), (s * 11.4, 0), (s * 14.4, 0), (s * 14.4, 3.4), (s * 11.6, 10), (s * 9.2, 10)]) for s in (-1, 1)])
    w = gladko(R(34, 26, 4), .5)
    w = affinity.translate(w, 0, -39).difference(pas(-49)).difference(pas(-40.4)).union(ram).union(box(-3, -30, 3, 6))
    w = prism(gladko(w, .5), 0, 5)
    g = fazowany(affinity.translate(R(34, 40, 4), 0, 5), 0, 9.4, .8)
    g -= klocek(-11.9, 11.9, -30, 12, 2.1, 7.4) + klocek(-40, 40, -.4, 10.3, 2.1, 7.4) + prism(pas(17), -1, 20)
    g -= Manifold.batch_hull([klocek(-13.2, 13.2, -16, -14.9, 2.1, 7.4), klocek(-11.9, 11.9, -12, -11, 2.1, 7.4)])
    assert luz(w.translate((0, 0, 2.25)), g) > .1, luz(w.translate((0, 0, 2.25)), g)
    return [("wtyk|male", w), ("gniazdo|female", g)], g + w.translate((0, -26, 2.25))


@dom(451, "Otwory na wiertła od 1 do 10 mm, numer pod każdym. Wchodzą na 2 cm.",
     "Holes for drill bits from 1 to 10 mm, with a number below each. They go in 2 cm.", kam=(-64, 34), zmiany={**TYL, "sparse_infill_density": "10%"})
def wiertla():
    m = Manifold.batch_hull([fazowany(R(186, 62, 8), 0, 14, 1), klocek(-92, 92, 6, 28, 26, 28)])
    X = [-84 + 18.2 * i + .35 * i for i in range(10)]
    m -= suma(walec((1 + i) / 2 + .25, 7, 60, x, 17, n=40) + walec((1 + i) / 2 + .25, 27.2, 28.1, x, 17, r2=(1 + i) / 2 + 1.1, n=40) for i, x in enumerate(X))
    kat = np.degrees(np.arctan2(13, 36))
    nr = suma(prism(przes(affinity.translate(napis(str(1 + i), 7), 0, -3.5), x, 0), -1, 5) for i, x in enumerate(X))
    return [("stojak|stand", m - nr.rotate((kat, 0, 0)).translate((0, -12, 20.6)))]


@dom(453, "Sześć otworów na trzonki do 11 mm. Półka przykręcana dwoma wkrętami. Drukuje się do góry nogami, więc nie widać podpór.",
     "Six holes for shafts up to 11 mm. The shelf goes up with two screws. It prints upside down, so no supports are needed.", kam=(-58, 30))
def srubokrety():
    g = affinity.translate(R(236, 44, 8), 0, -22).union(box(-118, -8, 118, 0))
    X = [-95 + 38 * i for i in range(6)]
    m = fazowany(gladko(g, .5), 0, 6, .8) - suma(walec(5.7, -1, 9, x, -25) + walec(8, -.1, 2.4, x, -25, r2=5.7) for x in X)
    m += klocek(-118, 118, -4.5, 0, 5, 40) + suma(bok(Polygon([(-4, 5), (-36, 5), (-4, 36)]), x - 1.5, x + 1.5) for x in (-114, -38 - 38, 0, 76, 114))
    m -= suma(wkret(x, 26, -9, 1) for x in (-57, 57))
    return [("polka|shelf", m)], m.rotate((0, 180, 0))


@dom(455, "W dno wciskasz od spodu cztery magnesy neodymowe 10 x 3 mm. Bez nich to zwykła miska.",
     "Press four 10 x 3 mm neodymium magnets into the bottom from below. Without them it is a plain bowl.", kam=(-60, 36), tyl=False)
def miska():
    m = obrot([(0, 0), (47, 0), (50, 2), (66, 24), (64, 25), (47.6, 4.6), (0, 4.6)], 128)
    return [("miska|bowl", m - suma(walec(5.1, -1, 3.2, 24 * np.cos(q), 24 * np.sin(q), n=48) for q in np.radians((0, 90, 180, 270))))]


@dom(480, "Gwóźdź wciskasz w szczelinę na końcu. Po wbiciu odciągasz trzymak na bok. Dwa końce: do gwoździ 1-2 mm i 2-3,5 mm.",
     "Push the nail into the slot at the end. When it holds, pull the tool away sideways. Two ends: for 1-2 mm and 2-3.5 mm nails.", kam=(-60, 40), tyl=False)
def trzymak():
    g = unary_union([box(-85, -8, 85, 8), P(-85, 0, 13), P(85, 0, 13)])
    for s, a, b in ((-1, .4, 1.1), (1, .9, 1.9)):
        g = g.difference(Polygon([(s * 72, -a), (s * 86, -b * .8), (s * 100, -b - 2.4), (s * 100, b + 2.4), (s * 86, b * .8), (s * 72, a)]))
    m = fazowany(gladko(g, .3), 0, 6, .8) - prism(affinity.translate(R(80, 7, 3), 0, 0), 4.8, 9)
    return [("trzymak|holder", m)]


@dom(481, "Otwory co centymetr, środek w zerze. W górne gniazdo wciskasz fiolkę z poziomicy (do 40 x 10 mm). Bez niej połóż na szablonie zwykłą poziomicę.",
     "Holes every centimetre, zero in the middle. Press a spirit level vial (up to 40 x 10 mm) into the top seat. Without one, rest a normal level on the template.", kam=(-80, 40), tyl=False)
def szablon():
    g = gladko(R(240, 36, 6).union(affinity.translate(R(66, 30, 6), 0, 22)), 2)
    m = fazowany(g, 0, 4, .5) + prism(affinity.translate(R(48, 16, 3), 0, 23), 3, 9) - prism(affinity.translate(R(40.6, 10.4, 2), 0, 23), 3, 20)
    m -= suma(walec(1.5, -1, 9, 10 * i, 4, n=20) + walec(1.5, 2.8, 4.1, 10 * i, 4, r2=2.6, n=20) for i in range(-11, 12))
    m -= prism(unary_union([box(10 * i - .3, -18, 10 * i + .3, -12 if i % 5 else -9) for i in range(-11, 12)] + [przes(affinity.translate(napis(str(abs(i)), 5.4), 0, -2.7), 10 * i + (4.6 if i else 4), -11) for i in (-10, -5, 0, 5, 10)]), 3.4, 9)
    return [("szablon|template", m)]


@dom(489, "Osiem sztuk: po cztery pod dwie deski. Czubek zostawia na świeżej farbie tylko kropkę. Wchodzą jeden na drugi.",
     "Eight pieces, four for each of two boards. The tip leaves only a dot in fresh paint. They stack.", kam=(-60, 26), tyl=False)
def piramidki():
    no = suma(Manifold.batch_hull([walec(1.0, 40, 41, n=16), klocek(17, 25, -2.2, 2.2, 0, 2)]).rotate((0, 0, 120 * i)) for i in range(3))
    m = no + prism(P(0, 0, 25, 64).difference(P(0, 0, 21.5, 64)), 0, 2.4) - walec(17, -1, 24, r2=3)
    return wiele("piramidka|pyramid", m, 8), rowno([m] * 8, 58, 4)


@dom(501, "Wkład z knotem wstawiasz w osłonkę. Ziemia w rurce ciągnie wodę z dna do korzeni. Wodę wlewasz przez wycięcie przy brzegu, około 150 ml na raz. Najpierw sprawdź nad zlewem, czy osłonka nie przecieka.",
     "The insert with the wick stands in the outer pot. Soil in the tube draws water up to the roots. Pour water in through the notch at the rim, about 150 ml at a time. Check over the sink first that the outer pot doesn't leak.", kam=(-60, 24), tyl=False, zmiany={**TYL, "wall_loops": "4"})
def doniczka():
    z = obrot([(0, 0), (45, 0), (47, 2), (57, 112), (54.6, 112), (44.8, 3), (0, 3)], 128)
    w = obrot([(13, 0), (15, 0), (15, 12), (47, 44), (52.6, 106), (58.4, 112.2), (58.4, 115.6), (51.4, 115.6), (45.4, 45), (13, 12.6)], 128)
    w -= suma(klocek(-1.5, 1.5, 8, 30, -1, 9).rotate((0, 0, 60 * i)) for i in range(6))
    w -= Manifold.batch_hull([klocek(-12, 12, 43, 80, 94, 130), klocek(-5, 5, 43, 80, 83, 130)])
    w -= suma(walec(1.4, 0, 60, 27 * np.cos(q), 27 * np.sin(q), n=16) for q in np.radians(range(15, 360, 30)))
    return [("oslonka|outer", z), ("wklad|insert", w)], z + w.translate((0, 0, 3.2)) - klocek(0, 99, -99, 0, -9, 200)


@dom(506, "Nakręcasz na zwykłą butelkę PET po wodzie (gwint 28 mm), nalewasz wody, wbijasz w ziemię. Dwie sztuki. Jak leci za szybko, zaklej jeden otworek.",
     "Screws onto a normal PET water bottle (28 mm thread). Fill it and push it into the soil. You get two. If it drains too fast, tape over one hole.", kam=(-50, 20), tyl=False, zmiany={**TYL, "wall_loops": "4"})
def kolec():
    wn = skret(P(.55, 0, 13.6, 64), 12, 360 * 12 / 2.7, co=.2)
    m = fazowany(fala(17, .5, 24), 0, 16, .8) + walec(17, 15.9, 100, r2=2.6)
    m -= wn.translate((0, 0, -.5)) + walec(12, 11, 16) + walec(14.6, -1, .8, r2=13.6) + walec(11, 15.9, 84, r2=1.9)
    m -= suma(walec(.8, 0, 30, n=8).rotate((0, 90, 0)).rotate((0, 0, 120 * i)).translate((0, 0, 74 + 4 * i)) for i in range(3))
    return wiele("kolec|spike", m, 2), m.rotate((180, 0, 0)).translate((0, 0, 100)) + m.translate((52, 0, 0))


@dom(509, "Wbij nogi w ziemię na 6 cm. Wysokość 24 cm. Większa roślina: wydrukuj dwie i zwiąż jedna nad drugą.",
     "Push the legs 6 cm into the soil. 24 cm high. For a bigger plant print two and tie one above the other.", kam=(-66, 14), tyl=False)
def drabinka():
    L = [LineString([(0, 0), (0, 240)]), LineString([(-13, 0), (-13, 62), (-46, 234)]), LineString([(13, 0), (13, 62), (46, 234)])] + [LineString([(-16.5 - 6.9 * i, 80 + 36 * i), (16.5 + 6.9 * i, 80 + 36 * i)]) for i in range(5)]
    g = unary_union([l.buffer(2.6) for l in L] + [Polygon([(x - 2.6, 4), (x + 2.6, 4), (x, -4)]) for x in (-13, 0, 13)]).intersection(box(-99, -3, 99, 240))
    m = profil(gladko(g, 1.2), 4.6)
    return [("drabinka|trellis", m)], m.transform(XZ)


@dom(526, "Dwie pary: na kije około 22 i 32 mm. Przykręcasz jeden klips nad drugim i wciskasz kij od przodu.",
     "Two pairs, for poles of about 22 and 32 mm. Screw one clip above the other and push the pole in from the front.", kam=(-60, 34), tyl=False, zmiany={**TYL, "wall_loops": "5"})
def rury():
    a, b = obejma(11, 20), obejma(16, 20)
    return wiele("klips_22|clip_22", a, 2) + wiele("klips_32|clip_32", b, 2), a + b.translate((72, 0, 0)) + a.translate((0, 0, 90)) + b.translate((72, 0, 90))


@dom(534, "Na trzy słoiki z zakrętką 70 mm i wysokości do 15 mm (`D`). Szynę przykręcasz pod półką, słoik wsuwasz za brzeg zakrętki. Sprawdź najpierw jeden pełny słoik, na wydruku jeszcze niesprawdzone.",
     "For three jars with a 70 mm lid up to 15 mm high (`D`). Screw the rail under the shelf and slide each jar in by the rim of its lid. Test it with one full jar first, not yet tested on a real print.", kam=(-60, 34), tyl=False, zmiany={**TYL, "wall_loops": "5"})
def sloiki():
    m = szyna_sloikow(70.8, 15.6, 3)
    return [("szyna|rail", m)], m.rotate((180, 0, 0))


@dom(538, "Na piłkę do kosza, nogi albo siatkówki. Przykręcasz dwoma wkrętami, piłka leży w obręczy.",
     "For a basketball, football or volleyball. Two screws hold it to the wall and the ball sits in the ring.", kam=(-60, 30))
def pilka():
    o = P(0, -88, 74, 128).difference(P(0, -88, 66, 128)).union(box(-26, -20, 26, 0)).difference(P(0, -88, 66, 128))
    m = fazowany(gladko(o, 2), 0, 11, 1) + klocek(-26, 26, -5, 0, 0, 62)
    m += suma(bok(Polygon([(-4, 10), (-18, 10), (-4, 56)]), s * 24 - 2, s * 24 + 2) for s in (-1, 1))
    m -= suma(wkret(0, z, -9, 1) + walec(4.6, 0, 9, n=32).rotate((90, 0, 0)).translate((0, -4, z)) for z in (28, 50))
    return [("uchwyt|holder", m)]


@dom(551, "Jeden plik to jedna tacka, wydrukuj tyle, ile chcesz: kolejne stają na kołkach. Kartki A4 wystają z przodu 6 cm, więc łatwo je złapać.",
     "One file is one tray, print as many as you like: the next one sits on the pegs. A4 sheets stick out 6 cm at the front, so they are easy to grab.", kam=(-60, 26))
def tacki():
    g = R(222, 236, 6)
    m = prism(g.difference(siatka(g, 26, 4, 1.15, 14)), 0, 2) + prism(g.difference(g.buffer(-1.6)).difference(box(-96, -130, 96, -100)), 1.9, 22)
    S_ = [(sx * 103, sy * 110) for sx in (-1, 1) for sy in (-1, 1)]
    m += suma(prism(affinity.translate(R(13, 13, 2.5), x, y), 0, 62) + walec(3.4, 61.9, 66, x, y, r2=2.9, n=32) for x, y in S_)
    m -= suma(walec(3.65, -1, 4.6, x, y, n=32) for x, y in S_)
    return [("tacka|tray", m)], m + m.translate((0, 0, 62.2))


@dom(556, "Na rolkę taśmy szerokości do 19 mm z otworem 25 mm. Rolkę wciskasz na wałek z boku. Taśmę odrywasz o ząbki przy ogonie. Dno jest puste: wsyp monety, jeśli kot ucieka.",
     "For tape up to 19 mm wide on a 25 mm core. Push the roll onto the hub from the side and tear the tape on the teeth by the tail. The base is hollow: add coins if the cat slides.", kam=(72, 20))
def tasma():
    c = gladko(unary_union([affinity.scale(P(0, 0, 1), 74, 52).buffer(0), box(-74, -46, 66, 0), P(-68, 44, 34), Polygon([(-98, 58), (-94, 96), (-70, 74)]), Polygon([(-66, 76), (-44, 96), (-38, 56)]), Polygon([(50, -46), (100, -46), (100, -8), (50, 8)])]).intersection(box(-200, -46, 200, 200)), 3)
    c = affinity.translate(c, 0, 46)
    rol = P(6, 52, 37)
    m = fazowany(c, 0, 24, .8) - prism(c.difference(rol.buffer(3)).difference(c.difference(c.buffer(-3))).buffer(-.6).buffer(.6), 2.4, 40) - prism(rol.union(Polygon([(6, 89), (6, 60), (110, 34), (110, 43)])), 3, 40)
    m += prism(c.intersection(box(-200, 0, 200, 14)).difference(rol), 0, 24) + walec(11.9, 2, 23, 6, 52) + walec(12.4, 20.4, 22.4, 6, 52) + walec(12.4, 22.4, 23, 6, 52, r2=11.6)
    m -= prism(unary_union([box(4.9, 38, 7.1, 66), box(-8, 50.9, 20, 53.1)]), 7, 40)
    m += suma(Manifold.batch_hull([klocek(97, 100, 36, 39, z, z + 2.9), klocek(100, 100.4, 43, 43.4, z + 1.2, z + 1.6)]) for z in np.arange(3, 21, 2.9))
    return [("kot|cat", m)], m.transform(XZ)


@dom(563, "Dwie kostki pokazują każdy dzień od 01 do 31: szóstka po odwróceniu jest dziewiątką. Trzy belki mają po cztery miesiące.",
     "Two cubes show every day from 01 to 31: turn the six over and it becomes a nine. Three bars carry four months each.", kam=(-68, 24), tyl=False)
def kalendarz(en=False):
    M = "JANUARY FEBRUARY MARCH APRIL MAY JUNE JULY AUGUST SEPTEMBER OCTOBER NOVEMBER DECEMBER".split() if en else "STYCZEŃ LUTY MARZEC KWIECIEŃ MAJ CZERWIEC LIPIEC SIERPIEŃ WRZESIEŃ PAŹDZIERNIK LISTOPAD GRUDZIEŃ".split()
    a = 42.0
    OBR = [(0, 0, 0), (90, 0, 0), (180, 0, 0), (-90, 0, 0), (0, 90, 0), (0, -90, 0)]
    def kostka(z):
        k = fazowany(R(a, a, 3), -a / 2, a / 2, 1.6)
        for t, o in zip(z, OBR):
            k -= prism(affinity.translate(napis(t, 26), 0, -13), a / 2 - .8, a).rotate(o)
        return k.translate((0, 0, a / 2))
    b = []
    for i in range(3):
        k = fazowany(R(88, 14, 1.6), -7, 7, 1)
        for j in range(4):
            t = affinity.translate(napis(M[i * 4 + j], 7), 0, -3.5)
            k -= prism(t, 6.4, 20).rotate((90 * j, 0, 0))
        b.append(k.translate((0, 0, 7)))
    k1, k2 = kostka("012345"), kostka("012678")
    g = R(96, 68, 6)
    t = fazowany(g, 0, 16, 1) - klocek(-44.4, 44.4, -11.5, 31, 3, 40) - klocek(-44.6, 44.6, -40, -14.8, 3, 40)
    wid = t + k1.translate((-21.6, 9.6, 3.1)) + k2.translate((21.6, 9.6, 3.1)).rotate((0, 0, 0)) + b[2].translate((0, -22.4, 3.1))
    return [("podstawka|base", t), ("kostka_1|cube_1", k1), ("kostka_2|cube_2", k2)] + [(f"miesiace_{i + 1}|months_{i + 1}", q) for i, q in enumerate(b)], wid


@dom(576, "Na dwie metalowe miski o średnicy 11 cm pod rantem (`D`). Wysokość 9 cm. Drukuje się do góry nogami. Zmierz miski, zanim wydrukujesz.",
     "For two metal bowls 11 cm wide below the rim (`D`). 9 cm high. It prints upside down. Measure your bowls before printing.", kam=(-60, 24))
def miski():
    D, H = 110.4, 90.0
    g = R(240, 128, 52)
    m = Manifold.batch_hull([prism(g.buffer(-4), 0, .5), prism(g, H - .5, H)]) - Manifold.batch_hull([prism(g.buffer(-5.9), 2.4, 2.5), prism(g.buffer(-1.9), H, H + .1)])
    m -= suma(walec(D / 2, -1, 9, s * 58.4, 0, n=128) for s in (-1, 1))
    kk = lambda x, z: unary_union([affinity.scale(P(x, z, 11), 1.1, .9), *[P(x + dx, z + dz, 4.1) for dx, dz in ((-14, -11), (-5, -18), (5, -18), (14, -11))]])
    m -= przod(unary_union([kk(x, 54) for x in (-62, 0, 62)]), -200, 0)
    return [("stojak|stand", m)], m.rotate((0, 180, 0)).translate((0, 0, H))


@dom(587, "Wciśnij do toru piłeczkę do ping-ponga: przeskoczy przez krawędź i już nie wyjdzie. Średnica 23 cm.",
     "Push a table tennis ball into the track: it pops past the lip and stays in. 23 cm across.", kam=(-60, 34), tyl=False)
def tor():
    m = obrot([(60, 0), (114, 0), (115.6, 1.6), (115.6, 26), (104, 38), (102.4, 36.6), (113.8, 25.2), (113.8, 1.8), (66, 1.8), (66, 34), (64.2, 34), (64.2, 1.8), (60, 1.8)], 160)
    w = P(0, 0, 65).difference(P(0, 0, 57)).union(unary_union([przes(platek(10, 60, 26, 1), 0, 0, 60 * i) for i in range(6)])).union(P(0, 0, 14))
    return [("tor|track", m + prism(gladko(w, .8), 0, 2.4))]


@dom(589, "Kątownik przykręcasz albo przyklejasz taśmą do rogu ściany na wysokości kociego pyska. Grzebienie wsuwasz od góry, więc łatwo je wyczyścić.",
     "Screw or tape the angle to a wall corner at the height of the cat's face. The combs slide in from above, so they are easy to clean.", kam=(-50, 22), tyl=False)
def drapaczka():
    H = 124.0
    s_ = box(0, 0, 52, 2.6).union(box(0, 0, 2.6, 52))
    l = unary_union([Polygon([(5, 0), (5, -5.4), (10.4, -5.4), (7.6, -2.9), (7.6, 0)]), Polygon([(52, 0), (52, -5.4), (46.6, -5.4), (49.4, -2.9), (49.4, 0)])])
    s_ = s_.union(l).union(affinity.rotate(affinity.scale(l, 1, -1, origin=(0, 0)), 90, origin=(0, 0)))
    k = prism(s_, 0, H) + prism(s_.union(box(5, -5.4, 52, 0)).union(box(-5.4, 5, 0, 52)), 0, 2)
    k -= suma(walec(2.2, -9, 9, n=8).rotate((90, 0, 0)).translate((28.5, 0, z)) + walec(2.2, -9, 9, n=8).rotate((0, 90, 0)).translate((0, 28.5, z)) for z in (30, 95))
    g = R(41.2, 119, 1.5)
    p = prism(g, 0, 2.2) + suma(walec(1.5, 2.1, 13, x + (3.4 if j % 2 else 0), -50 + 8.4 * j, r2=.8, n=12) for x in np.arange(-13.5, 12, 6.8) for j in range(13))
    P1 = p.rotate((90, 0, 0)).translate((28.5, -.3, 62))
    P2 = p.rotate((90, 0, 0)).rotate((0, 0, -90)).translate((-.3, 28.5, 62))
    return [("katownik|angle", k)] + wiele("grzebien|comb", p, 2), k + P1 + P2
