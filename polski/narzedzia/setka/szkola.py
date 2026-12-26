"""Szkola i granie: 676-725."""
from .domowe import *  # noqa: F403
from .salon import _kot

ZM = {**TYL, "wall_loops": "4"}
MOC = {**TYL, "wall_loops": "6", "sparse_infill_density": "25%"}
LEKKI = {**TYL, "wall_loops": "3", "sparse_infill_density": "8%"}
CIENKI = {**TYL, "wall_loops": "4", "top_shell_layers": "5", "bottom_shell_layers": "5"}
N = lambda t, h, w, x=0.0, y=0.0, k=0.0: przes(zmiesc(t, h, w), x, y, k)
PIKS = lambda W, a: unary_union([box(a * c - .02, -a * r - a - .02, a * c + a + .02, -a * r + .02) for r, w in enumerate(W) for c, z in enumerate(w) if z == "#"])


@dom(676, "Tuba 20 cm: dolna połówka to kubek, górna to wieko i podstawka. Mieści około dziesięciu długopisów.", "A 20 cm tube: the lower half is a cup, the upper half a lid that doubles as a base. Holds about ten pens.", kam=(-60, 16), tyl=False)
def piornik():
    r = 26.0
    a = obrot([(0, 0), (r, 0), (r, 108), (r - 2.0, 110), (r - 2.0, 124), (r - 3.6, 124), (r - 3.6, 108), (r - 2, 104), (r - 2, 2), (0, 2)], 96)
    b = obrot([(0, 0), (r, 0), (r, 92), (r - 1.75, 92), (r - 1.75, 74), (r - 2.2, 72), (r - 2.2, 2), (0, 2)], 96)
    b -= prism(affinity.scale(_kot(100), .24, .24, origin=(0, 0)), -1, .8).translate((0, -14, 0))
    return [("kubek|cup", a), ("wieko|lid", b)], a + b.translate((66, 0, 0))


@dom(677, "Na ołówek 7-8 mm (`D`). Pierścień dokręcasz, a szczęki ściskają ogryzek. Trzyma nawet dwucentymetrowy.", "For a 7 to 8 mm pencil (`D`). Tighten the ring and the jaws grip the stub, even a 2 cm one.", kam=(-55, 24), tyl=False, zmiany=ZM)
def olowek():
    D = 8.0
    f = P(.6, 0, 7.6, 48)
    a = walec(9.6, 0, 70, n=8) + skret(f, 18, 360 * 18 / 3.2, .86, .3).translate((0, 0, 69.87)) + walec(6.4, 69.9, 87.9, r2=5.8, n=48)
    a -= walec(D / 2 + .15, 40, 99, n=32) + suma(klocek(-.7, .7, -20, 20, 71.03, 99).rotate((0, 0, 60 * k + 4)) for k in range(3))
    b = fazowany(fala(12, .5, 16), 0, 20, 1.2) - skret(f.buffer(.32), 21, 360 * 21 / 3.2, .85, .25).translate((0, 0, -.5))
    return [("raczka|handle", a), ("pierscien|ring", b)], a + b.translate((0, 0, 70.4))


@dom(678, "Na długopis i ołówek 7-8 mm (`D`). Trzy lekko wklęsłe boki prowadzą palce. Trzy sztuki, najlepiej z TPU.", "For 7 to 8 mm pens and pencils (`D`). Three slightly hollow sides guide the fingers. You get three, best in TPU.", kam=(-60, 30), tyl=False)
def nauka_pisania():
    D = 8.0
    g = Polygon([(13 * np.cos(q), 13 * np.sin(q)) for q in np.radians((90, 210, 330))]).buffer(2.4)
    g = gladko(g.difference(unary_union([P(41 * np.cos(q), 41 * np.sin(q), 34, 128) for q in np.radians((30, 150, 270))])), 1)
    m = fazowany(g, 0, 36, 1.6) - walec(D / 2 + .1, -1, 60, n=32) - prism(box(-.5, 0, .5, 30), -1, 60)
    return wiele("nakladka|grip", m, 3), rowno([m] * 3, 34, 3)


@dom(679, "Na metalową temperówkę 25 x 15 x 11 mm (`A`, `B`, `C`), którą wciskasz w gniazdo w wieku.", "For a 25 x 15 x 11 mm metal sharpener (`A`, `B`, `C`) that presses into the seat in the lid.", kam=(-60, 30), tyl=False)
def strugaczka():
    A, B, C = 25.0, 15.0, 11.0
    m, v = pudlo(R(52, 38, 8), 34, 1.6, 1.4), fazowany(R(52, 38, 8), 0, 2.4, .5)
    v += prism(R(48.4, 34.4, 6.4).difference(R(45.6, 31.6, 5)), 2.3, 8) + prism(R(A + 4, B + 4, 2), 2.3, C + 1)
    v -= klocek(-A / 2 - .15, A / 2 + .15, -B / 2 - .15, B / 2 + .15, 2.4, 40) + walec(4.4, -20, 20, n=8).rotate((0, 90, 0)).translate((0, 0, 8.6)) ^ klocek(0, 60, -9, 9, 2.4, 40)
    m -= przod(P(0, 0, 4.8), -9, 9).rotate((0, 0, 90)).translate((26, 0, 34 - 6.6)) + klocek(20, 30, -4.8, 4.8, 27.4, 40)
    return [("pojemnik|box", m), ("wieko|lid", v)], m + v.rotate((180, 0, 0)).translate((0, 0, 36.4))


@dom(680, "Podziałka co milimetr, grubość 2,4 mm. Porównaj z prawdziwą linijką: wydruk potrafi się skurczyć o pół milimetra.", "Millimetre marks, 2.4 mm thick. Compare it with a real ruler: prints can shrink by half a millimetre.", kam=(-80, 50), tyl=False)
def linijka():
    g = gladko(box(-6, 0, 206, 26).union(affinity.translate(affinity.scale(_kot(100), .36, .36, origin=(0, 0)), 178, 22)), .5)
    m = prism(g, 0, 2.4) - bok(Polygon([(-1, 1.0), (-1, 9), (7, 9), (7, 2.41)]), -9, 210)
    kr = unary_union([box(i - .22, 0, i + .22, 7 if i % 10 == 0 else 5.4 if i % 5 == 0 else 3.6) for i in range(201)])
    cy = unary_union([N(str(i), 5, 9, 10 * i, 11) for i in range(21)])
    return [("linijka|ruler", m - (prism(kr, -1, 9) ^ (prism(g, .5, 9) - bok(Polygon([(-1, .5), (7, 1.9), (30, 1.9), (30, -1), (-1, -1)]), -9, 210))) - prism(cy, 1.8, 9))]


@dom(681, "Ekierka 15 x 10 cm z kątomierzem od 0 do 90 stopni i podziałką co milimetr.", "A 15 x 10 cm set square with a 0 to 90 degree protractor and millimetre marks.", kam=(-80, 52), tyl=False)
def ekierka():
    g = gladko(Polygon([(0, 0), (160, 0), (0, 110)]), .6)
    w = P(16, 16, 46, 128).intersection(box(16, 16, 99, 99)).difference(P(16, 16, 18, 64))
    m = prism(g.difference(gladko(w, 2)), 0, 2.2)
    kr = unary_union([box(i - .22, -1, i + .22, 6 if i % 10 == 0 else 4.6 if i % 5 == 0 else 3) for i in range(0, 141)] + [box(-1, i - .22, 6 if i % 10 == 0 else 4.6 if i % 5 == 0 else 3, i + .22) for i in range(10, 95)])
    kt = unary_union([affinity.rotate(box(16 + 46.8, 16 - .25, 16 + (52 if i % 10 == 0 else 50), 16 + .25), i, origin=(16, 16)) for i in range(0, 91, 5)])
    cy = unary_union([N(str(i), 3.6, 7, 10 * i, 9) for i in range(2, 13)] + [N(str(i), 3.4, 7, 16 + 56 * np.cos(np.radians(i)), 16 + 56 * np.sin(np.radians(i))) for i in range(20, 71, 10)])
    return [("ekierka|set_square", m - prism(unary_union([kr, kt, cy]), 1.6, 9))]


