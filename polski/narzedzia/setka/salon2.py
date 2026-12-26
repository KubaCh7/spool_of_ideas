"""Reszta salonu i sypialni: 302-350."""
from .domowe import *  # noqa: F403

ZM = {**TYL, "wall_loops": "4"}
WK = (" Przykręcasz na wkręty 4 mm albo naklejasz na mocną taśmę dwustronną.", " Fix it with 4 mm screws or strong double-sided tape.")


@dom(302, "Na pilota do 48 mm szerokości i 24 mm grubości (`W`, `G`)." + WK[0], "For a remote up to 48 mm wide and 24 mm thick (`W`, `G`)." + WK[1], kam=(-56, 26))
def pilot_sciana():
    W, G = 48.0, 24.0
    m = kieszen_wkret(W + 5, G + 6, 74, krata=False, tyl=30)
    return [("uchwyt|holder", m - przod(gladko(Polygon([(-15, 14), (15, 14), (19, 90), (-19, 90)]), 4), -40, -6))]


@dom(303, "Uniwersalna klapka 60 x 40 mm (`L`, `W`) z języczkiem i zatrzaskiem. W pilotach są różne zaczepy, więc zmierz wnękę i ustaw miejsce zatrzasku (`Z`).", "A universal 60 x 40 mm cover (`L`, `W`) with a tongue and a latch. Remotes differ, so measure the opening and set the latch position (`Z`).", kam=(-60, 40), tyl=False, zmiany=ZM)
def klapka():
    L, W, Z = 60.0, 40.0, 0.0
    m = fazowany(R(W, L, 3), 0, 1.8, .4) + suma(bok(Polygon([(L / 2 - 8, 1.7), (L / 2 - 2, 1.7), (L / 2 + 3, 5.4), (L / 2 + 3, 6.6), (L / 2 - 1, 6.6)]), x - 4, x + 4) for x in (-10, 10))
    s_ = bok(unary_union([LineString([(-L / 2 + 1.6, 1.4), (-L / 2 + 1.6, 8)]).buffer(.65, cap_style=2), Polygon([(-L / 2 + 1.0, 3.6), (-L / 2 - .5, 5.4), (-L / 2 + 1.0, 7.4)])]), Z - 5, Z + 5)
    return [("klapka|cover", m + s_)]


@dom(304, "Na podłokietnik do 17 cm szerokości (`W`): przekładasz pasek przez dwie szczeliny pod siedziskiem albo wsuwasz ramiona w szparę kanapy.", "For an arm up to 17 cm wide (`W`): the arms slide into the gap of the sofa and the pocket hangs outside.", kam=(-50, 24))
def podlokietnik_kieszen():
    W = 170.0
    m = kieszen(150, 40, 120, (-45, 45))
    h = profil(unary_union([box(0, -50, 4.2, 4), box(0, 0, W + 8, 4), box(W + 4, -34, W + 8, 4)]), 22, .5)
    return [("kieszen|pocket", m)] + wiele("ramie|arm", h, 2), m + suma(stoi(h, x - 11, 20.6, 120) for x in (-45, 45))


@dom(306, "Sześć podkładek 7,6 cm z rantem i stojak. Kratka odprowadza skropliny.", "Six 7.6 cm coasters with a rim and a stand. The lattice keeps the glass off the drips.", kam=(-60, 34), tyl=False)
def podkladki():
    p = fazowany(P(0, 0, 38, 96), 0, 4, .6) - prism(P(0, 0, 35.8, 96), 1.4, 9) + prism(siatka(P(0, 0, 37), 14, 2.2, 1.0, 1).buffer(.01).boundary.buffer(.45).intersection(P(0, 0, 36)), 1.3, 2.8)
    s_ = fazowany(P(0, 0, 42, 96), 0, 3, .6) + suma(prism(P(0, 0, 42, 96).difference(P(0, 0, 38.8, 96)).intersection(Polygon([(0, 0), (90 * np.cos(q - .34), 90 * np.sin(q - .34)), (90 * np.cos(q + .34), 90 * np.sin(q + .34))])), 2.9, 30) for q in np.radians((45, 135, 225, 315)))
    return [("stojak|stand", s_)] + wiele("podkladka|coaster", p, 6), s_ + suma(p.translate((0, 0, 3.1 + 4.1 * i)) for i in range(5)) + p.translate((-96, 0, 0))


@dom(307, "Wisi na górnych otworach VESA 100 albo 200 mm (śruby M4 i M6). Mieści router i przystawkę do 18 cm.", "Hangs on the upper VESA holes, 100 or 200 mm apart (M4 and M6 bolts). Fits a router and a box up to 18 cm wide.", kam=(-56, 26), zmiany=ZM)
def za_tv():
    m = kosz(190, 62, 60, 8, 1.5, 1.5, 17, 3.2, True, True)
    pl = gladko(box(-93, 0, 93, 132), 10).union(box(-93, 0, 93, 20)).difference(gladko(box(-76, 66, 76, 104), 8))
    pl = pl.difference(unary_union([box(s * 50 - 2.3, 110, s * 50 + 2.3, 124).buffer(.2) for s in (-1, 1)]))
    return [("polka|shelf", m + przod(pl, 27.6, 31))]


