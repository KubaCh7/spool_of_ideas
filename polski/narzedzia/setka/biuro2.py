"""Domowe biuro i zwierzaki: 552-600."""
from .domowe import *  # noqa: F403
from .salon import _kot

ZM = {**TYL, "wall_loops": "4"}
MOC = {**TYL, "wall_loops": "6", "sparse_infill_density": "25%"}
LEKKI = {**TYL, "wall_loops": "3", "sparse_infill_density": "8%"}
WK = (" Przykręcasz na wkręty 4 mm albo naklejasz na mocną taśmę dwustronną.", " Fix it with 4 mm screws or strong double-sided tape.")
LAPA = lambda k=1.0: affinity.scale(unary_union([affinity.scale(P(0, -5, 1, 32), 10, 8, origin=(0, -5)), *[P(x, y, 4.3, 24) for x, y in ((-12.4, 4), (-4.8, 10.4), (4.8, 10.4), (12.4, 4))]]), k, k, origin=(0, 0))


@dom(552, "Sześć przegród na teczki A4, od niższych z przodu do wyższych z tyłu.", "Six slots for A4 folders, low at the front and higher at the back.", kam=(-52, 24))
def teczki():
    g = R(236, 150, 8)
    m = prism(g.difference(siatka(g, 22, 5, 1.1, 8)), 0, 2.4)
    for i in range(7):
        y = -70 + 23.4 * i
        h = 60 + 14 * i
        q = gladko(box(-112, 0, 112, h), 12).union(box(-112, 0, 112, 12))
        m += przod(q.difference(siatka(q, 40, 8, 1.2, 12)), y - 1.0, y + 1.0)
    return [("stojak|sorter", m)]


@dom(553, "Dwanaście przegródek na miesiące i szczelina w wieku na bieżące paragony, 21 x 10 cm.", "Twelve monthly compartments and a slot in the lid for new receipts, 21 x 10 cm.", kam=(-58, 32), tyl=False)
def paragony():
    m, v = z_wiekiem(210, 92, 82)
    m += suma(klocek(-105 + 17.5 * i - .5, -105 + 17.5 * i + .5, -46.5, 46.5, .6, 74) for i in range(1, 12))
    v -= prism(R(100, 5, 2.4), -1, 9)
    return [("pudelko|box", m), ("wieko|lid", v)], m + v.translate((70, 0, 83.4))


@dom(554, "Osiem pieczątek do 38 mm szerokości rączki. Talerz wciska się na trzpień i kręci.", "Eight stamps with grips up to 38 mm wide. The plate snaps onto the post and spins.", kam=(-60, 24), tyl=False)
def pieczatki():
    t = P(0, 0, 70, 128).difference(unary_union([przes(box(44, -5.5, 90, 5.5).union(P(46, 0, 5.5)), 0, 0, 45 * i) for i in range(8)])).difference(P(0, 0, 5.4))
    t = fazowany(gladko(t, 1), 0, 5, .8) + obrot([(5.4, 4.9), (12, 4.9), (10, 12), (5.4, 12)], 64)
    b = obrot([(0, 0), (46, 0), (48, 2), (48, 5), (16, 9), (11, 60), (0, 60)], 128) + walec(4.9, 59.9, 74, n=48) + walec(5.0, 72.4, 73.4, r2=5.9) + walec(5.9, 73.4, 75, r2=4.8) - klocek(-.9, .9, -9, 9, 64, 90)
    return [("talerz|plate", t), ("podstawa|base", b)], b + t.translate((0, 0, 60.2))


@dom(555, "Na karteczki 76 x 76 mm (`A`) i dwa długopisy.", "For 76 x 76 mm notes (`A`) and two pens.", kam=(-60, 34), tyl=False)
def karteczki():
    A = 77.5
    m = fazowany(R(A + 30, A + 5, 6), 0, 26, 1) - klocek(-A / 2 - 12.4, A / 2 - 12.4, -A / 2, A / 2, 2, 40) - klocek(-32, 8, -60, -30, 8, 40)
    m -= suma(walec(6.2, 3, 40, A / 2 + 1.2, y) for y in (-18, 18))
    return [("podajnik|dispenser", m)]


@dom(557, "Trzy rodzaje po około 30 wizytówek (85 x 55 mm).", "Three kinds, about 30 cards each (85 x 55 mm).", kam=(-60, 26), zmiany=LEKKI)
def wizytowki():
    g = gladko(Polygon([(-46, 0), (46, 0), (46, 52), (18, 52), (18, 34), (-12, 34), (-12, 16), (-46, 16)]), 1.4)
    m = bok(g, -52, 52)
    for y, z in ((-29, 16), (3, 34), (32, 52)):
        m -= klocek(-44, 44, -5.5, 5.5, 0, 60).rotate((-14, 0, 0)).translate((0, y, z - 12))
    return [("stojak|stand", m)]


@dom(558, "Dwa magnesy 10 x 3 mm wciskasz od spodu rantu: spinacze ustawiają się dookoła krawędzi.", "Press two 10 x 3 mm magnets in under the rim: the clips gather around the edge.", kam=(-60, 34), tyl=False)
def spinacze():
    m = obrot([(0, 0), (31, 0), (33, 2), (33, 50), (31, 52), (24, 52), (24, 50), (26.4, 46), (26.4, 6), (22, 2.4), (0, 2.4)], 96)
    m -= suma(walec(5.1, 0, 3.4, n=8).rotate((0, 90, 0)).translate((29.7, 0, 42)).rotate((0, 0, 180 * i)) for i in range(2))
    return [("kubek|cup", m)]


