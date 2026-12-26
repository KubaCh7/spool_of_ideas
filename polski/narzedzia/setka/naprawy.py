"""Naprawy, warsztat i montaz: 426-500."""
from .domowe import *  # noqa: F403

ZM = {**TYL, "wall_loops": "4"}
MOC = {**TYL, "wall_loops": "6"}
WK = (" Przykręcasz na wkręty 4 mm albo naklejasz na mocną taśmę dwustronną.", " Fix it with 4 mm screws or strong double-sided tape.")


def _trzpien(D, S_):
    return P(0, 0, D / 2 + .1, 48).intersection(box(-19, -19, 19, S_ - D / 2 + .1))


@dom(426, "Trzpień 6 mm ze ścięciem 4,6 mm (`D`, `S`), średnica 42 mm. PLA zmięknie przy piekarniku, więc tylko PETG albo ABS. Zmierz trzpień suwmiarką.", "A 6 mm shaft with a 4.6 mm flat (`D`, `S`), 42 mm wide. PLA would soften near an oven, so use PETG or ABS only. Measure the shaft with a caliper.", kam=(-62, 38), tyl=False, zmiany=ZM)
def piekarnik():
    D, S_ = 6.0, 4.6
    m = obrot([(0, 0), (21, 0), (21, 7), (19, 9), (15, 10), (0, 10)], 96)
    gr = fazowany(gladko(unary_union([box(-5.4, -19, 5.4, 19), Polygon([(-5.4, 12), (5.4, 12), (0, 20.6)])]), 1.6), 9.8, 27, 1.4)
    m = m + gr - prism(P(0, 0, 18).difference(P(0, 0, 7)).difference(unary_union([przes(box(0, -1, 30, 1), 0, 0, 60 * i) for i in range(6)])), -1, 6) - prism(_trzpien(D, S_), -1, 15)
    return [("pokretlo|knob", m - klocek(-.8, .8, 6, 18, 26.2, 40))]


@dom(427, "Na trzpień kwadratowy 5 mm (`A`). Skala od 0 do 5. Zmierz zawór: głowice termostatyczne mają inny mechanizm i tym ich nie zastąpisz.", "For a 5 mm square spindle (`A`). A scale from 0 to 5. Measure your valve: thermostatic heads work differently and can't be replaced with this.", kam=(-60, 32), tyl=False, zmiany=ZM)
def grzejnik_pok():
    A = 5.0
    m = fazowany(fala(24, 1.2, 10), 0, 30, 2) - walec(16, -1, 18, n=64) + walec(7, 0, 19, n=48) - prism(R(A + .25, A + .25, .2), -1, 22)
    m += suma(klocek(6, 17, -.8, .8, 0, 18.5).rotate((0, 0, 60 * i)) for i in range(6))
    m -= suma(prism(affinity.translate(zmiesc(str(i), 6, 7), 16.4 * np.sin(np.pi / 3 * i), 16.4 * np.cos(np.pi / 3 * i)), 29.3, 40) for i in range(6))
    return [("pokretlo|knob", m)]


@dom(429, "Średnica 28 mm, otwór 6 mm (`D`, `O`), szerokość 10 mm. Tylko PETG albo ABS: zmywarka ma 60-70 stopni. Cztery sztuki.", "28 mm wide, a 6 mm hole (`D`, `O`), 10 mm thick. PETG or ABS only: a dishwasher runs at 60 to 70 degrees. You get four.", kam=(-60, 38), tyl=False, zmiany={**TYL, "wall_loops": "5", "sparse_infill_density": "30%"})
def zmywarka():
    D, O = 28.0, 6.0
    m = obrot([(O / 2 + .2, 0), (D / 2 - 1.2, 0), (D / 2, 1.2), (D / 2, 8.8), (D / 2 - 1.2, 10), (O / 2 + .2, 10)], 96)
    m -= suma(walec(2.2, -1, 20, 8.4 * np.cos(q), 8.4 * np.sin(q), n=24) for q in np.radians(range(0, 360, 60)))
    return wiele("kolko|wheel", m, 4), rowno([m] * 4, 38, 2)


@dom(430, "Na pręt albo krawędź półki do 6 mm (`T`), rozstaw 30 mm. Zmierz ułamany kawałek. Dwie sztuki, lewa i prawa.", "For a rail or shelf edge up to 6 mm thick (`T`), 30 mm pitch. Measure the broken piece. You get a left and a right one.", kam=(-55, 32), tyl=False, zmiany=MOC)
def lodowka():
    T = 6.2
    g = unary_union([box(0, 0, 4, 44), box(0, 0, T + 8, 4), box(T + 4, 0, T + 8, 14), P(T + 4.2, 12, 1.0), Polygon([(4, 4), (8, 4), (4, 8)])])
    m = profil(gladko(g, .5), 16, .7) - walec(2.2, -9, 9, n=8).rotate((0, 90, 0)).translate((2, 34, 8))
    return [("lewy|left", m), ("prawy|right", m.mirror((1, 0, 0)))], stoi(m) + stoi(m, 40)


@dom(431, "Pięć kółek o module 1: 10, 14, 20, 28 i 40 zębów, otwór 3 mm (`O`). Moduł liczysz tak: średnica zewnętrzna podzielona przez liczbę zębów plus 2.", "Five gears with module 1: 10, 14, 20, 28 and 40 teeth, a 3 mm bore (`O`). To find the module, divide the outer diameter by the number of teeth plus 2.", kam=(-65, 44), tyl=False, zmiany=MOC)
def zebatki():
    O, out = 3.0, []
    for z in (10, 14, 20, 28, 40):
        r = z / 2
        pk = []
        for i in range(z):
            for d, rr in ((-.27, r - 1.2), (-.235, r), (-.10, r + .95), (.10, r + .95), (.235, r), (.27, r - 1.2)):
                q = 2 * np.pi * (i + d) / z
                pk.append((rr * np.cos(q), rr * np.sin(q)))
        g = Polygon(pk).buffer(0)
        if z >= 28:
            g = g.difference(unary_union([P((r * .58) * np.cos(q), (r * .58) * np.sin(q), r * .2) for q in np.radians(range(0, 360, 60))]))
        out.append((f"zebatka_{z}|gear_{z}", prism(g.difference(P(0, 0, O / 2 + .1, 24)), 0, 6)))
    return out, rowno([m for _, m in out], 46, 3)


@dom(433, "Przykręcasz do ściany, listwa z rowkiem wskakuje na klips. Na listwę z zaczepem 12 mm (`H`). Sześć sztuk.", "Screw it to the wall and the grooved board snaps on. For boards with a 12 mm clip slot (`H`). You get six.", kam=(-60, 38), tyl=False, zmiany=ZM)
def listwa_klips():
    H = 12.0
    g = unary_union([box(0, 0, 3, 34), LineString([(2, 17 - H / 2 + 1), (9, 17 - H / 2), (11.4, 17 - H / 2 + 2)]).buffer(1.1), LineString([(2, 17 + H / 2 - 1), (9, 17 + H / 2), (11.4, 17 + H / 2 - 2)]).buffer(1.1)])
    m = prism(gladko(g, .3), 0, 22)
    o = walec(2.2, -9, 40, n=8).rotate((0, 90, 0)).translate((0, 17, 11)) + walec(4.4, 1.6, 40, n=8).rotate((0, 90, 0)).translate((0, 17, 11)) ^ klocek(1.6, 40, 17 - H / 2 + 2, 17 + H / 2 - 2, 0, 22)
    return wiele("klips|clip", m - o, 6), rowno([m - o] * 6, 26, 3, 46)


@dom(434, "Na płytę 16-18 mm z otworem 35 mm. Wciskasz z dwóch stron, środek jest pusty na palec. Dwie sztuki.", "For a 16 to 18 mm panel with a 35 mm hole. Push the halves in from both sides, with room for a finger in the middle. You get two.", kam=(-55, 34), tyl=False)
def klamka_push():
    a = obrot([(13.6, 0), (22, 0), (23, 1), (23, 2.4), (17.3, 3.4), (17.2, 13), (15.6, 13), (15.6, 4), (13.6, 1.6)], 96)
    b = obrot([(13.4, 0), (22, 0), (23, 1), (23, 2.4), (15.3, 3.4), (15.35, 13), (13.4, 13)], 96)
    return wiele("zewnetrzna|outer", a, 2) + wiele("wewnetrzna|inner", b, 2), a + b.rotate((180, 0, 0)).translate((0, 0, 30)).translate((60, 0, 0))


@dom(435, "Osiem nóżek: okrągłe 12 mm i podłużne 38 x 8 mm, grubość 2,4 mm (`G`). Pod spód cienka taśma dwustronna, na wierzch gumka w płynie albo kawałek dętki.", "Eight feet: round 12 mm and long 38 x 8 mm, 2.4 mm thick (`G`). Thin double-sided tape underneath and a bit of inner tube on top for grip.", kam=(-65, 46), tyl=False)
def laptop_nozka():
    G = 2.4
    a, b = fazowany(P(0, 0, 6, 64), 0, G, .6), fazowany(R(38, 8, 3.9), 0, G, .6)
    return wiele("okragla|round", a, 4) + wiele("podluzna|long", b, 4), rowno([a] * 4 + [b] * 4, 46, 4, 20)


