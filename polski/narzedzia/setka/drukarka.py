"""Do drukarki i filamentu, na tablice SKADIS, telefon i filmowanie: 726-800."""
from .domowe import *  # noqa: F403
from .salon import _kot
from .tablica import DNO, HAKI, PLECY, UZ, kieszenie, plecy, zmontowane

ZM = {**TYL, "wall_loops": "4"}
MOC = {**TYL, "wall_loops": "6", "sparse_infill_density": "25%"}
LEKKI = {**TYL, "wall_loops": "3", "sparse_infill_density": "8%"}
U = (" " + UZ[0], " " + UZ[1])
N = lambda t, h, w, x=0.0, y=0.0, k=0.0: przes(zmiesc(t, h, w), x, y, k)
WY = np.array([[0, 0, 1, 0], [1, 0, 0, 0], [0, 1, 0, 0]], float)


def _szp(m, r, h, x=0.0, y=0.0, z=0.0):
    """Os szpuli: walec z plytkim progiem."""
    return m + walec(r, z, z + h, x, y, n=96)


@dom(726, "Na rurkę PTFE 4 mm albo sam filament. Klips na ściankę do 6 mm (`T`), rolka z rowkiem kręci się na wydrukowanym trzpieniu.", "For a 4 mm PTFE tube or bare filament. It clips onto a wall up to 6 mm thick (`T`) and a grooved wheel spins on a printed pin.", kam=(-55, 28), tyl=False, zmiany=ZM)
def prowadnica():
    T = 6.0
    g = unary_union([box(-4, -30, 0, 6), box(-4, 0, T + 4, 6), box(T, -22, T + 4, 6), P(T + .2, -18, 1.2), box(-24, -4, 0, 6), P(-26, 1, 11)])
    m = prism(gladko(g, .8), 0, 6) + walec(5, 5.9, 16.4, -26, 1, n=48) + walec(5.0, 14.6, 15.6, -26, 1, r2=5.7) + walec(5.7, 15.6, 17, -26, 1, r2=4.8) - klocek(-26.8, -25.2, -9, 11, 9, 30)
    r = obrot([(5.4, 0), (13, 0), (13, 1.4), (10, 4), (13, 6.6), (13, 8), (5.4, 8)], 96)
    return [("ramie|arm", m), ("rolka|wheel", r)], m + r.translate((-26, 1, 6.3))


@dom(727, "Na taśmę dwustronną z boku drukarki: szczypce, skrobak, pięć kluczy i kieszeń na dysze. Nie zasłaniaj kratek ani wentylatorów.", "Fixes to the side of the printer with double-sided tape: pliers, a scraper, five keys and a nozzle pocket. Don't cover any vents.", kam=(-58, 26))
def narzedzia_druk():
    m = klocek(-75, 75, -3, 0, 0, 74) + (pudlo(R(150, 34, 4), 44, 1.6, 1.8).translate((0, -17, 0)))
    m += klocek(-22, -20.6, -33, -1, 1, 44) + klocek(30, 31.4, -33, -1, 1, 44) + prism(box(31, -33, 74, -1).difference(unary_union([P(40 + 7.4 * i, -10 - 13 * (i % 2), 2.6 + .3 * i) for i in range(5)])), 1, 40) + klocek(-21, 31, -18, -16.8, 1, 26)
    m -= przod(siatka(box(-72, 6, -24, 40), 14, 3, 1.4, 2), -40, -30)
    return [("organizer|caddy", m)]


@dom(728, "Na żel krzemionkowy: walec 7 x 6 cm z siatką 1,2 mm i wieczkiem na gwint. Kulki powinny mieć ponad 2 mm.", "For silica gel: a 7 x 6 cm drum with 1.2 mm slots and a screw lid. Beads should be larger than 2 mm.", kam=(-60, 26), tyl=False)
def zel():
    r = 33.0
    f = P(.9, 0, r - .4, 128)
    m = walec(r, 0, 52, n=128) - walec(r - 1.6, 1.4, 60, n=128)
    m -= suma(klocek(0, 60, -.6, .6, 5, 46).rotate((0, 0, 7.5 * i)) for i in range(48)) - suma(walec(r + 1, z, z + 1.6, n=96) for z in (18, 32))
    m += obrot([(r - 6, 53), (r - 1.4, 47), (r, 47), (r, 53)], 128)
    m += skret(P(.8, 0, r - 2.4, 128), 8, 360 * 8 / 4, co=.3).translate((0, 0, 52.9)) - walec(r - 6, 50, 70, n=96)
    c = fazowany(fala(r + .6, .8, 40), 0, 11, 1) - skret(P(.8, 0, r - 2.0, 128), 9.4, 360 * 9.4 / 4, co=.3).translate((0, 0, 2.4))
    return [("pojemnik|drum", m), ("wieczko|lid", c)], m + c.rotate((180, 0, 0)).translate((0, 0, 64.2))


@dom(729, "Na okrągły higrometr 41 mm (`D`) i ściankę pudła do 4 mm (`T`).", "For a round 41 mm hygrometer (`D`) and a box wall up to 4 mm thick (`T`).", kam=(-58, 24), tyl=False)
def higrometr():
    D, T = 41.0, 4.0
    g = P(0, 0, D / 2 + 3, 96).union(box(-15, 0, 15, D / 2 + 14))
    m = prism(gladko(g, 1.5), 0, 3.4) + walec(D / 2 + 3, 0, 14, n=96) - walec(D / 2 + .15, 2, 20, n=96) - walec(D / 2 - 3, -1, 9, n=96)
    h, sz, na = hak_plytki(T, 22)
    y = D / 2 + 7
    m -= sz(0, y)
    return [("oprawka|holder", m), ("hak|hook", h)], (m + na(0, y)).rotate((90, 0, 0)).translate((0, 0, D / 2 + 3))


@dom(730, "Dwie rolki na oś z drukowanego pręta i dwa boki. Szpula do 75 mm szerokości, rozstaw 11 cm.", "Two rollers on printed rods between two sides. For spools up to 75 mm wide, 11 cm apart.", kam=(-56, 26), tyl=False, zmiany=ZM)
def suche():
    b = gladko(Polygon([(-78, 0), (78, 0), (78, 14), (62, 32), (48, 32), (36, 12), (-36, 12), (-48, 32), (-62, 32), (-78, 14)]), 2).difference(unary_union([P(s * 55, 20, 5.2) for s in (-1, 1)])).difference(unary_union([box(s * 20 - 9.1, 3, s * 20 + 9.1, 7.2) for s in (-1, 1)]))
    b = prism(b, 0, 6)
    r = walec(9, 0, 74, n=8).rotate((0, 0, 22.5)) + walec(4.7, -7, 81, n=8).rotate((0, 0, 22.5))
    r = r.rotate((0, 90, 0)).translate((-37, 0, 9 * np.cos(np.pi / 8)))
    rr = walec(10, 0, 74, n=96) + walec(4.8, 73.9, 80.6, n=48)
    rr = walec(4.8, 0, .1) + rr - walec(4.95, -1, 8, n=48)
    k = walec(4.8, 0, 13.6, n=48)
    l = prism(box(-39, -11, 39, 11).union(box(-45, -9, 45, 9)), 0, 4)
    wid = suma(b.transform(WY).translate((s, 0, 0)) for s in (-45, 39)) + suma(l.translate((0, s * 20, 3.1)) for s in (-1, 1)) + suma((rr + k.translate((0, 0, -6.4))).rotate((0, 90, 0)).translate((-37, s * 55, 20)) for s in (-1, 1))
    return wiele("bok|side", b, 2) + wiele("laczenie|bar", l, 2) + wiele("rolka|roller", rr, 2) + wiele("kolek|pin", k, 2), wid


@dom(731, "Na szpulę o średnicy 200 mm (`D`) i rancie do 4 mm: pierścień z czterech ćwiartek. Karton nie pyli i nie ślizga się na rolkach.", "For 200 mm spools (`D`) with a rim up to 4 mm thick: a ring made of four quarters. No more cardboard dust or slipping.", kam=(-65, 34), tyl=False)
def karton():
    D = 200.0
    r = D / 2
    q = obrot([(r - 6, 0), (r + 2.2, 0), (r + 2.2, 7.6), (r - 6, 7.6), (r - 6, 6.0), (r + .2, 6.0), (r + .2, 1.6), (r - 6, 1.6)], 256)
    q = obrot([(r - 6, 0), (r + 2.2, 0), (r + 2.2, 7.4), (r + .2, 7.4), (r - 1.2, 6.0), (r + .2, 5.0), (r + .2, 1.6), (r - 6, 1.6)], 256)
    w = Polygon([(0, 0), (300, 0), (300, 300), (0, 300)])
    m = q ^ prism(w.buffer(-.1), -1, 20)
    m += prism(Polygon([(r - 4.6, .2), (r - 1.4, .2), (r - .8, -5), (r - 5.2, -5)]), 0, 1.6) - prism(affinity.rotate(Polygon([(r - 4.8, .3), (r - 1.2, .3), (r - .6, -5.3), (r - 5.4, -5.3)]), 90, origin=(0, 0)), -1, 9)
    return wiele("cwiartka|quarter", m, 4), suma(m.rotate((0, 0, 90 * i)) for i in range(4))


@dom(732, "Płytka 8 x 3 cm, grubości 0,4, 0,8 i 1,6 mm i miejsce na napis. Nazwę koloru wpiszesz w pliku (`T`). Sześć sztuk.", "An 8 x 3 cm chip with 0.4, 0.8 and 1.6 mm windows and room for a name. Set the colour in the source (`T`). You get six.", kam=(-78, 48), tyl=False)
def probki():
    T = "PLA"
    m = prism(R(80, 30, 4).difference(P(-34, 9, 2.4)), 0, 2.4)
    for i, h in enumerate((.4, .8, 1.6)):
        m -= prism(affinity.translate(R(21, 13, 2), -25 + 24.6 * i, -6), h, 9)
    m += prism(N(T, 8, 50, 4, 8.6), 2.3, 3.0)
    return wiele("probka|chip", m, 6), rowno([m] * 6, 88, 2, 38)


@dom(733, "Na trzydzieści próbek 80 x 30 mm z pomysłu 732, z wycięciem na palec.", "For thirty 80 x 30 mm chips from idea 732, with a thumb notch.", kam=(-60, 30), tyl=False)
def probki_pud():
    m = pudlo(R(85, 97, 4), 26, 1.4, 1.4)
    m -= bok(P(0, 28, 13), 30, 60) + bok(P(0, 28, 13), -60, -30)
    return [("pudelko|box", m)]