@dom(559, "Nad wodą dziesięć procent, pod wodą reszta, jak w naturze. W środku jest pusto: wsyp piasek albo śrubki przez otwór w dnie i zaklej taśmą.", "Ten percent above the water, the rest below, like the real thing. It is hollow: fill it with sand or bolts through the hole in the bottom and tape it shut.", kam=(-60, 14), tyl=False)
def gora_lodowa():
    q = np.random.default_rng(21)
    a = np.linspace(0, 2 * np.pi, 11, endpoint=False)
    f = lambda k: Manifold.hull_points(np.array([(k * r * np.cos(x + s) * q0, k * r * np.sin(x + s) * q0, z) for (r, z, s), row in zip(PK, Q) for x, q0 in zip(a, row)] + [(6 * k, 2, 118)]))
    PK = [(20, 0, 0), (38, 24, .2), (45, 52, .1), (39, 78, .3)]
    Q = [q.uniform(.86, 1.1, 11) for _ in PK]
    dol = f(1)
    cz = Manifold.hull_points(np.array([(26 * np.cos(x) * k, 24 * np.sin(x) * k, 81) for x, k in zip(a, q.uniform(.8, 1.1, 11))] + [(-7, 4, 126), (8, -3, 112), (4, 9, 104)]))
    m = dol.trim_by_plane((0, 0, -1), -81) + (obrot([(0, 68), (34, 68), (47, 81), (47, 83), (0, 83)], 48)) + cz.trim_by_plane((0, 0, 1), 82)
    wew = Manifold.hull_points(np.array([(r * .8 * np.cos(x), r * .8 * np.sin(x), z) for r, z in ((13, 3), (32, 24), (37, 50), (22, 64), (3, 74)) for x in a]))
    return [("gora|iceberg", glowna(m - wew - walec(6, -1, 6)))]


@dom(560, "Długość 20 cm. Krawędź jest tępa dla palców, a papier rozcina.", "20 cm long. The edge is blunt for fingers but opens paper.", kam=(-72, 38), tyl=False, zmiany=MOC)
def listy_noz():
    g = gladko(unary_union([Polygon([(-20, -9), (-20, 9), (74, 7), (104, 0), (74, -7)]), affinity.translate(R(84, 18, 8), -58, 0)]), 2)
    m = fazowany(g, 0, 5, .8)
    m -= suma(Manifold.batch_hull([klocek(-14, 130, s * .6 if s > 0 else -40, 40 if s > 0 else -.6, 5, 6), klocek(-14, 130, s * 9.4 if s > 0 else -40, 40 if s > 0 else -9.4, .8, 6)]) for s in (-1, 1))
    return [("nozyk|opener", m - walec(3, -1, 9, -92, 0) - prism(LAPA(.42), 4.2, 9).translate((-58, 0, 0)))]


@dom(561, "Sześć zakładek z numerami. Wkładasz między kartki, dwa otwory pasują do segregatora (80 mm).", "Six numbered tabs. They slot between the pages and the two holes fit a ring binder (80 mm).", kam=(-75, 46), tyl=False)
def segregator():
    out = []
    for i in range(6):
        g = box(0, -52, 22, 52).union(box(20, 34 - 17 * i, 36, 50 - 17 * i)).difference(unary_union([P(9, y, 3) for y in (-40, 40)]))
        m = prism(gladko(g, 1.6), 0, .8) + prism(affinity.translate(zmiesc(str(i + 1), 9, 11), 28, 42 - 17 * i), .75, 1.4)
        out.append((f"zakladka_{i + 1}|tab_{i + 1}", m))
    return out, rowno([m for _, m in out], 44, 6)


@dom(562, "Wciskasz kółko w oprawę i naklejasz ją na grzbiet segregatora mocną taśmą. Dwie sztuki.", "Press the ring into the mount and stick it to the spine of the binder with strong tape. You get two.", kam=(-55, 30), tyl=False, zmiany=ZM)
def segr_raczka():
    u = profil(P(0, 0, 13).difference(P(0, 0, 9)).union(box(-9, -17, 9, -9)).difference(P(0, 0, 9)), 6, 1)
    b = fazowany(P(0, 0, 17, 64), 0, 6, .8) - klocek(-9.12, 9.12, -3.12, 3.12, 1.6, 9)
    return wiele("kolko|ring", u, 2) + wiele("oprawa|front", b, 2), b + u.rotate((90, 0, 0)).translate((0, 3, 18.6))


@dom(564, "Na tablicę stalową: dwa magnesy 20 x 3 mm w plecach. Trzy markery i gąbka 10 x 5 cm.", "For a steel whiteboard: two 20 x 3 mm magnets in the back. Three markers and a 10 x 5 cm eraser.", kam=(-56, 26))
def markery():
    m = pudlo(R(170, 52, 6), 62, 1.6, 1.6) + klocek(24, 25.4, -25, 25, 1, 60) + suma(klocek(25, 84, y, y + 1.2, 1, 60) for y in (-9, 8))
    m += klocek(-82, 82, 24, 28.6, 0, 62)
    m -= suma(walec(10.15, 0, 9, n=8).rotate((-90, 0, 0)).translate((x, 25.5, 36)) for x in (-56, 56))
    m -= przod(siatka(box(-76, 8, 16, 56), 16, 3, 1.4, 2), -40, -20)
    return [("polka|caddy", m)]


@dom(565, "Dwadzieścia sześć liter 3 cm z gniazdem na magnes 8 x 3 mm. Wydrukuj tylko te, których potrzebujesz. Małe magnesy trzymaj z dala od małych dzieci: połknięte są bardzo groźne.", "Twenty-six 3 cm letters with a seat for an 8 x 3 mm magnet. Print only the ones you need. Keep small magnets away from small children: swallowing them is very dangerous.", kam=(-80, 52), tyl=False)
def litery():
    out = []
    for z in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
        g = affinity.translate(napis(z, 28), 0, -14).buffer(1.4)
        b = g.bounds
        pt = max((P(x, y, 5.3) for x in np.arange(b[0] + 4, b[2] - 3, 1.5) for y in np.arange(-9, 9.5, 1.5)), key=lambda p: g.intersection(p).area)
        g = g.union(pt)
        c = pt.centroid
        out.append((f"litera_{z}|letter_{z}", fazowany(g, 0, 5.6, .8) - walec(4.1, -1, 3.2, c.x, c.y, n=32)))
    return out, rowno([m for _, m in out], 38, 7, 40)


