"""Reszta lazienki, prania i sprzatania: 176-250."""
from .domowe import *  # noqa: F403

ZM = {**TYL, "wall_loops": "4"}
WK = (" Przykręcasz na wkręty 4 mm albo naklejasz na mocną taśmę dwustronną.", " Fix it with 4 mm screws or strong double-sided tape.")


@dom(176, "Cztery kołki na końcówki, woda spływa do tacki. Kołek ma 5 mm: zmierz swoje końcówki (`K`).", "Four pegs for brush heads, the water drains into the tray. The peg is 5 mm: measure your heads (`K`).", kam=(-58, 30), tyl=False)
def koncowki():
    K = 5.0
    m = spodek(112, 44, 12, 12, False) + suma(walec(8, 1.3, 9, 26 * i - 39, 0, r2=7) + walec(K / 2, 8.9, 27, 26 * i - 39, 0, r2=K / 2 - .3, n=32) for i in range(4))
    return [("stojak|stand", m)]


@dom(178, "Dno jest otwarte, a kubek stoi na trzech nóżkach nad spodkiem. Na cztery szczoteczki i pastę.", "The floor is open and the cup stands on three feet above a saucer. For four brushes and toothpaste.", kam=(-60, 28), tyl=False)
def kubek_zeby():
    m = fazowany(fala(38, 1.2, 14), 0, 96, .8) - prism(fala(38, 1.2, 14).buffer(-1.8), 1.8, 120)
    m -= suma(walec(3, -1, 9, 13 * np.cos(q), 13 * np.sin(q)) + walec(3, -1, 9, 26 * np.cos(q + .5), 26 * np.sin(q + .5)) for q in np.radians(range(0, 360, 60)))
    sp = obrot([(0, 0), (46, 0), (49, 9), (47, 9), (44.6, 1.8), (0, 1.8)], 128) + suma(walec(3.6, 1.7, 6, 30 * np.cos(q), 30 * np.sin(q)) for q in np.radians((90, 210, 330)))
    return [("kubek|cup", m), ("spodek|saucer", sp)], sp + m.translate((0, 0, 6))


@dom(179, "Obręcz ma 80 mm w środku (`D`), dysza wchodzi od góry, a kabel wieszasz na haku z boku." + WK[0], "The ring is 80 mm inside (`D`). The nozzle drops in from above and the cable hangs on the side hook." + WK[1], kam=(-60, 30), zmiany=ZM)
def suszarka():
    D = 80.0
    o = P(0, -D / 2 - 18, D / 2 + 5, 128).union(box(-26, -24, 26, 0)).difference(P(0, -D / 2 - 18, D / 2, 128)).union(krzywa2([(D / 2, -D / 2 - 18), (D / 2 + 22, -D / 2 - 16), (D / 2 + 30, -D / 2 - 30), (D / 2 + 26, -D / 2 - 44)], 40).buffer(4).difference(P(0, -D / 2 - 18, D / 2, 128)))
    m = fazowany(gladko(o, 2), 0, 12, 1) + klocek(-26, 26, -5, 0, 0, 58) + suma(bok(Polygon([(-4, 10), (-20, 10), (-4, 52)]), s * 24 - 2, s * 24 + 2) for s in (-1, 1))
    m -= suma(wkret(0, z, -9, 1) + walec(4.6, 0, 9, n=32).rotate((90, 0, 0)).translate((0, -4, z)) for z in (26, 47))
    return [("uchwyt|holder", m)]


@dom(180, "Na rurkę 22 mm (`D`). Kosz wieszasz na dwóch hakach, woda wypływa dołem.", "For a 22 mm pipe (`D`). The basket hangs on two hooks and the water runs out at the bottom.", kam=(-56, 22))
def prysznic():
    D = 22.0
    m = kosz(150, 92, 74, 12, 1.4, 1.4, 14, 3) + klocek(-40, 40, 43, 49, 0, 74) - suma(klocek(x - 8.2, x + 8.2, 44.2, 47.6, 20, 99) for x in (-22, 22))
    h = profil(unary_union([box(0, -44, 3.0, 40), P(D / 2 + 3, 40, D / 2 + 3.8).difference(P(D / 2 + 3, 40, D / 2 + .2)).difference(box(D / 2 + 3, 0, 99, 40))]).union(box(0, 20, 3.2, 40)), 16, .4)
    return [("kosz|basket", m)] + wiele("hak|hook", h, 2), m + suma(stoi(h, x - 8, 44.4, 66) for x in (-22, 22))


@dom(181, "Trzy małe haczyki z kulką, na myjkę, gąbkę i opaskę." + WK[0], "Three small ball hooks for a washcloth, a sponge and a headband." + WK[1], kam=(-60, 26), tyl=False, zmiany=ZM)
def myjka():
    k = (walec(6, 0, 6, r2=4) + walec(4, 0, 22) + Manifold.sphere(6, 40).translate((0, 0, 23))).trim_by_plane((0, 0, 1), -4).rotate((-20, 0, 0)).translate((0, -3, 4)).trim_by_plane((0, 0, 1), 0)
    m = fazowany(P(0, 0, 18, 96), 0, 5, .8) + k - walec(2.3, -1, 9, 0, 11, n=24) - walec(2.3, 2.8, 5.05, 0, 11, r2=4.4, n=32)
    return wiele("haczyk|hook", m, 3), suma(m.rotate((90, 0, 0)).translate((56 * i, 0, 0)) for i in range(3))


@dom(183, "Trzon ma 24 cm i mieści dwie rolki, a trzecia leży na nich z otworem w górę. Przedłużka: wydrukuj drugi drążek i złącz kołkiem.", "The 24 cm pole holds two rolls, with a third one resting on top. To extend it, print another rod and join them with the pin.", kam=(-60, 18), tyl=False)
def zapas():
    r = 13.0
    d = drazek(236, r)
    o = Polygon([((r + .13) * np.cos(np.pi / 8 + np.pi / 4 * i), (r + .13) * np.sin(np.pi / 8 + np.pi / 4 * i)) for i in range(8)])
    b = fazowany(P(0, 0, 74, 128), 0, 9, 1.2) + walec(20, 8.9, 26, r2=16.6) - prism(o, 2.4, 60)
    b -= suma(walec(9, -1, 6.4, 50 * np.cos(q), 50 * np.sin(q)) for q in np.radians(range(0, 360, 60)))
    d -= suma(bok(affinity.translate(P(0, 0, 4.2, 6), 0, r * np.cos(np.pi / 8)), x, x + 26) for x in (-130, 104))
    k = bok(affinity.translate(P(0, 0, 4.0, 6), 0, 3.6).intersection(box(-9, 0, 9, 9)), -13, 13)
    return [("podstawa|base", b), ("drazek|rod", d), ("kolek|pin", k)], b + d.translate((0, 0, -r * np.cos(np.pi / 8))).rotate((0, -90, 0)).translate((0, 0, 120.4))


@dom(184, "Dwie komory: na patyczki i na płatki. Wieko się wysuwa.", "Two compartments, for swabs and pads. The lid slides off.", kam=(-60, 32), tyl=False)
def patyczki():
    m, v = z_wiekiem(148, 82, 66)
    m += klocek(-1, .2, -41.5, 41.5, 1, 66)
    return [("pudelko|box", m), ("wieko|lid", v)], m + v.translate((48, 0, 67.4))


@dom(185, "Na płatki do 58 mm średnicy, około 60 sztuk. Bierzesz od dołu przez wycięcie." + WK[0], "For pads up to 58 mm wide, about 60 of them. Take them from the cut-out at the bottom." + WK[1], kam=(-60, 18), tyl=False)
def platki_kosm():
    r, h = 30.0, 190.0
    m = prism(P(0, 0, r + 1.6, 96).union(box(-22, 20, 22, r + 3)), 0, h) - walec(r, 2, h + 9, n=96)
    m -= przod(gladko(Polygon([(-r - 9, 2.0), (r + 9, 2.0), (r + 9, 6), (0, 54), (-r - 9, 6)]), 2), -99, 0)
    m -= przod(Polygon([(-7, 66), (7, 66), (7, h - 24), (0, h - 16), (-7, h - 24)]), -99, 0)
    m -= suma(wkret(0, z, 0, 99) for z in (70, h - 24))
    return [("dozownik|dispenser", m)]


