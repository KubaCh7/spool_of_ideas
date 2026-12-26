"""Dekoracje, swieta i prezenty: 1001-1050."""
from .podpieranie import podparte
from .domowe import *  # noqa: F403
from .salon import _kot
from .zwierzeta import kap, kula

ZM = {**TYL, "wall_loops": "4"}
LEKKI = {**TYL, "wall_loops": "3", "sparse_infill_density": "8%"}
LED = (" Tylko świeczka LED: od prawdziwej wydruk się stopi albo zapali.", " LED candles only: a real flame will melt or ignite the print.")
N = lambda t, h, w, x=0.0, y=0.0, k=0.0: przes(zmiesc(t, h, w), x, y, k)
WY = np.array([[0, 0, 1, 0], [1, 0, 0, 0], [0, 1, 0, 0]], float)
sr = lambda g: affinity.translate(g, -(g.bounds[0] + g.bounds[2]) / 2, -(g.bounds[1] + g.bounds[3]) / 2)
nad = lambda g: affinity.translate(g, -(g.bounds[0] + g.bounds[2]) / 2, -g.bounds[1])


def swierk(h, w=.52, n=3, pien=True):
    """Obrys swierka o wysokosci h, spod w y = 0."""
    p = [box(-h * .035, 0, h * .035, h * .16)] if pien else []
    for i in range(n):
        y0, y1 = h * (.12 + .26 * i), h * (.12 + .26 * i + .36)
        q = w * h / 2 * (1 - .24 * i)
        p.append(Polygon([(-q, y0), (q, y0), (0, min(y1, h))]))
    return unary_union(p)


def jelen(h):
    k = h / 60
    g = unary_union([gladko(Polygon([(-16, 24), (12, 25), (16, 38), (-14, 37)]), 3), Polygon([(8, 30), (15, 36), (21, 50), (15, 52)]), gladko(Polygon([(13, 44), (28, 49), (27, 53), (18, 55)]), 1), LineString([(17, 53), (13, 62), (15, 70)]).buffer(1), LineString([(14, 60), (8, 66)]).buffer(.9), LineString([(18, 53), (23, 61), (22, 69)]).buffer(1), LineString([(22, 60), (28, 65)]).buffer(.9)]
                   + [Polygon([(x, 26), (x + 3.4, 26), (x + 2.2 + d, 0), (x + .4 + d, 0)]) for x, d in ((-15, -1), (-10, 1), (6, -.6), (10, 1.4))] + [Polygon([(-15, 32), (-20, 37), (-15, 38)])])
    return affinity.scale(g, k, k, origin=(0, 0))


def _lampion(L, r=38.0, h=100.0, s=1.6, rant=None):
    """Walec z wycietymi ksztaltami: L = [(kat, wielokat)], ksztalt lezy na scianie."""
    m = walec(r, 0, h, n=128) - walec(r - s, 2, h + 1, n=128)
    m -= suma(przod(g, -r - 3, -r + s + 4).rotate((0, 0, k)) for k, g in L)
    m += obrot([(r - s, h - 3), (r + .8, h - 2), (r + .8, h), (r - s, h)], 128) + obrot([(r - s, 0), (r + 1.4, 0), (r + 1.4, 3), (r, 4.4), (r - s, 4.4)], 128)
    return m


@dom(1001, "Lampion 10 cm: światło wychodzi przez świerki, a między nimi stoją jelenie." + LED[0], "A 10 cm lantern: the light comes through the fir trees with deer between them." + LED[1], kam=(-80, 16), tyl=False)
def lampion_las():
    L = []
    for i in range(9):
        h = (70, 48, 60)[i % 3]
        L.append((40 * i, affinity.translate(swierk(h, .4, 3, False), 0, 6)))
    for i in range(3):
        ok = Polygon([(-11.4, 7), (11.4, 7), (11.4, 28), (0, 40), (-11.4, 28)])
        L.append((40 * 3 * i + 20, ok.difference(affinity.translate(affinity.scale(nad(jelen(25)), 1 if i % 2 else -1, 1, origin=(0, 0)), 0, 7))))
    q = np.random.default_rng(2)
    L += [(q.uniform(0, 360), affinity.translate(affinity.rotate(R(2.4, 2.4, .1), 45), 0, z)) for z in np.linspace(80, 93, 26)]
    return [("lampion|lantern", podparte(glowna(_lampion(L))))]


@dom(1002, "Lampion 10 cm: ryby płyną do góry między bąbelkami i wodorostami." + LED[0], "A 10 cm lantern: fish swim up between bubbles and seaweed." + LED[1], kam=(-80, 16), tyl=False)
def lampion_ocean():
    ry = lambda k: affinity.scale(unary_union([Polygon([(0, 12), (6, 3), (3.4, -6), (0, -10), (-3.4, -6), (-6, 3)]), Polygon([(0, -7), (5.4, -15), (0, -13), (-5.4, -15)])]), k, abs(k), origin=(0, 0))
    wo = lambda h: gladko(unary_union([Polygon([(2.2 * np.sin(y / 5) + s * 1.9 * (1 - y / h * .9), y) for y in np.linspace(0, h, 24)][:: 1] + [(2.2 * np.sin(y / 5) - s * 1.9 * (1 - y / h * .9), y) for y in np.linspace(h, 0, 24)]) for s in (1,)]), .1)
    L = [(30 * i + (4 if i % 2 else 0), affinity.translate(wo((34, 24, 44)[i % 3]), 0, 7)) for i in range(12)]
    L += [(a, affinity.translate(ry(k), 0, z)) for a, z, k in ((10, 62, 1), (70, 72, -.8), (125, 60, .9), (180, 76, -1), (240, 64, .8), (300, 74, 1))]
    q = np.random.default_rng(4)
    for a, z in zip(np.linspace(0, 350, 20), q.permutation(np.linspace(54, 94, 20))):
        if min(abs((a - b + 180) % 360 - 180) for b in (10, 70, 125, 180, 240, 300)) > 25:
            L.append((a, affinity.translate(affinity.rotate(P(0, 0, q.uniform(1.2, 2.4), 2), 22.5), 0, z)))
    return [("lampion|lantern", glowna(_lampion(L)))]


@dom(1003, "Lampion 10 cm: okna kamienic, koty na dachach i księżyc." + LED[0], "A 10 cm lantern with lit windows, cats on the roofs and a moon." + LED[1], kam=(-80, 16), tyl=False)
def lampion_koty():
    r, h = 38.0, 100.0
    q = np.random.default_rng(7)
    L = []
    dachy = []
    for i in range(9):
        z = (46, 38, 54)[i % 3]
        dachy.append(z)
        for a in (-9, 9):
            for zz in range(9, z - 10, 11):
                if q.random() < .8:
                    L.append((40 * i + a, Polygon([(-2.6, zz), (2.6, zz), (2.6, zz + 5), (0, zz + 7.6), (-2.6, zz + 5)])))
    # niebo wyciete w pasach miedzy kominami: dachy i koty zostaja jako ciemny ksztalt
    for i in range(9):
        z = dachy[i]
        ni = Polygon([(-11, z + 9), (0, z + 2), (11, z + 9), (11, 78), (0, 90), (-11, 78)])
        if i % 3 == 0:
            ni = Polygon([(-11.4, z + 2), (11.4, z + 2), (11.4, 78), (0, 90), (-11.4, 78)]).difference(affinity.translate(nad(affinity.scale(_kot(100), .25 * (1 if i % 2 else -1), .25, origin=(0, 0))), 0, z))
        elif i == 4:
            ni = P(0, 74, 8, 4)
        L.append((40 * i, ni))
    return [("lampion|lantern", glowna(_lampion(L)))]


@dom(1004, "Kot 20 cm z jednej linii, na taśmę albo dwa gwoździki. Swój rysunek podmienisz w pliku (`PK`).", "A 20 cm cat drawn with a single line, for tape or two small nails. Swap in your own drawing in the source (`PK`).", kam=(-88, 30), tyl=False)
def linia():
    PK = [(-86, -70), (-40, -72), (-6, -70), (-30, -40), (-34, 0), (-26, 40), (-34, 62), (-32, 92), (-14, 78), (8, 78), (26, 92), (28, 62), (18, 40), (30, 10), (40, -30), (34, -62), (12, -70), (14, -40), (6, -16), (20, -44), (46, -72), (72, -66), (88, -44), (82, -18), (66, -12), (62, -26), (74, -32)]
    l = krzywa2(PK, 500).buffer(2.0, 8)
    tw = [krzywa2([(-18, 62), (-13, 58), (-8, 62)], 20).buffer(1.5), krzywa2([(3, 62), (8, 58), (13, 62)], 20).buffer(1.5), LineString([(-13, 58), (-13, 40)]).buffer(.01), krzywa2([(-9, 48), (-3, 51), (3, 48)], 12).buffer(1.5)]
    pol = [LineString([(-30, 50), (28, 50)]).buffer(1.0), LineString([(-13, 59), (-13, 50)]).buffer(1.0), LineString([(8, 59), (8, 50)]).buffer(1.0)]
    return [("obraz|art", prism(gladko(unary_union([l, *tw, *pol]), .4), 0, 3))]


@dom(1005, "Sześć sześciokątów 7 cm z różną fakturą i dwanaście spinek od tyłu. Wieszasz na taśmie i układasz wzór.", "Six 7 cm hexagons with different textures and twelve clips for the back. Hang them with tape in any pattern.", kam=(-80, 40), tyl=False)
def panele():
    a = 35.0
    s6 = Polygon([(a / np.cos(np.pi / 6) * np.cos(q), a / np.cos(np.pi / 6) * np.sin(q)) for q in np.radians(range(30, 390, 60))])
    out = []
    for i in range(6):
        m = prism(s6, 0, 3)
        w = s6.buffer(-1.6, join_style=2)
        if i == 0:
            m += Manifold.batch_hull([prism(w, 2.9, 3), prism(affinity.translate(w.buffer(-22, join_style=2), 8, 5), 13, 13.1)])
        elif i == 1:
            m += suma(prism(w.buffer(-5.6 * k, join_style=2), 2.9, 4.6 + 1.6 * k) for k in range(5))
        elif i == 2:
            m += prism(unary_union([box(-60, y, 60, y + 3) for y in range(-40, 41, 6)]).intersection(w), 2.9, 7)
        elif i == 3:
            m += suma(Manifold.batch_hull([prism(Polygon([(0, 0), (w.exterior.coords[k][0], w.exterior.coords[k][1]), (w.exterior.coords[k + 1][0], w.exterior.coords[k + 1][1])]), 2.9, 3), prism(P(0, 0, .6, 6), 9, 9.1) if k % 2 else prism(P(*(np.array(w.exterior.coords[k]) * .5 + np.array(w.exterior.coords[k + 1]) * .5) * .8, .6, 6), 9, 9.1)]) for k in range(6))
        elif i == 4:
            m += suma(walec(4.4, 2.9, 5 + 4 * abs(np.sin(x * .09 + y * .07)), x, y, n=6) for x in np.arange(-32, 33, 10.4) for y in np.arange(-36, 37, 9) if w.buffer(-4.4).contains(Point(x + (5.2 if round(y / 9) % 2 else 0), y)) for x in (x + (5.2 if round(y / 9) % 2 else 0),))
        else:
            m += prism(unary_union([P(.3, .2, r, 60).difference(P(.3, .2, r - 2.6, 60)) for r in (6, 12, 18, 24, 30)]).intersection(w), 2.9, 7)
        out.append((f"panel_{i + 1}|panel_{i + 1}", m - suma(walec(2.05, -1, 1.9, 27 * np.cos(q), 27 * np.sin(q), n=16) for q in np.radians(range(0, 360, 60)))))
    kl = prism(gladko(box(-11, -3.4, 11, 3.4), 2), 0, 1.4) + suma(walec(1.92, 1.3, 3.1, s * 8.05, 0, n=16) for s in (-1, 1))
    po = [(0, 0), (70.4, 0), (35.2, 61), (105.6, 61), (140.8, 0), (-35.2, 61)]
    return out + wiele("spinka|clip", kl, 12), suma(m.translate((x, y, 0)) for (_, m), (x, y) in zip(out, po))


def _kwiatek(r, n=6, k=.36):
    return unary_union([affinity.rotate(affinity.scale(P(r * .62, 0, 1, 24), r * .4, r * k), 360 / n * i, origin=(0, 0)) for i in range(n)] + [P(0, 0, r * .3)])


