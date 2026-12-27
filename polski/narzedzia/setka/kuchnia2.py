"""Reszta kuchni: 102-175."""
from .domowe import *  # noqa: F403

ZM = {**TYL, "wall_loops": "4"}
WK = (" Przykręcasz na wkręty 4 mm albo naklejasz na mocną taśmę dwustronną.", " Fix it with 4 mm screws or strong double-sided tape.")


@dom(102, "Pięć szczelin po 36 mm na pokrywki, patelnie i małe blachy.", "Five 36 mm slots for lids, pans and small trays.")
def pokrywki():
    return [("stojak|rack", przegrody(228, 110, [-108 + 43.2 * i for i in range(6)], 82))]


@dom(103, "Dwa haki trzymają pokrywkę za rant. Odmierz rozstaw na swojej pokrywce: dolne krawędzie w jednej linii." + WK[0], "Two hooks hold the lid by its rim. Set the distance with your own lid, both hooks level." + WK[1], kam=(-50, 24))
def pokrywka_drzwi():
    m = jot(16, 16, 42, 26)
    return wiele("hak|hook", m, 2), jot_stoi(m) + jot_stoi(m, 90)


@dom(105, "Na cztery słoiczki po przyprawach z zakrętką 48 mm i wysokości do 12 mm (`D`, `H`). Zmierz swoje.", "For four spice jars with a 48 mm lid up to 12 mm high (`D`, `H`). Measure yours.", kam=(-60, 34), tyl=False, zmiany=ZM)
def szyna():
    m = szyna_sloikow(48.8, 12.4, 4)
    return [("szyna|rail", m)], m.rotate((180, 0, 0))


@dom(106, "Cztery pochyłe komory jedna nad drugą, na szufladę od 9 cm szerokości. Postaw dwa obok siebie, jeśli masz więcej miejsca.", "Four slanted bays, one above the other, for a drawer from 9 cm wide. Put two side by side if you have room.", kam=(-60, 34))
def sztucce():
    L = []
    for i in range(4):
        x = -114 + 57 * i
        L += [LineString([(x, 1), (x + 57, 26)]).buffer(.8), LineString([(x + 56.4, 1), (x + 56.4, 40)]).buffer(.8)]
    g = unary_union(L + [box(-115, 0, 115, 2), box(-115, 0, -113, 40)])
    m = prism(gladko(g, .3), 0, 86) + prism(box(-115, 0, 115, 44).difference(siatka(box(-115, 0, 115, 44), 14, 3, 1.1, 4)), 0, 1.6)
    return [("wklad|insert", m)], m.transform(XZ).translate((0, 43, 0))


@dom(107, "Drugi poziom w szafce, 11 cm nad dnem. Nogi wciskasz w szczeliny. Na talerze i miseczki do około 3 kg, na wydruku jeszcze niesprawdzone.", "A second level in the cupboard, 11 cm above the floor. Press the legs into the slots. For plates and bowls up to about 3 kg, not yet tested on a real print.")
def polka():
    p, n, w = nozki_stolu(232, 112, 110)
    return [("blat|top", p)] + wiele("noga|leg", n, 2), w


@dom(108, "Trzy szczeliny po 30 mm i jedna szersza na tace. Ścianki mają 12 cm.", "Three 30 mm slots and a wider one for trays. The walls are 12 cm high.", kam=(-60, 22))
def deski():
    return [("stojak|rack", przegrody(170, 140, [-78, -46, -14, 18, 78], 122, 2.4))]


@dom(109, "Dwa uchwyty na pudełko z folią albo papierem o boku do 6 cm. Przykręć je tak, żeby boki trzymały pudełko.", "Two holders for a box of foil or baking paper up to 6 cm wide. Screw them on so the end walls hold the box.", kam=(-50, 24))
def folia():
    m = jot(62, 40, 60, 40, sciana=True)
    n = m.mirror((0, 0, 1)).translate((0, 0, 40)).mirror((0, 1, 0))
    l = m.mirror((1, 0, 0))
    return [("lewy|left", m), ("prawy|right", l)], jot_stoi(m) + jot_stoi(m).mirror((1, 0, 0)).translate((250, 0, 0))


@dom(110, "Osiem przegródek 46 x 74 mm na torebki w kopertach.", "Eight compartments, 46 x 74 mm each, for tea bags in envelopes.", kam=(-60, 34), tyl=False)
def herbata():
    return [("pudelko|box", przegrodki(192, 154, 52, 4, 2, krata=True))]


@dom(111, "Na kapsułki z kołnierzem 37 mm (typ Nespresso Original). Dwa tory po sześć sztuk: wkładasz górą, wyjmujesz dołem." + WK[0], "For capsules with a 37 mm rim (Nespresso Original type). Two lanes of six: load at the top, take from the bottom." + WK[1], kam=(-70, 24), tyl=False)
def kapsulki():
    m = plyta(98, 236, False)
    D = 37.6
    for s in (-1, 1):
        x = s * 23.5
        for q in (-1, 1):
            pr = Polygon([(q * D / 2, 4.4), (q * (D / 2 + 2.4), 4.4), (q * (D / 2 + 2.4), 9.4), (q * (D / 2 - 3.0), 9.4), (q * (D / 2 - 3.0), 8.8), (q * D / 2, 6.5)])
            m += przod(affinity.translate(pr, x, 0), -76, 116)
            m += przod(affinity.translate(Polygon([(q * (D / 2 - 1), 4.4), (q * (D / 2 + 2.4), 4.4), (q * (D / 2 + 2.4), 9.4), (q * (D / 2 - 1), 9.4)]), x, 0), -116, -100)
        m += klocek(x - D / 2, x + D / 2, -116, -112, 4, 9.4)
    m -= suma(walec(2.3, -1, 9, 0, y, n=24) + walec(2.3, 2.3, 4.6, 0, y, r2=4.6, n=32) for y in (-104, 104))
    return [("podajnik|dispenser", m)], m.rotate((90, 0, 0))


@dom(112, "Na filtry stożkowe do rozmiaru 4. Można postawić albo przykręcić.", "For cone filters up to size 4. Stand it up or screw it to the wall.", kam=(-60, 24))
def filtry():
    m = kieszen_wkret(172, 34, 92)
    return [("kieszen|pocket", m - przod(Polygon([(-34, 99), (34, 99), (0, 52)]), -30, -10))]


@dom(113, "Osiem kołków co 27 mm." + WK[0], "Eight pegs, 27 mm apart." + WK[1], kam=(-60, 30))
def miarki():
    m = haki(236, [-94.5 + 27 * i for i in range(8)], 24, 30, 3.4)
    return [("listwa|rail", m)], m.rotate((90, 0, 0))


