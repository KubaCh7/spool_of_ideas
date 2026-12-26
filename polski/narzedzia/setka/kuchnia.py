"""101-175: kuchnia."""
from .domowe import *  # noqa: F403


@dom(101, "Dwa długie paski zachodzą na siebie i ściska je klips, więc długa przegroda ma od 25 do 41 cm. Krótkie wsuwasz z góry w nacięcia co 25 mm. Wysokość 44 mm.",
     "Two long strips overlap and a clip squeezes them, so the long divider is 25 to 41 cm. The short ones drop into notches every 25 mm. 44 mm high.", kam=(-62, 40), tyl=False)
def przegrodki():
    H, t = 44.0, 2.2
    a = box(0, 0, 232, H).difference(unary_union([box(x - 1.25, H / 2, x + 1.25, H + 1) for x in range(16, 220, 25)]))
    b = box(0, 0, 150, H).difference(unary_union([box(x - 1.25, -1, x + 1.25, H / 2 + .3) for x in (12, 62, 87, 137)]))
    a, b = prism(a, 0, t), prism(b, 0, t)
    k = prism(box(-4, 0, 4, 26).difference(box(-2.4, 1.6, 2.4, 30)), 0, 30)
    wid = a.transform(XZ) + a.transform(XZ).translate((178, 2.3, 0))
    wid += suma(b.transform(LEZY).translate((x - 1.1, -63.1 + dy, 0)) for x, dy in ((41, 0), (91, 0), (178 + 166, 2.3)))
    return wiele("dluga|long", a, 2) + wiele("krotka|short", b, 3) + wiele("klips|clip", k, 2), wid


@dom(104, "Trzy rzędy: pierwszy stoi na szafce, dwa kolejne na półkach 32 i 64 mm wyżej. Na słoiczki do 50 mm średnicy, po cztery w rzędzie.",
     "Three rows: the first stands on the cupboard floor, the other two on shelves 32 and 64 mm higher. For jars up to 50 mm wide, four per row.", kam=(-58, 26))
def schodki():
    b = Polygon([(0, 0), (102, 0), (102, 61.6), (51, 61.6), (51, 29.6), (0, 29.6)])
    b = b.difference(gladko(Polygon([(9, 9), (43, 9), (43, 21), (9, 21)]), 2)).difference(gladko(Polygon([(59, 9), (82, 9), (82, 53), (59, 53)]), 2))
    b = b.union(box(15, 28, 35, 31.8)).union(box(66, 60, 86, 63.8)).difference(box(90, -1, 92.7, 14.2))
    b = prism(b, 0, 4)
    g = R(222, 50, 5)
    p = prism(g.difference(siatka(g, 15, 2.8, 1.1, 5).difference(unary_union([box(s * 95 - 8, -30, s * 95 + 8, 30) for s in (-1, 1)]))), 0, 2.4) + prism(box(-106, -25, 106, -23.4), 0, 9)
    p -= suma(klocek(s * 95 - 2.1, s * 95 + 2.1, -10.12, 10.12, -1, 5) for s in (-1, 1))
    s_ = prism(box(-111, 0, 111, 28).difference(unary_union([box(s * 95 - 2.1, 14, s * 95 + 2.1, 30) for s in (-1, 1)])), 0, 2.4)
    wid = suma(stoi(b, s * 95 - 2) for s in (-1, 1)) + p.translate((0, 25, 29.6)) + p.translate((0, 76, 61.6)) + s_.transform(XZ).translate((0, 92.6, 0))
    return wiele("bok|side", b, 2) + wiele("polka|shelf", p, 2) + [("listwa|brace", s_)], wid


