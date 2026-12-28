"""Szafa, ubrania, przedpokoj i buty: 252-300."""
from .domowe import *  # noqa: F403

ZM = {**TYL, "wall_loops": "4"}
WK = (" Przykręcasz na wkręty 4 mm albo naklejasz na mocną taśmę dwustronną.", " Fix it with 4 mm screws or strong double-sided tape.")


@dom(252, "Na wieszak grubości do 6 mm (`G`). Ząbki trzymają bluzkę. Pięć par.", "For hangers up to 6 mm thick (`G`). The teeth hold the top. Five pairs.", kam=(-60, 36), tyl=False)
def antyposlizg():
    G = 6.2
    g = unary_union([P(0, 0, G / 2 + 1.8), Polygon([(-G / 2 - 1.8, 0), (G / 2 + 1.8, 0), (G / 2 + 1.0, -9), (-G / 2 - 1.0, -9)])]).difference(P(0, 0, G / 2)).difference(Polygon([(-G / 2, 0), (G / 2, 0), (G / 2 - .7, -20), (-G / 2 + .7, -20)]))
    g = g.union(unary_union([przes(Polygon([(-1.2, 0), (1.2, 0), (0, 2.2)]), (G / 2 + 1.5) * np.sin(q), (G / 2 + 1.5) * np.cos(q), -np.degrees(q)) for q in np.radians((-60, -20, 20, 60))]))
    m = prism(g, 0, 46)
    return wiele("nakladka|grip", m, 10), rowno([m] * 10, 24, 5)


@dom(254, "Dwanaście kółek na jednym wieszaku. Krawat albo szalik przewlekasz przez kółko, więc nie ma zagniecenia.", "Twelve rings on one hanger. Pull a tie or scarf through a ring, so there is no crease.", kam=(-75, 24), tyl=False)
def krawaty():
    g = [P(-14, 78, 25).difference(P(-14, 78, 16.4)).difference(box(-60, 40, -14, 78)), box(-7, 20, 7, 60)]
    X = [(x, y) for y, L in ((0, (-88, -44, 0, 44, 88)), (-40, (-66, -22, 22, 66)), (-80, (-44, 0, 44))) for x in L]
    g += [P(x, y, 23.4) for x, y in X]
    m = unary_union(g).difference(unary_union([P(x, y, 18.4, 32) for x, y in X]))
    return [("wieszak|hanger", profil(m, 5, .8))], profil(m, 5, .8).transform(XZ)


@dom(255, "Trzy haki jeden pod drugim. Czapkę wieszasz za zapięcie albo kładziesz na łuku." + WK[0], "Three hooks in a column. Hang a cap by its strap or rest it on the curve." + WK[1], kam=(-52, 20), zmiany=ZM)
def czapki():
    m = fazowany(R(46, 236, 10), 0, 5, .8)
    k = bok(gladko(unary_union([krzywa2([(0, 3), (3, 26), (12, 44), (22, 48)], 40).buffer(4), Polygon([(-4, 3), (4, 3), (-3, 24), (-14, 3)])]), 1), -11, 11)
    m += suma(k.translate((0, y, 0)) for y in (-86, -8, 70)).trim_by_plane((0, 0, 1), 0)
    m -= suma(walec(2.3, -1, 9, 0, y, n=24) + walec(2.3, 2.8, 5.05, 0, y, r2=4.6, n=32) for y in (-108, 108))
    return [("listwa|rail", m)], m.rotate((90, 0, 0))


@dom(256, "Na drążek do 30 mm. Sześć tabliczek: dom, szkoła, sport, zima, lato i do prania.", "For a rail up to 30 mm. Six tags: home, school, sport, winter, summer and laundry.", kam=(-78, 46), tyl=False)
def separatory(en=False):
    T = "HOME SCHOOL SPORT WINTER SUMMER LAUNDRY".split() if en else ["DOM", "SZKOŁA", "SPORT", "ZIMA", "LATO", "PRANIE"]
    out = []
    for i, t in enumerate(T):
        g = P(0, 0, 38, 96).union(affinity.translate(R(74, 24, 6), 0, -34)).difference(P(0, 6, 15.6, 64)).difference(Polygon([(0, 6), (60, 14), (60, -6)]))
        out.append((f"tabliczka_{i + 1}|tag_{i + 1}", profil(gladko(g, 1), 2.6, .4) - prism(affinity.translate(zmiesc(t, 11, 64), 0, -34), 1.8, 9)))
    return out, rowno([m for _, m in out], 84, 3)


@dom(258, "Moduł 20 x 15 cm na koszulki złożone w kostkę i postawione na sztorc. Dostawiasz kolejne obok.", "A 20 x 15 cm module for shirts folded small and standing up. Add more next to it.", kam=(-58, 30))
def koszulki():
    return [("pudelko|box", kosz(200, 150, 130, 10, 1.4, 1.2, 22, 4))]


