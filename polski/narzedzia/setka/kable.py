"""Kable i prad, okna, meble: 352-425."""
from .domowe import *  # noqa: F403

ZM = {**TYL, "wall_loops": "4"}
MOC = {**TYL, "wall_loops": "6"}
WK = (" Przykręcasz na wkręty 4 mm albo naklejasz na mocną taśmę dwustronną.", " Fix it with 4 mm screws or strong double-sided tape.")


@dom(352, "Na otwór 60 mm (`D`). Klapka z wycięciem obraca się i przysłania dziurę. Zmierz otwór w blacie.", "For a 60 mm hole (`D`). The cap with a notch turns to cover the opening. Measure the hole in your desk.", kam=(-60, 36), tyl=False)
def przepust():
    D = 60.0
    a = obrot([(D / 2 - 2.2, 0), (D / 2 + 6, 0), (D / 2 + 6, 1.4), (D / 2 - .2, 2.6), (D / 2 - .4, 22), (D / 2 - 2.2, 22)], 128) + obrot([(D / 2 - 4, 3.0), (D / 2 - 2, 3.0), (D / 2 - 2, 5.0)], 128)
    b = prism(P(0, 0, D / 2 - 2.6, 96).difference(R(18, 60, 8).intersection(box(-9, 6, 9, 60))), 0, 2.6)
    return [("tulejka|sleeve", a), ("klapka|cap", b)], a.rotate((180, 0, 0)).translate((0, 0, 22)) + b.translate((0, 0, 19.4))


@dom(353, "Cztery grzebienie na osiem kabli do 6 mm. Rozstaw co 10 cm i wiązka idzie równo.", "Four combs for eight cables up to 6 mm. Space them every 10 cm and the bundle runs straight.", kam=(-65, 42), tyl=False)
def grzebien():
    g = R(76, 24, 4).difference(unary_union([P(-31.5 + 9 * i, s * 5.6, 3.15).union(Polygon([(-31.5 + 9 * i, s * 5.6), (-31.5 + 9 * i - 3.6, s * 16), (-31.5 + 9 * i + 3.6, s * 16)]).difference(box(-99, -9, 99, 9))).union(box(-31.5 + 9 * i - 2.2, min(s * 5.6, s * 13), -31.5 + 9 * i + 2.2, max(s * 5.6, s * 13))) for i in range(8) for s in (-1, 1)]))
    m = prism(gladko(g, .3), 0, 6)
    return wiele("grzebien|comb", m, 4), suma(m.rotate((90, 0, 0)).translate((0, 60 * i, 12)) for i in range(3))


@dom(356, "Mieści 5 m przedłużacza 3 x 1 mm. Kabel nawijaj luźno i rozwiń cały, zanim podłączysz grzejnik albo czajnik: zwinięty się grzeje.", "Holds a 5 m extension lead. Wind it loosely and unroll all of it before plugging in a heater or kettle: a coiled cable gets hot.", kam=(-70, 40), tyl=False, zmiany=ZM)
def przedluzacz():
    g = R(238, 130, 20).difference(unary_union([gladko(Polygon([(s * 130, 46), (s * 130, -46), (s * 72, -30), (s * 72, 30)]), 8) for s in (-1, 1)])).difference(R(96, 38, 18))
    return [("nawijak|winder", profil(gladko(g, 2), 9, 1.6))]


@dom(357, "Trzy powerbanki do 24 mm grubości (`G`). Kable wychodzą z przodu.", "Three power banks up to 24 mm thick (`G`). The cables come out at the front.", kam=(-60, 26))
def powerbanki():
    G = 25.0
    W = 3 * (G + 2.4) + 2.4
    m = prism(R(W, 92, 5), 0, 2.4) + suma(klocek(-W / 2 + (G + 2.4) * i, -W / 2 + (G + 2.4) * i + 2.4, -44, 44, 0, 52) for i in range(4)) + klocek(-W / 2, W / 2, 41, 44, 0, 52)
    m -= bok(gladko(box(-34, 10, 26, 44), 5), -99, 99)
    return [("stojak|rack", m)]


@dom(358, "Dwanaście przegródek 36 x 36 mm. Podpisy na paskach papieru wsuwasz w ramkę z przodu.", "Twelve compartments, 36 x 36 mm each. Paper labels slide into the frame at the front.", kam=(-60, 40), tyl=False)
def przejsciowki():
    m = przegrodki(226, 116, 40, 6, 2) + przod(box(-108, 8, 108, 10).union(box(-108, 26, 108, 28)), -61, -57.6) + przod(box(-108, 8, 108, 11).union(box(-108, 25, 108, 28)), -62.2, -60.9)
    return [("pudelko|box", m)]


@dom(359, "Dwanaście kart SD, dwanaście microSD i dziesięć pendrive'ów.", "Twelve SD cards, twelve microSD cards and ten USB sticks.", kam=(-60, 38), tyl=False)
def karty():
    m = fazowany(R(150, 84, 6), 0, 20, 1.2)
    m -= suma(klocek(-66 + 11.5 * i, -66 + 11.5 * i + 2.7, 13, 37.6, 6, 30) for i in range(12))
    m -= suma(klocek(-66 + 11.5 * i, -66 + 11.5 * i + 1.3, -4, 7.6, 10, 30) for i in range(12))
    m -= suma(klocek(-66 + 14 * i, -66 + 14 * i + 5, -34, -21.4, 6, 30) for i in range(10))
    return [("stojak|holder", m)]


@dom(360, "Na płaską wtyczkę do 37 mm szerokości (`W`). Dwie sztuki. Zakładasz na wyjętą wtyczkę, przelotu na bolce nie wolno zasłonić.", "For a flat plug up to 37 mm wide (`W`). You get two. Fit it with the plug out of the socket and never cover the pins.", kam=(-60, 34), tyl=False, zmiany=ZM)
def wtyczka():
    W = 37.0
    g = R(W + 8, 24, 11).difference(R(W + .4, 16.4, 7.6))
    m = prism(g.union(unary_union([P(s * (W / 2 + 14), 0, 15).difference(P(s * (W / 2 + 14), 0, 10.4)) for s in (-1, 1)]).difference(R(W + 6, 22, 10))), 0, 12)
    return wiele("raczka|handle", m, 2), m + m.translate((0, 44, 0))


@dom(361, "Na router do 25 cm szerokości i 4 cm grubości. Leży na dwóch ramionach, antenami do góry." + WK[0], "For a router up to 25 cm wide and 4 cm thick. It rests on two arms, antennas up." + WK[1], kam=(-52, 24))
def router():
    m = jot(42, 34, 70, 30)
    return wiele("ramie|arm", m, 2), jot_stoi(m) + jot_stoi(m, 160)


@dom(362, "Na przełącznik do 28 mm wysokości (`H`). Przykręcasz pod blatem, urządzenie wsuwasz z boku.", "For a switch up to 28 mm high (`H`). Screw it under the desk and slide the device in from the side.", kam=(-55, 28), tyl=False)
def przelacznik():
    H = 28.6
    g = unary_union([box(-22, 0, 0, 4), box(-4, 0, 0, H + 4), box(-4, H, 16, H + 4), box(12, H - 3, 16, H + 1), Polygon([(-4, 4), (-12, 4), (-4, 14)])])
    m = prism(gladko(g, .7), 0, 60)
    m -= suma((walec(2.2, -1, 9, n=8)).rotate((-90, 0, 0)).translate((-14, 0, z)) + walec(4.6, 4, 30, n=32).rotate((-90, 0, 0)).translate((-14, 0, z)) for z in (14, 46))
    return [("lewy|left", m), ("prawy|right", m.mirror((1, 0, 0)))], (m.transform(XZ).mirror((0, 0, 1)) + m.transform(XZ).mirror((0, 0, 1)).mirror((1, 0, 0)).translate((-0, 0, 0)).translate((150, 0, 0)))