@dom(114, "Grot przykręcasz do drzwiczek, gniazdo do korpusu szafki. Pociągniesz mocniej i puszcza. Dwa komplety.", "Screw the arrow to the door and the catch to the cabinet. Pull a bit harder and it lets go. Two sets.", kam=(-60, 40), tyl=False, zmiany=ZM)
def zatrzask():
    a = unary_union([box(-15, 0, 15, 4), box(-3, 3, 3, 14), Polygon([(-3, 13), (-6, 17), (0, 25), (6, 17), (3, 13)])])
    b = unary_union([box(-15, 0, 15, 4), LineString([(-10, 3), (-11, 14), (-5.4, 22), (-9.6, 29)]).buffer(1.2), LineString([(10, 3), (11, 14), (5.4, 22), (9.6, 29)]).buffer(1.2)])
    def sr(q, h):
        for x in (-11, 11):
            q -= walec(1.9, -9, 9, n=8).rotate((90, 0, 0)).translate((x, 2, h / 2))
        return q
    a, b = sr(prism(gladko(a, .5), 0, 14), 14), sr(prism(gladko(unary_union([box(-15, 0, 15, 4), affinity.scale(b.intersection(box(-20, 3, 20, 40)), .82, 1, origin=(0, 0))]), .4), 0, 14), 14)
    return wiele("grot|arrow", a, 2) + wiele("gniazdo|catch", b, 2), b + a.rotate((0, 0, 180)).translate((0, 62, 0))


@dom(115, "Na półkę grubości 18 mm (`T`). Karteczkę 58 x 18 mm wsuwasz z boku za ramkę. Cztery sztuki.", "For a shelf 18 mm thick (`T`). Slide a 58 x 18 mm paper label in from the side. You get four.", kam=(-50, 26), tyl=False)
def etykiety():
    T = 18.0
    g = unary_union([box(-1.6, -1.6, 0, T + 1.6), box(-1.6, T, 22, T + 1.6), box(-1.6, -1.6, 22, 0), P(21, T + .1, .8), P(21, -.1, .8), box(-4.0, -1.6, -1, -.2), box(-4.0, -1.6, -2.7, 3.2), box(-4.0, T + .2, -1, T + 1.6), box(-4.0, T - 3.2, -2.7, T + 1.6)])
    m = prism(gladko(g, .2), 0, 60)
    return wiele("ramka|holder", m, 4), suma(stoi(m, 74 * i) for i in range(3))


@dom(116, "Sześć talerzy w pionie, szczeliny po 32 mm. Miejsce na dłonie zostaje z boku.", "Six plates upright in 32 mm slots, with room for your hands at the sides.")
def talerze():
    return [("stojak|rack", przegrody(222, 124, [-104 + 34.6 * i for i in range(7)], 64, 2.6))]


@dom(118, "Dwa haki na wałek do 6 cm średnicy." + WK[0], "Two hooks for a rolling pin up to 6 cm thick." + WK[1], kam=(-50, 24), zmiany=ZM)
def walek():
    m = jot(62, 34, 60, 22)
    return wiele("hak|hook", m, 2), jot_stoi(m) + jot_stoi(m, 150)


@dom(119, "Talerz 15 cm wciska się na trzpień i kręci. Na słoiczki, przyprawy i kremy.", "A 15 cm plate that snaps onto a post and spins. For jars, spices and creams.", kam=(-60, 28), tyl=False)
def obrotnica():
    t = obrot([(5.3, 0), (73, 0), (77, 4), (77, 15), (75.2, 15), (75.2, 5), (72, 2.4), (14, 2.4), (14, 8), (5.3, 8)], 160)
    b = obrot([(0, 0), (39, 0), (41, 2), (41, 5), (38.6, 7.6), (35, 7.6), (32.4, 5), (12, 5), (12, 7.6), (0, 7.6)], 128) + walec(4.9, 7.5, 18.6) + walec(5.7, 16.4, 17.4, r2=5.7) + walec(4.9, 15.6, 16.4, r2=5.7) + walec(5.7, 17.4, 18.6, r2=4.6)
    b -= klocek(-1.1, 1.1, -9, 9, 9, 30) + klocek(-9, 9, -1.1, 1.1, 9, 30)
    return [("talerz|plate", t), ("podstawa|base", b)], b + t.translate((0, 0, 7.8))


@dom(120, "Na woreczki strunowe do 18 cm szerokości, na przykład 15 x 20 cm. Wyciągasz przez szczelinę w wieku.", "For zip bags up to 18 cm wide, such as 15 x 20 cm. Pull them out through the slot in the lid.", kam=(-60, 34), tyl=False)
def woreczki():
    m, v = z_wiekiem(186, 44, 100)
    v -= prism(affinity.scale(P(0, 0, 1), 70, 7), -1, 9)
    return [("pudelko|box", m), ("wieko|lid", v)], m + v.translate((40, 0, 101.3))


@dom(121, "Kieszeń 62 x 22 mm, ostrze wchodzi od góry i nic nie wystaje." + WK[0], "A 62 x 22 mm pocket, the blades go in from above and nothing sticks out." + WK[1], kam=(-56, 24))
def nozyczki():
    return [("kieszen|pocket", kieszen_wkret(66, 26, 92))]


@dom(122, "Pokrywki od pudełek stoją według wielkości: cztery przegrody po 38 mm.", "Box lids stand sorted by size in four 38 mm slots.")
def przykrywki():
    return [("stojak|rack", przegrody(170, 150, [-79, -39.5, 0, 39.5, 79], 104, 2.2))]


@dom(123, "Przykręć za przednią ścianką korpusu tak, żeby ramię wisiało przed tyłem szuflady. Żeby wyjąć szufladę, odchyl ramię. Dwie sztuki.", "Screw it behind the front rail so the arm hangs in front of the back of the drawer. Lift the arm to take the drawer out. You get two.", kam=(-60, 36), tyl=False, zmiany=ZM)
def blokada():
    r = profil(unary_union([P(0, 0, 11), Polygon([(-9, 0), (9, 0), (7, -52), (-7, -52)])]).difference(P(0, 0, 4.4)), 6)
    p = walec(4.1, 0, 6.5) - walec(2.2, -1, 9, n=24)
    p += obrot([(2.2, 0), (9, 0), (9, 1.6), (2.2, 1.6)], 64)
    return wiele("ramie|arm", r, 2) + wiele("tulejka|bushing", p, 2), r.translate((0, 0, 1.7)) + p + r.translate((40, 0, 0)) + p.translate((70, 0, 0))


def _drzwi_drazek(T, dl, oko, L, r=6.6):
    reszta = unary_union([box(-3.4, -dl, 0, 0), P(-3.4 - oko, -dl + 10, r + 4.4), Polygon([(-1, -dl + 26), (-3.4 - oko, -dl + 14), (-3.4 - oko, -dl + 4), (-1, -dl)])]).difference(P(-3.4 - oko, -dl + 10, r + .25))
    h = zawieszka(T, 10, 26, reszta, 16)
    h -= prism(P(-3.4 - oko, -dl + 10, r + .25), -1, 30)
    d = drazek(L, r)
    y = -3.4 - oko
    wid = suma(stoi(h, s * (L / 2 - 20) - 8) for s in (-1, 1)) + d.translate((0, y, -dl + 10 - r * np.cos(np.pi / 8)))
    return wiele("hak|hook", h, 2) + [("drazek|rod", d)], wid