@dom(259, "Na półkę 18 mm (`T`). Ścianka 22 x 18 cm rozdziela stosy, a klips trzyma ją za brzeg.", "For an 18 mm shelf (`T`). The 22 x 18 cm wall separates the stacks and the clip holds the edge.", kam=(-40, 22))
def swetry():
    T = 18.0
    g = unary_union([gladko(Polygon([(0, 0), (178, 0), (178, 40), (60, 214), (0, 214)]), 12), box(0, 0, 178, 14)])
    s = g.difference(siatka(g, 30, 6, 1.2, 12)).union(box(-6, -T - 6, 0, 30)).union(box(-6, -T - 6, 46, -T - .4)).union(P(44, -T - .5, 1.2))
    m = prism(gladko(s, .4), 0, 3) + prism(unary_union([box(-6, -T - 6, 0, 20), box(-6, -T - 6, 46, -T - .4), P(44, -T - .5, 1.2), box(-6, 0, 120, 3)]), 0, 26)
    return [("scianka|divider", m)], stoi(m)


@dom(260, "Na drążek do 30 mm. Szeroki dolny hak nie gniecie paska torby. Trzy sztuki.", "For a rail up to 30 mm. The wide lower hook is gentle on the strap. You get three.", kam=(-70, 24), tyl=False, zmiany={**TYL, "wall_loops": "6"})
def torebka():
    g = krzywa2([(-18, 60), (-14, 76), (2, 82), (17, 74), (19, 58), (8, 38), (-6, 20), (-20, -2), (-16, -24), (4, -32), (22, -22), (26, -6)], 120).buffer(4.6)
    m = fazowany(gladko(g, .6), 0, 16, 2)
    return wiele("hak|hook", m, 3), suma(m.transform(XZ).translate((66 * i, 0, 0)) for i in range(3))


@dom(261, "Pięć par na listwach, zauszniki wsuwasz w szczeliny." + WK[0], "Five pairs on bars, with the arms tucked behind." + WK[1], kam=(-56, 16), tyl=False)
def okulary():
    m = plyta(150, 236, False) - prism(siatka(R(122, 210, 6), 26, 6, 1.2, 4), -1, 9)
    for i in range(5):
        y = 92 - 46 * i
        m += prism(box(-75, y - 6, 75, y + 6), 0, 4.5) + bok(gladko(Polygon([(y - 6, 3), (y + 5, 3), (y + 13, 26), (y + 20, 27), (y + 20, 31), (y + 9, 31)]), 1), -20, 20)
    m -= suma(walec(2.3, -1, 9, x, y, n=24) + walec(2.3, 2.3, 4.6, x, y, r2=4.6, n=32) for x in (-64, 64) for y in (-108, 108))
    return [("listwa|rack", m)], m.rotate((90, 0, 0))


@dom(262, "Wałek mieści trzy zegarki z paskiem na nadgarstek od 15 cm. Boki na wcisk.", "The roll holds three watches with straps for wrists from 15 cm. The sides press on.", kam=(-58, 24), tyl=False)
def zegarki():
    w = affinity.scale(P(0, 0, 1, 64), 30, 23)
    b = gladko(Polygon([(-42, -58), (42, -58), (26, 14), (-26, 14)]).union(w.buffer(6)), 5).difference(gladko(Polygon([(-22, -58), (22, -58), (12, -34), (-12, -34)]), 4))
    b = fazowany(b, 0, 6, 1) - prism(w.buffer(.15), 2, 9)
    v = prism(w.difference(w.buffer(-2.4)), 0, 188)
    wid = v.rotate((90, 0, 90)).translate((-94, 0, 58)) + stoi(b, -98, 0, 58) + stoi(b.mirror((0, 0, 1)), 98, 0, 58)
    return [("walek|roll", v)] + wiele("bok|side", b, 2), wid


@dom(263, "Koniec sznurka wkładasz w ucho, zaciskasz pierścień i przepychasz igłę przez kaptur. Dwa rozmiary.", "Put the end of the cord into the eye, slide the ring over it and push the needle through the hood. Two sizes.", kam=(-72, 40), tyl=False, zmiany=ZM)
def sznurek():
    f = lambda L, w: profil(gladko(unary_union([box(-L / 2, -w / 2, L / 2, w / 2), P(-L / 2, 0, w / 2 + .4), P(L / 2 - 3, 0, w / 2 + 1.6)]), .6).difference(affinity.translate(R(10, w * .5, w * .24), L / 2 - 4, 0)), 3.4, .8)
    return [("dluga|long", f(150, 7)), ("krotka|short", f(95, 5.4))], f(150, 7) + f(95, 5.4).translate((0, 20, 0))


@dom(264, "Na sznurek 5 mm (`D`). Wciskasz sznurek do środka na kropli kleju albo robisz na nim supełek przed końcówką. Osiem sztuk.", "For a 5 mm cord (`D`). Push the cord in, or tie a knot before the end so it can't pull out. You get eight.", kam=(-60, 40), tyl=False)
def koncowki_sz():
    D = 5.0
    m = obrot([(1.5, 0), (3.4, 0), (4.4, 1.4), (4.4, 21), (3.6, 22.4), (D / 2 + .1, 22.4), (D / 2 + .1, 9), (3.0, 8), (3.0, 3.4), (1.5, 1.8)], 48)
    return wiele("koncowka|end", m, 8), rowno([m] * 8, 16, 4)