@dom(117, "Pasuje na półkę grubości 18 mm. Zmierz swoją i zmień `T` w pliku źródłowym. Wsuwasz klips na brzeg półki, kubek wieszasz za ucho. Do około pół kilo na hak, na wydruku jeszcze niesprawdzone.",
     "Fits a shelf 18 mm thick. Measure yours and change `T` in the source. Slide the clip onto the edge of the shelf and hang the mug by its handle. Up to about half a kilo per hook, not yet tested on a real print.", kam=(-50, 14), zmiany={**TYL, "wall_loops": "5"})
def haczyki_kubki():
    T = 18.0
    g = unary_union([box(-5, T, 62, T + 4.4), box(-5, -5, 0, T + 4.4), box(-5, -5, 46, 0), LineString([(27, -3), (27, -26), (20, -36), (8, -37), (0, -30), (0, -21)]).buffer(3.4), P(60, T + .2, 1.1), Polygon([(27, -4), (44, -4), (27, -20)])])
    m = profil(g, 16)
    return wiele("haczyk|hook", m, 3), suma(stoi(m, 55 * i) for i in range(3))


@dom(128, "Cztery szklanki do góry dnem, do 78 mm średnicy. Woda zostaje w tacce pod żeberkami.",
     "Four glasses upside down, up to 78 mm wide. The water stays in the tray under the ribs.", kam=(-58, 32), tyl=False, zmiany={**TYL, "wall_loops": "3", "sparse_infill_density": "10%"})
def ociekacz():
    g = R(176, 176, 18)
    m = fazowany(g, 0, 11, .8).trim_by_plane((0, 0, -1), -10) - prism(g.buffer(-2, 16), 1.4, 20)
    m += prism(unary_union([LineString([(-90, y), (90, y)]).buffer(.9) for y in range(-77, 78, 14)]).intersection(g.buffer(-7)), 1.3, 7)
    return [("ociekacz|rack", m + suma(walec(8.5, 1.3, 92, x, y, r2=5) + Manifold.sphere(5, 32).translate((x, y, 91.4)) for x in (-42, 42) for y in (-42, 42)))]


@dom(134, "Wciśnij drążek w podstawę. Na rolki do 23 cm wysokości z otworem od 28 mm.",
     "Press the rod into the base. For rolls up to 23 cm high with a hole of 28 mm or more.", kam=(-60, 18), tyl=False)
def recznik():
    r = 12.0
    d = drazek(240, r)
    o = Polygon([((r + .13) * np.cos(np.pi / 8 + np.pi / 4 * i), (r + .13) * np.sin(np.pi / 8 + np.pi / 4 * i)) for i in range(8)])
    b = fazowany(fala(74, 1.6, 24), 0, 9, 1) + walec(19, 8.9, 26, r2=15.5) - prism(o, 2.4, 60)
    return [("podstawa|base", b), ("drazek|rod", d)], b + d.translate((0, 0, -r * np.cos(np.pi / 8))).rotate((0, -90, 0)).translate((0, 0, 122.4))


@dom(139, "Nasuń na brzeg garnka (rant do 3 mm), łyżkę połóż w wycięciu. Drukuj z PETG: garnek jest gorący, a PLA zmięknie. Zdejmuj, zanim włożysz garnek do piekarnika.",
     "Slide it onto the rim of the pot (up to 3 mm thick) and lay the spoon in the notch. Print it in PETG: the pot is hot and PLA would soften. Take it off before the pot goes into the oven.", kam=(-40, 26), zmiany={**TYL, "wall_loops": "4"})
def garnek():
    m = fazowany(R(36, 17, 4), 0, 52, 1)
    m -= przod(Polygon([(-12, -1), (12, -1), (12, 5), (0, 18), (-12, 5)]), -20, 20)          # stoi do gory nogami: wyciecie na lyzke na stole
    m -= klocek(-30, 30, -.2, 3.0, 24, 60)
    m += walec(.7, -10, 10, n=16).rotate((0, 90, 0)).translate((0, 3.1, 47))
    return [("zaczep|clip", m)], m.rotate((180, 0, 0)).translate((0, 0, 52))