@dom(566, "Nożyczki, klej w sztyfcie i linijka do 45 mm, a z tyłu szczelina na kartkę.", "Scissors, a glue stick and a ruler up to 45 mm wide, plus a slot for paper at the back.", kam=(-60, 28), tyl=False, zmiany=LEKKI)
def klocek_plast():
    m = fazowany(R(136, 74, 10), 0, 48, 1.6)
    m -= prism(R(34, 13, 4), 5, 60).translate((-44, -12, 0)) + walec(14.5, 5, 60, 4, -12, n=64) + klocek(28, 62, -20, -4, 5, 60) + klocek(-61, 61, 21, 25, 14, 60) + klocek(-61, -13, 9, 13, 5, 60)
    return [("stojak|holder", m)]


@dom(567, "Cztery tusze do 40 mm szerokości. Numer na froncie pokazuje, który jest następny.", "Four cartridges up to 40 mm wide. A number on the front shows which one is next.", kam=(-60, 28))
def tusze():
    m = pudlo(R(182, 92, 6), 52, 1.6, 1.6) + suma(klocek(-91 + 45.5 * i - .7, -91 + 45.5 * i + .7, -45, 45, 1, 50) for i in (1, 2, 3))
    m -= suma(przod(gladko(box(-91 + 45.5 * i + 8, 22, -91 + 45.5 * i + 37.5, 70), 6), -60, -40) for i in range(4))
    return [("stojak|rack", m - suma(przod(affinity.translate(zmiesc(str(i + 1), 11, 20), -91 + 45.5 * i + 22.7, 12), -50, -45.3) for i in range(4)))]


@dom(568, "Długość 23 cm. Dociskasz listwę dłonią, nożyk idzie w rowku i nie ucieka na palce. Tnij na macie.", "23 cm long. Press the bar down, the knife runs in the groove and stays away from your fingers. Cut on a mat.", kam=(-62, 34), tyl=False, zmiany=MOC)
def ciecie():
    g = Polygon([(-26, 0), (26, 0), (26, 3), (14, 3), (8, 14), (-26, 14)])
    g = gladko(g, .8).difference(Polygon([(19.4, -1), (20.6, -1), (20.6, 9), (19.4, 9)]))
    m = bok(g, -115, 115)
    m += klocek(-115, -109, 18, 22, 0, 3) + klocek(109, 115, 18, 22, 0, 3)
    return [("prowadnica|guide", m - suma(klocek(x - .3, x + .3, 21, 26, 2.4, 9) for x in range(-100, 101, 10)))]


@dom(569, "Na dziurkacz do 14 cm szerokości. Kartkę A4 dosuwasz do progu, a środek wypada zawsze w 148,5 mm.", "For punches up to 14 cm wide. Slide an A4 sheet to the stop and the centre always lands at 148.5 mm.", kam=(-70, 40), tyl=False)
def dziurkacz():
    m = fazowany(gladko(box(0, -30, 232, 30), 4), 0, 3, .4) + klocek(0, 5, -30, 30, 0, 12) + klocek(5, 232, 26, 30, 0, 10)
    m -= prism(box(148.5 - .4, -30, 148.5 + .4, 20).union(unary_union([box(148.5 + s * 40 - .3, -30, 148.5 + s * 40 + .3, 6) for s in (-1, 1)])), 2.4, 9) + prism(affinity.translate(zmiesc("A4", 12, 30), 40, 0), 2.3, 9)
    return [("szablon|guide", m)]


@dom(570, "Dwie tarcze: na zewnątrz cena od 10 do 200, a w okienkach cena po rabacie 20, 30 i 50 procent.", "Two dials: prices from 10 to 200 outside, and the window shows the price after a 20, 30 and 50 percent discount.", kam=(-75, 48), tyl=False)
def procenty():
    C = list(range(10, 210, 10))
    n = len(C)
    a = fazowany(P(0, 0, 60, 128), 0, 3, .4)
    t = []
    for i, c in enumerate(C):
        q = -2 * np.pi * i / n
        for r, v, h in ((54.4, c, 5.6), (42.6, c * .8, 4.6), (34, c * .7, 4.0), (25.6, c * .5, 3.4)):
            s_ = f"{v:.0f}"
            t.append(przes(zmiesc(s_, h, 2 * np.pi * r / n * .86), r * np.sin(-q), r * np.cos(-q), np.degrees(q)))
    a = a - prism(unary_union(t), 2.3, 9) - walec(3.2, -1, 9)
    ok = unary_union([box(-6.4, 38.6, 6.4, 46.6), box(-5.4, 30.6, 5.4, 37.2), box(-4.6, 22.6, 4.6, 29)])
    b = fazowany(P(0, 0, 49, 128).union(Polygon([(-5, 46), (5, 46), (0, 51.6)])), 0, 2.4, .4) - prism(ok, -1, 9) - walec(3.2, -1, 9)
    b -= prism(unary_union([affinity.translate(zmiesc(x, 5, 16), 16.5, y) for x, y in (("-20%", 42.6 - 1), ("-30%", 33.8), ("-50%", 25.6))]), 1.7, 9)
    k = walec(5.6, 0, 1.6) + walec(3.0, 1.5, 9, n=48) - klocek(-.6, .6, -9, 9, 4, 20) + walec(3.0, 7.4, 8.0, r2=3.6) + walec(3.6, 8.0, 9, r2=2.8) - klocek(-.6, .6, -9, 9, 4, 20)
    return [("tarcza|dial", a), ("okno|window", b), ("nit|rivet", k)], a.translate((0, 0, 1.7)) + b.translate((0, 0, 4.8)) + k


@dom(571, "Łagodny łuk 12 x 7 cm. Na wierzch przyklej kawałek pianki albo filcu.", "A gentle 12 x 7 cm curve. Stick a bit of foam or felt on top.", kam=(-60, 30), tyl=False, zmiany=LEKKI)
def nadgarstek():
    g = affinity.scale(P(0, 0, 1, 64), 62, 36)
    m = Manifold.batch_hull([prism(g.buffer(-1), 0, .1), prism(g, 2, 3), prism(g.buffer(-3), 11, 11.1), prism(g.buffer(-10), 16, 16.1), prism(g.buffer(-20), 18.4, 18.5)])
    return [("podstawka|rest", m - Manifold.sphere(150, 160).translate((0, 0, 164.6)))]