@dom(265, "Średnice 11, 15, 18, 20 i 23 mm, po cztery sztuki. Pierz do 40 stopni i nie prasuj po guzikach.", "Diameters 11, 15, 18, 20 and 23 mm, four of each. Wash up to 40 degrees and don't iron over them.", kam=(-75, 50), tyl=False, zmiany=ZM)
def guziki():
    out = []
    for d in (11, 15, 18, 20, 23):
        g = P(0, 0, d / 2, 64).difference(unary_union([P(x * max(1.5, d * .09), y * max(1.5, d * .09), .85, 12) for x in (-1, 1) for y in (-1, 1)]))
        m = fazowany(g, 0, 2.8, .4) - prism(P(0, 0, d * .34).difference(unary_union([P(x * max(1.5, d * .09), y * max(1.5, d * .09), .85, 12) for x in (-1, 1) for y in (-1, 1)])), 2.2, 9)
        out += [(f"guzik_{d}_{i + 1}|button_{d}_{i + 1}", m) for i in range(4)]
    return out, rowno([m for _, m in out], 28, 4)


@dom(266, "Zbierasz materiał z tyłu i wsuwasz fałdę w szczelinę. Dwie sztuki.", "Gather the fabric at the back and slide the fold into the slot. You get two.", kam=(-72, 44), tyl=False, zmiany=ZM)
def klips_koszulka():
    g = gladko(R(86, 26, 12), 1).difference(unary_union([box(-28, -.9, 60, .9), P(-28, 0, 3.4), Polygon([(32, 0), (60, 10), (60, -10)])])).union(unary_union([P(-12 + 14 * i, 1.7 if i % 2 else -1.7, 1.4) for i in range(4)]))
    m = profil(g, 6, 1)
    return wiele("klips|clip", m, 2), m + m.translate((0, 40, 0))