@dom(124, "Na drzwiczki grubości 18 mm (`T`). Drążek przekładasz przez oczka, ściereczka wisi od frontu.", "For cupboard doors 18 mm thick (`T`). Push the rod through the rings, the towel hangs at the front.", kam=(-50, 22), zmiany=ZM)
def sciereczka():
    return _drzwi_drazek(18.0, 62, 24, 236)


@dom(125, "Ćwiartka koła o promieniu 21 cm, wysoka na 7 cm. Wypełnia róg, do którego nic nie pasuje.", "A quarter circle with a 21 cm radius, 7 cm high. It fills the corner where nothing fits.", kam=(-60, 34))
def rog():
    q = Polygon([(0, 0)] + [(210 * np.cos(a), 210 * np.sin(a)) for a in np.linspace(0, np.pi / 2, 60)]).buffer(-14).buffer(14)
    m = pudlo(q, 70, 1.3, 1.2) - prism(siatka(q, 20, 3.4, 1.1, 8), -1, 9)
    k = siatka(box(18, 6, 186, 66), 16, 3, 1.45, 2)
    return [("koszyk|basket", m - przod(k, -9, 5) - bok(k, -9, 5))]


@dom(126, "Kieszeń z odpływem na szczotkę i druciak. Do płytek nad zlewem." + WK[0], "A draining pocket for a brush and a scourer, for the tiles above the sink." + WK[1], kam=(-56, 26))
def szczotka():
    return [("kieszen|pocket", kieszen_wkret(84, 50, 58, dno=False))]


@dom(127, "Cztery butelki do 9 cm średnicy, kołki mają 13 cm. Woda zostaje w tacce.", "Four bottles up to 9 cm wide on 13 cm pegs. The water stays in the tray.", tyl=False)
def bidony():
    g = R(196, 196, 18)
    m = fazowany(g, 0, 11, .8).trim_by_plane((0, 0, -1), -10) - prism(g.buffer(-2, 16), 1.4, 20)
    m += prism(unary_union([LineString([(-99, y), (99, y)]).buffer(.9) for y in range(-84, 85, 14)]).intersection(g.buffer(-8)), 1.3, 7)
    return [("ociekacz|rack", m + suma(walec(10, 1.3, 130, x, y, r2=5) + Manifold.sphere(5, 32).translate((x, y, 129.4)) for x in (-48, 48) for y in (-48, 48)))]


@dom(129, "Do odpływu o średnicy 80 mm (`D`). Zmierz górny rant odpływu.", "For a drain 80 mm across (`D`). Measure the upper rim of yours.", kam=(-60, 40), tyl=False)
def sitko():
    D = 80.0
    m = obrot([(0, 0), (D / 2 - 14, 0), (D / 2 - 3, 13), (D / 2 + 7, 14), (D / 2 + 7, 16), (D / 2 - 4, 15.4), (D / 2 - 15, 1.8), (0, 1.8)], 128)
    dz = [walec(1.9, -1, 9, 7 * i + (3.5 if j % 2 else 0), 6.1 * j, n=6) for i in range(-6, 7) for j in range(-6, 7) if np.hypot(7 * i + (3.5 if j % 2 else 0), 6.1 * j) < D / 2 - 18]
    return [("sitko|strainer", m - suma(dz) + obrot([(0, 0), (5, 0), (3.4, 12), (5, 17), (0, 18)], 32))]


@dom(130, "Dwie butelki i gąbka obok siebie. Żeberka trzymają je nad wodą.", "Two bottles and a sponge side by side. The ribs keep them above the water.", kam=(-60, 34), tyl=False)
def pod_plyn(A=224, B=88, przegroda=True):
    """A x B: wymiar zewnetrzny. Wersja 20 x 10 cm: pod_plyn(200, 100, False)."""
    g = R(A, B, 14)
    m = fazowany(g, 0, 13, .8).trim_by_plane((0, 0, -1), -12) - prism(g.buffer(-1.8, 16), 1.4, 20)
    m += prism(unary_union([LineString([(-140 + 13 * i, -60), (-100 + 13 * i, 60)]).buffer(.9) for i in range(24)]).intersection(g.buffer(-6)), 1.3, 5)
    if przegroda:
        m += klocek(A / 8, A / 8 + 1.6, 1 - B / 2, B / 2 - 1, 1, 11)
    return [("tacka|tray", m)]


@dom(131, "Na tablet do 13 cali. Dwa takie same boki na wcisk w listwach, więc ekran stoi wysoko nad mąką.", "For a tablet up to 13 inches. Two equal sides press onto the bars, so the screen stands well above the flour.", kam=(-60, 22))
def tablet():
    m = pochyly(20, 128, 17, 16, 9)
    b = m.bounding_box()
    lis = prism(gladko(R(150, 12, 2).difference(unary_union([box(q * 60 - 4.6, 1.2, q * 60 + 4.6, 9) for q in (-1, 1)])), .1), 0, 4)
    X = (8.0, b[3] - 20)
    m -= suma(klocek(x, x + 4.3, -1, 1.9, -1, 20) for x in X)
    wid = suma(stoi(m, q * 60 - 4.5) for q in (-1, 1)) + suma(lis.transform(XZ).translate((0, x + 4.15, .8)) for x in X)
    return wiele("bok|side", m, 2) + wiele("listwa|bar", lis, 2), wid


@dom(132, "Na półkę do 18 mm (`T`). Kartkę wciskasz w szczelinę z przodu.", "For a shelf up to 18 mm thick (`T`). Push the paper into the slot at the front.", kam=(-50, 24), zmiany=ZM)
def przepis():
    T = 18.0
    f = unary_union([LineString([(-1, 0), (-9, -8), (-9, -30)]).buffer(1.4), LineString([(-4, 0), (-4, -14), (-6.8, -22), (-4.4, -32)]).buffer(1.2), box(-9, -1, 0, 3)])
    m = prism(gladko(unary_union([box(-3, 0, 0, T + 3), box(-3, T, 34, T + 3), box(-3, -3, 30, 0), P(33, T + .1, 1.1), affinity.translate(f, 0, -1)]), .3), 0, 46)
    return wiele("klips|clip", m, 2), stoi(m) + stoi(m, 70)