@dom(572, "Na klapkę laptopa do 7 mm (`T`), półka 34 x 30 mm z otworem na śrubę 1/4 cala.", "For a laptop lid up to 7 mm thick (`T`), with a 34 x 30 mm shelf and a hole for a 1/4 inch screw.", kam=(-50, 28), zmiany=ZM)
def kamerka():
    T = 7.2
    g = unary_union([box(-3, -14, 0, 4), box(-3, 0, T + 3, 4), box(T, -40, T + 3, 4), P(T + .1, -36, 1.0), P(-.1, -11, .8), box(T, 0, T + 26, 4)])
    m = profil(gladko(g, .4), 34, .8) - walec(3.4, -20, 20, n=8).rotate((90, 0, 0)).translate((T + 13, 0, 17))
    return [("uchwyt|clip", m)], stoi(m)


@dom(573, "Sześć przesuwanych zasłonek, grubość 1 mm. Suwak drukuje się na miejscu. Zamknij laptopa i sprawdź, czy domyka się bez nacisku.", "Six sliding covers, 1 mm thick. The slider prints in place. Close the laptop and check that nothing presses on the screen.", kam=(-70, 46), tyl=False, zmiany={**TYL, "layer_height": "0.1"})
def zaslonka():
    z_ = (prism(affinity.translate(R(9.0, 7.4, .6), 4.4, 0), .0, .5) + prism(affinity.translate(R(9.0, 6.0, .6), 4.4, 0), .4, 1.0))
    r_ = prism(R(28, 13, 3).difference(R(20, 8.4, .8)), 0, .7) + prism(R(28, 13, 3).difference(R(20, 6.9, .8)), .7, 1.0)
    return [(f"zaslonka_{i + 1}|cover_{i + 1}", r_ + z_, 2) for i in range(6)], rowno([r_ + z_] * 6, 34, 3, 20)


@dom(574, "Dwustronna: SPOTKANIE i WEJDŹ. Otwór 62 mm na klamkę.", "Two-sided: IN A MEETING and COME IN. A 62 mm opening for the handle.", kam=(-80, 48), tyl=False)
def spotkanie(en=False):
    A, B = ("IN A MEETING", "COME IN") if en else ("SPOTKANIE", "WEJDŹ")
    g = R(92, 190, 12).difference(P(0, 52, 31)).difference(Polygon([(0, 52), (80, 70), (80, 34)]))
    m = profil(gladko(g, 2), 4.4, .8)
    m -= prism(affinity.translate(zmiesc(A, 14, 78), 0, -40), 3.7, 9) + prism(affinity.scale(affinity.translate(zmiesc(B, 18, 74), 0, -40), -1, 1, origin=(0, 0)), -1, .7)
    return [("zawieszka|hanger", m)]


@dom(575, "Cztery bloki po 25 minut i przerwy po 5, po czwartym dłuższa. Strzałkę przestawiasz sam, czas mierzy telefon.", "Four 25 minute blocks with 5 minute breaks and a longer one after the fourth. You move the arrow and your phone keeps the time.", kam=(-75, 46), tyl=False)
def skupienie():
    m = tarcza(["25", "5", "25", "5", "25", "5", "25", "20"], 34, 9, 4, True, 18)
    return [("tarcza|dial", m, 2)]


# ---------- zwierzaki ----------
@dom(577, "Tacka 23 x 15 cm z rantem 1 cm i żeberkami pod miskami. Woda spływa do rynienki dookoła.", "A 23 x 15 cm tray with a 1 cm rim and ribs under the bowls. Water runs into the groove around them.", kam=(-60, 34), tyl=False)
def miski_tacka():
    g = R(238, 156, 20)
    m = fazowany(g, 0, 13, 1).trim_by_plane((0, 0, -1), -12) - prism(g.buffer(-2, 16), 1.6, 40)
    m += prism(unary_union([P(s * 56, 0, r, 96).difference(P(s * 56, 0, r - 2, 96)) for s in (-1, 1) for r in (18, 34, 50)]), 1.5, 4)
    return [("tacka|tray", m + prism(LAPA(.8), 1.5, 3).translate((0, 52, 0)))]


@dom(578, "Miarka około 110 ml, czyli mniej więcej 45 g suchej karmy. Zważ swoją karmę i dopisz markerem.", "About 110 ml, roughly 45 g of dry food. Weigh your own food and mark the level.", kam=(-50, 32), tyl=False)
def karma():
    m = obrot([(0, 0), (27, 0), (29, 2), (31.5, 46), (29.7, 46), (27.4, 3), (0, 1.8)], 96)
    r = fazowany(gladko(box(22, -9, 116, 9).union(P(116, 0, 13)), 3).difference(P(116, 0, 4.6)), 0, 9, 1.4) - walec(27, -1, 60)
    return [("miarka|scoop", m + r - prism(LAPA(.55), 8.2, 20).rotate((0, 0, -90)).translate((84, 0, 0)))]


@dom(579, "Zatrzask 20 cm na zwinięty brzeg worka. Zawias drukuje się od razu.", "A 20 cm clip for the rolled edge of the bag. The hinge prints in place.", kam=(-72, 38), tyl=False, zmiany=ZM)
def worek_karma():
    g = gladko(R(222, 20, 9), 1).difference(unary_union([box(-94, -.9, 130, .9), P(-94, 0, 3)])).union(unary_union([P(-80 + 20 * i, 1.9 if i % 2 else -1.9, 1.5) for i in range(9)]))
    g = g.difference(Polygon([(88, 0), (130, 9), (130, -9)]))
    m = profil(g, 12, 1.2)
    return wiele("klips|clip", m, 2), m + m.translate((0, 36, 0))