@dom(1006, "Litera 15 cm stoi sama, w środku ma kwiaty. Literę wpiszesz w pliku (`L`).", "A 15 cm free-standing letter filled with flowers. Set the letter in the source (`L`).", kam=(-72, 20), tyl=False, zmiany=LEKKI)
def litera():
    L = "A"
    g = sr(napis(L, 150)).buffer(6)
    g = affinity.translate(g, 0, -g.bounds[1])
    w = g.buffer(-3.4)
    q = np.random.default_rng(9)
    kw, pk = [], []
    x0, y0, x1, y1 = g.bounds
    for r in (13, 9.5, 7, 5):
        for _ in range(700):
            x, y = q.uniform(x0, x1), q.uniform(y0, y1)
            if g.contains(Point(x, y)) and all(np.hypot(x - a, y - b) > (r + c) * .93 for a, b, c in pk):
                pk.append((x, y, r))
                kw.append(przes(_kwiatek(r, 6 if r > 8 else 5), x, y, q.uniform(0, 60)).difference(P(x, y, r * .16)))
    wn = unary_union(kw).intersection(g)
    m = prism(g, 0, 2) + prism(g.difference(w), 1.9, 24) + prism(wn, 1.9, 9)
    m = glowna(m)
    return [("litera|letter", m)], m.rotate((90, 0, 0)).translate((0, 12, 0))


@dom(1007, "Napis 23 cm na jednej listwie. Słowo wpiszesz w pliku (`T`).", "A 23 cm word on a single bar. Set the word in the source (`T`).", kam=(-72, 18), tyl=False, zmiany=LEKKI)
def napis_pokoj(en=False):
    T = "WELCOME" if en else "WITAJCIE"
    g = nad(zmiesc(T, 48, 216)).buffer(.6)
    g = gladko(unary_union([affinity.translate(g, 0, 4), box(-115, 0, 115, 7)]), .4)
    m = prism(g, 0, 16)
    m += klocek(-115, 115, 0, 4, 0, 30)
    return [("napis|word", glowna(m))], glowna(m).rotate((90, 0, 0)).translate((0, 15, 0))


@dom(1008, "Na próbówkę 16 mm (`D`) z wodą albo na suchą trawę bez niej. Wysokość 13 cm.", "For a 16 mm test tube (`D`) with water, or dried grass without it. 13 cm tall.", kam=(-60, 16), tyl=False, zmiany=LEKKI)
def wazon1():
    D = 16.4
    t = np.linspace(0, 130, 40)
    r = 21 + 13 * np.sin((t + 8) / 130 * np.pi * 1.0) ** 2 * np.where(t < 80, 1, 1) - 9 * (t / 130) ** 2
    m = obrot([(0, 0)] + [(a, z) for a, z in zip(r, t)] + [(0, 130)], 10)
    return [("wazon|vase", m - walec(D / 2, 12, 140, n=64) - walec(D / 2, 126, 131, r2=D / 2 + 3, n=64))]


@dom(1009, "Wazon 15 cm ze skręconych fal. Zwykły wydruk przecieka, więc na wodę włóż do środka szklankę albo użyj na suche kwiaty.", "A 15 cm vase of twisted waves. Prints tend to leak, so use a glass inside for water or keep it for dried flowers.", kam=(-60, 18), tyl=False)
def wazon_fale():
    f = lambda d: fala(36 - d, 4.2, 9, 180)
    c = []
    n = 60
    h = 150.0
    def b(d, z0):
        o = Manifold()
        L = []
        for i in range(n):
            z, z2 = h * i / n, h * (i + 1) / n
            k = lambda u: 1 + .22 * np.sin(u / h * np.pi * 1.25 + .2) - .18 * (u / h) ** 3
            g = f(d)
            q = affinity.scale(affinity.rotate(g, z * .5, origin=(0, 0)), k(z), k(z), origin=(0, 0))
            L.append(skret(q, z2 - z + .02, (z2 - z) * .5, k(z2) / k(z), .9).translate((0, 0, z)))
        return Manifold.batch_boolean(L, OpType.Add)
    a = b(0, 0) - (b(1.8, 0) ^ klocek(-90, 90, -90, 90, 2.4, 200))
    return [("wazon|vase", a)]


@dom(1010, "Misa 17 cm z nakładających się listków z żyłkami.", "A 17 cm bowl of overlapping leaves with veins.", kam=(-60, 34), tyl=False)
def misa_listki():
    R_ = 88.0
    prof = lambda d: [(0, 0 + d), (30, 0 + d), (52, 9 + d * 1.1), (72, 28 + d * 1.2), (R_ + 2, 54 + d * 1.3)]
    m = Manifold()
    li = affinity.scale(P(0, 0, 1, 64), 44, 21).union(Polygon([(26, -16), (26, 16), (50, 0)]))
    li = gladko(affinity.translate(li, 40, 0), 1)
    L = []
    for i in range(12):
        g = affinity.rotate(affinity.scale(li, 1.0 if i % 2 else .9, 1, origin=(0, 0)), 30 * i, origin=(0, 0))
        d = 0.0
        sk = obrot(prof(0) + prof(1.7 + (0 if i % 2 else .9))[::-1], 128)
        w = sk ^ prism(g, -5, 90)
        zy = unary_union([LineString([(0, 0), (84, 0)]).buffer(.7)] + [LineString([(20 + 11 * k, 0), (31 + 11 * k, s * 14)]).buffer(.55) for k in range(5) for s in (-1, 1)]).intersection(li.buffer(-2))
        zy = affinity.rotate(zy, 30 * i, origin=(0, 0))
        L.append(w - (prism(zy, -5, 90) ^ (obrot(prof(1.2 + (0 if i % 2 else .9)) + prof(9)[::-1], 96))))
    L.append(walec(34, 0, 2.4, n=96))
    return [("misa|bowl", glowna(Manifold.batch_boolean(L, OpType.Add)))]


@dom(1011, "Pięć stopni na świeczki LED 38 mm (`D`), każdy 1,6 cm wyżej." + LED[0], "Five steps for 38 mm LED tea lights (`D`), each 1.6 cm higher." + LED[1], kam=(-62, 24), zmiany=LEKKI)
def swiecznik():
    D = 38.6
    m = Manifold()
    for i in range(5):
        x = 40 * i - 80
        h = 14 + 16 * i
        q = Polygon([(27.6 * np.cos(a), 27.6 * np.sin(a)) for a in np.radians(range(0, 360, 60))])
        m += fazowany(gladko(affinity.translate(q, x, 11 * (-1) ** i), .4), 0, h, 1.2)
    for i in range(5):
        x, h = 40 * i - 80, 14 + 16 * i
        m -= walec(D / 2, h - 11, h + 1, x, 11 * (-1) ** i, n=64)
    return [("swiecznik|holder", m)]


@dom(1012, "Osiem chorągiewek 7 cm w czterech wzorach, z tunelem na sznurek.", "Eight 7 cm flags in four patterns with a channel for string.", kam=(-80, 42), tyl=False)
def girlanda():
    g = Polygon([(-34, 60), (34, 60), (0, 0)])
    W = [unary_union([P(x, y, 3.6) for x, y in ((-18, 50), (0, 50), (18, 50), (-9, 36), (9, 36), (0, 22))]), affinity.translate(symbol("★", 30), 0, 40), affinity.translate(symbol("♥", 26), 0, 38), siatka(g, 12, 3, 1.2, 5)]
    out = []
    for i in range(8):
        w = W[i % 4]
        if i % 4 in (1, 2):
            c = w.centroid
            w = affinity.translate(w, -c.x, 40 - c.y)
        m = prism(gladko(g.difference(w), .4), 0, 1.6) + suma(bok(gladko(box(57, 0, 64, 5.4), 1).difference(P(60.4, 2.7, 1.5, 12)), x, x + 14) for x in (-31, 17))
        out.append((f"choragiewka_{i + 1:02d}|flag_{i + 1:02d}", glowna(m)))
    return out, rowno([m for _, m in out], 76, 4, 74)


@dom(1013, "Koło 18 cm z siatką i trzy piórka na sznurkach.", "An 18 cm hoop with a web and three feathers on strings.", kam=(-86, 30), tyl=False)
def lapacz():
    r = 74.0
    n = 12
    L = [P(0, 0, r, 160).difference(P(0, 0, r - 6, 160))]
    pr = r - 4
    k = 0.0
    while pr > 12:
        p = [(pr * np.cos(2 * np.pi * (i + k) / n), pr * np.sin(2 * np.pi * (i + k) / n)) for i in range(n)]
        nx = pr * .80
        q = [(nx * np.cos(2 * np.pi * (i + k + .5) / n), nx * np.sin(2 * np.pi * (i + k + .5) / n)) for i in range(n)]
        L += [LineString([p[i], q[i], p[(i + 1) % n]]).buffer(.75) for i in range(n)]
        pr, k = nx, k + .5
    L += [P(0, 0, pr + .8, 48).difference(P(0, 0, pr - 1.4, 48))]
    g = unary_union(L).union(P(0, r + 5, 6)).difference(P(0, r + 6, 2.6)).union(unary_union([P(x, -np.sqrt((r + 2) ** 2 - x * x), 4.6) for x in (-40, 0, 40)])).difference(unary_union([P(x, -np.sqrt((r + 3) ** 2 - x * x), 1.7) for x in (-40, 0, 40)]))
    m = prism(g, 0, 3)
    pi = affinity.scale(P(0, -30, 1, 64), 9, 30).difference(unary_union([Polygon([(s * 1.2, -20 - 9 * i), (s * 12, -14 - 9 * i), (s * 12, -15.6 - 9 * i)]) for i in range(4) for s in (-1, 1)])).union(box(-.9, -66, .9, 4)).union(P(0, 5, 3.6)).difference(P(0, 5.6, 1.6))
    p = prism(gladko(pi, .3), 0, 1.6)
    return [("kolo|hoop", m)] + wiele("piorko|feather", p, 3), m + suma(p.translate((x, -np.sqrt((r + 3) ** 2 - x * x) - 22 - (12 if x == 0 else 0), 0)) for x in (-40, 0, 40))


@dom(1014, "Sześć rurek od 9 do 14 cm, talerzyk i serce, które w nie stuka. Plastik klekocze cicho, więc sąsiedzi nie zwariują.", "Six tubes from 9 to 14 cm, a disc and a heart that taps them. Plastic clatters softly, so the neighbours stay sane.", kam=(-60, 12), tyl=False, zmiany=ZM)
def dzwonek():
    t = fazowany(P(0, 0, 38, 96), 0, 5, 1) - suma(walec(1.3, -1, 9, 28 * np.cos(q) + d * np.sin(q), 28 * np.sin(q) - d * np.cos(q), n=12) for q in np.radians(range(0, 360, 60)) for d in (-3, 3)) - walec(1.4, -1, 9) - suma(walec(1.4, -1, 9, 12 * np.cos(q), 12 * np.sin(q), n=12) for q in np.radians((30, 150, 270)))
    ru = []
    for i in range(6):
        h = 90 + 10 * i
        ru.append(walec(6, 0, h, n=40) - walec(4.4, -1, h + 1, n=40) - walec(1.3, -20, 20, n=8).rotate((90, 0, 0)).translate((0, 0, h - 7)))
    b = fazowany(P(0, 0, 15, 64), 0, 6, 1.4) - walec(1.4, -1, 9, n=12)
    he = sr(symbol("♥", 44))
    h = profil(gladko(he.union(P(0, 21, 5)), 1).difference(P(0, 21.6, 1.7)), 3, .6)
    w = t.translate((0, 0, 230)) + suma(m.translate((28 * np.cos(q), 28 * np.sin(q), 215 - (90 + 10 * i))) + suma(walec(.5, 206, 231, 28 * np.cos(q) + d * np.sin(q) * .6, 28 * np.sin(q) - d * np.cos(q) * .6, n=6) for d in (-3, 3)) for i, (m, q) in enumerate(zip(ru, np.radians(range(0, 360, 60))))) + b.translate((0, 0, 140)) + walec(.5, 48, 231, n=6) + h.rotate((90, 0, 0)).translate((0, 1.5, 26))
    return [("talerzyk|disc", t)] + [(f"rurka_{i + 1}|tube_{i + 1}", m) for i, m in enumerate(ru)] + [("bijak|clapper", b), ("serce|heart", h)], w