@dom(308, "Kieszeń 34 x 16 mm (`A`, `B`) na mały odtwarzacz albo przystawkę. Trzyma się na taśmie dwustronnej, otwory chłodzą. Zmierz przystawkę.", "A 34 x 16 mm pocket (`A`, `B`) for a small streaming stick. It sticks on with double-sided tape and the holes let heat out. Measure your stick.", kam=(-56, 24))
def przystawka():
    A, B, h = 34.0, 16.0, 74
    m = fazowany(R(A + 4.4, B + 4.4, 4), 0, h, .6) - prism(R(A + .6, B + .6, 2.4), 2, 99) - prism(R(A - 8, B - 5, 2), -1, 9)
    q = siatka(box(-A / 2 + 1, 8, A / 2 - 1, h - 6), 11, 2.6, 1.4, 1)
    return [("kieszen|pocket", m - przod(q, -20, 0))]


@dom(309, "Dwa ramiona pod nóżki telewizora: soundbar leży na nich przed ekranem. Na głębokość do 11 cm i 3 kg, na wydruku jeszcze niesprawdzone.", "Two arms go under the TV feet and the soundbar rests on them in front. For bars up to 11 cm deep and 3 kg, not yet tested on a real print.", kam=(-56, 22), zmiany={**TYL, "wall_loops": "5"}, tyl=False)
def soundbar():
    g = unary_union([box(0, 0, 90, 5), box(84, 0, 92, 34), box(84, 28, 212, 34), box(205, 28, 212, 46), Polygon([(92, 5), (92, 29), (180, 29)])])
    m = profil(g.difference(gladko(Polygon([(97, 13), (97, 24), (142, 24)]), 1)), 28, 1)
    return wiele("ramie|arm", m, 2), stoi(m) + stoi(m, 180)


@dom(311, "Na półkę 18 mm (`T`). Klips trzyma brzeg deski, więc podpórka nie odjeżdża. Dwie sztuki.", "For an 18 mm shelf (`T`). The clip grips the edge of the board, so the bookend can't slide. You get two.", kam=(-50, 22), tyl=False)
def podporka_polka():
    T = 18.0
    g = gladko(Polygon([(0, 0), (112, 0), (112, 30), (30, 122), (0, 122)]), 8).union(box(0, 0, 112, 9))
    s = g.difference(siatka(g, 26, 6, 1.2, 11)).union(box(-5, -T - 5, 0, 30)).union(box(-5, -T - 5, 40, -T - .3)).union(P(38, -T - .4, 1.2))
    m = prism(gladko(s, .4), 0, 3) + prism(unary_union([box(-5, -T - 5, 0, 16), box(-5, -T - 5, 40, -T - .3), P(38, -T - .4, 1.2), box(-5, 0, 80, 3)]), 0, 24)
    return wiele("podporka|bookend", m, 2), stoi(m) + stoi(m, 150)


@dom(312, "Trzy szczeliny jedna nad drugą, na zdjęcia i pocztówki do 2 mm grubości.", "Three slots, one above the other, for photos and postcards up to 2 mm thick.", kam=(-58, 28), zmiany={**TYL, "wall_loops": "3", "sparse_infill_density": "8%"})
def zdjecia():
    g = Polygon([(-36, 0), (36, 0), (36, 46), (14, 46), (14, 30), (-10, 30), (-10, 14), (-36, 14)])
    g = gladko(g, 1.5)
    m = bok(g, -92, 92)
    for y, z in ((-23, 14), (2, 30), (25, 46)):
        m -= klocek(-99, 99, -1.15, 1.15, -9, 20).rotate((-10, 0, 0)).translate((0, y, z))
    return [("stojak|stand", m)]


@dom(313, "Okładka stoi oparta, a szeroka półka nie daje jej się zsunąć. Mieści też kilka płyt naraz.", "The cover leans back and the ledge keeps it in place. It also takes a few records at once.", kam=(-60, 22), tyl=False)
def winyl():
    m = pochyly(14, 118, 26, 14, 8)
    lis = prism(gladko(R(170, 12, 2).difference(unary_union([box(q * 70 - 4.2, 1.2, q * 70 + 4.2, 9) for q in (-1, 1)])), .1), 0, 4)
    b = m.bounding_box()
    X = (14.0, b[3] - 20)
    m -= suma(klocek(x, x + 4.3, -1, 1.9, -1, 20) for x in X)
    wid = suma(stoi(m, q * 70 - 4) for q in (-1, 1)) + suma(lis.transform(XZ).translate((0, x + 4.15, .8)) for x in X)
    return wiele("bok|side", m, 2) + wiele("listwa|bar", lis, 2), wid


@dom(314, "Dziesięć pudełek po 14 mm (Blu-ray, PS4, PS5). Na inne zmień `G`.", "Ten 14 mm cases (Blu-ray, PS4, PS5). For others change `G`.", kam=(-60, 24))
def gry_kons():
    G = 14.8
    w = 10 * (G + 2.4) + 2.4
    xs = [-w / 2 + 1.2 + (G + 2.4) * i for i in range(11)]
    g = R(w + 6, 104, 6)
    m = prism(g.difference(siatka(g, 20, 4, 1.1, 8)), 0, 2.4) + suma(klocek(x - 1.0, x + 1.0, -48, 48, 0, 26) - bok(gladko(box(-32, 8, 32, 60), 4), x - 2, x + 2) for x in xs) + klocek(-w / 2, w / 2, 46, 48.4, 0, 44)
    return [("stojak|rack", m)]