@dom(580, "Dwie przykrywki na puszkę 73 mm (`D`). Zmierz swoją: w środku jest o 1 mm więcej.", "Two lids for a 73 mm can (`D`). Measure yours: the lid is 1 mm wider inside.", kam=(-60, 34), tyl=False)
def puszka_karma():
    d = 73.0
    m = obrot([(0, 0), (d / 2 + 1, 0), (d / 2 + 2.4, 1.4), (d / 2 + 2.4, 12), (d / 2 + .9, 12), (d / 2 + .2, 10.6), (d / 2 + .9, 9), (d / 2 + .5, 2), (0, 2)], 128) + prism(R(20, 12, 5).difference(P(4, 0, 2.6)), 0, 2.4).translate((d / 2 + 8, 0, 0)) - walec(d / 2 + .5, 2, 9, n=128) - prism(LAPA(1.3), -1, .8)
    return wiele("przykrywka|lid", m, 2), m.rotate((180, 0, 0)).translate((0, 0, 12)) + m.rotate((180, 0, 0)).translate((100, 0, 12))


@dom(581, "Rano i wieczorem przesuwasz suwak. Magnes albo taśma od tyłu, najlepiej na lodówce.", "Move the slider in the morning and in the evening. Use tape or a magnet at the back, best on the fridge.", kam=(-78, 48), tyl=False)
def nakarmiony(en=False):
    m, n = suwaki(["MORNING", "EVENING"] if en else ["RANO", "WIECZÓR"], 1, 10, 62, 24)
    b = m.bounding_box()
    return [("tabliczka|board", m + prism(LAPA(1.1), 4.9, 6).translate((-34, b[4] - 13, 0)), n)]


@dom(582, "Szczeliny 9 mm (`S`) na żwirek do 6 mm, szerokość 12 cm. Zmień `S`, jeśli grudki przelatują.", "9 mm slots (`S`) for litter up to 6 mm, 12 cm wide. Change `S` if clumps fall through.", kam=(-55, 32), tyl=False, zmiany=ZM)
def zwirek():
    S_ = 9.0
    g = Polygon([(-60, -60), (60, -60), (56, 50), (-56, 50)]).buffer(-6).buffer(6).union(box(-60, -60, 60, -50))
    m = fazowany(g, 0, 40, .8) - prism(g.buffer(-2.2).union(box(-57.8, -90, 57.8, -48)), 2.4, 60)
    m -= bok(Polygon([(-80, 9), (-80, 60), (50, 60), (50, 40.1), (30, 40.1)]), -99, 99)
    m -= prism(unary_union([LineString([(-46 + 13.2 * i, -40), (-46 + 13.2 * i, 34)]).buffer(S_ / 2) for i in range(8)]), -1, 9)
    m -= bok(Polygon([(-61, .8), (-61, 99), (-46, 99), (-46, 2.41)]), -99, 99)
    r = fazowany(gladko(affinity.translate(R(26, 124, 11), 0, 102), 1), 0, 18, 3) - walec(4, -1, 40, 0, 152)
    return [("lopatka|scoop", m + r)]


@dom(583, "Kieszeń 14 x 6 cm na łopatkę na dnie zbierają się okruchy." + WK[0], "A 14 x 6 cm pocket for the scoop. Crumbs stay at the bottom; lift it off to clean." + WK[1], kam=(-56, 26))
def zwirek_uchwyt():
    m = kieszen_wkret(140, 62, 84, krata=False)
    m -= przod(affinity.translate(LAPA(1.9), 0, 44), -40, -28)
    return [("kieszen|pocket", m)]


@dom(584, "Dwie połówki na gwint. Dzwonek 15 mm wkładasz do środka i skręcasz, więc nie trzeba zatrzymywać druku. Nie dla psa, który gryzie zabawki.", "Two halves on a thread. Drop a 15 mm bell inside and screw it shut, so there is no need to pause the print. Not for dogs that chew.", kam=(-60, 26), tyl=False, zmiany=ZM)
def pilka():
    r = 26.0
    f = P(.7, 0, 17.4, 72)
    a = (Manifold.sphere(r, 72).translate((0, 0, r)) ^ klocek(-40, 40, -40, 40, 1.2, r)) - Manifold.sphere(r - 3.4, 64).translate((0, 0, r)) + (obrot([(14.4, r - 7), (21.4, r - 14), (24, r - 14), (24, r), (14.4, r)], 72) ^ Manifold.sphere(r, 72).translate((0, 0, r)))
    g = skret(f, 7.6, 360 * 7.6 / 3.2, co=.25)
    A = a + g.translate((0, 0, r - .1)) - walec(14.4, r - 9.1, r + 9, n=64)
    B = a - skret(f.buffer(.36), 9.4, 360 * 9.4 / 3.2, co=.25).translate((0, 0, r - 9.1))
    D = suma(walec(4.6, 0, 60, n=8).rotate((0, 125, 0)).rotate((0, 0, 72 * i)).translate((0, 0, r)) for i in range(5))
    return [("polowa_1|half_1", glowna(A - D).translate((0, 0, -1.2))), ("polowa_2|half_2", glowna(B - D).translate((0, 0, -1.2)))], (A - D) + (B - D).rotate((180, 0, 0)).translate((0, 0, 2 * r))