@dom(133, "Miejsce na dwie łyżki. Gorącą łyżkę odkładaj na wydruk z PETG, PLA zmięknie.", "Room for two spoons. Print it in PETG for hot spoons, PLA would soften.", kam=(-60, 38), tyl=False)
def pod_lyzke():
    g = affinity.scale(P(0, 0, 1, 64), 62, 46).union(affinity.translate(R(120, 62, 24), 70, 0)).buffer(-6).buffer(6)
    m = Manifold.batch_hull([prism(q, z, z + .1) for q, z in ((affinity.scale(P(0, 0, 1, 64), 56, 40), 0), (affinity.scale(P(0, 0, 1, 64), 62, 46), 15))])
    m = fazowany(gladko(g, 6), 0, 17, 1).trim_by_plane((0, 0, -1), -15) - fazowany(gladko(g, 6).buffer(-2.2), 1.6, 30, 1.2)
    return [("podporka|rest", m - suma(walec(8, -40, 40, n=40).rotate((0, 90, 0)).translate((120, y, 15.5)) for y in (-14, 14)))]


@dom(135, "Na szufladę albo drzwiczki do 20 mm (`T`). Worek przekładasz przez ramkę i wywijasz na zewnątrz.", "For a drawer or door up to 20 mm thick (`T`). Pull the bag through the frame and fold it over the outside.", kam=(-50, 26))
def obierki():
    T = 20.0
    g = R(216, 132, 24)
    r = prism(g.difference(g.buffer(-5)), 0, 12) + prism(affinity.translate(R(176, 8, 1), 0, 63), 0, 12)
    r -= suma(klocek(x - 8.15, x + 8.15, 59.9, 64.1, -1, 20) for x in (-70, 70))
    h = profil(unary_union([box(0, -12, 4, 8), box(0, 4, T + 8, 8), box(T + 4, -20, T + 8, 8), P(T + 4.2, -18, 1)]), 16, .5)
    wid = r + suma(stoi(h, x - 8, 60, 12) for x in (-70, 70))
    return [("ramka|frame", r)] + wiele("hak|hook", h, 2), wid


@dom(136, "Telefon stoi pod kątem 25 stopni, półka trzyma go ponad mokrym blatem.", "The phone leans at 25 degrees and the ledge keeps it above the wet worktop.", kam=(-60, 24), zmiany=ZM)
def mokry_telefon():
    m = pochyly(25, 86, 13, 9, 62)
    return [("podstawka|stand", m)], stoi(m, -31)


@dom(137, "Daszek na ramkę 82 mm (`R_`). Naklejasz na ścianę dookoła gniazdka, które ma już swoją zwykłą ramkę. Chroni przed kroplami, nie zastępuje gniazdka bryzgoszczelnego.", "A roof for an 82 mm frame (`R_`). Tape it to the wall around a socket that already has its own frame. It keeps drops off but does not replace a splash-proof socket.", kam=(-52, 14))
def daszek():
    R_ = 84.0
    b = R_ / 2
    g = R(R_ + 24, R_ + 24, 10)
    m = fazowany(g, 0, 3, .6) - prism(R(R_, R_, 4), -1, 9)
    sc = unary_union([box(-b - 6, b + 2, b + 6, b + 5), box(-b - 6, -b * .2, -b - 3, b + 5), box(b + 3, -b * .2, b + 6, b + 5)])
    w = prism(gladko(sc, .4), 2, 62)
    ciecie = bok(Polygon([(-b, 3), (b + 9, 63), (b + 9, 99), (-b - 40, 99), (-b - 40, 3)]), -99, 99)
    return [("daszek|roof", m + (w - ciecie))], (m + (w - ciecie)).rotate((90, 0, 0))


@dom(138, "Mocny pojedynczy hak z dużą kulką, fartuch nie spada. Dwie sztuki." + WK[0], "A strong single hook with a big ball so the apron stays on. You get two." + WK[1], kam=(-60, 24), zmiany=ZM)
def fartuch():
    k = (walec(9, 0, 8, r2=6.4) + walec(6.4, 0, 34) + Manifold.sphere(10, 48).translate((0, 0, 36))).trim_by_plane((0, 0, 1), -4).rotate((-24, 0, 0)).translate((0, -4, 4)).trim_by_plane((0, 0, 1), 0)
    m = plyta(40, 72) + k
    return wiele("hak|hook", m, 2), m.rotate((90, 0, 0)) + m.rotate((90, 0, 0)).translate((80, 0, 0))


@dom(140, "Zakrętki od 3 do 9 cm: wkładasz je w klin, aż złapią zęby, i kręcisz całym otwieraczem.", "For lids from 3 to 9 cm: push the lid into the wedge until the teeth bite and turn the whole opener.", kam=(-70, 44), tyl=False, zmiany={**TYL, "wall_loops": "6"})
def otwieracz():
    zew = unary_union([Polygon([(-62, 60), (62, 60), (26, -70), (-26, -70)]), box(-15, -150, 15, -60)]).buffer(-8).buffer(16).buffer(-8)
    zew = zew.union(P(0, -150, 15))
    k = []
    for s in (-1, 1):
        a, b = np.array([s * 47.0, 70.0]), np.array([s * 13.0, -52.0])
        n = 34
        for i in range(n):
            p, q = a + (b - a) * i / n, a + (b - a) * (i + 1) / n
            k += [tuple(p), tuple((p + q) / 2 + np.array([s * 2.2, 0]))]
    pr = k[:68] + [(13, -52)]
    le = k[68:] + [(-13, -52)]
    w = Polygon(pr + le[::-1]).buffer(0)
    m = fazowany(zew.difference(w).difference(P(0, -150, 6)), 0, 9, 1)
    return [("otwieracz|opener", m)]


@dom(141, "Na zwykłe zakrętki PET 28 mm. Skrzydełka dają dłuższe ramię niż palce.", "For normal 28 mm PET bottle caps. The wings give you more leverage than fingers.", kam=(-60, 38), tyl=False, zmiany=ZM)
def nakretki():
    g = unary_union([P(0, 0, 20)] + [przes(affinity.scale(P(0, 0, 1), 11, 24), 0, 24, 0) if i == 0 else przes(affinity.scale(P(0, 0, 1), 11, 24), 24 * np.cos(np.radians(90 + 120 * i)), 24 * np.sin(np.radians(90 + 120 * i)), 120 * i) for i in range(3)])
    m = fazowany(gladko(g, 3), 0, 16, 2)
    w = Polygon([((14.75 + (.55 if i % 2 else -.15)) * np.cos(np.pi * i / 60), (14.75 + (.55 if i % 2 else -.15)) * np.sin(np.pi * i / 60)) for i in range(120)])
    return [("otwieracz|opener", m - prism(w, 3, 30) - Manifold.batch_hull([prism(P(0, 0, 15), 14.6, 14.7), prism(P(0, 0, 16.6), 16, 17)]))]


