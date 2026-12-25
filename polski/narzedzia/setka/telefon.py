"""31-40: do telefonu, zegarka i sluchawek."""
from .wspolne import *  # noqa: F403

szyna = lambda pkt, g: LineString(pkt).buffer(g / 2, 12)
LEZY = np.array([[0, 0, 1, 0], [1, 0, 0, 0], [0, 1, 0, 0]], float)         # z wydruku na boku na stojaco


def tarcza(w, h, g, r, gl, y):
    """Plaska plyta z gniazdem na okragla ladowarke i rowkiem na kabel w dol; drukowana plecami do stolu."""
    m = fazowany(affinity.translate(R(w, h, 8), 0, h / 2), 0, g, .9)
    return m - walec(r, g - gl, g + 5, 0, y, n=128) - klocek(-2.7, 2.7, -5, y, g - gl, g + 5)


@projekt(31, "podstawka-pod-ladowarke-magnetyczna", "magnetic-charger-stand", 20, kam=(-52, 24),
         uz=("Wsuń obie nogi w szczeliny tarczy. Telefon kładziesz poziomo na półkach. Gniazdo jest na ładowarkę o średnicy 56 mm i grubości do 6 mm, kabel idzie rowkiem w dół. Ładowarkę wciskasz, bez kleju.", "Slide both legs into the slots of the plate. The phone lies sideways on the ledges. The seat fits a charger 56 mm in diameter and up to 6 mm thick, the cable runs down the groove. Press the charger in, no glue."))
def magsafe():
    t = np.radians(14)                                                     # pochylenie do tylu
    a = tarcza(76, 90, 9.4, 28.15, 5.8, 49)
    for s in (-1, 1):
        a -= klocek(s * 22 - 3.12, s * 22 + 3.12, -1, 24, -1, 20)
    # noga: plaska, w szczelinie stoi tarcza pochylona o t
    g = Polygon([(-18, 0), (64, 0), (64, 5), (24, 48), (12.1, 48), (2.4, 9.4), (-12.6, 9.4), (-13.4, 14), (-18, 14)])   # polka na telefon, przed tarcza nic nie wystaje
    sz = affinity.rotate(box(-.06, 24, 9.46, 90), -14, origin=(0, 0))
    g = gladko(g.difference(sz), .4).difference(gladko(Polygon([(17, 8), (48, 8), (23, 36)]), 1.5))
    n = fazowany(g, 0, 6, .7)
    M = np.array([[1, 0, 0, 0], [0, np.sin(t), -np.cos(t), 9.4 * np.cos(t)], [0, np.cos(t), np.sin(t), -9.4 * np.sin(t)]], float)
    wid = a.transform(M)
    B = np.array([[0, 0, 1, -3], [1, 0, 0, 0], [0, 1, 0, 0]], float)
    n1 = suma(n.transform(B).translate((s * 22, 0, 0)) for s in (-1, 1))
    return [("tarcza|plate", a), ("noga_1|leg_1", n), ("noga_2|leg_2", n)], wid + n1


@projekt(32, "stacja-3-w-1", "3-in-1-station", 20, kam=(-62, 30),
         uz=("Panel telefonu i słupek zegarka wciskasz w pochylone gniazda podstawy. Telefon trzyma się na magnesach, tuż nad podstawą. Ładowarki: 56 mm do telefonu i 28 mm do zegarka. Etui słuchawek leży w zagłębieniu 63 x 48 mm.", "Press the phone panel and the watch post into the slanted sockets of the base. The phone holds on by its magnets, just above the base. Chargers: 56 mm for the phone and 28 mm for the watch. The earbud case lies in a 63 x 48 mm recess."))
def stacja():
    t = 14.0
    b = R(222, 88, 12)
    m = fazowany(b, 0, 8, .9)
    tel, zeg = tarcza(76, 131, 9.4, 28.15, 5.8, 98), tarcza(42, 78, 8.4, 14.2, 5.2, 56)
    wid = Manifold()
    for q, x, w, g in ((tel, -66, 76, 9.4), (zeg, 80, 42, 8.4)):
        c = bok(gladko(Polygon([(-2, 0), (30, 0), (30, 8), (22, 16), (-.5, 16)]), .6), -w / 2 - 4, w / 2 + 4)
        gn = klocek(-w / 2 - .15, w / 2 + .15, -.12, g + .12, 3.0, 60).rotate((-t, 0, 0)).translate((0, 6, 0))
        kan = klocek(-3.4, 3.4, -40, 9, 4.6, 60)
        m += c.translate((x, 0, 0))
        m -= gn.translate((x, 0, 0)) + kan.translate((x, 0, 0))
        wid += q.transform(np.array([[1, 0, 0, 0], [0, 0, -1, g], [0, 1, 0, 0]], float)).translate((0, 0, 3.0)).rotate((-t, 0, 0)).translate((x, 6, 0))
    m -= prism(affinity.translate(R(63.5, 48.5, 21), 8, -13), 4.4, 20)
    m -= prism(siatka(box(-102, -38, -30, -3), 14, 3, 1.1, 1).union(siatka(box(48, -38, 104, -3), 14, 3, 1.1, 1)), -1, 20)
    m = m ^ prism(b.buffer(.01), -1, 90)
    return [("podstawa|base", m), ("telefon|phone_panel", tel), ("zegarek|watch_post", zeg)], m + wid