@dom(267, "Dwie połówki zatrzaskujesz na suwaku przez jego otwór. Cztery komplety.", "Two halves snap together through the hole of the slider. Four sets.", kam=(-75, 46), tyl=False, zmiany=ZM)
def zamek_ub():
    g = gladko(R(36, 11, 4.6), .5)
    k = [(-4, 1.7), (8, 1.7), (-13.6, 1.0)]
    a = fazowany(g, 0, 2.2, .5) + suma(walec(r - .08, 2.1, 4.0, x, 0, r2=r - .2, n=32) for x, r in k[:2]) + walec(.95, 2.1, 4.0, -13.6, 0, n=24)
    b = fazowany(g, 0, 2.4, .5) - suma(walec(r + .02, .5, 9, x, 0, n=32) for x, r in k[:2]) - walec(1.1, .5, 9, -13.6, 0, n=24)
    return wiele("gora|top", a, 4) + wiele("dol|bottom", b, 4), suma((a if i % 2 else b).translate((44 * (i // 2), 18 * (i % 2), 0)) for i in range(8))


@dom(268, "Długość 24 cm, więc nie trzeba się schylać tak nisko. Otwór na haczyk.", "24 cm long, so there is less bending down. It has a hanging hole.", kam=(-60, 34), tyl=False, zmiany=ZM)
def lyzka_buty():
    g = gladko(Polygon([(-118, -13), (30, -14), (96, -22), (112, -14), (118, 0), (112, 14), (96, 22), (30, 14), (-118, 13)]).union(P(-112, 0, 13)), 4)
    m = prism(g, 0, 11)
    kor = walec(30, -140, 140, n=128).rotate((0, 90, 0)).translate((0, 0, 32.4))
    m = m - kor
    return [("lyzka|shoe_horn", m - walec(3.4, -1, 20, -110, 0) - przod(Polygon([(90, 2.0), (130, .8), (130, 30), (90, 30)]), -60, 60) + (prism(g, 0, 2.0) ^ klocek(-130, 130, -40, 40, 0, 2.0)) - walec(3.4, -1, 20, -110, 0))]


@dom(269, "Dwa klocki do noska, na rozmiar od 40 do 45. Kratka przepuszcza wilgoć.", "Two toe blocks for EU sizes 40 to 45. The lattice lets moisture out.", kam=(-60, 34), tyl=False)
def prawidla():
    a = lambda k, z: prism(affinity.scale(gladko(Polygon([(-60, -30), (20, -38), (52, -24), (62, 0), (50, 26), (18, 38), (-60, 30)]), 14), k, k, origin=(-60, 0)), z, z + .1)
    m = Manifold.batch_hull([a(.94, 0), a(1, 5), a(.98, 18), a(.82, 34), a(.6, 44)])
    w = Manifold.batch_hull([a(.9, 1.6), a(.95, 5), a(.93, 18), a(.77, 33), a(.54, 42)])
    m = m - w - prism(siatka(box(-50, -26, 40, 26), 16, 4, 1.1, 4), -1, 3) - klocek(-61, -58, -18, 18, 8, 28)
    return [("lewe|left", m), ("prawe|right", m.mirror((0, 1, 0)))], m + m.mirror((0, 1, 0)).translate((0, 96, 0))


@dom(270, "Pod dnem są cztery gniazda na magnesy 10 x 3 mm: nawet po upadku igły zostają w środku.", "Four seats for 10 x 3 mm magnets sit under the floor: even if it falls, the needles stay inside.", kam=(-60, 32), tyl=False)
def szpilki():
    m, v = z_wiekiem(104, 64, 18, dno=4.0)
    m -= suma(walec(5.1, -1, 3.2, x, y, n=48) for x in (-26, 26) for y in (-16, 16))
    return [("pudelko|box", m), ("wieko|lid", v)], m + v.translate((36, 0, 22.2))


@dom(271, "Dwanaście kołków na szpulki do 40 mm średnicy. Listwa stoi albo wisi na dwóch wkrętach.", "Twelve pegs for spools up to 40 mm wide. Stand it up or hang it on two screws.", kam=(-60, 34), tyl=False)
def nici():
    m = fazowany(R(180, 136, 8), 0, 4, .8) - prism(siatka(R(170, 126, 6), 15, 6, 1.1, 5).difference(unary_union([P(-66 + 44 * i, -44 + 44 * j, 8) for i in range(4) for j in range(3)])), -1, 9)
    k = walec(5, 0, 6, r2=3) + walec(3, 0, 44, r2=2.5) + Manifold.sphere(2.5, 24).translate((0, 0, 44))
    m += suma(k.translate((-66 + 44 * i, -44 + 44 * j, 3)) for i in range(4) for j in range(3))
    return [("stojak|rack", m - suma(walec(2.4, -1, 9, x, 60, n=24) for x in (-80, 80)))]


@dom(272, "Zawijasz materiał na wybraną wysokość od 1 do 10 cm i rysujesz mydełkiem po brzegu.", "Fold the fabric to the height you want, 1 to 10 cm, and trace the edge with chalk.", kam=(-75, 48), tyl=False)
def podwijanie():
    m = fazowany(R(120, 126, 6), 0, 2.4, .4)
    m -= prism(unary_union([box(-60, -57 + 10 * i - .35, 60 if i % 5 == 0 else 30, -57 + 10 * i + .35) for i in range(1, 11)] + [affinity.translate(zmiesc(str(i), 5.6, 12), 44, -57 + 10 * i) for i in range(1, 11) if i % 5]), 1.8, 9)
    return [("miarka|gauge", m - prism(affinity.translate(R(60, 8, 4), 0, 55), -1, 9))]


@dom(273, "Szeroki łuk na szelki, do około 8 kg na dwóch wkrętach 4 mm z kołkami. Na wydruku jeszcze niesprawdzone.", "A wide curve for the straps, up to about 8 kg on two 4 mm screws with wall plugs. Not yet tested on a real print.", kam=(-52, 24), zmiany={**TYL, "wall_loops": "6"})
def plecak():
    m = jot(44, 34, 92, 46, 7)
    return [("hak|hook", m)], jot_stoi(m)


@dom(274, "Otwierane przez ściągnięcie wieczka. Wsypujesz lawendę w płóciennym woreczku albo wkładasz mydełko.", "The lid pulls off. Fill it with lavender in a small cloth bag or put a bar of soap inside.", kam=(-60, 34), tyl=False)
def zapach():
    z = fala(32, 2.2, 8)
    dz = lambda: suma(prism(przes(platek(8, 26, 10, 1), 0, 0, 45 * i), -1, 5) for i in range(8))
    a = prism(z, 0, 20) - prism(z.buffer(-1.6), 1.6, 40) - dz() + prism(z.buffer(-1.8).difference(z.buffer(-3.2)), 1, 25)
    b = prism(z, 0, 12) - prism(z.buffer(-1.6), 1.6, 40) - dz()
    k = prism(P(0, 34, 7).difference(P(0, 36, 3)), 0, 4)
    return [("dol|bottom", a), ("wieczko|lid", b + k - prism(z.buffer(-1.6), 1.6, 40))], a + (b + k).rotate((180, 0, 0)).translate((0, 0, 33))


@dom(275, "Siedem zawieszek na wieszaki: w niedzielę szykujesz ciuchy na cały tydzień.", "Seven tags for hangers: on Sunday you get the whole week's clothes ready.", kam=(-78, 48), tyl=False)
def dni(en=False):
    T = "MON TUE WED THU FRI SAT SUN".split() if en else "PON WTO ŚRO CZW PIĄ SOB NIE".split()
    out = []
    for i, t in enumerate(T):
        g = R(52, 34, 8).union(P(0, 26, 11)).difference(P(0, 26, 5.6)).difference(Polygon([(0, 26), (30, 34), (30, 18)]))
        out.append((f"zawieszka_{i + 1}|tag_{i + 1}", profil(gladko(g, .6), 2.8, .4) - prism(zmiesc(t, 13, 44), 2.0, 9)))
    return out, rowno([m for _, m in out], 60, 4, 64)


@dom(276, "Kot siedzi na brzegu tacki i pilnuje kluczy. Wciskasz go w szczelinę.", "A cat sits at the edge of the tray and guards the keys. Press it into the slot.", kam=(-60, 28), tyl=False)
def klucze_kot():
    from .salon import _kot
    t = fazowany(R(176, 116, 24), 0, 19, 1).trim_by_plane((0, 0, -1), -18) - prism(R(172.4, 112.4, 22), 1.8, 40)
    t += fazowany(affinity.translate(R(74, 13, 4), -36, 46), 0, 9, .8) - klocek(-66.1, -5.9, 43.94, 48.06, 3, 30)
    k = prism(_kot(104).union(box(-30, -6, 30, 4)), 0, 4)
    return [("tacka|tray", t), ("kot|cat", k)], t + k.transform(XZ).translate((-36, 48, 9))


@dom(277, "Listwa z czterema gniazdami i cztery breloki, każdy w innym kształcie, więc klucz wraca zawsze na swoje miejsce." + WK[0], "A rail with four slots and four keychains, each in a different shape, so every key has its own place." + WK[1], kam=(-60, 26), tyl=False, zmiany=ZM)
def klucze():
    X = [-81, -27, 27, 81]
    KS = [P(0, 0, 11), R(20, 20, 3), Polygon([(12.4 * np.cos(q), 12.4 * np.sin(q)) for q in np.radians(range(90, 450, 72))]).buffer(1), szesciokat(10.6)]
    m = fazowany(R(220, 40, 8), 0, 18, 1)
    m -= suma(prism(affinity.translate(k.buffer(.3), x, 2), 6, 40) + prism(affinity.translate(box(-2.2, -40, 2.2, 0), x, 2), 6, 40) for x, k in zip(X, KS))
    m -= suma(walec(2.3, -1, 30, x, 0, n=24) + walec(4.8, 12, 30, x, 0, n=32) for x in (-54, 54))
    out = [("listwa|rail", m)]
    b = []
    for i, k in enumerate(KS):
        g = k.union(box(-1.8, -34, 1.8, 0)).union(P(0, -32, 6.4)).difference(P(0, -32.6, 3.0))
        q = fazowany(gladko(g, .3), 0, 11, .8)
        b.append(q)
        out.append((f"brelok_{i + 1}|fob_{i + 1}", q))
    w = m + suma(q.translate((x, 2, 6.2)) for q, x in zip(b, X))
    return out, w.rotate((90, 0, 0))


@dom(279, "Kratka nad tacką 23 x 20 cm: but schnie od spodu, a woda zostaje w środku. Na parę wydrukuj dwie.", "A grid above a 23 x 20 cm tray: the shoe dries from below and the water stays inside. Print two for a pair.", kam=(-60, 30), tyl=False, zmiany={**TYL, "wall_loops": "3"})
def ociekacz_buty():
    g = R(232, 200, 16)
    m = fazowany(g, 0, 19, 1).trim_by_plane((0, 0, -1), -18) - prism(g.buffer(-1.8, 16), 1.6, 40)
    r = g.buffer(-2.4, 16)
    m += suma(bok(Polygon([(-97, 1), (97, 1), (97, 15), (-97, 15)]).difference(unary_union([gladko(Polygon([(y - 15, 1), (y + 15, 1), (y, 12)]), .5) for y in range(-72, 73, 36)])), x - .8, x + .8) for x in range(-104, 105, 16))
    return [("ociekacz|tray", m)]


@dom(280, "Półkula trzyma kask za skorupę, a pasek wisi na haku. Do 2 kg na dwóch wkrętach.", "The dome holds the helmet by its shell and the strap hangs on the hook. Up to 2 kg on two screws.", kam=(-56, 24), zmiany={**TYL, "wall_loops": "5"})
def kask():
    m = plyta(74, 96, False, 6)
    m += bok(gladko(Polygon([(-36, 4), (30, 4), (26, 70), (20, 96), (2, 96), (-8, 70)]), 5), -5, 5)
    m += Manifold.batch_hull([przod(gladko(R(70, 16, 7).buffer(0), 1), 16, 24).translate((0, 0, 92)), klocek(-5, 5, 6, 24, 60, 61)])
    m = m.trim_by_plane((0, 0, 1), 0)
    m -= suma(walec(2.4, -1, 9, x, y, n=24) + walec(2.4, 3.6, 6.1, x, y, r2=4.8, n=32) for x in (-26, 26) for y in (-34, 34))
    return [("hak|hook", m)], m.rotate((90, 0, 0))


@dom(282, "Trzy haki na smycz i szelki, a w kieszeni mieszczą się rolki woreczków. Rolkę przewlekasz przez szczelinę z przodu." + WK[0], "Three hooks for a lead and a harness, and a pocket for bag rolls. Thread the bags through the slot at the front." + WK[1], kam=(-56, 26))
def smycz():
    m = kieszen_wkret(88, 44, 44, krata=False) - przod(R(50, 5, 2.4).buffer(0), -30, -10).translate((0, 0, 22))
    h = haki(150, [-50, 0, 50], 36, 36, 5.4, sruby=[-66, 66])
    return [("kieszen|pocket", m), ("listwa|rail", h)], m.translate((0, -22, 0)) + h.rotate((90, 0, 0)).translate((0, 0, -40))


@dom(283, "Trzy przegródki na koperty, stoi na półce w przedpokoju.", "Three slots for envelopes, stands on a hallway shelf.", kam=(-56, 24))
def listy():
    g = R(200, 96, 8)
    m = prism(g, 0, 2)
    for i, h in enumerate((60, 90, 120, 150)):
        y = -44 + 29 * i
        q = gladko(box(-97, 0, 97, h), 8).union(box(-97, 0, 97, 9))
        m += przod(q.difference(siatka(q, 34, 7, 1.2, 9)), y - .9, y + .9)
    m += klocek(-100, -98.4, -44, 43, 0, 40) + klocek(98.4, 100, -44, 43, 0, 40)
    return [("stojak|sorter", m ^ prism(g, -1, 200))]


@dom(284, "Dwie kieszenie obok siebie, na rękawiczki i drobiazgi przy drzwiach." + WK[0], "Two pockets side by side, for gloves and small things by the door." + WK[1], kam=(-56, 24))
def rekawiczki():
    m = kieszen_wkret(190, 54, 88)
    return [("kieszen|pocket", m + klocek(-.7, .7, -26, 26, 1, 86))]


@dom(285, "Sześć rzeczy z suwakiem: przesuwasz to, co już masz przy sobie. Wieczorem wszystko wraca w lewo.", "Six things with a slider: move what you already have on you. In the evening everything goes back to the left.", kam=(-78, 48), tyl=False)
def zapamietaj(en=False):
    m, n = suwaki("KEYS PHONE WALLET BACKPACK LUNCH WATER".split() if en else "KLUCZE TELEFON PORTFEL PLECAK JEDZENIE WODA".split(), 1, 9, 62, 21)
    return [("tabliczka|board", m, n)]


@dom(286, "Cyfry od 0 do 9, wysokie na 7 cm. Usuń ze stołu te, których nie potrzebujesz. Na słońce tylko PETG albo ASA. Od tyłu dwa otwory na wkręty.", "Digits from 0 to 9, 7 cm high. Delete the ones you don't need. In the sun use PETG or ASA only. Two screw holes in each.", kam=(-80, 50), tyl=False, zmiany=ZM)
def numer():
    out = []
    for i in range(10):
        g = affinity.translate(napis(str(i), 72), 0, 0)
        g = affinity.translate(g, -(g.bounds[0] + g.bounds[2]) / 2, -(g.bounds[1] + g.bounds[3]) / 2)
        m = fazowany(g.buffer(1.2), 0, 7, 1)
        y0, y1 = g.bounds[1], g.bounds[3]
        for y in (y0 + 9, y1 - 9):
            ln = g.intersection(box(-99, y - .2, 99, y + .2))
            q = max(getattr(ln, "geoms", [ln]), key=lambda k: k.area)
            x = q.centroid.x
            m -= walec(1.8, -1, 9, x, y, n=20) + walec(1.8, 5, 7.1, x, y, r2=3.8, n=24)
        out.append((f"cyfra_{i}|digit_{i}", m))
    return out, rowno([m for _, m in out], 66, 5, 92)


@dom(287, "Ramka 90 x 32 mm (`W`, `H`) z karteczką pod spodem. Zmierz pole przy dzwonku.", "A 90 x 32 mm frame (`W`, `H`) with a paper card behind it. Measure the spot by your bell.", kam=(-75, 42), tyl=False)
def dzwonek():
    W, H = 90.0, 32.0
    m = fazowany(R(W, H, 4), 0, 3.6, .8) - prism(R(W - 14, H - 12, 2), -1, 9) - klocek(-W / 2 + 4, W / 2 + 9, -H / 2 + 3.4, H / 2 - 3.4, 1.0, 1.9)
    return [("ramka|frame", m)]


@dom(288, "Dwustronna: z jednej strony ktoś śpi, z drugiej pies szczeka. Oczko wchodzi na klamkę.", "Two-sided: someone is asleep on one side, the dog barks on the other. The ring fits the door handle.", kam=(-80, 48), tyl=False)
def nie_dzwonic(en=False):
    A, B = (("DO NOT RING", "someone is asleep"), ("DO NOT RING", "the dog barks")) if en else (("NIE DZWONIĆ", "ktoś śpi"), ("NIE DZWONIĆ", "pies szczeka"))
    g = R(92, 196, 12).difference(P(0, 56, 31)).difference(Polygon([(0, 56), (80, 74), (80, 38)]))
    m = profil(gladko(g, 2), 4.4, .8)
    t = lambda q: zmiesc(q[0], 13, 78).union(affinity.translate(zmiesc(q[1], 9, 70), 0, -24))
    m -= prism(affinity.translate(t(A), 0, -26), 3.7, 9) + prism(affinity.scale(affinity.translate(t(B), 0, -26), -1, 1, origin=(0, 0)), -1, .7)
    return [("zawieszka|hanger", m)]


@dom(289, "Sznurówkę przewlekasz przez dwa otwory i wciskasz w szczelinę. Dwie pary.", "Thread the lace through the two holes and press it into the slot. Two pairs.", kam=(-75, 46), tyl=False)
def sznurowki():
    g = gladko(R(30, 18, 7), .6).difference(unary_union([P(-7, 2, 2.4), P(7, 2, 2.4), Polygon([(-1.2, -2), (1.2, -2), (2.6, -12), (-2.6, -12)]), P(0, -2, 1.5)]))
    m = profil(g, 4.4, .8)
    return wiele("klips|clip", m, 4), rowno([m] * 4, 40, 2)


@dom(290, "Cztery narożniki na dywanik do 9 mm (`G`). Od spodu przyklejasz podkładki filcowe albo gumowe.", "Four corners for a mat up to 9 mm thick (`G`). Stick rubber or felt pads underneath.", kam=(-55, 32), tyl=False)
def dywanik():
    G = 9.0
    g = Polygon([(0, 0), (70, 0), (0, 70)]).buffer(-4).buffer(4)
    m = prism(g, 0, 1.6) + prism(g.difference(Polygon([(2.6, 2.6), (199, 2.6), (2.6, 199)])), 0, G + 2)
    m += Manifold.batch_hull([prism(Polygon([(1.4, 1.4), (3, 1.4), (1.4, 3)]), 1.5, 1.6), prism(Polygon([(1.4, 1.4), (15, 1.4), (1.4, 15)]), G + 1.9, G + 2)])
    return wiele("naroznik|corner", m, 4), rowno([m] * 4, 84, 2)


@dom(292, "Sześć osłonek z innym kształtem i wypukłym znakiem. Na główkę klucza do 26 x 24 x 2,6 mm: zmierz swój. W otworze na kółko jest jedna cienka warstwa, przebij ją długopisem.", "Six covers, each with its own shape and raised mark. For key heads up to 26 x 24 x 2.6 mm: measure yours. The ring hole is closed by one thin layer, so push a pen through it.", kam=(-75, 46), tyl=False)
def oslonki():
    KS = [P(0, 0, 19, 48), R(32, 32, 5), Polygon([(-17, -14), (17, -14), (17, 10), (0, 22), (-17, 10)]), R(32, 35, 9), Polygon([(20.5 * np.cos(q), 20.5 * np.sin(q)) for q in np.radians(range(90, 450, 72))]).buffer(1.6), R(33, 37, 9)]
    Z = [P(0, 0, 3), box(-5, -1.2, 5, 1.2), unary_union([P(-4, 0, 2), P(4, 0, 2)]), unary_union([P(-6, 0, 1.8), P(0, 0, 1.8), P(6, 0, 1.8)]), box(-1.2, -6, 1.2, 6).union(box(-6, -1.2, 6, 1.2)), P(0, 0, 6).difference(P(0, 0, 4))]
    out = []
    for i, (k, z) in enumerate(zip(KS, Z)):
        g = gladko(k, .8)
        m = fazowany(g.intersection(box(-40, -13, 40, 40)), 0, 7.4, .8) - klocek(-13.2, 13.2, -40, 11.6, 2.2, 5.2) + prism(affinity.translate(z, 0, -5), 7.3, 8.4) - walec(3.0, -1, 2.3, 0, 6.6, n=32) - walec(3.0, 5.4, 9, 0, 6.6, n=32)
        out.append((f"oslonka_{i + 1}|cover_{i + 1}", m))
    return out, rowno([m for _, m in out], 44, 3)


@dom(293, "Na dwie śruby M4 x 25 z nakrętkami i do ośmiu kluczy z otworem. Długość 9 cm.", "For two M4 x 25 bolts with nuts and up to eight keys with a hole. 9 cm long.", kam=(-65, 38), tyl=False, zmiany=ZM)
def etui_klucze():
    g = gladko(R(92, 24, 11), 1)
    m = fazowany(g, 0, 3.6, .8)
    a = m - suma(walec(2.15, -1, 9, x, 0, n=24) + walec(3.9, -1, 2.0, x, 0, n=48) for x in (-35, 35))
    b = m - suma(walec(2.15, -1, 9, x, 0, n=24) + walec(4.15, -1, 2.2, x, 0, n=6) for x in (-35, 35)) + prism(P(0, 14, 6).difference(P(0, 14.6, 2.8)).difference(box(-9, -9, 9, 11.4)), 0, 3.6)
    p = walec(5, 0, 1.6, n=32) - walec(2.2, -1, 9, n=24)
    return [("gora|top", a), ("dol|bottom", b)] + wiele("podkladka|spacer", p, 6), b + a.rotate((180, 0, 0)).translate((0, 0, 16)) + suma(p.translate((x, 0, 3.6 + 1.7 * i)) for x in (-35, 35) for i in range(3))


@dom(294, "Na pilota do 62 x 36 x 14 mm (`A`, `B`, `C`). Przycisk zostaje odsłonięty. Zmierz swój pilot.", "For a remote up to 62 x 36 x 14 mm (`A`, `B`, `C`). The buttons stay free. Measure yours.", kam=(-60, 32))
def pilot_brama():
    A, B, C = 62.0, 36.0, 14.0
    m = fazowany(R(B + 5, A + 5, 5), 0, C + 6, .8) - klocek(-B / 2 - .3, B / 2 + .3, -A / 2 - .3, A / 2 + 20, 2, C + 2.4) - Manifold.batch_hull([klocek(-B / 2 - .3, B / 2 + .3, -A / 2 - .3, A / 2 + 20, C + 2.3, C + 2.4), klocek(-B / 2 + 3.6, B / 2 - 3.6, -A / 2 + 3.6, A / 2 + 20, C + 6.3, C + 6.4)])
    m -= suma(walec(2.2, -1, 9, 0, y, n=24) + walec(2.2, .6, 2.05, 0, y, r2=3.6, n=32) for y in (-18, 18))
    return [("kolyska|cradle", m)], m.rotate((90, 0, 0))


@dom(295, "Podeszwę przeciągasz po krawędzi, błoto spada pod kratkę. Przykręć ją do deski albo stopnia.", "Drag the sole over the edge and the mud falls away. Screw it to a board or a step.", kam=(-55, 28), zmiany={**TYL, "wall_loops": "5"})
def krawedz():
    g = unary_union([box(0, 0, 74, 5), Polygon([(30, 4), (44, 4), (39.2, 52), (35, 52)]), Polygon([(16, 4), (34, 4), (35.6, 26)]), Polygon([(58, 4), (40, 4), (38.6, 26)])])
    m = prism(gladko(g, .8), 0, 170)
    m -= suma((walec(2.6, -1, 9, n=8) + walec(2.6, 2.6, 5.1, r2=5.2, n=32)).rotate((-90, 0, 0)).translate((x, 0, z)) for x in (8, 66) for z in (20, 150))
    return [("skrobaczka|scraper", m)], stoi(m)


@dom(296, "Na drzwi 40 mm (`T`). Listwa z pięcioma hakami na dwóch ramionach, bez wiercenia. Do około 5 kg razem, na wydruku jeszcze niesprawdzone.", "For a 40 mm door (`T`). A rail with five hooks on two arms, no drilling. Up to about 5 kg in total, not yet tested on a real print.", kam=(-60, 22), zmiany=ZM)
def goscie():
    T = 40.0
    m = haki(236, [-94, -47, 0, 47, 94], 36, 40, 5.4, sruby=[])
    h = profil(unary_union([box(-3.6, -74, 0, 3.4), box(-3.6, 0, T + 3.6, 3.4), box(T, -40, T + 3.6, 3.4), P(T + .2, -38, 1), box(-10.4, -74, 0, -70.6), box(-13.6, -74, -9.6, -58)]), 22, .5)
    wid = m.rotate((90, 0, 0)).translate((0, -4.2, -50)) + suma(stoi(h, x - 11) for x in (-71, 71))
    return [("listwa|rail", m)] + wiele("ramie|arm", h, 2), wid


@dom(297, "Tuby na 5 zł, 2 zł, 1 zł, 50, 20 i 10 groszy. Wrzucasz monety od góry i widzisz przez szczelinę, ile ich jest.", "Tubes for six coin sizes: 24, 21.5, 23, 20.5, 18.5 and 16.5 mm. Drop the coins in and see the level through the slot.", kam=(-65, 26), tyl=False)
def monety():
    D = [24.0, 23.0, 21.5, 20.5, 18.5, 16.5]
    x, m, w = 0.0, Manifold(), []
    for d in D:
        r = d / 2 + .5
        w.append((x + r + 1.6, r))
        x += 2 * r + 2.2
    g = gladko(unary_union([P(a, 0, r + 1.8, 64) for a, r in w] + [box(w[0][0], -6, w[-1][0], 6)]), 1.4)
    b = affinity.translate(R(x + 16, 46, 10), x / 2, 0)
    m = fazowany(b, 0, 4, .8) + prism(g, 0, 90) - suma(walec(r, 2, 99, a, 0, n=64) + walec(r, 88.6, 90.1, a, 0, r2=r + 1.3, n=64) for a, r in w)
    m -= suma(przod(Polygon([(a - 2.4, 6), (a + 2.4, 6), (a + 2.4, 82), (a, 85), (a - 2.4, 82)]), -60, 0) for a, r in w)
    return [("sorter|sorter", m)]


@dom(298, "Na latarkę do 32 mm średnicy. Wciskasz ją w klips przy skrzynce z bezpiecznikami, nigdy w środku.", "For a torch up to 32 mm wide. Mount it next to the fuse box, never inside.", kam=(-60, 32), zmiany=ZM)
def latarka():
    m = obejma(16.2, 26)
    return [("klips|clip", m)]


@dom(299, "Cztery osoby. Suwak w prawo: w domu. Wpisz imiona w pliku, na liście `T`, albo napisz markerem na taśmie.", "Four people. Slider to the right: at home. Put names in the list `T` in the source, or write them on tape.", kam=(-78, 48), tyl=False)
def kto_w_domu(en=False):
    m, n = suwaki(["1", "2", "3", "4"], 1, 12, 62, 24)
    m -= prism(affinity.translate(zmiesc("HOME" if en else "DOM", 9, 40), 26, 48), 4.3, 9)
    return [("tablica|board", m, n)]


@dom(300, "Trzy pierścienie z cyframi nakładasz na wałek i przekręcasz. Śmieszne tylko do pierwszego zgubienia.", "Three number rings slide onto the bar and turn. It stops being funny the first time you lose them.", kam=(-64, 24), tyl=False)
def licznik(en=False):
    r = 24.0
    k0 = prism(Polygon([(r * np.cos(np.pi / 5 * i + np.pi / 10), r * np.sin(np.pi / 5 * i + np.pi / 10)) for i in range(10)]), 0, 24) - walec(9.4, -1, 40, n=64)
    ap = r * np.cos(np.pi / 10)
    k = k0
    for i in range(10):
        t = zmiesc(str(i), 11, 12)
        k -= prism(affinity.rotate(t, 90, origin=(0, 0)), ap - .7, ap + 5).rotate((0, 90, 0)).translate((0, 0, 12)).rotate((0, 0, 36 * i + 36))
    b = gladko(unary_union([P(0, 0, 14), Polygon([(-34, -44), (34, -44), (14, 6), (-14, 6)])]), 3)
    P_ = 9.0
    lew = fazowany(b, 0, 7, 1) + walec(P_, 6.9, 81.5, n=64)
    lew -= klocek(-1.3, 1.3, -20, 20, 60, 90)
    pra = fazowany(b, 0, 9, 1) - walec(P_ + .16, 2, 20, n=64)
    p = fazowany(R(100, 30, 4), 0, 4, .6) - prism(zmiesc("DAYS WITH KEYS" if en else "DNI Z KLUCZAMI", 9, 90), 3.3, 9)
    wid = stoi(lew, -45) + suma(k.rotate((0, 90, 0)).translate((-36 + 24.6 * i, 0, 0)) for i in range(3)) + stoi(pra.mirror((0, 0, 1)), 46)
    return [("wspornik_z_walkiem|stand_with_bar", lew), ("wspornik|stand", pra)] + wiele("pierscien|ring", k, 3) + [("tabliczka|sign", p)], wid + p.rotate((60, 0, 0)).translate((0, -34, -30))