@dom(436, "Na śrubę M5 z łbem sześciokątnym (`M`), regulowana od 20 do 32 mm. Śrubę wciskasz w stopkę. Tylko PETG albo ABS. Cztery sztuki.", "For an M5 hex bolt (`M`), adjustable from 20 to 32 mm. Press the bolt head into the foot. PETG or ABS only. You get four.", kam=(-60, 30), tyl=False, zmiany=MOC)
def agd_nozka():
    m = obrot([(0, 0), (15, 0), (16, 1), (14, 14), (12.6, 15.4), (0, 15.4)], 96) - walec(2.7, 4, 40, n=24) - prism(szesciokat(4.15), -1, 5.2)
    return wiele("nozka|foot", m, 4), rowno([m] * 4, 42, 2)


@dom(437, "Zaślepka z języczkiem 12 x 7 mm (`A`, `B`) na paseczku, więc się nie zgubi. Drukuj z TPU, jeśli masz: PLA będzie sztywne. Cztery sztuki.", "A 12 x 7 mm plug (`A`, `B`) on a strap so it won't get lost. Print it in TPU if you have some: PLA is stiff. You get four.", kam=(-65, 44), tyl=False)
def port():
    A, B = 12.0, 7.0
    m = fazowany(R(A + 5, B + 5, 3), 0, 1.6, .4) + prism(R(A - .1, B - .1, 1.4), 1.5, 5.6) - prism(R(A - 3, B - 3, .8), 2, 9)
    m += prism(box(A / 2 + 1, -1.6, A / 2 + 20, 1.6).union(P(A / 2 + 22, 0, 4)).difference(P(A / 2 + 22, 0, 1.6)), 0, .8)
    return wiele("zaslepka|plug", m, 4), rowno([m] * 4, 46, 2, 20)


@dom(439, "Na taśmę 25 mm (`W`): trzy szczeliny z ząbkami. Cztery sztuki.", "For 25 mm webbing (`W`): three slots with teeth. You get four.", kam=(-65, 44), tyl=False, zmiany=MOC)
def szelka():
    W = 25.0
    g = R(W + 9, 28, 4).difference(unary_union([box(-W / 2 - .8, y - 2, W / 2 + .8, y + 2) for y in (-8, 0, 8)]))
    m = fazowany(gladko(g, .5), 0, 4.4, .8)
    m += klocek(-W / 2, W / 2, -4.7, -3.9, 4.3, 5.2)
    return wiele("regulator|adjuster", m, 4), rowno([m] * 4, 44, 2, 38)


@dom(440, "Średnica 50 mm, szerokość 18 mm, oś 6 mm (`D`, `W`, `O`). PETG. Na lekką walizkę i krótkie trasy: bez gumy jest głośne. Dwie sztuki.", "50 mm wide, 18 mm thick, a 6 mm axle (`D`, `W`, `O`). PETG. For a light case and short trips: without rubber it is loud. You get two.", kam=(-60, 36), tyl=False, zmiany={**TYL, "wall_loops": "6", "sparse_infill_density": "35%"})
def walizka_kolo():
    D, W, O = 50.0, 18.0, 6.0
    m = obrot([(O / 2 + .2, 0), (D / 2 - 1.6, 0), (D / 2, 1.6), (D / 2, W - 1.6), (D / 2 - 1.6, W), (O / 2 + .2, W)], 128) - suma(walec(4.4, -1, 40, 14.6 * np.cos(q), 14.6 * np.sin(q), n=32) for q in np.radians(range(0, 360, 60)))
    return wiele("kolo|wheel", m, 2), m + m.translate((60, 0, 0))


@dom(441, "Dwie połówki na cztery śruby M3 x 16. Obejmują taśmę albo linkę uchwytu 30 x 6 mm (`A`, `B`). Długość 11 cm.", "Two halves with four M3 x 16 bolts. They clamp a 30 x 6 mm handle strap (`A`, `B`). 11 cm long.", kam=(-60, 34), tyl=False, zmiany=MOC)
def walizka_raczka():
    A, B = 30.6, 6.4
    g = gladko(R(112, 42, 16), 1)
    m = Manifold.batch_hull([prism(g.buffer(-6), 0, .1), prism(g.buffer(-1.4), 4, 4.1), prism(g, 9, 12)])
    m -= klocek(-99, 99, -A / 2, A / 2, 12 - B / 2, 20)
    X = [(sx * 34, sy * 18.0) for sx in (-1, 1) for sy in (-1, 1)]
    a = m - suma(walec(1.7, -1, 20, x, y, n=20) + walec(3.0, -1, 5, x, y, n=24) for x, y in X)
    b = m - suma(walec(1.7, -1, 20, x, y, n=20) + walec(3.35, -1, 5, x, y, n=6) for x, y in X)
    return [("gora|top", a), ("dol|bottom", b)], b + a.rotate((180, 0, 0)).translate((0, 0, 24.2))


@dom(442, "Wysokość 32 mm (`H`), dwa otwory co 26 mm na wkręty 3,5 mm. Dwie sztuki.", "32 mm high (`H`) with two holes 26 mm apart for 3.5 mm screws. You get two.", kam=(-60, 32), tyl=False, zmiany=MOC)
def walizka_stopka():
    H = 32.0
    m = Manifold.batch_hull([prism(R(44, 20, 8), 0, 1), prism(R(30, 15, 7), H - 1, H)])
    m -= suma(walec(1.9, -1, 60, x, 0, n=24) + walec(3.8, 5, 60, x, 0, n=32) for x in (-13, 13))
    return wiele("stopka|foot", m, 2), (m + m.translate((60, 0, 0))).rotate((180, 0, 0)).translate((0, 0, H))


@dom(443, "Na rurkę 22 mm (`D`), zakrywa otwór do 60 mm. Rozcięta, więc zakładasz bez odkręcania rury. Dwie sztuki.", "For a 22 mm pipe (`D`), covers a hole up to 60 mm. It is split, so you fit it without undoing the pipe. You get two.", kam=(-60, 38), tyl=False)
def rozeta():
    D = 22.0
    m = obrot([(D / 2 + .2, 0), (34, 0), (35, 1), (33, 4), (20, 8), (D / 2 + 2, 10), (D / 2 + .2, 10)], 128)
    a = m.trim_by_plane((0, 1, 0), .1)
    cz = lambda s: prism(Polygon([(s * 18, 3), (s * 26, 3), (s * 26, -.2), (s * 28, -5), (s * 16, -5), (s * 18, -.2)]), .6, 3)
    p1 = a + suma(cz(s) for s in (-1, 1)) ^ klocek(-99, 99, -99, 99, 0, 99)
    b = m.trim_by_plane((0, -1, 0), .1) - suma(prism(Polygon([(s * 17.8, .1), (s * 26.2, .1), (s * 28.3, -5.3), (s * 15.7, -5.3)]), -1, 3.2) for s in (-1, 1))
    return wiele("polowa_1|half_1", p1, 2) + wiele("polowa_2|half_2", b, 2), p1 + b


@dom(444, "Na drążek 22 mm (`D`) i stożkową słuchawkę 24/21 mm (`A`). Kąt 25 stopni. PETG. Drążek zaciskasz śrubą M5 x 30.", "For a 22 mm rail (`D`) and a tapered 24/21 mm handset (`A`). Tilted 25 degrees. PETG. An M5 x 30 bolt clamps the rail.", kam=(-55, 30), tyl=False, zmiany=MOC)
def prysznic_uchwyt():
    D, A = 22.0, 24.0
    g = gladko(P(0, 0, D / 2 + 6).union(box(-7, 0, 7, 32)).union(affinity.translate(R(24, 16, 3), 0, -D / 2 - 8)), 2).difference(P(0, 0, D / 2 + .1)).difference(box(-1.2, -40, 1.2, 0))
    m = prism(g, 0, 30)
    t = (walec(A / 2 + 4.6, -4, 60, n=64)).rotate((25, 0, 0)).translate((0, 46, -4)).trim_by_plane((0, 0, 1), 0).trim_by_plane((0, 0, -1), -30)
    m += t + klocek(-7, 7, 14, 36, 0, 30)
    m -= walec(A / 2 - 1.6, -20, 80, r2=A / 2 + 1.0, n=64).rotate((25, 0, 0)).translate((0, 46, -4)) + walec(D / 2 + .1, -1, 40)
    m -= klocek(-6.6, 6.6, 50, 90, -9, 60)
    m -= walec(2.7, -40, 40, n=8).rotate((0, 90, 0)).translate((0, -D / 2 - 9, 15))
    return [("uchwyt|holder", m)]