@dom(1015, "Dwa ramiona 20 cm w krzyż i osiem planet na nitkach, Saturn ma pierścień.", "Two crossed 20 cm arms and eight planets on threads, with a ringed Saturn.", kam=(-60, 10), tyl=False, zmiany=LEKKI)
def mobil():
    ra = prism(gladko(box(-104, -5, 104, 5), 4), 0, 4)
    H = (-98, -56, 56, 98)
    dz = suma(walec(1.2, -1, 9, x, 0, n=12) for x in H) + walec(1.4, -1, 9, n=12)
    A = ra - dz - klocek(-5.1, 5.1, -9, 9, 2, 9)
    B = ra - dz - klocek(-5.1, 5.1, -9, 9, 2, 9)
    RP = (6, 9, 10, 7.4, 21, 17, 13.4, 13)
    pl = []
    for i, r in enumerate(RP):
        m = Manifold.sphere(r, 64).translate((0, 0, r * .92)).trim_by_plane((0, 0, 1), 0) - walec(1.1, -1, 60, n=10)
        if i == 4:
            m -= suma(obrot([(20.2, z), (30, z), (30, z + 1.4), (18, z + 1.4)], 64) for z in (13, 19, 25)) - Manifold.sphere(20.4, 64).translate((0, 0, r * .92))
        pl.append(m)
    n = ("merkury|mercury", "wenus|venus", "ziemia|earth", "mars|mars", "jowisz|jupiter", "saturn|saturn", "uran|uranus", "neptun|neptune")
    ri = prism(P(0, 0, 30, 96).difference(P(0, 0, 17.3, 96)).difference(P(0, 0, 24.4, 96).difference(P(0, 0, 23.4, 96))).union(box(20, -1, 28, 1)).union(box(-28, -1, -20, 1)), 0, 1.4)
    w = A.translate((0, 0, 200)) + B.rotate((0, 0, 90)).mirror((0, 0, 1)).translate((0, 0, 206))
    for i, (m, r) in enumerate(zip(pl, RP)):
        x = H[i % 4]
        p = (x, 0) if i < 4 else (0, x)
        z = (150, 110, 130, 90, 70, 60, 120, 40)[i]
        w += m.translate((*p, z)) + walec(.4, z + r, 201, *p, n=6)
        if i == 5:
            w += ri.translate((0, 0, -.7)).rotate((18, 0, 0)).translate((*p, z + r * .92))
    return [("ramie_1|arm_1", A), ("ramie_2|arm_2", B)] + [(a, m) for a, m in zip(n, pl)] + [("pierscien_saturna|saturn_ring", ri)], w


@dom(1016, "Sierp 18 cm z kraterami. Z tyłu rowek na pasek LED z USB (5 V), światło odbija się od ściany.", "An 18 cm crescent with craters. A groove at the back takes a USB (5 V) LED strip that glows on the wall.", kam=(-85, 24), zmiany=LEKKI)
def ksiezyc():
    g = gladko(P(0, 0, 90, 200).difference(P(38, 12, 74, 200)), 1.4)
    m = prism(g, 0, 12) + Manifold.batch_hull([prism(P(0, 0, 90, 128), 11.9, 12), prism(P(0, 0, 60, 96), 20, 20.1)]) ^ prism(g.buffer(-2), 0, 60)
    m = prism(g, 0, 12) + (Manifold.batch_hull([prism(P(-8, 0, 84, 128), 11.9, 12), prism(P(-24, 0, 44, 96), 19, 19.1)]) ^ prism(g.buffer(-2.4), 11, 60))
    q = np.random.default_rng(5)
    L = []
    while len(L) < 17:
        a, d, r = q.uniform(np.radians(75), np.radians(300)), q.uniform(20, 84), q.uniform(3, 10)
        x, y = d * np.cos(a), d * np.sin(a)
        if g.buffer(-r - 1.6).contains(Point(x, y)) and all(np.hypot(x - u, y - v) > r + s_ + 1 for u, v, s_ in L):
            L.append((x, y, r))
    for x, y, r in L:
        kol = m.trim_by_plane((0, 0, 1), 10)
        z = 19.1 if np.hypot(x + 24, y) < 44 else max(12, 19.1 - (np.hypot(x + 24, y) - 44) * .12)
        m -= Manifold.sphere(r * 1.4, 32).translate((x, y, z + r * .95))
    m -= prism(g.buffer(-5).difference(g.buffer(-16)), -1, 4) - Manifold()
    return [("ksiezyc|moon", glowna(m.rotate((180, 0, 0)).translate((0, 0, 0))).rotate((180, 0, 0)))], glowna(m).rotate((90, 0, 0)).translate((0, 0, 90))


@dom(1017, "Siedem faz na jednej listwie 23 cm, od sierpa przez pełnię do sierpa.", "Seven phases on one 23 cm bar, from crescent through full moon and back.", kam=(-86, 30), tyl=False)
def fazy():
    m = prism(gladko(box(-115, -2, 115, 2), 1), 0, 2.4)
    RR = (10, 12.4, 15, 18, 15, 12.4, 10)
    x = -115 + 10
    for i, r in enumerate(RR):
        f = (i - 3) / 3.6                                                  # -: przybywa, +: ubywa
        p = P(0, 0, r, 96)
        el = affinity.scale(P(0, 0, 1, 96), r * abs(1 - 2 * abs(f)), r)
        pol = box(0, -r, r, r) if f < 0 else box(-r, -r, 0, r)
        if i == 3:
            j = p
        elif abs(f) > .5:
            j = p.intersection(pol).difference(el)
        else:
            j = p.intersection(pol).union(el)
        c = prism(p.difference(p.buffer(-1.2)), 0, 2.4) + prism(gladko(j, .2), 0, 3.4)
        kr = unary_union([P(r * a, r * b, r * d, 20) for a, b, d in ((.3, .3, .16), (-.35, .1, .2), (.1, -.45, .13), (-.1, .55, .1), (.55, -.15, .1))])
        c -= prism(kr, 2.6, 9)
        m += c.translate((x, 0, 0))
        if i < 6:
            x += r + RR[i + 1] + 3.4
    m = glowna(m)
    b = m.bounding_box()
    return [("fazy|phases", m.translate((-(b[0] + b[3]) / 2, 0, 0)))]