@dom(186, "Moduł 23 x 15 cm: szminki, tusze, pędzle i jedna duża komora. Wysokość 4 cm.", "A 23 x 15 cm module: lipsticks, mascaras, brushes and one big compartment. 4 cm high.", kam=(-60, 40), tyl=False)
def kosmetyki():
    m = pudlo(R(230, 150, 6), 40, 1.2, 1.2)
    f = lambda a, b, c, d: klocek(a, b, c, d, .5, 38.5)
    m += f(-114, 114, 14.5, 15.5) + suma(f(-115 + 25.5 * i - .5, -115 + 25.5 * i + .5, 15, 74.5) for i in range(1, 9)) + f(-20.5, -19.5, -74.5, 15) + f(-114.5, -20, -20.5, -19.5)
    return [("wklad|insert", m)]


@dom(187, "Dwanaście otworów od 8 do 20 mm. Pędzel wsuwasz trzonkiem od dołu, aż zatrzyma się na włosiu.", "Twelve holes from 8 to 20 mm. Push the handle up from below until the bristles stop it.", kam=(-60, 24))
def pedzle():
    p, n, w = nozki_stolu(180, 84, 150)
    g = R(180, 84, 8)
    X = 180 / 2 - 18
    p = fazowany(g, 0, 3, .5)
    dz = [(-50 + 33 * i, -25, 5 + 1.6 * i) for i in range(4)] + [(-50 + 33 * i, 0, 4 + i * .8) for i in range(4)] + [(-50 + 33 * i, 25, 4 + 1.9 * i) for i in range(4)]
    p -= suma(walec(r, -1, 9, x, y) + walec(r, 2.2, 3.1, x, y, r2=r + .9) for x, y, r in dz)
    p -= suma(klocek(s * X - 2.1, s * X + 2.1, y - 9.12, y + 9.12, -1, 5) for s in (-1, 1) for y in (-21, 21))
    return [("blat|top", p)] + wiele("noga|leg", n, 2), p.translate((0, 0, 150)) + suma(stoi(n, s * X - 2) for s in (-1, 1))


@dom(188, "Szeroka komora na szczotkę i dwie szczeliny na grzebienie.", "A wide compartment for a brush and two slots for combs.", kam=(-60, 26))
def grzebien():
    m = pudlo(R(120, 78, 12), 82, 1.6, 1.8)
    m += klocek(-59.4, 59.4, 8, 9.4, 1, 80) + klocek(-59.4, 59.4, 22.4, 23.8, 1, 80)
    return [("stojak|stand", m - przod(siatka(box(-48, 8, 48, 76), 17, 3, 1.5, 2), -60, -36))]


@dom(189, "Dwie komory. Pod dnem małej są trzy gniazda na magnesy 10 x 3 mm, wsuwki trzymają się same.", "Two compartments. Three seats for 10 x 3 mm magnets sit under the small one, so pins stay put.", kam=(-60, 32), tyl=False)
def wsuwki():
    m, v = z_wiekiem(120, 70, 36, dno=4.0)
    m += klocek(16, 17.2, -35.5, 35.5, 1, 38)
    m -= suma(walec(5.1, -1, 3.2, 39, y, n=48) for y in (-20, 0, 20))
    return [("pudelko|box", m), ("wieko|lid", v)], m + v.translate((40, 0, 40.2))


@dom(190, "Na odpływ 40 mm (`D`). Zmierz otwór. Dla szczelności naciągnij na rowek cienką gumkę albo oring.", "For a 40 mm drain (`D`). Measure the opening. Stretch a thin rubber band or an O-ring over the groove to seal it.", kam=(-60, 34), tyl=False, zmiany=ZM)
def korek():
    D = 40.0
    m = obrot([(0, 0), (D / 2 - 3, 0), (D / 2 - 1.4, 2), (D / 2 - 1.0, 6), (D / 2 - 2.8, 7.4), (D / 2 - 2.8, 9.4), (D / 2 - .4, 11.8), (D / 2 + .2, 14), (0, 14)], 128)
    return [("korek|plug", m + bok(gladko(P(0, 17, 9).union(box(-9, 10, 9, 17)), 1).difference(P(0, 18.4, 4.4).union(Polygon([(-3.1, 21.5), (3.1, 21.5), (0, 24.6)]))), -3, 3))]


@dom(191, "Na odpływ 50 mm (`D`). Kosz łapie włosy w środku, a brzeg leży na rancie.", "For a 50 mm drain (`D`). The basket catches the hair inside and its rim rests on the edge.", kam=(-60, 34), tyl=False)
def wlosy():
    D = 50.0
    m = obrot([(0, 0), (D / 2 - 6, 0), (D / 2 - 1.4, 22), (D / 2 + 9, 22.6), (D / 2 + 9, 24.4), (D / 2 - 3.4, 24), (D / 2 - 7.6, 2), (0, 2)], 128)
    m -= suma(walec(1.8, -1, 9, 5.2 * i + (2.6 if j % 2 else 0), 4.6 * j, n=6) for i in range(-5, 6) for j in range(-5, 6) if np.hypot(5.2 * i + (2.6 if j % 2 else 0), 4.6 * j) < D / 2 - 9.5)
    m -= suma(bok(Polygon([(-1.6, 7), (1.6, 7), (1.6, 15), (0, 17.4), (-1.6, 15)]), 5, 40).rotate((0, 0, 30 * i)) for i in range(12))
    return [("lapacz|catcher", m)]


@dom(192, "Na ściągaczkę z trzonkiem do 30 mm. Wieszasz ją za poprzeczkę." + WK[0], "For a squeegee with a handle up to 30 mm wide. It hangs by its crossbar." + WK[1], kam=(-52, 24), zmiany=ZM)
def sciagaczka():
    m = plyta(64, 60, False) + suma(bok(gladko(Polygon([(-16, 4), (22, 4), (14, 44), (20, 52), (12, 56), (0, 46)]), 1.4), x, x + 9) for x in (-27, 18))
    m -= suma(walec(2.3, -1, 9, 0, y, n=24) + walec(2.3, 2.3, 4.6, 0, y, r2=4.6, n=32) for y in (-18, 18))
    return [("uchwyt|holder", m)], m.rotate((90, 0, 0))


@dom(193, "Dwa otwory co 128 mm na śruby M4. Zmierz rozstaw w swoich drzwiach (`B`).", "Two holes 128 mm apart for M4 bolts. Measure the spacing on your door (`B`).", kam=(-60, 24), zmiany={**TYL, "wall_loops": "6"}, tyl=False)
def raczka():
    B = 128.0
    g = unary_union([krzywa2([(-B / 2, 4), (-B / 2 + 8, 26), (-B / 4, 34), (0, 36), (B / 4, 34), (B / 2 - 8, 26), (B / 2, 4)], 80).buffer(7), box(-B / 2 - 9, 0, -B / 2 + 9, 14), box(B / 2 - 9, 0, B / 2 + 9, 14)]).intersection(box(-200, 0, 200, 99))
    m = fazowany(gladko(g, 1), 0, 18, 2.4)
    m -= suma((walec(1.75, -1, 17, n=8) + walec(2.2, -1, 1)).rotate((-90, 0, 0)).translate((s * B / 2, 0, 9)) for s in (-1, 1))
    return [("raczka|handle", m)], m.transform(XZ)