@projekt(33, "ramie-do-filmowania", "overhead-filming-arm", 20, kam=(-55, 18),
         uz=("Złóż słupek z dwóch rur, wciśnij kolanko, ramię i kołyskę. Telefon leży ekranem do góry i patrzy przez okno na biurko. Podstawę dociśnij czymś ciężkim, na przykład książką.", "Build the column from two tubes, then press in the elbow, the arm and the cradle. The phone lies screen up and looks down at the desk through the window. Weigh the base down with something heavy, such as a book."))
def ramie():
    A, sc, l = 24.0, 1.3, .2
    rura = lambda h: prism(R(A, A, 3).difference(R(A - 2 * sc, A - 2 * sc, 1.6)), 0, h)
    wt = A - 2 * sc - 2 * l                                                # wtyk do rury
    b = R(156, 132, 14)
    gn = prism(R(A + 7, A + 7, 4).difference(R(A + 2 * l, A + 2 * l, 3)), 0, 30)
    pod = fazowany(b, 0, 4, .8) - prism(siatka(b, 22, 4, 1.1, 9).difference(box(-24, 17, 24, 65)), -1, 9) + gn.translate((0, 41, 3.5))
    lacz = prism(R(wt, wt, 2).difference(R(wt - 4, wt - 4, 1)), 0, 60)
    lk = Polygon([(0, 0), (wt, 0), (wt, 30), (62, 30), (62, 30 + wt), (0, 30 + wt)])
    lk = lk.union(Polygon([(wt - .1, 24), (wt + 2, 26), (wt + 5, 30.1), (wt - .1, 30.1)]))
    lk = fazowany(gladko(lk, .4), 0, wt, .6)
    k = R(88, 152, 9)
    okno = affinity.translate(R(64, 44, 6), 0, 44)
    kol = fazowany(k, 0, 3.2, .6) - prism(okno.union(siatka(box(-38, -64, 38, 17), 16, 3, 1.1, 2)), -1, 9)
    kol += suma(klocek(s * 42.2 - 1.6, s * 42.2 + 1.6, y - 14, y + 14, 2, 14) for s in (-1, 1) for y in (-52, 6))
    dz = przod(R(A + 2 * l, A + 2 * l, 1).union(Polygon([(-A / 2 - l, A / 2 - 3), (A / 2 + l, A / 2 - 3), (A / 2 + l, A / 2 + l), (0, A / 2 + 6), (-A / 2 - l, A / 2 + l)])), -40, -2)
    kol += fazowany(R(36, 40, 4), 0, 36, .8).translate((0, -90, 0)) - dz.translate((0, -72.5, 16))
    r = rura(150)
    ob = np.array([[0, 0, 1, -wt / 2], [-1, 0, 0, 41 + wt / 2], [0, 1, 0, 274.4]], float)
    zr = 274.4 + 30 + wt / 2
    wid = pod + r.translate((0, 41, 4)) + r.translate((0, 41, 154.4)) + lk.transform(ob) + rura(140).rotate((90, 0, 0)).translate((0, 30, zr))
    wid += kol.rotate((0, 0, 180)).translate((0, -180, zr - 16))
    return [("podstawa|base", pod), ("slupek_1|column_1", r), ("slupek_2|column_2", r), ("lacznik|joiner", lacz), ("kolanko|elbow", lk), ("ramie|arm", rura(140)), ("kolyska|cradle", kol)], wid


@projekt(34, "oslonka-na-wtyczke", "plug-sleeve", 16, zmiany={**TYL, **BRIM}, kam=(-60, 28),
         uz=("Wsuń kabel przez szczelinę z boku i naciągnij osłonkę na wtyczkę USB-C do 12 x 7 mm. Są cztery sztuki.", "Slip the cable in through the slot on the side and pull the sleeve over a USB-C plug of up to 12 x 7 mm. You get four."))