@dom(682, "Szesnaście kół od 3 do 30 mm i pięć elips. Otwory są o 0,8 mm większe na grubość ołówka.", "Sixteen circles from 3 to 30 mm and five ellipses. Holes are 0.8 mm larger to allow for the pencil.", kam=(-82, 54), tyl=False)
def kola():
    D = [30, 28, 26, 24, 22, 20, 18, 16, 14, 12, 10, 8, 6, 5, 4, 3]
    dz, op, x, y, h = [], [], -112.0, 46.0, 0
    for d in D + [(32, 16), (26, 13), (20, 10), (14, 7), (10, 5)]:
        a, b = d if isinstance(d, tuple) else (d, d)
        if x + a + 4 > 114:
            x, y, h = -112.0, y - h - 11, 0
        dz.append(affinity.translate(affinity.scale(P(0, 0, 1, 48), a / 2 + .4, b / 2 + .4), x + a / 2 + 2, y - b / 2))
        op.append(N(str(a), 3.8, max(a, 6), x + a / 2 + 2, y - b - 4))
        x += max(a, 5) + 5
        h = max(h, b)
    g = box(-116, y - h - 9, 116, 51)
    return [("szablon|stencil", prism(gladko(g, 4).difference(unary_union(dz)), 0, 1.8) - prism(unary_union(op), 1.2, 9))]