@dom(195, "Na brzeg wanny szerokości 5 cm (`B`). Mieści maszynkę, piankę i mydło.", "For a bath edge 5 cm wide (`B`). Holds a razor, foam and soap.", kam=(-54, 28))
def brzeg_wanny():
    B = 50.0
    m = spodek(170, B + 34, 22, 12, True)
    m -= suma(klocek(x - 12.1, x + 12.1, s * (B / 2 + 2) - 1.62, s * (B / 2 + 2) + 1.62, -1, 9) for x in (-50, 50) for s in (-1, 1))
    k = prism(gladko(box(-12, 0, 12, 3), .1).union(box(-20, -22, 20, .02)), 0, 3)
    wid = m + suma(k.rotate((90, 0, 0)).translate((x, s * (B / 2 + 2) + 1.5, 0)) for x in (-50, 50) for s in (-1, 1))
    return [("tacka|tray", m)] + wiele("prowadnica|guide", k, 4), wid


@dom(196, "Na deskę 18 x 190 mm (`G`, `S`), długości tyle, ile ma wanna. Końcówki nakładasz z obu stron, a próg trzyma je na brzegu.", "For a board 18 x 190 mm (`G`, `S`), as long as your bath is wide. Push one end on each side; the lip holds it on the edge.", kam=(-60, 24), tyl=False)
def deska_wanna():
    G, S_ = 18.4, 191.0
    z = R(S_ + 7, G + 7, 4)
    m = prism(z.difference(R(S_, G, .5)), 0, 26) + prism(z, 0, 3)
    m += klocek(-S_ / 2 - 4, S_ / 2 + 4, G / 2 + 3.9, G / 2 + 22, 0, 4) + suma(bok(Polygon([(G / 2 + 3, 3), (G / 2 + 20, 3), (G / 2 + 3, 24)]), x - 1.5, x + 1.5) for x in (-80, 0, 80))
    return wiele("koncowka|end", m, 2), m.rotate((90, 0, 0)).rotate((0, 0, 90))


@dom(197, "Na grzejnik panelowy grubości do 100 mm (`T`). Drukuj z PETG: PLA na kaloryferze zmięknie i się wygnie.", "For a panel radiator up to 100 mm thick (`T`). Print it in PETG: PLA would soften and bend on a radiator.", kam=(-50, 22), zmiany=ZM)
def grzejnik():
    T = 100.0
    reszta = unary_union([box(-4, -70, 0, 0), krzywa2([(-2, -58), (-10, -72), (-26, -74), (-36, -62), (-38, -50)], 40).buffer(3.4)])
    m = zawieszka(T, 40, 34, reszta, 24, 4.2)
    return wiele("hak|hook", m, 2), stoi(m) + stoi(m, 150)


@dom(198, "Żeby otworzyć, trzeba ścisnąć pudełko z boków i dopiero wtedy wysunąć wieko. To utrudnienie, a nie atestowane zabezpieczenie: trzymaj tabletki wysoko.", "To open it, squeeze the sides and only then slide the lid. It is a nuisance for small hands, not a certified child lock: keep the tabs up high.", kam=(-60, 30), tyl=False)
def tabletki():
    m, v = z_wiekiem(150, 96, 84)
    m += suma(Manifold.batch_hull([klocek(74, 76.6, s * 30 - 7, s * 30 + 7, 80, 85.2), klocek(76.4, 76.7, s * 30 - 7, s * 30 + 7, 84, 87.4)]) for s in (-1, 1))
    return [("pudelko|box", m), ("wieko|lid", v)], m + v.translate((44, 0, 85.4))


@dom(199, "Dwie połówki na wcisk. Otwory są z obu stron, więc szczoteczka schnie w kosmetyczce. Na główkę do 34 x 18 mm.", "Two press-fit halves. There are holes on both sides, so the brush dries in the bag. For heads up to 34 x 18 mm.", kam=(-60, 34), tyl=False)
def oslonka_szczot():
    g, w = R(42, 23, 6), R(38.4, 19.4, 4.4)
    a = fazowany(g, 0, 40, .8).trim_by_plane((0, 0, -1), -38) - prism(w, 1.6, 60) - prism(R(9, 7, 2), -1, 9)
    a -= przod(unary_union([Polygon([(x - 2.6, z), (x, z - 4), (x + 2.6, z), (x, z + 4)]) for x in (-11, 0, 11) for z in (12, 24)]), -30, 30)
    a += prism(R(40.2, 21.2, 5).difference(w), 37.9, 43)
    b = fazowany(g, 0, 34, .8).trim_by_plane((0, 0, -1), -32) - prism(w, 1.6, 60) - prism(R(40.5, 21.5, 5.1), 26.6, 60)
    b -= przod(unary_union([Polygon([(x - 2.6, z), (x, z - 4), (x + 2.6, z), (x, z + 4)]) for x in (-11, 0, 11) for z in (10, 19)]), -30, 30)
    return [("dol|bottom", a), ("gora|top", b)], a + b.rotate((180, 0, 0)).translate((0, 0, 78))


@dom(200, "Pierwsza tarcza to rano, druga wieczór. Po umyciu zębów przekręć na dziś.", "The first dial is for the morning, the second for the evening. After brushing, turn it to today.", kam=(-80, 48), tyl=False)
def zeby(en=False):
    D = "MO TU WE TH FR SA SU".split() if en else "PN WT ŚR CZ PT SO ND".split()
    a, b = tarcza(D, 30, 7, ucho=False, rt=15), tarcza(D, 30, 7, ucho=False, rt=15)
    m = a.translate((-33, 0, 0)) + b.translate((33, 0, 0)) + (fazowany(box(-20, -10, 20, 10).union(R(60, 20, 6).intersection(box(-30, -10, 30, 10))), 0, 4, .4) ^ (klocek(-40, 40, -40, 40, 0, 9) - walec(33, -1, 9, -33, 0) - walec(33, -1, 9, 33, 0)))
    m += prism(gladko(affinity.translate(R(118, 20, 6), 0, 38), .1), 0, 4) - prism(affinity.translate(zmiesc("AM", 11, 40), -33, 39), 3.4, 9) - prism(affinity.translate(zmiesc("PM", 11, 40), 33, 39), 3.4, 9)
    return [("licznik|tracker", m, 3)]


# ---------- pranie ----------
@dom(201, "Dziesięć klamerek z jednej części, bez drucika. Naciskasz końce i łapią materiał do 4 mm.", "Ten one-piece pegs, no wire spring. Squeeze the ends and they grip fabric up to 4 mm.", kam=(-70, 46), tyl=False, zmiany=ZM)
def klamerki():
    L = 58.0
    a = Polygon([(0, .35), (22, .35), (25, 2.8), (40, 2.8), (L, 6), (L, 9.6), (40, 6.4), (6, 6), (0, 3)])
    gl = unary_union([P(4, 5.4, 6.4), Polygon([(-1, 8), (-3, 15.6), (3.4, 11.4)]), Polygon([(5, 11.4), (11.6, 15.6), (9.6, 8)])]).intersection(box(-20, .35, 40, 40))
    g = unary_union([a, gl, affinity.scale(a, 1, -1, origin=(0, 0)), P(32, 0, 4.8).difference(P(32, 0, 3.0)), Polygon([(10, .4), (13, .4), (11.5, -.3)])])
    m = prism(gladko(g, .3), 0, 10)
    return wiele("klamerka|peg", m, 10), rowno([m] * 10, 74, 4, 32)


@dom(202, "Wieszasz na sznurku za dwa haki i przesuwasz razem z praniem. Mieści około 50 klamerek.", "Hang it on the line by its two hooks and slide it along with the laundry. Holds about 50 pegs.", kam=(-56, 22))
def kosz_klamerki():
    m = kosz(190, 110, 100, 16, 1.3, 1.2, 15, 3) + klocek(-70, -40, 53, 59, 0, 100) + klocek(40, 70, 53, 59, 0, 100)
    m -= suma(klocek(x - 11.2, x + 11.2, 54.4, 57.8, 40, 120) for x in (-55, 55))
    h = profil(unary_union([box(0, -56, 3.0, 50), krzywa2([(1.5, 46), (4, 64), (16, 70), (26, 62), (26, 52)], 40).buffer(2.6)]), 22, .4)
    return [("kosz|basket", m)] + wiele("hak|hook", h, 2), m + suma(stoi(h, x - 11, 54.6, 97) for x in (-55, 55))


