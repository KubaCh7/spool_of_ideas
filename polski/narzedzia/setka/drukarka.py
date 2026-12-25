"""1-10: rzeczy do drukarki."""
from .wspolne import *  # noqa: F403


@projekt(1, "miarka-do-nawiewu", "vent-gauge", 20, kam=(-75, 45), tyl=False,
         uz=("Schodkowy koniec wsuwasz w szczelinę nawiewu, aż się zatrzyma: numer na ostatnim schodku, który wszedł, to wysokość w mm. Wąski koniec to linijka: sprawdzasz nią głębokość do żeberek i luz od ściany do stołu. Z tymi liczbami powstanie ustawiana klapka. Samej klapki jeszcze tu nie ma, bo obok jeździ stół i głowica, więc na oko jej nie wypuszczam.",
             "Slide the stepped end into the vent until it stops: the number on the last step that went in is the height in mm. The narrow end is a ruler: use it for the depth to the ribs and the gap between the wall and the bed. With these numbers the adjustable flap can be made. The flap itself is not here yet, because the bed and the toolhead move right next to it and a guess could cause a crash."))
def miarka():
    g, n = [], []
    for i in range(19):
        w, x = 5 + .5 * i, 4.6 * i
        g.append(box(x, -w / 2, x + 4.7, w / 2))
        if i % 2 == 0:
            n.append(przes(affinity.translate(napis(str(int(w)), 2.9), 0, -1.45), x + 2.3, 0, 90))
    g += [box(87, -12, 112, 12).buffer(-3).buffer(3), box(100, -3.6, 166, 3.6)]
    m = prism(unary_union(g).buffer(.0), 0, 2.4) - prism(unary_union(n), 1.9, 5)
    k = []
    for i in range(51):                                                    # podzialka od konca
        k.append(box(166 - i - .22, 3.6 - (3.4 if i % 10 == 0 else 2.6 if i % 5 == 0 else 1.7), 166 - i + .22, 4))
    m -= prism(unary_union(k), 1.9, 5)
    for i in (10, 20, 30, 40, 50):
        m = grawer(m, str(i), 2.6, 166 - i, -1.5, 2.4, .5, 0)
    return [("miarka|gauge", grawer(m, "mm", 6, 99.5, 0, 2.4))]


@projekt(2, "klips-na-szpule", "spool-clip", 20, kam=(-70, 40),
         uz=("Przewlecz końcówkę filamentu przez dziurkę i wciśnij klips na rant szpuli. Są trzy sztuki.", "Thread the end of the filament through the hole and push the clip onto the rim of the spool. You get three."))
def klips_szpula():
    g = R(17, 25, 5).difference(Polygon([(-1.15, -2), (1.15, -2), (1.6, 6), (2.7, 14), (-2.7, 14), (-1.6, 6)])).difference(P(0, -2, 1.5))
    g = g.difference(P(0, -8, 1.15)).difference(Polygon([(-.55, -8), (.55, -8), (1.6, -14), (-1.6, -14)]))
    m = fazowany(gladko(g, .5), 0, 8, .6)
    return [(f"klips_{i}|clip_{i}", m) for i in (1, 2, 3)]


@projekt(3, "pojemnik-na-scinki", "waste-bin", 20, kam=(-60, 30),
         uz=("Postaw go za drukarką, pod wylotem odpadków. Najpierw sprawdź, czy masz tam 10 cm miejsca od ściany.", "Stand it behind the printer, under the waste chute. First check that you have 10 cm of space to the wall."))
def pojemnik():
    g = R(150, 95, 10)
    fa = unary_union([g] + [przes(P(0, 0, 3.2), x, s * 47.2) for x in np.arange(-60, 61, 15) for s in (-1, 1) if s > 0 or abs(x) > 25] + [przes(P(0, 0, 3.2), s * 74.7, y) for y in np.arange(-30, 31, 15) for s in (-1, 1)])
    m = prism(fa, 0, 125) - prism(fa.buffer(-.88), 1, 130)
    m = m ^ bok(Polygon([(-60, -1), (60, -1), (60, 122), (-60, 82)]), -90, 90)
    ucho = przod(gladko(Polygon([(-20, 58), (20, 58), (20, 64), (10, 74), (-10, 74), (-20, 64)]), 1), -60, -40)
    return [("pojemnik|bin", m - ucho)]