@dom(585, "Skręcana kula 7 cm. Przysmaki do 9 mm wypadają przez dwa otwory, gdy kot ją toczy. Czyść po każdym użyciu.", "A 7 cm ball that screws together. Treats up to 9 mm fall out of two holes as the cat rolls it. Clean it after every use.", kam=(-60, 26), tyl=False, zmiany=ZM)
def smakula():
    r = 35.0
    f = P(.8, 0, 25.4, 96)
    a = (Manifold.sphere(r, 80).translate((0, 0, r)) ^ klocek(-60, 60, -60, 60, 1.8, r)) - Manifold.sphere(r - 3.2, 72).translate((0, 0, r)) + (obrot([(21.8, r - 9), (30, r - 17.2), (33.6, r - 17.2), (33.6, r), (21.8, r)], 96) ^ Manifold.sphere(r, 80).translate((0, 0, r)))
    A = a + skret(f, 8.6, 360 * 8.6 / 4, co=.25).translate((0, 0, r - .1)) - walec(21.8, r - 12, r + 12, n=96)
    B = a - skret(f.buffer(.38), 11.4, 360 * 11.4 / 4, co=.25).translate((0, 0, r - 11.1))
    o = lambda k: walec(k, 0, 60, n=8).rotate((0, 122, 0)).translate((0, 0, r))
    return [("polowa_1|half_1", glowna(A - o(7.4)).translate((0, 0, -1.8))), ("polowa_2|half_2", glowna(B - o(6.4)).translate((0, 0, -1.8)))], (A - o(7.4)) + (B - o(6.4)).rotate((180, 0, 0)).translate((0, 0, 2 * r))


@dom(586, "Labirynt 20 cm, ścianki 2,5 cm. Rysy w wydruku łapią bakterie, więc wykładaj ją folią albo używaj tylko do suchej karmy i często wymieniaj. PETG.", "A 20 cm maze with 2.5 cm walls. Layer lines trap bacteria, so use it for dry food only and replace it often. PETG.", kam=(-60, 40), tyl=False, zmiany=ZM)
def powolna():
    m = obrot([(0, 0), (92, 0), (100, 34), (97.4, 34), (89.6, 2.4), (0, 2.4)], 160)
    s_ = []
    for r, n, k in ((26, 2, 0), (48, 3, .5), (70, 4, .2)):
        for i in range(n):
            q0, q1 = 2 * np.pi * (i + k) / n, 2 * np.pi * (i + k + .74) / n
            s_.append(LineString([(r * np.cos(q), r * np.sin(q)) for q in np.linspace(q0, q1, 30)]).buffer(3.4))
    g = unary_union(s_)
    return [("miska|bowl", m + prism(g, 2.3, 24) + prism(g.buffer(-1), 23.9, 25) + walec(9, 2.3, 26, r2=6))]


@dom(588, "Rączka 24 cm. Sznurek z piórkiem przewlekasz przez oczko, a zapas nawijasz na szpulkę w rączce. Sznurek chowaj po zabawie.", "A 24 cm handle. Thread the string with the feather through the eye and wind the spare on the notch. Put the string away after play.", kam=(-70, 34), tyl=False, zmiany=MOC)
def wedka():
    g = unary_union([affinity.translate(R(120, 18, 8), -60, 0), Polygon([(-4, -6), (-4, 6), (112, 3.6), (112, -3.6)]), P(112, 0, 6)]).difference(P(112, 0, 2.4)).difference(unary_union([Polygon([(-30, s * 20), (-6, s * 20), (-10, s * 5), (-26, s * 5)]) for s in (-1, 1)]))
    return [("raczka|handle", fazowany(gladko(g, 1.6), 0, 10, 1.2))]


@dom(590, "Ciągniesz po kanapie zębatą krawędzią, sierść zbija się w wałek. Wypróbuj na niewidocznym miejscu, bo delikatny materiał może się zaciągnąć.", "Drag the toothed edge over the sofa and the hair rolls up. Try a hidden spot first, delicate fabric can snag.", kam=(-60, 34), tyl=False, zmiany=ZM)
def siersc():
    g = box(-52, 0, 52, 46).union(unary_union([Polygon([(-52 + 4 * i, .2), (-49.6 + 4 * i, -3), (-48 + 4 * i, .2)]) for i in range(26)]))
    m = prism(gladko(box(-52, 0, 52, 46), 3).union(box(-52, 0, 52, 8)).union(g), 0, 3) + fazowany(affinity.translate(R(104, 16, 7), 0, 42), 0, 14, 3.4)
    return [("zbieracz|scraper", m - prism(LAPA(.8), 2.2, 2.99 + 2).translate((0, 20, 0)))]


@dom(591, "Kość 5 cm z miejscem na numer telefonu, wypal go lutownicą albo napisz markerem. Imię wpiszesz w pliku (`IMIE`).", "A 5 cm bone with room for a phone number: write it with a marker. Set the name in the source (`IMIE`).", kam=(-75, 46), tyl=False, zmiany=MOC)
def adresowka(en=False):
    IMIE = "REX" if en else "BURY"
    k = gladko(unary_union([box(-17, -9, 17, 9)] + [P(sx * 18, sy * 7, 8.4) for sx in (-1, 1) for sy in (-1, 1)]), 1.6)
    g = k.union(P(0, 13, 6)).difference(P(0, 13.6, 2.7))
    m = profil(g, 3.4, .6) - prism(affinity.translate(zmiesc(IMIE, 9, 34), 0, -1), 2.5, 9) - prism(R(40, 9, 2), -1, .5)
    return wiele("adresowka|tag", m, 2), m + m.translate((60, 0, 0))


@dom(592, "Na standardowe rolki 32 x 60 mm. Nakręcasz wieczko, woreczek wychodzi przez szczelinę, a klips trzyma smycz.", "For standard 32 x 60 mm rolls. Screw the cap on, pull bags through the slot and clip it to the lead.", kam=(-55, 24), tyl=False, zmiany=ZM)
def woreczki():
    r = 17.5
    f = P(.8, 0, r + 1.4, 96)
    m = walec(r + 1.8, 0, 66, n=96) + skret(f, 8, 360 * 8 / 3.6, co=.25).translate((0, 0, 65.9)) - walec(r - .2, 1.8, 99, n=96)
    m = m - Manifold.batch_hull([klocek(-2, 2, -40, 0, 12, 50), klocek(-.4, .4, -40, 0, 10, 54)])
    u = bok(gladko(Polygon([(r, 6), (r + 5, 11), (r + 5, 55), (r, 60)]), .5).difference(gladko(box(r + 1.4 - 9, 16, r + 2.2, 50), .1)), -8, 8)
    m += u - walec(r + .8, 0, 90, n=96)
    c = fazowany(fala(r + 5, .8, 20), 0, 13, 1) - skret(f.buffer(.36), 11, 360 * 11 / 3.6, co=.25).translate((0, 0, 2.6))
    return [("pojemnik|case", m), ("wieczko|cap", c)], m + c.rotate((180, 0, 0)).translate((0, 0, 79.4))