@dom(315, "Książka leży na szerokiej półce, a próg przytrzymuje kartki. Na książki do 3 cm grubości.", "The book sits on a deep ledge and the lip holds the pages. For books up to 3 cm thick.", kam=(-60, 24))
def czytanie():
    m = pochyly(28, 116, 34, 18, 9)
    lis = prism(gladko(R(196, 12, 2).difference(unary_union([box(q * 78 - 4.7, 1.2, q * 78 + 4.7, 9) for q in (-1, 1)])), .1), 0, 4)
    b = m.bounding_box()
    X = (10.0, b[3] - 20)
    m -= suma(klocek(x, x + 4.3, -1, 1.9, -1, 20) for x in X)
    wid = suma(stoi(m, q * 78 - 4.5) for q in (-1, 1)) + suma(lis.transform(XZ).translate((0, x + 4.15, .8)) for x in X)
    return wiele("bok|side", m, 2) + wiele("listwa|bar", lis, 2), wid


@dom(316, "Na kciuk 21 mm (`D`). Skrzydełka trzymają obie strony otwarte.", "For a 21 mm thumb (`D`). The wings hold both pages open.", kam=(-70, 40), tyl=False)
def kciuk():
    D = 21.0
    g = unary_union([affinity.scale(P(0, 0, 1, 64), 44, 17), P(0, 5, D / 2 + 4.6)])
    return [("trzymak|holder", profil(gladko(g, 6).difference(P(0, 6, D / 2, 64)), 8, 1.4))]


@dom(317, "Na małą latarkę do 16 mm (`D`). Klips wchodzi na okładkę do 5 mm, a latarka świeci na kartki.", "For a small torch up to 16 mm wide (`D`). The clip slides onto a cover up to 5 mm thick and lights the page.", kam=(-55, 28), zmiany=ZM)
def lampka_ksiazka():
    D = 16.0
    g = unary_union([box(0, 0, 3, 40), box(8, 6, 11, 40), box(0, 36, 11, 44), P(8.4, 9, 1.3), P(5.5, 44 + D / 2 + 2, D / 2 + 3)]).difference(P(5.5, 46 + D / 2, D / 2 + .1)).difference(Polygon([(5.5, 46 + D / 2), (-7, 80), (18, 80)]))
    return [("klips|clip", profil(gladko(g, .4), 24, .8))], stoi(profil(gladko(g, .4), 24, .8))


@dom(318, "Tylko zwykła żarówka LED do 9 W, nic innego. Pięć żeber wsuwasz w dwa pierścienie, dolny pierścień zakładasz na oprawkę E27 (40 mm). Drukuj z PETG. Klosz nie może dotykać żarówki.", "Only a normal LED bulb of up to 9 W, nothing else. Five ribs slide into two rings and the lower ring goes onto an E27 socket (40 mm). Print it in PETG. The shade must not touch the bulb.", kam=(-60, 16), tyl=False)
def abazur():
    r0 = 40.6 / 2
    c = krzywa2([(34, 0), (78, 24), (86, 62), (70, 104), (46, 126)], 60)
    zeb = c.buffer(4.2).union(box(22, -2, 40, 8)).union(box(34, 118, 54, 132))
    zeb = gladko(zeb, 1.4).intersection(box(20, -4, 140, 134)).difference(box(30, -9, 33.2, 2.2)).difference(box(41, 123, 44.2, 160))
    z = prism(zeb, 0, 2.4)
    d = prism(P(0, 0, 37, 96).difference(P(0, 0, r0, 96)), 0, 3) - suma(klocek(33, 40, -1.3, 1.3, -1, 9).rotate((0, 0, 72 * i)) for i in range(5))
    g = prism(P(0, 0, 48, 96).difference(P(0, 0, 40, 96)), 0, 3) - suma(klocek(39, 44.1, -1.3, 1.3, -1, 9).rotate((0, 0, 72 * i)) for i in range(5))
    Z = z.rotate((90, 0, 0)).translate((0, 1.2, 0))
    return [("zebra|ribs", suma(z.translate((42 * i, 0, 0)) for i in range(5)), 5)] + [("pierscien_dolny|lower_ring", d), ("pierscien_gorny|upper_ring", g)], suma(Z.rotate((0, 0, 72 * i)) for i in range(5)) + d.translate((0, 0, -.8)) + g.translate((0, 0, 123))