@dom(363, "Po cztery sztuki: USB-A, USB-C, HDMI i RJ45. Mają uszko do wyjmowania.", "Four of each: USB-A, USB-C, HDMI and RJ45. Each has a tab for pulling it out.", kam=(-65, 42), tyl=False)
def porty():
    P_ = [("usb_a", R(11.9, 4.3, .4), 9), ("usb_c", R(8.1, 2.3, 1.1), 6), ("hdmi", Polygon([(-6.8, 2.1), (6.8, 2.1), (6.8, -.6), (5.2, -2.1), (-5.2, -2.1), (-6.8, -.6)]), 8), ("rj45", R(11.4, 7.6, .4), 10)]
    out = []
    for n, g, h in P_:
        b = g.bounds
        w, d = b[2] - b[0], b[3] - b[1]
        m = fazowany(R(w + 5, d + 5, 1.6), 0, 2.2, .4) + prism(g, 2.1, 2.1 + h - .8) + prism(g.buffer(-.35), 2, 2.1 + h)
        m += prism(R(9, 7, 3).difference(P(2, 0, 1.5)), 0, 2.2).translate((w / 2 + 5.5, 0, 0))
        out += [(f"{n}_{i + 1}|{n}_{i + 1}", m) for i in range(4)]
    return out, rowno([m for _, m in out], 34, 4, 22)


@dom(364, "Kabel do 5 mm idzie w rowku pod skrzydłem, w szparze od 7 mm. Zmierz szparę pod drzwiami.", "A cable up to 5 mm runs in the groove under the door, for gaps from 7 mm. Measure the gap first.", kam=(-60, 32), tyl=False)
def prog():
    g = Polygon([(-22, 0), (22, 0), (8, 6.4), (-8, 6.4)]).difference(P(0, 2.4, 2.8).union(box(-1.9, -2, 1.9, 2)))
    m = prism(gladko(g, .3), 0, 118)
    return wiele("listwa|strip", m, 2), m.rotate((90, 0, 0)) + m.rotate((90, 0, 0)).translate((0, 118.4, 0))


@dom(365, "Wtyczkę wciskasz w szczelinę i nawijasz kabel w ósemkę. Dwie sztuki.", "Push the plug into the slot and wind the cable in a figure eight. You get two.", kam=(-70, 42), tyl=False)
def sluchawki():
    g = gladko(unary_union([P(-22, 0, 17), P(22, 0, 17), box(-22, -7, 22, 7)]), 5).difference(unary_union([P(-22, 0, 7), P(22, 0, 7)])).difference(unary_union([Polygon([(-22 - 1.2, -30), (-22 + 1.2, -30), (-22 + .7, -9), (-22 - .7, -9)]), Polygon([(22 - 1.2, 30), (22 + 1.2, 30), (22 + .7, 9), (22 - .7, 9)])]))
    m = profil(g, 6, 1.4)
    return wiele("zwijacz|wrap", m, 2), m + m.translate((0, 52, 0))


@dom(366, "Na zasilacz do 30 mm grubości (`H`). Dwie obejmy z kratką, żeby się nie przegrzewał. Przykręcasz pod blatem.", "For a charger brick up to 30 mm thick (`H`). Two open brackets so it can cool. Screw them under the desk.", kam=(-55, 28), tyl=False)
def zasilacz():
    H, W = 31.0, 66.0
    g = unary_union([box(-W / 2 - 24, 0, -W / 2, 4), box(W / 2, 0, W / 2 + 24, 4), box(-W / 2 - 3.6, 0, -W / 2, H + 3.6), box(W / 2, 0, W / 2 + 3.6, H + 3.6), box(-W / 2 - 3.6, H, W / 2 + 3.6, H + 3.6)])
    m = prism(gladko(g, .8), 0, 18)
    m -= suma(walec(2.2, -1, 9, n=8).rotate((-90, 0, 0)).translate((s * (W / 2 + 14), 0, 9)) for s in (-1, 1))
    return wiele("obejma|bracket", m, 2), m.transform(XZ).mirror((0, 0, 1)) + m.transform(XZ).mirror((0, 0, 1)).translate((0, 70, 0))


@dom(367, "Kosz 22 x 15 cm z przegrodą: z jednej strony piloty na sztorc, z drugiej pad i ładowarki.", "A 22 x 15 cm basket with a divider: remotes upright on one side, a controller and chargers on the other.", kam=(-58, 32))
def elektronika():
    m = kosz(222, 150, 88, 16, 1.4, 1.3, 19, 3.6)
    return [("kosz|basket", m + klocek(-52, -50.8, -74, 74, .5, 78) + klocek(-110, -51, -.6, .6, .5, 78) + klocek(-54, -48.8, -74, 74, 0, 1.3) + klocek(-110, -51, -2.6, 2.6, 0, 1.3))]


@dom(368, "Cztery telefony do 14 mm grubości z etui (`G`). Kable wychodzą od tyłu przez wycięcia.", "Four phones up to 14 mm thick with a case (`G`). The cables leave at the back through the notches.", kam=(-60, 26), zmiany={**TYL, "wall_loops": "3", "sparse_infill_density": "8%"})
def stacja():
    G = 15.0
    m = fazowany(R(196, 104, 12), 0, 16, 1.4)
    for i in range(4):
        x = -72 + 48 * i
        m -= klocek(-G / 2, G / 2, -46, 46, 0, 40).rotate((0, 12, 0)).translate((x - 1, 0, 5))
    sc = suma(klocek(-1.2, 1.2, -44, 44, 0, 58).rotate((0, 12, 0)).translate((x + G / 2 + 3, 0, 8)) for x in (-72, -24, 24, 72))
    m += (sc - bok(gladko(box(-30, 24, 30, 90), 8), -199, 199))
    m -= suma(klocek(x - 5, x + 5, 30, 90, 6, 30) for x in (-72, -24, 24, 72))
    return [("stacja|dock", m)]


@dom(369, "Na nogę 35 x 35 mm (`A`) albo rurkę 35 mm. Kabel do 7 mm wciskasz w oczko. Sześć sztuk.", "For a 35 x 35 mm leg (`A`) or a 35 mm tube. A cable up to 7 mm snaps into the ring. You get six.", kam=(-65, 40), tyl=False)
def noga_kabel():
    A = 35.4
    g = R(A + 5, A + 5, 4).difference(R(A, A, 1.6)).difference(box(-A / 2 + 5, 0, A / 2 - 5, 60))
    g = g.union(P(0, -A / 2 - 7.4, 6)).difference(P(0, -A / 2 - 7.4, 3.6)).difference(Polygon([(0, -A / 2 - 7.4), (-9, -A / 2 - 20), (9, -A / 2 - 20)]))
    m = prism(gladko(g, .4), 0, 10)
    return wiele("klips|clip", m, 6), suma(m.translate((0, 0, 50 * i)) for i in range(3))


@dom(370, "Wrzucasz baterię AA albo AAA do rurki: pełna staje i nie podskakuje, zużyta odbija się i przewraca. To przybliżenie, dokładnie sprawdzisz miernikiem. Tylko do baterii alkalicznych.", "Drop an AA or AAA battery down the tube: a good one lands and stays, a dead one bounces. It is a rough check, a meter is exact. Alkaline batteries only.", kam=(-60, 20), tyl=False)
def bateria():
    m = fazowany(R(76, 54, 10), 0, 5, .8)
    for x, r in ((-17, 7.9), (17, 5.9)):
        t = walec(r + 1.6, 4.9, 120, x, 0) - walec(r, 5, 130, x, 0)
        t -= przod(Polygon([(x - r * .7, 5), (x + r * .7, 5), (x + r * .7, 60), (x, 60 + r * .8), (x - r * .7, 60)]), -40, 0)
        m += t
    m += klocek(-10, 10.4, -1, 1, 4, 119)
    return [("tester|tester", m)]


@dom(371, "Sześć żarówek do 62 mm. Kratka 3 x 2 bez ostrych rogów.", "Six bulbs up to 62 mm wide in a 3 x 2 grid.", kam=(-60, 34), tyl=False)
def zarowki():
    return [("pudelko|box", przegrodki(208, 140, 78, 3, 2, 1.2, 1.2, 12, krata=True))]


@dom(372, "Baterie wpadają przez otwór w wieku. Pełne pudełko zanosisz do pojemnika w sklepie. Bieguny baterii 9 V zaklej taśmą.", "Batteries drop in through the hole in the lid. Take the full box to a collection point. Tape over the poles of 9 V batteries.", kam=(-60, 28), tyl=False)
def zuzyte():
    m, v = z_wiekiem(108, 88, 96)
    v -= prism(R(38, 24, 8), -1, 9)
    n = zmiesc("AA AAA 9V", 11, 80)
    return [("pudelko|box", m - przod(affinity.translate(n, 0, 60), -60, -45.6)), ("wieko|lid", v)], (m - przod(affinity.translate(n, 0, 60), -60, -45.6)) + v.translate((26, 0, 97.4))