@dom(593, "Na lampkę do 26 mm (`D`) i obrożę do 25 mm szerokości. Zmierz lampkę. Dwie sztuki.", "For a light up to 26 mm (`D`) and a collar up to 25 mm wide. Measure the light. You get two.", kam=(-60, 34), tyl=False, zmiany=ZM)
def swiatelko():
    D = 26.0
    m = fazowany(R(38, 32, 6), 0, 6.6, .8) - klocek(-13, 13, -40, 40, 2.0, 4.8) - Manifold.batch_hull([klocek(-13, 13, -40, 40, 4.7, 4.8), klocek(-12, 12, -40, 40, 4.9, 5.0)])
    c = prism(P(0, 0, D / 2 + 2.2, 64).difference(P(0, 0, D / 2 + .1, 64)).difference(box(-3, -99, 3, 99)), 6.5, 16) + suma(Manifold.batch_hull([klocek(D / 2 - .2, D / 2 + 1, -4, 4, 15, 15.1), klocek(D / 2 - .9, D / 2 + 1, -4, 4, 15.9, 16)]).rotate((0, 0, 180 * i)) for i in range(2))
    return wiele("uchwyt|holder", m + c, 2), (m + c) + (m + c).translate((56, 0, 0))


@dom(594, "Dwa haki na deskę 18 mm (`T`) opartą o kanapę, po dwa wkręty. Do psa ważącego najwyżej 10 kg, deskę obij wykładziną." + " Na wydruku jeszcze niesprawdzone.", "Two hooks for an 18 mm board (`T`) resting on the sofa, two screws each. For dogs up to 10 kg; cover the board with carpet. Not yet tested on a real print.", kam=(-50, 24), zmiany={**TYL, "wall_loops": "8", "sparse_infill_density": "35%"})
def rampa():
    T = 18.4
    g = unary_union([box(-70, 0, 0, 7), box(-70, T + 7, 6, T + 14), box(-1, 0, 7, T + 14), Polygon([(4, T + 14), (4, T + 2), (60, T + 28), (60, T + 36)]), Polygon([(54, T + 26), (62, T + 26), (62, T - 10), (54, T - 10)])])
    m = profil(gladko(g, 1.6), 40, 2)
    m -= suma(walec(2.3, -40, 60, n=8).rotate((90, 0, 0)).translate((x, 0, z)) ^ klocek(-90, 0, -9, 7.1, 0, 40) for x in (-52, -18) for z in (20,))
    return wiele("hak|hook", m, 2), m.transform(XZ) + m.transform(XZ).translate((0, 200, 0))


@dom(595, "Na zdjęcie 9 x 13 cm (`A`, `B`). Wsuwasz je od góry, a nóżkę wciskasz z tyłu.", "For a 9 x 13 cm photo (`A`, `B`). Slide it in from the top and press the leg into the back.", kam=(-78, 20))
def ramka_lapa():
    A, B = 91.0, 131.0
    g = gladko(R(A + 30, B + 30, 12).union(unary_union([Polygon([(s * 26, B / 2 + 12), (s * 58, B / 2 + 12), (s * 46, B / 2 + 38)]) for s in (-1, 1)])), 2)
    m = prism(g, 0, 3) - prism(R(A - 8, B - 8, 3), -1, 9)
    m -= suma(prism(przes(LAPA(.5), x, y, k), -1, .8) for x, y, k in ((-A / 2 - 5.6, -46, 20), (-A / 2 - 5.6, 10, -14), (A / 2 + 5.6, -20, 14), (A / 2 + 5.6, 36, -20), (-26, -B / 2 - 5.6, 80), (24, -B / 2 - 5.6, 100)))
    m += suma(przod(Polygon([(s * A / 2, 2.9), (s * (A / 2 + 5), 2.9), (s * (A / 2 + 5), 6.6), (s * (A / 2 - 3), 6.6), (s * (A / 2 - 3), 6.2), (s * A / 2, 3.9)]), -B / 2, B / 2 + 4) for s in (-1, 1)) + klocek(-A / 2 - 5, A / 2 + 5, -B / 2 - 5, -B / 2, 2.9, 6.6)
    m += klocek(-9, 9, -B / 2 - 14, -B / 2 - 2, 2.9, 12) - klocek(-2.15, 2.15, -B / 2 - 15, -B / 2 - 3.4, 4.8, 20)
    n = Polygon([(0, 0), (10.6, 0), (10.6, 4), (52, 0), (56, 0), (56, 4), (10, 72), (4, 72), (4, 14), (0, 11)])
    n = prism(gladko(n.difference(gladko(Polygon([(13, 9), (44, 6), (13, 52)]), 1)), .4), 0, 4.1)
    yb = B / 2 + 15
    wid = m.rotate((90, 0, 0)).translate((0, 0, yb)) + n.transform(np.array([[0, 0, -1, 2.05], [-1, 0, 0, -5.2], [0, 1, 0, 1]], float))
    return [("ramka|frame", m), ("nozka|leg", n)], wid


@dom(596, "16 x 12 cm z wejściem 6 cm, dach zdejmujesz. Chomik będzie gryzł plastik: zaglądaj często i wyrzuć domek, gdy zobaczysz ślady zębów.", "16 x 12 cm with a 6 cm door and a lift-off roof. Hamsters chew plastic: check often and bin it once you see tooth marks.", kam=(-60, 24), tyl=False)
def chomik():
    m = prism(R(160, 110, 4).difference(R(155.6, 105.6, 2)), 0, 76) - przod(P(-34, 32, 30).union(box(-64, -1, -4, 32)).union(Polygon([(-34 - 21, 53), (-34 + 21, 53), (-34, 74)])), -99, 0) - suma(przod(Polygon([(x - 12, 40), (x, 26), (x + 12, 40), (x, 54)]), -99, 99) for x in (36,))
    m -= bok(unary_union([Polygon([(y - 10, 42), (y, 28), (y + 10, 42), (y, 56)]) for y in (-20, 20)]), -99, 99)
    d = fazowany(R(172, 122, 8), 0, 2.4, .6) + prism(R(155, 105, 2).difference(R(151, 101, 2)), 2.3, 8) - prism(siatka(R(140, 90, 6), 24, 8, 1.1, 6), -1, 9)
    return [("sciany|walls", m), ("dach|roof", d)], m + d.rotate((180, 0, 0)).translate((0, 0, 78.4))