@projekt(4, "pudelko-na-dysze", "nozzle-box", 20, kam=(-60, 40),
         uz=("Sześć przegródek 24 x 52 mm i wsuwane wieko. Zmierz swoje dysze, zanim wydrukujesz.", "Six compartments, 24 x 52 mm each, and a sliding lid. Measure your nozzles before printing."))
def dysze():
    w, d = 6 * 24 + 5 * 1.3, 52 + 9
    m, v = z_wiekiem(w, d, 16)
    for i in range(1, 6):
        x = -w / 2 + i * 25.3 - 1.3
        m += klocek(x, x + 1.3, -d / 2 - .1, d / 2 + .1, 1, 15)
    m += klocek(-w / 2 - .1, w / 2 + .1, -d / 2 - .1, -d / 2 + 9, 1, 11)
    for i, t in enumerate(("0.2", "0.4", "0.4", "0.6", "0.8", "?")):
        m = grawer(m, t, 5, -w / 2 + 12 + 25.3 * i, -d / 2 + 4.5, 11)
    return [("pudelko|box", m), ("wieko|lid", v)], m + v.translate((60, 0, 17.2))


@projekt(5, "stojak-na-plyty", "plate-stand", 20, kam=(-50, 26),
         uz=("Trzy szczeliny po 3 mm. Płyta stoi na dłuższej krawędzi, lekko pochylona do tyłu.", "Three 3 mm slots. The plate stands on its long edge, leaning back slightly."))
def plyty():
    baza = R(160, 92, 8)
    m = fazowany(baza, 0, 3.2, .6) - prism(siatka(baza, 16, 3, ramka=10), -1, 9)
    t = np.tan(np.radians(9))
    gr = Polygon([(-42, 0), (42, 0), (42, 10), (36, 46), (-34, 46), (-42, 10)])
    for y in (-22, 2, 26):
        gr = gr.difference(Polygon([(y - 1.5, 6), (y + 1.5, 6), (y + 1.5 + 30 * t, 36), (y + 7 + 41 * t, 49), (y - 7 + 41 * t, 49), (y - 1.5 + 30 * t, 36)]))
    for x in (-66, 0, 66):
        m += bok(gladko(gr, .8), x - 2.2, x + 2.2)
    return [("stojak|stand", m)]


@projekt(6, "probnik-luzow", "clearance-tester", 16, kam=(-70, 38), tyl=False,
         uz=("Włóż płaski śrubokręt albo monetę w rowek i spróbuj obrócić każdy kołek. Najmniejszy luz, który się kręci, to luz, na jaki stać Twoją drukarkę z tym filamentem.", "Put a flat screwdriver or a coin in the slot and try to turn each pin. The smallest gap that turns is what your printer can do with this filament."))
def luzy():
    m = fazowany(R(118, 34, 5), 0, 8, .8)
    k = []
    for i, c in enumerate((.1, .2, .3, .4, .5)):
        x = -46 + 23 * i
        t, d = obrotowe(8, 8, 1.3, c)
        d = obrot([(0, -1), (8 - 1.3 + c + .25, -1), (8 - 1.3 + c + .25, 0), (8 - 1.3 + c, .3), (8 + c, 4), (8 - 1.3 + c, 8), (8 - 1.3 + c, 18), (0, 18)], 96)
        m -= d.translate((x, 4, 0))
        k.append((t - klocek(-5.4, 5.4, -.8, .8, 5.6, 9)).translate((x, 4, 0)))
        m = grawer(m, str(c), 5.2, x, -10.5, 8, .7)
    return [("probnik|tester", m + suma(k), 6)]


@projekt(7, "probnik-napisow", "text-tester", 12, kam=(-85, 60), tyl=False,
         uz=("Po lewej litery wypukłe, po prawej wgłębione. Pierwszy rząd, który da się przeczytać, to najmniejszy napis, jaki warto drukować.", "Raised letters on the left, engraved on the right. The first row you can read is the smallest text worth printing."))
def napisy():
    m = fazowany(R(112, 66, 4), 0, 2.4, .5)
    y = 29
    for w in (2, 3, 4, 5, 6, 8, 10):
        y -= w / 2
        t = f"{w} Abc" if w > 6 else f"{w} Kot Abc"
        m += wypukly(t, w, -28, y, 2.4)
        m = grawer(m, t, w, 28, y, 2.4, .8)
        y -= w / 2 + 2.6
    return [("probnik|tester", m - klocek(-.4, .4, -29, 29, 1.8, 3))]