@dom(142, "Cienki koniec wsuwasz pod kółko i podważasz. Ma oczko na klucze.", "Slide the thin end under the ring and lift. It has a keyring hole.", kam=(-60, 40), tyl=False, zmiany=ZM)
def zawleczka():
    g = gladko(unary_union([box(-40, -10, 14, 10), Polygon([(10, -10), (10, 10), (34, 5), (34, -5)]), P(-38, 0, 12)]), 2).difference(P(-40, 0, 3.6))
    m = fazowany(g, 0, 7, 1)
    m -= przod(Polygon([(6, 8), (36, 1.0), (40, 1.0), (40, 20), (6, 20)]), -30, 30)
    return [("podwazacz|lifter", m + suma(klocek(x - .8, x + .8, -7, 7, 6.8, 7.7) for x in (-20, -14, -8, -2)))]


@dom(143, "Rolka taśmy, dwa markery i nożyczki w jednym miejscu, obok zamrażarki." + WK[0], "A roll of tape, two markers and scissors in one spot by the freezer." + WK[1], kam=(-56, 28))
def mrozonki():
    m = kieszen_wkret(150, 46, 62)
    m += klocek(28, 29.4, -22, 21, 1, 60) + klocek(52, 53.4, -22, 21, 1, 60) + klocek(29, 74, -1, .4, 1, 60)
    return [("kieszen|pocket", m)]


@dom(144, "Wciskasz na zwinięty brzeg worka, a datę piszesz markerem na polu. Zmywa się alkoholem. Osiem sztuk.", "Push it onto the rolled edge of the bag and write the date on the tag with a marker. It wipes off with alcohol. You get eight.", kam=(-70, 46), tyl=False)
def mroz_klips():
    g = R(66, 30, 5).difference(unary_union([box(-22, 1.6, 40, 2.6), P(-22, 2.1, 2.2)]))
    g = g.difference(Polygon([(26, 2.1), (40, 8), (40, -4)]))
    m = profil(g, 3, .4)
    return wiele("klips|clip", m, 8), rowno([m] * 8, 74, 4, 38)


@dom(145, "Na wagę grubości do 28 mm (`G`). Zmierz swoją, haki przykręć pod jej dolną krawędzią." + WK[0], "For a scale up to 28 mm thick (`G`). Measure yours and screw the hooks on below its lower edge." + WK[1], kam=(-50, 24))
def waga():
    G = 28.0
    m = jot(G, 26, 48, 30)
    return wiele("hak|hook", m, 2), jot_stoi(m) + jot_stoi(m, 130)


@dom(146, "Cztery nóżki na krótkie wkręty 3,5 mm. Łeb wkręta chowa się w środku.", "Four feet for short 3.5 mm screws. The screw head hides inside.", kam=(-60, 40), tyl=False, zmiany=ZM)
def nozki():
    m = obrot([(2.0, 0), (11, 0), (13, 2), (14.5, 14), (13.5, 15), (4.6, 15), (4.6, 5), (2.0, 5)], 96)
    return wiele("nozka|foot", m, 4), rowno([m] * 4, 40, 2)


def _klapa(w, d, h):
    """Pudelko z klapka na precie: klapka opada sama."""
    g = R(w, d, 10)
    m = pudlo(g, h, 1.5, 1.4)
    yo, zo = d / 2 + 4.4, h - 2.5
    u = P(yo, zo, 4.4, 32).union(Polygon([(d / 2 - 1.4, zo - 15), (d / 2 - 1.4, zo + 2.5), (yo, zo + 4.2), (yo + 3.1, zo - 3.1)])).difference(P(yo, zo, 2.2, 24))
    X = (w / 2 - 26)
    m += suma(bok(u, s * X - 3, s * X + 3) for s in (-1, 1))
    k = fazowany(R(w + 4, d + 4, 12), 0, 2, .5) + prism(R(w - 3.8, d - 3.8, 8).difference(R(w - 6.8, d - 6.8, 7)), 1.9, 5)
    # klapka lezy gora do stolu; zawias po stronie +y
    gz = h + 2.0
    ucho = P(yo, gz - zo, 4.0, 32).union(box(d / 2 - 1, 0, yo + 1.5, 4.0)).difference(P(yo, gz - zo, 2.3, 24)).intersection(box(-999, 0, 999, 99))
    for s in (-1, 1):
        for q in (-1, 1):
            x = s * X + q * 6.4
            k += bok(ucho, x - 2.8, x + 2.8)
    pr = bok(affinity.translate(P(0, 0, 1.95, 24).intersection(box(-9, -1.5, 9, 9)), 0, 1.5), -X - 14, X + 14)
    K = k.rotate((0, 180, 0)).translate((0, 0, gz))
    wid = m + K.translate((0, -yo, -zo)).rotate((-38, 0, 0)).translate((0, yo, zo)) + pr.translate((0, yo, zo - 1.5))
    return [("pudelko|box", m), ("klapka|lid", k), ("pret|rod", pr)], wid


@dom(147, "Na blat do krojenia: 15 x 11 cm, wysoki na 12 cm. Klapka obraca się na pręcie i zamyka się sama.", "For the worktop: 15 x 11 cm, 12 cm high. The lid turns on a rod and falls shut by itself.", kam=(-60, 28))
def resztki():
    return _klapa(150, 108, 120)


@dom(148, "Dwa haki na jednej płytce, na parę rękawic." + WK[0], "Two hooks on one plate, for a pair of oven gloves." + WK[1], kam=(-60, 26), zmiany=ZM)
def rekawice():
    m = haki(150, [-38, 38], 34, 36, 5.4, sruby=[-64, 64])
    return [("listwa|rail", m)], m.rotate((90, 0, 0))


@dom(149, "Naklejasz z tyłu urządzenia i owijasz kabel w ósemkę. Najpierw niech sprzęt całkiem wystygnie, a miejsce ma być chłodne także w czasie pracy.", "Tape it to the back of the appliance and wind the cable in a figure eight. Let the appliance cool first, and pick a spot that stays cool while it runs.", kam=(-60, 34), tyl=False)
def kabel_agd():
    m = fazowany(gladko(R(130, 34, 15), 1), 0, 4, .7)
    m += suma(obrot([(0, 3.9), (12, 3.9), (9, 8), (9, 26), (15, 32), (15, 34), (0, 34)], 64).translate((s * 46, 0, 0)) for s in (-1, 1))
    return [("nawijak|winder", m)]


@dom(150, "Dwie listwy po 24 cm na szparę od 6 do 9 mm (`S`). Przy samej płycie i piekarniku tylko PETG albo ABS: PLA się wygnie.", "Two 24 cm strips for a gap of 6 to 9 mm (`S`). Next to a hob or oven use PETG or ABS only: PLA will warp.", kam=(-60, 30), tyl=False)
def szpara():
    S = 9.0
    g = unary_union([box(-17, 0, 17, 1.8), box(-S / 2 + 1, 1, -S / 2 + 2, 16), box(S / 2 - 2, 1, S / 2 - 1, 16)] + [Polygon([(s * (S / 2 - 1.4), z), (s * (S / 2 + .3), z + 1.6), (s * (S / 2 - 1.4), z + 3)]) for s in (-1, 1) for z in (5, 11)])
    m = bok(g, -120, 120)
    return wiele("listwa|strip", m, 2), m.rotate((180, 0, 0)) + m.rotate((180, 0, 0)).translate((0, 50, 0))