@dom(734, "Dwa wsporniki na wkręty 5 mm i drążek z odcinków 20 cm, do czterech szpul po 1 kg. Lepiej włóż do środka metalową rurkę 16 mm. Na wydruku jeszcze niesprawdzone.", "Two brackets for 5 mm screws and a rod of 20 cm sections, up to four 1 kg spools. A 16 mm metal tube is stronger. Not yet tested on a real print.", kam=(-55, 26), zmiany={**TYL, "wall_loops": "7", "sparse_infill_density": "30%"})
def szpule():
    b = gladko(unary_union([box(0, 0, 7, 110), Polygon([(6, 8), (6, 76), (96, 92), (112, 92), (112, 74), (100, 70)])]).union(P(104, 86, 15)), 2).difference(P(104, 88, 8.9)).difference(box(95.1, 88, 112.9, 120)).difference(gladko(Polygon([(16, 28), (16, 64), (74, 74)]), 4))
    b = prism(b, 0, 20) - suma((walec(2.7, -1, 20, n=8) + walec(5.6, 7, 200, n=32)).rotate((0, 90, 0)).translate((0, y, 10)) ^ klocek(-1, 60, 0, 120, 0, 20) for y in (14, 100))
    d = walec(8.4, 0, 200, n=8) + walec(5.0, 199.9, 218, n=8) - walec(5.25, -1, 19, n=8)
    A = np.array([[0, 0, 1, 0], [-1, 0, 0, 0], [0, 1, 0, 0]], float)
    return wiele("wspornik|bracket", b, 2) + wiele("drazek|rod", d, 2), b.transform(A).translate((-200, 0, 0)) + b.transform(A).translate((180, 0, 0)) + d.rotate((0, 90, 0)).translate((-210, -104, 88)) + d.rotate((0, 90, 0)).translate((-10, -104, 88))


@dom(735, "Szpulka 10 cm z otworem 20 mm, na około 80 g. Nie zakładaj jej do AMS, bo jest za mała.", "A 10 cm reel with a 20 mm hole for about 80 g. Too small for an AMS.", kam=(-58, 24), tyl=False)
def szpulka():
    a = obrot([(10, 0), (50, 0), (50, 2), (22, 2), (22, 26), (18, 26), (18, 2), (10, 2)], 128) - prism(siatka(P(0, 0, 48).difference(P(0, 0, 23)), 14, 4, 1.1, 1.6), -1, 9) - suma(walec(1.2, -1, 9, 46.6 * np.cos(q), 46.6 * np.sin(q), n=12) for q in np.radians(range(0, 360, 60)))
    b = obrot([(10, 0), (50, 0), (50, 2), (17.8, 2), (17.8, 14), (14, 14), (14, 2), (10, 2)], 128) - prism(siatka(P(0, 0, 48).difference(P(0, 0, 23)), 14, 4, 1.1, 1.6), -1, 9)
    return [("polowa_1|half_1", a), ("polowa_2|half_2", b)], a + b.rotate((180, 0, 0)).translate((0, 0, 28.1))


@dom(736, "Wkładasz końcówki w kanał 1,9 mm i tniesz nożykiem w skośnej szczelinie. Po stopieniu łączenia sprawdź, czy drut dalej przechodzi przez kanał.", "Put the ends in the 1.9 mm channel and cut through the slanted slot. After joining, check that the strand still passes the channel.", kam=(-60, 32), tyl=False, zmiany=MOC)
def laczenie():
    m = fazowany(R(60, 22, 4), 0, 14, .8)
    m -= bok(P(0, 14, .98, 24).union(box(-.98, 14, .98, 20)), -40, 40) - Manifold()
    m -= bok(P(0, 9.0, .98, 24).union(Polygon([(-.98 * .8, 9.5), (.98 * .8, 9.5), (0, 10.5)])), -40, 40)
    m -= klocek(-.35, .35, -20, 20, 5, 30).rotate((0, 0, 45)).translate((0, 0, 0))
    return [("szablon|jig", m)]


@dom(737, "Rączka z płytką 9 x 6 cm, ściereczkę wciskasz w szczeliny po bokach. Czyść płytę dopiero, gdy ostygnie.", "A handle with a 9 x 6 cm pad; press the cloth into the slots on the sides. Only clean the plate once it is cold.", kam=(-58, 28), tyl=False, zmiany=ZM)
def czyscik():
    m = fazowany(R(90, 60, 8), 0, 9, 1)
    m -= suma(bok(Polygon([(s * 24, 3.4), (s * 31, 3.4), (s * 31, 5.0), (s * 24, 5.0)]), -36, 36) for s in (-1, 1)) + suma(klocek(x - .5, x + .5, s * 26 - 6, s * 26 + 6, 4.9, 20) for x in range(-30, 31, 10) for s in (-1, 1))
    m += przod(unary_union([krzywa2([(-34, 6), (-30, 30), (0, 38), (30, 30), (34, 6)], 60).buffer(6)]).intersection(box(-60, 4, 60, 60)), -8, 8)
    return [("raczka|pad", m)], m


@dom(738, "Na sztyft do 28 mm (`D`), klips na ściankę do 8 mm (`T`) albo taśma.", "For a glue stick up to 28 mm wide (`D`). It clips onto a wall up to 8 mm thick (`T`) or sticks on with tape.", kam=(-55, 28))
def klej():
    D, T = 28.0, 8.0
    y = D / 2 + 3.4
    m = walec(D / 2 + 2, 0, 46, n=96) + klocek(-14, 14, 4, y, 0, 66) - walec(D / 2 + .4, 2, 99, n=96)
    m -= klocek(-11.16, 11.16, y - 3.4, y + 1, 53.92, 57.6) + klocek(-60, 60, -60, y - 2.9, 46, 99)
    h, _, _ = hak_plytki(T, 22)
    w = h.transform(np.array([[0, 0, 1, -11], [1, 0, 0, y], [0, 1, 0, 54.06]], float))
    return [("uchwyt|holder", m), ("hak|hook", h)], m + w


# ---------- testy ----------
@dom(739, "Mosty 5, 10, 20, 30, 40 i 50 mm, każdy podpisany. Szukasz pierwszego, który wisi.", "Bridges of 5, 10, 20, 30, 40 and 50 mm, each labelled. Look for the first one that sags.", kam=(-58, 24), tyl=False)
def mosty():
    m, x = Manifold(), 0.0
    W = (5, 10, 20, 30, 40, 50)
    L = sum(W) + 5 * 7
    m += klocek(0, L, -12, 12, 0, 1.6)
    m += klocek(0, 5, -5, 5, 0, 16.4)
    for w in W:
        m += klocek(x + 5 + w, x + 10 + w, -5, 5, 0, 16.4) + klocek(x + 1, x + 9 + w, -5, 5, 15, 16.4)
        m -= prism(N(str(w), 4.6, max(w, 6), x + 5 + w / 2, -8.6), 1.0, 9) if w > 5 else Manifold()
        x += w + 5
    return [("test|test", m)], m


@dom(740, "Ścianki od 30 do 80 stopni od pionu co 10. Powyżej 60 zwykle robi się brzydko i to jest normalne.", "Walls leaning 30 to 80 degrees from vertical in steps of 10. Above 60 it usually turns ugly and that is normal.", kam=(-55, 22), tyl=False)
def nawisy():
    m = klocek(0, 114, 0, 34, 0, 2) + klocek(0, 114, 0, 5, 0, 34)
    for i, a in enumerate((30, 40, 50, 60, 70, 80)):
        d = 18 * min(1.0, 1.0)
        dz = d / np.tan(np.radians(a)) if a > 45 else 18
        dy = d if a > 45 else 18 * np.tan(np.radians(a))
        m += bok(Polygon([(4.9, 32 - dz), (5 + dy, 32), (5 + dy, 33.4), (4.9, 33.4)]), 2 + 18.6 * i, 2 + 18.6 * i + 16)
        m -= prism(N(str(a), 6, 13, 10 + 18.6 * i, 28), 1.4, 9)
    return [("test|test", m)], m


@dom(741, "Dwa stożki 5 cm wysokości, 6 cm od siebie. Nitki między nimi to za ciepło albo za mała retrakcja.", "Two 5 cm cones, 6 cm apart. Strings between them mean too hot or too little retraction.", kam=(-60, 22), tyl=False)
def nitki():
    return [("test|test", fazowany(R(84, 20, 6), 0, 2, .4) + suma(walec(5, 1.9, 52, x, 0, r2=1.6, n=48) for x in (-30, 30)))]


@dom(742, "Trzy ramiona po 30 mm i otwór 10 mm. Mierzysz każdą oś osobno i wiesz, co poprawić.", "Three 30 mm arms and a 10 mm hole. Measure each axis on its own to see what to correct.", kam=(-55, 28), tyl=False)
def wymiary():
    m = klocek(0, 30, 0, 10, 0, 10) + klocek(0, 10, 0, 30, 0, 10) + klocek(0, 10, 0, 10, 0, 30) + klocek(10, 24, 10, 24, 0, 10) - walec(5, -1, 20, 17, 17, n=96)
    m -= przod(N("Z", 7, 7, 5, 22), -1, .6) + przod(N("X", 7, 7, 24, 5), -1, .6) + prism(N("Y", 7, 7, 5, 24), 9.4, 20)
    return [("kostka|cube", m)]