def oslonka():
    a, b = R(15.6, 10.6, 4.5), P(0, 0, 3.7)
    m = prism(a, 0, 16)
    m += Manifold.batch_hull([prism(a, 15.9, 16), prism(b.buffer(.8), 22, 22.1)])
    for i in range(6):                                                     # pierscienie: zginaja sie zamiast lamac kabel
        m += obrot([(0, 21.8 + 3 * i), (4.4 - .12 * i, 21.8 + 3 * i), (4.4 - .12 * i, 23.4 + 3 * i), (3.5, 24.3 + 3 * i), (3.5, 25 + 3 * i), (0, 25 + 3 * i)], 48)
    m -= prism(R(12.3, 7.3, 3), -1, 14.5) + Manifold.batch_hull([prism(R(12.3, 7.3, 3), 14.4, 14.5), prism(P(0, 0, 2.2), 19.5, 19.6)]) + walec(2.2, 14, 60)
    m -= klocek(-1.7, 1.7, 0, 20, -1, 60)
    return [(f"oslonka_{i}|sleeve_{i}", m) for i in range(1, 5)]


@projekt(35, "szpulka-na-kabel", "cable-spool", 20, kam=(-60, 26),
         uz=("Zaczep środek kabla w szczelinie i nawiń z obu stron, aż zostanie tyle, ile potrzebujesz. Końce wciśnij w wycięcia na brzegu.", "Hook the middle of the cable into the slot and wind both sides until only the length you need is left. Press the ends into the notches on the rim."))
def szpulka():
    m = obrot([(0, 0), (23, 0), (24, 1), (24, 2.4), (13, 13.6), (13, 15.6), (24, 26.8), (24, 28), (23, 29), (0, 29)], 128) - walec(8, -1, 40)
    m -= przod(Polygon([(-2.6, 9.5), (2.6, 9.5), (2.6, 14.5), (0, 17.4), (-2.6, 14.5)]), -40, 0)
    for a in (40, 140, 220, 320):
        g = LineString([(20, 0), (30, 0)]).buffer(1.9, 16)
        m -= prism(przes(g, 0, 0, a), -1, 40)
    return [("szpulka|spool", m)]


@projekt(36, "pudelko-na-paski", "watch-strap-box", 20, kam=(-55, 36),
         uz=("Pięć rynienek 27 x 128 mm, na paski do 26 mm szerokości. Pudełka można stawiać jedno na drugim.", "Five channels, 27 x 128 mm, for straps up to 26 mm wide. The boxes stack."))
def paski():
    w, d, h = 5 * 27 + 6 * 1.3, 132, 20
    g = R(w, d, 5)
    m = prism(g, 0, h) - prism(g.buffer(-1.3), .9, 40)
    for i in range(1, 5):
        x = -w / 2 + i * 28.3
        s = box(-d / 2 + .5, .5, d / 2 - .5, h - 4)
        m += bok(s.difference(siatka(s, 13, 2.8, 1.3, 3)), x, x + 1.3)
    for i in range(5):
        m -= prism(siatka(affinity.translate(R(26, 126, 3), -w / 2 + 1.3 + 13.5 + 28.3 * i, 0), 15, 3, 1.2, 4), -1, 2)
    return [("pudelko|box", m)]


@projekt(37, "skladany-stojak-na-zegarek", "folding-watch-stand", 20, kam=(-40, 24),
         uz=("Dwie płaskie części wsuwasz w siebie na krzyż, a ładowarkę 28 mm wciskasz w okrągły otwór. Po podróży rozkładasz i masz 6 mm grubości.", "Slide the two flat parts into each other crosswise and press a 28 mm charger into the round hole. After the trip take it apart: it is 6 mm thick."))
def skladany():
    g = gladko(Polygon([(-36, 0), (36, 0), (22, 24), (22, 44), (-22, 44), (-22, 24)]).union(P(0, 50, 22, 96)), 3)
    a = fazowany(g, 0, 6, .7)
    a -= walec(14.15, .9, 20, 0, 50, n=128) + klocek(-3, 3, 24, 40, .9, 20) + klocek(-3.12, 3.12, -1, 13, -1, 20) + walec(8, -1, 9, 0, 50)
    b = gladko(Polygon([(-30, 0), (62, 0), (62, 5), (10, 27), (-10, 27), (-30, 5)]), 2)
    b = b.difference(box(-3.12, 13, 3.12, 60)).difference(gladko(Polygon([(12, 6), (44, 6), (12, 19)]), 1.2))
    b = fazowany(b, 0, 6, .7)
    wid = a.rotate((90, 0, 0)).translate((0, 3, 0)) + b.transform(np.array([[0, 0, 1, -3], [1, 0, 0, 0], [0, 1, 0, 0]], float))
    return [("tarcza|plate", a), ("noga|leg", b)], wid