@projekt(8, "wieza-warstw", "layer-tower", 20, zmiany={"seam_position": "back"}, kam=(-70, 25), tyl=False,
         osobne={f"kopula_{w}|dome_{w}": {"layer_height": v} for w, v in (("008", "0.08"), ("012", "0.12"), ("016", "0.16"), ("020", "0.2"))},
         uz=("Cztery takie same kopułki, każda z inną wysokością warstwy, wszystko w jednym druku. Na łagodnym czubku od razu widać, co daje cieńsza warstwa.", "Four identical domes, each with a different layer height, all in one print. The gentle top shows right away what a thinner layer gives you."))
def warstwy():
    out = []
    for t in ("008", "012", "016", "020"):
        k = obrot([(0, 0), (11.4, 0), (12, .6), (12, 7)] + [(12 * np.cos(a), 7 + 11 * np.sin(a)) for a in np.linspace(.05, np.pi / 2, 40)], 128)
        s = klocek(-7, 7, -20, 0, 0, 7) ^ walec(16, 0, 20)
        n = prism(affinity.translate(napis("0." + t[1:].rstrip("0") if t != "020" else "0.2", 4.4), 0, -2.2), 0, .8).transform(np.array([[1, 0, 0, 0], [0, 0, -1, -15.2], [0, 1, 0, 3.5]], float))
        s = klocek(-7.5, 7.5, -15.2, 0, 0, 7)
        out.append((f"kopula_{t}|dome_{t}", k + s - n.translate((0, .55, 0))))
    return out


@projekt(9, "zawieszka-na-szpule", "spool-tag", 16, kam=(-80, 52), tyl=False,
         uz=("Przekręć górne pokrętło na rodzaj filamentu, a dolne na miesiąc otwarcia szpuli. Pokrętła wychodzą z drukarki już w środku.", "Turn the upper dial to the filament type and the lower one to the month you opened the spool. The dials come off the printer already in place."))
def zawieszka():
    g = R(52, 106, 9).difference(P(0, 46, 3.6))
    m, k = fazowany(g, 0, 5, .7), []
    for y, T, w in ((18, ("PLA", "PETG", "ABS", "TPU", "ASA", "PA"), 3.0), (-27, [str(i) for i in range(1, 13)], 3.6)):
        t, d = obrotowe(11, 5, 1.0)
        m -= d.translate((0, y, 0))
        strz = Polygon([(-1.2, -6), (1.2, -6), (1.2, 3), (3.4, 3), (0, 8), (-3.4, 3), (-1.2, 3)])
        k.append((t - prism(strz, 4.2, 9)).translate((0, y, 0)))
        for i, s in enumerate(T):
            a = np.pi / 2 - 2 * np.pi * i / len(T)
            m = grawer(m, s, w, 17.6 * np.cos(a) * (1.12 if len(T) == 6 and abs(np.cos(a)) > .5 else 1), y + 16.4 * np.sin(a), 5, .6)
    return [("zawieszka|tag", m + suma(k), 3)]


@projekt(10, "skrobak", "scraper", 20, zmiany={"seam_position": "back", "wall_loops": "4"}, kam=(-50, 32),
         uz=("Wsuń cienką krawędź pod róg wydruku i popchnij płasko. Jest z PLA, więc nie porysuje płyty tak jak metal.", "Slide the thin edge under a corner of the print and push flat. It is PLA, so it won't scratch the plate the way metal does."))
def skrobak():
    g = gladko(Polygon([(-27, 0), (27, 0), (27, 16), (12, 40), (11, 108), (7, 118), (-7, 118), (-11, 108), (-12, 40), (-27, 16)]), 3).union(box(-27, 0, 27, 6))
    m = fazowany(g.difference(P(0, 107, 4)), 0, 5, .8).trim_by_plane((0, 0, -1), -5)
    m = m ^ bok(Polygon([(-1, -1), (130, -1), (130, 9), (28, 9), (28, 5), (0, .45), (-1, .3)]), -60, 60)
    m += prism(box(-26.9, 0, 26.9, 3), 0, .45)
    for i in range(5):
        m -= klocek(-6, 6, 58 + 7 * i, 60.5 + 7 * i, 4.2, 9)
    return [("skrobak|scraper", m)]
