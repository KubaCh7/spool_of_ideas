"""176-275: lazienka, pranie, sprzatanie, szafa."""
from .domowe import *  # noqa: F403


@dom(177, "Maszynkę wsuwasz od przodu, główka opiera się na widełkach. Mocujesz na dwa wkręty albo na mocną taśmę dwustronną.",
     "Slide the razor in from the front, its head rests on the fork. Fix it with two screws or strong double-sided tape.", kam=(-52, 18))
def maszynka():
    m = fazowany(R(46, 66, 9), 0, 5, .8)
    m += przod(gladko(box(-20, 0, 20, 46).difference(box(-6.6, 20, 6.6, 60)), 1.2), 6, 13)
    m += suma(bok(Polygon([(7, 4), (-12, 4), (7, 34)]), s * 16.4 - 2, s * 16.4 + 2) for s in (-1, 1))
    m -= suma(walec(2.2, -1, 9, 0, y) + walec(2.2, 2.6, 5.1, 0, y, r2=4.6) for y in (25, -24))
    return [("uchwyt|holder", m)], m.rotate((90, 0, 0))


@dom(182, "Drążek przekładasz bokiem przez rolkę. Pasuje rolka do 12 cm szerokości i 11 cm średnicy. Przykręcasz dwoma wkrętami przez tylną listwę.",
     "Push the rod sideways through the roll. Fits rolls up to 12 cm wide and 11 cm in diameter. Two screws go through the back strip.", kam=(-56, 22))
def papier():
    a, w = 64.0, 128.0                                                     # a = os rolki pod polka; drukuje sie polka do stolu
    g = affinity.translate(R(176, 112, 12), 0, -56)
    m = fazowany(g, 0, 3.4, .8)
    ch = gladko(Polygon([(0, 0), (-106, 0), (-62 - 16, a + 14), (-62 + 16, a + 14), (0, 52)]), 2).difference(P(-62, a, 9.4).union(Polygon([(-62 - 6.6, a + 6.6), (-62 + 6.6, a + 6.6), (-62, a + 13)])))
    m += bok(ch, w / 2, w / 2 + 5) + bok(ch, -w / 2 - 5, -w / 2) + klocek(-w / 2, w / 2, -4.5, 0, 3, 52)
    m -= suma(wkret(x, 34, -9, 1) for x in (-46, 46))
    d = drazek(158, 8.6)
    d += bok(affinity.translate(R(24, 24, 5), 0, 12).intersection(box(-99, 0, 99, 99)), -79, -74)
    return [("polka|shelf", m), ("drazek|rod", d)], m.rotate((0, 180, 0)) + d.translate((0, -62, -a - 8))


@dom(194, "Dwie butelki do 66 mm średnicy stoją na zakrętce. Większe: zmień `R_` w pliku. Na dnie są szczeliny, żeby nie stała woda.",
     "Two bottles up to 66 mm wide stand on their caps. For bigger ones change `R_` in the source. Slots in the floor let the water out.", kam=(-58, 30), tyl=False)
def szampony():
    R_ = 33.5
    x = R_ + 4
    g = P(-x, 0, R_ + 2, 96).union(P(x, 0, R_ + 2, 96)).union(box(-20, -14, 20, 14))
    m = fazowany(gladko(g, 3), 0, 66, .8).trim_by_plane((0, 0, -1), -62)
    m -= suma(walec(R_, 4, 80, s * x, 0, n=96) for s in (-1, 1)) + walec(5.4, 4, 80)
    m -= suma(prism(affinity.translate(unary_union([box(-22, y - 1.5, 22, y + 1.5) for y in (-14, -5, 5, 14)]), s * x, 0), -1, 9) for s in (-1, 1))
    okna = unary_union([Polygon([(q - 7, 32), (q, 20), (q + 7, 32), (q, 44)]) for q in (-x - 18, -x, -x + 18, x - 18, x, x + 18)])
    return [("podstawka|stand", m - przod(okna, -60, 60))]