@dom(373, "Na okrągły czujnik 36 mm albo kwadratowy do 36 mm (`A`), do 13 mm grubości. Boki są otwarte, więc mierzy powietrze w pokoju.", "For a round or square sensor up to 36 mm (`A`) and 13 mm thick. The sides are open, so it reads the room air.", kam=(-60, 32), tyl=False)
def czujnik():
    A = 36.4
    m = fazowany(R(A + 5, A + 5, 8), 0, 2.4, .5) - prism(siatka(R(A, A, 6), 10, 3, 1.1, 4), -1, 9)
    m += suma((prism(affinity.translate(R(12, 2.2, .6), 0, A / 2 + 1.1), 2.3, 17) + bok(Polygon([(A / 2 + .2, 16.8), (A / 2 + .2, 15.6), (A / 2 - .7, 16.4), (A / 2 + .2, 17.2)]), -6, 6)).rotate((0, 0, 90 * i)) for i in range(4))
    return wiele("uchwyt|holder", m, 2), m.rotate((90, 0, 0)) + m.rotate((90, 0, 0)).translate((60, 0, 0))


@dom(374, "Na pojedynczy klawisz 45 x 45 mm i ramkę 82 mm. Naklejasz na ramkę, klawisz zostaje schowany w środku, ale dorosły palcem dosięgnie.", "For a single 45 x 45 mm rocker with an 82 mm frame. It sticks to the frame and hides the rocker, but an adult finger still reaches it.", kam=(-55, 32), tyl=False)
def wylacznik():
    m = fazowany(R(72, 72, 8), 0, 3, .6) - prism(R(50, 50, 3), -1, 9)
    m += prism(R(58, 58, 6).difference(R(53.6, 53.6, 4)), 2.9, 22)
    m += Manifold.batch_hull([prism(R(58, 58, 6), 21.9, 22), prism(R(46, 46, 6), 28, 28.1)]) - Manifold.batch_hull([prism(R(53.6, 53.6, 4), 21.8, 21.9), prism(R(41.6, 41.6, 4), 28.1, 28.2)])
    return [("oslona|guard", m)], m.rotate((90, 0, 0))


@dom(375, "Dwadzieścia cztery płytki 17,5 mm z numerami i kratką na podpis. Kładziesz je na froncie nad wyłącznikami. W środku skrzynki niczego nie dotykaj.", "Twenty-four 17.5 mm tiles with numbers and a space to write. They sit on the front above the breakers. Don't touch anything inside the box.", kam=(-80, 52), tyl=False)
def bezpieczniki():
    m0 = fazowany(R(17.2, 34, 1.5), 0, 2, .4) - prism(affinity.translate(R(13.4, 17, 1), 0, -6), 1.6, 9)
    out = [(f"nr_{i + 1}|no_{i + 1}", m0 - prism(affinity.translate(zmiesc(str(i + 1), 7.4, 13), 0, 10), 1.3, 9)) for i in range(24)]
    return out, rowno([m for _, m in out], 18.4, 12, 38)


# ---------- okna ----------
@dom(376, "Przykręć ją przynajmniej 1,5 m nad podłogą i nawijaj sznurek w ósemkę, żeby żadna pętla nie zwisała: pętla sznurka jest groźna dla małych dzieci.", "Screw it on at least 1.5 m above the floor and wind the cord in a figure eight so no loop hangs down: cord loops are dangerous for small children.", kam=(-50, 26), zmiany=MOC, tyl=False)
def knaga():
    g = unary_union([box(-16, 0, 16, 6), Polygon([(-13, 5), (13, 5), (10, 17), (24, 20), (40, 26), (38, 30), (20, 28), (-20, 28), (-38, 30), (-40, 26), (-24, 20), (-10, 17)])])
    m = fazowany(gladko(g, 1.6), 0, 14, 2)
    m -= suma(walec(2.2, -1, 40, n=8).rotate((-90, 0, 0)).translate((x, 0, 7)) + walec(4.6, 20, 40, n=32).rotate((-90, 0, 0)).translate((x, 0, 7)) for x in (-6, 6))
    return [("knaga|cleat", m)], m.transform(LEZY)


@dom(377, "Na dolną belkę do 12 mm (`B`). Klips naklejasz na ramę, belka wskakuje i roleta nie faluje. Dwie sztuki.", "For a bottom bar up to 12 mm (`B`). Stick the clip to the frame, the bar snaps in and the blind stays still. You get two.", kam=(-60, 34), tyl=False)
def roleta():
    B = 12.4
    g = unary_union([box(0, 0, 3, 40), P(3 + B / 2 + 1, 20, B / 2 + 2.4)]).difference(P(3 + B / 2 + 1, 20, B / 2)).difference(Polygon([(4 + B / 2, 20), (30, 34), (30, 12)]))
    m = prism(gladko(g, .5), 0, 18)
    return wiele("klips|clip", m, 2), stoi(m) + stoi(m, 50)


@dom(378, "Na łańcuszek z kulkami 4,5 mm co 6 mm (`K`). Kulki wciskasz od góry. Cztery sztuki.", "For a chain with 4.5 mm beads every 6 mm (`K`). Press the beads in from above. You get four.", kam=(-65, 42), tyl=False, zmiany=ZM)
def koralik():
    K = 4.6
    m = fazowany(R(24, 9, 4), 0, 6.4, 1)
    m -= suma(Manifold.sphere(K / 2 + .1, 24).translate((x, 0, 3.4)) + Manifold.batch_hull([walec(K / 2 - .15, 3.4, 3.5, x, 0, n=24), walec(K / 2 + .1, 6.4, 6.5, x, 0, n=24)]) for x in (-9, -3, 3, 9)) + klocek(-20, 20, -.8, .8, 2.6, 9)
    return wiele("lacznik|joiner", m, 4), rowno([m] * 4, 32, 2, 18)


@dom(379, "Na szynę ze szczeliną 6 mm (`S`). Główka wchodzi w kanał, oczko trzyma haczyk. Dwadzieścia sztuk.", "For a track with a 6 mm slot (`S`). The head slides in the channel and the eye holds the hook. You get twenty.", kam=(-65, 44), tyl=False, zmiany=ZM)
def zabki():
    S_ = 6.0
    g = unary_union([box(-5.4, 0, 5.4, 2.6), box(-S_ / 2 + .5, 0, S_ / 2 - .5, 9), P(0, 12, 5.4)]).difference(P(0, 12.4, 2.6))
    m = prism(gladko(g, .3), 0, 4.4)
    return wiele("zabka|glider", m, 20), rowno([m] * 20, 17, 7, 24)


@dom(381, "Na rurę 19 mm (`D`), wciskane do środka albo na zewnątrz: zmień `D`. Para kul i para gwiazd.", "For a 19 mm rod (`D`). They slide over the end. A pair of balls and a pair of stars.", kam=(-60, 24), tyl=False)
def koncowki():
    D = 19.0
    tul = lambda: walec(D / 2 + 2.2, 0, 22, n=64) - walec(D / 2 + .15, -1, 18, n=64)
    a = tul() + (Manifold.sphere(20, 14).translate((0, 0, 35)) ^ klocek(-40, 40, -40, 40, 21, 80)) + walec(D / 2 + 2.2, 19, 24, r2=13, n=64)
    gw = Polygon([((25 if i % 2 == 0 else 12) * np.cos(np.pi / 2 + np.pi * i / 5), (25 if i % 2 == 0 else 12) * np.sin(np.pi / 2 + np.pi * i / 5)) for i in range(10)]).buffer(1)
    b = tul() + Manifold.batch_hull([walec(D / 2 + 2.2, 19, 20, n=64), walec(25, 33, 33.1, n=5)]) + prism(affinity.rotate(gw, 18 - 90, origin=(0, 0)), 32, 40)
    return wiele("kula|ball", a, 2) + wiele("gwiazda|star", b, 2), a + b.translate((60, 0, 0))