@dom(743, "Śruba i nakrętka w rozmiarach M6, M8, M10 i M12, a do M3, M4 i M5 płytka z otworami 2,5-5,4 mm.", "A bolt and nut in M6, M8, M10 and M12, plus a plate with 2.5 to 5.4 mm holes for M3, M4 and M5.", kam=(-60, 32), tyl=False, zmiany=MOC)
def gwinty():
    out = []
    for d, p in ((6, 1.0), (8, 1.25), (10, 1.5), (12, 1.75)):
        e = p * .29
        f = P(e, 0, d / 2 - e - .12, 64)
        s_ = fazowany(szesciokat(d * .92), 0, d * .6, .5) + skret(f, 18, 360 * 18 / p, co=.12).translate((0, 0, d * .6 - .1))
        n = fazowany(szesciokat(d * .92), 0, d * .8, .5) - skret(P(e, 0, d / 2 - e + .2, 64), d * .8 + 2, 360 * (d * .8 + 2) / p, co=.12).translate((0, 0, -1)) - walec(d / 2 + .5, -1, .6, r2=d / 2 - .5, n=48)
        out += [(f"sruba_M{d}|bolt_M{d}", s_), (f"nakretka_M{d}|nut_M{d}", n)]
    H = (2.5, 2.8, 3.2, 3.4, 4.2, 4.4, 5.2, 5.4)
    pl = fazowany(R(100, 22, 4), 0, 6, .6) - suma(walec(h / 2, -1, 9, -42 + 12 * i, 3, n=32) for i, h in enumerate(H)) - prism(unary_union([N(str(h), 3.8, 10, -42 + 12 * i, -5.6) for i, h in enumerate(H)]), 5.4, 9)
    return out + [("plytka|plate", pl)], rowno([m for _, m in out] + [pl], 34, 4, 34)


@dom(744, "Pięć zatrzasków o grubości od 0,8 do 2,4 mm i płytka z otworami. Wybierasz ten, który klika i nie pęka.", "Five snaps from 0.8 to 2.4 mm thick and a plate with slots. Pick the one that clicks without breaking.", kam=(-60, 28), tyl=False)
def zatrzaski():
    m = fazowany(R(110, 26, 4), 0, 3, .4)
    pl = fazowany(R(110, 26, 4), 0, 3, .4)
    for i, t in enumerate((.8, 1.2, 1.6, 2.0, 2.4)):
        x = -42 + 21 * i
        m += bok(Polygon([(0, 2.9), (t, 2.9), (t, 17), (t * .6, 19), (0, 19), (-1.2, 16.6), (-.0, 14.9), (0, 14.6)]).buffer(0), x - 4, x + 4)
        m -= prism(N(str(t), 5, 12, x, -8), 2.4, 9)
        pl -= klocek(x - 4.3, x + 4.3, -.9, t + .3, -1, 9)
        pl -= prism(N(str(t), 5, 12, x, -8), 2.4, 9)
    return [("zatrzaski|snaps", m), ("plytka|plate", pl)], m + pl.translate((0, 40, 0))


@dom(745, "Pięć zawiasów z luzem 0,2, 0,3, 0,4, 0,5 i 0,6 mm. Rusz każdym i zapamiętaj pierwszy, który nie jest sklejony.", "Five hinges with 0.2, 0.3, 0.4, 0.5 and 0.6 mm gaps. Move each one and remember the first that isn't fused.", kam=(-65, 34), tyl=False)
def zawiasy():
    M = Manifold()
    out = []
    for i, c in enumerate((.2, .3, .4, .5, .6)):
        r = 4.0
        tr = lambda x: bok(P(0, r, r, 32).union(box(-r, 0, r, r * .6)).intersection(box(-r, 0, r, 2 * r)), *x)
        A = tr((0, 6)) + tr((14 + 0, 20)) + klocek(0, 20, 0, 1, 0, 1)
        A = tr((0, 5.8)) + tr((14.2, 20)) + klocek(0, 20, -20, -r - .5, 0, 3) + klocek(0, 5.8, -20, 0, 0, 3) + klocek(14.2, 20, -20, 0, 0, 3)
        kon = lambda x, s, d: walec(2.6 + d, 0, 2.6 + d, r2=.02, n=32).rotate((0, 90 * s, 0)).translate((x, 0, r))
        A += kon(5.7, 1, 0) + kon(14.3, -1, 0)
        B = tr((5.8 + c, 14.2 - c)) + klocek(5.8 + c, 14.2 - c, 0, 20, 0, 3) + klocek(0, 20, r + .5, 20, 0, 3) - kon(5.7, 1, c * 1.42) - kon(14.3, -1, c * 1.42)
        B -= prism(N(str(c), 6, 15, 10, 14), 2.4, 9)
        out.append((f"zawias_{i + 1}|hinge_{i + 1}", A + B, 2))
    return out, rowno([q[1] for q in out], 26, 5)