@projekt(38, "etui-z-kocimi-uszami", "cat-ear-case-cover", 16, kam=(-75, 42),
         uz=("Ramka na etui AirPods Pro 2 (60,6 x 45,2 x 21,7 mm), w dwóch częściach: dół i wieczko z uszami. Etui wciskasz od przodu. Otwór na ładowanie jest na dole.", "A frame for the AirPods Pro 2 case (60.6 x 45.2 x 21.7 mm) in two parts: the bottom and the lid with ears. Press the case in from the front. The charging port stays open at the bottom."))
def etui():
    w, h, g = 61.0, 45.6, 21.9
    ws = R(w, h, 20, 48)
    zew = ws.buffer(1.5, 32)
    uszy = unary_union([Polygon([(s * 26, 15), (s * 20.5, 36), (s * 7, 23)]).buffer(1.6, 12) for s in (-1, 1)])
    ob = lambda q: fazowany(q, 0, g + 2.6, .8)
    dziura = prism(ws, 1.3, g + 1.3) + Manifold.batch_hull([prism(ws, g + 1.2, g + 1.3), prism(ws.buffer(-1.1), g + 2.5, g + 2.61)]) + prism(ws.buffer(-1.1), g + 2.4, 40) + prism(ws.buffer(-4), -1, 5)
    m = ob(zew.union(uszy)) - dziura
    for s in (-1, 1):
        m -= prism(affinity.translate(affinity.scale(Polygon([(s * 26, 15), (s * 20.5, 36), (s * 7, 23)]), .5, .5), 0, 1.4), g + 1.7, 40)
    ciecie = 6.2                                                           # linia wieczka
    dol = m ^ klocek(-60, 60, -60, ciecie - .3, -1, 60)
    gora = m ^ klocek(-60, 60, ciecie + .3, 60, -1, 60)
    dol -= klocek(-7, 7, -40, -15, 5.5, g - 3)
    return [("dol|bottom", dol), ("wieczko|lid", gora)], dol + gora.translate((0, .4, 0))


@projekt(39, "swiecacy-podest", "glowing-pedestal", 20, kam=(-55, 26),
         uz=("Pasek LED do 12 mm szerokości przyklejony własną taśmą idzie do środka, kabel wychodzi z tyłu. Światło przechodzi przez kratkę dookoła. Blat ma 120 x 70 mm.", "An LED strip up to 12 mm wide goes inside on its own tape and the cable comes out at the back. Light shines through the lattice all around. The top is 120 x 70 mm."))
def podest():
    g = R(128, 78, 8)
    m = kosz(128, 78, 24, 8, s=1.3, dno=1.6, a=11, p=2.8, dno_siatka=False)
    m += prism(R(121, 71, 5).difference(R(116, 66, 3)), 1.5, 3.4)
    m += klocek(-10, 10, 36.9, 38.99, 0, 24)
    m -= przod(affinity.translate(R(9, 8, 2), 0, 21.5), 30, 60)
    m += walec(3.2, 1, 24, 0, 0) + suma(klocek(x - .65, x + .65, -20, 20, 1.5, 9) for x in (-30, 30))
    return [("podest|pedestal", m)], m.rotate((180, 0, 0)).translate((0, 0, 24))


@projekt(40, "opaski-na-kable", "snap-cable-ties", 20, zmiany={**TYL, "wall_loops": "4"}, kam=(-70, 45), tyl=False,
         uz=("Rozchyl i wciśnij na zwinięty kabel. Trzy rozmiary: 12, 16 i 22 mm w środku.", "Spread it open and press it over the coiled cable. Three sizes: 12, 16 and 22 mm inside."))
def opaski():
    out = []
    for i, (d, ile) in enumerate(((12, 2), (16, 2), (22, 1))):
        r, s = d / 2, 1.7
        a = np.radians(np.linspace(118, 422, 90))
        g = LineString([((r + s / 2) * np.cos(q), (r + s / 2) * np.sin(q)) for q in a]).buffer(s / 2, 12)
        for k in (-1, 1):
            x, y = (r + s / 2) * np.cos(np.radians(90 - 28 * k)), (r + s / 2) * np.sin(np.radians(90 - 28 * k))
            g = g.union(LineString([(x, y), (x + k * 2.6, y + 3.6)]).buffer(s / 2 + .15, 12))
        m = fazowany(g.union(P(0, -r - s, 1.5)), 0, 9, .4)
        out += [(f"opaska_{d}mm_{j + 1}|tie_{d}mm_{j + 1}", m) for j in range(ile)]
    return out