@dom(319, "Odcinki po 24 cm: dwa korytka i dwie pokrywki. Korytko przykręcasz albo naklejasz, pokrywka wskakuje. Na przewody niskiego napięcia i HDMI. Kabli 230 V nie przerabiaj samemu.", "24 cm sections: two channels and two covers. Screw or tape the channel, the cover snaps on. For low voltage and HDMI cables. Don't modify mains wiring yourself.", kam=(-50, 30), tyl=False)
def korytko():
    a = unary_union([box(-13, 0, 13, 1.8), box(-13, 0, -11.4, 13), box(11.4, 0, 13, 13), Polygon([(-13, 11), (-13.8, 12), (-13, 13)]), Polygon([(13, 11), (13.8, 12), (13, 13)])])
    b = unary_union([box(-15, 0, 15, 1.6), box(-15, 0, -13.35, 7), box(13.35, 0, 15, 7), Polygon([(-13.4, 4.2), (-12.8, 5.2), (-13.4, 6.4)]), Polygon([(13.4, 4.2), (12.8, 5.2), (13.4, 6.4)])])
    A, B = bok(a, -120, 120) - suma(walec(2.1, -1, 9, x, 0, n=24) for x in (-90, 0, 90)), bok(b, -120, 120)
    return wiele("korytko|channel", A, 2) + wiele("pokrywka|cover", B, 2), A.rotate((90, 0, 0)) + B.rotate((-90, 0, 0)).translate((40, -15.4, 0))


@dom(320, "Na listwę do 22 x 6 cm. Dwa boki i kratka przepuszczają powietrze. Nie zwijaj w środku kabli grzejnika ani czajnika. Najlepiej z PETG.", "For a power strip up to 22 x 6 cm. The lattice on both sides lets air through. Don't coil cables of heaters or kettles inside. PETG is best.", kam=(-60, 28), tyl=False)
def skrzynka():
    m = kosz(236, 104, 86, 12, 1.6, 1.8, 20, 4)
    o = gladko(Polygon([(-20, 46), (20, 46), (20, 99), (-20, 99)]), 8).union(box(-20, 70, 20, 99))
    m += (bok(o.buffer(4).intersection(box(-99, 0, 99, 86)), 116.4, 118) + bok(o.buffer(4).intersection(box(-99, 0, 99, 86)), -118, -116.4))
    m -= bok(o, 110, 124) + bok(o, -124, -110)
    return [("skrzynka|box", m)]


@dom(321, "Rozstaw śrub 60 mm (`B`), śruba M6. Telewizory mają bardzo różne mocowania: zmierz, a do ekranu powyżej 32 cali kup nogi metalowe.", "Bolts 60 mm apart (`B`), M6. TV mounts differ a lot: measure first, and for screens above 32 inches buy metal feet.", kam=(-56, 22), tyl=False, zmiany={**TYL, "wall_loops": "7", "sparse_infill_density": "30%"})
def nogi_tv():
    B = 60.0
    g = gladko(unary_union([Polygon([(-110, 0), (110, 0), (106, 10), (24, 26), (16, 100), (-16, 100), (-24, 26), (-106, 10)])]), 6)
    m = fazowany(g, 0, 22, 2) - suma(walec(3.3, -1, 40, 0, y, n=32) + walec(6.4, 14, 40, 0, y, n=48) for y in (90 - B, 90))
    return wiele("noga|foot", m, 2), stoi(m) + stoi(m, 200)


@dom(322, "Mieści pięć świeczek LED i pudełko zapałek. Wieko się wysuwa. Prawdziwych świec nie zapalaj na wydruku.", "Holds five LED tea lights and a box of matches. The lid slides off. Never burn real candles on a print.", kam=(-60, 32), tyl=False)
def noc():
    m, v = z_wiekiem(184, 62, 42)
    m += klocek(-28, -26.8, -31.5, 31.5, 1, 42)
    return [("pudelko|box", m), ("wieko|lid", v)], m + v.translate((60, 0, 43.4))


@dom(323, "Cztery kostki z cyframi i dwukropek: ustawiasz godzinę ręcznie. Prezent dla kogoś, kto się zawsze spóźnia.", "Four digit cubes and a colon: you set the time by hand. A gift for someone who is always late.", kam=(-68, 22), tyl=False)
def zegar():
    a = 40.0
    OBR = [(90, 0, 0), (90, 0, 90), (90, 0, 180), (90, 0, 270), (0, 0, 0), (180, 0, 0)]
    def kostka(z):
        k = fazowany(R(a, a, 3), -a / 2, a / 2, 1.6)
        for t, o in zip(z, OBR):
            k -= prism(affinity.translate(napis(t, 25), 0, -12.5), a / 2 - .8, a).rotate(o)
        return k.translate((0, 0, a / 2))
    K = [kostka(z) for z in ("012345", "012389", "012345", "456789")]
    t = fazowany(R(200, 58, 8), 0, 14, 1.4)
    X = (-73, -31.6, 31.6, 73)
    t -= suma(klocek(x - 20.4, x + 20.4, -20.4, 20.4, 5, 30) for x in X)
    d = prism(R(8, 12, 2), 0, 34) - przod(P(0, 12, 2).union(P(0, 24, 2)), -9, -5.2)
    wid = t + suma(k.translate((x, 0, 5.1)) for k, x in zip(K, X)) + d.translate((0, 0, 13.9))
    return [("podstawka|base", t + d.translate((0, 0, 13.9)))] + [(f"kostka_{i + 1}|cube_{i + 1}", k) for i, k in enumerate(K)], wid