@dom(203, "Złóż parę razem i wciśnij brzeg obu skarpet w szczelinę klipsa. Dziesięć sztuk. Do prania w 40 stopniach drukuj z PETG i włóż wszystko do worka na pranie.",
     "Put the pair together and push the edge of both socks into the slot. You get ten. For a 40 degree wash print them in PETG and use a laundry bag.", kam=(-70, 46), tyl=False)
def skarpety():
    g = P(0, 0, 16).difference(P(0, 0, 10)).difference(box(5, -1.5, 40, 1.5)).union(unary_union([Polygon([(9, s * 2.6), (22, s * 7), (15, s * 11), (9, s * 11)]) for s in (-1, 1)]))
    m = profil(g, 9, .7)
    return wiele("klips|clip", m, 10), rowno([m] * 10, 48, 5, 42)


@dom(204, "Wciśnij hak w środek pierścienia, a dwanaście klipsów wsuń na obręcz. Skarpetkę wsuwasz między szczęki. Hak pasuje na drążek do 28 mm.",
     "Press the hook into the middle of the ring and slide the twelve clips onto the rim. The sock goes between the jaws. The hook fits a rail up to 28 mm.", kam=(-60, 12), tyl=False)
def karuzela():
    g = P(0, 0, 96, 160).difference(P(0, 0, 88, 160)).union(unary_union([przes(box(0, -3.5, 92, 3.5), 0, 0, 120 * i + 90) for i in range(3)])).union(P(0, 0, 15))
    o = prism(gladko(g, 1), 0, 5) + walec(14, 4.9, 14, r2=11) - klocek(-4.1, 4.1, -6.1, 6.1, -1, 30)
    # klips: prostokatne ucho na obrecz 8 x 5, nizej dwie sprezyste szczeki
    u = box(-8, -7.6, 8, 2.6).difference(box(-4.3, -5.2, 4.3, 0)).difference(box(1.6, -9, 4.3, -4))
    s_ = unary_union([box(-6.4, -12, 0.6, -7), LineString([(-4.6, -9), (-4.4, -22), (-1.4, -29), (-3.4, -36)]).buffer(1.3), LineString([(-1.0, -9), (3.6, -13), (3.8, -22), (1.6, -29), (3.6, -36)]).buffer(1.3)])
    k = prism(u.union(s_).buffer(0), 0, 9)
    kladzie = lambda i, x: k.translate((x, 73, 0)).rotate((0, 0, 120 * i + 60))
    czesc = o + suma(kladzie(i, x) for i in range(3) for x in (-28.5, -9.5, 9.5, 28.5))
    h = LineString([(0, 0), (0, 78)]).buffer(4, cap_style=2).union(P(-12, 92, 23).difference(P(-12, 92, 15)).difference(box(-60, 60, -12, 92))).union(box(-6, -13.8, 6, 6))
    h = profil(h, 8, .8)
    wid = o + h.translate((0, 0, -4)).rotate((90, 0, 0)).translate((0, 0, 13.8)) + suma(k.translate((0, 0, -4.5)).rotate((90, 0, 0)).translate((92, 0, 5.1)).rotate((0, 0, 30 * i + 15)) for i in range(12))
    return [("obrecz_i_klipsy|ring_and_clips", czesc, 13), ("hak|hook", h)], wid


@dom(207, "Butelka leży na czterech listwach i pochyla się do przodu. Pod dziubkiem mieści się nakrętka do 55 mm wysokości. Na płyny do około 3 litrów, na wydruku jeszcze niesprawdzone.",
     "The bottle lies on four bars and leans forward. There is room for a cap up to 55 mm high under the spout. For bottles up to about 3 litres, not yet tested on a real print.", kam=(-46, 24))