@dom(205, "Zasłonkę przesuwasz na jedną albo drugą stronę. Od tyłu miejsce na magnes 20 x 10 mm albo taśmę.", "Slide the shutter to one side or the other. There is room at the back for a 20 x 10 mm magnet or tape.", kam=(-80, 46), tyl=False)
def brudne(en=False):
    m = przesuwka(*(("CLEAN", "DIRTY") if en else ("CZYSTE", "BRUDNE")))
    return [("tabliczka|sign", m, 2)]


@dom(206, "Małe pranie: do dolnej kreski, około 60 ml. Duże: do górnej, około 110 ml. Dawkę sprawdź na opakowaniu.", "Small load: up to the lower line, about 60 ml. Big load: up to the upper one, about 110 ml. Check the dose on the packet.", kam=(-50, 32), tyl=False)
def proszek():
    m = obrot([(0, 0), (25, 0), (27, 2), (29, 50), (27.4, 50), (25.4, 3), (0, 1.8)], 96)
    m -= obrot([(24, 26.2), (26.8, 26.2), (26.8, 27.0), (24, 27.0)], 96) + obrot([(24, 44.2), (27.5, 44.2), (27.5, 45.0), (24, 45.0)], 96)
    r = fazowany(gladko(box(20, -8, 122, 8).union(P(114, 0, 11)), 2).difference(P(114, 0, 4.4)), 0, 9, 1.4) - walec(25, -1, 60)
    return [("miarka|scoop", m + r)]


@dom(208, "Ten sam plik wydrukuj trzy razy. Z paneli 23 x 23 cm składasz tablicę: szpilki łączą zawiasy. Kładziesz koszulkę i zamykasz boki, a potem dół.", "Print the same file three times. The 23 x 23 cm panels join with pins into a board: lay the shirt down, fold the sides and then the bottom.", kam=(-70, 44), tyl=False)
def skladacz():
    a = 220.0
    m = prism(R(a, a, 6).difference(siatka(R(a, a, 6), 30, 5, 1.1, 14)), 0, 2.8)
    zaw = lambda i: bok(P(a / 2 + 5.2, 3.6, 3.6, 24).union(box(a / 2 - 6, 0, a / 2 + 5.2, 2.8)), i, i + 27.2)
    yo = a / 2 + 5.2
    lewe = suma(zaw(-110 + 56 * i) for i in range(4))
    prawe = suma(zaw(-110 + 56 * i + 27.8).rotate((0, 0, 0)) for i in range(4)) ^ klocek(-110, 110, -999, 999, -9, 99)
    m += lewe + prawe.mirror((0, 1, 0))
    dz = bok(P(yo, 3.6, 1.75, 24), -200, 200)
    m -= dz + dz.mirror((0, 1, 0))
    p = bok(affinity.translate(P(0, 0, 1.5, 24).intersection(box(-9, -1.1, 9, 9)), 0, 1.1), -110, 110)
    return [("panel|panel", m), ("pret|pin", p)], m + m.translate((0, 2 * yo, 0)) + p.translate((0, yo, 2.5))


@dom(209, "Kładziesz skarpety na szablonie, zawijasz raz w dół i raz w górę, wysuwasz szablon.", "Lay the socks on the template, fold down once and up once, then slide it out.", kam=(-75, 48), tyl=False)
def szablon_skarpety():
    g = R(96, 214, 12)
    m = fazowany(g.difference(siatka(affinity.translate(R(96, 190, 8), 0, -12), 20, 5, 1.2, 9)), 0, 2.4, .5)
    return [("szablon|template", m - prism(affinity.translate(R(44, 12, 6), 0, 95), -1, 9))]


@dom(210, "Na rurę leżaka do 32 mm. Dwa klipsy, po jednym na róg. PETG lepiej znosi słońce.", "For a lounger tube up to 32 mm. Two clips, one per corner. PETG copes better with the sun.", kam=(-60, 34), tyl=False, zmiany=ZM)
def lezak():
    r = 16.4
    g = P(0, 0, r + 4).difference(P(0, 0, r)).difference(Polygon([(0, -4), (-r * 1.5, -r * 2), (r * 1.5, -r * 2)]))
    g = g.union(unary_union([P(s * (r + 1.0), -r * .62 - 1, 2.6) for s in (-1, 1)])).union(krzywa2([(r * .8, r * .8), (r + 16, r + 6), (r + 30, 6), (r + 26, -14)], 40).buffer(2.6).difference(P(0, 0, r)))
    m = prism(gladko(g, .6), 0, 34)
    return wiele("klips|clip", m, 2), m + m.translate((86, 0, 0))


@dom(211, "Na pręt suszarki 6 mm (`D`). Zatrzaskujesz co 6 cm, a haki wieszaków wpadają w dołki. Dwanaście sztuk.", "For a 6 mm rack bar (`D`). Snap them on every 6 cm and the hanger hooks drop into the dips. You get twelve.", kam=(-60, 36), tyl=False)
def stopery():
    D = 6.0
    r = D / 2 + .1
    g = P(0, 0, r + 2.6).difference(P(0, 0, r)).difference(Polygon([(0, 0), (-7, -9), (7, -9)])).union(unary_union([box(-7, r + 1.2, -4.6, r + 9), box(4.6, r + 1.2, 7, r + 9), box(-7, r + 1.0, 7, r + 3)]))
    m = prism(gladko(g, .4), 0, 12)
    return wiele("stoper|stop", m, 12), rowno([m] * 12, 24, 6, 26)


@dom(212, "Sznurek do 5 mm przewlekasz przez trzy otwory i zaciągasz: tarcie go trzyma. Dwie sztuki. PETG na dwór.", "Thread a cord up to 5 mm through the three holes and pull: friction holds it. You get two. Use PETG outdoors.", kam=(-70, 42), tyl=False, zmiany={**TYL, "wall_loops": "6"})
def napinacz():
    g = gladko(R(84, 24, 11), 1).difference(unary_union([P(-29, 0, 3.4), P(0, 0, 3.4), P(29, 0, 3.4)])).difference(Polygon([(29, -1.8), (29, 1.8), (50, 5), (50, -5)]))
    m = fazowany(g, 0, 9, 2)
    return wiele("napinacz|tensioner", m, 2), m + m.translate((0, 40, 0))


@dom(213, "Mieści około 15 m sznurka 4 mm. Koniec zaczepiasz w szczelinie, a szpula ma otwór na dłoń.", "Holds about 15 m of 4 mm cord. The end sticks in the slot and the middle has a grip hole.", kam=(-75, 46), tyl=False)
def zwijacz():
    g = R(170, 100, 16).difference(unary_union([gladko(Polygon([(s * 90, 34), (s * 90, -34), (s * 52, -24), (s * 52, 24)]), 5) for s in (-1, 1)])).difference(R(80, 34, 16))
    g = g.difference(unary_union([Polygon([(s * 62, 60), (s * 66, 60), (s * 65, 40), (s * 63, 40)]) for s in (-1, 1)]))
    return [("zwijacz|winder", profil(gladko(g, 1.6), 8, 1.4))]


@dom(214, "Zębaty brzeg idzie po siatce filtra, a gładki zbiera to, co zostało. Rób to przy wyłączonej suszarce.", "Run the toothed edge over the filter mesh and pick up the rest with the smooth one. Do it with the dryer switched off.", kam=(-70, 44), tyl=False)
def filtr():
    g = R(96, 70, 10).difference(unary_union([Polygon([(-44 + 4 * i, 36), (-42.8 + 4 * i, 28), (-41.6 + 4 * i, 36)]) for i in range(22)]))
    m = fazowany(g, 0, 3, .5) - bok(Polygon([(-36, .9), (-36, 9), (-14, 9), (-14, 3.01)]), -99, 99)
    return [("skrobak|scraper", m + fazowany(R(60, 12, 5), 0, 8, 2) - prism(affinity.translate(P(0, 0, 3.5), 40, 0), -1, 9))]