@dom(324, "Osłona na kostkę chusteczek 12 x 12 x 13 cm. Nakładasz ją z góry.", "A cover for cube boxes of 12 x 12 x 13 cm. It slides on from above.", kam=(-58, 30), tyl=False)
def chusteczki():
    g = R(128, 128, 12)
    m = fazowany(g, 0, 140, 1).trim_by_plane((0, 0, -1), -136) - prism(g.buffer(-1.6, 16), 2, 200)
    m -= prism(affinity.scale(P(0, 0, 1, 64), 38, 17), -1, 9)
    q = siatka(box(-50, 14, 50, 126), 26, 6, 1.3, 4)
    return [("oslona|cover", m - przod(q, -99, 99) - bok(q, -99, 99))], (m - przod(q, -99, 99) - bok(q, -99, 99)).rotate((180, 0, 0)).translate((0, 0, 136))


@dom(325, "Kładziesz pod tylną nogę kanapy, do 70 mm średnicy (`D`). Wysoki rant opiera się o listwę przy ścianie. Pod spód przyklej filc albo gumę. Dwie sztuki.", "It goes under the back leg of the sofa, up to 70 mm wide (`D`). The high rim rests against the skirting board. Stick felt or rubber underneath. You get two.", kam=(-60, 32), tyl=False, zmiany={**TYL, "wall_loops": "5"})
def kanapa():
    D = 70.0
    g = P(0, 0, D / 2 + 5, 96).union(box(-30, 0, 30, D / 2 + 34).buffer(-4).buffer(4))
    m = fazowany(g, 0, 22, 1.4) - walec(D / 2 + .5, 5, 40, n=96) - prism(gladko(box(-22, D / 2 + 9, 22, D / 2 + 26), 3), 5, 40)
    return wiele("stoper|stopper", m, 2), m + m.translate((100, 0, 0))


@dom(328, "Okulary wiszą na nim za mostek, szkłami od blatu.", "The glasses hang on the nose by the bridge, with the lenses off the table.", kam=(-50, 18), tyl=False)
def nos():
    b = fazowany(P(0, 0, 40, 96), 0, 7, 1.4)
    s_ = Manifold.batch_hull([walec(17, 6.9, 7, 0, 6), Manifold.sphere(11, 48).translate((0, 0, 78))])
    n = Manifold.batch_hull([Manifold.sphere(6, 32).translate((0, -8, 86)), Manifold.sphere(9.5, 32).translate((0, -26, 54)), Manifold.sphere(7, 32).translate((8, -16, 48)), Manifold.sphere(7, 32).translate((-8, -16, 48)), walec(10, 24, 25, 0, 0)])
    return [("nos|nose", b + s_ + n)]


@dom(329, "Telefon leży poziomo i ładuje się jak zegar przy łóżku. Kabel wychodzi z boku.", "The phone lies sideways and charges like a bedside clock. The cable comes out at the side.", kam=(-58, 24))
def budzik():
    m = pochyly(22, 62, 13, 9, 112)
    return [("stojak|stand", m)], stoi(m, -56)


@dom(331, "Na półkę 18 mm (`T`). Dziesięć małych haczyków na sznurek lampek.", "For an 18 mm shelf (`T`). Ten small hooks for a string of lights.", kam=(-60, 30), tyl=False)
def lampki():
    T = 18.0
    g = unary_union([box(-2.4, -2.4, 0, T + 2.4), box(-2.4, T, 16, T + 2.4), box(-2.4, -2.4, 16, 0), P(14.6, T + .1, .9), krzywa2([(-1, 2), (-7, -1), (-10, 5), (-9, 9)], 30).buffer(1.2)])
    m = prism(gladko(g, .3), 0, 9)
    return wiele("haczyk|hook", m, 10), rowno([m] * 10, 36, 5)


@dom(332, "Dwanaście kapturków: 5, 8 i 12 mm. Trzymają się na kawałku taśmy dwustronnej. Nie zaklejaj otworów wentylacyjnych.", "Twelve caps: 5, 8 and 12 mm. They stay on with a bit of double-sided tape. Don't cover vents.", kam=(-70, 48), tyl=False)
def dioda():
    out = []
    for d in (5, 8, 12):
        m = fazowany(P(0, 0, d / 2 + 3.4, 64), 0, 2.4, .6) - walec(d / 2, 1.2, 9, n=48)
        out += [(f"kapturek_{d}_{i + 1}|cap_{d}_{i + 1}", m) for i in range(4)]
    return out, rowno([m for _, m in out], 24, 4)


@dom(333, "Osłona na głośniczek budzika do 60 mm (`D`). Obracasz tarczę i zasłaniasz otwory, więc sam ustawiasz głośność.", "A cover for an alarm speaker up to 60 mm wide (`D`). Turn the dial to close the holes, so you set the volume yourself.", kam=(-65, 40), tyl=False)
def tlumik():
    t, d = obrotowe(24, 4.0)
    w = unary_union([przes(Polygon([(0, 0), (21, -6), (21, 6)]), 0, 0, 60 * i) for i in range(6)]).difference(P(0, 0, 6)).buffer(-.6)
    m = fazowany(P(0, 0, 33, 96), 0, 4, .6) - d
    pod = prism(P(0, 0, 33, 96).difference(P(0, 0, 30, 96)), 3.9, 9)
    return [("tlumik|muffler", m + pod + (t - prism(w, -1, 9)), 2)]