def plyn():
    b = Polygon([(0, 0), (172, 0), (172, 92), (0, 62)])
    b = b.difference(unary_union([gladko(Polygon([(x, 12), (x + 62, 12), (x + 62, 46 + (x + 62) * .174), (x, 46 + x * .174)]), 5) for x in (14, 94)]))
    Y = (6, 58, 110, 162)
    gora = lambda y: 62 + y * 30 / 172
    b = prism(b.difference(unary_union([box(y - 1.6, gora(y) - 11, y + 1.6, 200) for y in Y])), 0, 4)
    l = prism(box(-60, 0, 60, 22).difference(unary_union([box(s * 50 - 2.1, -1, s * 50 + 2.1, 11.2) for s in (-1, 1)])), 0, 3)
    st = prism(gladko(box(-60, 0, 60, 34), 4).union(box(-60, 0, 60, 12)).difference(box(-24, 20, 24, 40).buffer(-3).buffer(3)).difference(unary_union([box(s * 50 - 2.1, -1, s * 50 + 2.1, 11.2) for s in (-1, 1)])), 0, 3)
    wid = suma(stoi(b, s * 50 - 2) for s in (-1, 1)) + suma((st if i == 0 else l).transform(XZ).translate((0, y + 1.5, gora(y) - 22)) for i, y in enumerate(Y))
    return wiele("bok|side", b, 2) + wiele("listwa|bar", l, 3) + [("listwa_przednia|front_bar", st)], wid


@dom(226, "Na kij 25 mm (`Q` to jego promień). Przykręcasz dwoma wkrętami, kij wciskasz od przodu. Dwie sztuki.",
     "For a 25 mm handle (`Q` is its radius). Fix it with two screws and push the handle in from the front. You get two.", kam=(-60, 34), zmiany={**TYL, "wall_loops": "5"})
def miotla():
    Q = 12.5
    m = obejma(Q, 24)
    return wiele("uchwyt|clip", m, 2), m + m.translate((74, 0, 0))


def _szyna(gl, r, L):
    w = wspornik(gl, r)
    d = drazek(L, r)
    W = w.rotate((90, 0, 0))
    x = L / 2 - 9
    return [("wspornik_lewy|left_bracket", w), ("wspornik_prawy|right_bracket", w.mirror((1, 0, 0))), ("drazek|rod", d)], W.translate((-x, 0, 0)) + W.mirror((1, 0, 0)).translate((x, 0, 0)) + d.translate((0, -gl, -r * np.cos(np.pi / 8)))


@dom(238, "Przykręć wsporniki 22 cm od siebie, nadziej rolkę na drążek i odłóż go od góry w wycięcia. Na rolki do 20 cm szerokości.",
     "Screw the brackets on 22 cm apart, slide the roll onto the rod and drop it into the slots from above. For rolls up to 20 cm wide.", kam=(-60, 20))
def worki():
    return _szyna(38, 6.6, 236)


@dom(245, "Przykręć wsporniki do drzwiczek 22 cm od siebie i odłóż drążek w wycięcia. Trzy butelki wiszą za spust.",
     "Screw the brackets to the door 22 cm apart and drop the rod into the slots. Three bottles hang by their triggers.", kam=(-60, 24))
def spraye():
    return _szyna(52, 8.2, 240)


@dom(251, "Małe ucho zakładasz na hak górnego wieszaka, a dolny wieszak wchodzi w duże. Pięć sztuk, każda obniża o 9 cm.",
     "The small ring goes over the hook of the upper hanger and the lower hanger fits the big one. You get five, each drops 9 cm.", kam=(-60, 24), tyl=False)
def lancuszek():
    g = unary_union([P(0, 0, 12), box(-6, -92, 6, 0), P(0, -92, 16)]).difference(P(0, 0, 6.2)).difference(P(0, -91, 8.8))
    m = profil(gladko(g, 2), 4.4, .8)
    return wiele("ogniwo|link", m, 5), rowno([m] * 5, 38, 5)


@dom(253, "Hak pasuje na drążek do 30 mm. Osiem pasków wieszasz za klamry.",
     "The hook fits a rail up to 30 mm. Eight belts hang by their buckles.", kam=(-68, 12), tyl=False, zmiany={**TYL, "wall_loops": "5"})
def paski():
    g = [box(-117, -7, 117, 7), box(-7, 0, 7, 40), P(-14, 57, 26).difference(P(-14, 57, 16.4)).difference(box(-60, 20, -14, 57))]
    for i in range(8):
        x = -108 + 30.2 * i
        g.append(krzywa2([(x, 0), (x, -20), (x + 5, -29), (x + 12, -29), (x + 16, -21)], 30).buffer(3))
    m = profil(gladko(unary_union(g), 1.4), 7, 1)
    return [("wieszak|hanger", m)], m.transform(XZ)