@dom(215, "Wisi na pralce albo suszarce na dwóch magnesach 20 x 3 mm, które wciskasz od tyłu.", "Hangs on the washer or dryer by two 20 x 3 mm magnets pressed in from the back.", kam=(-56, 24))
def klaczki():
    m = pudlo(R(150, 74, 12), 150, 1.5, 1.4) - przod(siatka(box(-62, 10, 62, 128), 20, 3.4, 1.6, 3), -60, -34)
    m += przod(unary_union([P(x, 118, 14) for x in (-46, 46)]).union(unary_union([Polygon([(x - 14, 118), (x + 14, 118), (x, 92)]) for x in (-46, 46)])), 31, 36.9)
    m -= suma(walec(10.2, 0, 9, n=8).rotate((-90, 0, 0)).translate((x, 33.7, 118)) for x in (-46, 46))
    return [("pojemnik|bin", m)]


@dom(216, "Cztery nóżki 3 cm. Kosz stoi w ich rowkach, na ściankę do 6 mm (`G`).", "Four 3 cm feet. The basket stands in their slots, for walls up to 6 mm (`G`).", kam=(-60, 32), tyl=False)
def nozki_kosz():
    G = 6.0
    m = Manifold.batch_hull([prism(R(40, 34, 8), 0, 1), prism(R(32, 26, 8), 34, 35)]) - klocek(-99, 99, -G / 2, G / 2, 22, 60)
    return wiele("nozka|foot", m, 4), rowno([m] * 4, 62, 2)


@dom(217, "Klips na deskę do prasowania, a pręt prowadzi kabel wysoko nad materiałem. Na brzeg do 28 mm (`T`).", "It clips to the ironing board and the arm carries the cable high above the fabric. For an edge up to 28 mm (`T`).", kam=(-60, 16), zmiany=ZM)
def zelazko():
    T = 28.0
    k = profil(unary_union([box(-6, -6, 0, T + 6), box(-6, T, 40, T + 6), box(-6, -6, 40, 0), P(38, T + .4, 1.4), box(-24, T - 20, -5, T + 6)]), 26, 1) - walec(5.2, -60, 60, n=8).rotate((90, 0, 0)).translate((-14, 0, 13))
    r = drazek(200, 5.0) + suma([profil(P(0, 0, 14).difference(P(0, 0, 9)).difference(Polygon([(0, 0), (20, 6), (20, 18)])), 9.2, 1).translate((111, 0, 0))])
    wid = k.transform(LEZY) + r.rotate((0, -90, 0)).translate((13 + 4.6, -14, T + 80))
    return [("klips|clip", k), ("ramie|arm", r)], wid


@dom(218, "Dwa haki na nogi deski, na rurki do 26 mm. Każdy na dwa wkręty z kołkami.", "Two hooks for the legs of the board, for tubes up to 26 mm. Two screws with wall plugs each.", kam=(-50, 24), zmiany={**TYL, "wall_loops": "6"})
def prasowanie():
    m = jot(30, 30, 72, 34, 6)
    return wiele("hak|hook", m, 2), jot_stoi(m) + jot_stoi(m, 160)


@dom(219, "Obręcz 58 mm (`D`) na golarkę i mała kieszeń na końcówkę i szczoteczkę." + WK[0], "A 58 mm ring (`D`) for the shaver and a small pocket for the spare head and brush." + WK[1], kam=(-58, 28))
def golarka():
    D = 58.0
    m = kieszen_wkret(52, 40, 46, krata=False)
    o = fazowany(gladko(P(0, 0, D / 2 + 4, 96).union(box(-D / 2 - 26, 2, 0, D / 2 + 4)), 1), 0, 14, 1) - walec(D / 2, -1, 30, n=96)
    return [("uchwyt|holder", o.translate((D / 2 + 30, 16 - D / 2, 0)) + m)]


@dom(220, "Klamerka z haczykiem na górze. Wieszasz za hak, łapiesz szczękami. Osiem sztuk.", "A peg with a hook on top. Hang it by the hook and grip with the jaws. You get eight.", kam=(-70, 46), tyl=False, zmiany=ZM)
def hak_klamerka():
    a = unary_union([Polygon([(0, .35), (22, .35), (26, 2.8), (40, 2.8), (56, 5), (56, 8.6), (40, 6.2), (3, 5.6), (0, 3)])])
    g = unary_union([a, affinity.scale(a, 1, -1, origin=(0, 0)), P(33, 0, 4.8).difference(P(33, 0, 3.0)), krzywa2([(54, 7), (70, 8), (82, 2), (80, -8), (70, -9)], 40).buffer(2)])
    m = prism(gladko(g, .3), 0, 9)
    return wiele("klamerka|peg", m, 8), rowno([m] * 8, 98, 4, 34)


@dom(221, "Dwie rozpórki z czubkiem, długość od 20 do 26 cm: nóżkę przesuwasz po ząbkach. Trzymają kształt, kiedy but schnie.", "Two stretchers with a toe piece, 20 to 26 cm long: move the heel along the teeth. They hold the shape while the shoe dries.", kam=(-65, 36), tyl=False)
def rozporki():
    n = gladko(affinity.scale(P(0, 0, 1), 46, 34).union(box(-10, -10, 60, 10)), 6)
    cz = fazowany(n.difference(siatka(affinity.scale(P(0, 0, 1), 44, 32), 16, 5, 1, 6)), 0, 9, .6)
    z = [Polygon([(60 + 6 * i, 10), (63 + 6 * i, 12), (66 + 6 * i, 10)]) for i in range(10)]
    pal = prism(box(50, -10, 122, 10).union(unary_union(z)).union(affinity.scale(unary_union(z), 1, -1, origin=(0, 0))), 0, 6)
    a = cz + pal
    p = fazowany(R(40, 60, 12), 0, 16, 2)
    p -= klocek(-40, 40, -10.4, 10.4, 5, 11.4) + klocek(-3.4, 3.4, -12.6, 12.6, 5, 11.4)
    return wiele("czubek|toe", a, 2) + wiele("pieta|heel", p, 2), a + p.translate((106, 0, -5)).trim_by_plane((0, 0, 1), -5) + (a + p.translate((106, 0, -5))).translate((0, 84, 0))


@dom(222, "Kopuła o średnicy 17 cm z kratki. Czapka schnie na niej i trzyma kształt.", "A 17 cm lattice dome. The hat dries on it and keeps its shape.", kam=(-60, 24), tyl=False)
def czapka():
    R0, N = 85.0, 14
    m = suma(bok(P(0, 0, R0, 128).difference(P(0, 0, R0 - 5.5, 128)).intersection(box(0, 0, 200, 200)), -1.3, 1.3).rotate((0, 0, 360 / N * i)) for i in range(N))
    m += prism(P(0, 0, R0, 128).difference(P(0, 0, R0 - 9, 128)), 0, 2.4)
    m += walec(11, R0 - 6, R0 - .6, r2=9)
    return [("kopula|dome", m)]