@dom(445, "Dwie tulejki na śruby deski: 5,8 mm w środku i 13 mm na zewnątrz (`O`, `Z`), do tego cztery podkładki. Zmierz luz w otworach muszli.", "Two sleeves for the seat bolts: 5.8 mm inside and 13 mm outside (`O`, `Z`), plus four washers. Measure the play in the holes.", kam=(-60, 34), tyl=False, zmiany=ZM)
def deska_wc():
    O, Z = 5.8, 13.0
    t = obrot([(O / 2 + .2, 0), (12, 0), (12, 2), (Z / 2 + .1, 2.8), (Z / 2 - .5, 20), (O / 2 + .2, 20)], 64)
    p = obrot([(O / 2 + .3, 0), (13, 0), (13, 1.6), (O / 2 + .3, 2.4)], 64)
    return wiele("tulejka|sleeve", t, 2) + wiele("podkladka|washer", p, 4), t + t.translate((34, 0, 0)) + suma(p.translate((34 * i, 40, 0)) for i in range(4))


@dom(446, "Klips na blat do 40 mm z trzpieniem 12 mm na ramię lampki (`O`). Dociskasz śrubą z druku. PETG przy ciepłej lampie.", "A clamp for tabletops up to 40 mm with a 12 mm socket for the lamp arm (`O`). A printed screw tightens it. Use PETG for warm lamps.", kam=(-50, 26), tyl=False, zmiany={**TYL, "wall_loops": "6", "sparse_infill_density": "30%"})
def lampa():
    O = 12.0
    g = gladko(unary_union([box(-12, 0, 0, 74), box(-12, 60, 46, 74), box(-12, 0, 46, 16)]), 2)
    m = fazowany(g, 0, 28, 1.6) - walec(O / 2 + .15, -1, 99, n=8).rotate((-90, 0, 0)).translate((22, 60.0, 14))
    f = P(.8, 0, 7.6, 48)
    m -= skret(f.buffer(.4), 24, 360 * 24 / 4, co=.3).rotate((-90, 0, 0)).translate((28, -2, 14))
    s_ = fazowany(fala(15, 1.2, 10), 0, 10, 1.4) + skret(f, 44, 360 * 44 / 4, co=.3).translate((0, 0, 9.9)) + Manifold.sphere(5, 32).translate((0, 0, 54))
    return [("imadlo|clamp", m), ("sruba|screw", s_)], m.transform(LEZY) + s_.translate((14, 28, -22))


@dom(447, "Gwint 40 x 2,5 mm do oprawki E27 z gwintowanym kołnierzem (`P`, `D`). Tylko z żarówką LED, PETG. Dwie sztuki.", "A 40 x 2.5 mm thread for E27 sockets with a threaded skirt (`P`, `D`). LED bulbs only, PETG. You get two.", kam=(-60, 34), tyl=False, zmiany=MOC)
def oprawka():
    D, sk = 40.0, 2.5
    w = skret(P(.55, 0, D / 2 - .25, 96), 14, 360 * 14 / sk, co=.25)
    m = fazowany(fala(D / 2 + 7, .8, 30), 0, 11, 1) - w.translate((0, 0, -1)) - walec(D / 2 + .9, -1, .8, r2=D / 2, n=96)
    return wiele("pierscien|ring", m, 2), m + m.translate((64, 0, 0))


@dom(448, "Na listewkę 25 mm (`W`) i sznurek 1,2 mm. Zaciskasz na końcu pękniętej listewki. Osiem sztuk.", "For a 25 mm slat (`W`) and a 1.2 mm cord. Clip it over the broken end. You get eight.", kam=(-60, 38), tyl=False)
def zaluzja():
    W = 25.0
    g = unary_union([box(-W / 2 - 2, 0, W / 2 + 2, 1.4), box(-W / 2 - 2, 0, -W / 2, 3.6), box(W / 2, 0, W / 2 + 2, 3.6), box(-W / 2 - 2, 2.4, -W / 2 + 5, 3.6), box(W / 2 - 5, 2.4, W / 2 + 2, 3.6)])
    m = prism(gladko(g, .15), 0, 14)
    m -= klocek(-1, 1, -1, 2, 3, 11)
    return wiele("klips|clip", m, 8), rowno([m.transform(XZ)] * 8, 36, 4, 22)


@dom(449, "Na pudełko z rantem: szerokość 50 mm, wysokość 38 mm (`W`, `H`). Oś to spinacz albo pręt 2 mm. Zmierz stary zatrzask. Dwie sztuki.", "For a box with a rim: 50 mm wide, 38 mm high (`W`, `H`). A paper clip or a 2 mm rod is the axle. Measure the old latch. You get two.", kam=(-50, 32), tyl=False, zmiany=ZM)
def zatrzask_pud():
    W, H = 50.0, 38.0
    g = unary_union([P(0, 0, 3.4), LineString([(1.6, 0), (3.4, 8), (3.4, H)]).buffer(1.4), LineString([(3.4, H), (-2.2, H), (-2.2, H - 3.4)]).buffer(1.3), LineString([(3.4, H), (8, H + 6)]).buffer(1.2)]).difference(P(0, 0, 1.15))
    m = prism(gladko(g, .2), 0, W) - prism(P(0, 0, 4.4), W / 2 - 9, W / 2 + 9)
    return wiele("zatrzask|latch", m, 2), stoi(m) + stoi(m, 70)


@dom(450, "Dwie płytki 60 x 40 mm i sześć nitów. Kładziesz je z obu stron pęknięcia, wiercisz 5 mm i wbijasz nity.", "Two 60 x 40 mm plates and six rivets. Put them on both sides of the crack, drill 5 mm and push the rivets in.", kam=(-65, 40), tyl=False, zmiany=ZM)
def latka():
    X = [(x, y) for x in (-20, 0, 20) for y in (-12, 12)]
    p = profil(R(60, 40, 7).difference(unary_union([P(x, y, 2.6) for x, y in X])), 2.4, .5)
    n = obrot([(0, 0), (4.6, 0), (4.8, .8), (4, 2), (2.45, 2), (2.45, 9), (2.9, 9.6), (2.9, 10.4), (2.0, 12), (0, 12)], 48) - klocek(-.7, .7, -9, 9, 5, 20)
    return wiele("plytka|plate", p, 2) + wiele("nit|rivet", n, 6), p + p.translate((0, 0, 6)) + suma(n.translate((x, y, -2)) for x, y in X)


# ---------- warsztat ----------
@dom(452, "Trzydzieści bitów z trzonkiem 1/4 cala. Kręci się na trzpieniu na wcisk.", "Thirty bits with a 1/4 inch shank. It turns on a snap-in post.", kam=(-60, 32), tyl=False, zmiany={**TYL, "wall_loops": "3", "sparse_infill_density": "8%"})
def bity():
    m = Manifold.batch_hull([walec(46, 0, 1, n=96), walec(47, 2, 14, n=96), walec(28, 40, 41, n=96)])
    hx = szesciokat(3.32)
    R_ = [(40, 14, 14), (30, 10, 26), (18, 6, 40)]
    for r, n, z in R_:
        for i in range(n):
            q = 2 * np.pi * i / n
            zz = {40: 21.0, 30: 38.0, 18: 41.0}[r]
            m -= prism(przes(hx, r * np.cos(q), r * np.sin(q), np.degrees(q)), zz - 13, 60)
    m -= walec(5.3, -1, 12) + walec(6.2, 5, 9) + walec(6.2, 8.9, 10, r2=5.3)
    b = obrot([(0, 0), (40, 0), (42, 2), (42, 5), (14, 5), (14, 6), (0, 6)], 128) + walec(4.9, 5.9, 15.0) + walec(4.9, 12, 13, r2=5.8) + walec(5.8, 13, 14, r2=5.0) - klocek(-1, 1, -9, 9, 8, 30)
    return [("bebenek|drum", m), ("podstawa|base", b)], b + m.translate((0, 0, 6.3))


@dom(454, "Osiem par szczypiec do 24 mm grubości w przegubie.", "Eight pairs of pliers up to 24 mm thick at the joint.", kam=(-60, 24))
def szczypce():
    xs = [-112 + 28 * i for i in range(9)]
    return [("stojak|rack", przegrody(232, 84, xs, 56, 2.2, 2.6))]