@dom(334, "Cztery klipsy dwuczęściowe. Od środka wkładasz grzybek w róg kołdry, a z zewnątrz pierścień. Zdejmij je przed praniem.", "Four two-part clips. The button goes inside the corner of the duvet and the ring snaps over it from outside. Take them off before washing.", kam=(-65, 42), tyl=False, zmiany=ZM)
def koldra():
    a = obrot([(0, 0), (13, 0), (14, 1), (14, 2.4), (6, 3.4), (6, 5.4), (8, 7), (7.2, 9.4), (0, 9.6)], 64)
    b = P(0, 0, 15).difference(P(0, 0, 7.1)).difference(unary_union([przes(box(6, -.8, 11.5, .8), 0, 0, 60 * i) for i in range(6)]))
    b = fazowany(b, 0, 3.4, .8)
    return wiele("grzybek|button", a, 4) + wiele("pierscien|ring", b, 4), suma(a.translate((38 * i, 0, 0)) + b.translate((38 * i, 40, 0)) for i in range(4))


@dom(335, "Cztery klipsy na róg prześcieradła. Łączysz je po skosie pod materacem gumką do bielizny 20 mm.", "Four clips for the corners of the sheet. Join them under the mattress with 20 mm elastic.", kam=(-65, 42), tyl=False, zmiany=ZM)
def przescieradlo():
    g = gladko(R(40, 62, 8), 1).difference(box(-10.6, 20, 10.6, 24)).difference(unary_union([P(0, -8, 8), Polygon([(-3.4, -6), (3.4, -6), (2.2, 12), (-2.2, 12)])]))
    a = fazowany(g, 0, 3.4, .8)
    k = obrot([(0, 0), (9, 0), (9.6, 1), (9.6, 2), (2.6, 3.4), (2.6, 7.6), (5.6, 9), (5.6, 10), (0, 10)], 64)
    return wiele("ramka|frame", a, 4) + wiele("guzik|button", k, 4), suma(a.translate((52 * i, 0, 0)) + k.translate((52 * i, -56, 0)) for i in range(4))


@dom(336, "Podnosi o 5 cm, na nogi do 60 mm (`D`). Cztery sztuki. Najpierw postaw łóżko bez nikogo i sprawdź po jednym dniu, czy nic nie pęka. Na wydruku jeszcze niesprawdzone.", "Raises the bed by 5 cm, for legs up to 60 mm wide (`D`). You get four. Leave the empty bed on them for a day first and check for cracks. Not yet tested on a real print.", kam=(-60, 28), tyl=False, zmiany={**TYL, "wall_loops": "6", "sparse_infill_density": "15%"})
def lozko():
    D = 60.0
    m = Manifold.batch_hull([prism(R(92, 92, 14), 0, 1), prism(R(78, 78, 14), 67, 68)]) - walec(D / 2 + .6, 50, 99, n=96)
    m -= walec(22, -1, 32, n=64) + walec(22, 31.9, 44, r2=11, n=64)
    return wiele("stopka|riser", m, 4), rowno([m] * 4, 124, 2)


@dom(337, "Na dwie listwy stelaża albo ramy obok siebie, do 45 mm grubości (`G`). Dwie sztuki, u góry i u dołu łóżka.", "Clamps two bed frame rails side by side, up to 45 mm in total (`G`). You get two, for the head and the foot.", kam=(-55, 26), tyl=False, zmiany={**TYL, "wall_loops": "6"})
def materace():
    G = 45.0
    g = unary_union([box(-6, 0, 0, 72), box(G, 0, G + 6, 72), box(-6, -7, G + 6, 0), P(1.0, 64, 2.4), P(G - 1.0, 64, 2.4), Polygon([(0, 0), (8, 0), (0, 8)]), Polygon([(G, 0), (G - 8, 0), (G, 8)])])
    m = profil(g, 40, 1.4)
    return wiele("lacznik|joiner", m, 2), stoi(m) + stoi(m, 120)


@dom(338, "Na listwę 53 x 8 mm (`A`, `B`), rozstaw kołków 40 mm. Zmierz stelaż. Drukuj z PETG, bo mocno pracuje. Cztery sztuki.", "For a 53 x 8 mm slat (`A`, `B`), pegs 40 mm apart. Measure your bed. Use PETG, it takes a lot of flexing. You get four.", kam=(-55, 28), tyl=False, zmiany={**TYL, "wall_loops": "5"})
def stelaz():
    A, B = 53.6, 8.5
    m = fazowany(R(A + 7, B + 8, 3), 0, 44, .8) - prism(R(A, B, 1), 4, 60)
    # kolki z plaskim bokiem na osobnej plytce na wcisk
    m -= suma(klocek(x - 5.1, x + 5.1, B / 2 - .1, B / 2 + 5, 10, 20.2) for x in (-20, 20))
    k = klocek(-5, 5, -5, 5, 0, 4.0) + walec(4.4, 3.9, 18, r2=4.1, n=40)
    return wiele("zaslepka|cap", m, 4) + wiele("kolek|peg", k, 8), m + suma(k.rotate((-90, 0, 0)).translate((x, B / 2, 15.1)) for x in (-20, 20))