@dom(223, "Pięć palców z otworami i szeroka podstawa. Dwie sztuki to jedna para: wydrukuj plik dwa razy.", "Five vented fingers on a wide base. Two make a pair: print the file twice.", kam=(-70, 18), tyl=False)
def rekawiczka():
    d = unary_union([R(74, 90, 16)] + [affinity.translate(affinity.rotate(R(14, 74, 6.8), k, origin=(0, -37)), x, y) for x, y, k in ((-28, 74, 7), (-9.5, 82, 2), (9.5, 80, -2), (28, 70, -7))] + [affinity.translate(affinity.rotate(R(15, 62, 7), 38, origin=(0, -31)), -32, 26)])
    d = affinity.translate(gladko(d, 1.4), 0, 45)
    m = prism(d.difference(siatka(affinity.translate(R(66, 84, 10), 0, 45), 16, 4, 1.2, 4)).difference(unary_union([affinity.translate(R(5, 34, 2.4), x, y) for x, y in ((-10, 128), (10, 126))])).union(box(-28, -7, 28, 4)), 0, 5)
    b = fazowany(R(120, 80, 20), 0, 10, 1.4) - klocek(-28.1, 28.1, -2.55, 2.55, 3, 30)
    return [("dlon|hand", m), ("podstawa|base", b)], b + m.transform(XZ).translate((0, 2.5, 10))


@dom(224, "Ściskasz boki, przesuwasz po sznurku, puszczasz i trzyma. Na sznurek do 5 mm. Cztery sztuki.", "Squeeze the sides, slide it along the cord, let go and it holds. For cords up to 5 mm. You get four.", kam=(-70, 42), tyl=False, zmiany=ZM)
def zamek():
    s = unary_union([gladko(R(30, 26, 9), 1).difference(R(20, 17, 6)), box(-3.4, 3, 3.4, 12), P(0, 3.4, 3.4)])
    m = prism(gladko(s, .5), 0, 12)
    m -= bok(Polygon([(-20, 3.2), (-4, 3.2), (-4, 8.8), (-20, 8.8)]), -2.8, 2.8)
    return wiele("zamek|lock", m, 4), rowno([m] * 4, 44, 4)


@dom(225, "Jasne, ciemne i kolorowe. Oczko zaczepiasz o brzeg kosza albo uchwyt do 9 mm.", "Lights, darks and colours. The ring clips onto the basket edge or a handle up to 9 mm.", kam=(-80, 48), tyl=False)
def kosze(en=False):
    out = []
    for i, t in enumerate(("LIGHTS", "DARKS", "COLOURS") if en else ("JASNE", "CIEMNE", "KOLOROWE")):
        g = R(92, 38, 8).union(P(0, 26, 9)).difference(P(0, 26, 4.7)).difference(Polygon([(0, 26), (-9, 44), (9, 44)]))
        out.append((f"zawieszka_{i + 1}|tag_{i + 1}", profil(gladko(g, .6), 3.6, .6) - prism(zmiesc(t, 13, 80), 2.6, 9)))
    return out, rowno([m for _, m in out], 104, 3)


# ---------- sprzatanie ----------
@dom(227, "Na rączkę odkurzacza ręcznego do 48 mm szerokości (`S`). Dwa kołki z boku trzymają końcówki 32 mm." + WK[0], "For a handheld vacuum with a grip up to 48 mm wide (`S`). Two side pegs hold 32 mm nozzles." + WK[1], kam=(-56, 26), zmiany=ZM)
def odkurzacz():
    S_ = 48.0
    m = plyta(190, 74) 
    m += suma(bok(gladko(Polygon([(-30, 4), (26, 4), (18, 50), (24, 60), (15, 64), (0, 50)]), 2), x, x + 10) for x in (-S_ / 2 - 10, S_ / 2))
    m += suma((walec(16, 0, 8, r2=14.6) + walec(14.6, 0, 46, r2=13.6)).rotate((-12, 0, 0)).translate((s * 66, -14, 3)).trim_by_plane((0, 0, 1), 0) for s in (-1, 1))
    return [("uchwyt|holder", m)], m.rotate((90, 0, 0))


def _rura(D, h):
    """Stozkowe gniazdo na rure odkurzacza o srednicy D (zewnetrznej)."""
    return obrot([(D / 2 + .1, 0), (D / 2 + 2.4, 0), (D / 2 + 2.4, h), (D / 2 - .4, h)], 96)


@dom(228, "Na rurę 35 mm (`D`). Szczelina 60 x 8 mm, długość 15 cm. Zmierz swoją rurę suwmiarką.", "For a 35 mm tube (`D`). The slot is 60 x 8 mm and it is 15 cm long. Measure your tube with a caliper.", kam=(-60, 18), tyl=False)
def szczelinowka():
    D = 35.0
    kr = lambda d: P(0, 0, D / 2 - .4 + d, 96)
    sz = lambda d: R(60 + 2 * d, 8 + 2 * d, 3.8 + d)
    f = lambda d, a, b: Manifold.batch_hull([prism(kr(d), a, a + .1), prism(sz(d), b, b + .1)])
    m = _rura(D, 34) + (f(2.4, 33.9, 92) + prism(sz(2.0), 92, 176)) - f(0, 33.8, 92.1) - prism(sz(0), 92, 200)
    return [("szczelinowka|nozzle", m - bok(Polygon([(-20, 170), (20, 186), (-20, 186)]), -99, 99))]