@dom(456, "Sześć kubeczków 52 x 48 mm w ramce. Wyjmujesz jeden i zabierasz do roboty.", "Six 52 x 48 mm cups in a frame. Take one out and carry it to the job.", kam=(-60, 40), tyl=False)
def sorter():
    c = pudlo(R(51.4, 47.4, 4), 34, 1.0, 1.0)
    m = pudlo(R(3 * 52 + 4, 2 * 48 + 4, 5), 16, 1.4, 1.2)
    return [("ramka|frame", m)] + wiele("kubek|cup", c, 6), m + suma(c.translate(((i % 3 - 1) * 52, (i // 3 - .5) * 48, 1.3)) for i in range(6))


@dom(457, "Śruby M3 do M12 wkładasz w szczelinę, nakrętki przykładasz do sześciokątów. Na brzegu linijka 10 cm.", "Slide M3 to M12 bolts into the slots and hold nuts against the hexagons. A 10 cm ruler runs along the edge.", kam=(-78, 48), tyl=False)
def miarka_srub():
    M = [(3, 5.5), (4, 7), (5, 8), (6, 10), (8, 13), (10, 17), (12, 19)]
    g = R(210, 74, 6)
    x, out, op = -96.0, g, []
    for d, s in M:
        w = max(d, s) + 7
        cx = x + w / 2
        out = out.difference(box(cx - d / 2 - .15, 20, cx + d / 2 + .15, 60)).difference(affinity.translate(affinity.rotate(szesciokat(s / 2 / np.cos(np.pi / 6) * 1.0 + .1), 0, origin=(0, 0)), cx, -4))
        op.append(affinity.translate(zmiesc(f"M{d}", 5.6, w - 1), cx, 12.4))
        x += w + 5.4
    m = fazowany(out, 0, 3, .4)
    li = [box(-100 + i - .2, -37, -100 + i + .2, -37 + (7 if i % 10 == 0 else 5 if i % 5 == 0 else 3.4)) for i in range(0, 101)]
    li += [affinity.translate(zmiesc(str(i), 4.6, 9), -100 + 10 * i + (3 if i == 0 else 0), -26.4) for i in range(0, 11, 1)]
    return [("miarka|gauge", m - prism(unary_union(op + li), 2.4, 9))]


@dom(458, "Ramię przeskakuje co 5 stopni. Zapadki to wypustki pod ramieniem. Oś na śrubę M4 x 16.", "The arm clicks every 5 degrees over small bumps. An M4 x 16 bolt is the axle.", kam=(-75, 46), tyl=False, zmiany=ZM)
def kat():
    g = P(0, 0, 60, 128).intersection(box(-80, 0, 80, 80)).union(box(-80, -14, 80, 0.1)).difference(P(0, 0, 32, 96).intersection(box(-80, 10, 80, 80)))
    m = fazowany(gladko(g, 1), 0, 4, .5) - walec(2.15, -1, 9, n=24)
    kr = [LineString([(rr * np.cos(np.radians(a)), rr * np.sin(np.radians(a))) for rr in (59, 54 if a % 10 else 51)]).buffer(.3) for a in range(5, 180, 5)]
    kr += [przes(zmiesc(str(min(a, 180 - a)), 5, 9), 45.6 * np.cos(np.radians(a)), 45.6 * np.sin(np.radians(a)), a - 90) for a in range(30, 151, 30)]
    m -= prism(unary_union(kr), 3.4, 9) + suma(Manifold.sphere(1.3, 12).translate((37 * np.cos(np.radians(a)), 37 * np.sin(np.radians(a)), 4.4)) for a in range(5, 180, 5))
    r = fazowany(gladko(box(-12, -12, 12, 12).buffer(-3).buffer(3).union(Polygon([(-7, 0), (7, 0), (2, 110), (0, 114), (-2, 110)])), 1), 0, 4, .5) - walec(2.15, -1, 9, n=24) - prism(szesciokat(3.62 * 1.0), 1.4, 9)
    r2 = r.rotate((180, 0, 0)).translate((0, 0, 4)) + (Manifold.sphere(1.2, 16).translate((0, -37, 4.2)) ^ klocek(-9, 9, -99, 99, 2, 9))
    return [("kat|base", m), ("ramie|arm", r2)], m + r2.rotate((180, 0, 0)).translate((0, 0, 8.4)).rotate((0, 0, -30))


@dom(459, "Ramiona 15 i 10 cm z podziałką. Próg opiera się o krawędź deski, więc kreska jest prosta. Zanim zaufasz, sprawdź go z drugim kątownikiem.", "15 and 10 cm arms with a scale. The lip rests against the edge of the board, so the line is square. Check it against another square first.", kam=(-75, 44), tyl=False, zmiany=MOC)
def katownik():
    g = unary_union([box(0, 0, 150, 26), box(0, 0, 26, 100), Polygon([(26, 26), (48, 26), (26, 48)])])
    m = prism(g, 0, 3.2) + fazowany(box(-14, -0, 0.1, 100), 0, 12, .5)
    li = [box(i - .2, 26 - (6 if i % 10 == 0 else 3.4), i + .2, 26.1) for i in range(30, 150, 2)] + [affinity.translate(zmiesc(str(i), 5, 9), 10 * i, 15) for i in range(4, 15)]
    return [("katownik|square", m - prism(unary_union(li), 2.6, 9))]


@dom(460, "Wkładasz pręt albo deseczkę w róg, rysujesz linię, obracasz i rysujesz drugą. Przecięcie to środek. Do 9 cm średnicy.", "Push a rod or a board into the corner, draw a line, turn it and draw another. They cross at the centre. Up to 9 cm wide.", kam=(-75, 42), tyl=False, zmiany=ZM)
def srodek():
    m = prism(Polygon([(0, 0), (92, 0), (92, 8), (72, 72), (8, 92), (0, 92)]).difference(unary_union([Polygon([(10 + .1, 10 - .1), (66, 66), (66.8, 65.2), (10.9, 9.3)]).buffer(.5)])), 0, 2.4) + prism(box(0, 0, 92, 9).union(box(0, 0, 9, 92)), 0, 15)
    return [("znacznik|finder", m)]


@dom(461, "Dwa haki na poziomicę do 26 mm grubości i 62 mm wysokości (`G`, `H`)." + WK[0], "Two hooks for a level up to 26 mm thick and 62 mm high (`G`, `H`)." + WK[1], kam=(-50, 24), zmiany=ZM)
def poziomica():
    G, H = 26.0, 62.0
    m = jot(G + 1, 36, H + 24, 26)
    return wiele("hak|hook", m, 2), jot_stoi(m) + jot_stoi(m, 150)


@dom(462, "Dziesięć kluczy: 1,5 do 12 mm, numer przy każdym otworze.", "Ten keys from 1.5 to 12 mm with a number by each hole.", kam=(-62, 34), tyl=False, zmiany={**TYL, "sparse_infill_density": "8%"})
def imbusy():
    S_ = [1.5, 2, 2.5, 3, 4, 5, 6, 8, 10, 12]
    m = Manifold.batch_hull([fazowany(R(212, 56, 8), 0, 14, 1), klocek(-104, 104, 4, 26, 26, 28)])
    x, nr = -98.0, []
    for s in S_:
        w = max(s * 1.3 + 7, 14)
        cx = x + w / 2
        m -= prism(affinity.translate(szesciokat(s / 2 / np.cos(np.pi / 6) + .22), cx, 15), 5, 60)
        nr.append(affinity.translate(zmiesc(str(s).replace(".5", ",5"), 6.4, w - 2), cx, 0))
        x += w + 4.2
    kat_ = np.degrees(np.arctan2(13, 31))
    return [("stojak|holder", m - prism(unary_union(nr), -1, 5).rotate((kat_, 0, 0)).translate((0, -12, 20.4)))]


@dom(463, "Na taśmę 19 mm szerokości z otworem 32 mm. Odrywasz o ząbki. Stoi albo wisi na wkręcie.", "For 19 mm tape on a 32 mm core. Tear it on the teeth. Stands or hangs on a screw.", kam=(70, 24), zmiany=ZM)
def izolacyjna():
    g = gladko(unary_union([P(0, 40, 42), box(-42, 0, 74, 12), Polygon([(30, 0), (76, 0), (76, 26), (30, 40)])]), 4).intersection(box(-80, 0, 80, 90))
    m = fazowany(g, 0, 3, .6) + prism(g.intersection(box(-80, 0, 80, 10)).union(g.intersection(box(62, 0, 80, 24))), 0, 25)
    m += walec(15.4, 2, 24, 0, 46, n=96) + walec(16.2, 22.4, 24, 0, 46, r2=15.6, n=96) - walec(11, 5, 40, 0, 46, n=64) - prism(unary_union([box(-1, 20, 1, 72), box(-26, 45, 26, 47)]), 8, 40)
    m += suma(Manifold.batch_hull([klocek(73, 76, 20, 24, z, z + 2.9), klocek(77, 77.4, 26.4, 26.8, z + 1.2, z + 1.6)]) for z in np.arange(1.5, 22, 2.9))
    return [("podajnik|dispenser", m - walec(2.4, -1, 9, 0, 84 - 10, n=24))], (m - walec(2.4, -1, 9, 0, 74, n=24)).transform(XZ)


@dom(464, "Pistolet stoi dyszą nad miseczką wyłożoną folią aluminiową, obok jest miejsce na wkłady 11 mm. PETG. Dysza nie może dotykać wydruku.", "The gun stands with its nozzle above a cup lined with foil, next to holes for 11 mm sticks. PETG. The nozzle must not touch the print.", kam=(-58, 30), tyl=False, zmiany={**TYL, "wall_loops": "3", "sparse_infill_density": "8%"})
def klej():
    g = R(180, 96, 14)
    m = fazowany(g, 0, 26, 1.2) - walec(26, 4, 40, -54, 0, n=96) - klocek(-20, 80, -34, 0, 5, 40)
    m -= suma(walec(6, 5, 40, -12 + 15 * i, 28, n=32) for i in range(7))
    return [("stojak|stand", m)]


@dom(465, "Dwa zaciski o rozwarciu 60 mm. Śruba i nakrętka są wydrukowane. Do klejenia drobnych rzeczy, nie do stolarki.", "Two clamps that open to 60 mm. The screw and nut are printed. For gluing small things, not for carpentry.", kam=(-60, 34), tyl=False, zmiany={**TYL, "wall_loops": "6", "sparse_infill_density": "30%"})
def zaciski():
    g = gladko(unary_union([box(-14, 0, 0, 96), box(-14, 82, 50, 96), box(-14, 0, 50, 16)]), 3).difference(gladko(box(-9, 24, -5, 76), 1.9))
    m = fazowany(g, 0, 18, 1.6)
    f = P(.8, 0, 6.4, 48)
    m -= skret(f.buffer(.4), 24, 360 * 24 / 4, co=.3).rotate((-90, 0, 0)).translate((40, -2, 9))
    s_ = fazowany(fala(12, 1.0, 8), 0, 14, 1.4) + skret(f, 74, 360 * 74 / 4, co=.3).translate((0, 0, 13.9)) + walec(5, 87.8, 92, r2=3.6)
    p = obrot([(0, 0), (11, 0), (11, 3), (8, 6), (5.4, 6), (5.4, 3), (0, 3)], 48)
    return wiele("rama|frame", m, 2) + wiele("sruba|screw", s_, 2) + wiele("stopka|pad", p, 2), m.transform(LEZY) + s_.translate((9, 40, -30)) + p.rotate((180, 0, 0)).translate((9, 40, 66))


@dom(466, "Cztery rogi 90 stopni. Owijasz sznurkiem dookoła i skręcasz patykiem, aż ramka się zaciśnie.", "Four 90 degree corners. Wrap a cord around them and twist it with a stick until the frame is tight.", kam=(-60, 36), tyl=False, zmiany=ZM)
def rogi():
    g = Polygon([(0, 0), (52, 0), (52, 12), (12, 12), (12, 52), (0, 52)]).union(P(6, 6, 9)).difference(P(14.5, 14.5, 3.4))
    d = Polygon([(8, 8), (52, 8), (52, 26), (26, 52), (8, 52)])
    m = prism(gladko(d, 1), 0, 3) + prism(gladko(g, .8), 0, 22)
    r2 = LineString([(80, -2.4), (2, -2.4), (-2.4, 2), (-2.4, 80)]).buffer(4.2)
    m -= prism(r2, 10, 14) + suma(prism(r2.buffer(-.4 * i).intersection(LineString([(80, -2.4), (2, -2.4), (-2.4, 2), (-2.4, 80)]).buffer(4.2)), 14 + .4 * i - .4, 14 + .4 * i) for i in range(1, 11))
    return wiele("rog|corner", m, 4), suma(m.rotate((0, 0, 90 * i)).translate(((0, 160, 160, 0)[i], (0, 0, 120, 120)[i], 0)) for i in range(4))


@dom(467, "Na pasek 7 x 23 cm. Końce papieru wkładasz w szczelinę i dociskasz klinem.", "For a 7 x 23 cm strip. Tuck the ends of the paper into the slot and jam them with the wedge.", kam=(-56, 28), zmiany={**TYL, "wall_loops": "3", "sparse_infill_density": "10%"})
def scierny():
    g = gladko(Polygon([(-52, 0), (52, 0), (52, 14), (34, 32), (14, 36), (-14, 36), (-34, 32), (-52, 14)]), 4).difference(Polygon([(-6, 12), (6, 12), (3.4, 60), (-3.4, 60)]))
    m = fazowany(g, 0, 70, 2)
    k = prism(gladko(Polygon([(-5.0, 12.6), (5.0, 12.6), (2.8, 33), (-2.8, 33)]), .5), 0, 80)
    return [("klocek|block", m), ("klin|wedge", k)], m.transform(XZ) + k.transform(XZ).translate((0, 4, 0))


@dom(468, "Sześć profili po 12 cm: łuki 4, 8 i 16 mm, wklęsły, klin 45 i klin 30 stopni. Owijasz papierem ściernym.", "Six 12 cm profiles: 4, 8 and 16 mm curves, a hollow, and 45 and 30 degree wedges. Wrap them in sandpaper.", kam=(-60, 34), tyl=False)
def profile():
    P_ = [box(-9, 0, 9, 16).union(P(0, 16, 4).intersection(box(-9, 0, 9, 99))), box(-9, 0, 9, 14).union(P(0, 14, 9).intersection(box(-9, 0, 9, 99))), box(-16, 0, 16, 8).union(P(0, 8, 16).intersection(box(-16, 0, 16, 99))), box(-12, 0, 12, 22).difference(P(0, 26, 9)), Polygon([(-11, 0), (11, 0), (11, 11), (0, 22), (-11, 11)]), Polygon([(-9, 0), (9, 0), (9, 8), (0, 24), (-9, 8)])]
    out = [(f"profil_{i + 1}|profile_{i + 1}", bok(gladko(g, .4), -60, 60)) for i, g in enumerate(P_)]
    return out, suma(m.translate((0, 42 * i, 0)) for i, (_, m) in enumerate(out))


@dom(469, "Moduł 20 x 12 cm: dwie komory na baterie 62 x 78 mm i cztery na wiertła i bity. Do gotowej walizki. Zmierz jej wnętrze.", "A 20 x 12 cm module: two 62 x 78 mm bays for batteries and four for drills and bits. It goes into the case you already have. Measure the inside.", kam=(-60, 38), tyl=False)
def wiertarka():
    m = pudlo(R(200, 120, 6), 46, 1.4, 1.4)
    f = lambda a, b, c, d: klocek(a, b, c, d, .6, 44.5)
    m += f(-99.5, 99.5, -20.6, -19.4) + f(-33.9, -32.7, -19.8, 59.5) + f(32.7, 33.9, -19.8, 59.5) + f(-.6, .6, -59.5, -20) + f(33, 99.5, 19.4, 20.6)
    return [("wklad|insert", m)]


@dom(470, "Szpula cyny do 60 mm, pęseta, plecionka, trzy końcówki i miska na druciak. Gorącej kolby nie odkładaj na wydruk.", "A solder reel up to 60 mm, tweezers, braid, three tips and a cup for brass wool. Never rest the hot iron on a print.", kam=(-60, 32), tyl=False, zmiany={**TYL, "wall_loops": "3", "sparse_infill_density": "8%"})
def lutownica():
    m = fazowany(R(190, 90, 10), 0, 24, 1.2) - walec(27, 4, 40, -62, 8, n=96) - klocek(20, 88, 14, 30, 5, 40) - klocek(20, 88, -8, 8, 5, 40) - suma(walec(4.2, 5, 40, 28 + 18 * i, -28, n=32) for i in range(4))
    m += suma(bok(gladko(Polygon([(-38, 20), (30, 20), (6, 62), (-14, 62)]), 4).difference(P(-4, 50, 4.2).union(box(-7.4, 50, -.6, 80))), x, x + 4) for x in (-30, 10))
    p = drazek(52, 3.8)
    return [("podstawa|base", m), ("os|axle", p)], m + p.translate((-8, -4, 46.4))


@dom(471, "Dwa ramiona po trzy przeguby kulowe. Na końce wciskasz krokodylki 6 mm. Śrubka M3 nie jest potrzebna, przeguby trzymają tarciem.", "Two arms with three ball joints each. Press 6 mm crocodile clips onto the ends. The joints hold by friction, no screws needed.", kam=(-60, 24), tyl=False, zmiany=ZM)
def reka():
    r = 7.0
    kul = lambda z: Manifold.sphere(r, 40).translate((0, 0, z))
    gn = lambda: (walec(r + 2.4, 0, 12.4, n=48) - Manifold.sphere(r + .12, 40).translate((0, 0, 7.8)) - walec(r - 1.0, 11, 13, r2=r + .4, n=48)) - suma(klocek(-.7, .7, -20, 20, 4.6, 20).rotate((0, 0, 60 * i)) for i in range(3))
    # segment: gniazdo na dole (otwarte w dol), kula na gorze; drukuje sie gniazdem do gory, kula splaszczona na stole
    s_ = (kul(5.6) ^ klocek(-20, 20, -20, 20, 0, 40)) + walec(4.2, 9, 24, n=48) + walec(4.2, 20, 24, r2=r + 2.4, n=48) + gn().translate((0, 0, 24))
    k = (kul(5.6) ^ klocek(-20, 20, -20, 20, 0, 40)) + walec(4.2, 9, 20, n=48) + walec(2.9, 19.9, 30, r2=2.6, n=32)
    b = fazowany(R(120, 60, 12), 0, 9, 1.4) + suma(walec(6, 8.9, 16, x, 0, r2=4.2, n=48) + kul(20.4).translate((x, 0, 0)) for x in (-44, 44))
    wid = b + suma(s_.rotate((180, 0, 0)).translate((x, 0, 49.0)) for x in (-44, 44)) + suma(s_.rotate((180, 0, 0)).translate((x, 0, 80.0)) for x in (-44, 44))
    return [("podstawa|base", b)] + wiele("segment|segment", s_, 4) + wiele("koncowka|tip", k, 2), wid


@dom(472, "Dwanaście słoiczków do 34 mm na dwóch poziomach i osiem otworów na pędzle.", "Twelve jars up to 34 mm on two levels and eight brush holes.", kam=(-60, 28), zmiany={**TYL, "wall_loops": "3", "sparse_infill_density": "8%"})
def farbki():
    g = gladko(Polygon([(-52, 0), (52, 0), (52, 52), (32, 52), (32, 34), (-8, 34), (-8, 16), (-52, 16)]), 1.5)
    m = bok(g, -112, 112)
    m -= suma(walec(17.4, 5, 60, -93 + 37.2 * i, y, n=64) if y < 0 else walec(17.4, 23, 60, -93 + 37.2 * i, y, n=64) for i in range(6) for y in (-29, 11.4))
    m -= suma(walec(3 + .5 * (i % 4), 18, 60, -98 + 28 * i, 42, n=32) for i in range(8))
    return [("stojak|rack", m)]


@dom(473, "Sześć ponumerowanych pól. Śrubki z każdego kroku lądują osobno i na końcu nic nie zostaje.", "Six numbered fields. The screws from each step go into their own field, so nothing is left at the end.", kam=(-65, 44), tyl=False)
def naprawa():
    m = fazowany(R(216, 146, 10), 0, 15, 1.2)
    for i in range(6):
        x, y = (i % 3 - 1) * 70, (.5 - i // 3) * 68
        m -= fazowany(affinity.translate(R(66, 64, 9), x, y), 1.6, 40, 2.4)
        m += prism(affinity.translate(zmiesc(str(i + 1), 13, 14), x - 22, y + 20), 1.5, 2.6)
    return [("tacka|tray", m)]


@dom(474, "Na szczęki 100 mm (`L`), z dwoma magnesami 10 x 3 mm w każdej. Jedna nakładka jest gładka, druga ma rowki na pręty.", "For 100 mm jaws (`L`), with two 10 x 3 mm magnets in each. One is plain, the other has grooves for rods.", kam=(-50, 30), tyl=False, zmiany={**TYL, "wall_loops": "5", "sparse_infill_density": "35%"})
def imadlo():
    L = 100.0
    g = unary_union([box(0, 0, 8, 42), box(-14, 36, 8, 42)])
    a = profil(gladko(g, .5), L, .8)
    ma = suma(walec(5.1, -1, 3.2, n=8).rotate((0, 90, 0)).translate((0, 18, z)) for z in (25, 75))
    b = a - prism(Polygon([(8.1, 10), (4.4, 14), (8.1, 18)]).union(Polygon([(8.1, 24), (6.0, 27), (8.1, 30)])), -1, L + 1)
    b -= walec(3.4, -9, 60, n=4).rotate((-90, 0, 0)).translate((9.2, 0, L / 2)) ^ klocek(0, 20, -9, 60, 0, L)
    return [("gladka|plain", a - ma), ("z_rowkami|grooved", b - ma)], (a - ma).transform(LEZY) + (b - ma).transform(LEZY).translate((130, 0, 0))


@dom(475, "Szeroki hak z rowkiem na mostek okularów." + WK[0], "A wide hook with a groove for the bridge." + WK[1], kam=(-55, 24), zmiany=ZM)
def okulary_ochr():
    m = plyta(50, 66) + bok(gladko(Polygon([(-18, 4), (10, 4), (4, 44), (12, 54), (4, 58), (-8, 46)]), 2), -17, 17)
    return [("hak|hook", m)], m.rotate((90, 0, 0))


# ---------- montaz ----------
@dom(476, "Rozstawy 96, 128 i 160 mm oraz otwory pod gałki. Progi opierają się o dwie krawędzie drzwiczek, więc każdy otwór wychodzi w tym samym miejscu.", "Spacings of 96, 128 and 160 mm plus knob holes. The lips rest against two edges of the door, so every hole ends up in the same place.", kam=(-75, 44), tyl=False)
def uchwyty_szablon():
    g = box(0, 0, 70, 222)
    m = fazowany(gladko(g, 2), 0, 3.4, .4) + klocek(-6, .1, 0, 222, 0, 14) + klocek(-6, 70, 216, 222, 0, 14)
    Y0 = 186
    X = (28, 38, 50)
    for x in X:
        for d in (0, 96, 128, 160):
            m -= walec(1.7, -1, 9, x, Y0 - d, n=20) + walec(1.7, 2.4, 3.5, x, Y0 - d, r2=2.8, n=20)
    m -= prism(unary_union([affinity.translate(zmiesc(str(d) if d else "0", 6, 12), 62, Y0 - d) for d in (0, 96, 128, 160)] + [affinity.translate(zmiesc(str(x), 5.4, 9), x, 202) for x in X]), 2.7, 9)
    return [("szablon|template", m)]


@dom(477, "Tulejki na wiertła 3, 4, 5, 6, 8 i 10 mm, wysokość 30 mm. V na dole pomaga trafić w środek pręta. Plastik się zużywa, więc wierć powoli.", "Guides for 3, 4, 5, 6, 8 and 10 mm bits, 30 mm high. The V underneath helps to centre on a rod. Plastic wears, so drill slowly.", kam=(-60, 32), tyl=False, zmiany={**TYL, "wall_loops": "6", "sparse_infill_density": "40%"})
def prosto():
    D = [3, 4, 5, 6, 8, 10]
    m = fazowany(R(150, 34, 6), 0, 30, 1)
    X = [-62, -42, -21, 1, 26, 55]
    m -= suma(walec(d / 2 + .12, -1, 40, x, 0, n=48) + walec(d / 2 + .12, 28.6, 30.1, x, 0, r2=d / 2 + 1.4, n=48) for x, d in zip(X, D))
    m -= bok(Polygon([(-9, -.1), (9, -.1), (0, 9)]), -99, 99)
    m -= suma(prism(affinity.translate(zmiesc(str(d), 6, 12), x, -12.4), 29.3, 40) for x, d in zip(X, D))
    return [("prowadnica|guide", m)]


@dom(478, "Na płytę 18 mm (`T`) i kołki 8 mm. Trzy otwory co 32 mm, dokładnie w połowie grubości. Dwie deski wiercisz tym samym końcem.", "For an 18 mm board (`T`) and 8 mm dowels. Three holes 32 mm apart in the middle of the thickness. Drill both boards from the same end.", kam=(-55, 32), tyl=False, zmiany={**TYL, "wall_loops": "6", "sparse_infill_density": "40%"})
def kolki_prow():
    T = 18.0
    m = fazowany(R(104, T + 12, 4), 0, 26, .8) + klocek(-52, 52, T / 2 + .1, T / 2 + 6, 20, 48) + klocek(-52, 52, -T / 2 - 6, -T / 2 - .1, 20, 34) + klocek(-52, -47, -T / 2, T / 2 + 2, 20, 44)
    m -= suma(walec(4.12, -1, 60, x, 0, n=48) for x in (-32, 0, 32))
    return [("prowadnica|jig", m)], m.rotate((180, 0, 0)).translate((0, 0, 48))


@dom(479, "Na wiertła 3, 4, 5, 6, 8 i 10 mm. Zaciska się wkrętem M3 x 8. Sprawdź głębokość przed wierceniem.", "For 3, 4, 5, 6, 8 and 10 mm bits. An M3 x 8 screw clamps it. Check the depth before drilling.", kam=(-60, 36), tyl=False, zmiany=MOC)
def glebokosc():
    out = []
    for d in (3, 4, 5, 6, 8, 10):
        r = d / 2 + .15
        m = fazowany(P(0, 0, d / 2 + 6, 64), 0, 12, 1) - walec(r, -1, 20, n=48) - walec(1.4, 0, 30, n=8).rotate((0, 90, 0)).translate((0, 0, 6)) - prism(affinity.translate(zmiesc(str(d), 4.6, 5.6), -d / 2 - 3.1, 0), 11.4, 20)
        out.append((f"ogranicznik_{d}|stop_{d}", m))
    return out, rowno([m for _, m in out], 28, 3)


@dom(482, "Cztery haczyki na gwóźdź 1,5-2 mm pod kątem. Obrazek do 3 kg na tynk, na wydruku jeszcze niesprawdzone.", "Four hooks for a 1.5 to 2 mm nail driven at an angle. Pictures up to 3 kg on plaster, not yet tested on a real print.", kam=(-50, 26), tyl=False, zmiany={**TYL, "wall_loops": "6", "sparse_infill_density": "40%"})
def gwozdz_hak():
    g = unary_union([box(0, 0, 3.6, 40), Polygon([(0, 26), (12, 32), (12, 40), (0, 42)]), Polygon([(0, 0), (3, -4), (12, -2), (14, 8), (10.4, 9), (9, 2), (3.6, 3)])])
    m = profil(gladko(g, .8), 14, 1)
    m -= walec(1.15, -30, 30, n=8).rotate((0, 90, 0)).rotate((0, 0, -32)).translate((6, 34.4, 7))
    return wiele("haczyk|hook", m, 4), rowno([m.transform(np.array([[0, 0, 1, 0], [-1, 0, 0, 0], [0, 1, 0, 0]], float))] * 4, 30, 4)


@dom(483, "Na dwa wkręty 3 mm. Ramka wisi na jednym gwoździu i przesuwasz ją po ząbkach co 3 mm. Cztery sztuki.", "For two 3 mm screws. The frame hangs on one nail and you shift it along the 3 mm teeth. You get four.", kam=(-70, 42), tyl=False, zmiany=MOC)
def pila():
    g = R(74, 18, 5).difference(box(-24, -4, 24, 1.5)).difference(unary_union([Polygon([(-24 + 3 * i, 1.4), (-22.5 + 3 * i, 4), (-21 + 3 * i, 1.4)]) for i in range(16)]))
    m = profil(g, 3.4, .5) - suma(walec(1.7, -1, 9, x, 0, n=20) + walec(1.7, 1.7, 3.45, x, 0, r2=3.4, n=24) for x in (-30.4, 30.4))
    return wiele("wieszak|hanger", m, 4), rowno([m] * 4, 84, 2, 28)


@dom(484, "Osiem dystansów 2 cm. Klin z gniazdem na wkręt 4 mm, ramka wsuwa się na łeb. Sam dystans naklejasz na dolne rogi.", "Eight 2 cm spacers. The ones with a screw hole hold a 4 mm screw head for the frame; the plain ones go on the lower corners.", kam=(-60, 32), tyl=False, zmiany=ZM)
def dystans():
    a = obrot([(2.2, 0), (13, 0), (14, 1), (12, 19), (11, 20), (4.8, 20), (4.8, 10), (2.2, 10)], 64)
    b = obrot([(0, 0), (13, 0), (14, 1), (12, 19), (11, 20), (0, 20)], 64)
    return wiele("na_wkret|screw", a, 4) + wiele("gladki|plain", b, 4), rowno([a] * 4 + [b] * 4, 36, 4)


@dom(485, "Po dwadzieścia cztery sztuki 2 i 3 mm. Wyjmujesz je przed fugowaniem.", "Twenty-four each of 2 and 3 mm. Take them out before grouting.", kam=(-75, 50), tyl=False)
def krzyzyki():
    out = []
    for t in (2, 3):
        m = prism(box(-9, -t / 2, 9, t / 2).union(box(-t / 2, -9, t / 2, 9)), 0, 5)
        out += [(f"krzyzyk_{t}_{i + 1}|spacer_{t}_{i + 1}", m) for i in range(24)]
    return out, rowno([m for _, m in out], 24, 12)


@dom(486, "Szesnaście klinów z ząbkami, od 0 do 6 mm. Dwa zsunięte naprzeciw siebie podnoszą równolegle.", "Sixteen toothed wedges from 0 to 6 mm. Two of them pushed against each other lift in parallel.", kam=(-60, 34), tyl=False)
def kliny():
    g = Polygon([(0, 0), (46, 0), (46, 6.4), (0, .8)])
    m = prism(g, 0, 9)
    return wiele("klin|wedge", m, 16), rowno([m.transform(XZ)] * 16, 54, 4, 16)


@dom(487, "Rozstaw 71 mm (`R_`), puszki 60 mm. Zaznaczasz środki i obrys, a rowek trzyma poziom. Prąd wyłącz na bezpieczniku, a podłączenie zostaw elektrykowi.", "71 mm between centres (`R_`), 60 mm boxes. Mark the centres and the outline; the groove keeps a level. Switch the power off and leave the wiring to an electrician.", kam=(-78, 46), tyl=False)
def gniazdka():
    R_ = 71.0
    g = gladko(unary_union([P(s * R_, 0, 41) for s in (-1, 0, 1)] + [box(-R_, -34, R_, 34)]), 4)
    g = g.difference(unary_union([P(s * R_, 0, 31, 96) for s in (-1, 0, 1)])).union(unary_union([box(s * R_ - 32, -3, s * R_ + 32, 3) for s in (-1, 0, 1)] + [box(s * R_ - 3, -32, s * R_ + 3, 32) for s in (-1, 0, 1)]))
    g = g.intersection(box(-120, -60, 120, 60)).difference(unary_union([P(s * R_, 0, 1.6) for s in (-1, 0, 1)]))
    return [("szablon|template", prism(gladko(g, .3).intersection(box(-119, -60, 119, 60)), 0, 2.6))]


@dom(488, "Hak wchodzi pod płytę do 26 mm (`T`), a rączka jest na wysokości dłoni po dowiązaniu taśmy. Do około 15 kg z taśmą przez otwór, na wydruku jeszcze niesprawdzone.", "The hook goes under a board up to 26 mm thick (`T`) and a strap through the slot reaches your hand. Up to about 15 kg, not yet tested on a real print.", kam=(-50, 26), zmiany={**TYL, "wall_loops": "8", "sparse_infill_density": "30%"})
def plyty():
    T = 26.0
    g = unary_union([box(-9, 0, 0, 92), box(-9, -9, T + 9, 0), box(T + 1, -9, T + 9, 26), Polygon([(-1, -1), (12, -1), (-1, 14)]), Polygon([(T + 2, -1), (T - 8, -1), (T + 2, 10)])])
    m = profil(gladko(g, 1.6), 62, 2)
    m -= klocek(-20, 20, 71, 80, 10, 52)
    return [("hak|hook", m)], stoi(m)


@dom(490, "Na puszkę 1 l o średnicy do 110 mm z rantem. Pędzel leży na dwóch łukach nad farbą, magnes nie jest potrzebny.", "For a 1 litre can up to 110 mm wide with a rim. The brush rests on two arches above the paint.", kam=(-55, 30), tyl=False)
def puszka():
    g = gladko(unary_union([box(-62, 0, 62, 10), box(-62, -16, -55.2, 4), box(55.2, -16, 62, 4), box(-50.6, -12, -46, 4), box(46, -12, 50.6, 4), P(-14, 10, 12), P(20, 10, 12)]), .8).difference(unary_union([P(3, 24, 14.6)]))
    m = profil(g.intersection(box(-99, -99, 99, 22)), 12, .8)
    return wiele("listwa|rest", m, 2), m.transform(XZ) + m.transform(XZ).translate((0, 50, 0))


@dom(491, "Na puszkę z otworem 90 mm (`D`). Wciskasz w rowek rantu, lejesz, a resztka spływa z powrotem.", "For a can with a 90 mm opening (`D`). Press it into the groove of the rim and pour; the rest runs back.", kam=(-60, 34), tyl=False)
def farba():
    D = 90.0
    m = obrot([(D / 2 - 4, 0), (D / 2 + 1.0, 0), (D / 2 + 1.6, 2), (D / 2 + .6, 6), (D / 2 + 2, 8), (D / 2 + 9, 26), (D / 2 + 7.4, 26.6), (D / 2 - .8, 9), (D / 2 - 1.4, 2), (D / 2 - 4, 1.4)], 160)
    m = m ^ (prism(Polygon([(0, 0), (120, 78), (120, -78)]).union(P(0, 0, D / 2 + 1.7).difference(P(0, 0, D / 2 - 5))), -1, 8.5) + prism(Polygon([(-9, 0), (140, 92), (140, -92)]), 0, 40))
    return [("dziubek|spout", m)]


@dom(492, "Sześć otworów 5 mm co 32 mm, 37 mm od krawędzi (system 32). Kołek wkładasz w ostatni otwór i przesuwasz szablon dalej.", "Six 5 mm holes 32 mm apart, 37 mm from the edge (the 32 mm system). Put the pin in the last hole and move the jig on.", kam=(-70, 38), tyl=False, zmiany={**TYL, "wall_loops": "6", "sparse_infill_density": "40%"})
def system32():
    m = fazowany(gladko(box(0, 0, 60, 196), 3), 0, 14, .8) + klocek(-7, .1, 0, 196, 0, 28)
    m -= suma(walec(2.62, -1, 30, 37, 18 + 32 * i, n=40) for i in range(6)) + klocek(8, 24, 14, 182, -1, 30) - suma(klocek(8, 24, 60 + 60 * i, 66 + 60 * i, 0, 14) for i in range(2))
    k = walec(5, 0, 6, n=32) + walec(2.45, 5.9, 30, r2=2.35, n=32)
    return [("szablon|jig", m), ("kolek|pin", k)], m + k.rotate((180, 0, 0)).translate((37, 18, 20))


@dom(493, "Dwa kątowniki 12 x 10 cm z zastrzałem, po dwa otwory na ścianę i jeden na deskę. PETG. Do 2 kg na parę, na wydruku jeszcze niesprawdzone.", "Two 12 x 10 cm brackets with a brace, two holes for the wall and one for the board. PETG. Up to 2 kg per pair, not yet tested on a real print.", kam=(-45, 26), zmiany={**TYL, "wall_loops": "8", "sparse_infill_density": "30%"})
def katowniki():
    g = unary_union([box(0, 0, 7, 104), box(0, 97, 124, 104), Polygon([(4, 12), (4, 30), (92, 101), (112, 101)])])
    m = profil(gladko(g, 3), 22, 1.4)
    for y in (6, 86):
        m -= walec(2.3, -9, 60, n=8).rotate((0, 90, 0)).translate((0, y, 11)) ^ klocek(-1, 8, -9, 120, 0, 22)
    m -= walec(2.0, -9, 60, n=8).rotate((-90, 0, 0)).translate((64, 60, 11)) ^ klocek(50, 80, 90, 120, 0, 22)
    A = np.array([[0, 0, 1, 0], [-1, 0, 0, 0], [0, 1, 0, 0]], float)
    return wiele("katownik|bracket", m, 2), m.transform(A) + m.transform(A).translate((130, 0, 0))


@dom(494, "Cztery trójkąty 9 x 9 cm. Przykładasz od środka i ściskasz zaciskami, aż klej złapie. Wycięcie omija klej.", "Four 9 x 9 cm triangles. Hold them inside the corner with clamps until the glue sets. The notch keeps clear of glue.", kam=(-65, 40), tyl=False, zmiany=ZM)
def katy():
    g = Polygon([(0, 0), (90, 0), (90, 16), (16, 90), (0, 90)]).difference(P(0, 0, 9)).difference(unary_union([P(24, 24, 9), P(58, 14, 7), P(14, 58, 7)]))
    m = profil(gladko(g, .4), 9, .5)
    return wiele("katownik|square", m, 4), rowno([m] * 4, 100, 2)


@dom(495, "Dwie płytki z dziurką na klucz: przykręcasz je do półki, a łeb wkrętu 4 mm w ścianie wchodzi w szczelinę. Dwie sztuki.", "Two keyhole plates: screw them to the shelf and the head of a 4 mm wall screw slides into the slot.", kam=(-65, 40), tyl=False, zmiany=MOC)
def ukryty():
    g = R(24, 58, 5)
    m = fazowany(g, 0, 6, .5) - walec(4.6, -1, 9, 0, -6, n=32) - klocek(-2.3, 2.3, -6, 12, -1, 9) - Manifold.batch_hull([walec(4.7, 3, 7, 0, -6, n=32), walec(4.7, 3, 7, 0, 12, n=32)])
    m -= suma(walec(1.9, -1, 9, 0, y, n=24) + walec(1.9, 4.2, 6.1, 0, y, r2=3.8, n=24) for y in (-22, 23))
    return wiele("plytka|plate", m, 2), m + m.translate((40, 0, 0))


@dom(496, "Osiem klinów schodkowych, po 0,5 mm na ząbek, od 6 do 14 mm. Zsuwasz dwa naprzeciw siebie.", "Eight stepped wedges, 0.5 mm per tooth, from 6 to 14 mm. Slide two against each other.", kam=(-60, 34), tyl=False)
def montaz():
    pk = [(0, 0), (90, 0), (90, 8.4)]
    for i in range(17, -1, -1):
        x = 5 * i
        pk += [(x, 2.4 + .33 * i + .33), (x, 2.4 + .33 * i - .15)]
    m = prism(Polygon(pk).buffer(0), 0, 34)
    return wiele("klin|wedge", m, 8), m.transform(XZ) + m.transform(XZ).rotate((0, 180, 0)).translate((94, 0, 14.6))


@dom(497, "Łuk o promieniu 9 cm, więc wąż się nie łamie. Do 15 m cienkiego węża. PETG, cztery wkręty. Na wydruku jeszcze niesprawdzone.", "A 9 cm radius curve, so the hose doesn't kink. For up to 15 m of thin hose. PETG, four screws. Not yet tested on a real print.", kam=(-50, 26), zmiany={**TYL, "wall_loops": "5"})
def waz():
    L = P(0, -40, 92, 128).difference(P(0, -40, 84, 128)).intersection(box(-99, 0, 99, 99))
    m = fazowany(gladko(P(0, -40, 104, 128).intersection(box(-99, 0, 99, 99)), 4), 0, 5, .8) - prism(siatka(P(0, -40, 80, 96).intersection(box(-80, 0, 80, 99)), 22, 6, 1.1, 6), -1, 9)
    m += prism(gladko(L, 1), 4.9, 74)
    m += suma(prism(P(0, -40, 92 + 1.6 * i, 128).difference(P(0, -40, 86, 128)).intersection(box(-99, 0, 99, 99)), 64 + 1.6 * i, 65.7 + 1.6 * i) for i in range(6))
    m -= suma(walec(2.4, -1, 9, x, y, n=24) + walec(2.4, 2.8, 5.05, x, y, r2=4.8, n=32) for x, y in ((-34, 8), (34, 8), (-20, 34), (20, 34)))
    return [("wieszak|hanger", m)], m.rotate((90, 0, 0))


@dom(498, "Na listwę obrazową o profilu 12 x 20 mm (`A`, `B`). Zmierz swoją. Cztery haki, do około 2 kg każdy, na wydruku jeszcze niesprawdzone.", "For a picture rail with a 12 x 20 mm profile (`A`, `B`). Measure yours. Four hooks, up to about 2 kg each, not yet tested on a real print.", kam=(-50, 26), tyl=False, zmiany={**TYL, "wall_loops": "6", "sparse_infill_density": "30%"})
def listwa_obraz():
    A, B = 12.4, 20.0
    g = krzywa2([(0, B - 8), (0, B), (4, B + 4), (10, B + 5), (A + 3, B), (A + 4, B - 14), (A + 3, -14), (A + 5, -24), (A + 13, -26), (A + 17, -18)], 90).buffer(2.4)
    m = profil(gladko(g, .4), 14, 1)
    A_ = np.array([[0, 0, 1, 0], [-1, 0, 0, 0], [0, 1, 0, 0]], float)
    return wiele("hak|hook", m, 4), suma(m.transform(A_).translate((40 * i, 0, 0)) for i in range(4))


@dom(499, "Otwory 35, 43, 53 i 68 mm. Przyklejasz szablon taśmą do płytki, a otwornica trzyma się rantu i nie ucieka.", "Holes of 35, 43, 53 and 68 mm. Tape the plate to the tile and the hole saw stays inside the rim.", kam=(-65, 42), tyl=False, zmiany=ZM)
def otwornica():
    D = [(35, -62, 40), (43, 26, 46), (53, -42, -36), (68, 44, -34)]
    g = gladko(unary_union([P(x, y, d / 2 + 11) for d, x, y in D] + [Polygon([(x, y) for _, x, y in (D[0], D[1], D[3], D[2])])]), 6)
    m = fazowany(g, 0, 3, .5) + suma(prism(P(x, y, d / 2 + 3.4, 96), 2.9, 10) for d, x, y in D) - suma(walec(d / 2 + .3, -1, 20, x, y, n=128) for d, x, y in D)
    return [("szablon|template", m - prism(unary_union([affinity.translate(zmiesc(str(d), 6.4, 12), x, y - d / 2 - 7) for d, x, y in D]), 2.3, 3.2))]


@dom(500, "Promienie 5, 10, 20 i 40 mm, każdy na innym rogu. Obrysowujesz ołówkiem i szlifujesz do kreski.", "Radii of 5, 10, 20 and 40 mm, one on each corner. Trace it and sand to the line.", kam=(-75, 48), tyl=False)
def luki():
    r = {(1, 1): 5, (1, -1): 10, (-1, 1): 20, (-1, -1): 40}
    g = box(-55, -55, 55, 55)
    for (sx, sy), q in r.items():
        c = (sx * (55 - q), sy * (55 - q))
        kw = box(min(c[0], sx * 60), min(c[1], sy * 60), max(c[0], sx * 60), max(c[1], sy * 60))
        g = g.difference(kw.difference(P(c[0], c[1], q, 96)))
    m = fazowany(g.difference(P(0, 0, 12)), 0, 3, .4)
    m -= prism(unary_union([affinity.translate(zmiesc(f"R{q}", 8, 20), sx * 33, sy * (34 if q < 30 else 26)) for (sx, sy), q in r.items()]), 2.4, 9)
    return [("szablon|template", m)]