@dom(382, "Na drążek do 28 mm (`D`). Zatrzask otwiera się na boku, więc drążka nie zdejmujesz. Osiem sztuk.", "For a rod up to 28 mm (`D`). The snap opens at the side, so the rod stays up. You get eight.", kam=(-70, 42), tyl=False, zmiany=ZM)
def pierscienie():
    D = 28.0
    r = D / 2 + 3
    g = P(0, 0, r + 4, 96).difference(P(0, 0, r, 96)).union(P(0, -r - 6, 6)).difference(P(0, -r - 6.4, 2.8))
    c = unary_union([box(r - 3, -1.0, r + 9, 1.0), Polygon([(r + 1.0, 1.0), (r + 3.0, 1.0), (r + 2.0, 2.6)])])
    m = prism(gladko(g, .4).difference(c), 0, 5)
    return wiele("pierscien|ring", m, 8), rowno([m] * 8, 52, 4, 62)


@dom(383, "Do środka wsypujesz śrubki albo piasek i zatykasz. Klips łapie brzeg firanki. Cztery sztuki po około 40 g z ładunkiem.", "Fill them with small bolts or sand and close them. The clip grips the hem. You get four, about 40 g each when filled.", kam=(-60, 32), tyl=False)
def obciazniki():
    p = lambda k: affinity.scale(P(0, 0, 1, 48), 15 * k, 11 * k)
    m = Manifold.batch_hull([prism(p(.7), 0, .1), prism(p(1), 8, 24), prism(p(.8), 32, 32.1)]) - Manifold.batch_hull([prism(p(.55), 2, 2.1), prism(p(.86), 8, 24), prism(p(.62), 31, 33)])
    k = prism(p(.8), 0, 1.8) + prism(p(.61), 1.7, 6)
    u = profil(unary_union([box(-5, 0, 5, 4), LineString([(-3.6, 2), (-3.2, 16), (-1.2, 22), (-3.4, 28)]).buffer(1.2), LineString([(3.6, 2), (3.2, 16), (1.2, 22), (3.4, 28)]).buffer(1.2)]), 9, .3)
    m -= klocek(-5.1, 5.1, -4.6, 4.6, -1, 1.2)
    return wiele("ciezarek|weight", m, 4) + wiele("korek|plug", k, 4) + wiele("klips|clip", u, 4), m.translate((0, 0, 0)) + k.rotate((180, 0, 0)).translate((0, 0, 33.8)) + u.rotate((90, 0, 0)).translate((40, 4.5, 0))


@dom(384, "Na ramę 25 x 11 mm (`A`, `B`). Dociskają siatkę razem z uszczelką. Osiem sztuk.", "For a 25 x 11 mm frame (`A`, `B`). They press the mesh and its cord into place. You get eight.", kam=(-65, 38), tyl=False)
def moskitiera():
    A, B = 25.4, 11.4
    g = unary_union([box(-2.2, -2.2, A + 2.2, 0), box(-2.2, -2.2, 0, B + 2.2), box(A, -2.2, A + 2.2, B + 2.2), box(-2.2, B, 5, B + 2.2), box(A - 5, B, A + 2.2, B + 2.2)])
    m = prism(gladko(g, .5), 0, 22)
    return wiele("klips|clip", m, 8), rowno([m] * 8, 42, 4, 26)


@dom(385, "Rozstaw otworów 40 mm (`B`), wkręty 3 mm. Palec wchodzi pod łuk. Dwie sztuki.", "Holes 40 mm apart (`B`), 3 mm screws. A finger fits under the arch. You get two.", kam=(-55, 30), tyl=False, zmiany=MOC)
def raczka_mosk():
    B = 40.0
    g = unary_union([krzywa2([(-B / 2 + 4, 2), (-B / 2 + 8, 12), (0, 17), (B / 2 - 8, 12), (B / 2 - 4, 2)], 50).buffer(2.4), box(-B / 2 - 7, 0, -B / 2 + 8, 4), box(B / 2 - 8, 0, B / 2 + 7, 4)]).intersection(box(-99, 0, 99, 99))
    m = prism(gladko(g, .6), 0, 14)
    m -= suma((walec(1.7, -1, 9, n=8) + walec(3.4, 4.0, 30, n=24)).rotate((-90, 0, 0)).translate((s * (B / 2 + 1.4), 0, 7)) for s in (-1, 1))
    return wiele("raczka|handle", m, 2), m.transform(XZ) + m.transform(XZ).translate((0, 40, 0))


@dom(386, "Na szynę 20 mm szerokości (`S`). Klin wkładasz w dolną prowadnicę i okno się nie przesunie. Długość łączysz z odcinków 12 cm. To blokada przeciw otwieraniu przez wiatr i dziecko, a nie zamek przeciwwłamaniowy.", "For a 20 mm wide track (`S`). Drop it into the lower rail and the window can't slide. Join 12 cm sections for the length. It stops wind and small hands, it is not a burglar lock.", kam=(-60, 34), tyl=False, zmiany=MOC)
def okno_przes():
    S_ = 19.4
    a = box(-60, -S_ / 2, 60, S_ / 2).difference(Polygon([(-61, -4.2), (-52, -6.4), (-52, 6.4), (-61, 4.2)])).union(Polygon([(59, -4.0), (68, -6.1), (68, 6.1), (59, 4.0)]))
    m = profil(a, 16, 1)
    return wiele("odcinek|section", m, 4), m + m.translate((120.4, 0, 0))


@dom(387, "Wieszasz na klamce wejściowej. Suwak na okno pokazuje, czy zostało otwarte.", "Hang it by the front door. The slider shows whether a window is still open.", kam=(-80, 46), tyl=False)
def okno_wsk(en=False):
    m = przesuwka(*(("CLOSED", "OPEN") if en else ("ZAMKNIĘTE", "OTWARTE")))
    g = prism(P(0, 40, 24).difference(P(0, 40, 17)).difference(box(-99, -99, 99, 22.8)), 0, 4)
    return [("tabliczka|sign", m + g, 2)]


@dom(389, "Na otwór 100 mm (`D`), ramka 14 x 14 cm. Skośne lamele nie pokazują dziury. Nie zmniejszaj przekroju kratki od gazu: tam musi być oryginalna.", "For a 100 mm duct (`D`) with a 14 x 14 cm frame. The slanted slats hide the hole. Never use it for a gas appliance vent: that one must stay original.", kam=(-60, 40), tyl=False)
def kratka():
    D = 100.0
    m = fazowany(R(140, 140, 6), 0, 3, .8) - walec(D / 2 - 2, -1, 9, n=96)
    m += suma(bok(Polygon([(y, 0), (y + 1.4, 0), (y + 11.4, 10), (y + 10, 10)]), -60, 60) for y in range(-60, 54, 10)) ^ walec(D / 2 - 1, 0, 10, n=96)
    m += walec(D / 2 - .4, 2.9, 26, n=96) - walec(D / 2 - 2.2, 2, 30, n=96)
    m += klocek(-1, 1, -50, 50, 0, 10)
    m -= suma(walec(2.1, -1, 9, x, y, n=24) for x in (-60, 60) for y in (-60, 60))
    return [("kratka|grille", m)], m.rotate((90, 0, 0))


@dom(390, "Kot patrzy ze środka kratki 14 x 14 cm, otwór 100 mm (`D`). Nie do wywiewu z piecyka gazowego.", "A cat looks out of a 14 x 14 cm grille for a 100 mm duct (`D`). Not for gas appliance vents.", kam=(-75, 42), tyl=False)
def kratka_kot():
    from .salon import _kot
    D = 100.0
    m = fazowany(R(140, 140, 6), 0, 3, .8) - walec(D / 2 - 2, -1, 9, n=96)
    k = affinity.translate(_kot(84), 4, -46)
    paski = unary_union([box(-60, y, 60, y + 3) for y in range(-51, 55, 9)]).union(k)
    m += prism(paski.intersection(P(0, 0, D / 2 - 1, 96)), 0, 3)
    m += walec(D / 2 - .4, 2.9, 24, n=96) - walec(D / 2 - 2.2, 2, 30, n=96)
    m -= suma(walec(2.1, -1, 9, x, y, n=24) for x in (-60, 60) for y in (-60, 60))
    return [("kratka|grille", m)], m.rotate((90, 0, 0))