@dom(746, "Dwanaście płytek 3 x 3 cm: linie, plaster, romby, kropki, fale i inne. Szukasz faktury do swoich rzeczy.", "Twelve 3 x 3 cm fields: lines, honeycomb, diamonds, dots, waves and more. Find a texture for your own designs.", kam=(-70, 44), tyl=False)
def faktury():
    b = box(-14, -14, 14, 14)
    I = np.arange(-16, 17, 3.2)
    li = lambda k, w=.7: unary_union([affinity.rotate(box(x - w, -30, x + w, 30), k, origin=(0, 0)) for x in np.arange(-28, 29, 3.2)])
    F = [li(0), li(45), li(0).union(li(90)), li(45).union(li(-45)), unary_union([P(x, y, 1, 16) for x in I for y in I]), siatka(b.buffer(4), 6, 1.4, 1.1, 1), unary_union([affinity.translate(szesciokat(2.5), 5 * i + (j % 2) * 2.5, 4.4 * j) for i in range(-4, 5) for j in range(-4, 5)]),
         unary_union([LineString([(x, 3.2 * j + 1.1 * np.sin(x)) for x in np.arange(-16, 16, .4)]).buffer(.6) for j in range(-6, 7)]), unary_union([P(0, 0, r, 48).difference(P(0, 0, r - 1.3, 48)) for r in range(3, 24, 3)]),
         unary_union([Polygon([(x, y), (x + 4, y), (x + 2, y + 3.4)]) for x in np.arange(-16, 16, 4.6) for y in np.arange(-16, 16, 4.4)]), unary_union([box(6 * i + (j % 2) * 3 - 2.6, 3 * j, 6 * i + (j % 2) * 3 + 2.6, 3 * j + 2.4) for i in range(-3, 4) for j in range(-6, 6)]), unary_union([affinity.rotate(box(-.8, 0, .8, 30), 20 * i, origin=(0, 0)) for i in range(18)])]
    m = fazowany(R(132, 100, 5), 0, 2.4, .4)
    for i, f in enumerate(F):
        q = f.intersection(b)
        q = q.buffer(0)
        m += prism(affinity.translate(q, -48 + 32 * (i % 4), 32 - 32 * (i // 4)), 2.3, 3.4)
    return [("faktury|textures", m)]


@dom(747, "Gniazda na cztery połówki piłek tenisowych (65 mm, `D`). Drukarka robi się cichsza dla podłogi, ale może się lekko kołysać.", "Seats for four tennis ball halves (65 mm, `D`). Quieter for the floor, though the printer may sway a little.", kam=(-58, 28), tyl=False, zmiany=MOC)
def antywib():
    D = 65.0
    m = Manifold.batch_hull([walec(42, 0, .1, n=96), walec(42, 8, 8.1, n=96), walec(38, 21, 22, n=96)]) - Manifold.sphere(D / 2 + .4, 96).translate((0, 0, D / 2 + 3 + 0)) - suma(walec(1.8, -1, 9, 14 * np.cos(q), 14 * np.sin(q), n=12) for q in (0, 2.1, 4.2))
    return wiele("gniazdo|seat", m, 4), rowno([m] * 4, 92, 2)


@dom(748, "Na blat do 30 mm (`T`), 16 x 11 cm, z kratki. PLA segreguj osobno, zwykły recykling go nie przerobi.", "For tabletops up to 30 mm thick (`T`), a 16 x 11 cm lattice bin. Keep PLA apart, household recycling can't process it.", kam=(-56, 26))
def scinki():
    T = 30.0
    m = kosz(160, 110, 100, 14, 1.4, 1.2, 17, 3.4, dno_siatka=False)
    y = 55
    h = profil(unary_union([box(0, 0, 4, 78), box(0, 74 - 0, 34, 78), box(0, 74 - T - 4, 30, 74 - T), P(28, 74 - T + .1, 1.4), Polygon([(3, 74 - T - 3), (3, 24), (28, 74 - T - 3)]), box(-14, 0, 1, 4), box(-14, 0, -10.6, 14)]), 14, 1)
    return [("kosz|bin", m)] + wiele("hak|hook", h, 2), m + suma(h.transform(np.array([[0, 0, 1, x - 7], [1, 0, 0, y + 1.0], [0, 1, 0, 60]], float)) for x in (-46, 46))


@dom(749, "Tabliczka 16 x 9 cm z tarczą na godzinę końca druku.", "A 16 x 9 cm sign with a dial for when the print ends.", kam=(-78, 46), tyl=False)
def nie_dotykac(en=False):
    T = ("PRINTING", "DON'T TOUCH", "DONE AT") if en else ("DRUKUJĘ", "NIE DOTYKAĆ", "KONIEC O")
    m = fazowany(R(162, 90, 8), 0, 5, .6)
    k, d = obrotowe(18, 5)
    m -= d.translate((44, -6, 0))
    m += (k - prism(Polygon([(-3, 4), (3, 4), (0, 15)]), 4.2, 9)).translate((44, -6, 0))
    m -= prism(unary_union([N(str(i or 12), 6.4, 8, 44 + 25.6 * np.sin(np.pi / 6 * i), -6 + 25.6 * np.cos(np.pi / 6 * i)) for i in range(12)] + [N(T[0], 17, 82, -34, 20), N(T[1], 12, 82, -34, -4), N(T[2], 8, 60, -34, -28)]), 4.3, 9)
    return [("tabliczka|sign", m, 2)]


@dom(750, "Na szpulę o krążku 200 mm i rdzeniu 80 mm (`D`, `d`), szerokość 67 mm. Przykładasz do rantu: kreska przy filamencie pokazuje gramy. Liczone dla PLA 1,24 g/cm3 i nawijania z upakowaniem 0,9.", "For spools with a 200 mm rim and 80 mm core (`D`, `d`), 67 mm wide. Hold it to the rim: the mark at the filament shows the grams left. Calculated for PLA at 1.24 g/cm3 with 0.9 packing.", kam=(-78, 46), tyl=False)
def gramy():
    D, d, w = 200.0, 80.0, 60.0
    k = np.pi / 4 * w / 1000 * 1.24 * .9 * (np.pi / 4) / .7854
    m = fazowany(box(-8, -13, 66, 13).buffer(-3).buffer(3), 0, 3, .4) + klocek(-8, -3, -13, 13, 0, 9)
    kr = []
    for g in range(0, 1001, 100):
        dd = np.sqrt(d * d + g / k)
        x = (D - dd) / 2
        if x > -2:
            kr += [box(x - .35, -13, x + .35, -5 if g % 200 == 0 else -8)] + ([N(str(g), 5, 11, x, 3, 90)] if g % 200 == 0 else [])
    return [("miarka|gauge", m - prism(unary_union(kr), 2.4, 9))]


@dom(751, "Na suwmiarkę 150 mm: szczęki siedzą w osłoniętym gnieździe. Na dwa wkręty 4 mm albo na taśmę.", "For a 150 mm caliper: the jaws sit in a covered pocket. Fix it with two 4 mm screws or tape.", kam=(-58, 24))
def suwmiarka():
    m = klocek(-48, 48, -4, 0, 0, 96) + klocek(-48, 48, -19, 0, 0, 46) - prism(R(80, 10.6, 1.4), 6, 90).translate((0, -9.4, 0)) - klocek(-10, 10, -30, -12, 12, 80)
    m -= wkret(-36, 74, -9, 1) + wkret(36, 74, -9, 1)
    return [("uchwyt|holder", m)]


# ---------- tablica SKADIS ----------
def _tab(nazwa, m, xs=(-20, 20), reszta=(), dod=None):
    m = kieszenie(m, xs)
    w = zmontowane(m, xs)
    return [(nazwa, m)] + HAKI + list(reszta), w + dod if dod is not None else w


def _polka(w, g, h=3.0, prog=0.0):
    """Polka z podporami, spod na -DNO."""
    m = prism(box(-w / 2, 2, w / 2, PLECY + g).buffer(-4).buffer(4).union(box(-w / 2, 2, w / 2, 12)), -DNO, -DNO + h)
    if prog:
        k = box(-w / 2, 2, w / 2, PLECY + g).buffer(-4).buffer(4).union(box(-w / 2, 2, w / 2, 12))
        m += prism(k.difference(k.buffer(-2)), -DNO, -DNO + h + prog)
    return m


@dom(752, "Ramię z rolką na jedną szpulę do 1 kg. Cztery zaczepy, PETG. Na wydruku jeszcze niesprawdzone." + U[0], "An arm for one spool up to 1 kg. Four hooks, PETG. Not yet tested on a real print." + U[1], kam=(58, 26), zmiany={**TYL, "wall_loops": "7", "sparse_infill_density": "30%"})
def szpula_tab():
    m = plecy(120, 60)
    r = Polygon([(7, -4), (30, -4), (96, 14), (96, 40), (90, 46), (84, 40), (84, 30), (14, 30), (7, 50)])
    m += bok(gladko(Polygon([(4, -4), (26, -4), (92, 24), (92, 44), (87, 47), (83, 42), (83, 36), (16, 36), (4, 52)]), 2), -11, 11)
    return _tab("ramie|arm", m, (-40, 0, 40))


@dom(753, "Na telefon do 12 mm grubości, kabel przechodzi przez wycięcie w półce." + U[0], "For phones up to 12 mm thick; the cable goes through the notch in the shelf." + U[1], kam=(60, 24))
def telefon_tab():
    m = plecy(84, 60) + bok(Polygon([(7, -4), (30, -4), (30, 12), (27, 12), (27, 0), (7, 0)]), -42, 42)
    m -= klocek(-7, 7, 9.4, 40, -9, 40) + klocek(-7, 7, 9.4, 24, -9, 40)
    return _tab("polka|shelf", m)


@dom(754, "Na uchwyty pada, rozstaw haków 8 cm (`W`)." + U[0], "For the grips of a pad, hooks 8 cm apart (`W`)." + U[1], kam=(60, 26), zmiany=MOC)
def pad_tab():
    W = 80.0
    m = plecy(110, 42) + suma(bok(gladko(Polygon([(4, -4), (52, -4), (60, 4), (60, 20), (56, 20), (54, 6), (16, 4), (4, 20)]), 1), s * W / 2 - 11, s * W / 2 + 11) for s in (-1, 1))
    return _tab("haki|hooks", m)


@dom(755, "Pięć rurek 13 mm pochylonych do ciebie, każda ma dno." + U[0], "Five 13 mm tubes leaning towards you, each with a floor." + U[1], kam=(60, 28))
def dlugopisy_tab():
    m = plecy(110, 42)
    g = Manifold.batch_hull([klocek(-48, 48, 2, 26, -4, -3), klocek(-48, 48, 14, 48, 45, 46), klocek(-48, 48, 2, 26, 20, 21)])
    dz = suma(walec(6.6, 4, 90, n=32).rotate((-24, 0, 0)).translate((-38 + 19 * i, 14, -4)) for i in range(5))
    return _tab("uchwyt|holder", m + g - dz)


@dom(756, "Na notes A5 do 2 cm grubości i ołówek w rurce z boku." + U[0], "For an A5 notebook up to 2 cm thick, with a pencil tube at the side." + U[1], kam=(60, 24))
def notes_tab():
    m = plecy(164, 56)
    m += bok(Polygon([(6, -4), (32, -4), (32, 30), (29.6, 30), (29.6, -1.4), (6, -1.4)]), -82, 70) + klocek(-82, -79.6, 6, 32, -4, 30) + klocek(67.6, 70, 6, 32, -4, 30)
    m -= przod(siatka(box(-74, 2, 62, 27), 14, 3.4, 1.4, 2), 28, 40)
    m += walec(7.4, -4, 44, 76, 14, n=48) - walec(5.4, -2.4, 60, 76, 14, n=48)
    return _tab("kieszen|pocket", m, (-60, -20, 20, 60))


@dom(757, "Na wkład zegarowy o średnicy 50-57 mm (`D`) albo mechanizm z osią 8 mm. Kreski co pięć minut." + U[0], "For a clock insert of 50 to 57 mm (`D`). Marks every five minutes." + U[1], kam=(62, 20), tyl=False)
def zegar_tab():
    D = 50.4
    m = plecy(110, 42) ^ przod(box(-55, -4, 55, 38), -1, 20)
    t = przod(P(0, 12, 58, 128), 0, 9).trim_by_plane((0, 0, 1), -DNO) + klocek(-40, 40, 0, 20, -DNO, -DNO + 4)
    m = przod(P(0, 30, 58, 128).intersection(box(-99, -DNO, 99, 99)), 0, 14) + klocek(-46, 46, 0, 30, -DNO, 0)
    m -= przod(P(0, 32, D / 2, 96), 8.2, 40) + przod(unary_union([przes(box(-1, -4, 1, 4) if i % 3 else box(-1.8, -6, 1.8, 6), 44 * np.sin(np.pi / 6 * i), 32 + 44 * np.cos(np.pi / 6 * i), -30 * i) for i in range(12)]), 13.2, 30)
    return _tab("zegar|clock", m)


@dom(758, "Na kubek do 88 mm (`D`), wycięcie na ucho z przodu. Do 400 ml, na gorące uważaj." + U[0], "For mugs up to 88 mm wide (`D`), with a gap for the handle at the front. Up to 400 ml, careful with hot drinks." + U[1], kam=(56, 30), zmiany=MOC)
def kubek_tab():
    D = 88.0
    y = PLECY + D / 2 + 1
    m = plecy(104, 52) + walec(D / 2 + 3, -DNO, 30, 0, y, n=128) - walec(D / 2 + .3, -DNO + 2.6, 60, 0, y, n=128) - walec(D / 2 - 14, -9, 9, 0, y, n=96)
    m -= klocek(-13, 13, y + 20, y + 80, 6, 60)
    m -= klocek(-60, 60, PLECY, 200, 30, 90)
    return _tab("uchwyt|holder", m, (-40, 0, 40))


@dom(759, "Na powerbank do 75 x 26 mm (`A`, `G`), otwarty przód do podglądu diod." + U[0], "For a power bank up to 75 x 26 mm (`A`, `G`), with an open front so you can see the LEDs." + U[1], kam=(60, 26))
def powerbank_tab():
    A, G = 75.0, 26.0
    m = plecy(A + 10, 56)
    m += prism(box(-A / 2 - 2.4, 6, A / 2 + 2.4, PLECY + G + 2.4), -DNO, 44) - prism(box(-A / 2, PLECY, A / 2, PLECY + G), -DNO + 2, 60) - przod(gladko(Polygon([(-A / 2 + 10, 8), (A / 2 - 10, 8), (A / 2 - 10, 90), (-A / 2 + 10, 90)]), 5), PLECY + 4, 99)
    return _tab("kieszen|pocket", m)


@dom(760, "Na router do 4 cm grubości i 24 cm szerokości, kable wychodzą dołem. Zostaw go otwartego z góry, bo grzeje." + U[0], "For routers up to 4 cm thick, with room for cables below. Keep the top open, it gets warm." + U[1], kam=(58, 24), zmiany=ZM)
def router_tab():
    G = 40.0
    m = plecy(200, 42)
    for s in (-1, 1):
        m += bok(Polygon([(6, -4), (PLECY + G + 4, -4), (PLECY + G + 4, 30), (PLECY + G + 1, 30), (PLECY + G + 1, 0), (6, 0)]), s * 80 - 20, s * 80 + 20)
    return _tab("polka|shelf", m, (-60, -20, 20, 60))


@dom(761, "Obejma na ramię lampki 12 mm (`D`), otwarta z przodu." + U[0], "An open clip for a 12 mm lamp arm (`D`)." + U[1], kam=(60, 28), tyl=False, zmiany=MOC)
def lampka_tab():
    D = 12.0
    c = P(0, 24, D / 2 + 3.4).union(box(-6, 4, 6, 20)).difference(P(0, 24, D / 2 + .15)).difference(Polygon([(0, 24), (-14, 44), (14, 44)]))
    return _tab("klips|clip", plecy(62) + prism(gladko(c, .5), -DNO, 26))


@dom(762, "Dziesięć otworów od 5 do 14 mm, włosie zostaje u góry." + U[0], "Ten holes from 5 to 14 mm, bristles stay on top." + U[1], kam=(60, 32))
def pedzle_tab():
    m = plecy(164, 42) + prism(box(-82, 2, 82, 50).buffer(-5).buffer(5).union(box(-82, 2, 82, 12)), -DNO, 0) + prism(box(-82, 2, 82, 50).buffer(-5).buffer(5).union(box(-82, 2, 82, 12)).difference(box(-79.6, 0, 79.6, 47.6)), -DNO, 6)
    m -= suma(walec(d / 2 + .3, -9, 20, -66 + 33 * (i % 5), 20 + 17 * (i // 5), n=32) for i, d in enumerate((14, 12, 11, 10, 9, 8, 8, 7, 6, 5)))
    return _tab("polka|rack", m, (-60, -20, 20, 60))


@dom(763, "Dziesięć buteleczek do 32 mm (`D`) w dwóch rzędach, tylny o 2 cm wyżej." + U[0], "Ten bottles up to 32 mm wide (`D`) in two rows, the back one 2 cm higher." + U[1], kam=(60, 28), zmiany=LEKKI)
def farbki_tab():
    D = 32.6
    k = box(-90, 2, 90, 80).buffer(-5).buffer(5).union(box(-90, 2, 90, 12))
    m = plecy(180, 42) + prism(k, -DNO, 12) + prism(k.intersection(box(-99, 0, 99, 43)), -DNO, 32)
    for i in range(5):
        x = -70 + 35 * i
        m -= walec(D / 2, 0, 60, x, 62, n=64) + walec(D / 2, 20, 60, x, 26, n=64)
    return _tab("polka|rack", m, (-60, -20, 20, 60))


@dom(764, "Tacka 20 x 9 cm z rantem 2 cm." + U[0], "A 20 x 9 cm tray with a 2 cm rim." + U[1], kam=(58, 32))
def tacka_tab():
    k = box(-100, 2, 100, 96).buffer(-6).buffer(6).union(box(-100, 2, 100, 14))
    return _tab("tacka|tray", plecy(200, 42) + prism(k, -DNO, 18) - prism(k.buffer(-2).intersection(box(-99, PLECY, 99, 99)), -DNO + 1.6, 40), (-80, -40, 0, 40, 80))


@dom(765, "Pręt 18 cm na szpulki z otworem od 9 mm. Wyjmujesz go do góry." + U[0], "An 18 cm rod for reels with a 9 mm or larger hole. Lift it out to change them." + U[1], kam=(58, 26), zmiany=ZM)
def wstazki_tab():
    m = plecy(200, 42)
    a = gladko(Polygon([(4, -4), (20, -4), (58, 16), (58, 34), (4, 34)]), 2).difference(P(46, 26, 4.5)).difference(box(41.5, 26, 50.5, 60))
    m += suma(bok(a, s * 97 - 3, s * 97 + 3) for s in (-1, 1))
    p = drazek(198, 4.2)
    return _tab("ramiona|arms", m, (-80, -40, 0, 40, 80), [("pret|rod", p)], p.translate((0, 46, 22)))


@dom(766, "Sprężynująca listewka 10 cm trzyma kartki do 1 mm." + U[0], "A springy 10 cm bar holds cards up to 1 mm thick." + U[1], kam=(60, 26), tyl=False)
def kartki_tab():
    m = plecy(110, 42) + bok(gladko(Polygon([(6, -4), (15, -4), (17, 0), (10.6, 22), (13, 30), (11.6, 31), (8.35, 22), (13.4, 1), (6, 1)]), .3), -50, 50)
    return _tab("klips|clip", m)


@dom(767, "Na kalkulator do 85 x 17 mm (`A`, `G`), wsuwasz go z góry." + U[0], "For calculators up to 85 x 17 mm (`A`, `G`), slide it in from the top." + U[1], kam=(60, 24))
def kalkulator_tab():
    A, G = 85.0, 17.0
    m = plecy(A + 10, 56) + prism(box(-A / 2 - 2.4, 6, A / 2 + 2.4, PLECY + G + 2.4), -DNO, 60) - prism(box(-A / 2, PLECY, A / 2, PLECY + G), -DNO + 2, 90) - przod(box(-A / 2 + 5, 8, A / 2 - 5, 90), PLECY + 4, 99)
    return _tab("kieszen|pocket", m, (-20, 20))


@dom(768, "Na pudełko 23 x 12 x 7 cm (`B`, `G`), leży na boku i wyciągasz przodem." + U[0], "For a 12 x 7 cm glove box end (`B`, `G`); it stands on its side and opens to the front." + U[1], kam=(56, 26), zmiany=ZM)
def rekawiczki_tab():
    B, G = 124.0, 74.0
    m = plecy(B + 8, 60)
    k = box(-B / 2 - 2, 4, B / 2 + 2, PLECY + G + 2)
    m += prism(k, -DNO, 46) - prism(box(-B / 2, PLECY, B / 2, PLECY + G), -DNO + 2, 90)
    m -= przod(gladko(box(-B / 2 + 12, 14, B / 2 - 12, 90), 8), PLECY + 10, 200) + prism(siatka(box(-B / 2, PLECY, B / 2, PLECY + G), 20, 5, 1.1, 6), -9, 0)
    m -= bok(siatka(box(PLECY + 2, 2, PLECY + G, 42), 18, 4, 1.4, 3), -99, 99)
    return _tab("kosz|holder", m, (-40, 0, 40))


@dom(769, "Na termometr 42 x 32 mm (`A`, `B`) i 14 mm grubości, okienko pokazuje cały ekran." + U[0], "For a 42 x 32 mm thermometer (`A`, `B`), 14 mm thick; the window shows the whole screen." + U[1], kam=(62, 24), tyl=False)
def termometr_tab():
    A, B, G = 42.6, 32.6, 14.4
    m = plecy(62, 42) + prism(box(-A / 2 - 2.4, 6, A / 2 + 2.4, PLECY + G + 2), -DNO, 34) - prism(box(-A / 2, PLECY, A / 2, PLECY + G), -DNO + 2.4, 60) - przod(box(-A / 2 + 3, 1.6, A / 2 - 3, 60), PLECY + 2, 99)
    return _tab("ramka|frame", m)


@dom(770, "Na rolkę do 11 cm średnicy i 8 cm szerokości, z krawędzią do odrywania." + U[0], "For rolls up to 11 cm across and 8 cm wide, with a tear edge." + U[1], kam=(58, 26), zmiany=ZM)
def naklejki_tab():
    m = plecy(110, 56)
    a = gladko(Polygon([(4, -4), (72, -4), (76, 4), (76, 12), (66, 46), (52, 46), (4, 52)]), 2).difference(P(58, 36, 5.5)).difference(box(52.5, 36, 63.5, 70)).difference(gladko(Polygon([(14, 6), (62, 6), (50, 26), (14, 40)]), 4))
    m += suma(bok(a, s * 45 - 2.6, s * 45 + 2.6) for s in (-1, 1)) + bok(Polygon([(66, -4), (76, -4), (80, 6), (74, 2), (66, -1)]), -47, 47)
    p = drazek(98, 5.2)
    return _tab("uchwyt|holder", m, (-20, 20), [("pret|rod", p)], p.translate((0, 58, 31)))


@dom(771, "Trójkątna półka 14 cm na prawy albo lewy róg tablicy." + U[0], "A triangular 14 cm shelf for either corner of the board." + U[1], kam=(56, 30))
def naroznik_tab():
    k = gladko(Polygon([(-70, 2), (70, 2), (70, 60), (60, 96), (-40, 60), (-70, 24)]), 6).union(box(-70, 2, 70, 12))
    return _tab("polka|shelf", plecy(140, 42) + prism(k, -DNO, -DNO + 2.4) + prism(k.difference(k.buffer(-2)), -DNO, 6), (-40, 0, 40))


@dom(772, "Na książkę do 3 cm grubości, okładką do przodu." + U[0], "For books up to 3 cm thick, cover facing out." + U[1], kam=(60, 22))
def ksiazka_tab():
    m = plecy(150, 60) + bok(Polygon([(6, -4), (43, -4), (43, 22), (40, 22), (40, -.6), (6, -.6)]), -75, 75) - przod(gladko(box(-55, 5, 55, 60), 5), 38, 60)
    return _tab("polka|shelf", m, (-40, 0, 40))


@dom(773, "Na zdjęcie 10 x 15 cm (`A`, `B`), wsuwasz je z góry." + U[0], "For a 10 x 15 cm photo (`A`, `B`), slide it in from the top." + U[1], kam=(64, 20))
def ramka_tab():
    A, B = 101.0, 151.0
    k = box(-A / 2 - 8, -DNO, A / 2 + 8, B + 4)
    m = plecy(A + 16, 42)
    m += przod(k.buffer(-4).buffer(4).union(box(-A / 2 - 8, -DNO, A / 2 + 8, 20)), PLECY - 2, PLECY + 5) - przod(box(-A / 2, 2, A / 2, B + 20), PLECY + 1, PLECY + 3) - przod(box(-A / 2 + 4, 6, A / 2 - 4, B + 20), PLECY + 2, 99)
    m -= przod(siatka(box(-A / 2, 46, A / 2, B), 18, 5, 1.4, 4), -1, 99)
    return _tab("ramka|frame", m, (-40, 0, 40))


@dom(774, "Na sukulenta w doniczce do 7 cm. Bez odpływu, podlewaj po łyżce." + U[0], "For a succulent in a pot up to 7 cm wide. No drain hole, so water it by the spoonful." + U[1], kam=(58, 26), zmiany=ZM)
def doniczka_tab():
    y = PLECY + 40
    m = plecy(84, 56) + (walec(28, -DNO, 66, 0, y, r2=40, n=9) + klocek(-26, 26, 4, y - 14, -DNO, 44)) - walec(25.6, -DNO + 2, 66.1, 0, y, r2=37.6, n=9)
    return _tab("doniczka|planter", m.trim_by_plane((0, 1, 0), 0))


@dom(775, "Dwie rynny po 16 cm na kulkę do 16 mm, spadają w przeciwne strony. Wydrukuj plik kilka razy i ułóż dłuższy tor." + U[0], "Two 16 cm gutters for a ball up to 16 mm, sloping opposite ways. Print the file a few times for a longer run." + U[1], kam=(58, 28))
def tor_tab():
    out, wid = [], Manifold()
    for i in range(2):
        s = 1 if i % 2 == 0 else -1
        ry = bok(Polygon([(4, -4), (30, -4), (30, 12), (28, 12), (28, 4), (24, 0), (14, 0), (9, 4), (9, 12), (4, 12)]), -82, 82)
        sp = Manifold.batch_hull([klocek(-82, -81.9, 9.1, 27.9, 7, 40), klocek(81.9, 82, 9.1, 27.9, .5, 40)])
        ry = bok(Polygon([(4, -4), (31, -4), (31, 18), (4, 18)]), -82, 82) - Manifold.batch_hull([klocek(-79.4, -79.3, 9.4, 28.6, 9, 60), klocek(82, 82.1, 9.4, 28.6, 2, 60), klocek(-79.4, -79.3, 15, 23, 4.4, 60), klocek(82, 82.1, 15, 23, -2.4, 60)])
        m = plecy(164, 42) + ry
        if s < 0:
            m = m.mirror((1, 0, 0))
        m = kieszenie(m, (-60, -20, 20, 60))
        out.append((f"rynna_{i + 1}|gutter_{i + 1}", m))
        wid += zmontowane(m, (-60, 60)).translate((40 * i, 0, -80 * i))
    return out + HAKI + [(a.replace("_1", "_3").replace("_2", "_4"), b) for a, b in HAKI], wid


# ---------- telefon i filmowanie ----------
@dom(776, "Na trzy karty nano SIM i szpilkę. Wieko się wysuwa, oczko na kółko.", "For three nano SIM cards and the ejector pin. A sliding lid and an eye for a ring.", kam=(-70, 42), tyl=False)
def sim():
    m, v = z_wiekiem(52, 22, 3.4)
    m += prism(box(-26.5, -11.5, 26.5, 11.5).difference(unary_union([affinity.translate(R(9.2, 12.8, .8), -19 + 12 * i, -2.2) for i in range(3)])).difference(affinity.translate(R(9, 18, 2), 18, 0)).difference(box(-24, 6.4, 12, 10)), 1.1, 3.2)
    m += prism(gladko(box(-40, -6, -27, 6), 2).difference(P(-35, 0, 2.6)), 0, 5)
    return [("etui|case", m), ("wieko|lid", v)], m + v.translate((24, 0, 4.8))


@dom(777, "Płytka 86 x 54 mm: wyłamujesz nóżkę i wkładasz ją w szczelinę. Telefon stoi pionowo albo poziomo.", "An 86 x 54 mm card with a leg that slots in. Your phone stands upright or sideways.", kam=(-70, 40), tyl=False, zmiany=MOC)
def karta_statyw():
    a = gladko(Polygon([(-43, -27), (43, -27), (43, 27), (-43, 27)]), 3)
    a = prism(a.difference(box(-1.7, -28, 1.7, 0)).difference(gladko(Polygon([(16, -28), (30, -28), (30, -17), (20, -17)]), .5)), 0, 3.2)
    b = prism(gladko(Polygon([(-43, -27), (30, -27), (30, 5), (10, 27), (-43, 27)]), 3).difference(box(-1.7, 0, 1.7, 60)).difference(gladko(Polygon([(-30, -28), (-16, -28), (-20, -17), (-30, -17)]), .5)), 0, 3.2)
    return [("karta_1|card_1", a), ("karta_2|card_2", b)], a.rotate((90, 0, 0)).translate((0, 1.6, 27)) + b.rotate((90, 0, 90)).translate((-1.6, 0, 27))


@dom(778, "Na telefon 65-90 mm szerokości, ściskany gumką recepturką, i nakrętkę 1/4 cala (11,1 mm). Do lekkiego statywu.", "For phones 65 to 90 mm wide, clamped by a rubber band, with a pocket for a 1/4 inch nut (11.1 mm). For a light tripod.", kam=(-55, 26), tyl=False, zmiany=MOC)
def statyw_ad():
    A = profil(gladko(unary_union([box(0, 0, 76, 13), box(0, 0, 6, 30), box(0, 26, 10, 30)]), .6), 30, 1)
    A -= klocek(12, 90, 4, 9.2, 7.8, 22.2)
    A -= walec(3.4, -1, 14, n=8).rotate((-90, 0, 0)).translate((6, 0, 15)) + klocek(-1, 11.8, 3.6, 9.4, 9.2, 20.8) + Manifold()
    B = klocek(14, 86, 4.2, 9.0, 8, 22) + profil(gladko(unary_union([box(82, 0, 90, 30), box(80, 26, 90, 30)]), .6), 30, 1)
    B = B.translate((0, 0, 0))
    haki_ = lambda x: klocek(x - 1.5, x + 1.5, -3, 0.1, 11, 19)
    A += haki_(16)
    return [("korpus|body", A), ("szczeka|jaw", B.rotate((0, 90, 0)).translate((0, 0, 90)))], A + B.translate((6, 0, 0))


@dom(779, "Na telefon 72-82 mm szerokości (`A`) i 11 mm grubości. Rączka 10 cm z paskiem na nadgarstek przez otwór.", "For phones 72 to 82 mm wide (`A`), 11 mm thick. A 10 cm handle with a hole for a wrist strap.", kam=(-60, 22), tyl=False, zmiany=MOC)
def raczka_nagr():
    A = 79.0
    g = unary_union([box(-A / 2 - 5, 0, A / 2 + 5, 6), Polygon([(-A / 2 - 5, 0), (-A / 2, 0), (-A / 2 - .4, 24), (-A / 2 + 3, 28), (-A / 2, 31), (-A / 2 - 4, 28)]), Polygon([(A / 2 + 5, 0), (A / 2, 0), (A / 2 + .4, 24), (A / 2 - 3, 28), (A / 2, 31), (A / 2 + 4, 28)])])
    u = profil(gladko(g, .8), 24, 1.4)
    u += klocek(-10, 10, -16, .1, 0, 24)
    u -= klocek(-5.1, 5.1, -30, -1.4, 6.9, 17.1)
    r = Manifold.batch_hull([walec(13, 0, 1, n=48), walec(15, 5, 95, n=48), walec(12, 100, 101, n=48)]) + klocek(-4.95, 4.95, -4.95, 4.95, 100.9, 115) - walec(3, -40, 40, n=8).rotate((90, 0, 0)).translate((0, 0, 12))
    return [("uchwyt|cradle", u), ("raczka|handle", r)], u.transform(XZ).translate((0, 12, 117)) + r


@dom(780, "Wózek 9 x 7 cm na czterech kołach 3 cm, z oporem na telefon. Osie drukują się osobno i wchodzą na wcisk.", "A 9 x 7 cm trolley on four 3 cm wheels with a rest for the phone. The axles are printed and press-fit.", kam=(-56, 26), tyl=False, zmiany=ZM)
def wozek():
    m = fazowany(R(96, 66, 6), 0, 14, 1) - klocek(-36, 36, -20, 20, 5, 40) + klocek(-34, 34, 14, 17.6, 4, 44) + klocek(-34, 34, -8, -5, 4, 18)
    m += suma(bok(Polygon([(17, 5), (17, 36), (32, 5)]), s * 32.5 - 1.5, s * 32.5 + 1.5) for s in (-1, 1))
    for x in (-34, 34):
        m -= przod(P(x, 7, 3.4).union(Polygon([(x - 2.4, 9.4), (x + 2.4, 9.4), (x, 11.8)])), -50, 50)
    k = obrot([(3.05, 0), (13, 0), (15, 1.4), (15, 6.6), (13, 8), (3.05, 8)], 96)
    o = drazek(84, 3.05)
    return [("wozek|trolley", m)] + wiele("kolo|wheel", k, 4) + wiele("os|axle", o, 2), m + suma(k.rotate((90, 0, 0)).translate((x, s * 38 + 4, 7)) for x in (-34, 34) for s in (-1, 1)) + suma(o.rotate((0, 0, 90)).translate((x, 0, 4.2)) for x in (-34, 34))


@dom(781, "Talerz 16 cm z podziałką co 15 stopni. Kręci się na trzpieniu i pierścieniu ślizgowym. Kropla smaru silikonowego pomaga.", "A 16 cm plate with marks every 15 degrees. It turns on a post and a sliding ring. A drop of silicone grease helps.", kam=(-60, 28), tyl=False, zmiany=ZM)
def obrotnica():
    t = fazowany(P(0, 0, 80, 160), 0, 4, .8) - prism(unary_union([affinity.rotate(box(-.6, 71, .6, 78), 15 * i, origin=(0, 0)) for i in range(24)]), -1, .8) + obrot([(6.3, 3.9), (12, 3.9), (12, 12), (6.3, 12)], 96) + obrot([(33, 3.9), (37, 3.9), (36, 12), (34, 12)], 128)
    b = fazowany(P(0, 0, 39.6, 128), 0, 4, .8) - prism(siatka(P(0, 0, 30).difference(P(0, 0, 16)), 18, 5, 1.1, 1), -1, 9) + walec(6, 3.9, 11.6, n=64) + obrot([(31, 3.9), (39, 3.9), (39, 4.2), (31, 4.2)], 128)
    return [("talerz|plate", t), ("podstawa|base", b)], b + t.rotate((180, 0, 0)).translate((0, 0, 16.4))


@dom(782, "Dwie podpórki trzymają karton A4 albo A3 w łuku: dół leży, góra stoi. Grubość kartonu do 1,2 mm (`G`).", "Two supports hold an A4 or A3 sheet in a curve: flat at the front, upright at the back. For card up to 1.2 mm thick (`G`).", kam=(-55, 24))
def tlo():
    G = 1.4
    k = krzywa2([(-42, 4.4), (14, 4.6), (42, 15), (57, 42), (60, 82), (60, 118)], 120)
    g = unary_union([k.buffer(3.6), Polygon([(14, 0), (75, 0), (75, 4), (63, 68), (55, 41), (41, 16), (14, 6)]), box(-42, 0, 75, 4)]).intersection(box(-43, 0, 90, 118))
    g = g.difference(gladko(Polygon([(43, 7), (69, 7), (62, 48), (55, 26)]), 3))
    m = prism(g, 0, 12) - prism(k.buffer(G / 2, cap_style=2).union(box(60 - G / 2, 110, 60 + G / 2, 130)), 2.4, 20)
    n = m.mirror((1, 0, 0))
    B = np.array([[0, 0, -1, 0], [-1, 0, 0, 0], [0, 1, 0, 0]], float)
    return [("lewa|left", m), ("prawa|right", n)], m.transform(WY) + n.transform(B).translate((200, 0, 0))


@dom(783, "Na lampkę panelową 150 x 85 mm (`A`, `B`) do 20 mm grubości: kalka albo kartka wsuwa się przed światło. Tylko LED, żarówka zapaliłaby papier.", "For a 150 x 85 mm LED panel (`A`, `B`) up to 20 mm thick: tracing paper slides in front of the light. LED only, a hot bulb would burn the paper.", kam=(-70, 26), zmiany=ZM)
def dyfuzor():
    A, B = 151.0, 86.0
    m = prism(R(A + 8, B + 8, 5).difference(R(A - 8, B - 8, 3)), 0, 3) + prism(R(A + 8, B + 8, 5).difference(R(A, B, 2)), 0, 34)
    m += suma(Manifold.batch_hull([klocek(sx * A / 2 - .5, sx * A / 2 + .5, y - 8, y + 8, 5 - 0, 5.1), klocek(sx * (A / 2 - 3), sx * (A / 2 + .5), y - 8, y + 8, 8.4, 9.4)]) if sx > 0 else Manifold.batch_hull([klocek(-A / 2 - .5, -A / 2 + .5, y - 8, y + 8, 5, 5.1), klocek(-A / 2 - .5, -A / 2 + 3, y - 8, y + 8, 8.4, 9.4)]) for sx in (-1, 1) for y in (-24, 24))
    m -= klocek(-A / 2, A / 2, B / 2 - 1, B / 2 + 9, 3, 5) + klocek(-14, 14, -B, -B / 2 + 1, 10, 60)
    return [("ramka|frame", m)], m.rotate((90, 0, 0)).translate((0, 0, B / 2 + 4))


@dom(784, "Trzy ramki 80 x 60 mm (`A`, `B`) z dwóch połówek na kołki. Między nie wkładasz kolorową folię.", "Three 80 x 60 mm frames (`A`, `B`), each of two halves with pegs. Put coloured film between them.", kam=(-72, 42), tyl=False)
def filtry():
    A, B = 80.0, 60.0
    g = R(A, B, 5).difference(R(A - 14, B - 14, 3))
    K = [(sx * (A / 2 - 3.6), sy * (B / 2 - 3.6)) for sx in (-1, 1) for sy in (-1, 1)]
    a = prism(g, 0, 1.6) + suma(walec(1.5, 1.5, 3.2, x, y, n=20) for x, y in K)
    b = prism(g.difference(unary_union([P(x, y, 1.58, 20) for x, y in K])), 0, 1.8)
    return wiele("przod|front", a, 3) + wiele("tyl|back", b, 3), a + b.translate((0, 0, 9)) + suma(a.translate((92 * i, 0, 0)) for i in (1, 2))


@dom(785, "Słupek 20 cm z podziałką co centymetr i ruchomym wskaźnikiem. Zapamiętujesz wysokość i kąt.", "A 20 cm post with centimetre marks and a sliding pointer, plus angle marks on the base.", kam=(-60, 18), tyl=False)
def znacznik_kam():
    b = fazowany(P(0, 0, 32, 96), 0, 6, 1) - klocek(-10.16, 10.16, -4.16, 4.16, 1.6, 9) - prism(unary_union([affinity.rotate(box(-.4, 24, .4, 30), 15 * i, origin=(0, 0)) for i in range(24)]), 5.4, 9)
    s_ = fazowany(box(0, -10, 206, 10), 0, 8, .5) - prism(unary_union([box(10 * i - .3 + 4, 4 if i % 5 else 0, 10 * i + .3 + 4, 11) for i in range(21)] + [N(str(i), 5, 9, 10 * i + 4, -5, -90) for i in range(0, 21, 5)]), 7.4, 9)
    k = prism(gladko(box(-14, -8, 14, 8), 2).union(Polygon([(13, -6), (24, 0), (13, 6)])).difference(box(-10.2, -4.2, 10.2, 4.2)).difference(box(-.6, -9, .6, -4)), 0, 10)
    return [("podstawa|base", b), ("slupek|post", s_), ("wskaznik|pointer", k)], b + s_.rotate((0, -90, 0)).translate((4, 0, 1.6)) + k.translate((0, 0, 120))


@dom(786, "Klaps 18 x 14 cm z pasami. Ramię kręci się na wydrukowanym nicie. Na tablicy pisz markerem suchościeralnym po taśmie.", "An 18 x 14 cm clapper with stripes. The arm turns on a printed rivet. Cover the board with tape and write with a dry-erase marker.", kam=(-75, 40), tyl=False, zmiany=ZM)
def klaps():
    p = lambda k: unary_union([Polygon([(x, 0), (x + 14, 0), (x + 14 + k, 20), (x + k, 20)]) for x in range(-20, 200, 28)])
    m = fazowany(gladko(box(0, -110, 180, 20), 3), 0, 4, .5) - prism(p(12).intersection(box(4, 3, 176, 17)), 3.2, 9) - prism(unary_union([box(4, y, 176, y + .9) for y in (-34, -66)] + [box(60, -66, 60.9, -34), box(120, -66, 120.9, -34)]), 3.4, 9)
    m += walec(6.4, 3.9, 5, 10, 10) + walec(3.8, 4.9, 11.4, 10, 10, n=48) + walec(3.8, 9.9, 10.6, 10, 10, r2=4.5) + walec(4.5, 10.6, 11.8, 10, 10, r2=3.6) - klocek(9.4, 10.6, 0, 20, 6, 30)
    r = fazowany(gladko(box(0, 0, 180, 20), 3), 0, 4.6, .5) - prism(p(-12).intersection(box(20, 3, 176, 17)), 3.8, 9) - walec(4.2, -1, 9, 10, 10, n=48)
    return [("tablica|board", m), ("ramie|arm", r)], m + r.translate((-10, -10, 0)).rotate((0, 0, 18)).translate((10, 10, 5.2))


@dom(787, "Na mikrofon 8-10 mm (`D`): klips do bluzy i nóżka na stół.", "For an 8 to 10 mm mic (`D`): a clip for clothing and a table foot.", kam=(-60, 30), tyl=False, zmiany=ZM)
def krawat():
    D = 9.0
    o = P(0, 13, D / 2 + 2.4).difference(P(0, 13, D / 2 + .1)).difference(Polygon([(0, 13), (-6, 26), (6, 26)]))
    k = unary_union([o, box(-4, 3, 4, 8.6), box(-4, 0, 34, 4), Polygon([(-4, 3), (-4, -7), (34, -4.6), (34, -7.4), (-7, -9.4), (-7, 4)]), P(32, -4.2, 1.4)])
    a = profil(gladko(k.difference(P(0, 13, D / 2 + .1)), .3), 10, .5)
    b = fazowany(P(0, 0, 24, 96), 0, 5, .8) - klocek(-4.1, 4.1, -5.1, 5.1, 1.4, 9)
    c = profil(gladko(o.union(box(-4, -14, 4, 8.6)).difference(P(0, 13, D / 2 + .1)), .3), 10, .3)
    return [("klips|clip", a), ("podstawka|foot", b), ("obejma|holder", c)], a + (b + c.transform(XZ).translate((0, 5, 15.4))).translate((70, 0, 0))


@dom(788, "Na mikrofon z gąbką do 5 cm średnicy albo ręczny 25-35 mm (`D`). Stoi pod kątem 45 stopni.", "For a handheld mic 25 to 35 mm wide (`D`). It leans at 45 degrees.", kam=(-55, 24), tyl=False, zmiany=ZM)
def mikrofon():
    D = 30.0
    c = P(0, 0, D / 2 + 4, 64).difference(P(0, 0, D / 2, 64)).difference(Polygon([(0, 0), (-40, 26), (-40, -26)]))
    g = unary_union([c, box(D / 2 + 1, -9, D / 2 + 18, 9)])
    a = fazowany(gladko(g, .8), 0, 18, 1.2)
    n = fazowany(P(0, 0, 46, 96), 0, 6, 1) + Manifold.batch_hull([klocek(-11, 11, -13, 13, 5.9, 6), klocek(-9, 9, -11, 11, 66, 67)])
    gn = klocek(0, 40, -9.16, 9.16, -9.16, 9.16).rotate((0, -45, 0)).rotate((0, 0, 180))
    n = fazowany(P(0, 0, 46, 96), 0, 6, 1) + klocek(-14, 14, -13, 13, 5.9, 70) - klocek(-9.16, 9.16, -9.16, 9.16, -.1, 40).rotate((0, 45, 0)).translate((-2, 0, 56))
    A = np.array([[0, 0, 1, 0], [0, 1, 0, 0], [-1, 0, 0, 0]], float)
    s_ = np.sin(np.pi / 4)
    w = a.translate((-(D / 2 + 18), 0, -9)).rotate((0, 0, 180)).rotate((0, -45, 0)).translate((-2, 0, 56))
    return [("obejma|clip", a), ("noga|stand", n)], n + w


@dom(789, "Telefonik 9 x 16 mm na dłoń ludzika (3,2 mm) i kijek do selfie. Sześć sztuk. Małe części, nie dla dzieci do 3 lat.", "A 9 x 16 mm phone for a minifigure hand (3.2 mm) and a selfie stick. You get six. Small parts, not for children under 3.", kam=(-65, 40), tyl=False, zmiany={**TYL, "layer_height": "0.12"})
def selfie():
    t = fazowany(R(9, 16, 1.6), 0, 2.2, .3) - prism(R(7.4, 13.6, .6), 1.8, 9) + prism(P(2.4, 5.6, .7, 12), 0, .1)
    k = prism(box(-1.55, 0, 1.55, 30).union(affinity.translate(R(9, 16, 1.6), 0, 34)), 0, 3.1) - prism(affinity.translate(R(7.4, 13.6, .6), 0, 34), 2.6, 9)
    u = t + prism(box(-1.55, -18, 1.55, -7), 0, 2.2)
    return wiele("telefon|phone", u, 6) + wiele("kijek|selfie_stick", k, 3), rowno([u] * 6 + [k] * 3, 16, 9)


@dom(790, "Na port USB-C z oczkiem na sznurek. Cztery sztuki, najlepiej z TPU.", "For a USB-C port, with an eye for a cord. You get four, best in TPU.", kam=(-65, 42), tyl=False, zmiany={**TYL, "layer_height": "0.12"})
def port():
    m = prism(R(14, 7, 3).union(P(11, 0, 4)).union(box(5, -2.4, 11, 2.4)).difference(P(11.4, 0, 1.9)), 0, 2) + prism(R(8.2, 2.35, 1.1), 1.9, 7.4) - klocek(-5, 5, -.3, .3, 3.4, 9)
    return wiele("zaslepka|plug", m, 4), rowno([m] * 4, 28, 4)


@dom(791, "Na tablet do 13 cali. Dwie trójkątne nogi na wcisk: jednym końcem dają 25 stopni, a odwrócone 60.", "For tablets up to 13 inches. Two press-fit triangular legs give 25 degrees one way and 60 the other way round.", kam=(-55, 26), zmiany=ZM)
def rysowanie():
    X = 70.0
    k = siatka(R(170, 100, 8), 26, 7, 1.1, 4).difference(unary_union([box(s * X - 9, -80, s * X + 9, 0) for s in (-1, 1)]))
    p = fazowany(R(200, 150, 8), 0, 4, .6) - prism(k, -1, 9) + klocek(-90, 90, -75, -71, 3.9, 16)
    U_ = (6, 25)                                                          # wypustki od rogu, wspolne dla obu katow
    p -= suma(klocek(s * X - 2.6, s * X + 2.6, -69 + u, -57 + u + .3, -1, 9) for s in (-1, 1) for u in U_)
    L, a, b = 108.0, np.radians(25), np.radians(60)
    h = L * np.sin(a) * np.sin(b) / np.sin(a + b)
    t = gladko(Polygon([(0, 0), (L, 0), (h / np.tan(a), h)]).difference(gladko(Polygon([(34, 5), (L - 16, 5), (h / np.tan(a) - 2, h - 11)]), 2)), .3)
    w = box(U_[0], -.1, U_[0] + 12, 3.8).union(box(U_[1], -.1, U_[1] + 12, 3.8))
    t = t.union(affinity.rotate(w, 25, origin=(0, 0))).union(affinity.translate(affinity.scale(affinity.rotate(w, 60, origin=(0, 0)), -1, 1, origin=(0, 0)), L, 0))
    n = prism(t, 0, 5)
    wid = p.translate((0, 69, 0)).rotate((25, 0, 0)) + suma(n.transform(WY).translate((s * X - 2.5, 0, 0)) for s in (-1, 1))
    return [("plyta|board", p)] + wiele("noga|leg", n, 2), wid


@dom(792, "Na rysik 8,9 mm (`D`), długość 8 cm, trójkątna. Dwie sztuki, TPU jest przyjemniejsze.", "For an 8.9 mm stylus (`D`), 8 cm long and triangular. You get two; TPU feels nicer.", kam=(-60, 22), tyl=False)
def rysik_nak():
    D = 8.9
    g = Polygon([(9.4 * np.cos(q), 9.4 * np.sin(q)) for q in np.radians((90, 210, 330))]).buffer(3)
    m = fazowany(g, 0, 80, 1.4) - walec(D / 2 + .12, -1, 90, n=48) - prism(box(-.5, 0, .5, 30), -1, 90)
    return wiele("nakladka|grip", m, 2), m + m.translate((30, 0, 0))


@dom(793, "Na rysik do 10 mm: stoi pochylony, a obok jest miejsce na trzy końcówki.", "For a stylus up to 10 mm thick: it leans back, with seats for three spare tips.", kam=(-58, 28), tyl=False, zmiany=LEKKI)
def rysik_stoj():
    m = Manifold.batch_hull([fazowany(R(74, 52, 12), 0, 6, 1), prism(R(56, 36, 10), 33, 34)])
    m -= walec(5.3, 5, 80, n=32).rotate((0, 18, 0)).translate((-14, 0, 0)) + suma(walec(3.0, 26, 60, 18, y, n=24) for y in (-10, 0, 10))
    return [("stojak|stand", m)]


@dom(794, "Na telefon do 80 x 12 mm (`A`, `G`) z głośnikiem na dole. Tuba bez prądu, głośniej o tyle, ile daje rożek.", "For phones up to 80 x 12 mm (`A`, `G`) with the speaker at the bottom. No power, just a horn.", kam=(-58, 22), tyl=False, zmiany=LEKKI)
def wzmacniacz():
    A, G = 80.0, 12.4
    m = Manifold.batch_hull([fazowany(R(120, 70, 14), 0, 60, 2), klocek(-50, 50, -34, 34, 0, 1)])
    m -= klocek(-A / 2, A / 2, 8, 8 + G, 22, 99)
    m -= Manifold.batch_hull([klocek(-34, 34, 10, 18, 15, 22.1), klocek(-34, 34, 8.1, 8.2, 12, 24)]) + Manifold.batch_hull([przod(gladko(box(-26, 13, 26, 20), 1), 6, 12), przod(gladko(Polygon([(-50, 8), (50, 8), (50, 28), (26, 50), (-26, 50), (-50, 28)]), 4), -36, -34.9)])
    return [("tuba|horn", m)]


@dom(795, "Na monitor do 30 mm (`T`), siodło 5 cm na pałąk. Monitor z cienką ramką może się przechylić, sprawdź.", "For monitors up to 30 mm thick (`T`), with a 5 cm saddle for the headband. Check that a light monitor doesn't tip.", kam=(-52, 24), zmiany=ZM)
def sluchawki_mon():
    T = 30.0
    g = unary_union([box(-4, -30, 0, 4), box(-4, 0, T + 4, 4), box(T, -70, T + 4, 4), P(-.1, -26, 1.2), krzywa2([(T + 2, -20), (T + 24, -26), (T + 44, -24), (T + 52, -14)], 50).buffer(3), Polygon([(T + 2, -22), (T + 2, -62), (T + 40, -26)])])
    m = profil(gladko(g, .8), 40, 1.4)
    return [("hak|hook", m)], stoi(m)


@dom(796, "Pierścień rozkłada się na zawiasie z drukowanego kołka. Na taśmę piankową 3M, dwie sztuki.", "The ring folds on a printed pin. Fix it with foam tape. You get two.", kam=(-65, 34), tyl=False, zmiany=MOC)
def ring_tel():
    a = fazowany(P(0, 0, 19, 96), 0, 2.4, .4) + suma(bok(P(-13, 5.4, 3.2).union(box(-16.2, 2, -9.8, 5.4)), x, x + 4) for x in (-8.4, 4.4))
    a -= walec(1.7, -20, 20, n=8).rotate((0, 90, 0)).translate((0, -13, 5.4))
    r = P(0, 0, 14.5, 96).difference(P(0, 0, 10.4, 96)).union(box(-4, -17.4, 4, -12)).difference(P(0, 0, 10.4))
    r = fazowany(gladko(r, .5), 0, 4, .7) - walec(1.7, -20, 20, n=8).rotate((0, 90, 0)).translate((0, -15, 2))
    k = drazek(16.6, 1.56)
    w = a + r.translate((0, 15, -2)).rotate((60, 0, 0)).translate((0, -13, 5.4)) + k.translate((0, -13, 3.96))
    return wiele("podstawa|base", a, 2) + wiele("pierscien|ring", r, 2) + wiele("kolek|pin", k, 2), w


@dom(797, "Płytka 0,8 mm wchodzi pod etui, oczko wystaje przez otwór ładowania. PETG, bo PLA pęka przy zginaniu.", "A 0.8 mm plate goes under the case and the tab sticks out of the charging hole. PETG, since PLA snaps when bent.", kam=(-75, 44), tyl=False, zmiany={**TYL, "bottom_shell_layers": "6"})
def smycz():
    g = gladko(R(52, 34, 5).union(box(-5.5, -36, 5.5, -10)).union(P(0, -36, 7)), 2).difference(P(0, -36, 3.2))
    return wiele("plytka|plate", prism(g, 0, .8), 3), rowno([prism(g, 0, .8)] * 3, 62, 3)


@dom(798, "Łóżko 18 x 10 cm z zagłówkiem i poduszką, na telefon do 8 cm szerokości (`A`). Kabel wchodzi od strony nóg.", "An 18 x 10 cm bed with a headboard and a pillow for phones up to 8 cm wide (`A`). The cable enters at the foot.", kam=(-60, 28), tyl=False, zmiany=LEKKI)
def lozko():
    A = 82.0
    m = fazowany(R(184, A + 8, 6), 0, 22, 1) - prism(R(174, A, 4), 12, 60) - klocek(60, 120, -9, 9, 12, 60)
    z = bok(gladko(box(-A / 2 - 4, 0, A / 2 + 4, 52).union(P(0, 44, 26)), 6), -92, -87)
    m += z - bok(affinity.translate(symbol("♦", 18), 0, 48), -99, -80)
    m += Manifold.batch_hull([prism(affinity.translate(R(22, 60, 5), -74, 0), 11.9, 12), prism(affinity.translate(R(16, 54, 5), -74, 0), 15, 16)])
    return [("lozko|bed", m)]


@dom(799, "Domek 10 x 6 cm z kominem: telefon wchodzi przez dach (do 82 x 14 mm). Drzwi pokazują, czy jest w środku.", "A 10 x 6 cm house with a chimney: the phone goes in through the roof (up to 82 x 14 mm). The door shows whether it is home.", kam=(-60, 20), zmiany=LEKKI)
def domek_tel():
    m = klocek(-50, 50, -28, 28, 0, 70) + bok(Polygon([(-28, 69.9), (28, 69.9), (0, 98)]), -50, 50) + klocek(26, 40, 8, 20, 70, 104)
    m -= klocek(-42, 42, -7.4, 7.4, 3, 200)
    m -= przod(gladko(box(-11, 3, 11, 40), .1).union(P(0, 40, 11)).union(Polygon([(-7.8, 47.7), (7.8, 47.7), (0, 55.6)])), -40, 0) + suma(przod(gladko(Polygon([(x - 8, 26), (x + 8, 26), (x + 8, 40), (x, 48), (x - 8, 40)]), 1), -40, -26.8) for x in (-33, 33))
    m -= klocek(-6, 6, 0, 60, 3, 14)
    return [("domek|house", m)]


@dom(800, "Na zdjęcia 54 x 86 mm (`A`). Dwie listwy po pięć zdjęć ze szczeliną 0,8 mm.", "For 54 x 86 mm photos (`A`). Two rails for five photos each with a 0.8 mm slot.", kam=(-58, 26), tyl=False, zmiany=LEKKI)
def instax():
    A = 54.0
    L = 4 * 47.0 + A
    g = gladko(Polygon([(-15, 0), (15, 0), (11, 12), (-11, 12)]), 1).difference(affinity.rotate(box(-.45, 4, .45, 30), 12, origin=(0, 4)))
    m = bok(g, -L / 2, L / 2)
    m = bok(g, -120, 120)
    return wiele("listwa|rail", m, 2), m + m.translate((0, 60, 0))