@dom(152, "Zwijasz brzeg torebki i wciskasz go rekinowi w paszczę, do 9 cm szerokości. Trzy sztuki.", "Roll the edge of the bag and push it into the shark's mouth, up to 9 cm wide. You get three.", kam=(-75, 46), tyl=False, zmiany=ZM)
def rekin():
    c = krzywa2([(-62, 10), (-30, 27), (10, 27), (44, 16), (60, 2)], 60)
    g = Polygon(list(c.coords) + [(60, 0), (50, -4), (-10, -14), (-34, -14), (-58, 0)]).union(Polygon([(-4, 24), (14, 48), (22, 24)])).union(Polygon([(-52, 6), (-88, 30), (-78, 6), (-86, -16), (-52, 0)])).union(Polygon([(-14, -10), (-26, -30), (0, -12)]))
    g = gladko(g, 2)
    sz = unary_union([LineString([(-30, 2), (70, 2)]).buffer(.5), P(-30, 2, 3), Polygon([(48, 2), (72, 9), (72, -5)])])
    zeby = unary_union([Polygon([(6 * i, 2.5), (6 * i + 5, 2.5), (6 * i + 2.5, .4)]) for i in range(0, 8)])
    g = g.difference(sz).union(zeby.intersection(box(-99, .9, 99, 3))).difference(P(40, 11, 2))
    m = fazowany(g, 0, 6, .6) - prism(unary_union([LineString([(22 + 3.4 * i, 7), (20 + 3.4 * i, 14)]).buffer(.5) for i in range(-3, 1)]), 5, 9)
    return wiele("rekin|shark", m, 3), rowno([m] * 3, 160, 1, 88)


@dom(153, "Brzeg worka przekładasz od dołu przez tulejkę, wywijasz na gwint i dokręcasz pierścień. Na wierzch zatyczka. Woreczek musi być do 1 kg.", "Pull the edge of the bag through the collar from below, fold it over the thread and screw the ring down. The cap goes on top. For bags up to 1 kg.", kam=(-60, 34), tyl=False, zmiany=ZM)
def dziubek():
    lead, r = 5.0, 21.0
    f = P(.9, 0, r, 96)
    t = (skret(f, 16, 360 * 16 / lead, co=.25) + obrot([(0, 0), (27, 0), (27, 2.4), (22, 4), (0, 4)], 96)) + walec(r - 1.6, 0, 18, n=96)
    t -= walec(17.4, -1, 30, n=96)
    p = fazowany(fala(28, .8, 24), 0, 12, 1) - skret(f.buffer(.42), 14, 360 * 14 / lead, co=.25).translate((0, 0, -1))
    z = obrot([(0, 0), (21, 0), (22.5, 1.5), (22.5, 4), (17.25, 4), (17.0, 11), (15.4, 11), (15.4, 2), (0, 2)], 96)
    return [("tulejka|collar", t), ("pierscien|ring", p), ("zatyczka|cap", z)], t + p.translate((0, 0, 4.6)) + z.rotate((180, 0, 0)).translate((0, 0, 30))


@dom(154, "Szeroki lejek 14 cm i osobna końcówka na wcisk: wąska do butelek, a bez niej otwór 34 mm do słoików. Do szuflady końcówkę chowasz w środku.", "A wide 14 cm funnel with a separate push-on tip: narrow for bottles, or a 34 mm opening for jars without it. The tip hides inside for storage.", kam=(-60, 24), tyl=False)
def lejek():
    a = obrot([(70, 0), (71.6, 0), (71.6, 3), (19, 58), (19, 76), (17.2, 76), (17.2, 57), (69.4, 2)], 160)
    b = obrot([(19.25, 0), (21, 0), (21, 16), (8, 32), (7, 62), (5.6, 62), (6.6, 31.4), (19.25, 15.4)], 96)
    return [("lejek|funnel", a), ("koncowka|tip", b)], a.rotate((180, 0, 0)).translate((0, 0, 124)) + b.rotate((180, 0, 0)).translate((0, 0, 62))


@dom(155, "Suchy makaron spaghetti: około 80, 160 i 240 g.", "Dry spaghetti: about 80, 160 and 240 g.", kam=(-80, 50), tyl=False)
def makaron():
    D = [(-58, 21.5), (-12, 30.5), (48, 37.5)]
    g = gladko(unary_union([P(x, 0, d / 2 + 8) for x, d in D] + [box(-58, -10, 48, 10), Polygon([(34, 22), (32, 44), (48, 27)]), Polygon([(62, 22), (64, 44), (48, 27)])]), 3)
    m = profil(g.difference(unary_union([P(x, 0, d / 2, 64) for x, d in D])), 4, .8)
    return [("miarka|measure", m - suma(prism(przes(affinity.translate(napis(str(i + 1), 6), 0, -3), x, d / 2 + 4.1 if i < 2 else -d / 2 - 4.1), 3.4, 9) for i, (x, d) in enumerate(D)))]


@dom(157, "Dziesięć jajek. Nowe wkładaj z tyłu, a bierz z przodu.", "Ten eggs. Put new ones at the back and take them from the front.", kam=(-60, 34), tyl=False)
def jajka():
    g = R(238, 98, 10)
    m = fazowany(g, 0, 40, .8) - prism(g.buffer(-1.6), 2.2, 60)
    m -= suma(walec(18.6, -1, 9, x, y, n=64) for x in (-92, -46, 0, 46, 92) for y in (-23, 23))
    q = siatka(box(-110, 10, 110, 34), 14, 2.8, 1.1, 2)
    m -= przod(q, -99, 99)
    return [("stojak|rack", m)], m.rotate((180, 0, 0)).translate((0, 0, 40))


@dom(158, "Obracasz strzałkę na dzień miesiąca, w którym otworzyłeś karton. Klips wchodzi na brzeg albo zakrętkę. Trzy sztuki.", "Turn the arrow to the day of the month you opened the carton. The clip slides onto the edge. You get three.", kam=(-75, 46), tyl=False)
def otwarte():
    t, d = obrotowe(13, 4.0)
    g = P(0, 0, 30, 96).union(box(-11, -52, 11, -20)).buffer(-2).buffer(2)
    m = fazowany(g, 0, 4, .5) - d - prism(unary_union([box(-8.4, -60, -7.4, -30), box(7.4, -60, 8.4, -30)]), -1, 9)
    m -= suma(prism(affinity.translate(affinity.translate(napis(str(i + 1), 4.2), 0, -2.1), (24.4 if i % 2 else 18.6) * np.sin(2 * np.pi * i / 31), (24.4 if i % 2 else 18.6) * np.cos(2 * np.pi * i / 31)), 3.4, 9) for i in range(31))
    t -= prism(Polygon([(-3, -9), (3, -9), (2, 3), (5, 3), (0, 11.4), (-5, 3), (-2, 3)]), 3.2, 9)
    return [(f"tarcza_{i + 1}|dial_{i + 1}", m + t, 2) for i in range(3)], rowno([m + t] * 3, 72, 3)