@dom(391, "Na wizjer do 26 mm (`D`). Klapka obraca się na kołku i opada sama. Przyklejasz taśmą dwustronną.", "For a peephole up to 26 mm wide (`D`). The flap turns on a pin and drops by itself. Fix it with double-sided tape.", kam=(-70, 40), tyl=False, zmiany=ZM)
def wizjer():
    D = 26.0
    b = fazowany(P(0, 0, D / 2 + 5).union(P(0, D / 2 + 7, 7)), 0, 2.4, .5) - walec(D / 2, -1, 9, n=64) + walec(2.7, 2.3, 6.2, 0, D / 2 + 7, n=32) + walec(3.2, 6.1, 7.4, 0, D / 2 + 7, r2=2.4, n=32)
    b -= klocek(-.5, .5, D / 2 + 2, D / 2 + 12, 3.6, 9)
    f = profil(P(0, 0, D / 2 + 3).union(P(0, D / 2 + 7, 7)).difference(P(0, D / 2 + 7, 3.0)), 3, .7)
    return [("podstawa|base", b), ("klapka|flap", f)], b + f.translate((0, 0, 2.6))


@dom(392, "Klips wchodzi za uszczelkę okna, haczyk trzyma sznurek lampek. Dwanaście sztuk.", "The clip slides behind the window seal and the hook holds the string of lights. You get twelve.", kam=(-65, 42), tyl=False)
def okno_lampki():
    g = unary_union([LineString([(0, 0), (0, 22)]).buffer(.7), LineString([(0, 0), (5, -3), (9, 2), (7, 6)]).buffer(1.2), LineString([(0, 20), (2.6, 16)]).buffer(.6)])
    m = prism(gladko(g, .2), 0, 14)
    return wiele("klips|clip", m, 12), rowno([m] * 12, 20, 6, 34)


@dom(393, "Na parapet grubości do 30 mm (`G`). Zaokrągla róg na wysokości głowy malucha. Dwie sztuki, na taśmę.", "For a sill up to 30 mm thick (`G`). It rounds the corner at toddler head height. You get two, fix them with tape.", kam=(-50, 34), tyl=False)
def rog_parapet():
    G = 30.4
    zew = Polygon([(-7, 60), (-7, 8)] + [(8 - 15 * np.cos(q), 8 - 15 * np.sin(q)) for q in np.linspace(0, np.pi / 2, 20)] + [(60, -7), (60, 0), (0, 0), (0, 60)])
    m = fazowany(zew.union(Polygon([(0, 0), (60, 0), (0, 60)])), 0, 3, .6) + prism(zew, 2, G + 3)
    return [("lewy|left", m), ("prawy|right", m.mirror((1, 0, 0)))], m.rotate((180, 0, 0)) + m.mirror((1, 0, 0)).rotate((180, 0, 0)).translate((160, 0, 0))


@dom(394, "Na parapet zewnętrzny z blachy do 3 mm (`T`). Dziubek odsuwa krople od ściany. Drukuj z PETG albo ASA. Sześć odcinków po 11,5 cm.", "For a metal outer sill up to 3 mm thick (`T`). The spout throws drops away from the wall. Use PETG or ASA. Six 11.5 cm sections.", kam=(-50, 28), tyl=False)
def kapinos():
    T = 3.0
    g = unary_union([LineString([(0, 0), (18, 0)]).buffer(1), LineString([(0, T + 2), (14, T + 2)]).buffer(1), LineString([(0, 0), (0, T + 2)]).buffer(1), LineString([(0, 0), (-16, -9)]).buffer(1), P(12, 1.4, .7)])
    return wiele("odcinek|section", prism(gladko(g, .2), 0, 115), 6), suma(stoi(prism(gladko(g, .2), 0, 115), 115.5 * i) for i in range(3))


@dom(395, "Hak na dwa magnesy 20 x 3 mm wciskane od tyłu. Na stalowe drzwi, do około 300 g.", "A hook with two 20 x 3 mm magnets pressed in from the back. For steel doors, up to about 300 g.", kam=(-55, 26), zmiany=ZM)
def magnes_hak():
    m = fazowany(R(28, 56, 12), 0, 5.4, .8)
    k = bok(gladko(unary_union([krzywa2([(-14, 4), (-13, 14), (-6, 22), (2, 30)], 40).buffer(2.8), Polygon([(-20, 4), (-8, 4), (-12, 16)])]), .8), -6, 6)
    m = (m + k) - suma(walec(10.15, -1, 3.1, 0, y, n=64) for y in (-14, 14))
    return wiele("hak|hook", m, 2), m.rotate((90, 0, 0)) + m.rotate((90, 0, 0)).translate((60, 0, 0))


@dom(396, "Na klamkę do 20 mm średnicy (`K`). Naciągasz na koniec, wystający łuk opiera się o ścianę zamiast klamki. Dwie sztuki.", "For a handle up to 20 mm wide (`K`). Pull it onto the end and the curved bumper touches the wall instead. You get two.", kam=(-55, 30), tyl=False)
def klamka_okno():
    K = 20.4
    g = P(0, 0, K / 2 + 2.4).difference(P(0, 0, K / 2)).difference(Polygon([(0, 0), (-9, -20), (9, -20)])).union(LineString([(-9, 11), (-7, 20), (0, 23), (7, 20), (9, 11)]).buffer(1.2))
    m = prism(gladko(g, .4), 0, 26)
    return wiele("zderzak|bumper", m, 2), m + m.translate((44, 0, 0))


@dom(397, "Prowadzi brzeg rolety w szczelinie 5 mm. Osiem odcinków po 11 cm, na taśmę.", "Keeps the edge of the blind in a 5 mm slot. Eight 11 cm sections, fixed with tape.", kam=(-50, 30), tyl=False)
def prowadnica():
    g = unary_union([box(-14, 0, 14, 1.8), box(-14, 0, -12, 9), box(-14, 7, 6, 9), box(4.4, 6.0, 6, 9)])
    m = prism(gladko(g, .3), 0, 110)
    return wiele("odcinek|section", m, 8), suma(stoi(m, 110.5 * i) for i in range(2))


@dom(398, "Na ściągaczkę albo myjkę do okien z rączką do 38 mm (`S`)." + WK[0], "For a squeegee or a window vacuum with a grip up to 38 mm wide (`S`)." + WK[1], kam=(-52, 24), zmiany=ZM)
def okna_sciag():
    S_ = 38.0
    m = plyta(S_ + 26, 60, False) + suma(bok(gladko(Polygon([(-16, 4), (22, 4), (14, 50), (20, 60), (11, 63), (0, 50)]), 1.4), x, x + 10) for x in (-S_ / 2 - 10, S_ / 2))
    m -= suma(walec(2.3, -1, 9, 0, y, n=24) + walec(2.3, 2.3, 4.6, 0, y, r2=4.6, n=32) for y in (-18, 18))
    return [("uchwyt|holder", m)], m.rotate((90, 0, 0))


@dom(399, "Na okrągły termometr do 70 mm (`D`). Wysuwa go 6 cm od szyby, żeby nie grzało go okno. PETG albo ASA.", "For a round thermometer up to 70 mm (`D`). It holds it 6 cm off the glass, away from the window's heat. Use PETG or ASA.", kam=(-52, 26), zmiany=ZM, tyl=False)
def termometr():
    D = 70.0
    o = P(0, 0, D / 2 + 3.4, 96).difference(P(0, 0, D / 2 + .2, 96)).union(box(-10, D / 2 + 1, 10, D / 2 + 62)).difference(box(-3, -D, 3, -D / 2 + 6)).union(unary_union([box(s * 3.2 if s > 0 else -6.4, -D / 2 - 9, 6.4 if s > 0 else -3.2, -D / 2) for s in (-1, 1)]))
    m = fazowany(gladko(o.difference(P(0, 0, D / 2 + .2, 96)), .5), 0, 10, .8) + prism(P(0, 0, D / 2 + 3, 96).difference(P(0, 0, D / 2 - 2.4, 96)), 0, 1.6)
    m += klocek(-20, 20, D / 2 + 58, D / 2 + 62, 0, 44) + suma(bok(Polygon([(D / 2 + 59, 9), (D / 2 + 38, 9), (D / 2 + 59, 40)]), x, x + 3) for x in (-9, 6))
    m -= suma(wkret(x, 32, D / 2 + 50, D / 2 + 70) for x in (-14, 14))
    return [("uchwyt|holder", m)], m