@dom(683, "Bramki AND, OR i NOT, blok, romb decyzji, start i strzałka. Na schematy z informatyki.", "AND, OR and NOT gates, a block, a decision diamond, start and an arrow. For computer science diagrams.", kam=(-82, 54), tyl=False)
def schematy():
    f = [box(0, 0, 14, 18).union(P(14, 9, 9)), Polygon([(0, 0), (9, 0), (18, 3), (25, 9), (18, 15), (9, 18), (0, 18), (4, 9)]), Polygon([(0, 0), (18, 9), (0, 18)]).union(P(20.6, 9, 2.4)), box(0, 0, 28, 16), Polygon([(0, 9), (15, 0), (30, 9), (15, 18)]), box(8, 0, 22, 15).union(P(8, 7.5, 7.5)).union(P(22, 7.5, 7.5)), Polygon([(0, 6), (16, 6), (16, 2), (26, 9), (16, 16), (16, 12), (0, 12)]), Polygon([(5, 0), (32, 0), (27, 16), (0, 16)])]
    dz = [affinity.translate(gladko(q, .4), -72 + 38 * (i % 4), 8 - 30 * (i // 4)) for i, q in enumerate(f)]
    op = [N(t, 4.4, 22, -58 + 38 * i, 31) for i, t in enumerate(("AND", "OR", "NOT"))]
    return [("szablon|stencil", prism(R(168, 76, 5).difference(unary_union(dz)), 0, 1.8) - prism(unary_union(op), 1.2, 9))]


@dom(684, "Trzy krzywe o rosnącej krzywiźnie, dłuższa ma 20 cm.", "Three curves with growing curvature; the longest is 20 cm.", kam=(-80, 52), tyl=False)
def krzywik():
    out = []
    for i, (a, b) in enumerate(((100, .0125), (80, .018), (60, .026))):
        p = [(a * np.exp(-b * t * 1.2) * np.cos(t * .035) - a * .3, a * np.exp(-b * t * 1.2) * np.sin(t * .035)) for t in np.linspace(0, 105, 90)]
        g = gladko(Polygon(p + [(-a * .3 - 6, 4), (-a * .3 + 6, -6)]).buffer(0).buffer(5), 1)
        out.append((f"krzywik_{i + 1}|curve_{i + 1}", prism(g.difference(gladko(g.buffer(-11), 3)), 0, 2.2)))
    return out, suma(m.translate((0, -88 * i, 0)) for i, (_, m) in enumerate(out))


@dom(685, "15 cm, grubość 1 mm. Wystający kot trzyma się górnej krawędzi strony.", "15 cm long and 1 mm thick. The cat sticks out above the page.", kam=(-80, 50), tyl=False, zmiany=CIENKI)
def zakladka():
    g = gladko(box(-8, 0, 152, 24).union(affinity.translate(affinity.rotate(affinity.scale(_kot(100), .3, .3, origin=(0, 0)), -90, origin=(0, 0)), 150, 12)), .5)
    kr = unary_union([box(i - .22, -1, i + .22, 6 if i % 10 == 0 else 4.4 if i % 5 == 0 else 2.8) for i in range(141)] + [N(str(i), 4.4, 8, 10 * i, 10) for i in range(15)])
    return [("zakladka|bookmark", prism(g, 0, 1.0) - prism(kr, .6, 9))]


@dom(686, "Trzy przegrody na fiszki do 75 x 105 mm (`A`), z napisami.", "Three slots for flashcards up to 75 x 105 mm (`A`), with labels.", kam=(-60, 32), tyl=False)
def fiszki(en=False):
    A = 107.0
    T = ("GOT IT", "ALMOST", "NOT YET") if en else ("UMIEM", "PRAWIE", "NIE UMIEM")
    m = pudlo(R(A + 4, 120, 5), 44, 1.6, 1.4)
    for i in (1, 2):
        m += klocek(-A / 2 - 1, A / 2 + 1, -60 + 40 * i - .7, -60 + 40 * i + .7, 1, 44)
    for i, t in enumerate(T):
        y = -60 + 40 * i - (.8 if i else 0)
        m += przod(gladko(box(-A / 2, 10, A / 2, 62), 5), y, y + 2.2)
        m -= przod(N(t, 9, A - 16, 0, 53), y - 5, y + .8)
    return [("pudelko|box", m)]


@dom(687, "Trzy kółka 35 mm z zatrzaskiem i sześć numerków. Fiszki przedziurkuj dziurkaczem.", "Three 35 mm snap rings and six number tabs. Punch a hole in your cards.", kam=(-72, 44), tyl=False, zmiany=ZM)
def ring():
    g = P(0, 0, 17.5).difference(P(0, 0, 14.4)).difference(box(-1.1, 8, 1.1, 30))
    z1 = Polygon([(-1.2, 14.4), (3.4, 14.2), (3.4, 15.7), (1.0, 15.7), (-1.2, 16.6)])
    k = g
    m = profil(k, 4, .7)
    n = [(f"numerek_{i + 1}|tab_{i + 1}", profil(R(26, 34, 5).difference(P(0, 11, 3)), 1.6, .2) - prism(N(str(i + 1), 14, 18, 0, -5), 1.0, 9)) for i in range(6)]
    return wiele("ring|ring", m, 3) + n, rowno([m] * 3 + [q for _, q in n], 44, 3, 44)


@dom(688, "Tablica 5 dni na 8 lekcji i 36 kafelków z przedmiotami, które wciskasz w pola.", "A board of 5 days by 8 lessons and 36 subject tiles that press into the fields.", kam=(-80, 50), tyl=False)
def plan(en=False):
    D = ("MON", "TUE", "WED", "THU", "FRI") if en else ("PON", "WT", "ŚR", "CZW", "PT")
    K = [("MATHS", 5), ("ENG", 5), ("SPAN", 3), ("PE", 4), ("HIST", 3), ("BIO", 2), ("CHEM", 2), ("PHYS", 2), ("GEO", 2), ("IT", 3), ("ART", 2), ("TUTOR", 1), ("FREE", 2)] if en else [("MAT", 5), ("POL", 5), ("ANG", 3), ("WF", 4), ("HIS", 3), ("BIO", 2), ("CHEM", 2), ("FIZ", 2), ("GEO", 2), ("INF", 3), ("RELAX", 2), ("GW", 1), ("NIEM", 2)]
    m = fazowany(R(166, 160, 6), 0, 4.4, .6)
    pola = [(-55 + 30 * c, 56 - 17.2 * r) for r in range(8) for c in range(5)]
    m -= prism(unary_union([affinity.translate(R(27.4, 14.4, 2), x, y) for x, y in pola]), 2.0, 9)
    m -= prism(unary_union([N(d, 6.4, 24, -55 + 30 * i, 71.6) for i, d in enumerate(D)] + [N(str(i + 1), 7, 7, -76, 56 - 17.2 * i) for i in range(8)]), 3.7, 9)
    out, i = [], 0
    for t, n in K:
        q = fazowany(R(27.1, 14.1, 2), 0, 3.6, .4) - prism(N(t, 6.6, 23), 3.0, 9)
        for _ in range(n):
            i += 1
            out.append((f"kafelek_{i:02d}|tile_{i:02d}", q))
    return [("tablica|board", m)] + out, m + suma(q.translate((*pola[(7 * i) % 40], 2)) for i, (_, q) in enumerate(out))


@dom(689, "Do dziesięciu kartek. Szczęki 6 cm dociskają kartki bez dziurek. Sześć sztuk.", "Holds up to ten sheets. The 6 cm jaws grip without punching holes. You get six.", kam=(-68, 42), tyl=False, zmiany=ZM)
def kartkowki():
    m = profil(gladko(R(62, 11, 5), .5).difference(box(-24, -.3, 40, .3)).difference(P(-24, 0, 2.2)).difference(Polygon([(26, 0), (40, 5), (40, -5)])), 9, .8)
    return wiele("klips|clip", m, 6), rowno([m] * 6, 70, 3, 18)


@dom(690, "Pochylenie 12 stopni, 24 cm szerokości. Dwa boki i dwie listwy na wcisk, próg trzyma zeszyt A4.", "A 12 degree slope, 24 cm wide. Two sides and two press-fit bars; the lip holds an A4 notebook.", kam=(-56, 26))
def zeszyt():
    t = np.tan(np.radians(12))
    b = Polygon([(0, 0), (200, 0), (200, 18 + 200 * t), (8, 18 + 8 * t), (8, 26), (0, 26)])
    b = gladko(b.difference(gladko(Polygon([(34, 8), (188, 8), (188, 10 + 186 * t), (34, 14 + 34 * t - 3)]).buffer(-1), 6)), 1.2)
    sl = [(14, 3), (170, 3)]
    b = b.difference(unary_union([box(x, z, x + 14.2, z + 4.2) if x < 99 else box(192.0, 14, 196.2, 34) for x, z in sl])).union(box(0, 0, 200, 3))
    b = b.union(box(12, 0, 30, 10)).difference(box(14, 3, 28.2, 7.2)).union(box(188, 0, 200, 40)).difference(box(191.9, 14, 196.1, 34.2))
    b = prism(b, 0, 5)
    a1 = prism(box(-105, -9, 105, 9).union(box(-110, -7, 110, 7)), 0, 4)
    a2 = prism(gladko(box(-105, -14, 105, 14), 1).union(box(-110, -10, 110, 10)), 0, 4)
    A = np.array([[0, 0, 1, 0], [1, 0, 0, 0], [0, 1, 0, 0]], float)
    wid = suma(b.transform(A).translate((s, 0, 0)) for s in (-110, 105)) + a1.translate((0, 21, 3.1)) + a2.rotate((90, 0, 0)).translate((0, 196, 24.1))
    return wiele("bok|side", b, 2) + [("listwa_przod|front_bar", a1), ("listwa_tyl|back_bar", a2)], wid


@dom(691, "Na książkę do 4 cm grubości, oparcie pochylone o 28 stopni. Strony przytrzymasz gumką recepturką.", "For books up to 4 cm thick, leaning back 28 degrees. A rubber band holds the pages open.", kam=(-60, 24), zmiany=LEKKI)
def lektura():
    m = pochyly(28, 120, 46, 18, 110)
    return [("stojak|stand", m)], stoi(m, -55)


@dom(692, "W oknie widzisz wyniki od 1 do 10 dla wybranej liczby. Obracasz tarczę i zgadujesz, zanim odsłonisz.", "The windows show the results from 1 to 10 for the chosen number. Turn the dial and guess before you look.", kam=(-78, 50), tyl=False)
def mnozenie():
    a = fazowany(P(0, 0, 88, 160), 0, 2.6, .4) - walec(3.2, -1, 9)
    R0 = [80 - 6.6 * i for i in range(10)]
    t = []
    for k in range(9):
        q = 2 * np.pi * k / 9
        for i, r in enumerate(R0):
            t.append(przes(zmiesc(str((k + 2) * (i + 1)), 4.4, 9.4), r * np.sin(q), r * np.cos(q), -np.degrees(q)))
    a -= prism(unary_union(t), 2.0, 9)
    g = P(0, 0, 84.5, 160).intersection(Polygon([(0, -20), (-27, 30), (-27, 110), (27, 110), (27, 30)])).union(P(0, 0, 18))
    b = prism(gladko(g, 2), 0, 2.0) - walec(3.2, -1, 9) - prism(unary_union([box(-5.4, r - 2.8, 5.4, r + 2.8) for r in R0[1:]] + [box(-5.4, R0[0] - 2.8, 5.4, 99)]), -1, 9)
    b -= prism(unary_union([N(f"x{i + 1}", 4, 9, -12, r) for i, r in enumerate(R0)]), 1.4, 9)
    n = walec(6, 0, 1.6) + walec(3.0, 1.5, 7.4, n=48) + walec(3.0, 5.4, 6.2, r2=3.7) + walec(3.7, 6.2, 7.4, r2=2.8) - klocek(-.6, .6, -9, 9, 3, 20)
    return [("tarcza|dial", a), ("okno|window", b), ("nit|rivet", n)], a.translate((0, 0, 1.7)) + b.translate((0, 0, 4.5)) + n


@dom(693, "Koła 7 cm podzielone na 1, 2, 3, 4, 6 i 8 części, każda podpisana.", "7 cm circles split into 1, 2, 3, 4, 6 and 8 parts, all labelled.", kam=(-78, 50), tyl=False)
def ulamki():
    out, wid = [], Manifold()
    for j, n in enumerate((1, 2, 3, 4, 6, 8)):
        for i in range(n):
            q = np.linspace(0, 2 * np.pi / n, 60 // n + 4)
            g = P(0, 0, 35, 96) if n == 1 else Polygon([(0, 0)] + [(35 * np.cos(x), 35 * np.sin(x)) for x in q]).buffer(-.3)
            s_ = np.pi / n
            r = 0 if n == 1 else 21 if n > 2 else 15
            t = N("1" if n == 1 else f"1/{n}", 12 if n < 3 else 8 if n < 6 else 6, 24 if n < 3 else 15, r * np.cos(s_), r * np.sin(s_), 0 if n < 3 else np.degrees(s_) - 90)
            m = fazowany(g, 0, 4, .5) - prism(t, 3.3, 9)
            out.append((f"ulamek_{n}_{i + 1}|part_{n}_{i + 1}", m))
            wid += m.rotate((0, 0, 360 / n * i)).translate((78 * (j % 3), -78 * (j // 3), 0))
    return out, wid


@dom(694, "Osiem brył o boku około 3 cm: sześcian, prostopadłościan, graniastosłup, dwa ostrosłupy, walec, stożek i półkula.", "Eight solids about 3 cm in size: cube, cuboid, prism, two pyramids, cylinder, cone and hemisphere.", kam=(-60, 30), tyl=False, zmiany=LEKKI)
def bryly_szk():
    tr = Polygon([(18.5 * np.cos(q), 18.5 * np.sin(q)) for q in np.radians((90, 210, 330))])
    st = lambda g, h: Manifold.batch_hull([prism(g, 0, .1), walec(.5, h - .1, h, n=8)])
    L = [("szescian|cube", klocek(-15, 15, -15, 15, 0, 30)), ("prostopadloscian|cuboid", klocek(-15, 15, -10, 10, 0, 44)), ("graniastoslup|prism", prism(tr, 0, 40)), ("ostroslup_4|pyramid_4", st(box(-16, -16, 16, 16), 36)), ("ostroslup_3|pyramid_3", st(tr, 36)), ("walec|cylinder", walec(15, 0, 36, n=96)), ("stozek|cone", walec(16, 0, 38, r2=.5, n=96)), ("polkula|hemisphere", Manifold.sphere(18, 96).trim_by_plane((0, 0, 1), 0))]
    return L, rowno([m for _, m in L], 46, 4)


@dom(695, "Sześcian, ostrosłup i graniastosłup z cienkimi zawiasami 0,4 mm. Składasz i zamykasz taśmą. PETG zniesie więcej zgięć.", "A cube, a pyramid and a prism with thin 0.4 mm hinges. Fold them and close with tape. PETG survives more bends.", kam=(-80, 54), tyl=False)
def siatki():
    def f(pola, h=2.4):
        s_ = unary_union([q.buffer(.05) for q in pola])
        m = prism(s_, 0, .42)
        for q in pola:
            m += Manifold.batch_hull([prism(q.buffer(-.45), .4, .5), prism(q.buffer(-h - .1), h, h + .1)])
        return m
    a = 34.0
    K = [box(a * x, a * y, a * x + a, a * y + a) for x, y in ((0, 0), (1, 0), (2, 0), (3, 0), (1, 1), (1, -1))]
    kw = box(0, 0, a, a)
    tr = Polygon([(0, 0), (a, 0), (a / 2, a * .95)])
    O = [kw] + [affinity.rotate(affinity.translate(tr, 0, a), 90 * i, origin=(a / 2, a / 2)) for i in range(4)]
    h3 = a * np.sqrt(3) / 2
    G = [box(a * i, 0, a * i + a, 50) for i in range(3)] + [Polygon([(a, 50), (2 * a, 50), (1.5 * a, 50 + h3)]), Polygon([(a, 0), (2 * a, 0), (1.5 * a, -h3)])]
    out = [("szescian|cube", f(K)), ("ostroslup|pyramid", f(O)), ("graniastoslup|prism", f(G))]
    return out, out[0][1] + out[1][1].translate((180, 0, 0)) + out[2][1].translate((20, -130, 0))


@dom(696, "Trójkąt 3-4-5 z ramkami na kwadraty i 25 klocków 11 mm. Dziewięć i szesnaście klocków zapełnia duży kwadrat co do jednego.", "A 3-4-5 triangle with square frames and 25 blocks of 11 mm. Nine plus sixteen blocks fill the big square exactly.", kam=(-78, 50), tyl=False)
def pitagoras():
    a = 11.6
    A, B, C = 3 * a, 4 * a, 5 * a
    T = Polygon([(0, 0), (B, 0), (0, A)])
    ph = np.degrees(np.arctan2(-A, B))
    sq = [box(-A, 0, 0, A), box(0, -B, B, 0), affinity.translate(affinity.rotate(box(0, 0, C, C), ph, origin=(0, 0)), 0, A)]
    zew = unary_union([T.buffer(3)] + [q.buffer(3, join_style=2) for q in sq])
    m = prism(zew, 0, 1.6) + prism(zew.difference(unary_union([q.buffer(.25 - .0, join_style=2).difference(T.buffer(1.0)) for q in sq])), 1.5, 6)
    m -= prism(N("a²+b²=c²", 5, 24, 14, 6.5), 5.2, 9)
    k = fazowany(R(11, 11, 1), 0, 6.6, .5)
    s_ = [(x * a + a / 2, y * a + a / 2) for x in range(5) for y in range(5)]
    c, s = np.cos(np.radians(ph)), np.sin(np.radians(ph))
    return [("plansza|board", m)] + wiele("klocek|block", k, 25), m + suma(k.rotate((0, 0, ph)).translate((c * x - s * y, s * x + c * y + A, 1.7)) for x, y in s_)


@dom(697, "Trójkątna belka 16 cm: pola figur, trygonometria i funkcja kwadratowa. Obracasz na ściankę, której potrzebujesz.", "A 16 cm triangular bar: areas, trigonometry and quadratics. Turn it to the side you need.", kam=(-70, 22), tyl=False, zmiany=LEKKI)
def wzory():
    S1 = (("P = a·h / 2", "P = πr²", "O = 2πr"), ("sin = a / c", "cos = b / c", "tg = a / b"), ("Δ = b² − 4ac", "x = (−b ± √Δ) / 2a", "p = −b / 2a"))
    s_, H = 46.0, 160.0
    tr = Polygon([(s_ / np.sqrt(3) * np.cos(q), s_ / np.sqrt(3) * np.sin(q)) for q in np.radians((90, 210, 330))])
    m = fazowany(gladko(tr, 1), 0, H, .8)
    ap = s_ / (2 * np.sqrt(3))
    for i, L in enumerate(S1):
        g = unary_union([N(t, 9 if len(t) < 14 else 8.4, 144, 80, 13 - 13 * j) for j, t in enumerate(L)])
        m -= prism(affinity.rotate(g, 90, origin=(0, 0)), -.7, 3).rotate((90, 0, 0)).translate((0, -ap, 0)).rotate((0, 0, 120 * i))
    return [("belka|bar", m)], m.rotate((0, 90, 0)).rotate((90, 0, 0)).translate((-80, 0, ap)).rotate((0, 0, 0))


@dom(698, "Dwie połówki na gwint, otwór 2,2 mm (`D`). Wsyp suchy przesiany piasek i zmierz czas telefonem: dosypuj albo odsypuj. Ścianki są pełne, więc piasek widać przez szczeliny z folią.", "Two halves on a thread with a 2.2 mm opening (`D`). Pour in dry sifted sand and time it with your phone, then add or remove sand.", kam=(-60, 16), tyl=False, zmiany=ZM)
def klepsydra():
    D = 2.2
    f = P(.6, 0, 11.4, 64)
    ban = obrot([(0, 0), (24, 0), (26, 2), (26, 26), (13.4, 48), (13.4, 56), (0, 56)], 96) - obrot([(0, 2.4), (23.6, 2.4), (24, 26), (4, 49), (0, 49)], 96)
    pol = obrot([(0, 0), (30, 0), (30, 3), (27, 6), (27, 30), (13, 54), (13, 56), (0, 56)], 96)
    wn = obrot([(0, 3), (24.8, 3), (24.8, 29.4), (5.2, 53), (5.2, 99), (0, 99)], 96)
    k1 = pol + skret(f, 9, 360 * 9 / 3, co=.25).translate((0, 0, 55.9)) - wn
    k1 -= suma(przod(gladko(box(-5, 8, 5, 28), .1).union(Polygon([(-5, 27.9), (5, 27.9), (0, 33)])), -40, 0).rotate((0, 0, 120 * i)) for i in range(3))
    k2 = pol + walec(15.4, 44, 66, n=96) + walec(13, 40, 44.1, r2=15.4, n=96) - wn - skret(f.buffer(.34), 11, 360 * 11 / 3, co=.25).translate((0, 0, 55.6))
    k2 -= suma(przod(gladko(box(-5, 8, 5, 28), .1).union(Polygon([(-5, 27.9), (5, 27.9), (0, 33)])), -40, 0).rotate((0, 0, 120 * i)) for i in range(3))
    d = walec(5.0, 0, 2.0, n=48) + walec(11.2, 0, 1.0, n=48) - walec(D / 2, -1, 9, n=16)
    return [("banka_1|bulb_1", k1), ("banka_2|bulb_2", k2), ("krazek|orifice", d)], k1 + k2.rotate((180, 0, 0)).translate((0, 0, 121.6))


@dom(699, "Rączka i płytka 5 x 2 cm. Napis z pianki albo gumy do stempli wycinasz w lustrze i naklejasz pod spód. Obrys na wierzchu pokazuje górę.", "A handle with a 5 x 2 cm plate. Cut your text mirrored from stamp rubber or foam and stick it underneath. The arrow on top shows which way is up.", kam=(-60, 26), tyl=False, zmiany=LEKKI)
def pieczatka():
    m = fazowany(R(54, 24, 3), 0, 6, .6) + obrot([(0, 5.9), (11, 5.9), (7, 16), (7, 26), (14, 40), (14, 50), (9, 56), (0, 56)], 64)
    return [("pieczatka|stamp", m - prism(Polygon([(-4, 6), (4, 6), (0, 10)]).union(Polygon([(20, -4), (26, -4), (23, 4)])), 5.3, 9))]


@dom(700, "Na blat do 26 mm (`T`), plecak do około 5 kg. PETG. Na wydruku jeszcze niesprawdzone, zacznij od lekkiego plecaka.", "For a desktop up to 26 mm thick (`T`) and a bag up to about 5 kg. PETG. Not yet tested on a real print, so start with a light bag.", kam=(-55, 26), tyl=False, zmiany={**TYL, "wall_loops": "8", "sparse_infill_density": "35%"})
def plecak_lawka():
    T = 26.0
    g = unary_union([box(-52, 0, 8, 8), box(0, -T - 10, 8, 8), box(-34, -T - 10, 8, -T - 1), krzywa2([(4, -T - 6), (4, -T - 40), (14, -T - 58), (32, -T - 58), (40, -T - 42)], 80).buffer(4.6), P(-32, -T - 1.2, 1.4)])
    m = profil(gladko(g, 1), 26, 2)
    return [("hak|hook", m)], stoi(m)


# ---------- granie ----------
@dom(701, "Dwa pady w kołyskach, jeden 8 cm nad drugim. Rozstaw ramion 7 cm (`W`).", "Two pads in cradles, one 8 cm above the other. The arms are 7 cm apart (`W`).", kam=(-55, 22), zmiany={**TYL, "wall_loops": "4", "sparse_infill_density": "10%"})
def pady():
    W = 70.0
    g = unary_union([box(-20, 0, 80, 5), box(60, 0, 68, 150)] + [krzywa2([(64, z), (40, z - 5), (14, z - 3), (0, z + 10)], 50).buffer(3) for z in (54, 134)] + [Polygon([(62, z - 26), (62, z), (36, z - 4)]) for z in (54, 134)] + [Polygon([(40, 4), (62, 4), (62, 30)])])
    b = prism(gladko(g, 2), 0, 16)
    l = prism(box(-W / 2, -14, W / 2, 14).union(box(-W / 2 - 16, -9, W / 2 + 16, 9)), 0, 4)
    b = prism(gladko(g, 2).difference(box(6, .8, 24.3, 4.95)).union(box(2, 4.9, 28, 8)), 0, 16)
    A = np.array([[0, 0, 1, 0], [1, 0, 0, 0], [0, 1, 0, 0]], float)
    wid = suma(b.transform(A).translate((s, 0, 0)) for s in (-W / 2 - 16, W / 2)) + l.translate((0, 15.1, .9))
    return wiele("bok|side", b, 2) + [("lacznik|bar", l)], wid


@dom(702, "Dwa płaskie haki pod uchwyty pada, na taśmę albo wkręty 4 mm. Zmierz szerokość pada: haki rozsuwasz dowolnie.", "Two flat hooks under the grips of the pad, on tape or 4 mm screws. Set them as far apart as your pad needs.", kam=(-50, 26), zmiany=MOC)
def pad_sciana():
    m = jot(54, 20, 74, 26, 4.4)
    return wiele("hak|hook", m, 2), jot_stoi(m) + jot_stoi(m, 90)


@dom(703, "Na grzybki 18-20 mm (`D`), wyższe o 6 mm. Cztery sztuki. TPU trzyma lepiej niż PLA.", "For 18 to 20 mm stick caps (`D`), 6 mm taller. You get four. TPU grips better than PLA.", kam=(-60, 34), tyl=False)
def analogi():
    D = 19.4
    m = obrot([(0, 0), (8.4, 0), (10.6, 2), (10.0, 6), (D / 2 + 1.8, 8.4), (D / 2 + 1.8, 13), (D / 2 - .5, 13), (D / 2 + .1, 11.6), (D / 2 + .1, 8.4), (0, 8.4)], 64)
    m = obrot([(0, 0), (9, 0), (D / 2 + 1.8, 2.2), (D / 2 + 1.8, 12), (D / 2 - .5, 12), (D / 2 + .1, 10.4), (D / 2 + .1, 7.0), (0, 7.0)], 64)
    m -= walec(6.4, -1, .8, r2=5.4, n=48) + suma(klocek(D / 2 - 2, D / 2 + 4, -.7, .7, 7, 20).rotate((0, 0, 60 * i)) for i in range(6))
    return wiele("nakladka|cap", m, 4), rowno([m] * 4, 32, 4)


@dom(704, "Na spust 20 mm szerokości (`W`). Zatrzask z dołu i płytka 26 mm. Lewa i prawa.", "For a 20 mm wide trigger (`W`). A clip below and a 26 mm paddle. Left and right.", kam=(-60, 30), tyl=False, zmiany=ZM)
def spusty():
    W = 20.4
    g = krzywa2([(-12, 0), (0, 3.4), (12, 3), (20, -3)], 40).buffer(1.6).union(unary_union([box(-13.6, -5.4, -11.4, 0), Polygon([(-13.4, -5.4), (-9.6, -5.4), (-11.4, -3.4)])]))
    m = prism(gladko(g, .3), 0, W + 5)
    return [("lewa|left", m), ("prawa|right", m.mirror((1, 0, 0)))], m + m.mirror((1, 0, 0)).translate((60, 0, 0))


@dom(705, "Na telefon do 80 mm szerokości (`A`) i 10 mm grubości. Taśma z rzepem 20 mm trzyma uchwyt na padzie.", "For phones up to 80 mm wide (`A`) and 10 mm thick. A 20 mm hook-and-loop strap holds it on the pad.", kam=(-50, 28), zmiany=ZM)
def telefon_pad():
    A = 80.0
    t = 24
    g = unary_union([Polygon([(0, 0), (46, 0), (46, 4), (30, 4), (20, 20), (16, 20)]), LineString([(18, 16), (18 + A * np.sin(np.radians(t)), 16 + A * np.cos(np.radians(t)))]).buffer(2, cap_style=2)])
    d, n = np.array([np.sin(np.radians(t)), np.cos(np.radians(t))]), np.array([-np.cos(np.radians(t)), np.sin(np.radians(t))])
    p0 = np.array([18.0, 16.0])
    pt = lambda a, b: tuple(p0 + a * d + b * n)
    g = g.union(Polygon([pt(-3, -2), pt(0, -2), pt(0, 13), pt(3, 15), pt(3, 17), pt(-3, 17)])).union(Polygon([pt(A + .6, -2), pt(A + 3.6, -2), pt(A + 3.6, 16), pt(A - 2.4, 16), pt(A - 2.4, 14.6), pt(A + .6, 12)]))
    m = profil(gladko(g, .5), 40, .8)
    m -= suma(klocek(x, x + 3, -9, 9, 9, 31) for x in (38, 4))
    return [("uchwyt|holder", m)], stoi(m, -20)


@dom(706, "Na konsolę do 16 mm grubości, szerokość 14 cm, wycięcie na kabel od dołu.", "For consoles up to 16 mm thick, 14 cm wide, with a cable cut-out at the bottom.", kam=(-58, 22))
def konsola():
    m = pochyly(25, 95, 17, 12, 140)
    b = m.bounding_box()
    return [("podstawka|stand", m)], stoi(m, -70)


@dom(707, "Na karty 21 x 31 x 3,5 mm (`A`, `B`). Szesnaście gniazd i wysuwane wieko.", "For 21 x 31 x 3.5 mm cards (`A`, `B`). Sixteen seats and a sliding lid.", kam=(-65, 40), tyl=False)
def karty_gier():
    A, B = 21.6, 31.8
    w, d = 4 * (A + 3) + 3, 4 * (B + 3) + 3
    m, v = z_wiekiem(w, d, 6)
    m += prism(box(-w / 2 - .5, -d / 2 - .5, w / 2 + .5, d / 2 + .5).difference(unary_union([affinity.translate(R(A, B, 1.4).union(P(0, -B / 2, 5)), (i - 1.5) * (A + 3), (j - 1.5) * (B + 3)) for i in range(4) for j in range(4)])), 1, 5.4)
    return [("pudelko|box", m), ("wieko|lid", v)], m + v.translate((60, 0, 7.4))


@dom(708, "Smok 20 cm na wciskanej podstawie. Pałąk leży na jego głowie.", "A 20 cm dragon on a press-fit base. The headband rests on its head.", kam=(-50, 16), zmiany=LEKKI)
def smok():
    sz = krzywa2([(-8, 0), (-14, 40), (8, 84), (18, 130), (0, 176), (-26, 198), (-44, 196)], 120)
    pt = list(sz.coords)
    cz = unary_union([P(x, y, 21 - 9 * i / len(pt)) for i, (x, y) in enumerate(pt)])
    gl = Polygon([(-34, 184), (-72, 178), (-84, 188), (-80, 200), (-58, 208), (-44, 226), (-38, 214), (-22, 232), (-20, 212), (-10, 196)])
    kol = unary_union([Polygon([(pt[i][0] + (16 - i * .06), pt[i][1] - 9), (pt[i][0] + (32 - i * .06), pt[i][1] + 5), (pt[i][0] + (14 - i * .06), pt[i][1] + 9)]) for i in range(18, 104, 14)])
    skr = Polygon([(4, 92), (60, 128), (76, 170), (54, 154), (46, 168), (36, 146), (24, 152), (12, 126)])
    og = krzywa2([(-10, 6), (30, 8), (56, 18), (70, 40)], 60).buffer(5).union(Polygon([(62, 38), (80, 40), (72, 58)]))
    g = gladko(unary_union([cz.intersection(box(-99, 0, 99, 260)), gl, kol, skr, og.intersection(box(-99, 0, 99, 99)), box(-30, 0, 40, 16)]), 1.2)
    m = fazowany(g, 0, 12, 1.2)
    m -= prism(unary_union([Polygon([(-62, 194), (-52, 199), (-54, 193)]), LineString([(-82, 190), (-60, 188)]).buffer(.7)] + [LineString([(14, 108), (x, y)]).buffer(.7) for x, y in ((52, 148), (36, 140), (22, 138))]), 11.2, 20)
    m += klocek(-22, 32, -5, .1, 2, 10)
    m = m.scale((.88, .88, .88))
    b = fazowany(R(92, 104, 16), 0, 4.4, .8) - klocek(-23.95, 23.95, -3.67, 3.67, -1, 9)
    return [("smok|dragon", m), ("podstawa|base", b)], m.transform(XZ).translate((-4.4, 5.28, 4.4)) + b


@dom(709, "Podstawa 20 x 12 cm: miejsce na pada, trzy przegródki na kable i pudełka na gry.", "A 20 x 12 cm base: room for a pad, three cable compartments and game cases.", kam=(-58, 28))
def biurko_gracza():
    m = pudlo(R(200, 60, 8), 52, 1.6, 1.4) + suma(klocek(-100 + 50 * i - .7, -100 + 50 * i + .7, -29, 29, 1, 50) for i in (1, 2, 3))
    g = R(200, 130, 8)
    m = m.translate((0, 36, 0)) + prism(g.difference(siatka(g, 22, 5, 1.1, 8)), 0, 2.4) + klocek(-94, 94, -65, -62.6, 0, 16)
    m += suma(przod(gladko(box(x - 20, 0, x + 20, 26), 6).union(box(x - 20, 0, x + 20, 9)), -34, -31.6) for x in (-50, 50))
    return [("organizer|organiser", m)]


@dom(710, "Ciężka podstawa (wsyp śrubki albo monety) i giętkie ramię 12 cm. Kabel do 5 mm.", "A base you weigh down with bolts or coins and a flexible 12 cm arm. For cables up to 5 mm.", kam=(-55, 22), tyl=False, zmiany=ZM)
def bungee():
    b = Manifold.batch_hull([fazowany(R(92, 80, 20), 0, 14, 1), prism(R(56, 44, 14), 25, 26)]) - Manifold.batch_hull([prism(R(84, 72, 16), -.1, 0), prism(R(82, 70, 16), 11, 11.1), prism(R(48, 36, 10), 20, 20.1)])
    b += klocek(-10, 10, -10, 10, 0, 24)
    b -= klocek(-7.12, 7.12, -3.12, 3.12, 6, 60)
    d = prism(R(83.6, 71.6, 15.8).difference(R(21, 21, 1)), 0, 1.6)
    r = unary_union([box(-3, -18, 3, 8), krzywa2([(0, 4), (0, 60), (-10, 100), (-34, 118), (-50, 108)], 90).buffer(2.2), P(-52, 104, 5.4)]).difference(P(-52, 104, 2.7)).difference(Polygon([(-52, 104), (-62, 98), (-55, 92)]))
    r = prism(gladko(r, .6), 0, 14)
    A = np.array([[1, 0, 0, 0], [0, 0, -1, 0], [0, 1, 0, 0]], float)
    return [("podstawa|base", b), ("denko|bottom", d), ("ramie|arm", r)], b + r.rotate((0, 0, 0)).transform(np.array([[0, 0, 1, -7], [1, 0, 0, 0], [0, 1, 0, 26]], float))


@dom(711, "Dodatkowe 6 stopni pod nóżki klawiatury. Dwa kliny 5 cm, od spodu naklej gumkę.", "An extra 6 degrees under the keyboard feet. Two 5 cm wedges; stick rubber underneath.", kam=(-60, 26), tyl=False, zmiany=LEKKI)
def klawiatura():
    g = Polygon([(0, 0), (56, 0), (56, 17), (52, 17), (50, 13.4), (0, 6)])
    m = bok(gladko(g, .5), -25, 25) - prism(R(38, 20, 3), -1, .6).translate((0, 30, 0))
    return wiele("klin|wedge", m, 2), m + m.translate((80, 0, 0))


@dom(712, "Na krzyżak przełączników typu MX. Cztery nakładki: łapa, serce, gwiazda i piorun. Krzyżak drukuj wolno, a jak wchodzi ciasno, przeciągnij go nożykiem.", "For the cross stem of MX-type switches. Four caps: paw, heart, star and lightning. If the stem is tight, clean it with a knife.", kam=(-60, 36), tyl=False, zmiany={**TYL, "layer_height": "0.12", "wall_loops": "4"})
def klawisze():
    from .biuro2 import LAPA
    out = []
    for n, z in (("lapa|paw", LAPA(.42)), ("serce|heart", symbol("♥", 11)), ("gwiazda|star", symbol("★", 12)), ("piorun|lightning", symbol("⚡", 12))):
        c = z.centroid
        z = affinity.scale(affinity.translate(z, -c.x, -c.y), -1, 1, origin=(0, 0))
        m = Manifold.batch_hull([prism(R(12.6, 12.6, 3), 0, .1), prism(R(13.6, 13.6, 3), .8, .9), prism(R(18, 18, 2), 8.9, 9)]) - Manifold.batch_hull([prism(R(11, 11, 2), 1.8, 1.9), prism(R(15.4, 15.4, 1.4), 9, 9.1)])
        m += walec(2.85, 1.7, 7.6, n=48)
        m -= (klocek(-2.05, 2.05, -.62, .62, 3.6, 20) + klocek(-.68, .68, -2.05, 2.05, 3.6, 20)) + prism(z, -1, .6)
        out.append((f"klawisz_{n.split('|')[0]}|key_{n.split('|')[1]}", m))
    return out, rowno([m.rotate((180, 0, 0)).translate((0, 0, 9)) for _, m in out], 24, 4)


@dom(713, "Dwie sprężyste szczęki zaczepiają nakładkę od spodu. PETG.", "Two springy jaws hook under the keycap. PETG.", kam=(-65, 30), tyl=False, zmiany=MOC)
def keypull():
    r = 9.6
    g = P(0, 0, 13).difference(P(0, 0, 9.4)).difference(box(-20, -20, 20, 0)).union(unary_union([Polygon([(s * 13, .1), (s * 9.4, .1), (s * r, -44), (s * (r - 2.4), -46.4), (s * (r - 1.8), -48), (s * (r + 2.4), -48)]) for s in (-1, 1)]))
    m = profil(gladko(g, .3).union(P(0, 16, 7).difference(P(0, 17, 4))).union(box(-3, 10, 3, 13)), 9, .7)
    return [("sciagacz|puller", m)], m.rotate((90, 0, 0)).translate((0, 0, 48))


@dom(714, "Dziewięć okien 14 x 14 mm (`A`) co 19 mm. Przełączniki wpinasz od góry, płytka ma przy nich 1,5 mm.", "Nine 14 x 14 mm cut-outs (`A`) at 19 mm spacing. Switches click in from the top; the plate is 1.5 mm thick there.", kam=(-60, 34), tyl=False)
def przelaczniki():
    A = 14.0
    m = fazowany(R(70, 70, 5), 0, 16, .8) - prism(R(64, 64, 3), 1.5, 40)
    m -= prism(unary_union([affinity.translate(box(-A / 2, -A / 2, A / 2, A / 2), 19 * i, 19 * j) for i in (-1, 0, 1) for j in (-1, 0, 1)]), -1, 9)
    return [("tester|tester", m)], m.rotate((180, 0, 0)).translate((0, 0, 16))


@dom(715, "Skrzynka 18 x 6 cm: litery są wycięte na wylot w przodzie, za nie wklejasz białą kartkę i pasek LED z USB (5 V).", "An 18 x 6 cm box: the letters are cut right through the front. Stick white paper and a USB (5 V) LED strip behind them.", kam=(-72, 18), zmiany=ZM)
def nazywo(en=False):
    T = "LIVE" if en else "NA ŻYWO"
    t = zmiesc(T, 30, 150)
    b = t.bounds
    m = fazowany(R(184, 64, 8), 0, 30, 1) - prism(R(178, 58, 6), 1.2, 60)
    mos = unary_union([box(b[0] - 1, y - .7, b[2] + 1, y + .7) for y in (-4, 6)])
    m -= prism(t.difference(mos), -1, 9).mirror((1, 0, 0)) + klocek(80, 99, -4, 4, 24, 40)
    d = fazowany(R(177.6, 57.6, 5.8), 0, 2, .3)
    return [("skrzynka|box", m), ("plecy|back", d)], m.rotate((90, 0, 180)).translate((0, 0, 32))


@dom(716, "Na górną krawędź monitora do 30 mm (`T`).", "For the top edge of a monitor up to 30 mm thick (`T`).", kam=(-62, 20))
def afk():
    T = 30.0
    h, sz, na = hak_plytki(T, 24)
    m = profil(R(130, 56, 8), 3.4, .6) - prism(affinity.scale(N("AFK", 28, 110, 0, 8), -1, 1, origin=(0, 0)), -1, .8) - sz(-38, -20) - sz(38, -20)
    return [("tabliczka|sign", m)] + wiele("hak|hook", h, 2), (m + na(-38, -20) + na(38, -20)).rotate((90, 0, 180)).translate((0, 0, 40))


@dom(717, "Dwie tarcze od 0 do 9, wygrane i przegrane.", "Two dials from 0 to 9, wins and losses.", kam=(-78, 48), tyl=False)
def wygrane(en=False):
    L = ("WINS", "LOSSES") if en else ("WYGRANE", "PRZEGRANE")
    Z = [str(i) for i in range(10)]
    m = fazowany(R(136, 82, 8), 0, 5, .6)
    for s, t in zip((-1, 1), L):
        k, d = obrotowe(17, 5)
        m -= d.translate((s * 34, -4, 0))
        m += (k - prism(Polygon([(-3, 5), (3, 5), (0, 14)]), 4.2, 9) - prism(R(14, 5, 2), 4.0, 9).translate((0, -5, 0))).translate((s * 34, -4, 0))
        m -= prism(unary_union([N(z, 7, 7, s * 34 + 24.6 * np.sin(2 * np.pi * i / 10), -4 + 24.6 * np.cos(2 * np.pi * i / 10)) for i, z in enumerate(Z)] + [N(t, 6.4, 54, s * 34, 33)]), 4.3, 9)
    return [("licznik|counter", m, 3)]


@dom(718, "Miecz 10 cm z pikseli 6 mm, na taśmę albo na gwoździk.", "A 10 cm sword made of 6 mm pixels, on tape or a small nail.", kam=(-78, 40), tyl=False)
def miecz():
    W = ["............##", "...........###", "..........###.", ".........###..", "........###...", ".......###....", "#.....###.....", "##...###......", ".##.###.......", "..#####.......", "..####........", ".###.##.......", "###...##......", "##............"]
    g = PIKS(W, 7.2).buffer(.01)
    sr = PIKS([w.replace("###", ".#.") if w.count("#") == 3 and i < 6 else "" for i, w in enumerate(W)], 7.2)
    m = prism(g, 0, 4) + prism(PIKS([w if i >= 6 else "" for i, w in enumerate(W)], 7.2), 3.9, 6) + prism(sr, 3.9, 5) if not sr.is_empty else prism(g, 0, 4)
    return [("miecz|sword", m)]


@dom(719, "Trzy serca po 6 cm z pikseli: pełne, w połowie i puste. Z tyłu miejsce na taśmę.", "Three 6 cm pixel hearts: full, half and empty. Flat backs for tape.", kam=(-78, 44), tyl=False)
def serca():
    W = [".##...##.", "####.####", "#########", "#########", ".#######.", "..#####..", "...###...", "....#...."]
    a = 6.4
    g = PIKS(W, a)
    ob = g.difference(g.buffer(-a * .98, join_style=2))
    x = g.centroid.x
    sr = g.buffer(-a * .98, join_style=2)
    f = lambda w: prism(g, 0, 2.4) + prism(ob.buffer(0), 2.3, 5) + (prism(w.buffer(.05), 2.3, 6.4) if not w.is_empty else Manifold())
    bl = PIKS(["", ".#", ".##"], a).buffer(-.02).intersection(sr.buffer(.1))
    p = [("pelne|full", f(sr.difference(affinity.translate(box(0, -a, a, 0), a * 1.98, -a * 1.98)))), ("polowa|half", f(sr.intersection(box(-9, -99, x, 9)))), ("puste|empty", f(Polygon()))]
    return p, suma(m.translate((68 * i, 0, 0)) for i, (_, m) in enumerate(p))


@dom(720, "Trzy stopnie po 4,5 cm głębokości, 15 cm szerokości, co 2,5 cm wyżej.", "Three steps 4.5 cm deep and 15 cm wide, each 2.5 cm higher.", kam=(-60, 24))
def schodki():
    B, H, W = 45, 25, 74
    X = [(B * i, H * (i + 1)) for i in range(3)]
    g = Polygon([(0, 0), (3 * B, 0), (3 * B, 3 * H), (2 * B, 3 * H), (2 * B, 2 * H), (B, 2 * H), (B, H), (0, H)])
    ok = gladko(Polygon([(16, 7), (121, 7), (121, 60), (103, 60), (103, 36), (58, 36), (58, 13), (16, 13)]), 3)
    b = prism(g.difference(ok).difference(unary_union([box(x + 11.4, z - 4.95, x + 33.6, z - .9) for x, z in X])), 0, 5)
    k = box(-W, -22, W, 22)
    p = prism(gladko(k, 1).difference(siatka(k, 20, 4, 1.1, 6)).union(unary_union([box(s * (W + 2.4) - 3, -11, s * (W + 2.4) + 2.6, 11) for s in (-1, 1)])), 0, 4)
    A = np.array([[0, 0, 1, 0], [1, 0, 0, 0], [0, 1, 0, 0]], float)
    wid = suma(b.transform(A).translate((s, 0, 0)) for s in (-W - 5, W)) + suma(p.translate((0, x + 22.5, z - 4.9)) for x, z in X)
    return wiele("bok|side", b, 2) + wiele("stopien|step", p, 3), wid


@dom(721, "Puchar 15 cm z podstawą, tabliczkę 5 x 2 cm z imieniem wsuwasz z przodu. Imię wpiszesz w pliku (`T`).", "A 15 cm cup with a base; the 5 x 2 cm name plate slides in at the front. Set the name in the source (`T`).", kam=(-65, 16), tyl=False, zmiany=LEKKI)
def puchar(en=False):
    T = "MVP"
    c = obrot([(0, 0), (22, 0), (22, 4), (9, 14), (7, 26), (10, 36), (26, 50), (33, 74), (35, 100), (32.8, 100), (30.6, 74), (24, 53), (8, 40), (0, 40)], 96)
    u = krzywa2([(28, 58), (46, 62), (54, 78), (48, 92), (33, 93)], 60).buffer(3)
    c += suma(przod(u, -3, 3).rotate((0, 0, 180 * i)) for i in range(2)) - obrot([(0, 40), (8, 40), (24, 53), (30.6, 74), (32.8, 100), (32.8, 120), (0, 120)], 96)
    b = Manifold.batch_hull([fazowany(R(74, 74, 4), 0, 8, 1), prism(R(62, 62, 4), 39, 40)]) - walec(22.2, 37, 60, n=96)
    k = np.degrees(np.arctan2(6, 32))
    t = profil(R(50, 18, 3), 2.4, .4) - prism(N(T, 11, 42), 1.7, 9)
    b -= Manifold.batch_hull([prism(R(50.4, 18.4, 3), -1.4, -1.3), prism(affinity.translate(R(50.4, 22, 3), 0, 1.8), .4, .5)]).rotate((90 - k, 0, 0)).translate((0, -34.0, 24))
    return [("puchar|cup", c), ("podstawa|base", b), ("tabliczka|plate", t)], b + c.translate((0, 0, 37)) + t.rotate((90 - k, 0, 0)).translate((0, -32.6, 24.2))


@dom(722, "Żółw 9 cm na podium z napisem.", "A 9 cm tortoise on a podium with a label.", kam=(-65, 22), tyl=False, zmiany=LEKKI)
def zolw(en=False):
    T = "LAST PLACE" if en else "OSTATNI"
    p = Manifold.batch_hull([fazowany(R(110, 74, 6), 0, 6, 1), prism(R(100, 64, 6), 27, 28)])
    k = np.degrees(np.arctan2(5, 22))
    p -= prism(N(T, 12, 84), -.8, 5).rotate((90 - k, 0, 0)).translate((0, -34.4, 16.4))
    sk = Manifold.sphere(30, 48).scale((1.05, .84, .92)).translate((0, 0, 34)).trim_by_plane((0, 0, 1), 34)
    sk = sk + (prism(affinity.scale(P(0, 0, 1, 96), 34, 27.6), 32, 37))
    sk -= suma((prism(szesciokat(9.4).difference(szesciokat(8.2)), 30, 90).translate((x, y, 0)) ^ (Manifold.sphere(31, 48).scale((1.05, .84, .92)).translate((0, 0, 34)) - Manifold.sphere(29, 48).scale((1.05, .84, .92)).translate((0, 0, 34)))) for x, y in ((0, 0), (16.6, 0), (-16.6, 0), (8.3, 14.4), (-8.3, 14.4), (8.3, -14.4), (-8.3, -14.4)))
    n = suma(walec(7.4, 27.5, 36, x, y, r2=8, n=32) for x in (-21, 21) for y in (-17, 17))
    g = Manifold.batch_hull([walec(9, 27.5, 28, 40, 0, n=48), Manifold.sphere(9.6, 32).translate((42, 0, 40)), walec(9, 27.5, 40, 32, 0, n=48)])
    g -= suma(Manifold.sphere(1.8, 16).translate((49.4, s * 5, 43)) for s in (-1, 1))
    og = Manifold.batch_hull([walec(4, 27.5, 34, -32, 0, n=16), walec(.8, 27.5, 29, -44, 0, n=12)])
    return [("trofeum|trophy", p + sk + n + g + og)]


@dom(723, "Skarbonka 9 x 9 cm z dwoma otworami, TAK i NIE, i trzydzieści żetonów. Dno wysuwasz.", "A 9 x 9 cm box with two slots, YES and NO, and thirty chips. The bottom slides out.", kam=(-60, 30), tyl=False)
def zetony(en=False):
    A, B = ("YES", "NO") if en else ("TAK", "NIE")
    m, v = z_wiekiem(92, 62, 64)
    m += klocek(-.7, .7, -31.5, 31.5, 1, 64)
    v -= prism(unary_union([box(s * 23 - 13, -2, s * 23 + 13, 2) for s in (-1, 1)]), -1, 9) + prism(N(A, 8, 34, -23, 14).union(N(B, 8, 34, 23, 14)), 1.8, 9)
    z = fazowany(fala(11.4, .4, 18), 0, 2.4, .4) - prism(symbol("★", 12), 1.8, 9)
    return [("pudelko|box", m), ("wieko|lid", v)] + wiele("zeton|chip", z, 30), m + v.translate((0, 0, 65.4)) + suma(z.translate((70 + 26 * (i % 3), 26 * (i // 3) - 26, 0)) for i in range(9))


@dom(724, "Uszy i pyszczek na kamerkę 32-40 mm szerokości. Zakładasz na górną krawędź kamerki do 12 mm grubości (`T`).", "Ears and whiskers for a webcam up to 40 mm wide. It sits on top of the camera, up to 12 mm thick (`T`).", kam=(-62, 24), zmiany=ZM)
def kamerka_kot():
    T = 12.0
    h, sz, na = hak_plytki(T, 24, 13)
    g = gladko(unary_union([box(-26, -8, 26, 12), Polygon([(-26, 6), (-6, 6), (-20, 36)]), Polygon([(26, 6), (6, 6), (20, 36)])]), 1.4)
    m = profil(g, 3.4, .6) - prism(unary_union([Polygon([(s * 21, 13), (s * 12, 13), (s * 18.4, 26)]) for s in (-1, 1)]), -1, .8) - sz(0, 0)
    return [("uszy|ears", m), ("hak|hook", h)], (m + na(0, 0)).rotate((90, 0, 180)).translate((0, 0, 14))


@dom(725, "Dwa ściski na blat do 32 mm (`T`), otwór na śrubę M6 kierownicy. PETG. Ściski z zestawu są pewniejsze, te traktuj jako zapasowe.", "Two clamps for tabletops up to 32 mm (`T`), with a hole for the wheel's M6 bolt. PETG. The original clamps are stronger, use these as spares.", kam=(-55, 26), tyl=False, zmiany={**TYL, "wall_loops": "8", "sparse_infill_density": "40%"})
def kierownica_gry():
    T = 32.0
    g = gladko(unary_union([box(0, 0, 66, 14), box(0, 0, 14, T + 32), box(0, T + 18, 66, T + 34), Polygon([(12, 12), (28, 12), (12, 28)]), Polygon([(12, T + 20), (28, T + 20), (12, T + 8)])]), 2)
    m = profil(g, 30, 2)
    f = P(1.0, 0, 9.0, 64)
    m -= skret(f.buffer(.4), 24, 360 * 24 / 4, co=.3).rotate((-90, 0, 0)).translate((48, T + 14, 15))
    m -= walec(3.2, -1, 20, n=8).rotate((-90, 0, 0)).translate((48, 0, 15))
    s_ = fazowany(fala(17, 1.2, 10), 0, 9, 1.2) + skret(f, 34, 360 * 34 / 4, co=.3).translate((0, 0, 8.9)) + walec(7.6, 42.8, 45, r2=6.6, n=48)
    return wiele("ucisk|clamp", m, 2) + wiele("sruba|screw", s_, 2), stoi(m) + s_.rotate((180, 0, 0)).translate((48, 0, 0)).rotate((0, 0, 0)).translate((40, 60, 45))