@dom(257, "Moduł około 23 x 21 cm, wysoki na 5 cm, każda komora mieści zwiniętą parę. Do dużej szuflady wydrukuj dwa i postaw obok siebie.",
     "A module of about 23 x 21 cm, 5 cm high, every cell takes a rolled pair. For a big drawer print two and put them side by side.", kam=(-64, 44), tyl=False, zmiany={**TYL, "wall_loops": "2"})
def plaster():
    a, g = 42.0, []
    for i in range(-2, 3):
        for j in range(-3, 4):
            x, y = i * a * 1.5, (j + (i % 2) / 2) * a * np.sqrt(3)
            q = Polygon([(x + a * np.cos(t), y + a * np.sin(t)) for t in np.radians(range(0, 360, 60))])
            if q.within(box(-121, -112, 121, 112)):
                g.append(q.buffer(.45, join_style=2).difference(q.buffer(-.45, join_style=2)))
    return [("plaster|honeycomb", prism(unary_union(g), 0, 50))]


@dom(278, "Jeden but stoi na dole, drugi na półce 13 cm wyżej. Wchodzą buty do rozmiaru 45. Drukuje się na boku, więc nogi są mocne.",
     "One shoe stands at the bottom, the other on a shelf 13 cm higher. Fits shoes up to size 45 EU. It prints on its side, so the legs are strong.", kam=(-70, 16), zmiany={**TYL, "wall_loops": "3", "sparse_infill_density": "10%"})
def buty():
    g = unary_union([LineString([(-116, 2.2), (116, 2.2)]).buffer(2.2, cap_style=2), LineString([(-14, 2), (-92, 130)]).buffer(2.6), LineString([(-50, 2), (-112, 104), (-108, 134)]).buffer(2.2), LineString([(-110, 134), (112, 108)]).buffer(2.4), LineString([(110, 108), (113, 116)]).buffer(2.2)])
    m = prism(gladko(g, 1.2), 0, 58)
    dz = siatka(box(-4, 0, 108, 58), 16, 3.4, 1.5, 6)
    m -= prism(dz, -10, 200).transform(np.array([[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0]], float))
    return [("polka|stacker", m)], m.transform(XZ)


@dom(281, "Mieści trzy albo cztery parasole. Dolne 4 cm jest pełne i zbiera wodę, wylewaj ją po deszczu.",
     "Holds three or four umbrellas. The lowest 4 cm is solid and collects the water, empty it after the rain.", kam=(-56, 24), tyl=False)
def parasole():
    a, h, g = 128.0, 215.0, R(128, 128, 20)
    m = fazowany(g, 0, h + 3, .8).trim_by_plane((0, 0, -1), -h) - prism(g.buffer(-1.5, 16), 1.6, h + 9)
    q = siatka(box(-a / 2 + 17, 40, a / 2 - 17, h - 3), 20, 3.4, 1.6, 4)
    return [("stojak|stand", m - przod(q, -99, 99) - bok(q, -99, 99))]


@dom(291, "Na klamkę do 20 mm grubości. Wciskasz górne ucho na klamkę, a siatkę wieszasz na dolnym haku. Do około 5 kg, na wydruku jeszcze niesprawdzone.",
     "For a handle up to 20 mm thick. Snap the upper ring onto the handle and hang the bag on the lower hook. Up to about 5 kg, not yet tested on a real print.", kam=(-40, 18), zmiany={**TYL, "wall_loops": "6"})
def klamka():
    K = 20.0 / 2 + .4
    g = P(0, 0, K + 5.4).difference(Polygon([(0, 0), (-30, -4), (-30, -22), (-9, -30)])).union(box(-3, -70, 5, -K - 2)).union(krzywa2([(1, -58), (-2, -78), (-16, -88), (-30, -80), (-33, -64)], 40).buffer(4.4))
    m = profil(gladko(g.difference(P(0, 0, K)), 1.2), 16, 1.2)
    return [("haczyk|hook", m)], stoi(m)