# ---------- meble ----------
@dom(401, "Cztery nóżki 10 cm z trzema otworami na wkręty 4 mm. Do lekkiej szafki, do około 30 kg razem, na wydruku jeszcze niesprawdzone.", "Four 10 cm legs with three holes for 4 mm screws. For a light cabinet, up to about 30 kg in total, not yet tested on a real print.", kam=(-60, 20), tyl=False, zmiany={**TYL, "wall_loops": "6", "sparse_infill_density": "20%"})
def nogi():
    m = obrot([(0, 0), (34, 0), (34, 6), (21, 12), (15, 96), (13.6, 100), (0, 100)], 10)
    m -= suma(walec(2.2, -1, 9, 27.4 * np.cos(q), 27.4 * np.sin(q), n=24) + walec(4.6, 6.0, 40, 27.4 * np.cos(q), 27.4 * np.sin(q), n=32) for q in np.radians((18, 138, 258)))
    return wiele("nozka|leg", m, 4), rowno([m.rotate((180, 0, 0)).translate((0, 0, 100))] * 4, 90, 2)


@dom(402, "Po cztery sztuki: 0,6, 1,0, 1,4 i 2,0 mm. Można je układać jedna na drugiej.", "Four of each: 0.6, 1.0, 1.4 and 2.0 mm. They stack.", kam=(-75, 50), tyl=False)
def poziomowanie():
    out = []
    for g in (6, 10, 14, 20):
        m = prism(R(34, 34, 6), 0, g / 10)
        if g > 8:
            m -= prism(zmiesc(f"{g / 10:.1f}", 9, 26), g / 10 - .4, 9)
        else:
            m -= suma(prism(P(-9 + 3.4 * i, 0, 1), -1, 9) for i in range(6))
        out += [(f"podkladka_{g:02d}_{i + 1}|shim_{g:02d}_{i + 1}", m) for i in range(4)]
    return out, rowno([m for _, m in out], 40, 4)


@dom(403, "Na nogę 38 x 38 mm (`A`). Od spodu gniazdo na filc 30 mm. Cztery sztuki.", "For a 38 x 38 mm leg (`A`). There is a seat for a 30 mm felt pad underneath. You get four.", kam=(-60, 34), tyl=False, zmiany=ZM)
def krzesla():
    A = 38.4
    m = Manifold.batch_hull([prism(R(A + 5, A + 5, 5), 0, 1), prism(R(A + 4.4, A + 4.4, 4), 24, 25)]) - prism(R(A, A, 1.4), 4, 60) - walec(15.4, -1, 1.6, n=64)
    m += suma(klocek(-.5, .5, A / 2 - .4, A / 2 + .5, 6, 22).rotate((0, 0, 90 * i)) for i in range(4))
    return wiele("nakladka|cap", m, 4), rowno([m] * 4, 56, 2)


@dom(404, "Na blat do 26 mm (`G`). Miękko zaokrąglone, mocujesz taśmą dwustronną. Cztery sztuki.", "For a tabletop up to 26 mm thick (`G`). Softly rounded, fixed with double-sided tape. You get four.", kam=(-50, 36), tyl=False)
def stol_rog():
    G = 26.0
    zew = Polygon([(0, 44), (-10, 42), (-10, 6)] + [(6 - 16 * np.cos(q), 6 - 16 * np.sin(q)) for q in np.linspace(0, np.pi / 2, 20)] + [(42, -10), (44, 0), (0, 0)])
    m = fazowany(zew.union(Polygon([(-1, -1), (40, -1), (-1, 40)])), 0, 2.6, .6) + prism(zew.intersection(zew.buffer(-.01)), 2, G + 2)
    w = zew.buffer(-1.8)
    m -= prism(w, 2.6, G)
    return wiele("naroznik|corner", m, 4), rowno([m] * 4, 72, 2)


@dom(405, "Sześć gałek w trzech wzorach. Na śrubę M4: wciskasz nakrętkę M4 w gniazdo od spodu.", "Six knobs in three shapes. For an M4 bolt: press an M4 nut into the seat from below.", kam=(-60, 30), tyl=False, zmiany=MOC)
def galki():
    S_ = lambda m: m - walec(2.2, -1, 18, n=24) - prism(szesciokat(3.62), -1, 3.4)
    a = S_(Manifold.batch_hull([walec(9, 0, 1, n=8), prism(affinity.rotate(R(26, 26, 1).buffer(0), 0), 14, 20), prism(R(14, 14, 1), 27, 27.1)]))
    b = S_(obrot([(0, 0), (9, 0), (7.4, 9), (15, 18), (15, 23), (12, 27), (0, 27)], 8))
    c = S_(obrot([(0, 0), (9, 0), (7.4, 9), (15.4, 16), (16, 21), (13, 26), (6, 28), (0, 28)], 64) - suma(walec(1.6, 8, 40, 17 * np.cos(q), 17 * np.sin(q), n=16) for q in np.radians(range(0, 360, 30))))
    return wiele("kostka|cube", a, 2) + wiele("krysztal|crystal", b, 2) + wiele("okragla|round", c, 2), a + b.translate((44, 0, 0)) + c.translate((88, 0, 0))


@dom(406, "Rozstaw 96 mm (`B`), śruby M4 od środka szuflady. Zmierz rozstaw w swoich meblach. Dwie sztuki.", "Holes 96 mm apart (`B`), M4 bolts from inside the drawer. Measure your furniture. You get two.", kam=(-60, 32), tyl=False, zmiany=MOC)
def uchwyty():
    B = 96.0
    li = affinity.rotate(platek(-90, 90, 36, 1), 90, origin=(0, 0))
    m = Manifold.batch_hull([prism(li.buffer(-2), 0, .1), prism(li, 2, 5), prism(li.buffer(-3), 8, 8.1)])
    m -= prism(unary_union([LineString([(-80, 0), (80, 0)]).buffer(.7)] + [LineString([(-46 + 18 * i, 0), (-36 + 18 * i, s * 13)]).buffer(.6) for i in range(6) for s in (-1, 1)]).intersection(li.buffer(-3)), -1, .8)
    m += suma(walec(7, 7, 28, s * B / 2, 0, r2=5.6, n=48) for s in (-1, 1)) - suma(walec(1.75, 6, 40, s * B / 2, 0, n=24) for s in (-1, 1))
    return wiele("uchwyt|pull", m, 2), m.rotate((180, 0, 0)).translate((0, 0, 28)) + m.rotate((180, 0, 0)).translate((0, 50, 28))


@dom(407, "Po dwanaście sztuk na otwór 5, 8 i 10 mm. Wciskasz kciukiem.", "Twelve each for 5, 8 and 10 mm holes. Push them in with your thumb.", kam=(-70, 48), tyl=False)
def wkrety():
    out = []
    for d in (5, 8, 10):
        m = obrot([(0, 0), (d / 2 + 2.2, 0), (d / 2 + 2.6, .5), (d / 2 + 1.8, 1.4), (d / 2 - .1, 1.4), (d / 2 + .05, 3.6), (d / 2 - .5, 5.4), (0, 5.4)], 48) - klocek(-.5, .5, -9, 9, 2.6, 9)
        out += [(f"zaslepka_{d}_{i + 1}|cap_{d}_{i + 1}", m) for i in range(12)]
    return out, rowno([m for _, m in out], 19, 12)


@dom(408, "Na otwór 5 mm (`D`). Dwanaście kołków z podpórką. Do lekkich półek: na książki lepiej kupić metalowe.", "For a 5 mm hole (`D`). Twelve pins with a ledge. For light shelves: buy metal ones for books.", kam=(-65, 42), tyl=False, zmiany=MOC)
def kolki():
    D = 5.0
    g = unary_union([box(0, -7, 11, 0), Polygon([(0, 0), (4, 0), (0, 7)]), box(0, -7, 4, 6)])
    m = prism(gladko(g, .5), 0, 11)
    kol = walec(D / 2 - .04, 0, 9, n=32).rotate((0, -90, 0)).translate((0.1, -3.5, 5.5))
    kol = kol ^ klocek(-20, 20, -20, 20, 5.5 - 2.1, 99)
    m2 = m ^ klocek(-20, 20, -20, 20, 3.4, 99)
    return wiele("kolek|pin", (m2 + kol).translate((0, 0, -3.4)), 12), rowno([(m2 + kol).translate((0, 0, -3.4))] * 12, 28, 6, 22)