@dom(151, "Uchwyt trzymasz jak rączkę wiadra, a uszy siatek wchodzą w dwa haki. Do około 8 kg, na wydruku jeszcze niesprawdzone.",
     "Hold it like a bucket handle, the bag handles go into the two hooks. Up to about 8 kg, not yet tested on a real print.", kam=(-60, 22), tyl=False, zmiany={**TYL, "wall_loops": "6"})
def torby():
    g = unary_union([krzywa2([(-60, 6), (-30, 17), (0, 20), (30, 17), (60, 6)]).buffer(10)] + [krzywa2([(q * 60, 5), (q * 65, -16), (q * 53, -31), (q * 37, -28), (q * 34, -17)]).buffer(5.6) for q in (-1, 1)])
    m = fazowany(gladko(g, 2), 0, 24, 3)
    return [("uchwyt|handle", m)], m.transform(XZ)


@dom(156, "Trzy puszki po 400 ml (75 x 110 mm) zjeżdżają jedna za drugą. Boki łączą cztery listwy na wcisk. Dwa podajniki można postawić jeden na drugim.",
     "Three 400 ml cans (75 x 110 mm) roll down one after another. Four press-fit bars join the sides. Two dispensers stack.", kam=(-40, 24))
def puszki():
    DL, L = 112.0, 236.0
    t = np.tan(np.radians(7))
    zew = Polygon([(0, 0), (L, 0), (L, 98), (L - 26, 98), (30, 62), (0, 62)])
    okna = [gladko(Polygon([(x, 16 + (x - 6) * t + 12), (x + 46, 16 + (x + 40) * t + 12), (x + 46, 47 + (x + 46) * .16), (x, 47 + x * .16)]), 3) for x in (16, 70, 124, 178)]
    b = prism(gladko(zew, 1).difference(unary_union(okna)), 0, 2.6)
    szyna = LineString([(6, 9), (L - 6, 9 + (L - 12) * t)]).buffer(1.3, cap_style=2).union(box(4, 8, 7, 34))
    b += prism(szyna, 2.5, 12)
    LI = ((30, 1.8), (120, 1.8), (205, 1.8), (222, 90))
    b -= suma(klocek(y - 5.1, y + 5.1, z - .1, z + 3.1, -1, 9) for y, z in LI)
    lis = prism(box(-DL / 2, -7, DL / 2, 7).union(box(-DL / 2 - 2.6, -5, DL / 2 + 2.6, 5)), 0, 3.0)
    lewa = b.mirror((1, 0, 0))
    # prawy bok to lustrzane odbicie lewego
    wid = stoi(b, -DL / 2 - 2.6) + stoi(b, -DL / 2 - 2.6).mirror((1, 0, 0)) + suma(lis.translate((0, y, z)) for y, z in LI)
    return [("bok_lewy|left_side", b), ("bok_prawy|right_side", lewa)] + wiele("listwa|bar", lis, 4), wid


@dom(162, "Wciśnij hak w podstawę. Kiść wieszasz za ogonek, do około 1,5 kg.",
     "Press the hook into the base. Hang the bunch by its stalk, up to about 1.5 kg.", kam=(-28, 14), tyl=False, zmiany={**TYL, "wall_loops": "5"})
def banany():
    g = krzywa2([(0, 0), (6, 110), (-6, 196), (-44, 224), (-78, 208), (-80, 190)], 80).buffer(7.5).union(box(-9, -12, 9, 14)).intersection(box(-200, -11.6, 200, 300))
    h = profil(g, 14, 1.2)
    b = fazowany(P(0, -34, 65, 128), 0, 7, 1) + Manifold.batch_hull([klocek(-13, 13, -15, 15, 6, 7), klocek(-10, 10, -12, 12, 14, 15)]) - klocek(-7.1, 7.1, -9.1, 9.1, 3, 40)
    return [("podstawa|base", b), ("hak|hook", h)], b + stoi(h, -7, 0, 14.8)