@dom(159, "Trzy butelki do 66 mm średnicy, stoją na zakrętkach.", "Three bottles up to 66 mm wide, standing on their caps.", kam=(-60, 28), tyl=False)
def sosy():
    return [("stojak|stand", kubki(3, 33.4, 58))]


@dom(160, "Zwijasz tubkę od końca i wsuwasz w szczelinę. Trzy sztuki, do 6 cm szerokości.", "Roll the tube up from the end and slide it into the slot. You get three, up to 6 cm wide.", kam=(-70, 46), tyl=False, zmiany=ZM)
def tubka():
    g = gladko(R(86, 22, 10), 1).difference(unary_union([box(-32, -.6, 60, .6), P(-32, 0, 3.2), Polygon([(34, 0), (60, 9), (60, -9)])]))
    g = g.union(unary_union([P(-18 + 14 * i, 1.5 if i % 2 else -1.5, 1.3) for i in range(4)]))
    m = profil(g, 12, 1)
    return wiele("klips|clip", m, 3), rowno([m] * 3, 100, 1, 32)


@dom(161, "Kosz 20 x 14 cm z kratki z wycięciem z przodu. Cebula i czosnek nie pleśnieją, bo mają powietrze.", "A 20 x 14 cm lattice bin with a cut-out at the front. Onions and garlic get air and don't go mouldy.", kam=(-60, 28), tyl=False)
def cebula():
    m = kosz(200, 140, 120, 14, 1.3, 1.2, 15, 3)
    w = gladko(Polygon([(-64, 130), (-50, 62), (50, 62), (64, 130)]), 6)
    ram = w.buffer(4).difference(w).intersection(box(-99, 0, 99, 120))
    return [("kosz|bin", m - przod(w, -80, -60) + przod(ram, -70, -68.7))]


@dom(163, "Jedna ścianka wchodzi pod torbę, druga ją podpiera. Dwie sztuki, po jednej z każdej strony.", "One wall slides under the bag and the other props it up. You get two, one for each side.", kam=(-50, 24), tyl=False)
def stoper():
    g = unary_union([box(0, 0, 118, 2.4), box(0, 0, 2.6, 104), LineString([(1, 60), (44, 1)]).buffer(1.3)])
    m = prism(gladko(g, .8), 0, 76)
    dz = siatka(box(52, 0, 116, 76), 17, 3.6, 1.2, 7)
    m -= prism(dz, -9, 9).transform(np.array([[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0]], float))
    return wiele("stoper|stopper", m, 2), stoi(m) + stoi(m).mirror((0, 1, 0)).translate((0, 210, 0))


@dom(164, "Dwanaście rzeczy. Suwak w prawo znaczy kup. Suwaki drukują się od razu na miejscu, za pierwszym razem poruszaj nimi delikatnie.", "Twelve things. Slider to the right means buy. The sliders print in place, so move them gently the first time.", kam=(-80, 46), tyl=False)
def lista(en=False):
    T = "MILK BREAD BUTTER EGGS CHEESE WATER FRUIT PASTA RICE COFFEE SOAP PAPER".split() if en else "MLEKO CHLEB MASŁO JAJKA SER WODA OWOCE MAKARON RYŻ KAWA MYDŁO PAPIER".split()
    m, n = suwaki(T)
    return [("lista|list", m, n)]


@dom(165, "Dwie podpórki z trzema dołkami na butelki do 80 mm. Jedna z przodu, druga z tyłu półki.", "Two supports with three dips for bottles up to 80 mm. One at the front of the shelf, one at the back.", kam=(-60, 24), tyl=False)
def bidony_lodowka():
    g = box(-119, 0, 119, 21).difference(unary_union([P(79 * i, 44, 40, 96) for i in (-1, 0, 1)]))
    g = g.difference(unary_union([gladko(Polygon([(39.5 * s - 13, 3), (39.5 * s + 13, 3), (39.5 * s, 15.6)]), 1) for s in (-1, 1)]))
    m = profil(g, 26, .8)
    return wiele("podporka|cradle", m, 2), m.transform(XZ) + m.transform(XZ).translate((0, 120, 0))


@dom(166, "Dziesięć przegródek po 21 mm na saszetki do 95 mm szerokości.", "Ten 21 mm compartments for sachets up to 95 mm wide.", kam=(-60, 32), tyl=False)
def saszetki():
    return [("pudelko|box", przegrodki(232, 98, 62, 10, 1, krata=False))]


@dom(167, "Trzy komory z wysuwanym wiekiem, 15 x 9 cm.", "Three compartments with a sliding lid, 15 x 9 cm.", kam=(-60, 34), tyl=False)
def gumki():
    m, v = z_wiekiem(150, 88, 34)
    m += klocek(-24, -22.8, -44.5, 44.5, 1, 34) + klocek(-23, 75.5, -.6, .6, 1, 34)
    return [("pudelko|box", m), ("wieko|lid", v)], m + v.translate((52, 0, 35.4))


@dom(168, "Na karton litrowy 70 x 70 mm (`A`). Wsuwasz od dołu do połowy wysokości.", "For a one litre carton, 70 x 70 mm (`A`). Slide it on from below to half height.", kam=(-60, 26), zmiany=ZM, tyl=False)
def karton():
    A = 71.0
    u = gladko(LineString([(A / 2 + 1, 24), (A / 2 + 40, 24), (A / 2 + 44, 0), (A / 2 + 40, -24), (A / 2 + 1, -24)]).buffer(6), 3)
    g = R(A + 6, A + 6, 5).union(u).difference(R(A, A, 3))
    return [("uchwyt|handle", fazowany(g, 0, 30, 1.4))]


@dom(169, "Dwie przykrywki: na puszkę 73 mm i 99 mm. Zmierz swoją: przykrywka ma w środku o 1 mm więcej niż puszka.", "Two covers, for 73 mm and 99 mm cans. Measure yours: the cover is 1 mm wider inside than the can.", kam=(-60, 34), tyl=False)
def przykrywka():
    f = lambda d: obrot([(0, 0), (d / 2 + 1, 0), (d / 2 + 2.4, 1.4), (d / 2 + 2.4, 12), (d / 2 + .9, 12), (d / 2 + .2, 10.6), (d / 2 + .9, 9), (d / 2 + .5, 2), (0, 2)], 128)
    a, b = f(73), f(99)
    return [("mala|small", a), ("duza|large", b)], a.rotate((180, 0, 0)).translate((0, 0, 12)) + b.translate((110, 0, 0))