@dom(409, "Na dwie ścianki po 16 mm (`G`). Nasuwasz od góry, komody stoją równo. Cztery sztuki.", "For two 16 mm panels (`G`). Slide it on from above and the units stay in line. You get four.", kam=(-55, 30), tyl=False, zmiany=ZM)
def zlaczka():
    G = 32.4
    g = unary_union([box(-3, 0, G + 3, 3), box(-3, -30, 0, 3), box(G, -30, G + 3, 3), P(.3, -27, 1.0), P(G - .3, -27, 1.0)])
    m = profil(gladko(g, .4), 24, .7)
    return wiele("zlaczka|joiner", m, 4), rowno([stoi(m)] * 4, 50, 2)


@dom(411, "Szuflada 21 x 16 cm, wysoka na 3 cm, i dwie szyny na wkręty. Mieści długopisy, kable i notes.", "A 21 x 16 cm drawer, 3 cm deep, with two screw-on rails. Holds pens, cables and a notebook.", kam=(-58, 28), tyl=False)
def szuflada():
    g = R(206, 158, 5)
    m = pudlo(g, 30, 1.6, 1.4) + klocek(-106, -102, -76, 76, 26, 30) + klocek(102, 106, -76, 76, 26, 30)
    m += suma(przod(Polygon([(s * 103, 30), (s * 107, 30), (s * 107, 28.6), (s * 103, 24.4)]), -76, 76) for s in (-1, 1))
    sz = unary_union([box(-16, 0, 4, 3), box(1, 0, 4, 10.4), Polygon([(4, 7.6), (4, 10.4), (-2.4, 10.4), (-2.4, 9.2)])])
    s_ = prism(gladko(sz, .3), 0, 150)
    s_ -= suma(walec(2.1, -1, 9, n=8).rotate((-90, 0, 0)).translate((-9, 0, z)) + walec(4.4, 3, 9, n=32).rotate((-90, 0, 0)).translate((-9, 0, z)) for z in (24, 126))
    return [("szuflada|drawer", m), ("szyna_lewa|left_rail", s_), ("szyna_prawa|right_rail", s_.mirror((1, 0, 0)))], m


@dom(412, "Hak chowa się pod blatem, słuchawki wiszą pałąkiem na szerokim łuku. Dwa wkręty.", "The hook hides under the desk and the headband rests on a wide curve. Two screws.", kam=(-52, 14), zmiany=MOC)
def sluch_blat():
    g = unary_union([box(-34, -6, 34, 0), krzywa2([(20, -4), (22, -26), (14, -44), (-8, -50), (-28, -44), (-32, -36)], 60).buffer(4.4), Polygon([(6, -6), (32, -6), (22, -24)])])
    m = profil(gladko(g, 1.2), 40, 2)
    m -= suma(walec(2.4, -20, 20, n=8).rotate((90, 0, 0)).translate((x, 0, 20)) + walec(5.2, 0, 60, n=32).rotate((90, 0, 0)).translate((x, -3.6, 20)) for x in (-24, 2))
    return [("hak|hook", m)], stoi(m)


@dom(413, "Dwie półki wsuwasz w dwie ścianki i przykręcasz w rogu. Bok 12 cm. Do około 1 kg na półkę, na wydruku jeszcze niesprawdzone.", "Two shelves slide into two walls that screw into the corner. 12 cm sides. Up to about 1 kg per shelf, not yet tested on a real print.", kam=(-45, 24), tyl=False)
def narozna():
    q = Polygon([(0, 0)] + [(114 * np.cos(a), 114 * np.sin(a)) for a in np.linspace(0, np.pi / 2, 40)]).buffer(-3).buffer(3)
    p = prism(q.difference(siatka(q, 22, 4.4, 1.1, 14)).union(unary_union([box(40, -3, 70, 6), box(-3, 40, 6, 70)])), 0, 3)
    s_ = box(0, 0, 112, 116).difference(siatka(box(0, 0, 112, 116), 26, 6, 1.2, 16)).difference(unary_union([box(40 - .1, z - .1, 70 + .1, z + 3.1) for z in (18, 92)]))
    s_ = prism(gladko(s_, .2), 0, 3) - suma(walec(2.2, -1, 9, 100, z, n=24) for z in (8, 110))
    W1 = s_.rotate((90, 0, 0))
    W2 = s_.rotate((90, 0, 90)).translate((-3, 0, 0))
    P_ = suma(p.translate((0, 0, z)) for z in (18, 92))
    return wiele("polka|shelf", p, 2) + wiele("scianka|wall", s_, 2), (P_ + W1 + W2).rotate((0, 0, 180))


@dom(414, "Moduł 11 x 11 x 5 cm z jedną szufladką. Stawiasz jeden na drugim, boczne listwy trzymają je w miejscu.", "An 11 x 11 x 5 cm module with one drawer. They stack and the side strips keep them in line.", kam=(-55, 26), tyl=False)
def komoda():
    kor = box(-56, 0, 56, 50).difference(box(-53.8, 1.8, 53.8, 48.2))
    k = przod(gladko(kor, .1), -56, 56) + przod(gladko(box(-56, 0, 56, 50), .1), 54.4, 56)
    k = k - przod(siatka(box(-46, 6, 46, 44), 16, 4, 1.1, 2), 50, 60)
    k += klocek(56, 57.6, -49, 56, 40, 53) + klocek(-57.6, -56, -49, 56, 40, 53)
    s_ = pudlo(R(106.8, 106.4, 3), 44.6, 1.4, 1.2) - przod(gladko(box(-18, 32, 18, 60), 6), -60, -50)
    korp = k.rotate((-90, 0, 0)).translate((0, 0, 56))                      # drukuje sie plecami do stolu
    return [("korpus|body", korp), ("szufladka|drawer", s_)], k + s_.translate((0, -26, 2.2)) + k.translate((0, 0, 50)) + s_.translate((0, 0, 52.2))


@dom(417, "Klips na brzeg kosza albo półki do 20 mm (`T`), karteczka 80 x 34 mm. Trzy sztuki.", "A clip for a basket or shelf edge up to 20 mm (`T`), with an 80 x 34 mm label. You get three.", kam=(-50, 26), tyl=False)
def tabliczka_regal():
    T = 20.0
    g = unary_union([box(-1.8, -36, 0, 2), box(-1.8, 0, T + 2, 2), box(T, -16, T + 2, 2), P(T + .1, -14, .9), box(-4.4, -36, -1, -34.6), box(-4.4, -36, -3.1, -31.4), box(-4.4, -2, -1, -.6), box(-4.4, -5.2, -3.1, -.6)])
    m = prism(gladko(g, .2), 0, 82)
    return wiele("tabliczka|label", m, 3), stoi(m) + stoi(m, 100)


@dom(418, "Zawias 50 x 44 mm drukowany w całości, ośka jest już w środku. Cztery sztuki, na wkręty 3 mm.", "A 50 x 44 mm hinge printed in one go with the pin inside. You get four, for 3 mm screws.", kam=(-65, 42), tyl=False, zmiany=MOC)
def zawias():
    r, c = 4.0, .35
    os_ = lambda y0, y1: walec(r, y0, y1, n=40).rotate((-90, 0, 0)).translate((0, 0, r))
    A = klocek(r + .8, 25, -22, 22, 0, 3)
    B = klocek(-25, -r - .8, -22, 22, 0, 3)
    K = [(-22, -13.4), (-13.0, -4.6), (-4.2, 4.2), (4.6, 13.0), (13.4, 22)]
    for i, (y0, y1) in enumerate(K):
        q = os_(y0, y1) + (klocek(0, r + 2, y0, y1, 0, 3) if i % 2 == 0 else klocek(-r - 2, 0, y0, y1, 0, 3))
        if i % 2 == 0:
            A += q
        else:
            B += q
    for i, (y0, y1) in enumerate(K):
        if i % 2:                                                          # skrzydlo B ma czopy w obie strony
            for yy, d in ((y0, -1), (y1, 1)):
                B += Manifold.batch_hull([walec(2.6, 0, .01, n=32).rotate((-90, 0, 0)).translate((0, yy - .3 * d, r)), walec(.6, 0, .01, n=32).rotate((-90, 0, 0)).translate((0, yy + 2.0 * d, r))])
                A -= Manifold.batch_hull([walec(2.6 + c, 0, .01, n=32).rotate((-90, 0, 0)).translate((0, yy - .3 * d, r)), walec(.6 + c, 0, .01, n=32).rotate((-90, 0, 0)).translate((0, yy + 2.4 * d, r))])
    A -= suma(walec(r + .4, y0 - .4, y1 + .4, n=40).rotate((-90, 0, 0)).translate((0, 0, r)) for i, (y0, y1) in enumerate(K) if i % 2)
    B -= suma(walec(r + .4, y0 - .0, y1 + .0, n=40).rotate((-90, 0, 0)).translate((0, 0, r)) for i, (y0, y1) in enumerate(K) if i % 2 == 0) - suma(Manifold.batch_hull([walec(2.6, 0, .01, n=32).rotate((-90, 0, 0)).translate((0, yy - .3 * d, r)), walec(.6, 0, .01, n=32).rotate((-90, 0, 0)).translate((0, yy + 2.0 * d, r))]) for i, (y0, y1) in enumerate(K) if i % 2 for yy, d in ((y0, -1), (y1, 1)))
    dz = suma(walec(1.7, -1, 9, s * 17, y, n=20) + walec(1.7, 1.4, 3.05, s * 17, y, r2=3.3, n=24) for s in (-1, 1) for y in (-14, 14))
    m = (A + B) - dz
    return [(f"zawias_{i + 1}|hinge_{i + 1}", m, 2) for i in range(4)], rowno([m] * 4, 64, 2, 56)