@dom(339, "Zakręcane, z oczkiem na klucze. Mieści dwie pary zatyczek z pianki.", "Screw-top, with a key loop. Holds two pairs of foam plugs.", kam=(-60, 28), tyl=False, zmiany=ZM)
def zatyczki():
    f = P(.7, 0, 12.4, 64)
    a = fazowany(fala(16.4, .5, 14), 0, 30, 1) + skret(f, 9, 360 * 9 / 3.2, co=.25).translate((0, 0, 29.9)) - walec(10.4, 2, 60, n=64)
    b = fazowany(fala(16.4, .5, 14), 0, 13, 1) - skret(f.buffer(.36), 11, 360 * 11 / 3.2, co=.25).translate((0, 0, 2.4)) + prism(P(0, 20, 7).difference(P(0, 21, 3.4)), 0, 4) - walec(12, 2.4, 3)
    return [("pojemnik|case", a), ("nakretka|cap", b)], a + b.rotate((180, 0, 0)).translate((0, 0, 43.6))


@dom(340, "Płaskie pudełko 22 x 10 x 3 cm z wysuwanym wiekiem.", "A flat 22 x 10 x 3 cm box with a sliding lid.", kam=(-60, 34), tyl=False)
def opaska():
    m, v = z_wiekiem(214, 96, 26)
    return [("etui|case", m), ("wieko|lid", v)], m + v.translate((70, 0, 27.4))


@dom(341, "Sierp stoi na podstawce, a za nim świeczka LED 38 mm. Tylko LED: prawdziwy ogień stopi plastik.", "The crescent stands on its base with a 38 mm LED tea light behind it. LED only: a real flame melts the plastic.", kam=(-72, 16), tyl=False)
def ksiezyc():
    k = P(0, 74, 72, 128).difference(P(30, 84, 58, 128))
    kr = unary_union([P(x, y, r).difference(P(x, y, r - 1.2)) for x, y, r in ((-50, 72, 9), (-42, 40, 6.5), (-46, 104, 7), (-18, 22, 7), (-26, 128, 5), (4, 10, 4.4))])
    m = fazowany(k.union(box(-30, -5, 30, 10)), 0, 6, .8) - prism(kr.intersection(k.buffer(-1)), 5, 9)
    b = fazowany(P(0, 10, 46, 96), 0, 12, 1.4) - klocek(-30.1, 30.1, -16.1, -9.9, 4, 30) - walec(19.6, 3, 40, 0, 22, n=96)
    return [("ksiezyc|moon", m), ("podstawka|base", b)], b + m.transform(XZ).translate((0, -10, 9))


@dom(342, "Na latarkę do 28 mm (`D`). Świecisz w sufit w ciemnym pokoju: im dalej od latarki, tym większe gwiazdy.", "For a torch up to 28 mm wide (`D`). Point it at the ceiling in a dark room: the farther away, the bigger the stars.", kam=(-60, 36), tyl=False)
def gwiazdy():
    D = 28.0
    q = np.random.default_rng(12)
    m = obrot([(0, 0), (D / 2 + 2.4, 0), (D / 2 + 2.4, 40), (D / 2 + .1, 40), (D / 2 - .4, 14), (D / 2 - 1.6, 12), (D / 2 - 1.6, 1.0), (0, 1.0)], 96)
    st = []
    while len(st) < 26:
        x, y, r = q.uniform(-11, 11), q.uniform(-11, 11), q.uniform(.6, 1.5)
        if np.hypot(x, y) < 11 - r and all(np.hypot(x - a, y - b) > r + c + .9 for a, b, c in st):
            st.append((x, y, r))
    m -= prism(unary_union([Polygon([(x + (r if i % 2 == 0 else r * .45) * np.cos(np.pi * i / 5), y + (r if i % 2 == 0 else r * .45) * np.sin(np.pi * i / 5)) for i in range(10)]) for x, y, r in st]), -1, 2)
    return [("nakladka|cap", m)]


@dom(343, "Na deskę wezgłowia do 26 mm (`T`). Szeroki hak trzyma szlafrok i bluzę.", "For a headboard up to 26 mm thick (`T`). The wide hook takes a robe and a hoodie.", kam=(-50, 24), zmiany=ZM)
def szlafrok():
    T = 26.0
    m = zawieszka(T, 30, 44, krzywa2([(-2, -24), (-6, -44), (-18, -52), (-32, -46), (-37, -30)], 50).buffer(4.2), 26, 4)
    return wiele("hak|hook", m, 2), stoi(m) + stoi(m, 90)


@dom(344, "Trzy książki stoją lekko pochylone, okładką do Ciebie.", "Three books lean back with their covers facing you.", kam=(-60, 26), zmiany={**TYL, "wall_loops": "3", "sparse_infill_density": "8%"})
def biezace():
    g = gladko(unary_union([box(-62, 0, 62, 5)] + [Polygon([(x, 0), (x + 5, 0), (x + 17, 62), (x + 13, 62)]) for x in (-62, -22, 18)] + [Polygon([(50, 0), (62, 0), (62, 5), (28, 40), (26, 32)])]), 1.2)
    m = prism(g, 0, 118)
    return [("stojak|stand", m)], stoi(m, -59)