@dom(229, "Dziewięć rurek 5 mm na rurę 35 mm (`D`). Ciągnie słabiej, więc klawisze zostają na miejscu.", "Nine 5 mm tubes on a 35 mm hose (`D`). The suction is gentler, so the keys stay put.", kam=(-60, 24), tyl=False)
def klawiatura():
    D = 35.0
    m = _rura(D, 30) + walec(D / 2 + 2.4, 29.9, 36, n=96) + walec(D / 2 + 2.4, 35.9, 46, r2=D / 2 - 5, n=96)
    X = [(9.4 * i, 9.4 * j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
    m += suma(walec(4.0, 36, 88, x, y, r2=3.4, n=32) for x, y in X)
    m -= walec(D / 2 - .4, 29.9, 44, r2=3, n=96)
    return [("koncowka|nozzle", m - suma(walec(2.5, 28, 99, x, y, n=24) for x, y in X))]


@dom(230, "Z rury 35 mm na 32 mm (`A`, `B`). Zmierz oba końce i wpisz w pliku.", "From a 35 mm tube to 32 mm (`A`, `B`). Measure both ends and set them in the source.", kam=(-60, 24), tyl=False)
def przejsciowka():
    A, B = 35.0, 32.0
    m = obrot([(A / 2 + .1, 0), (A / 2 + 2.6, 0), (A / 2 + 2.6, 38), (B / 2 + .3, 46), (B / 2 - .3, 84), (B / 2 - 2.6, 84), (B / 2 - 2.4, 46), (A / 2 - .4, 36)], 128)
    return [("przejsciowka|adapter", m)]


@dom(231, "Przyssany do ściany trzyma się sam. Na rurę 35 mm (`D`), wiertła do 14 mm. Gładka ściana jest konieczna.", "Suction holds it on the wall. For a 35 mm tube (`D`) and bits up to 14 mm. It needs a smooth wall.", kam=(-50, 30))
def pyl():
    D = 35.0
    g = gladko(P(0, 46, 26).union(P(0, 0, 32)).union(box(-20, 0, 20, 46)), 6)
    bry = lambda q, r, z: Manifold.batch_hull([prism(q, 0, 7 if z > 38 else 6), walec(r, z - .1, z, n=96)])
    m = bry(g, D / 2 + 2.4, 40) + walec(D / 2 + 2.4, 39.9, 70, n=96)
    m -= bry(g.buffer(-2.6), D / 2 - 3.4, 38).translate((0, 0, -.01)) + walec(D / 2 - 3.4, 37, 43, n=96) + walec(D / 2 - .4, 42.9, 71, r2=D / 2 + .1, n=96) + walec(8, -9, 60, 0, 48)
    return [("lapacz|collector", m)], m


@dom(232, "Szufelka 11 cm. W rączkę wsuwasz szczoteczkę do zębów albo pędzel o trzonku do 15 mm.", "An 11 cm dustpan. A toothbrush or a brush with a handle up to 15 mm slides into the grip.", kam=(-55, 34))
def szufelka():
    g = Polygon([(-56, -60), (56, -60), (48, 18), (-48, 18)]).buffer(-6).buffer(6).union(box(-56, -60, 56, -50))
    m = fazowany(g, 0, 30, .6) - prism(g.buffer(-1.8).union(box(-54, -80, 54, -50)), 1.4, 40)
    m -= bok(Polygon([(-70, 8), (-70, 60), (18, 60), (18, 30.1), (6, 30.1)]), -99, 99)
    m -= bok(Polygon([(-61, .7), (-61, 99), (-50, 99), (-50, 1.41)]), -99, 99)
    r = fazowany(gladko(affinity.translate(R(24, 110, 9), 0, 70), 1), 0, 20, 2) - przod(Polygon([(-7.6, 0), (7.6, 0), (7.6, 5.4), (0, 12.4), (-7.6, 5.4)]), 20, 200).translate((0, 0, 4))
    return [("szufelka|dustpan", m + r)]


@dom(233, "Na żyletkę 39 x 19 mm (`L`, `S`), jaką mają skrobaki do płyty. Dwie osłony. Zmierz ostrze i uważaj na palce.", "For the 39 x 19 mm blade (`L`, `S`) used in hob scrapers. Two covers. Measure the blade and mind your fingers.", kam=(-60, 34), tyl=False)
def zyletka():
    L, S_ = 40.0, 14.0
    g = R(L + 6, 9, 2)
    m = fazowany(g, 0, S_ + 2, .8) - klocek(-L / 2, L / 2, -.7, .7, 2, 40) - Manifold.batch_hull([klocek(-L / 2, L / 2, -.7, .7, S_, S_ + .1), klocek(-L / 2 - .6, L / 2 + .6, -2, 2, S_ + 2, S_ + 2.1)])
    return wiele("oslona|cover", m, 2), m + m.translate((0, 26, 0))


@dom(234, "Dwa ostrza: szerokie 5 cm i wąskie 1,5 cm. Zanim zaczniesz, podgrzej naklejkę suszarką.", "Two blades: a wide 5 cm one and a narrow 1.5 cm one. Warm the sticker with a hair dryer first.", kam=(-70, 42), tyl=False)
def naklejki():
    g = gladko(Polygon([(-70, -25), (-70, 25), (-44, 24), (-20, 10), (50, 9), (74, 7.5), (74, -7.5), (50, -9), (-20, -10), (-44, -24)]), 3).union(box(-70, -25, -60, 25)).union(box(66, -7.5, 74, 7.5))
    m = fazowany(g, 0, 7, 1.4)
    m -= przod(Polygon([(-71, .6), (-71, 20), (-34, 20), (-34, 7.01)]), -99, 99) + przod(Polygon([(75, .6), (75, 20), (46, 20), (46, 7.01)]), -99, 99)
    return [("skrobak|scraper", m)]


@dom(235, "Owijasz ściereczkę z mikrofibry i wciskasz jej brzegi w szczeliny u góry. Rowek w spodzie obejmuje górę listwy.", "Wrap a microfibre cloth around it and tuck the edges into the slots on top. The groove underneath fits over the skirting board.", kam=(-55, 28), zmiany={**TYL, "wall_loops": "3", "sparse_infill_density": "10%"})
def listwy():
    g = gladko(Polygon([(-34, 0), (34, 0), (34, 34), (16, 48), (-16, 48), (-34, 34)]), 5).difference(gladko(Polygon([(-11, -1), (11, -1), (11, 14), (0, 25), (-11, 14)]), .5)).difference(unary_union([Polygon([(s * 20, 60), (s * 22, 60), (s * 19, 34), (s * 17.6, 34)]) for s in (-1, 1)]))
    m = fazowany(g, 0, 92, 2)
    return [("klocek|block", m)], m.transform(XZ)


@dom(236, "Na każdy ząb nałóż starą skarpetkę i przeciągnij po trzech listewkach naraz. Odstęp 25 mm (`O`).", "Pull an old sock over each finger and wipe three slats at once. The spacing is 25 mm (`O`).", kam=(-70, 40), tyl=False)
def zaluzje():
    O = 25.0
    g = unary_union([box(-O * 1.5 - 5, -10, O * 1.5 + 5, 8), box(-9, -120, 9, 0)] + [affinity.translate(R(10, 78, 4.8), O * (i - 1.5), 40) for i in range(4)])
    return [("wycierak|cleaner", profil(gladko(g, 3), 8, 1.6))]


@dom(237, "Na gąbkę do 11 x 7 cm i 3 cm grubości. Ząbki trzymają ją od spodu, rączka jest na górze.", "For a sponge up to 11 x 7 cm and 3 cm thick. Teeth hold it from below and the handle is on top.", kam=(-58, 28), zmiany=ZM)
def gabka_raczka():
    m = fazowany(R(108, 70, 12), 0, 4, 1)
    m = m + suma(walec(2.4, 3.9, 12, x, y, r2=.8, n=16) for x in range(-40, 41, 20) for y in (-24, -8, 8, 24) if abs(x) < 30 or abs(y) > 20)
    u = profil(unary_union([krzywa2([(-44, 3), (-34, 26), (0, 34), (34, 26), (44, 3)], 60).buffer(6), box(-52, 0, -36, 6), box(36, 0, 52, 6)]).intersection(box(-99, -3.8, 99, 99)), 22, 3)
    m -= suma(klocek(s * 44 - 8.1, s * 44 + 8.1, -11.1, 11.1, -1, 9) for s in (-1, 1))
    return [("plytka|plate", m), ("raczka|handle", u)], m.rotate((180, 0, 0)) + u.transform(XZ).translate((0, 11, 0))


@dom(239, "Cztery klipsy na brzeg kosza do 4 mm (`G`). Worek wywijasz przez brzeg i wciskasz pod klips.", "Four clips for a bin rim up to 4 mm (`G`). Fold the bag over the rim and push it under the clip.", kam=(-60, 32), tyl=False, zmiany=ZM)
def worek_kosz():
    G = 4.0
    g = unary_union([LineString([(-G / 2 - 1.6, -30), (-G / 2 - 1.2, 0)]).buffer(1.5), LineString([(G / 2 + 1.6, -30), (G / 2 + 1.2, 0)]).buffer(1.5), P(0, 1, G / 2 + 2.8).difference(P(0, 1, G / 2 - .1)).intersection(box(-9, 0, 9, 9)), P(-G / 2 + .2, -24, 1.3), P(G / 2 - .2, -18, 1.3)])
    m = prism(gladko(g, .4), 0, 34)
    return wiele("klips|clip", m, 4), rowno([m] * 4, 40, 4)


@dom(240, "13 x 11 cm, wysoki na 13 cm. Klapka obraca się na pręcie i sama opada.", "13 x 11 cm and 13 cm high. The lid turns on a rod and falls shut by itself.", kam=(-60, 28))
def kosz_biurko():
    from .kuchnia2 import _klapa
    return _klapa(130, 106, 130)


@dom(241, "Pięć tabliczek 9 x 6 cm: papier, plastik i metal, szkło, bio i zmieszane.", "Five signs, 9 x 6 cm each: paper, plastic and metal, glass, organic and general waste.", kam=(-80, 50), tyl=False)
def segregacja(en=False):
    T = ("PAPER", "PLASTIC", "GLASS", "ORGANIC", "GENERAL") if en else ("PAPIER", "PLASTIK", "SZKŁO", "BIO", "ZMIESZANE")
    ik = [R(16, 20, 1).difference(unary_union([box(-5, y, 5, y + 1.4) for y in (-6, -2, 2, 6)])), unary_union([R(10, 16, 3), box(-3, 6, 3, 11), box(-4, 10.4, 4, 12.4)]), unary_union([Polygon([(-7, 10), (7, 10), (4, 0), (1, -3), (1, -8), (6, -10), (-6, -10), (-1, -8), (-1, -3), (-4, 0)])]), affinity.translate(platek(0, 22, 13, 1), 0, -11).difference(LineString([(0, -8), (0, 7)]).buffer(.7)), unary_union([Polygon([(-7, 6), (7, 6), (5.4, -10), (-5.4, -10)]).difference(unary_union([box(-3.4, -7, -2, 3), box(2, -7, 3.4, 3)])), box(-9, 7, 9, 9), box(-3, 9, 3, 11)])]
    out = [(f"tabliczka_{i + 1}|sign_{i + 1}", profil(R(90, 58, 7), 3.2, .6) - prism(affinity.translate(zmiesc(t, 11, 78), 0, -17).union(affinity.translate(affinity.scale(g, 1.25, 1.25, origin=(0, 0)), 0, 9)), 2.4, 9)) for i, (t, g) in enumerate(zip(T, ik))]
    return out, rowno([m for _, m in out], 100, 3, 68)


@dom(242, "Dwie płytki prowadzą puszkę 33 cl, dociskasz stopą przez deskę. Ręczną dźwignię z PLA odpuściłem, bo pękłaby przy pierwszych puszkach.", "Two plates guide a 33 cl can and you press with your foot through a board. I dropped the PLA hand lever, because it would snap within a few cans.", kam=(-60, 28), tyl=False, zmiany={**TYL, "wall_loops": "5"})
def zgniatacz():
    b = fazowany(P(0, 0, 52, 96), 0, 8, 1.2) + prism(P(0, 0, 38, 96).difference(P(0, 0, 34.6, 96)), 7.9, 26) - walec(27.4, 5, 30, n=96)
    b -= suma(klocek(-60, 60, -1.2, 1.2, 12, 40).rotate((0, 0, 45 * i)) for i in range(4))
    g = fazowany(P(0, 0, 52, 96), 0, 8, 1.2) + obrot([(24, 7.9), (27, 7.9), (27, 11), (24, 11)], 96) + prism(unary_union([przes(box(-1.2, 10, 1.2, 24), 0, 0, 60 * i) for i in range(6)]), 7.9, 10)
    return [("dol|bottom", b), ("gora|top", g)], b + g.rotate((180, 0, 0)).translate((0, 0, 110))


@dom(243, "Zakrętkę odkręcasz, dno butelki wsuwasz w szczelinę i nawijasz. Na butelki do 1,5 l.", "Take the cap off, slide the bottom of the bottle into the slot and roll it up. For bottles up to 1.5 l.", kam=(-60, 30), tyl=False, zmiany={**TYL, "wall_loops": "6"})
def pet():
    g = unary_union([box(-112, -9, 60, 9), affinity.translate(R(24, 90, 11), -104, 0)]).difference(box(-78, -1.4, 80, 1.4))
    m = fazowany(gladko(g, 1.2), 0, 16, 3)
    return [("klucz|key", m)]


@dom(244, "Kosz 23 x 13 cm z rączką w środku. Mieści cztery butelki i gąbki.", "A 23 x 13 cm caddy with a middle handle. Holds four bottles and some sponges.", kam=(-60, 26))
def koszyk_sprz():
    m = kosz(228, 128, 92, 14, 1.4, 1.4, 17, 3.2) + klocek(-113.5, -98, -1.6, 1.6, .5, 92) + klocek(98, 113.5, -1.6, 1.6, .5, 92) + klocek(-113.5, 113.5, -1.6, 1.6, .5, 60)
    m -= suma(klocek(s * 90 + a, s * 90 + a + 4.1, -9, 9, 38, 99) for s in (-1, 1) for a in (-7.4, 3.3))
    r = profil(unary_union([box(-97, 0, -83, 80), box(83, 0, 97, 80), krzywa2([(-90, 74), (-60, 92), (0, 96), (60, 92), (90, 74)], 60).buffer(7)]), 8, 1.6)
    r -= suma(klocek(s * 90 - 3.6, s * 90 + 3.6, -1, 22, 2.3, 5.7) for s in (-1, 1))
    return [("kosz|caddy", m), ("raczka|handle", r)], m + r.transform(XZ).translate((0, 4, 39))


@dom(246, "Na starą szczoteczkę z trzonkiem do 15 x 9 mm. Dociskasz ją śrubą z druku.", "For an old toothbrush with a handle up to 15 x 9 mm. A printed screw holds it in place.", kam=(-60, 26), tyl=False, zmiany=ZM)
def fugi():
    sr = skret(P(.7, 0, 5.4, 48), 16, 360 * 16 / 3.2, co=.25)
    gw = skret(P(.7, 0, 5.78, 48), 20, 360 * 20 / 3.2, co=.25)
    m = fazowany(gladko(R(150, 34, 14), 1), 0, 26, 4)
    m -= bok(affinity.translate(gladko(R(10, 16.4, 3), .1).union(Polygon([(-5, 6), (5, 6), (.5, 12.7)])), 0, 11), 0, 90)
    m -= gw.translate((52, 0, 14)) + prism(unary_union([box(-60 + 14 * i, -20, -57 + 14 * i, 20) for i in range(4)]), 24.6, 40)
    s = fazowany(fala(11, .8, 12), 0, 7, 1) + sr.translate((0, 0, 6.9))
    return [("raczka|handle", m), ("sruba|screw", s)], m + s.rotate((180, 0, 0)).translate((52, 0, 38))


@dom(247, "Haczykowate zęby wyciągają włosy spomiędzy igieł. Ma oczko na haczyk.", "Hooked teeth pull hair out from between the bristles. It has a hanging hole.", kam=(-70, 42), tyl=False, zmiany=ZM)
def wlosy_szczotka():
    z = [Polygon([(74, -18 + 6 * i), (98, -18 + 6 * i), (102, -15 + 6 * i), (95, -14.6 + 6 * i), (74, -14 + 6 * i)]) for i in range(7)]
    g = unary_union([affinity.translate(R(130, 16, 7.5), -20, 0), Polygon([(30, -8), (30, 8), (62, 21), (78, 21), (78, -19), (62, -19)])] + z).difference(P(-78, 0, 3))
    return [("czyscik|cleaner", profil(g, 4, .8))]


@dom(248, "Rączka 24 cm z rozciętą końcówką: wciskasz w nią kawałek gąbki 5 x 5 cm.", "A 24 cm handle with a split tip that grips a 5 x 5 cm piece of sponge.", kam=(-70, 40), tyl=False, zmiany=ZM)
def gabka_kij():
    g = unary_union([affinity.translate(R(210, 14, 6.5), -14, 0), affinity.translate(R(56, 22, 6), 92, 0)]).difference(unary_union([box(70, -3.4, 130, 3.4), P(70, 0, 3.4)])).union(unary_union([Polygon([(82 + 9 * i, q * 3.6), (87 + 9 * i, q * 3.6), (84 + 9 * i, q * 1.4)]) for i in range(4) for q in (-1, 1)])).difference(P(-110, 0, 3))
    return [("raczka|handle", profil(g, 10, 2))]


@dom(249, "Hak na kij do 26 mm i dwa kołki na nakładki." + WK[0], "A clip for a handle up to 26 mm and two pegs for the pads." + WK[1], kam=(-60, 30), zmiany={**TYL, "wall_loops": "5"})
def mop():
    m = obejma(13, 24)
    h = haki(150, [-52, 52], 38, 34, 5)
    return [("klips|clip", m), ("listwa|rail", h)], m + h.rotate((90, 0, 0)).translate((0, 0, -60))


@dom(250, "Osiem prac i suwak do każdej: lewo do zrobienia, prawo zrobione. Inne nazwy wpiszesz w pliku.", "Eight chores with a slider each: left means to do, right means done. Change the names in the source.", kam=(-80, 48), tyl=False)
def grafik(en=False):
    T = "DISHES|TRASH|VACUUM|LAUNDRY|DUSTING|BATHROOM|PLANTS|CAT" if en else "NACZYNIA|ŚMIECI|ODKURZANIE|PRANIE|KURZE|ŁAZIENKA|KWIATY|KOT"
    m, n = suwaki(T.split("|"), 2, 8, 62, 21)
    return [("grafik|board", m, n)]