@dom(1018, "Trzy plany gór 15 cm w rowkach podstawy. Postaw przed lampką, a każdy rzuci inny cień.", "Three 15 cm mountain layers in a grooved base. Put it in front of a lamp and each casts its own shadow.", kam=(-72, 18), tyl=False)
def gory_warstwy():
    q = np.random.default_rng(3)
    def gr(h, n, s_):
        x = np.linspace(-75, 75, 2 ** n + 1)
        y = np.zeros(len(x))
        k = len(x) - 1
        y[0], y[-1] = h * .45, h * .5
        amp = h * .5
        st_ = k
        while st_ > 1:
            for i in range(st_ // 2, k, st_):
                y[i] = (y[i - st_ // 2] + y[i + st_ // 2]) / 2 + s_.uniform(-.5, 1) * amp
            amp *= .52
            st_ //= 2
        return Polygon([(-75, 0)] + list(zip(x, np.maximum(y, 8))) + [(75, 0)])
    G = [gr(h, 5, np.random.default_rng(z)) for h, z in ((36, 3), (58, 8), (80, 14))]
    G[0] = G[0].union(unary_union([affinity.translate(swierk(h), x, np.interp(x, *np.array(G[0].exterior.coords[1:-2]).T) - 3) for x, h in ((-62, 20), (-51, 15), (-40, 23), (22, 18), (35, 25), (47, 17), (60, 21))]))
    G[2] = G[2]
    out = [(f"plan_{i + 1}|layer_{i + 1}", prism(gladko(g, .2), 0, 2.4)) for i, g in enumerate(G)]
    b = fazowany(R(158, 48, 6), 0, 9, 1.2) - suma(klocek(-75.2, 75.2, y - 1.26, y + 1.26, 2, 20) for y in (-14, 0, 14))
    return out + [("podstawa|base", b)], b + suma(m.transform(XZ).translate((0, y + 1.2, 2)) for (_, m), y in zip(out, (-14, 0, 14)))


@dom(1019, "Ramka 11 x 8 cm i cztery warstwy drzew, każda za poprzednią, z jeleniem w środku.", "An 11 x 8 cm frame with four layers of trees one behind another and a deer in the middle.", kam=(-76, 16), zmiany=LEKKI)
def las_ramka():
    A, B, k = 102.0, 72.0, .66
    r = prism(R(A + 14, B + 14, 5), 0, 44) - prism(R(A - 8, B - 8, 2), -1, 99) - prism(box(-A / 2, -B / 2, A / 2, B / 2), 3, 99)
    q = np.random.default_rng(12)
    out = []
    for i in range(4):
        g = [box(-A / 2, -B / 2, A / 2, -B / 2 + k * (14 + 6 * i))]
        for x in np.linspace(-A / 2 + 5, A / 2 - 5, 5 + i):
            if i < 3 and abs(x) < k * (26 - 5 * i):
                continue
            h = min(B - k * (16 + 3 * i), k * (q.uniform(70, 100) - 6 * i))
            g.append(affinity.translate(swierk(h, .40, 4 - (i > 1)), x, -B / 2 + k * (8 + 6 * i)))
        if i == 1:
            g.append(affinity.translate(nad(jelen(32)), 1, -B / 2 + 11))
        if i == 3:
            g = [box(-A / 2, -B / 2, A / 2, B / 2).difference(P(8, 12, 12))]
        g.append(box(-A / 2, -B / 2, -A / 2 + 5, B / 2))
        g.append(box(A / 2 - 5, -B / 2, A / 2, B / 2))
        w = prism(unary_union(g).intersection(box(-A / 2 + .25, -B / 2 + .25, A / 2 - .25, B / 2 - .25)), 0, 1.6)
        ds = suma(klocek(min(s * (A / 2 - 5), s * (A / 2 - .4)), max(s * (A / 2 - 5), s * (A / 2 - .4)), y - 6, y + 6, 1.5, 9.6) for s in (-1, 1) for y in (-26, 26))
        out.append((f"warstwa_{i + 1}|layer_{i + 1}", glowna(w + (ds if i else Manifold()))))
    w = r
    for i, (_, m) in enumerate(out):
        w += m.translate((0, 0, 3 + 9.7 * i))
    return [("ramka|frame", r)] + out, w.transform(np.array([[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, B / 2 + 7]], float))


@dom(1020, "Liść 19 cm: tylko nerwy, bez blaszki. Grubość 1,2 mm.", "A 19 cm leaf made of veins only, 1.2 mm thick.", kam=(-84, 42), tyl=False)
def szkielet_liscia():
    t = np.linspace(0, 1, 60)
    w = 48 * np.sin(np.pi * t ** .82) ** .9
    ob = Polygon(np.r_[np.c_[-80 + 160 * t, w], np.c_[-80 + 160 * t, -w][::-1]]).buffer(0)
    L = [ob.difference(ob.buffer(-1.3)), Polygon([(-108, -1.8), (-108, 1.8), (80, .5), (80, -.5)])]
    q = np.random.default_rng(6)
    gal = []
    for i in range(11):
        x = -72 + 13 * i
        for s in (-1, 1):
            p = [(x + 2 * (s > 0), 0)]
            for k in range(1, 9):
                p.append((x + 2 * (s > 0) + 5.2 * k + .28 * k * k, s * 7 * k))
            l = LineString(p)
            gal.append((l, s))
            L.append(l.buffer(.62).intersection(ob))
    for i in range(len(gal)):
        l, s = gal[i]
        for d in np.arange(6, 60, 6.4):
            a = l.interpolate(d)
            if ob.contains(a):
                e = Point(a.x + 13.4 + q.uniform(-2, 2), a.y - s * q.uniform(0, 4))
                L.append(LineString([(a.x, a.y), (e.x, e.y)]).buffer(.45).intersection(ob))
    return [("lisc|leaf", glowna(prism(unary_union(L), 0, 1.2)))]


@dom(1021, "Pętla 16 cm, skręcona o sto dwadzieścia stopni. Trzy płaty przechodzą jeden w drugi.", "A 16 cm loop twisted by a hundred and twenty degrees. Three lobes flow into each other.", kam=(-60, 16), tyl=False, zmiany=ZM)
def wstega():
    t = np.linspace(0, 2 * np.pi, 181)[:-1]
    r = 27 + 13 * np.cos(3 * t)
    g = Polygon(np.c_[r * np.cos(t), r * np.sin(t)])
    p = g.difference(g.buffer(-3.2))
    m = skret(p, 150, 120, .72, .7)
    b = prism(gladko(g.buffer(5), 4), 0, 5)
    return [("rzezba|sculpture", b + m.translate((0, 0, 4.9)))]


@dom(1022, "Czaszka 11 cm z dużych trójkątów. W środku jest miejsce na świeczkę LED 38 mm." + LED[0], "An 11 cm skull made of large triangles, with room for a 38 mm LED tea light inside." + LED[1], kam=(-72, 16), zmiany=LEKKI)
def czaszka():
    # x w bok, przod w -y
    c = Manifold.batch_hull([kula(0, 14, 66, 40, 50, 41, n=12), walec(20, 0, .1, 0, 10, n=12)]) + Manifold.hull_points(np.array([(s * a, b, z) for s in (-1, 1) for a, b, z in ((33, -22, 62), (38, -8, 48), (30, -30, 40), (17, -38, 22), (15, -34, 0), (20, 0, 0), (24, 4, 26), (12, -42, 44), (26, -28, 72))], float))
    m = c.trim_by_plane((0, 0, 1), 0)
    ok = lambda s: Manifold.hull_points(np.array([(s * a, b, z) for b, k in ((-70, 1.25), (-14, .55)) for a, z in ((17 + 11 * k, 50), (17 + 6 * k, 50 + 11 * k), (17 - 6 * k, 50 + 9 * k), (17 - 10 * k, 50 - 2 * k), (17 - 3 * k, 50 - 10 * k), (17 + 8 * k, 50 - 8 * k))], float))
    m -= ok(1) + ok(-1) + Manifold.hull_points(np.array([(0, -70, 42), (-6, -70, 27), (6, -70, 27), (0, -24, 38), (-3, -24, 30), (3, -24, 30)], float))
    m -= suma(klocek(x - .7, x + .7, -60, -32, 3, 16) for x in (-10, -5, 0, 5, 10)) + klocek(-13, 13, -60, -35, 9, 10.4)
    wn = Manifold.batch_hull([walec(21, -1, 0, 0, 6, n=48), walec(21, 20, 21, 0, 8, n=48), kula(0, 14, 66, 34, 43, 35, n=12) ^ klocek(-99, 99, -99, 99, 50, 82), walec(3, 102, 102.1, 0, 14, n=12)])
    return [("czaszka|skull", podparte(glowna(m - wn)))]


@dom(1023, "Popiersie 14 cm: głowa kota na postumencie, z tabliczką MIAU.", "A 14 cm bust: a cat's head on a plinth with a MEOW plaque.", kam=(-66, 14), zmiany=LEKKI)
def popiersie(en=False):
    p = fazowany(R(56, 56, 1), 0, 7, 1) + fazowany(R(46, 46, 1), 6.9, 12, .8) + klocek(-20, 20, -20, 20, 11.9, 40) + Manifold.batch_hull([klocek(-20, 20, -20, 20, 37, 37.1), klocek(-24, 24, -24, 24, 41.9, 42)]) + klocek(-24, 24, -24, 24, 41.9, 46)
    p -= przod(N("MEOW" if en else "MIAU", 9, 32, 0, 24), -30, -19.2)
    sz = Manifold.batch_hull([walec(17, 45.9, 46, n=64), kula(0, 1, 72, 13, 12, 6)]) + Manifold.batch_hull([kula(-15, 1, 54, 7, 9, 7), kula(15, 1, 54, 7, 9, 7), klocek(-20, 20, -10, 12, 45.9, 46)])
    g = kula(0, 0, 90, 25, 21, 20, n=64)
    us = suma(Manifold.batch_hull([kula(s * 12, 1, 101, 9, 5, 5, n=24), kula(s * 20, 2, 124, 1.4, n=12)]) - Manifold.batch_hull([kula(s * 13, -5, 103, 5, 3, 3, n=16), kula(s * 19, -2.4, 118, 1, n=10)]) for s in (-1, 1))
    m = p + sz + g + us + suma(kula(s * 5, -18.4, 83, 7, 5, 5.4, n=32) for s in (-1, 1)) + Manifold.batch_hull([kula(0, -17.6, 82, 10, 4, 5, n=24), klocek(-4, 4, -11, -10, 66, 67)]) + Manifold.batch_hull([kula(-2.6, -22.6, 88, 1.5, n=12), kula(2.6, -22.6, 88, 1.5, n=12), kula(0, -23, 85, 1.2, n=12)])
    m += suma(kula(s * 10, -17, 94, 5.4, 3.4, 4.4, n=32) for s in (-1, 1)) - suma(kula(s * 10.4, -21.6, 94, 2.2, 3, 3.4, n=20) for s in (-1, 1))
    # wstazka z dzwoneczkiem na szyi
    m += obrot([(12.4, 0), (15.4, 1.6), (15.4, 4), (12.4, 5.6)], 48).scale((1.06, 1, 1)).translate((0, 1, 66)) + Manifold.batch_hull([kula(0, -14.6, 66.6, 4, n=24), klocek(-1, 1, -12, -11, 57, 58)])
    return [("popiersie|bust", podparte(glowna(m)))]


@dom(1024, "Dwanaście znaczników na taśmę dwustronną: cztery duże i osiem małych. Pasują do mechanizmu z długimi wskazówkami, środek zegara wyznaczysz szablonem 16 cm.", "Twelve markers for double-sided tape: four large and eight small. They suit a movement with long hands; a 16 cm template helps you find the centre.", kam=(-80, 40), tyl=False)
def zegar_zn():
    d = Manifold.batch_hull([prism(gladko(box(-6, -26, 6, 26), .5), 0, 2), prism(box(-.6, -20, .6, 20), 8, 8.1)])
    m = Manifold.batch_hull([prism(gladko(box(-3.4, -15, 3.4, 15), .5), 0, 2), prism(box(-.4, -11, .4, 11), 5.6, 5.7)])
    s_ = prism(P(0, 0, 80, 160).difference(P(0, 0, 77, 160)).union(unary_union([affinity.rotate(box(-80, -1.6, 80, 1.6), 30 * i, origin=(0, 0)) for i in range(6)])).difference(P(0, 0, 4)), 0, 1.2)
    w = suma((d if i % 3 == 0 else m).translate((0, 150, 0)).rotate((0, 0, 30 * i)) for i in range(12)) + s_
    return wiele("duzy|large", d, 4) + wiele("maly|small", m, 8) + [("szablon|template", s_)], w


@dom(1025, "Kaktus 11 cm w doniczce. Kaktus wchodzi w doniczkę na sześciokątnym czopie. Kolce są tępe, a podlewania nie wymaga.", "An 11 cm cactus in a pot. The cactus sits in the pot on a hexagonal peg. The spines are blunt and it needs no watering.", kam=(-60, 18), tyl=False, zmiany=LEKKI)
def kaktus():
    def slup(r, h, n=10):
        L = [prism(affinity.scale(fala(1.0, .09, n, 120), r * f, r * f, origin=(0, 0)), z, z2) for z, z2, f in [(0, h, .98)]]
        k = Manifold()
        zz = np.linspace(0, 1, 7)
        gl = [(h + r * np.sin(a) * .9, max(np.cos(a), .06)) for a in np.linspace(0, np.pi / 2, 8)]
        for (z0, f0), (z1, f1) in zip(gl, gl[1:]):
            k += skret(affinity.scale(fala(1.0, .09, n, 120), r * .98 * f0, r * .98 * f0, origin=(0, 0)), z1 - z0 + .02, 0.0, f1 / f0, .9).translate((0, 0, z0))
        kol = suma(Manifold.batch_hull([kula(r * .98, 0, z, 1.0, n=8), kula(r * 1.0 + 3.0, 0, z + 2.4, .45, n=6)]).rotate((0, 0, 360 / n * i + (18 if j % 2 else 0) * 0)) for i in range(n) for j, z in enumerate(np.arange(6, h, 9)))
        return L[0] + k + kol
    g = slup(17, 58).translate((0, 0, 0))
    ra = suma((slup(8, 20, 8).translate((s * 27, 0, z)) + Manifold.batch_hull([kula(s * 27, 0, z + 3, 9, n=24), kula(s * 9, 0, z - 20, 7, n=24)])) for s, z in ((-1, 34), (1, 26)))
    kw = suma(Manifold.batch_hull([kula(0, 0, 72, 2, n=10), kula(8 * np.cos(q), 8 * np.sin(q), 79, 3, 3, 1.2, n=12)]) for q in np.linspace(0, 2 * np.pi, 7)[:-1])
    c = (g + ra + kw).trim_by_plane((0, 0, 1), 0) - walec(12.15, -1, 8, n=6) - Manifold.batch_hull([walec(12.15, 7.9, 8, n=6), walec(1, 18, 18.1, n=6)])
    d = obrot([(0, 0), (22, 0), (28, 30.6), (31, 34), (31, 42), (28, 42), (27, 35), (0, 35)], 64) - prism(Polygon([(12.15 * np.cos(q), 12.15 * np.sin(q)) for q in np.radians(range(0, 360, 60))]), 26.5, 60)
    q = np.random.default_rng(1)
    d += suma(kula(r * np.cos(a), r * np.sin(a), 35, s_, s_, 1.8, n=8) for r, a, s_ in zip(q.uniform(15, 25, 40), q.uniform(0, 6.28, 40), q.uniform(1.4, 2.8, 40))) - prism(Polygon([(12.15 * np.cos(q), 12.15 * np.sin(q)) for q in np.radians(range(0, 360, 60))]), 26.5, 60)
    return [("kaktus|cactus", c), ("doniczka|pot", d), ("czop|peg", fazowany(Polygon([(12 * np.cos(q), 12 * np.sin(q)) for q in np.radians(range(0, 360, 60))]), 0, 15.4, .6))], c.translate((0, 0, 35)) + d


# ---------- swieta ----------
@dom(1026, "Sześć połówek bombki 6,5 cm, każda z innym wzorem. Składasz dowolne dwie i masz trzy bombki.", "Six halves of a 6.5 cm bauble, each with its own pattern. Join any two to get three baubles.", kam=(-60, 24), tyl=False)
def bombki():
    r = 32.0
    sf = (Manifold.sphere(r, 96) - Manifold.sphere(r - 2.0, 96)).trim_by_plane((0, 0, 1), 0) - walec(13.3, 20, 60, n=96)
    ra = obrot([(r - 3.2, 0), (r, 0), (r, 3), (r - 2, 4.4), (r - 3.2, 3)], 96)
    top = obrot([(13.2, 26.9), (14.6, 28.4), (4.4, 38), (4.4, 41), (1.6, 41), (1.6, 38)], 96)   # szpic jak cebula: sufit kuli drukuje sie bez podpor
    dz = []
    kr = lambda e, a, k: None
    ot = lambda r_, n: walec(r_, 20, 60, n=n)
    W = []
    W.append(suma(ot(5.2, 6).rotate((0, 90 - e, 0)).rotate((0, 0, a + d)) for e, st_, d in ((20, 30, 0), (44, 40, 20)) for a in range(0, 360, st_)))
    W.append(suma(prism(Polygon([(-2.6, 7), (2.6, 7), (7, 25), (0, 30), (-7, 25)]), 0, 60).rotate((0, 0, 36 * i)) for i in range(10)))
    W.append(suma(prism(symbol_st(5.4), 20, 60).rotate((0, 90 - e, 0)).rotate((0, 0, a + d)) for e, st_, d in ((22, 36, 0), (50, 60, 18)) for a in range(0, 360, st_)))
    W.append(suma((klocek(8, 60, -1.7, 1.7, 5, 27)).rotate((0, 0, 20 * i)) for i in range(18)) - walec(15, 0, 60, n=32))
    W.append(suma(ot(4.8, 4).rotate((0, 90 - e, 0)).rotate((0, 0, a + d)) for e, st_, d in ((20, 30, 0), (42, 36, 15), (60, 60, 0)) for a in range(0, 360, st_)))
    q = np.random.default_rng(3)
    dz5 = []
    while len(dz5) < 30:
        e, a, k = q.uniform(14, 62), q.uniform(0, 360), q.uniform(1.8, 4.4)
        v = np.array([np.cos(np.radians(e)) * np.cos(np.radians(a)), np.cos(np.radians(e)) * np.sin(np.radians(a)), np.sin(np.radians(e))]) * r
        if all(np.linalg.norm(v - u) > k + g + 1.7 for u, g in dz5):
            dz5.append((v, k))
    W.append(suma(ot(k, 24).rotate((0, np.degrees(np.arccos(v[2] / r)), 0)).rotate((0, 0, np.degrees(np.arctan2(v[1], v[0])))) for v, k in dz5))
    out = []
    zc = 3
    for i, w in enumerate(W):
        m = (sf - w) + ra + top
        # polaczenie: co druga czesc rantu wystaje, wiec kazda polowka pasuje do kazdej
        zab = suma((obrot([(r - 3.1, -3), (r - 1.65, -3), (r - 1.65, 3), (r - 3.1, 3)], 96) ^ prism(Polygon([(0, 0), (80 * np.cos(.40), 80 * np.sin(.40)), (80, 0)]), -9, 9)).rotate((0, 0, 60 * k)) for k in range(6))
        gn = suma((obrot([(r - 3.4, -1), (r - 1.45, -1), (r - 1.45, 3.2), (r - 3.4, 4.6)], 96) ^ prism(Polygon([(0, 0), (80, 0), (80 * np.cos(.46), 80 * np.sin(.46))]), -9, 9)).rotate((0, 0, 60 * k + 30 - 1.7 - 26.4 * 0)) for k in range(6))
        m = m - gn
        out.append((f"polowka_{i + 1}|half_{i + 1}", podparte(glowna(m))))
    w = suma((out[2 * i][1] + out[2 * i + 1][1].rotate((180, 0, 0)).translate((0, 0, -.1))).translate((74 * i, 0, 41)) for i in range(3))
    return out, w


def symbol_st(r, n=5, k=.45):
    return Polygon([((r if i % 2 == 0 else r * k) * np.cos(np.pi / n * i), (r if i % 2 == 0 else r * k) * np.sin(np.pi / n * i)) for i in range(2 * n)])


@dom(1027, "Gwiazda 11 cm z dwóch płaskich części na krzyż i tulejka na czubek 6-14 mm.", "An 11 cm star of two flat crossed parts with a sleeve for a 6 to 14 mm treetop.", kam=(-60, 14), tyl=False, zmiany=ZM)
def gwiazda_cz():
    g = affinity.rotate(symbol_st(57, 8, .42), 90, origin=(0, 0))
    g = gladko(g.difference(affinity.rotate(symbol_st(31, 8, .42), 90, origin=(0, 0))).union(P(0, 0, 13)).union(box(-3.4, -57, 3.4, 57)), .5)
    nz = gladko(Polygon([(-9, -68), (9, -68), (6, -38), (-6, -38)]), .5)
    A = prism(g.union(nz).difference(box(-1.56, -90, 1.56, 0)), 0, 3)
    B = prism(g.union(nz).difference(box(-1.56, 0, 1.56, 80)), 0, 3)
    t = walec(12.6, 0, 50, n=48) - walec(3.6, 14, 51, r2=8.4, n=48) - (klocek(-9.15, 9.15, -1.56, 1.56, -1, 11) + klocek(-1.56, 1.56, -9.15, 9.15, -1, 11))
    w = A.transform(XZ).translate((0, 1.5, 0)) + B.transform(WY).translate((-1.5, 0, 0)) + t.rotate((180, 0, 0)).translate((0, 0, -57.2))
    return [("czesc_1|part_1", A), ("czesc_2|part_2", B), ("tulejka|sleeve", t)], w.translate((0, 0, 108))


@dom(1028, "Trzy foremki: ściana szczytowa, bok i dach. Z sześciu pierników stawiasz domek 10 cm. Myj ręcznie zaraz po użyciu.", "Three cutters: gable wall, side and roof. Six gingerbreads make a 10 cm house. Hand-wash right after use.", kam=(-62, 34), tyl=False)
def foremki():
    G = [("szczyt|gable", Polygon([(-40, 0), (40, 0), (40, 45), (0, 88), (-40, 45)]), box(-9, 0, 9, 26)), ("bok|side", box(-50, 0, 50, 45), unary_union([box(-32, 16, -16, 32), box(16, 16, 32, 32)])), ("dach|roof", box(-58, 0, 58, 66), None)]
    out = []
    for n, g, d in G:
        m = prism(g.buffer(3.4, join_style=1).difference(g), 0, 2.4) + prism(g.buffer(1.0, join_style=1).difference(g), 0, 14)
        if d is not None:
            m += prism(d.difference(d.buffer(-1.0)), 0, 13) + prism(unary_union([box(-60, d.centroid.y - 3, 60, d.centroid.y + 3).intersection(g.buffer(1))] + ([box(-3, 20, 3, 90).intersection(g.buffer(1))] if "szczyt" in n else [])).difference(d.buffer(-1)), 0, 2.4)
        out.append((n, m))
    return out, out[0][1] + out[1][1].translate((120, 0, 0)) + out[2][1].translate((60, 104, 0))


@dom(1029, "Trzydzieści haczyków 4 cm. Mały koniec zaciska się na uszku bombki.", "Thirty 4 cm hooks. The small end grips the bauble's loop.", kam=(-70, 44), tyl=False, zmiany=ZM)
def haczyki_b():
    g = krzywa2([(9, 8), (5, 15), (-3, 14), (-5, 6), (0, -2), (3, -9), (0, -15), (-5, -14), (-5.4, -9), (-1.4, -8)], 90).buffer(1.1, 8)
    return wiele("haczyk|hook", prism(g, 0, 2.2), 30), rowno([prism(g, 0, 2.2)] * 30, 22, 10, 40)


@dom(1030, "Osiem zawieszek 6 cm: bombka, gwiazda, choinka i dzwonek, z gładkim polem na imię markerem.", "Eight 6 cm tags: bauble, star, tree and bell, with a plain field for a name in marker.", kam=(-75, 44), tyl=False)
def zaw_prez(en=False):
    T = "FOR" if en else "DLA"
    K = [P(0, 0, 25).union(box(-5, 22, 5, 30)), symbol_st(34, 5, .56).buffer(1), affinity.translate(swierk(66, .72), 0, -34), unary_union([Polygon([(-9, 24), (9, 24), (15, 0), (24, -16), (-24, -16), (-15, 0)]), P(0, -18, 6), P(0, 24, 7)])]
    K[1] = affinity.rotate(K[1], 90, origin=(0, 0))
    out = []
    for i in range(8):
        g = gladko(K[i % 4], 1.4)
        y = g.bounds[3]
        g = g.union(P(0, y + 1.6, 5)).difference(P(0, y + 2.4, 2.4))
        po = affinity.translate(R(30, 9, 2), 0, -8 if i % 4 != 2 else -14)
        m = profil(g, 3, .4) - prism(po, 2.3, 9) - prism(N(T, 6, 16, 0, 4 if i % 4 != 2 else 0), 2.3, 9)
        out.append((f"zawieszka_{i + 1}|tag_{i + 1}", m))
    return out, rowno([m for _, m in out], 62, 4, 78)


@dom(1031, "Ścianka 19 x 13 cm i 24 szufladki 27 mm z numerami, na cukierki i małe rzeczy.", "A 19 x 13 cm wall with 24 numbered 27 mm drawers for sweets and small gifts.", kam=(-68, 20), tyl=False, zmiany={**TYL, "wall_loops": "2"})
def adwent():
    p, d = 30.0, 34.0
    A, B = 6 * p + 2, 4 * p + 2
    m = prism(R(A, B, 3), 0, d + 1.6) - prism(unary_union([affinity.translate(R(28.4, 28.4, 1), (i - 2.5) * p, (j - 1.5) * p) for i in range(6) for j in range(4)]), 1.4, 99)
    m -= prism(unary_union([P((i - 2.5) * p, (j - 1.5) * p, 8, 6) for i in range(6) for j in range(4)]), -1, 9)
    out = []
    q = np.random.default_rng(24).permutation(24)
    for k in range(24):
        s_ = klocek(-13.9, 13.9, -13.9, 13.9, 0, 1.6) + klocek(-13.9, 13.9, -13.9, -12.5, 0, 33) + klocek(-13.9, -12.7, -13.9, 4, 0, 33) + klocek(12.7, 13.9, -13.9, 4, 0, 33) + klocek(-13.9, 13.9, -13.9, 4, 31.8, 33)
        s_ = klocek(-13.9, 13.9, -13.9, 13.9, 0, 33) - klocek(-12.7, 12.7, -12.5, 20, 1.6, 40)
        n = prism(affinity.scale(N(str(k + 1), 12, 18, 0, 2), -1, 1, origin=(0, 0)), -1, .8) + prism(affinity.translate(R(10, 3, 1.4), 0, -9.6), -1, 1.0)
        out.append((f"szufladka_{k + 1:02d}|drawer_{k + 1:02d}", s_ - n))
    w = m.rotate((90, 0, 0)).translate((0, d + 1.6, B / 2))
    w = m.transform(np.array([[1, 0, 0, 0], [0, 0, -1, d + 1.6], [0, 1, 0, B / 2]], float))
    for k, z in enumerate(q):
        i, j = z % 6, z // 6
        w += out[k][1].transform(np.array([[-1, 0, 0, (i - 2.5) * p], [0, 0, 1, 1.2 - (14 if k in (4, 13) else 0)], [0, 1, 0, B / 2 + (j - 1.5) * p]], float))
    return [("scianka|wall", m)] + out, w


@dom(1032, "Komin 7 cm i Mikołaj na drążku: ciągniesz w górę, puszczasz i chowa się w kominie.", "A 7 cm chimney with Santa on a stick: push him up, let go and he drops back in.", kam=(-62, 20), tyl=False, zmiany=LEKKI)
def komin():
    k = klocek(-24, 24, -20, 20, 0, 62) + klocek(-27, 27, -23, 23, 56, 66) + Manifold.batch_hull([klocek(-24, 24, -20, 20, 53, 53.1), klocek(-27, 27, -23, 23, 56, 56.1)]) - klocek(-19.6, 19.6, -15.6, 15.6, 4, 99) - walec(5.4, -1, 9, n=8)
    ce = suma(przod(box(x + (6 if (j % 2) else 0) - .5, 1 + 7 * j, x + (6 if (j % 2) else 0) + .5, 8 + 7 * j), s * 20 - 1, s * 20 + 1) for j in range(7) for x in range(-18, 22, 12) for s in (-1, 1)) + suma(klocek(-30, 30, -20.7, 20.7, 7.6 + 7 * j, 8.4 + 7 * j) - klocek(-23.3, 23.3, -19.3, 19.3, 0, 99) for j in range(7))
    k -= ce
    b = kula(0, 0, 14, 17.6, 14, 15) + kula(0, 0, 33, 12.4, 12, 12) + Manifold.batch_hull([walec(13.2, 38, 40, n=40), kula(4, 0, 57, 3, n=16)]) + obrot([(9, 37), (14.6, 37), (15.4, 39.4), (14.6, 42), (9, 42)], 48) + kula(6.4, 0, 60, 4, n=20)
    b += Manifold.batch_hull([kula(-6, -8, 29, 6, 5, 5, n=20), kula(6, -8, 29, 6, 5, 5, n=20), kula(0, -11.4, 17, 4, 3, 4, n=16)]) + kula(0, -12.4, 32.4, 2.6, n=16) + suma(kula(s * 4.6, -11, 35.6, 1.5, n=12) for s in (-1, 1)) + obrot([(12, 8), (18.4, 9.4), (18.4, 13), (12, 14.4)], 48).scale((1, .8, 1)) + klocek(-4, 4, -16.4, -12, 7.4, 15)
    b = b.trim_by_plane((0, 0, 1), 0) - walec(5.05, -1, 12, n=8)
    d = drazek(64, 4.95)
    return [("komin|chimney", k), ("mikolaj|santa", b), ("drazek|stick", d)], k.translate((0, 0, 24)) + b.translate((0, 0, 24 + 44)) + d.rotate((0, 90, 0)).translate((-4.6, 0, 80))


@dom(1033, "Renifer 15 cm z pięciu płaskich części na wcisk.", "A 15 cm reindeer made of five flat push-fit parts.", kam=(-58, 18), tyl=False)
def renifer():
    t = 3.0
    c = gladko(unary_union([box(-44, 40, 34, 66), Polygon([(20, 50), (38, 50), (56, 96), (40, 98)]), Polygon([(36, 88), (74, 84), (74, 94), (56, 106), (38, 104)]), Polygon([(-44, 60), (-54, 68), (-50, 56)])]), 2.4)
    dz = unary_union([box(x - t / 2 - .06, 39, x + t / 2 + .06, 53) for x in (-32, 22)] + [box(46 - t / 2 - .06, 95, 46 + t / 2 + .06, 120)])
    C = prism(c.difference(dz), 0, t) - prism(P(58, 97, 1.8), 2.2, 9) + prism(P(72, 89, 4), 0, t + 2)
    n = gladko(unary_union([box(-19, 40, 19, 62), box(-19, 0, -10, 50), box(10, 0, 19, 50)]), 1.6).difference(box(-t / 2 - .06, 52.8, t / 2 + .06, 70))
    Nn = prism(n, 0, t)
    ro = unary_union([box(-8, 0, 8, 10)] + [krzywa2([(s * 4, 6), (s * 22, 18), (s * 34, 40)], 20).buffer(2.4) for s in (-1, 1)] + [LineString([(s * 20, 17), (s * 16, 34)]).buffer(2.1) for s in (-1, 1)] + [LineString([(s * 29, 27), (s * 42, 30)]).buffer(2.1) for s in (-1, 1)])
    Rr = prism(gladko(ro, 1).difference(box(-t / 2 - .06, -1, t / 2 + .06, 5)), 0, t)
    us = prism(gladko(unary_union([box(-4, 0, 4, 6)] + [Polygon([(s * 3, 1), (s * 20, 6), (s * 14, 9), (s * 3, 6)]) for s in (-1, 1)]), .8).difference(box(-t / 2 - .06, -1, t / 2 + .06, 3)), 0, t)
    w = C.transform(XZ).translate((0, t / 2, 0)) + suma(Nn.transform(WY).translate((x - t / 2, 0, 0)) for x in (-32, 22)) + Rr.transform(WY).translate((46 - t / 2, 0, 95.2))
    return [("cialo|body", C)] + wiele("nogi|legs", Nn, 2) + [("rogi|antlers", Rr)], w


@dom(1034, "Stajenka 14 cm i pięć postaci z obrysów w rowkach podstawy. Po świętach wszystko leży płasko w kopercie.", "A 14 cm stable and five silhouettes in a grooved base. After the holidays it all packs flat.", kam=(-68, 20), tyl=False)
def szopka():
    b = fazowany(R(150, 76, 8), 0, 7, 1.2) - klocek(-66.1, 66.1, 26 - 1.56, 26 + 1.56, 2, 20)
    st_ = unary_union([Polygon([(-76, 0), (-76, 66), (0, 118), (76, 66), (76, 0)])]).difference(gladko(Polygon([(-60, 6), (-60, 58), (0, 98), (60, 58), (60, 6)]), 3)).union(affinity.translate(affinity.rotate(symbol_st(12, 5), 90, origin=(0, 0)), 0, 124)).union(box(-3, 110, 3, 120)).union(Polygon([(-82, 60), (-86, 66), (0, 124), (86, 66), (82, 60), (0, 114)]))
    gl = lambda x, y, r: P(x, y, r)
    ma = unary_union([gladko(Polygon([(-15, 0), (15, 0), (9, 34), (-5, 36)]), 2), gl(3, 40, 7.4), Polygon([(8, 22), (20, 14), (18, 10), (6, 14)])])
    jo = unary_union([gladko(Polygon([(-12, 0), (12, 0), (8, 44), (-8, 44)]), 2), gl(0, 50, 7.4), LineString([(-13, 0), (-13, 50), (-18, 55), (-20, 50)]).buffer(1.6), Polygon([(-8, 34), (-14, 30), (-12, 27), (-4, 28)])])
    zl = unary_union([Polygon([(-15, 0), (-11, 0), (6, 14), (3, 17)]), Polygon([(15, 0), (11, 0), (-6, 14), (-3, 17)]), gladko(Polygon([(-18, 12), (18, 12), (14, 20), (-14, 20)]), 1), affinity.scale(P(2, 21, 1), 11, 4), gl(-9, 23, 4.6)])
    ow = unary_union([affinity.scale(P(0, 16, 1), 14, 9), gl(14, 23, 5.4), Polygon([(16, 24), (22, 20), (18, 18)])] + [box(x, 0, x + 3, 12) for x in (-10, -4, 4, 8)])
    pa = unary_union([gladko(Polygon([(-11, 0), (11, 0), (7, 38), (-7, 38)]), 2), gl(0, 44, 6.8), LineString([(13, 0), (13, 52)]).buffer(1.4), krzywa2([(13, 52), (14, 60), (20, 60), (20, 54)], 20).buffer(1.4), Polygon([(5, 30), (13, 26), (13, 22), (4, 24)])])
    F_ = [("maria|mary", ma, -30, 4), ("jozef|joseph", jo, 28, 6), ("zlobek|manger", zl, 0, -10), ("owca|sheep", ow, -42, -24), ("pasterz|shepherd", pa, 50, -20)]
    out, w = [("podstawa|base", None)], None
    fig = []
    for n, g, x, y in F_:
        g = gladko(g.union(box(g.bounds[0] + 2, 0, g.bounds[2] - 2, 3)), .3)
        sz = min(24.0, g.bounds[2] - g.bounds[0] - 6)
        c = (g.bounds[0] + g.bounds[2]) / 2
        m = prism(g.union(box(c - sz / 2, -4.8, c + sz / 2, 1)), 0, 3)
        b -= klocek(x + c - sz / 2 - .12, x + c + sz / 2 + .12, y - 1.56, y + 1.56, 2, 20)
        fig.append((n, m, x, y))
    S_ = prism(gladko(affinity.scale(st_, .868, .868, origin=(0, 0)), .4).union(box(-66, -4.8, -54, 1)).union(box(54, -4.8, 66, 1)), 0, 3)
    w = b + S_.transform(XZ).translate((0, 27.5, 7)) + suma(m.transform(XZ).translate((x, y + 1.5, 7)) for _, m, x, y in fig)
    return [("podstawa|base", b), ("stajenka|stable", S_)] + [(n, m) for n, m, _, _ in fig], w


@dom(1035, "Choinka 18 cm z dwóch płaskich części na krzyż i podstawka. Na gałązkach są dziurki na małe ozdoby.", "An 18 cm tree of two crossed flat parts with a stand. The branches have holes for small ornaments.", kam=(-60, 16), tyl=False)
def choinka_krz():
    h, t = 172.0, 2.6
    q = lambda i: 52 - 9.4 * i
    ob = [(-5, 0), (-5, 14)]
    L = []
    for i in range(5):
        y = 14 + 28 * i
        L += [(-q(i), y), (-q(i) * .42, y + 28)]
    ob += L + [(0, h)] + [(-x, y) for x, y in L[::-1]] + [(5, 14), (5, 0)]
    g = gladko(Polygon(ob), 1.2)
    dz = unary_union([P(s * (q(i) - 5.6), 14 + 28 * i + 4.4, 1.5, 12) for i in range(5) for s in (-1, 1)])
    g = g.difference(dz).difference(unary_union([Polygon([(s * (q(i) * .3), 19 + 28 * i), (s * (q(i) - 13), 19 + 28 * i), (s * q(i) * .3, 19 + 28 * i + (q(i) - 13) * .5)]) for i in range(4) for s in (-1, 1)]))
    c = t / 2 + .07
    A, B = prism(g.difference(box(-c, -1, c, h / 2)), 0, t), prism(g.difference(box(-c, h / 2, c, h + 1)), 0, t)
    b = fazowany(P(0, 0, 30, 96), 0, 6, 1) - klocek(-5.1, 5.1, -c, c, 1.4, 9) - klocek(-c, c, -5.1, 5.1, 1.4, 9)
    gw = prism(affinity.rotate(symbol_st(12, 5), 90, origin=(0, 0)).buffer(.6).difference(box(-c, -20, c, -2)), 0, t)
    return [("czesc_1|part_1", A), ("czesc_2|part_2", B), ("podstawka|stand", b), ("gwiazdka|star", gw)], b + A.transform(XZ).translate((0, t / 2, 1.4)) + B.transform(WY).translate((-t / 2, 0, 1.4)) + gw.transform(XZ).translate((0, t / 2, h + 3))


@dom(1036, "Dwanaście klamerek z choinką na sznurek do 3 mm. Trzymają kartkę do 2 mm.", "Twelve pegs with a tree on them for string up to 3 mm. They hold cards up to 2 mm thick.", kam=(-70, 42), tyl=False, zmiany=ZM)
def kartki_sw():
    g = gladko(unary_union([box(-7, -22, 7, 6)]), 2).difference(box(-1.0, -30, 1.0, -8)).difference(P(0, -7.6, 1.8)).difference(Polygon([(-3.4, -23), (3.4, -23), (0, -17)]))
    m = profil(g.union(affinity.translate(swierk(30, .7, 3), 0, 0)), 5, .5)
    return wiele("klamerka|peg", m, 12), rowno([m] * 12, 32, 6, 64)


@dom(1037, "Trzy ażurowe skorupki z dwóch połówek na jajko 44 x 58 mm (`D`, `H`). Zmierz jajko, bo rozmiary L i M się różnią.", "Three openwork shells, each of two halves, for a 44 x 58 mm egg (`D`, `H`). Measure yours, sizes differ.", kam=(-60, 24), tyl=False)
def pisanki():
    D, H = 44.6, 58.6
    a, b = D / 2, H / 2
    sk = Manifold.sphere(1, 96).scale((a + 1.6, a + 1.6, b + 1.6)) - Manifold.sphere(1, 96).scale((a, a, b))
    ot = lambda k, e, az: k.rotate((0, 90 - e, 0)).rotate((0, 0, az))
    kr = lambda p: prism(p, 8, 60)
    W = [suma(ot(kr(P(0, 0, 4.6, 2)), e, z + d) for e, st_, d in ((22, 36, 0), (48, 45, 18)) for z in range(0, 360, st_)), suma(ot(kr(affinity.rotate(Polygon([(-5, -3), (0, -7), (5, -3), (0, 9)]), 90, origin=(0, 0))), 27, 45 * i) for i in range(8)) + suma(ot(kr(P(0, 0, 3, 24)), 58, 60 * i) for i in range(6)), suma(ot(kr(affinity.rotate(sr(symbol("♥", 11)), 90, origin=(0, 0))), 24, 45 * i) for i in range(8)) + suma(ot(kr(symbol_st(4.4)), 56, 72 * i) for i in range(5))]
    out = []
    for i, w in enumerate(W):
        for j, s in enumerate((1, -1)):
            p = (sk - w - walec(6.8, 0, 99, n=48)).trim_by_plane((0, 0, 1), 0) + obrot([(a + .0, 0), (a + 2.4, 0), (a + 2.4, 3), (a + 1.2, 5), (a + .0, 5)], 96) - Manifold.sphere(1, 96).scale((a, a, b))
            if s > 0:
                p += Manifold()
            # laczenie na trzy kolki
            for k in range(3):
                q = 120 * k
                uch = Manifold.batch_hull([walec(2.8, 0, 3, a + 3.4, 0, n=24), klocek(a + .4, a + 1.4, -4, 4, 0, 6)]) - Manifold.sphere(1, 96).scale((a, a, b))
                p += uch.rotate((0, 0, q))
                p -= walec(1.32, -1, 9, a + 3.7, 0, n=16).rotate((0, 0, q))
            out.append((f"pisanka_{i + 1}_{j + 1}|egg_{i + 1}_{j + 1}", podparte(glowna(p))))
    ko = walec(1.25, 0, 5.8, n=16)
    w = suma((out[2 * i][1] + out[2 * i + 1][1].mirror((0, 0, 1)).translate((0, 0, -.1))).translate((62 * i, 0, 31)) for i in range(3))
    return out + wiele("kolek|pin", ko, 9), w


@dom(1038, "Kurczak, królik i korona: trzy podstawki na jajko.", "A chick, a rabbit and a crown: three egg cups.", kam=(-60, 24), tyl=False)
def podst_jaj():
    ja = Manifold.sphere(1, 64).scale((21.6, 21.6, 28)).translate((0, 0, 34))
    cz = lambda: obrot([(0, 0), (19, 0), (17, 8), (23.4, 26), (0, 26)], 64) - ja
    k = cz() + suma(kap((s * 8, -16, 2.6), (s * 9, -27, 2), 3, 2.4, 16) for s in (-1, 1)) + suma(Manifold.batch_hull([kula(s * 21, 0, 20, 3, 8, 6, n=20), kula(s * 28, 5, 13, 1.6, 4, 2.4, n=12)]) for s in (-1, 1)) + Manifold.batch_hull([kula(-3.4, -21.6, 18, 2, n=12), kula(3.4, -21.6, 18, 2, n=12), kula(0, -29, 16, 1.2, n=10)]) + suma(kula(s * 7.4, -20.6, 21.4, 1.9, n=14) for s in (-1, 1))
    r = cz() + suma(przod(gladko(affinity.rotate(affinity.scale(P(0, 40, 1, 32), 5.6, 19), -s * 9, origin=(0, 22)), .5).intersection(box(-60, 22, 60, 80)), 14, 19).translate((s * 9, 0, 0)) for s in (-1, 1)) + suma(kap((s * 9, -14, 3), (s * 9, -24, 3), 4.6, 4, 16) for s in (-1, 1)) + kula(0, 21, 5.6, 6.4, n=24) + suma(kula(s * 7, -20.4, 20.6, 1.9, n=14) for s in (-1, 1)) + kula(0, -22, 17.4, 2.2, n=14) - ja
    c = walec(20, 0, 14, r2=23, n=70) + suma(Manifold.batch_hull([klocek(20.6, 23.4, -8.6, 8.6, 12, 13), klocek(24.4, 25.8, -.6, .6, 30, 31)]).rotate((0, 0, 360 / 7 * i)) + kula(25.4, 0, 31.4, 2, n=12).rotate((0, 0, 360 / 7 * i)) + kula(21.6, 0, 7, 1.8, n=12).rotate((0, 0, 360 / 7 * i)) for i in range(7)) - ja
    L = [("kurczak|chick", k), ("krolik|rabbit", r), ("korona|crown", c)]
    L = [(n, podparte(glowna(m.trim_by_plane((0, 0, 1), 0)))) for n, m in L]
    return L, rowno([m for _, m in L], 72, 3)


@dom(1039, "Zajączek 14 cm z koszykiem 7 cm na brzuchu, mieści garść czekoladek.", "A 14 cm bunny holding a 7 cm basket for a handful of chocolates.", kam=(-60, 22), zmiany=LEKKI)
def zajac():
    m = kula(0, 14, 34, 34, 28, 36) + kula(0, 4, 78, 25, 22, 21) + suma(Manifold.batch_hull([kula(s * 9, 8, 92, 7, 4, 5, n=24), kula(s * 15, 11, 122, 7.6, 4, 12, n=24)]) for s in (-1, 1)) + suma(kula(s * 24, -4, 7.4, 13, 22, 10) for s in (-1, 1)) + kula(0, 42, 8.4, 10, n=32)
    m += suma(kula(s * 5.4, -14, 71, 7.4, 6.4, 5.6, n=32) for s in (-1, 1)) + kula(0, -19.4, 76, 3, 2.4, 2.2, n=16) + suma(kula(s * 10.4, -13.6, 83, 2.8, n=20) for s in (-1, 1))
    k = Manifold.batch_hull([walec(27, 0, 1, 0, -34, n=64), walec(35, 47, 48, 0, -34, n=64)])
    pl = suma(walec(1.2, 0, 60, n=8).rotate((8.6, 0, 0)).translate((0, 0, 0)) for _ in ())
    kw = Manifold.batch_hull([walec(24.6, 2.4, 3, 0, -34, n=64), walec(32.6, 48, 48.1, 0, -34, n=64)]) + Manifold.batch_hull([walec(32.6, 48, 48.1, 0, -34, n=64), walec(12, 68, 68.1, 0, -34, n=64)])
    rz = suma(obrot([(20, z - 1.6), (28.6 + z * .17, z - 1.6), (29.8 + z * .17, z), (28.6 + z * .17, z + 1.6), (20, z + 1.6)], 64).translate((0, -34, 0)) for z in (8, 16, 24, 32, 40, 46.4))
    m += k + rz
    m += suma(kap((s * 27, 0, 50), (s * 32, -24, 52), 7.4, 6.4, 24) for s in (-1, 1))
    m -= kw
    m -= suma(Manifold.batch_hull([kula(s * 9.6, 2.6, 96, 3.4, 2, 3, n=16), kula(s * 15, 5.6, 121, 4, 2, 8, n=16)]) for s in (-1, 1))
    return [("zajaczek|bunny", podparte(glowna(m.trim_by_plane((0, 0, 1), 0))))]


@dom(1040, "Dynia 11 cm z wycięciem z przodu i cztery miny na wymianę, wsuwane od góry." + LED[0], "An 11 cm pumpkin with an opening at the front and four faces that slide in from above." + LED[1], kam=(-66, 20), zmiany=LEKKI)
def dynia():
    n = 10
    zb = lambda d: suma(kula(27 - 0 * d, 0, 44, 27 - d, 15.5 - d * .5, 42 - d, n=40).rotate((0, 0, 36 * i)) for i in range(n)) + walec(34 - d, 20, 68, n=48)
    m = (zb(0)).trim_by_plane((0, 0, 1), 6).trim_by_plane((0, 0, -1), -80)
    wn = Manifold.batch_hull([walec(30, 9, 10, n=64), walec(41, 34, 56, n=64), walec(26, 74, 75, n=64)]) + walec(20, 70, 99, n=64)
    m -= wn
    # szczelina na plytke z twarza: plaska, z przodu
    m += klocek(-37, 37, -47, -36, 6, 72)
    m -= klocek(-29, 29, -90, -20, 18, 99) + klocek(-33.2, 33.2, -45.1, -41.9, 14, 99)
    m -= klocek(-29, 29, -90, -20, 18, 99)
    m = glowna(m.trim_by_plane((0, 0, -1), -74)).translate((0, 0, -6))
    ok = box(-33, 0, 33, 56)
    oc = lambda s, y=36: Polygon([(s * 8, y), (s * 24, y), (s * 16, y + 12)])
    F_ = [unary_union([oc(-1), oc(1), Polygon([(-24, 22), (-16, 16), (-10, 18), (-10, 13), (-4, 11), (4, 11), (10, 13), (10, 18), (16, 16), (24, 22), (14, 6), (0, 3), (-14, 6)])]),
          unary_union([P(-14, 38, 7, 3), P(14, 38, 7, 3), P(0, 15, 9, 3)]),
          unary_union([Polygon([(-24, 46), (-6, 36), (-22, 34)]), Polygon([(24, 46), (6, 36), (22, 34)]), Polygon([(-22, 6)] + [(-22 + 4.9 * i, 20 if i % 2 else 12) for i in range(10)] + [(22, 6)])]),
          unary_union([krzywa2([(-22, 36), (-15, 43), (-8, 36)], 20).buffer(1.8), krzywa2([(8, 36), (15, 43), (22, 36)], 20).buffer(1.8), Polygon([(-16, 22), (16, 22), (10, 9), (0, 6), (-10, 9)]).difference(box(-4, 17, 3, 23))])]
    out = [(f"mina_{i + 1}|face_{i + 1}", prism(ok.difference(f), 0, 2.8)) for i, f in enumerate(F_)]
    po = fazowany(P(0, 0, 28, 64), 0, 4, 1) + walec(19.4, 3.9, 9, n=64)
    og = skret(affinity.scale(fala(9, 1.4, 6, 90), 1, 1), 22, 60, .7, .9)
    cz = walec(19.4, 0, 5, n=64) + Manifold.batch_hull([walec(19.4, 4.9, 5, n=64), walec(28, 13.4, 14, n=64)]) + walec(28, 13.9, 16, n=64) + og.translate((0, 0, 15.9))
    w = m + out[0][1].transform(XZ).translate((0, -42.1, 8.2)) + cz.translate((0, 0, 68 - 9))
    return [("dynia|pumpkin", m), ("ogonek|lid", cz)] + out, w


@dom(1041, "Dziesięć duszków 4 cm w dwóch pozach, każdy z dziurką na sznurek.", "Ten 4 cm ghosts in two poses, each with a hole for string.", kam=(-66, 26), tyl=False)
def duchy():
    out = []
    for i in range(10):
        a = i % 2
        m = obrot([(0, 0), (13, 0), (11.4, 8), (10.6, 22), (9.4, 28), (6, 33), (0, 35)], 48)
        m += suma(walec(3.6, 0, 9, 11.4 * np.cos(q), 11.4 * np.sin(q), r2=1.2, n=16) for q in np.linspace(0, 2 * np.pi, 9)[:-1])
        r = suma(kap((s * 9, -2, 18 if a else 15), (s * 16, -6, 25 if a else 19), 3.4, 2.2, 14) for s in (-1, 1))
        m += r - suma(kula(s * 3.6, -9.8, 25, 1.5, 2, 2.3, n=14) for s in (-1, 1)) - kula(0, -10.4, 19.4, 1.6 if a else 2.4, 2, 2.6 if a else 1.4, n=14)
        m -= suma(kula(s * 3.6, -9.8, 25, 1.5, 2, 2.3, n=14) for s in (-1, 1)) + kula(0, -10.4, 19.4, 1.6 if a else 2.4, 2, 2.6 if a else 1.4, n=14)
        m += przod(P(0, 36, 3.6).difference(P(0, 36.6, 1.7)), -1.4, 1.4)
        m -= Manifold.batch_hull([walec(9, -1, .1, n=32), kula(0, 0, 18, 7, 7, 10, n=24)])
        out.append((f"duch_{i + 1:02d}|ghost_{i + 1:02d}", glowna(m.trim_by_plane((0, 0, 1), 0))))
    return out, rowno([m for _, m in out], 38, 5, 44)


@dom(1042, "Dziewięć nietoperzy po 6, 9 i 12 cm, zgiętych w skrzydłach, na kawałek taśmy.", "Nine bats of 6, 9 and 12 cm with folded wings, for a bit of tape.", kam=(-74, 38), tyl=False)
def nietoperze():
    pol = [(0, 14), (3, 12), (5, 18), (7, 11), (16, 14), (30, 22), (50, 14), (44, 6), (40, -4), (33, 1), (26, -8), (19, -1), (11, -10), (5, -8), (0, -17)]
    g = Polygon(pol + [(-x, y) for x, y in pol[::-1][1:-1]])
    out = []
    for k, n in ((.6, 3), (.9, 3), (1.2, 3)):
        h = affinity.scale(gladko(g, .5), k, k, origin=(0, 0))
        m = prism(h, 0, 1.4) + prism(affinity.scale(gladko(affinity.scale(P(0, 1, 1), 5.4, 14), .1), k, k, origin=(0, 0)), 1.3, 3.0) + prism(affinity.scale(unary_union([LineString([(s * 5, 6), (s * 29, 18)]).buffer(1) for s in (-1, 1)] + [LineString([(s * 27, 17), (s * x, y)]).buffer(.7) for s in (-1, 1) for x, y in ((41, 1), (28, -3), (14, -3))]), k, k, origin=(0, 0)).intersection(h), 1.3, 2.2)
        out += [(f"nietoperz_{round(100 * k)}mm_{i + 1}|bat_{round(100 * k)}mm_{i + 1}", m) for i in range(n)]
    w = suma(m.translate((x, y, 0)) for (_, m), (x, y) in zip(out, ((-90, 80), (-20, 100), (60, 90), (-80, 20), (30, 40), (110, 40), (-70, -50), (60, -30), (170, 90))))
    return out, w


@dom(1043, "Medalion 6 cm: wieczko obraca się na nicie, w środku jest miejsce na złożony liścik 4 x 4 cm.", "A 6 cm locket: the lid turns on a rivet and there's room for a folded 4 x 4 cm note.", kam=(-68, 38), tyl=False, zmiany=ZM)
def serce_otw():
    g = sr(symbol("♥", 62))
    g = gladko(g, 1.6)
    x0, y0, x1, y1 = g.bounds
    yk = y0 + 9
    b = fazowany(g, 0, 11, .8) - prism(gladko(g.buffer(-3), 1).difference(P(0, yk, 7)), 1.8, 20) - walec(3.1, -1, 20, 0, yk, n=32)
    v = fazowany(g, 0, 2.8, .8) - walec(3.1, -1, 20, 0, yk, n=32) + prism(gladko(g.buffer(-12), 1).difference(gladko(g.buffer(-14), 1)), 2.7, 3.4) + walec(0.1, 0, .1)
    n = walec(5.4, 0, 1.4, n=32) + walec(2.9, 1.3, 15.4, n=32) + walec(2.9, 14.4, 15.2, r2=3.5, n=32) + walec(3.5, 15.2, 16.4, r2=2.7, n=32) - klocek(-.6, .6, -9, 9, 8, 30)
    b -= walec(5.7, -1, 1.6, 0, yk, n=32)
    return [("spod|base", b), ("wieczko|lid", v), ("nit|rivet", n)], b + (v.translate((0, -yk, 0)).rotate((0, 0, 48)).translate((0, yk, 11.1))) + n.translate((0, yk, .1))


@dom(1044, "Róża 18 cm: trzy warstwy płatków, kielich i łodyga z liściem. Warstwy nasuwasz jedną w drugą.", "An 18 cm rose: three layers of petals, a calyx and a stem with a leaf. The layers slide into each other.", kam=(-60, 24), tyl=False)
def roza3d():
    def warstwa(n, r0, r1, h, faza, gr=1.2):
        L = []
        for i in range(n):
            a = 360 / n * i + faza
            pr = np.linspace(0, 1, 7)
            pk = [(r0 + (r1 - r0) * t ** .8, h * t) for t in pr]
            sk = obrot(pk + [(x + gr, z) for x, z in pk[::-1]], 72)
            w = gladko(affinity.scale(P(0, h * .5, 1, 48), r1 * np.pi / n * 1.25, h * .56), .2)
            kl = bok(w, 0, 99).rotate((0, 0, a))
            L.append((sk ^ kl).translate((.9 * (i % 2) * np.cos(np.radians(a)), .9 * (i % 2) * np.sin(np.radians(a)), 0)))
        return Manifold.batch_boolean(L, OpType.Add)
    d = lambda r: walec(r, 0, 2.4, n=48) - walec(3.1, -1, 9, n=8)
    W1 = glowna(warstwa(3, 6, 9.6, 27, 0) + walec(8, 0, 2.4, n=48) + skret(gladko(krzywa2([(0, 0), (3, 1), (3.4, 4), (-1, 5.4), (-4.6, 2), (-3.6, -3.4), (1, -5)], 40).buffer(.7), .1), 25, 60, .8).translate((0, 0, 0)))
    W1 = glowna(W1 - walec(3.1, -1, 2.0, n=8))
    W2 = glowna(warstwa(5, 12.4, 19, 27, 20) + d(14))
    W3 = glowna(warstwa(5, 20.4, 30, 26, 50) + d(22))
    sto = drazek(150, 3.0)
    ki = suma(Manifold.batch_hull([klocek(4, 5, -4.4, 4.4, 0, 1.6), klocek(19, 20, -.6, .6, 4.6, 5.6)]).rotate((0, 0, 72 * i)) for i in range(5)) + walec(7, 0, 9, r2=6, n=32) - walec(3.08, -1, 20, n=8)
    li = prism(gladko(unary_union([affinity.scale(P(28, 0, 1, 48), 19, 11), box(4, -1.4, 12, 1.4), P(0, 0, 6.2)]), .6).difference(P(0, 0, 3.08, 2)), 0, 2) - prism(unary_union([LineString([(10, 0), (45, 0)]).buffer(.5)] + [LineString([(16 + 7 * i, 0), (22 + 7 * i, s * 8)]).buffer(.4) for i in range(4) for s in (-1, 1)]), 1.3, 9)
    w = sto.rotate((0, -90, 0)).translate((2.8, 0, 75)) + li.rotate((0, 0, 20)).translate((0, 0, 66)) + ki.translate((0, 0, 136)) + W3.translate((0, 0, 142)) + W2.translate((0, 0, 145)) + W1.translate((0, 0, 148))
    return [("platki_1|petals_1", W1), ("platki_2|petals_2", W2), ("platki_3|petals_3", W3), ("kielich|calyx", ki), ("lodyga|stem", sto), ("lisc|leaf", li)], w


@dom(1045, "Topper 16 cm na dwóch patyczkach. Napis zmienisz w pliku (`T`). Patyczki owiń folią spożywczą, zanim wbijesz w tort.", "A 16 cm topper on two sticks. Change the text in the source (`T`). Wrap the sticks in cling film before they go into the cake.", kam=(-76, 20), tyl=False)
def topper(en=False):
    T = "HOORAY" if en else "STO LAT"
    g = nad(zmiesc(T, 40, 150)).buffer(1.2)
    b = g.bounds
    g = unary_union([affinity.translate(g, 0, 6), box(b[0], 0, b[2], 8)] + [Polygon([(x - 2, 4), (x + 2, 4), (x + 1.4, -72), (x, -78), (x - 1.4, -72)]) for x in (-46, 46)] + [box(b[0], b[3] / 2 + 5, b[2], b[3] / 2 + 7.4)])
    return [("topper|topper", glowna(prism(gladko(g, .3), 0, 2.4)))], glowna(prism(gladko(g, .3), 0, 2.4)).rotate((90, 0, 0)).translate((0, 0, 78))


@dom(1046, "Dziesięć cyfr 5 cm z otworem 5 mm na diodę z baterią i patyczkiem do tortu. Wydrukuj tylko potrzebne.", "Ten 5 cm digits with a 5 mm hole for a battery LED and a stick for the cake. Print only the ones you need.", kam=(-72, 26), tyl=False)
def cyfra_led():
    out = []
    for i in range(10):
        g = nad(napis(str(i), 44)).buffer(1.8)
        k = g.union(Polygon([(-3, 2), (3, 2), (1.6, -28), (0, -34), (-1.6, -28)]))
        m = prism(gladko(k, .4), 0, 1.6) + prism(g.difference(g.buffer(-1.8)), 1.5, 11)
        # otwor na diode od dolu, obok patyczka
        dol = max((x for x in np.arange(g.bounds[0] + 5, g.bounds[2] - 4, .5)), key=lambda x: (g.intersection(box(x - 3, 0, x + 3, 6)).area, -abs(x - 6)))
        m -= klocek(dol - 2.6, dol + 2.6, -2, 5, 3.4, 8.6)
        out.append((f"cyfra_{i}|digit_{i}", glowna(m)))
    return out, rowno([m for _, m in out], 42, 5, 88)


@dom(1047, "Skrytka 11 x 7 cm na banknoty. Dwa kołki wpadają w wieko i trzymają je same: puszczają tylko wtedy, gdy odwrócisz pudełko do góry nogami.", "An 11 x 7 cm box for banknotes. Two pins drop into the lid and lock it on their own: they only let go when you turn the box upside down.", kam=(-60, 32), tyl=False, zmiany=ZM)
def pieniadze():
    m, v = z_wiekiem(104, 64, 24)
    b = m.bounding_box()
    # wieko z grubsza czescia: kolki siedza w wieku i spadaja w dno sciany czolowej
    sc = klocek(-52.4, -40, -32.4, 32.4, 1, 24.6 - 1.2)
    m += sc - suma(walec(2.7, 20, 60, -46, y, n=24) for y in (-20, 20))
    m -= suma(walec(2.7, 20, 30, -46, y, n=24) for y in (-20, 20))
    vb = v.bounding_box()
    gora = suma(walec(5.4, vb[5] - .1, vb[5] + 13, -46 - 0, y, n=32) for y in (-20, 20))
    v2 = v + gora - suma(walec(2.7, vb[2] - 1, vb[5] + 11.4, -46, y, n=24) for y in (-20, 20))
    v2 = v2 + klocek(-51, -41, -20, 20, vb[5] - .1, vb[5] + 6) - suma(walec(2.7, vb[2] - 1, vb[5] + 11.4, -46, y, n=24) for y in (-20, 20))
    k = walec(2.4, 0, 9.6, n=24)
    return [("pudelko|box", m), ("wieko|lid", v2.rotate((0, 0, 0)))] + wiele("kolek|pin", k, 2), m + v2.translate((0, 0, 25.4))


@dom(1048, "Cztery paski po 18 cm z zębami i numerkami, łączone na zaczepy: obwód od 48 do 60 cm.", "Four 18 cm strips with points that hook together: 48 to 60 cm around.", kam=(-62, 26), tyl=False)
def korona_ur():
    L = 180.0
    g = unary_union([box(0, 0, L, 18)] + [Polygon([(36 * i, 17), (36 * i + 36, 17), (36 * i + 18, 52)]) for i in range(5)] + [P(36 * i + 18, 53, 4) for i in range(5)])
    g = g.difference(unary_union([affinity.translate(affinity.rotate(symbol_st(7, 5), 90, origin=(0, 0)), 36 * i + 18, 26) for i in range(5)])).difference(unary_union([box(6 + 9 * i, 4, 8.2 + 9 * i, 14) for i in range(4)]))
    m = prism(gladko(g, .4), 0, 1.2) + suma(klocek(L - 6 - 18 * k, L - 4.2 - 18 * k, 5, 13, 1.1, 3.0) for k in (0,))
    m += Manifold.batch_hull([klocek(L - 6, L - 4.2, 5, 13, 2.2, 2.3), klocek(L - 6, L - 2.8, 5, 13, 3.7, 3.8)])
    # widok: pasek zwiniety w okrag z krotkich odcinkow
    R0 = 4 * 150 / (2 * np.pi)
    w = []
    n = 48
    for q in range(4):
        for i in range(n):
            x0, x1 = 150 * i / n, 150 * (i + 1) / n
            w.append((m ^ klocek(x0, x1 + .3, -1, 90, -1, 9)).translate((-(x0 + x1) / 2, 0, 0)).transform(np.array([[1, 0, 0, 0], [0, 0, -1, 0], [0, 1, 0, 0]], float)).translate((0, -R0, 0)).rotate((0, 0, np.degrees((x0 + x1) / 2 / R0) + 90 * q)))
    return wiele("pasek|strip", m, 4), Manifold.batch_boolean(w, OpType.Add)


@dom(1049, "Tabliczka 12 x 8 cm z wymiennymi cyframi i słowami: dni, miesiąc, rok.", "A 12 x 8 cm board with swappable digits and words: days, month, year.", kam=(-72, 22), tyl=False)
def sto_dni(en=False):
    S_ = ("DAYS", "MONTH", "YEAR") if en else ("DNI", "MIESIĄC", "ROK")
    b = fazowany(R(146, 96, 6), 0, 5, .8) - prism(affinity.translate(R(118.4, 46.4, 2), 0, 16), 2.6, 9) - prism(affinity.translate(R(118.4, 26.4, 2), 0, -28), 2.6, 9)
    k = [(f"cyfra_{z}{q}|digit_{z}{q}", fazowany(R(39, 46, 2), 0, 2.4, .3) + prism(N(str(z), 34, 30), 2.3, 3.4)) for z, q in [(i, "") for i in range(10)] + [(0, "b")]]
    s_ = [(f"slowo_{i + 1}|word_{i + 1}", fazowany(R(118, 26, 2), 0, 2.4, .3) + prism(N(t, 15, 104), 2.3, 3.4)) for i, t in enumerate(S_)]
    st_ = prism(gladko(Polygon([(0, 0), (40, 0), (40, 4), (12, 34), (0, 34)]), 1), 0, 5)
    st_ = bok(gladko(unary_union([box(-14, 0, 30, 5), box(-2.4, 5, 0, 5.1)]), 1), -40, 40) - klocek(-60, 60, -5.2, 0 + .0, 1.6, 20)
    w = (b + k[1][1].translate((-39.4, 16, 2.7)) + k[0][1].translate((0, 16, 2.7)) + k[10][1].translate((39.4, 16, 2.7)) + s_[0][1].translate((0, -28, 2.7))).rotate((82, 0, 0)).translate((0, .4, 48 + 2.6)) + st_
    m_ = lambda q: q.scale((.84, .84, 1))
    st2 = bok(gladko(box(-14, 0, 26, 5), 1), -36, 36) - klocek(-60, 60, -5.2, 0, 1.6, 20)
    b, k, s_ = m_(b), [(n, m_(q)) for n, q in k], [(n, m_(q)) for n, q in s_]
    w = (b + k[1][1].translate((-33.1, 13.4, 2.7)) + k[0][1].translate((0, 13.4, 2.7)) + k[10][1].translate((33.1, 13.4, 2.7)) + s_[0][1].translate((0, -23.5, 2.7))).rotate((82, 0, 0)).translate((0, .4, 40.4 + 2.6)) + st2
    return [("tabliczka|board", b), ("stojak|stand", st2)] + k + s_, w


@dom(1050, "Medal 7 cm z gładkim polem 4 x 1,2 cm na powód i uchem na wstążkę 2,5 cm.", "A 7 cm medal with a plain 4 x 1.2 cm field for the reason and a slot for a 2.5 cm ribbon.", kam=(-78, 42), tyl=False)
def medal(en=False):
    T = "BEST PERSON" if en else "NAJLEPSZA OSOBA"
    g = fala(34, 1.4, 24, 240).union(affinity.translate(R(36, 14, 4), 0, 38)).difference(affinity.translate(R(27, 5, 2), 0, 40))
    m = fazowany(gladko(g, .5), 0, 4, .5) + prism(P(0, 0, 31.4).difference(P(0, 0, 29.6)), 3.9, 4.8) + prism(affinity.translate(affinity.rotate(symbol_st(12, 5), 90, origin=(0, 0)), 0, 12), 3.9, 5.2) + prism(N(T, 7, 50, 0, -6), 3.9, 4.8) + prism(affinity.translate(R(42, 13, 2).difference(R(39.4, 10.4, 1)), 0, -18), 3.9, 4.8)
    return wiele("medal|medal", m, 2), m + m.translate((80, 0, 0))