@dom(170, "Osiem różnych znaczków na ucho kubka do 12 mm. Kolor nie jest potrzebny, liczy się kształt.", "Eight different shapes for a mug handle up to 12 mm. No colour needed, the shape does the job.", kam=(-80, 50), tyl=False)
def znaczki():
    out = []
    for i, z in enumerate("♥★♠♣☀☂☺♞"):
        s = symbol(z, 24)
        s = Polygon(s.convex_hull.exterior).buffer(2.4) if z in "☀☂☺♞" else s.buffer(1.2)
        g = s.union(P(21, 0, 9.4)).union(box(0, -4, 20, 4)).difference(P(21, 0, 6.1)).difference(Polygon([(21, 0), (44, -12), (44, 12)]))
        m = profil(gladko(g, .8), 4, .6)
        if z in "☀☂☺♞":
            m -= prism(symbol(z, 20), 3, 9)
        out.append((f"znacznik_{i + 1}|marker_{i + 1}", m))
    return out, rowno([m for _, m in out], 58, 4, 42)


@dom(171, "Szeroka na 13 cm. Cienka krawędź idzie płasko po blacie. Do ciasta na jeden raz, potem umyj ręcznie w letniej wodzie.", "13 cm wide. The thin edge runs flat on the worktop. Wash it by hand in lukewarm water.", kam=(-60, 36), tyl=False)
def skrobaczka():
    m = fazowany(R(130, 92, 6), 0, 3, .4) - bok(Polygon([(-60, 1), (-46, .7), (-20, 3.01), (-20, 9), (-60, 9)]), -99, 99)
    return [("skrobaczka|scraper", m + fazowany(affinity.translate(R(130, 18, 8), 0, 37), 0, 12, 3) - suma(walec(1.2, -70, 70, n=12).rotate((0, 90, 0)).translate((0, 32 + 5 * i, 12.3)) for i in range(3)))]


@dom(172, "Cztery wzory. Połóż na cieście folię spożywczą i dociśnij stempel przez nią: wydruk nie dotyka jedzenia.", "Four patterns. Lay cling film over the dough and press the stamp through it, so the print never touches the food.", kam=(-60, 34), tyl=False)
def stemple():
    out = []
    for i, w in enumerate(("slonecznik", "stokrotka", "wisnia", "roza")):
        m = fazowany(P(0, 0, 27, 96), 0, 6, .8) + obrot([(0, 5.9), (13, 5.9), (8, 14), (12, 24), (10, 28), (0, 28)], 64)
        wz = plaski(KWIATY[w](24), 1.6)
        out.append((f"stempel_{i + 1}|stamp_{i + 1}", m - prism(P(0, 0, 25.4, 96).difference(wz.buffer(0)).buffer(-.3).buffer(.3), -1, 1.6)))
    return out, rowno([m for _, m in out], 64, 2) + out[0][1].rotate((180, 0, 0)).translate((-70, 0, 28))


@dom(173, "Trzy rozmiary, jeden w drugim: 45, 70 i 95 mm. Myj ręcznie zaraz po użyciu, a jak zostają rysy z resztkami, wydrukuj nową.", "Three nested sizes: 45, 70 and 95 mm. Wash by hand right after use and print a new one once scratches trap dough.", kam=(-70, 46), tyl=False)
def foremki():
    g0 = gladko(unary_union([affinity.scale(P(0, 0, 1, 48), 30, 26), Polygon([(-29, 8), (-26, 40), (-6, 24)]), Polygon([(29, 8), (26, 40), (6, 24)])]), 2.4)
    out = []
    for i, k in enumerate((.72, 1.12, 1.54)):
        g = affinity.scale(g0, k, k, origin=(0, 0))
        out.append((f"foremka_{i + 1}|cutter_{i + 1}", prism(g.buffer(3.2).difference(g), 0, 2.4) + prism(g.buffer(1.3).difference(g), 0, 8) + prism(g.buffer(.45).difference(g), 0, 15)))
    return out, suma(m for _, m in out)


@dom(174, "Filiżanka do 8 cm i dwa ciastka na jednym talerzyku.", "A cup up to 8 cm wide and two cookies on one small plate.", kam=(-60, 36), tyl=False)
def filizanka():
    g = gladko(P(-42, 0, 50, 96).union(P(38, 0, 46, 96)), 10)
    m = fazowany(g, 0, 14, 1).trim_by_plane((0, 0, -1), -10) - prism(g.buffer(-1.8), 1.8, 30)
    return [("talerzyk|plate", m + prism(P(-42, 0, 43, 96).difference(P(-42, 0, 41.4, 96)).difference(box(-9, -99, 99, 99)), 1.7, 5))]


@dom(175, "Siedem dni i czternaście tabliczek z obiadami. Inne nazwy wpiszesz w pliku, na liście `O`.", "Seven days and fourteen meal tiles. Put your own names in the list `O` in the source.", kam=(-80, 50), tyl=False)
def obiady(en=False):
    D = "MON TUE WED THU FRI SAT SUN".split() if en else "PN WT ŚR CZ PT SB ND".split()
    O = "SOUP|PASTA|PIZZA|FISH|RICE|SALAD|CURRY|TACOS|BURGERS|DUMPLINGS|OMELETTE|LEFTOVERS|TAKEAWAY|SURPRISE".split("|") if en else "ZUPA|MAKARON|PIZZA|RYBA|RYŻ|SAŁATKA|KURCZAK|PIEROGI|KOTLETY|NALEŚNIKI|OMLET|RESZTKI|NA WYNOS|NIESPODZIANKA".split("|")
    m = fazowany(R(112, 150, 8), 0, 5, .6)
    out = []
    for i, d in enumerate(D):
        y = 62 - 20.6 * i
        m -= prism(affinity.translate(napis(d, 9), -40, y - 4.5), 4.3, 9) + prism(affinity.translate(R(70.4, 16.4, 2), 16, y), 2.4, 9) + prism(P(48, y, 6), 2.4, 9)
    for i, t in enumerate(O):
        n = affinity.translate(napis(t, 8), 0, -4)
        k = min(1, 62 / (n.bounds[2] - n.bounds[0]))
        out.append((f"tabliczka_{i + 1}|tile_{i + 1}", fazowany(R(69.8, 15.8, 2), 0, 3.4, .4) - prism(affinity.scale(n, k, k, origin=(0, 0)), 2.8, 9)))
    wid = m + suma(out[i][1].translate((16, 62 - 20.6 * i, 2.5)) for i in range(7)) + suma(out[7 + i][1].translate((104, 62 - 20.6 * i, 0)) for i in range(7))
    return [("tablica|board", m)] + out, wid