@dom(597, "Cztery odcinki po 10 cm, średnica 6,4 cm w środku, z otworami na powietrze. Koniec wchodzi w początek następnego. Dla chomika syryjskiego weź większe: zmień `R_`.", "Four 10 cm sections, 6.4 cm inside, with air holes. One end plugs into the next. For a Syrian hamster make them bigger: change `R_`.", kam=(-60, 24), tyl=False)
def tunel():
    R_ = 32.0
    m = obrot([(R_, 0), (R_ + 2, 0), (R_ + 2, 84), (R_ + 4.4, 87), (R_ + 4.4, 100), (R_ + 2.35, 100), (R_ + 2.25, 88), (R_, 85.6)], 128)
    o = unary_union([Polygon([(y - 8, z), (y, z - 12), (y + 8, z), (y, z + 12)]) for y in (0,) for z in (24, 56)])
    m -= suma(bok(o, 0, 90).rotate((0, 0, 60 * i)) for i in range(6))
    return wiele("odcinek|section", m, 4), m.rotate((0, 90, 0)) + m.rotate((0, 90, 0)).translate((88, 0, 0))


@dom(598, "14 x 11 cm z dwoma wyjściami. Tylko z PETG bez dodatków, dobrze wypłukany i moczony przez tydzień z wymianą wody. Obciąż ją kamykami.", "14 x 11 cm with two ways out. Only plain PETG, rinsed well and soaked for a week with fresh water daily. Weigh it down with gravel.", kam=(-55, 26), tyl=False, zmiany=ZM)
def jaskinia():
    q = np.random.default_rng(9)
    a = np.linspace(0, 2 * np.pi, 13, endpoint=False)
    pk = lambda k, Q: np.array([(k * rx * f * np.cos(x), k * ry * f * np.sin(x), z * (1 if k == 1 else .93) - (0 if k == 1 else .2)) for (rx, ry, z), row in zip(L, Q) for x, f in zip(a, row)])
    L = [(70, 55, 0), (68, 52, 30), (54, 42, 58), (26, 22, 78)]
    Q = [q.uniform(.9, 1.06, 13) for _ in L]
    m = Manifold.hull_points(pk(1, Q)) - Manifold.hull_points(pk(.93, Q))
    luk = lambda r: P(0, r * .7, r).union(box(-r, -1, r, r * .7)).union(Polygon([(-r * .7, r * 1.4), (r * .7, r * 1.4), (0, r * 2.1)]))
    return [("jaskinia|cave", m - przod(affinity.translate(luk(24), -12, 0), -99, 0) - bok(luk(19), 0, 99))]


@dom(599, "Przyssawka 40 mm z grzybkiem 6-8 mm trzyma klips na szybie. Liść wciskasz między ząbki. Dwie sztuki.", "A 40 mm suction cup with a 6 to 8 mm stud holds the clip on the glass. Push the leaf between the teeth. You get two.", kam=(-60, 32), tyl=False, zmiany=ZM)
def terrarium():
    p = fazowany(R(34, 40, 8), 0, 4, .8) - prism(P(0, -6, 5.2).union(box(-3.2, -6, 3.2, 9)).union(P(0, 9, 3.2)), -1, 9)
    u = bok(gladko(unary_union([LineString([(-16, 3), (-15, 16), (-12.6, 26), (-15, 34)]).buffer(1.4), LineString([(-9, 3), (-10, 16), (-12.0, 26), (-9, 34)]).buffer(1.4)]), .3), -14, 14)
    m = p + u.trim_by_plane((0, 0, 1), 3)
    return wiele("klips|clip", m, 2), m.rotate((90, 0, 0)) + m.rotate((90, 0, 0)).translate((56, 0, 0))


@dom(600, "Dziesięć szczebli na wcisk, 22 cm długości. Papuga gryzie wszystko: na stałe daj drewno, a tę drabinkę traktuj jako zabawkę pod okiem.", "Ten push-in rungs, 22 cm long. Parrots chew everything: use wood for permanent perches and this ladder only while you watch.", kam=(-55, 26), tyl=False, zmiany=ZM)
def drabinka():
    o = [Polygon([(4.6 * np.cos(np.pi / 8 + np.pi / 4 * i), 4.6 * np.sin(np.pi / 8 + np.pi / 4 * i)) for i in range(8)]), Polygon([(3.62 * np.cos(np.pi / 4 * i), 3.62 * np.sin(np.pi / 4 * i)) for i in range(8)])]
    b = fazowany(R(228, 16, 7), 0, 7, 1) - suma(prism(affinity.translate(affinity.rotate(o[1].buffer(.14, join_style=2), 22.5, origin=(0, 0)), -99 + 22 * i, 0), -1, 9) for i in range(10))
    s_ = bok(affinity.translate(o[0], 0, 4.6 * np.cos(np.pi / 8)), -33, 33) + bok(affinity.translate(affinity.rotate(o[1], 22.5, origin=(0, 0)), 0, 3.62 * np.cos(np.pi / 8)), -40, 40)
    zz = 3.62 * np.cos(np.pi / 8)
    wid = b.rotate((90, 0, 0)).translate((0, 40, 0)) + b.rotate((90, 0, 0)).translate((0, -33, 0)) + suma(s_.rotate((0, 0, 90)).translate((-99 + 22 * i, 0, -zz)) for i in range(10))
    return wiele("bok|side", b, 2) + wiele("szczebel|rung", s_, 10), wid