@dom(345, "Zegarek kładziesz na wałku, pierścionki na kołku, resztę obok.", "The watch goes on the roll, rings on the peg and the rest beside them.", kam=(-60, 32), tyl=False)
def bizuteria():
    g = R(196, 104, 22)
    m = fazowany(g, 0, 17, 1).trim_by_plane((0, 0, -1), -16) - prism(g.buffer(-1.8, 16), 1.8, 40)
    m += walec(9, 1.7, 44, 66, 18, r2=3.4) + Manifold.sphere(4.6, 32).translate((66, 18, 45))
    m += przod(gladko(affinity.scale(P(0, 0, 1, 64), 27, 21).intersection(box(-40, -1, 40, 40)).union(box(-27, -1, 27, 1)), 1), -24, 24).translate((-52, 6, 1.8))
    return [("tacka|tray", m)]


@dom(346, "Dwa stopnie na flakony do 60 mm.", "Two steps for bottles up to 60 mm wide.", kam=(-60, 28))
def perfumy():
    t = spodek(214, 74, 9, 8, False)
    b = nozki_stolu(214, 74, 44)
    return [("polka|shelf", b[0])] + wiele("noga|leg", b[1], 2) + [("tacka|tray", t)], b[2] + t.translate((0, -78, 0))


@dom(347, "Na wezgłowie do 26 mm (`T`). Wentylator USB 10-12 cm stoi na półce z rantem i nie spadnie w nocy.", "For a headboard up to 26 mm thick (`T`). A 10 to 12 cm USB fan stands on the shelf and the rim keeps it from falling at night.", kam=(-54, 26), zmiany=ZM)
def wentylator():
    T = 26.0
    g = unary_union([box(-5, -78, 0, 5), box(-5, 0, T + 5, 5), box(T + .4, -44, T + 5, 5), P(T + .6, -40, 1.2), box(-112, -30, 0, -25), Polygon([(-5, -78), (-5, -27), (-104, -27), (-104, -31)])])
    g = g.difference(gladko(Polygon([(-11, -62), (-11, -35), (-66, -35)]), 1.5)).union(box(-94, -27, -76, -22.8)).union(box(-34, -27, -16, -22.8))
    m = profil(g, 5)
    q = R(120, 110, 10)
    t = prism(q, 0, 2.2) + prism(q.difference(q.buffer(-1.8)), 2, 16)
    t -= suma(klocek(s * 40 - 2.6, s * 40 + 2.6, y - 9.12, y + 9.12, -1, 5) for s in (-1, 1) for y in (-26, 34))
    return wiele("wspornik|bracket", m, 2) + [("polka|shelf", t)], suma(stoi(m, s * 40 - 2.5) for s in (-1, 1)) + t.translate((0, -59, -25))


@dom(348, "Cztery wózki narożne pod pudło. Osie to kawałki pręta albo śruby M5 x 40. Koła drukują się osobno.", "Four corner carriages for a box. The axles are pieces of rod or M5 x 40 bolts. The wheels print separately.", kam=(-55, 28), tyl=False, zmiany=ZM)
def kolka():
    p = fazowany(R(66, 46, 6), 0, 4, .8) - suma(walec(2.2, -1, 9, x, y, n=24) for x in (-26, 26) for y in (-16, 16))
    p += suma(bok(gladko(Polygon([(-13, 3), (13, 3), (8, 26), (-8, 26)]), 2).difference(P(0, 18, 2.65).union(Polygon([(-1.9, 19.9), (1.9, 19.9), (0, 21.8)]))), x, x + 5) for x in (-15, 10))
    k = obrot([(2.7, 0), (13.4, 0), (14.4, 1), (14.4, 17), (13.4, 18), (2.7, 18)], 96)
    return wiele("wozek|carriage", p, 4) + wiele("kolo|wheel", k, 4), p.rotate((180, 0, 0)).translate((0, 0, 34)) + k.rotate((0, 90, 0)).translate((-9, 0, 16))


@dom(349, "Zasłonkę przesuwasz: raz widać jedno, raz drugie. Na taśmę albo dwa magnesy.", "Slide the shutter to show one or the other. Fix it with tape or two magnets.", kam=(-80, 46), tyl=False)
def cisza(en=False):
    m = przesuwka(*(("COME IN", "ASLEEP") if en else ("WEJDŹ", "ŚPIĘ")))
    return [("tabliczka|sign", m, 2)]


@dom(350, "Siedem nocy. Suwak w prawo, jeśli położyłeś się przed północą. W niedzielę zaczynasz od nowa.", "Seven nights. Slide right if you were in bed before midnight. Start again on Sunday.", kam=(-78, 48), tyl=False)
def sen(en=False):
    m, n = suwaki("MONDAY TUESDAY WEDNESDAY THURSDAY FRIDAY SATURDAY SUNDAY".split() if en else "PONIEDZIAŁEK WTOREK ŚRODA CZWARTEK PIĄTEK SOBOTA NIEDZIELA".split(), 1, 8, 66, 18)
    return [("tabliczka|board", m, n)]