@dom(419, "Dwie obudowy na magnesy 10 x 3 mm. Jedna na korpus, druga na drzwiczki, magnesy przyciągają się przez milimetr plastiku. Sprawdź bieguny, zanim je wciśniesz. Dwa komplety.", "Two housings for 10 x 3 mm magnets, one on the cabinet and one on the door. The magnets pull through a millimetre of plastic. Check the poles before pressing them in. Two sets.", kam=(-60, 36), tyl=False, zmiany=ZM)
def magnes_drzwi():
    m = fazowany(R(46, 16, 5), 0, 8, 1) - walec(5.1, 1.0, 20, 0, 0, n=48) - suma(walec(1.8, -1, 20, x, 0, n=24) + walec(1.8, 5.2, 8.1, x, 0, r2=4, n=32) for x in (-15.6, 15.6))
    return wiele("obudowa|housing", m, 4), rowno([m] * 4, 58, 2, 28)


@dom(420, "Wkręt chowa się w środku. Na wierzch naklej kawałek gumy albo filcu. Dwie sztuki.", "The screw hides inside. Stick a bit of rubber or felt on top. You get two.", kam=(-60, 30), tyl=False, zmiany={**TYL, "wall_loops": "6", "sparse_infill_density": "25%"})
def odbojnik():
    m = obrot([(2.4, 0), (20, 0), (21, 1), (17, 34), (15, 36), (6, 36), (6, 8), (2.4, 8)], 96)
    return wiele("odbojnik|bumper", m, 2), m + m.translate((56, 0, 0))


@dom(421, "Szesnaście cienkich języczków na taśmę dwustronną: uginają się i szuflada domyka się miękko.", "Sixteen thin tongues on double-sided tape: they flex and the drawer closes softly.", kam=(-65, 42), tyl=False)
def odb_szuflady():
    g = unary_union([box(0, 0, 14, 1.4), krzywa2([(13, .8), (17, 2), (15, 5.4), (4, 6.6)], 40).buffer(.55)])
    m = prism(g, 0, 10)
    return wiele("odbojnik|bumper", m, 16), rowno([m] * 16, 24, 8, 14)


@dom(422, "Na kółko do 60 mm średnicy. Krzesło stoi w miejscu, a podłoga się nie rysuje. Pięć sztuk.", "For castors up to 60 mm in diameter. The chair stays put and the floor stays unmarked. You get five.", kam=(-60, 34), tyl=False)
def kolko():
    m = fazowany(P(0, 0, 36, 96), 0, 15, 2) - Manifold.sphere(56, 96).translate((0, 0, 60))
    return wiele("miseczka|cup", m, 5), rowno([m] * 5, 84, 3)


@dom(423, "Blat 24 x 12 cm pochylony o 15 stopni, na dwóch bokach na wcisk. Pod spód przyklej gumki. Wydrukuj dwa, po jednym na stopę, jeśli chcesz szerszy.", "A 24 x 12 cm top tilted by 15 degrees on two press-fit sides. Stick rubber pads underneath. Print two for a wider one.", kam=(-56, 26), zmiany=ZM)
def podnozek():
    b = Polygon([(-58, 0), (58, 0), (58, 71), (-58, 40)]).difference(gladko(Polygon([(-46, 11), (46, 11), (46, 54), (-46, 30)]), 7))
    kat = np.degrees(np.arctan2(31, 116))
    for y in (-32, 32):
        z = 55.5 + y * 31 / 116
        b = b.union(affinity.translate(affinity.rotate(box(-10, -1, 10, 3.8), kat, origin=(0, 0)), y, z))
    b = prism(b, 0, 5)
    g = R(238, 120, 12)
    t = fazowany(g.difference(siatka(g, 26, 8, 1.1, 14).difference(unary_union([box(s * 96 - 10, -99, s * 96 + 10, 99) for s in (-1, 1)]))), 0, 4, .6)
    t += prism(unary_union([LineString([(-100, y), (100, y)]).buffer(1.2) for y in range(-48, 49, 24)]).intersection(g.buffer(-8)).difference(siatka(g, 26, 8, 1.1, 14)), 3.9, 5.6)
    c = np.cos(np.radians(kat))
    t -= suma(klocek(s * 96 - 2.6, s * 96 + 2.6, y / c - 10.15, y / c + 10.15, -1, 9) for s in (-1, 1) for y in (-32, 32))
    return [("blat|top", t)] + wiele("bok|side", b, 2), t.rotate((kat, 0, 0)).translate((0, 0, 55.5)) + suma(stoi(b, s * 96 - 2.5) for s in (-1, 1))


@dom(424, "Na deskę 18 x 200 mm (`G`, `S`) o dowolnej długości do 60 cm. Pod monitor do około 6 kg, na wydruku jeszcze niesprawdzone. Deskę wsuwasz w szczelinę.", "For an 18 x 200 mm board (`G`, `S`) up to 60 cm long. For a monitor up to about 6 kg, not yet tested on a real print. The board slides into the slot.", kam=(-50, 24), tyl=False, zmiany={**TYL, "wall_loops": "5"})
def monitor():
    G, S_ = 18.4, 201.0
    g = box(-112, 0, 112, 96).difference(gladko(Polygon([(-94, 12), (94, 12), (94, 62), (-94, 62)]), 10)).difference(box(-S_ / 2, 72, S_ / 2, 72 + G))
    m = prism(gladko(g, 1), 0, 16) + prism(box(-112, 64, 112, 96), 0, 4)
    return wiele("bok|side", m, 2), m.transform(LEZY) + m.transform(LEZY).mirror((1, 0, 0)).translate((300, 0, 0))


@dom(425, "Na trzy kije 25 mm (`D`) i deskę z trzema wkrętami. Nogi rozchylają się o 12 stopni. Trzy łączniki. Na kubek i książkę, nie do siedzenia.", "For three 25 mm poles (`D`) and a board, three screws each. The legs splay by 12 degrees. Three joints. For a mug and a book, not for sitting.", kam=(-55, 28), tyl=False, zmiany=MOC)
def stolik():
    D = 25.4
    m = fazowany(P(0, 0, 36, 96), 0, 7, 1)
    t = walec(D / 2 + 4, -20, 58, n=64).rotate((0, 12, 0)).translate((-2, 0, 4)).trim_by_plane((0, 0, 1), 5)
    m += t
    m -= walec(D / 2, 4, 90, n=64).rotate((0, 12, 0)).translate((-2, 0, 4))
    m -= suma(walec(2.3, -1, 9, 28 * np.cos(q), 28 * np.sin(q), n=24) + walec(2.3, 4.8, 7.1, 28 * np.cos(q), 28 * np.sin(q), r2=4.6, n=32) for q in np.radians((60, 180, 300)))
    return wiele("lacznik|joint", m, 3), suma(m.rotate((180, 0, 0)).translate((90 * i, 0, 60)) for i in range(3))
