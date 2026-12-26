"""Gry i lamiglowki: 851-903 (bez map)."""
from .podpieranie import podparte
from .domowe import *  # noqa: F403
from .salon import _kot

ZM = {**TYL, "wall_loops": "4"}
MOC = {**TYL, "wall_loops": "6", "sparse_infill_density": "25%"}
LEKKI = {**TYL, "wall_loops": "3", "sparse_infill_density": "8%"}
NIE = (" Na wydruku jeszcze niesprawdzone.", " Not yet tested on a real print.")
N = lambda t, h, w, x=0.0, y=0.0, k=0.0: przes(zmiesc(t, h, w), x, y, k)


def _szach(n, a, gr=3.6, r=4, brzeg=4.0):
    """Plansza n x n pol, co drugie pole obnizone o 0,8 mm."""
    w = n * a + 2 * brzeg
    m = fazowany(R(w, w, r), 0, gr, .5)
    pola = [((i - (n - 1) / 2) * a, (j - (n - 1) / 2) * a) for i in range(n) for j in range(n)]
    m -= prism(unary_union([affinity.translate(box(-a / 2 + .2, -a / 2 + .2, a / 2 - .2, a / 2 - .2), x, y) for k, (x, y) in enumerate(pola) if (k // n + k % n) % 2 == 0]), gr - .8, 9)
    return m, pola


def _krazek(r, h, znak=None, kant=0, paski=False):
    m = fazowany(P(0, 0, r, 48) if not kant else gladko(P(0, 0, r * 1.04, kant // 4), .3), 0, h, .5)
    if znak is not None:
        m -= prism(znak, h - .7, 9)
    if paski:
        m -= prism(unary_union([box(-r, y - .6, r, y + .6) for y in np.arange(-r, r, 2.6)]).intersection(P(0, 0, r - 1.4)), h - .7, 9)
    return m


@dom(851, "Plansza 15 cm i 24 pionki: gładkie i w paski. Na odwrocie każdy ma koronę, więc damkę po prostu odwracasz.", "A 15 cm board and 24 pieces, plain and striped. Each has a crown on the back: flip it to make a king.", kam=(-70, 40), tyl=False)
def warcaby():
    b, p = _szach(8, 18)
    kor = gladko(Polygon([(-4.6, -3.4), (4.6, -3.4), (5.4, 3.6), (2.4, .4), (0, 4.6), (-2.4, .4), (-5.4, 3.6)]), .3)
    f = lambda s: _krazek(7.4, 4.6, None, 0, s) - prism(kor, -1, .7) + (Manifold() if s else obrot([(4.4, 4.5), (5.8, 4.5), (5.8, 5.2), (4.4, 5.2)], 48))
    a, c = f(False), f(True)
    w = b + suma((a if k % 8 < 3 else c).translate((*p[k], 2.8)) for k in range(64) if (k // 8 + k % 8) % 2 == 0 and k % 8 in (0, 1, 2, 5, 6, 7))
    return [("plansza|board", b)] + wiele("pionek_gladki|piece_plain", a, 12) + wiele("pionek_paski|piece_striped", c, 12), w


@dom(852, "Plansza 15 cm z 24 polami i osiemnaście pionków: dziewięć okrągłych i dziewięć kwadratowych.", "A 15 cm board with 24 points and eighteen pieces: nine round and nine square.", kam=(-72, 44), tyl=False)
def mlynek():
    m = fazowany(R(152, 152, 6), 0, 4, .6)
    K = [62, 41, 20]
    l = unary_union([box(-k - .8, -k - .8, k + .8, k + .8).difference(box(-k + .8, -k + .8, k - .8, k - .8)) for k in K] + [box(20, -.8, 62, .8), box(-62, -.8, -20, .8), box(-.8, 20, .8, 62), box(-.8, -62, .8, -20)])
    p = [(x * k, y * k) for k in K for x in (-1, 0, 1) for y in (-1, 0, 1) if (x, y) != (0, 0)]
    m -= prism(l, 3.2, 9) + prism(unary_union([P(x, y, 5.4) for x, y in p]), 2.8, 9)
    a, b = _krazek(7.6, 5), fazowany(R(13.4, 13.4, 1.6), 0, 5, .5)
    return [("plansza|board", m)] + wiele("pionek_okragly|piece_round", a, 9) + wiele("pionek_kwadrat|piece_square", b, 9), m + suma((a if i % 2 else b).translate((*p[(5 * i) % 24], 2.8)) for i in range(11))


@dom(853, "Cztery piętra po 4 x 4 pola na dwunastu słupkach i 48 pionków. Wygrywa czwórka w dowolnym kierunku, też przez piętra.", "Four levels of 4 x 4 fields on twelve posts, with 48 pieces. Four in a row in any direction wins, also across levels.", kam=(-60, 22), tyl=False)
def trojwym():
    a, w = 18.0, 84.0
    g = R(w, w, 6)
    pola = [((i - 1.5) * a, (j - 1.5) * a) for i in range(4) for j in range(4)]
    R4 = [(sx * 37.4, sy * 37.4) for sx in (-1, 1) for sy in (-1, 1)]
    m = fazowany(g, 0, 4.4, .5) - prism(unary_union([P(x, y, 6.6) for x, y in pola]), 3.0, 9)
    dol = m - suma(walec(2.62, 1.2, 9, x, y, n=8) for x, y in R4)
    sr = m - suma(walec(2.62, -1, 9, x, y, n=8) for x, y in R4)
    s_ = walec(3.8, 0, 33, n=8) + walec(2.5, 32.9, 36.4, n=8) - walec(2.62, -1, 1.8, n=8)
    s_ = walec(3.8, 0, 32, n=8) + walec(2.5, 31.9, 35.0, n=8) - walec(2.75, -1, 1.6, n=8)
    p1, p2 = _krazek(6.0, 4, paski=False) - walec(2.6, -1, 9, n=24), fazowany(unary_union([affinity.rotate(R(11.6, 4, 1), 45 * k, origin=(0, 0)) for k in (1, 3)]), 0, 4, .4)
    H = 4.4 + 29.0
    wid = dol + suma(sr.translate((0, 0, H * i)) for i in (1, 2, 3)) + suma(walec(3.8, 4.3 + H * i, H * (i + 1) + .1, x, y, n=8) for x, y in R4 for i in range(3)) + suma((p1 if k % 3 else p2).translate((*pola[(7 * k) % 16], H * (k % 4) + 3)) for k in range(18))
    s_ = walec(3.8, 0, 29, n=8) + walec(2.5, 28.9, 35.0, n=8) - walec(2.75, -1, 1.9, n=8)
    return [("dol|bottom", dol)] + wiele("pietro|level", sr, 3) + wiele("slupek|post", s_, 12) + wiele("kolko|nought", p1, 24) + wiele("krzyzyk|cross", p2, 24), wid


@dom(854, "Szesnaście figur różni się wysokością, kształtem, dziurą i paskiem. Przeciwnik wybiera, co stawiasz. Plansza 13 cm.", "Sixteen pieces that differ in height, shape, hole and groove. Your opponent picks what you place. 13 cm board.", kam=(-65, 32), tyl=False)
def quarto():
    pola = [((i - 1.5) * 30, (j - 1.5) * 30) for i in range(4) for j in range(4)]
    m = fazowany(R(130, 130, 8), 0, 4, .6) - prism(unary_union([P(x, y, 13) for x, y in pola]), 3, 9)
    out = []
    for i in range(16):
        h, k, d, r = (42 if i & 1 else 25), i & 2, i & 4, i & 8
        g = P(0, 0, 9.4) if k else R(17, 17, 1.6)
        q = fazowany(g, 0, h, .8)
        if d:
            q -= walec(5.2, h - 7, h + 1, n=48)
        if r:
            q -= Manifold.batch_hull([prism(g.buffer(1), 9, 9.1), prism(g.buffer(1), 13, 13.1)]) - Manifold.batch_hull([prism(g, 9, 9.1), prism(g.buffer(-1.4), 10.4, 11.6), prism(g, 13, 13.1)]) - Manifold()
        out.append((f"figura_{i + 1:02d}|piece_{i + 1:02d}", q))
    for i, (n, q) in enumerate(out):
        if i & 8:
            g = P(0, 0, 9.4) if i & 2 else R(17, 17, 1.6)
            pas = prism(g.buffer(2), 9, 13) - (Manifold.batch_hull([prism(g, 8.9, 9), prism(g.buffer(-1.6), 10.8, 11)]) + Manifold.batch_hull([prism(g.buffer(-1.6), 11, 11.2), prism(g, 13, 13.1)]))
            out[i] = (n, (fazowany(g, 0, 42 if i & 1 else 25, .8) - (walec(5.2, (42 if i & 1 else 25) - 7, 60, n=48) if i & 4 else Manifold())) - pas)
    return [("plansza|board", m)] + out, m + suma(q.translate((*pola[(3 * i + 1) % 16], 3)) for i, (_, q) in enumerate(out[:9])) + suma(q.translate((86 + 26 * (i % 2), -40 + 26 * (i // 2), 0)) for i, (_, q) in enumerate(out[9:]))


@dom(855, "Plansza 9 x 9 sześciokątów i 70 pionków w dwóch kształtach. Łączysz swoje dwa boki, remisu nie ma.", "A 9 x 9 board of hexagons and 70 pieces in two shapes. Connect your two sides; there are no draws.", kam=(-75, 46), tyl=False)
def hex_gra():
    a = 16.6
    pola = [(a * (i + j / 2), a * .866 * j) for i in range(9) for j in range(9)]
    g = unary_union([affinity.translate(szesciokat(a / 2 + 2.6), x, y) for x, y in pola]).buffer(1).buffer(-1)
    m = prism(g, 0, 3.4) - prism(unary_union([affinity.translate(szesciokat(a / 2 - .6), x, y) for x, y in pola]), 2.4, 9)
    p1, p2 = _krazek(6.0, 4.4) - walec(2.8, 3.6, 9, n=32), fazowany(szesciokat(5.6), 0, 4.4, .5)
    wid = m + suma((p1 if (i * 7) % 3 else p2).translate((*pola[(13 * i + 5) % 81], 2.4)) for i in range(34))
    return [("plansza|board", m)] + wiele("pionek_okragly|piece_round", p1, 35) + wiele("pionek_szesc|piece_hex", p2, 35), wid


@dom(856, "Gwiazda 21 cm ze 121 otworami i sześćdziesiąt kołków w sześciu kształtach, po dziesięć na gracza.", "A 21 cm star with 121 holes and sixty pegs in six shapes, ten per player.", kam=(-72, 44), tyl=False)
def halma():
    a = 14.0
    P0 = set()
    for i in range(-12, 13):
        for j in range(-8, 9):
            x, y = a * (i + (j % 2) / 2), a * .866 * j
            for s in (-1, 1):
                v = [(4 * np.sqrt(3) * a * 1.0 * np.cos(q), 4 * np.sqrt(3) * a * np.sin(q)) for q in np.radians((90 * s, 90 * s + 120, 90 * s + 240))]
                if Polygon(v).buffer(.5).contains(Point(x, y)):
                    P0.add((round(x, 3), round(y, 3)))
    P0 = sorted(P0)
    assert len(P0) == 121, len(P0)
    gw = unary_union([Polygon([(4 * np.sqrt(3) * a * np.cos(q), 4 * np.sqrt(3) * a * np.sin(q)) for q in np.radians((90 * s, 90 * s + 120, 90 * s + 240))]) for s in (-1, 1)]).buffer(8)
    m = fazowany(gladko(gw, 2), 0, 6, .6) - suma(walec(2.4, 2, 9, x, y, n=16) for x, y in P0)
    K = [P(0, 0, 4.6), R(8, 8, .8), szesciokat(4.4), Polygon([(0, 5.6), (-5, -3.4), (5, -3.4)]), affinity.rotate(R(7.6, 7.6, .8), 45, origin=(0, 0)).difference(P(0, 0, 1.8)), P(0, 0, 4.6).difference(P(0, 0, 2.2))]
    N_ = [("kolo", "circle"), ("kwadrat", "square"), ("szesciokat", "hexagon"), ("trojkat", "triangle"), ("romb", "diamond"), ("pierscien", "ring")]
    out, wid = [], m
    for i, (k, n) in enumerate(zip(K, N_)):
        q = prism(gladko(k, .3), 0, 6) + walec(2.3, 5.9, 9.6, r2=2.1, n=16)
        if i > 3:
            q = prism(gladko(k, .2), 0, 5) + prism(k.union(P(0, 0, 3)), 4.0, 6) + walec(2.3, 5.9, 9.6, r2=2.1, n=16)
            q = prism(gladko(k, .2), 0, 1.2) + prism(k.union(P(0, 0, 3)), 1.1, 6) + walec(2.3, 5.9, 9.6, r2=2.1, n=16)
        out += [(f"{n[0]}_{j + 1}|{n[1]}_{j + 1}", q) for j in range(10)]
        d = np.radians(90 + 60 * i)
        rog = sorted(P0, key=lambda p: -(p[0] * np.cos(d) + p[1] * np.sin(d)))[:10]
        wid += suma(q.rotate((180, 0, 0)).translate((x, y, 12)) for x, y in rog)
    return [("plansza|board", m)] + out, wid


@dom(857, "Plansza 15 cm i 64 pionki: jedna strona gładka, druga w paski. Odwracasz te, które zamkniesz między swoimi.", "A 15 cm board and 64 discs: one side plain, the other striped. Flip the ones you trap between yours.", kam=(-70, 42), tyl=False)
def reversi():
    a = 18.0
    m = fazowany(R(152, 152, 4), 0, 3.4, .5) - prism(unary_union([box(-72, a * i - .4, 72, a * i + .4).union(box(a * i - .4, -72, a * i + .4, 72)) for i in range(-4, 5)]), 2.6, 9)
    p = _krazek(7.2, 3.6, paski=True)
    pola = [((i - 3.5) * a, (j - 3.5) * a) for i in range(8) for j in range(8)]
    wid = m + suma((p if (3 * k) % 5 > 1 else p.rotate((180, 0, 0)).translate((0, 0, 3.6))).translate((*pola[k], 3.4)) for k in range(64) if (k * k + 3 * k) % 7 > 2)
    return [("plansza|board", m)] + wiele("pionek|disc", p, 64), wid


@dom(858, "Dwie połówki 21 x 11 cm z rantem: do gry łączysz je klipsami, a na drogę zamykasz jedną na drugiej. Trzydzieści pionków i dwie kostki.", "Two 21 x 11 cm halves with a rim: clip them together to play, or close one on top of the other to travel. Thirty pieces and two dice.", kam=(-65, 40), tyl=False)
def backgammon():
    A, B = 200.0, 100.0
    m = fazowany(R(A, B, 4), 0, 9, .8) - prism(R(A - 4, B - 4, 2.4), 2, 20)
    t = []
    for i in range(12):
        x = -90 + 16.4 * i
        q = Polygon([(x - 7.4, 44), (x + 7.4, 44), (x, 6)])
        t.append(q if i % 2 else q.difference(gladko(q.buffer(-1.4), .1)))
    q = unary_union(t)
    m -= prism(q, 1.3, 2.1)
    kol = [(sx * 97.0, sy * 47.0) for sx in (-1, 1) for sy in (-1, 1)]
    k = profil(unary_union([box(-5, 0, 5, 1.8), Polygon([(-5, 0), (-5, 8), (-2.2, 8), (-2.2, 1.7)]), Polygon([(5, 0), (5, 8), (2.2, 8), (2.2, 1.7)])]), 24, .3)
    a, c = _krazek(6.2, 3.2), _krazek(6.2, 3.2, paski=True)
    d = fazowany(R(9, 9, 1.4), 0, 9, .8)
    for o, kk in (((0, 0, 0), [(0, 0)]), ((90, 0, 0), [(-2, 2), (2, -2)]), ((90, 0, 90), [(-2, 2), (0, 0), (2, -2)]), ((90, 0, 180), [(-2, -2), (-2, 2), (2, -2), (2, 2)]), ((90, 0, 270), [(-2, -2), (-2, 2), (2, -2), (2, 2), (0, 0)]), ((180, 0, 0), [(-2, y) for y in (-2.4, 0, 2.4)] + [(2, y) for y in (-2.4, 0, 2.4)])):
        d -= suma(walec(.85, 3.9, 9, x, y, n=12) for x, y in kk).rotate(o).translate((0, 0, 4.5))
    u = lambda x, y, g=0: (x, 40 - 13 * y + 0, 2)
    pion = suma(a.translate((-90 + 16.4 * i, 37 - 12.8 * j, 2)) for i, n in ((0, 2), (5, 3), (11, 3)) for j in range(n)) + suma(c.translate((-90 + 16.4 * i, 37 - 12.8 * j, 2)) for i, n in ((3, 3), (8, 2)) for j in range(n))
    wid = (m + pion) + (m + pion).rotate((0, 0, 180)).translate((0, -B - .4, 0)) + suma(k.transform(XZ).rotate((0, 0, 90)).translate((x, -B / 2, 11)).mirror((0, 0, 1)).translate((0, 0, 0)) for x in ()) + suma(d.translate((40 + 14 * i, -B / 2 - 40, 2)) for i in (0, 1))
    return wiele("polowa|half", m, 2) + wiele("klips|clip", k, 2) + wiele("pionek_gladki|piece_plain", a, 15) + wiele("pionek_paski|piece_striped", c, 15) + wiele("kostka|die", d, 2), wid


@dom(859, "Dwa kubki 6 x 8 cm. Próg w środku przewraca kostki, więc nie da się ich wysunąć ustawionych.", "Two 6 x 8 cm cups. The ridge inside tumbles the dice, so you can't slide them out preset.", kam=(-60, 26), tyl=False)
def kubki_kosci():
    m = obrot([(0, 0), (26, 0), (28, 2), (31, 80), (29, 80), (28.2, 70), (24.6, 66), (28.0, 62.4), (26.2, 3), (24, 2), (0, 2)], 96)
    m -= suma(prism(P(0, 0, 40).difference(P(0, 0, 27.8 + .035 * z)), z, z + 1.0) for z in ())
    return wiele("kubek|cup", m, 2), m + m.translate((76, 0, 0))


@dom(860, "Ośmiokąt 20 cm z rantem 25 mm. Wyłóż dno filcem, będzie ciszej.", "A 20 cm octagon with a 25 mm rim. Line it with felt to make it quieter.", kam=(-62, 34), tyl=False)
def taca_kosci():
    g = Polygon([(108 * np.cos(q), 108 * np.sin(q)) for q in np.radians(np.arange(22.5, 382, 45))])
    m = Manifold.batch_hull([prism(g.buffer(-8, join_style=2), 0, .1), prism(g, 25, 25.1)]) - Manifold.batch_hull([prism(g.buffer(-10, join_style=2), 2, 2.1), prism(g.buffer(-2, join_style=2), 25.1, 25.2)])
    m -= prism(unary_union([symbol("★", 40)]), 1.3, 9)
    return [("taca|tray", m)]


@dom(861, "Dwa miejsca na karty do 66 x 91 mm (`A`, `B`) z wycięciem na palec.", "Two bays for cards up to 66 x 91 mm (`A`, `B`) with a thumb notch.", kam=(-62, 34), tyl=False)
def talia():
    A, B = 67.0, 92.0
    m = fazowany(R(2 * A + 9, B + 6, 5), 0, 22, 1) - suma(prism(affinity.translate(R(A, B, 2), s * (A / 2 + 1.5), 0), 2, 40) for s in (-1, 1))
    m -= suma(przod(gladko(box(s * (A / 2 + 1.5) - 14, 2, s * (A / 2 + 1.5) + 14, 60), 5), -80, 80) + prism(affinity.translate(P(0, 0, 14), s * (A / 2 + 1.5), y), -1, 9) for s in (-1, 1) for y in (-B / 2, B / 2))
    return [("tacka|tray", m)]


@dom(862, "Na talię 57-64 x 88 mm (`A`, `B`) grubości 18 mm (`G`), wieczko na wcisk.", "For a deck of 57 to 64 x 88 mm cards (`A`, `B`), 18 mm thick (`G`), with a push-on lid.", kam=(-55, 24))
def pudelko_kart():
    A, B, G = 65.0, 89.5, 19.0
    t = 1.6
    d = klocek(0, A + 2 * t, 0, G + 2 * t, 0, 62) + klocek(t / 2 + .1, A + 1.5 * t - .1, t / 2 + .1, G + 1.5 * t - .1, 61.9, 78) - klocek(t, A + t, t, G + t, t, 200)
    d -= przod(P(A / 2 + t, 82, 14), -1, G / 2)
    w = klocek(0, A + 2 * t, 0, G + 2 * t, 0, B + 2 * t - 62) - klocek(t / 2, A + 1.5 * t, t / 2, G + 1.5 * t, B + 2 * t - 78 - .2, 200) - klocek(t, A + t, t, G + t, t, 200)
    w -= prism(affinity.translate(affinity.scale(symbol("♠", 14), -1, 1, origin=(0, 0)), A / 2 + t, G / 2 + t), -1, .8)
    return [("pudelko|box", d), ("wieczko|lid", w)], d + w.rotate((180, 0, 0)).translate((0, G + 2 * t, B + 2 * t + 14))


@dom(863, "Kładziesz po połowie talii na półki i kręcisz dwiema korbkami. Na każde kółko załóż gumkę recepturkę, to ona ciągnie karty. Karty do 64 mm szerokości." + NIE[0], "Put half a deck on each shelf and turn the two cranks. Put a rubber band on each wheel, it pulls the cards. For cards up to 64 mm wide." + NIE[1], kam=(-55, 26), zmiany=ZM)
def tasownica():
    W = 66.0
    k = gladko(Polygon([(-96, 0), (96, 0), (96, 30), (88, 62), (40, 48), (36, 6), (-36, 6), (-40, 48), (-88, 62), (-96, 30)]), 2)
    s_ = prism(k.difference(unary_union([P(s * 56, 34, 4.3) for s in (-1, 1)])), 0, 4)
    m = s_.transform(XZ).translate((0, W / 2 + 4, 0)) + s_.transform(XZ).translate((0, -W / 2, 0)) + klocek(-96, 96, -W / 2 - 1, W / 2 + 1, 0, 2.4)
    for s in (-1, 1):
        po = przod(Polygon([(s * 40, 45.6), (s * 88, 59.6), (s * 88, 57), (s * 40, 43)]), -W / 2 - 1, W / 2 + 1) - prism(Polygon([(s * 44, 0), (s * 50, 9), (s * 62, 9), (s * 71, 0), (s * 62, -9), (s * 50, -9)]), 30, 70)
        m += po + klocek(min(s * 36.4, s * 41.4), max(s * 36.4, s * 41.4), -W / 2 - 1, W / 2 + 1, 2, 43.6)
    o = drazek(W + 22, 4.0)
    ko = obrot([(0, 0), (16, 0), (16, 1.4), (14, 3), (14, 8), (16, 9.6), (16, 11), (0, 11)], 96) - walec(4.12, -1, 20, n=8).rotate((0, 0, 22.5))
    kr = fazowany(gladko(box(-8, -8, 40, 8), 7), 0, 6, .8) - walec(4.12, -1, 20, n=8).rotate((0, 0, 22.5)) + walec(5, 5.9, 24, 32, 0, r2=4.4, n=32)
    wid = m
    for s in (-1, 1):
        wid += o.rotate((0, 0, 90)).translate((s * 56, 6 * 0, 34 - 4)) + ko.rotate((90, 0, 0)).translate((s * 56, 5.5, 34)) + kr.rotate((90, 0, 0)).translate((s * 56, -W / 2 - 5, 34))
    return [("korpus|body", m)] + wiele("os|axle", o, 2) + wiele("kolko|wheel", ko, 2) + wiele("korbka|crank", kr, 2), wid


@dom(864, "Korona 6 cm stoi przed tym, kto zaczyna.", "A 6 cm crown sits in front of whoever goes first.", kam=(-60, 26), tyl=False)
def pierwszy(en=False):
    z = unary_union([Polygon([(30 * (2 * i / 7 - 1) * 3.2, 20), (30 * (2 * (i + .5) / 7 - 1) * 3.2, 44), (30 * (2 * (i + 1) / 7 - 1) * 3.2, 20)]) for i in range(7)])
    m = walec(26, 0, 22, r2=28, n=112) - walec(24, 2, 23, r2=26, n=112)
    for i in range(7):
        t = Manifold.batch_hull([klocek(25.2, 28, -11, 11, 19, 20), klocek(30.0, 31.6, -.8, .8, 42, 43)])
        m += (t - walec(26, 0, 22, n=96) + Manifold()).rotate((0, 0, 360 / 7 * i))
    m -= walec(24, 2, 23, r2=26, n=112)
    m -= prism(N("1", 24, 24), 1.2, 9)
    m += suma(Manifold.sphere(2.4, 20).translate((27.6, 0, 11)).rotate((0, 0, 360 / 14 * i)) for i in range(14))
    return [("korona|crown", podparte(glowna(m)))]


@dom(865, "Dwie tarcze: dziesiątki i jedności, od 0 do 99. Dwa liczniki, po jednym na gracza.", "Two dials, tens and units, from 0 to 99. Two counters, one per player.", kam=(-75, 46), tyl=False)
def zycie():
    from .sport import _dwa_kola
    Z = [str(i) for i in range(10)]
    m = _dwa_kola(Z, Z) + prism(affinity.translate(symbol("♥", 9), 0, 25), 4.9, 5.8)
    return [(f"licznik_{i}|counter_{i}", m, 3) for i in (1, 2)], m + m.translate((0, 74, 0))


@dom(866, "Czterdzieści osiem żetonów: monety, belki drewna, kamienie i kłosy, po dwanaście.", "Forty-eight tokens: coins, logs, stones and ears of wheat, twelve of each.", kam=(-68, 42), tyl=False)
def zetony():
    mo = _krazek(9, 2.6, symbol("★", 11))
    dr = suma(walec(3.0, 0, 20, n=8).rotate((0, 0, 22.5)).rotate((0, 90, 0)).translate((-10, y, 2.77)) for y in (-3.2, 3.2)) + walec(3.0, 0, 20, n=8).rotate((0, 0, 22.5)).rotate((0, 90, 0)).translate((-10, 0, 7.4))
    q = np.random.default_rng(5)
    ka = Manifold.hull_points(np.array([(9 * f * np.cos(a), 7.4 * f * np.sin(a), z) for z, s in ((0, .8), (3, 1.0), (6.4, .6)) for a in np.linspace(0, 6.28, 8)[:-1] for f in (s * q.uniform(.85, 1.1),)]))
    kl = prism(gladko(unary_union([box(-.9, -11, .9, 4)] + [affinity.translate(affinity.rotate(affinity.scale(P(0, 0, 1, 16), 1.9, 3.6), s * -28, origin=(0, 0)), s * 2.6, 1 + 4.4 * i) for i in range(3) for s in (-1, 1)] + [affinity.translate(affinity.scale(P(0, 0, 1, 16), 1.9, 3.8), 0, 13.4), box(-1, 0, 1, 12)]), .2), 0, 3)
    L = [("moneta|coin", mo), ("drewno|wood", dr), ("kamien|stone", ka), ("zboze|wheat", kl)]
    return [q for n, m in L for q in wiele(n, m, 12)], suma(rowno([m] * 6, 26, 3, 26).translate((88 * (i % 2), 66 * (i // 2), 0)) for i, (_, m) in enumerate(L))


@dom(867, "Wkład 23 x 15 cm (`A`, `B`) z sześcioma polami, przegrody przestawiasz w rowkach. Zmierz pudełko od środka.", "A 23 x 15 cm insert (`A`, `B`) with movable dividers in grooves. Measure your box inside.", kam=(-60, 36), tyl=False)
def wklad_gra():
    A, B, H = 230.0, 100.0, 40.0
    m = pudlo(R(A, B, 4), H, 1.6, 1.4)
    X = [-92 + 23 * i for i in range(9)]
    m += suma(klocek(x + s * 1.9 - .8, x + s * 1.9 + .8, y0, y1, 1, H - 1) for x in X for s in (-1, 1) for y0, y1 in ((-B / 2 + .8, -B / 2 + 4.2), (B / 2 - 4.2, B / 2 - .8)))
    p = prism(gladko(box(0, 0, B - 3.8, H - 3), .4).difference(gladko(box((B - 3.8) / 2 - 16, 24, (B - 3.8) / 2 + 16, 60), 5)), 0, 1.7)
    return [("wklad|insert", m)] + wiele("przegroda|divider", p, 5), m + suma(p.transform(LEZY).translate((X[i] - .85, -B / 2 + 1.9, 1.5)) for i in (1, 3, 4, 6, 7))


@dom(868, "Sześć pionków 4 cm: kot, czołg, kwiat, rakieta, duch i kaktus.", "Six 4 cm pawns: a cat, a tank, a flower, a rocket, a ghost and a cactus.", kam=(-65, 26), tyl=False)
def pionki():
    ko = affinity.scale(_kot(100), .32, .32, origin=(0, 0))
    cz = unary_union([gladko(box(-13, 0, 13, 9), 4), box(-8, 8, 7, 16), Polygon([(5, 8), (13, 8), (18.6, 12.8), (18.6, 15), (5, 15)])])
    kw = unary_union([box(-1.6, 0, 1.6, 20)] + [P(6.4 * np.cos(q), 25 + 6.4 * np.sin(q), 4.4) for q in np.radians(range(0, 360, 60))] + [P(0, 25, 4), affinity.translate(affinity.rotate(affinity.scale(P(0, 0, 1), 6, 2.6), 35, origin=(0, 0)), 5, 9)])
    ra = unary_union([Polygon([(-5.4, 5), (5.4, 5), (5.4, 21), (0, 34), (-5.4, 21)]), Polygon([(-5, 14), (-11, 3), (-11, 0), (-5, 0)]), Polygon([(5, 14), (11, 3), (11, 0), (5, 0)]), box(-3.4, 0, 3.4, 6)]).difference(P(0, 20, 2.6))
    du = unary_union([P(0, 19, 10), box(-10, 2, 10, 19), P(-7, 2.6, 3), P(0, 2.6, 3), P(7, 2.6, 3)]).difference(unary_union([P(-3.6, 20, 1.6), P(3.6, 20, 1.6)]))
    ka = unary_union([gladko(box(-4, 0, 4, 32), 3.9), LineString([(0, 7), (9.6, 16.6), (9.6, 25)]).buffer(2.6), LineString([(0, 2.4), (-9.6, 12), (-9.6, 19)]).buffer(2.6)])
    out = []
    for n, g in (("kot|cat", ko), ("czolg|tank", cz), ("kwiat|flower", kw), ("rakieta|rocket", ra), ("duch|ghost", du), ("kaktus|cactus", ka)):
        x0, y0, x1, _ = g.bounds
        f = profil(gladko(affinity.translate(g, -(x0 + x1) / 2, -y0), .4), 7, .8)
        f = f.transform(XZ).translate((0, 3.5, 3.4))
        out.append((n, podparte(f + fazowany(P(0, 0, 12.6, 64), 0, 4, .8))))
    return out, rowno([m for _, m in out], 38, 3)


@dom(869, "Ramka na małą klepsydrę do 26 mm średnicy i 90 mm wysokości (`D`, `H`). Obraca się w stojaku.", "A frame for a small sand timer up to 26 mm wide and 90 mm high (`D`, `H`). It turns over in a stand.", kam=(-60, 20), tyl=False, zmiany=ZM)
def klepsydra():
    D, H = 26.0, 90.0
    k = fazowany(P(0, 0, 25, 96), 0, 6, .8) - walec(D / 2 + .3, 2.4, 9, n=64)
    S3 = [(19.4 * np.cos(q), 19.4 * np.sin(q)) for q in np.radians((90, 210, 330))]
    k -= suma(walec(2.62, 1.6, 9, x, y, n=8) for x, y in S3)
    s_ = drazek(H + 3, 2.5)
    st_ = fazowany(R(90, 60, 10), 0, 5, 1) + suma(klocek(s * 34 - 4, s * 34 + 4, -9, 9, 4.9, 66) for s in (-1, 1))
    ob = P(0, 0, 25.2, 96).difference(unary_union([P(x, y, 3.0) for x, y in S3])).buffer(0)
    b = unary_union([P(0, 0, 25, 96)]).difference(P(0, 0, D / 2 + 1.0)).difference(unary_union([P(x, y, 2.7, 2) for x, y in S3]))
    sr = fazowany(b, 0, 8, .5) + suma(walec(3.4, 0, 13.4, n=8).rotate((0, 0, 22.5)).rotate((0, 90, 0)).rotate((0, 0, 180 * (s < 0))).translate((s * 23.4, 0, 3.14)) for s in (-1, 1))
    sr = sr.trim_by_plane((0, 0, 1), 0)
    st_ -= suma(przod(P(0, 62, 0.1), 0, .1) for _ in ()) + suma(bok(P(0, 58, 3.9).union(box(-3.0, 58, 3.0, 90)), min(s * 28, s * 40), max(s * 28, s * 40)) for s in (-1, 1))
    wid = st_ + (k + k.rotate((180, 0, 0)).translate((0, 0, H + 7)) + suma(s_.rotate((0, 90, 0)).translate((x - 2.3, y, H / 2 + 3.5)) for x, y in S3) + sr.translate((0, 0, H / 2 + .36))).translate((0, 0, 58 - H / 2 - 3.5)) + obrot([(0, 0), (12, 0), (12, 42), (2, 44), (12, 46), (12, 88), (0, 88)], 48).translate((0, 0, 58 - H / 2 - 1))
    return wiele("krazek|disc", k, 2) + wiele("slupek|post", s_, 3) + [("obejma|collar", sr), ("stojak|stand", st_)], wid


@dom(870, "Trzydzieści jeden bierek 18 cm. Punkty poznasz po liczbie nacięć na końcu.", "Thirty-one sticks, 18 cm long. The notches at the end show the points.", kam=(-65, 40), tyl=False, zmiany=ZM)
def mikado():
    def b(n):
        g = Polygon([(-90, 0), (-78, -1.7), (78, -1.7), (90, 0), (78, 1.7), (-78, 1.7)])
        m = prism(g, 0, 3.2)
        return m - suma(klocek(60 - 4 * i, 61.6 - 4 * i, -5, 5, 2.5, 9) for i in range(n))
    out = []
    for n, ile in ((0, 16), (1, 5), (2, 5), (3, 4), (5, 1)):
        out += [(f"bierka_{n}_{i + 1}|stick_{n}_{i + 1}", b(n)) for i in range(ile)]
    q = np.random.default_rng(3)
    return out, suma(m.rotate((0, 0, q.uniform(0, 180))).translate((q.uniform(-14, 14), q.uniform(-14, 14), 3.3 * i)) for i, (_, m) in enumerate(out[:7] + out[16:20]))


@dom(871, "Pięćdziesiąt cztery klocki 42 x 14 x 8,4 mm. Wieża ma 15 cm.", "Fifty-four blocks of 42 x 14 x 8.4 mm. The tower is 15 cm tall.", kam=(-60, 20), tyl=False, zmiany=LEKKI)
def jenga():
    k = fazowany(R(42, 13.9, .8), 0, 8.4, .5)
    wid = suma(k.translate((0, 14 * (j - 1), 8.4 * i)).rotate((0, 0, 90 * (i % 2))) for i in range(18) for j in range(3) if (i, j) not in ((5, 0), (8, 2), (11, 1)))
    return wiele("klocek|block", k, 54), wid


@dom(872, "Pięćdziesiąt dwa znaczniki 12 x 16 mm na taśmę: kolor karty to wypukły kształt, wartość to kropki. Karty robią się grubsze, więc talia nie wejdzie do pudełka.", "Fifty-two 12 x 16 mm tabs for tape: a raised shape for the suit and dots for the value. The deck gets thicker and won't fit its box.", kam=(-72, 46), tyl=False)
def braj():
    Z = [symbol("♥", 5.6), symbol("♦", 5.6), symbol("♣", 5.6), symbol("♠", 5.6)]
    W = [(i % 2, i // 2) for i in range(6)]
    out = []
    for s in range(4):
        c = Z[s].centroid
        zn = affinity.translate(Z[s], -c.x, 4.2 - c.y)
        for v in range(1, 14):
            bity = [q for q in range(6) if (v >> q) & 1] if v < 64 else []
            g = prism(R(12, 16, 1.6), 0, .6) + prism(zn, .5, 1.3) + suma(walec(1.0, .5, 1.5, -2 + 4 * (q % 2) - 0, -1.6 - 2.4 * (q // 2), r2=.6, n=12) for q in bity)
            out.append((f"znacznik_{s + 1}_{v:02d}|tab_{s + 1}_{v:02d}", g))
    return out, rowno([m for _, m in out], 15, 13, 19)


@dom(873, "Pięć kółek 78 mm i stojak z kołkiem 12 cm. Rzucasz na kołek albo na szyjki pustych butelek.", "Five 78 mm rings and a stand with a 12 cm peg. Throw at the peg or at the necks of empty bottles.", kam=(-60, 26), tyl=False)
def ringo():
    r = [(f"ringo_{i + 1}|ring_{i + 1}", obrot([(31, 0), (37, 0), (39, 2), (39, 6), (37, 8), (31, 8), (29, 6), (29, 2)], 96) - suma(walec(1.6, 6.8, 20, 34 * np.cos(q), 34 * np.sin(q), n=16) for q in np.linspace(0, 2 * np.pi, i + 1, endpoint=False))) for i in range(5)]
    s_ = fazowany(P(0, 0, 39, 96), 0, 6, 1) + obrot([(0, 5.9), (13, 5.9), (8, 14), (7, 100), (3, 120), (0, 120)], 48)
    return r + [("stojak|stand", s_)], s_ + r[0][1].translate((2, 1, 14)) + r[1][1].translate((90, 10, 0)) + r[2][1].translate((60, 88, 0))


@dom(874, "Osiem rybek z gniazdem na magnes 8 x 3 mm i haczyk z magnesem na sznurek. Magnesy wklej na mocny klej albo zalep taśmą: połknięte są bardzo groźne, więc nie dla maluchów.", "Eight fish with a seat for an 8 x 3 mm magnet and a magnetic hook for a string. Glue the magnets in or cover them with tape: swallowing them is very dangerous, so not for toddlers.", kam=(-68, 40), tyl=False)
def rybki():
    out = []
    for i in range(8):
        k = 1 + .08 * (i % 3)
        g = unary_union([affinity.scale(P(0, 0, 1, 48), 21 * k, 12), Polygon([(-17 * k, 0), (-34 * k, 11), (-30 * k, 0), (-34 * k, -11)]), Polygon([(-6, 10), (4, 18), (8, 9)]) if i % 2 else Polygon([(-8, 9), (0, 17), (2, 11), (8, 15), (9, 8)])])
        m = fazowany(gladko(g, 1.2), 0, 6, .9) - walec(4.08, 2.4, 9, 4, 0, n=48) - walec(1.3, 5, 9, 14.6 * k, 3.4, n=20)
        m -= prism(unary_union([LineString([(-10 + 5 * j, -7), (-7 + 5 * j, 0), (-10 + 5 * j, 7)]).buffer(.5) for j in range(2)]), 5.2, 9)
        out.append((f"rybka_{i + 1}|fish_{i + 1}", m))
    h = obrot([(0, 0), (7, 0), (7, 6), (3, 14), (0, 14)], 48) - walec(4.08, -1, 3.1, n=48) + przod(P(0, 16, 5).difference(P(0, 16.6, 2.6)), -2, 2)
    w = fazowany(gladko(unary_union([affinity.translate(R(110, 14, 6), -55, 0), Polygon([(-4, -4.6), (-4, 4.6), (116, 2.6), (116, -2.6)]), P(116, 0, 5)]).difference(P(116, 0, 2)), 1), 0, 8, .8)
    return out + [("haczyk|hook", h), ("wedka|rod", w)], rowno([m for _, m in out], 66, 4, 42) + h.translate((-60, 20, 0)) + w.translate((60, -36, 0))


@dom(875, "Dwanaście ramek na zdjęcia 24 x 28 mm (`A`, `B`) i listwy, w których się kładą. Na dwóch graczy wydrukuj plik dwa razy. Zapytaj znajomych, zanim użyjesz ich zdjęć.", "Twelve frames for 24 x 28 mm photos (`A`, `B`) and rails they fold down on. Print the file twice for two players. Ask your friends before using their photos.", kam=(-65, 32), tyl=False)
def zgadnij():
    A, B = 24.4, 28.4
    f = prism(R(A + 6, B + 8, 2), 0, 3.4) - prism(affinity.translate(box(-A / 2, -B / 2, A / 2, B / 2 + 20), 0, 1), 1.0, 1.9) - prism(affinity.translate(box(-A / 2 + 1.8, -B / 2 + 1.8, A / 2 - 1.8, B / 2 + 20), 0, 1), 1.8, 9)
    f += bok(P(-B / 2 - 6.4, 2.2, 2.2, 24).union(box(-B / 2 - 6.4, 0, -B / 2 - 3, 3.4)), -8, 8)
    c = P(0, 5.6, 4.4, 32).union(box(-4.4, 0, 4.4, 5.6)).difference(P(0, 5.6, 2.45, 32)).difference(Polygon([(0, 5.6), (-2.6, 12), (14, 12), (14, 4.6)]))
    li = klocek(-71, 71, -7, 7, 0, 2.4) + suma(bok(c, x - 6.4, x + 6.4) for x in (-52.5, -17.5, 17.5, 52.5))
    f = f
    st_ = f.translate((0, B / 2 + 6.4, -2.2)).rotate((78, 0, 0)).translate((0, 0, 5.6))
    le = f.translate((0, B / 2 + 6.4, -2.2)).rotate((150, 0, 0)).translate((0, 0, 5.6))
    wid = suma(li.translate((0, 48 * j, 0)) + suma(st_.translate((-52.5 + 35 * i, 48 * j, 0)) for i in range(4)) for j in range(3))
    return wiele("ramka|frame", f, 12) + wiele("listwa|rail", li, 3), wid


WEZEL = """021 022 031 032 121 122 131 132 221 222 231 232 321 322 331 332 421 422 431 432 521 522 531 532
023 024 033 034 124 134 223 224 324 423 424 433 434 523 524 533 534
102 103 112 113 123 133 142 143 152 153 202 203 252 253
302 303 313 323 333 342 343 352 353 402 403 412 413 442 443 452 453
210 211 212 213 214 215 220 225 310 311 312 314 315 320 325
230 233 234 235 240 241 242 243 244 245 330 334 335 340 341 344 345"""


@dom(876, "Sześć belek 6 cm. Najpierw wyjmujesz tę bez nacięć. Rozkładanie sprawdzone programem, złożenie zostawiam tobie.", "Six 6 cm bars. Take out the one without notches first. A program checked that it comes apart; putting it back is your job.", kam=(-55, 30), tyl=False, zmiany=LEKKI)
def wezel():
    a, c = 10.0, .14
    out, wid = [], Manifold()
    for n, w in enumerate(WEZEL.split("\n")):
        K = [tuple(int(z) for z in q) for q in w.split()]
        S_ = set(K)
        m = Manifold()
        for x, y, z in K:
            g = lambda i, d: 0 if tuple(v + (d if j == i else 0) for j, v in enumerate((x, y, z))) in S_ else 1
            m += klocek(a * x + c * g(0, -1), a * x + a - c * g(0, 1), a * y + c * g(1, -1), a * y + a - c * g(1, 1), a * z + c * g(2, -1), a * z + a - c * g(2, 1))
        wid += m
        d = np.array(m.bounding_box()[3:]) - np.array(m.bounding_box()[:3])
        os_ = int(np.argmax(d))
        q = m.rotate((0, 0, 0) if os_ == 0 else (0, 0, 90) if os_ == 1 else (0, 90, 0))
        naj = None
        for k in range(4):                                                 # obrot dookola osi: jak najmniej sufitow
            r = q.rotate((90 * k, 0, 0))
            b = r.bounding_box()
            r = r.translate((-(b[0] + b[3]) / 2, -(b[1] + b[4]) / 2, -b[2]))
            su = sum(max(0, r.slice(z + .1).area() - (r.slice(z + .1) ^ r.slice(z - .1)).area()) for z in (a, a + c))
            if naj is None or su < naj[0]:
                naj = (su, r)
        out.append((f"belka_{n + 1}|bar_{n + 1}", naj[1]))
    return out, wid


@dom(877, "Pudełko 9 x 6 cm. Kulka 6 mm (`D`) blokuje wieko od środka: przechylasz, dmuchasz w dziurkę z boku i wieko puszcza." + NIE[0], "A 9 x 6 cm box. A 6 mm ball (`D`) locks the lid from inside: tilt it, blow into the side hole and the lid lets go." + NIE[1], kam=(-60, 32), tyl=False, zmiany=ZM)
def dmuch():
    D = 6.0
    m, v = z_wiekiem(84, 52, 34)
    b = klocek(-42.5, -30, -26.5, 26.5, 1, 34)                             # gruba sciana z kanalem na kulke
    m += b
    m -= Manifold.batch_hull([Manifold.sphere(D / 2 + .5, 24).translate((-36.4, 14, 34.6 - 1.2)), Manifold.sphere(D / 2 + .5, 24).translate((-36.4, -14, 24))]) + walec(D / 2 + .5, 0, 20, n=24).translate((-36.4, 14, 30))
    m -= walec(1.6, 0, 40, n=8).rotate((90, 0, 0)).translate((-36.4, 40, 31.6))
    b_ = v.bounding_box()
    v -= walec(D / 2 + .4, -1, 1.7, -36.4, 14, n=32) if b_[2] >= -.01 else Manifold()
    return [("pudelko|box", m), ("wieko|lid", v)], m + v.translate((26, 0, 35.4))


@dom(878, "Walec z rowkiem i tuleja z kołkiem w środku. Kręcisz i ciągniesz, aż znajdziesz drogę. W środku schowek na liścik.", "A cylinder with a groove and a sleeve with a peg inside. Turn and pull until you find the way. There's room for a note inside.", kam=(-60, 20), tyl=False, zmiany=ZM)
def labirynt():
    r, H, nk, nw = 20.0, 78.0, 12, 8
    dz = 8.4
    z0 = 18.0
    q = np.random.default_rng(11)
    zob, st_, kr = {(0, 0)}, [(0, 0)], []
    while st_:                                                             # labirynt w siatce nawinietej na walec
        k, w = st_[-1]
        s_ = [((k + 1) % nk, w), ((k - 1) % nk, w), (k, w + 1), (k, w - 1)]
        s_ = [n for n in s_ if 0 <= n[1] < nw - 1 and n not in zob]
        if not s_:
            st_.pop()
            continue
        n = s_[q.integers(len(s_))]
        kr.append(((k, w), n))
        zob.add(n)
        st_.append(n)
    kr.append(((7, nw - 2), (7, nw + 1)))
    kul = lambda k, w: Manifold.sphere(1.9, 12).translate((r + .4, 0, z0 + dz * w)).rotate((0, 0, 30.0 * k))
    ciac = []
    for (k0, w0), (k1, w1) in kr:
        d = ((k1 - k0 + 6) % 12) - 6
        kk = 5 if d else max(2, abs(w1 - w0) + 1)
        p = [kul(k0 + d * t, w0 + (w1 - w0) * t) for t in np.linspace(0, 1, kk)]
        ciac += [Manifold.batch_hull([a, b]) for a, b in zip(p, p[1:])]
    w = walec(r, 0, H, n=128) + walec(26, 0, 9, n=96) - walec(r - 5, 12, H + 1, n=64)
    w -= Manifold.batch_boolean(ciac, OpType.Add)
    t = walec(26, 0, H - 6, n=96) - walec(r + .4, 2.4, 200, n=128)
    L = H - 9
    t = walec(26, 0, L + 2.4, n=96) - walec(r + .4, 2.4, 200, n=128)
    zt = 2.4 + (H - z0 - 0 * dz) - .0                                      # kolek tuleji: naprzeciw poczatku labiryntu
    t += Manifold.batch_hull([Manifold.sphere(1.3, 12).translate((r - .1, 0, zt)), Manifold.sphere(1.5, 12).translate((r + 1.6, 0, zt - 1.2))])
    assert zt < L + 1, zt
    return [("walec|core", w), ("tuleja|sleeve", t)], w + t.translate((62, 0, 0))


def _pierscien(g, gr, w, szcz, xs, cienki=None):
    """Plaski pierscien po obwodzie g o szerokosci w, ze szczelina w punkcie xs."""
    m = profil(g.difference(g.buffer(-w)), gr, .6)
    return m - szcz


@dom(879, "Dwa serca 5 cm. Szczelina jednego przechodzi tylko przez cienkie miejsce drugiego, i to pod dobrym kątem.", "Two 5 cm hearts. The gap of one only passes over the thin spot of the other, and only at the right angle.", kam=(-68, 38), tyl=False, zmiany=MOC)
def serca():
    g = gladko(affinity.scale(symbol("♥", 50), 1, 1), 1)
    c = g.centroid
    g = affinity.translate(g, -c.x, -c.y)
    x0, y0, x1, y1 = g.bounds
    m = profil(g.difference(gladko(g.buffer(-6), 1)), 6, .8)
    m -= klocek(-1.9, 1.9, y0 - 1, y0 + 14, -1, 9)                         # szczelina 3,8 na dole
    m -= klocek(-9, 9, 0, y1 + 1, 3.2, 9)  # cienkie miejsce 3,2 u gory
    m = glowna(m)
    return wiele("serce|heart", m, 2), m + m.translate((64, 0, 0))


@dom(880, "Klucz 9 cm i kółko ze szczeliną 3,6 mm. Kółko schodzi tylko w jednym miejscu trzonka.", "A 9 cm key and a ring with a 3.6 mm gap. The ring only comes off at one spot on the shaft.", kam=(-68, 38), tyl=False, zmiany=MOC)
def klucz():
    g = unary_union([P(0, 0, 17).difference(P(0, 0, 9.4)), box(15, -4, 78, 4), box(58, -15, 64, 0), box(68, -13, 76, 0)])
    k = profil(gladko(g, .6), 7, .8) - klocek(30, 37.6, -9, 9, 3.2, 20)
    o = profil(P(0, 0, 16).difference(P(0, 0, 10.4)), 5.6, .7) - klocek(8, 20, -1.8, 1.8, -1, 9)
    return [("klucz|key", k), ("kolko|ring", o)], k + o.translate((44, 34, 0))


def _tnij(g, linie):
    from shapely.ops import split
    c = [g]
    for l in linie:
        n = []
        for q in c:
            n += list(split(q, l).geoms) if q.crosses(l) or q.intersects(l) else [q]
        c = n
    return [q for q in c if q.area > .5]


@dom(881, "Cztery kawałki i ramka w kształcie T, w której sprawdzasz wynik.", "Four pieces and a T-shaped tray to check your answer.", kam=(-75, 46), tyl=False, zmiany=LEKKI)
def litera_t():
    a = 24.0
    T = Polygon([(0, 3 * a), (0, 4 * a), (3.6 * a, 4 * a), (3.6 * a, 3 * a), (2.3 * a, 3 * a), (2.3 * a, 0), (1.3 * a, 0), (1.3 * a, 3 * a)])
    li = [LineString([(1.3 * a - 9, 1.1 * a - 9), (2.3 * a + 9, 2.1 * a + 9)])]
    k = _tnij(T, li)
    gora = max(k, key=lambda q: q.bounds[3])
    dol = [q for q in k if q is not gora]
    g2 = _tnij(gora, [LineString([(.35 * a - 9, 3 * a - 9), (1.35 * a + 9, 4 * a + 9)])])
    lewy = min(g2, key=lambda q: q.centroid.x)
    reszta = max(g2, key=lambda q: q.centroid.x)
    g3 = _tnij(reszta, [LineString([(2.3 * a - 9, 4 * a + 9), (3.3 * a + 9, 3 * a - 9)])])
    kaw = dol + [lewy] + g3
    assert len(kaw) == 4, len(kaw)
    out = [(f"kawalek_{i + 1}|piece_{i + 1}", fazowany(q.buffer(-.18), 0, 6, .4)) for i, q in enumerate(kaw)]
    r = prism(gladko(T.buffer(4), 2), 0, 5) - prism(T.buffer(.25, join_style=2), 1.4, 9)
    return out + [("ramka|tray", r)], r + suma(m.translate((0, 0, 1.4)) for _, m in out[:2]) + suma(m.rotate((0, 0, 40)).translate((190, -40 + 20 * i, 0)) for i, (_, m) in enumerate(out[2:]))


@dom(882, "Sześć klocków 1 x 2 x 2 i trzy kostki 1 x 1 x 1 wypełniają pudełko 3 x 3 x 3 co do jednego. Podpowiedź: kostki leżą po przekątnej.", "Six 1 x 2 x 2 blocks and three 1 x 1 x 1 cubes fill a 3 x 3 x 3 box exactly. Hint: the cubes lie on the diagonal.", kam=(-58, 32), tyl=False, zmiany=LEKKI)
def pakowanie():
    a = 18.0
    b = pudlo(R(3 * a + 4.4, 3 * a + 4.4, 2), 3 * a + 2, 1.8, 2.0)
    k = fazowany(R(2 * a - .3, 2 * a - .3, 1.4), 0, a - .3, .8)
    s_ = fazowany(R(a - .3, a - .3, 1.4), 0, a - .3, .8)
    return [("pudelko|box", b)] + wiele("klocek|block", k, 6) + wiele("kostka|cube", s_, 3), b + rowno([k] * 6, 42, 3, 42).translate((62, -20, 0)) + rowno([s_] * 3, 26, 3).translate((70, 64, 0))


@dom(883, "Z czterech części układasz kwadrat 90 mm. Dokładasz piątą i wychodzi kwadrat 96 mm. Obie ramki są po dwóch stronach jednej tacki.", "Four pieces make a 90 mm square. Add the fifth and they make a 96 mm square. Both frames are on the two sides of one tray.", kam=(-75, 46), tyl=False, zmiany=LEKKI)
def piec():
    a, th = 90.0, np.radians(20)
    b = a * np.tan(th)
    c = a / np.cos(th)
    K = box(-a / 2, -a / 2, a / 2, a / 2)
    d = np.array([np.cos(th), np.sin(th)]) * 99
    kaw = _tnij(K, [LineString([-d, d]), LineString([(d[1], -d[0]), (-d[1], d[0])])])
    assert len(kaw) == 4
    out = [(f"kawalek_{i + 1}|piece_{i + 1}", fazowany(q.buffer(-.18), 0, 6, .4)) for i, q in enumerate(kaw)] + [("piaty|fifth", fazowany(box(-b / 2, -b / 2, b / 2, b / 2).buffer(-.18), 0, 6, .4))]
    r1 = prism(gladko(box(-c / 2 - 5, -c / 2 - 5, c / 2 + 5, c / 2 + 5), 3), 0, 5) - prism(box(-a / 2, -a / 2, a / 2, a / 2).buffer(.3, join_style=2), 1.4, 9)
    r2 = prism(gladko(box(-c / 2 - 5, -c / 2 - 5, c / 2 + 5, c / 2 + 5), 3), 0, 5) - prism(box(-c / 2, -c / 2, c / 2, c / 2).buffer(.3, join_style=2), 1.4, 9)
    return out + [("ramka_mala|tray_small", r1), ("ramka_duza|tray_large", r2)], r1 + suma(m.translate((0, 0, 1.4)) for _, m in out[:4]) + r2.translate((116, 0, 0)) + out[4][1].translate((116, 0, 1.4))


@dom(884, "Sześć części 6 cm trzyma się na dwunastu kołkach skierowanych w różne strony, więc wchodzą tylko wszystkie naraz.", "Six pieces of a 6 cm ball lock with twelve pegs pointing in different directions, so they only go in all at once.", kam=(-58, 30), tyl=False, zmiany=ZM)
def kula():
    r = 32.0
    osie = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (-1, 0, 0), (0, -1, 0), (0, 0, -1)]
    v = 60.0
    wyc = Manifold.hull_points(np.array([(0, 0, 0)] + [(sx * v, sy * v, v) for sx in (-1, 1) for sy in (-1, 1)], float))
    kaw = (Manifold.sphere(r, 96) ^ wyc).trim_by_plane((0, 0, -1), -r + 3.0)
    s2 = np.sqrt(.5)
    # kazda czesc: dwa kolki i dwie dziury; kolek prostopadly do plaszczyzny styku, w polowie promienia
    def os_(kat, R_, dl0, dl1):                                            # walec prostopadly do scianki o kierunku kat
        w = walec(R_, dl0, dl1, r2=R_ - (.5 if R_ < 3.2 else 0), n=32).rotate((0, 135, 0))
        return w.translate((15.0, 0, 15.0)).rotate((0, 0, kat))
    baza = kaw
    c = .12
    baza = baza ^ wyc.translate((0, 0, c * 1.5))
    wyp = walec(3.0, -4, 6.4, r2=2.4, n=32)
    A = lambda kat: wyp.rotate((0, 135, 0)).translate((15.6, 0, 15.6)).rotate((0, 0, kat))
    B = lambda kat: walec(3.3, -7.4, 1.5, n=32).rotate((0, 135, 0)).translate((15.6, 0, 15.6)).rotate((0, 0, kat))
    # normalna na zewnatrz scianki przy +x: (1,0,-1)/sqrt2 -> obrot osi z o 135 stopni wokol y
    p = baza + (A(0) + A(180)) - (B(90) + B(270))
    # kontrola: czesc +z i +x musza miec kolek naprzeciw dziury
    ob = {(0, 0, 1): np.eye(3), }
    M = [np.eye(3), np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0]], float), np.array([[0, 1, 0], [0, 0, 1], [1, 0, 0]], float)]
    M += [m @ np.diag([1, -1, -1]) for m in M]
    wid = Manifold()
    L = [p.transform(np.c_[m, np.zeros(3)]) for m in M]
    for i in range(6):
        for j in range(i):
            assert (L[i] ^ L[j]).volume() < .6, (i, j, (L[i] ^ L[j]).volume())
        wid += L[i].translate(tuple(M[i][:, 2] * 7))
    d = p.rotate((180, 0, 0)).translate((0, 0, r - 3.0))
    return wiele("czesc|piece", d, 6), wid.translate((0, 0, r + 4))


@dom(885, "Plansza 15 cm i 81 kafelków 13 mm z cyframi. Zadanie z gazety układasz palcami.", "A 15 cm board and 81 tiles of 13 mm with digits.", kam=(-72, 44), tyl=False)
def sudoku():
    a = 16.0
    m = fazowany(R(152, 152, 4), 0, 4.2, .5)
    pola = [((i - 4) * a + (i // 3 - 1) * .8, (j - 4) * a + (j // 3 - 1) * .8) for j in range(8, -1, -1) for i in range(9)]
    m -= prism(unary_union([affinity.translate(R(14, 14, 1.2), x, y) for x, y in pola]), 2.2, 9)
    k = [(f"cyfra_{z}_{i + 1}|digit_{z}_{i + 1}", fazowany(R(13.4, 13.4, 1.2), 0, 4.4, .4) - prism(N(str(z), 9, 9), 3.7, 9)) for z in range(1, 10) for i in range(9)]
    uk = [(3 * (r % 3) + r // 3 + c) % 9 for r in range(9) for c in range(9)]
    wid = m + suma(k[9 * uk[i]][1].translate((*pola[i], 2.2)) for i in range(81) if (i * 5) % 7 > 2)
    return [("plansza|board", m)] + k, wid


@dom(886, "Trzydzieści trzy pola w krzyż i trzydzieści trzy kołki. Skaczesz i zbijasz, aż zostanie jeden pośrodku.", "Thirty-three holes in a cross and thirty-three pegs. Jump and remove until one is left in the middle.", kam=(-65, 36), tyl=False)
def samotnik():
    a = 17.0
    p = [(a * i, a * j) for i in range(-3, 4) for j in range(-3, 4) if min(abs(i), abs(j)) < 2]
    m = fazowany(P(0, 0, 70, 160), 0, 9, 1.2) - suma(walec(2.7, 2.4, 20, x, y, n=20) for x, y in p) - prism(P(0, 0, 66, 160).difference(P(0, 0, 64.6, 160)), 8.2, 20)
    k = obrot([(0, 0), (2.4, 0), (2.5, .6), (2.5, 7), (5.4, 10), (5.4, 13), (3.4, 16), (4.8, 19), (4.2, 22.6), (2, 24), (0, 24)], 24)
    k = k.rotate((180, 0, 0)).translate((0, 0, 24))
    return [("plansza|board", m)] + wiele("kolek|peg", k, 33), m + suma(k.rotate((180, 0, 0)).translate((x, y, 24 + 2.4)) for x, y in p if (x, y) != (0, 0))


@dom(887, "Osiem stożkowych zębatek na wspólnym środku. Ruszasz jedną i kręcą się wszystkie. Zębatki trzymają się na wciskanych kołkach.", "Eight bevel gears around one core. Turn one and all of them move. Push-in pins hold them.", kam=(-50, 30), tyl=False, zmiany=ZM)
def zebatki8():
    r0, r1, zb = 15.0, 27.0, 12
    # stozek podzialowy: polowa kata miedzy przekatnymi szescianu = 35,26 stopnia
    tg = np.tan(np.radians(35.264))
    Rp = r1 * tg
    def prof(faza, l):
        q = []
        mo = 2 * Rp / zb
        ra, rf = Rp + .72 * mo, Rp - .92 * mo
        for i in range(zb):
            a0 = 2 * np.pi * (i + faza) / zb
            for rr, s in ((rf, -.36), (Rp, -.25), (ra, -.12), (ra, .12), (Rp, .25), (rf, .36)):
                a = a0 + s * 2 * np.pi / zb
                q.append((rr * np.cos(a), rr * np.sin(a)))
        return Polygon(q).buffer(-l)
    def kolo(faza):
        g = prof(faza, .24)
        m = skret(g, r1 - r0, 0.0, r0 / r1, 6.0)
        m = m
        return m - walec(5.3, -1, 60, n=48) - walec(8.2, -1, 3.0, n=48)
    # drukowane szeroka strona na stole: z = 0 to z = r1 w ukladzie kuli
    A, B = kolo(0), kolo(.5)
    rd = Manifold.sphere(r0 - .9, 64)
    D8 = [(x, y, z) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]
    def obr(d):
        """Macierz: os z -> przekatna d, tak zeby trzy styki wypadly na 60 stopni."""
        e = np.array(d, float) / np.sqrt(3)
        x = np.array([d[0], 0, 0], float)
        x = x - e * (x @ e)
        x /= np.linalg.norm(x)
        return np.c_[-x, np.cross(e, -x), e]
    ks = rd
    wid = Manifold()
    for d in D8:
        M = np.c_[obr(d), np.zeros(3)]
        ks -= walec(3.05, 5.5, 30, n=8).transform(M)
        k = (A if d[0] * d[1] * d[2] > 0 else B).mirror((0, 0, 1)).translate((0, 0, r1))
        k = k
        wid += k.transform(M)
    ks = ks.rotate((0, 0, 0)).trim_by_plane((0, 0, 1), -r0 + 4.4)
    ko = walec(7.7, 0, 2.4, n=48) + walec(4.9, 2.3, 2.6 + (r1 - r0) + .4 - 2.4 + .0, n=48) + walec(2.92, 2.5, r1 - 7.4, n=8) - klocek(-4, 4, -.8, .8, -1, 1.2)
    G = [("zebatka_a|gear_a", A), ("zebatka_b|gear_b", B)]
    out = [(f"zebatka_{i + 1}|gear_{i + 1}", A if i % 2 else B) for i in range(8)] + wiele("kolek|pin", ko, 8) + [("srodek|core", ks.translate((0, 0, r0 - 4.4)))]
    return out, wid.translate((0, 0, 40)) + ks.translate((0, 0, 40)) + suma(ko.rotate((180, 0, 0)).translate((0, 0, r1 - .4)).transform(np.c_[obr(d), np.array([0, 0, 40.0])]) for d in D8)


@dom(888, "Z lewej czytasz jedno słowo, z prawej drugie. Tabliczka 19 x 6 cm z trójkątnych grzbietów, słowa wpiszesz w pliku (`A`, `B`).", "One word from the left, another from the right. A 19 x 6 cm sign made of triangular ridges; set the words in the source (`A`, `B`).", kam=(-120, 30), tyl=False)
def ambigram(en=False):
    A, B = ("YES", "NO") if en else ("TAK", "NIE")
    n, a, H = 22, 8.4, 60.0
    W = n * a
    m = klocek(-W / 2, W / 2, 0, H, 0, 2) + przod(unary_union([Polygon([(-W / 2 + a * i, 1.9), (-W / 2 + a * i + a, 1.9), (-W / 2 + a * i + a / 2, 1.9 + a * .5)]) for i in range(n)]), 0, H)
    d = a / 2 * np.sqrt(2)
    for t, s in ((A, -1), (B, 1)):
        g = affinity.translate(zmiesc(t, 40, W - 16), 0, H / 2)
        for i in range(n):
            x0 = -W / 2 + a * i
            q = g.intersection(box(x0, 0, x0 + a, H))
            if q.is_empty:
                continue
            q = affinity.scale(affinity.translate(q, -x0 - a / 2, 0), d / a * .96, 1, origin=(0, 0))
            m -= prism(q, -.8, 2).rotate((0, s * 45, 0)).translate((x0 + a / 2 + s * a / 4, 0, 1.9 + a / 4))
    m = podparte(m)
    return [("tabliczka|sign", m)], m.translate((0, -H / 2, 0)).rotate((60, 0, 0)).translate((0, 0, H / 2))


@dom(889, "Klocek 4 cm rzuca cień L z przodu i U z boku. Litery zmienisz w pliku (`A`, `B`), ale wybieraj takie bez daszków, bo inaczej trzeba podpór.", "A 4 cm block casts an L from the front and a U from the side. Change the letters in the source (`A`, `B`), but pick ones without roofs or it needs supports.", kam=(-60, 24), tyl=False)
def cien():
    A = unary_union([box(-20, 0, -8, 40), box(-20, 0, 20, 11)])
    B = unary_union([box(-20, 0, -9, 40), box(9, 0, 20, 40), box(-20, 0, 20, 11)])
    return [("klocek|block", przod(A, -20, 20) ^ bok(B, -20, 20))]


@dom(890, "Trzy ramiona po 7 cm. Patrzysz jednym okiem z rogu, aż końce się zejdą, i masz trójkąt, którego nie da się zbudować.", "Three 7 cm arms. Look from the corner with one eye until the ends meet and you see a triangle that can't be built.", kam=(45, 44), tyl=False)
def niemozliwy():
    L, a = 72.0, 12.0
    m = klocek(0, L, 0, a, 0, a) + klocek(L - a, L, 0, L, 0, a) + klocek(L - a, L, L - a, L, 0, L)
    # kierunek patrzenia (1,-1,...) dobrany tak, zeby gora slupka zakryla poczatek pierwszego ramienia
    return [("trojkat|triangle", m)]


@dom(891, "Kostka 4 cm z jaskółczym ogonem na każdej ścianie. Nie wysuniesz jej prosto, a po skosie wychodzi od razu.", "A 4 cm cube with a dovetail on every side. It won't pull straight out, but slides apart on the diagonal.", kam=(-55, 28), tyl=False, zmiany=ZM)
def ogon():
    a, c = 40.0, .16
    k = box(-a / 2, -a / 2, a / 2, a / 2)
    og = lambda l: unary_union([Polygon([(-3.4 + q - l, 0), (3.4 + q + l, 0), (6.4 + q + l, 11 + l), (-6.4 + q - l, 11 + l)]) for q in (-a / 2 / np.sqrt(2), a / 2 / np.sqrt(2))])
    sz = lambda l: przod(og(l), -60, 60).rotate((0, 0, 45))
    d = prism(k, 0, 20) + (sz(0).translate((0, 0, 20)) ^ prism(k, 19, 60))
    g = prism(k, 0, 20) - sz(c).translate((0, 0, -.01)) - Manifold()
    g = g.translate((0, 0, 0))
    return [("dol|bottom", d), ("gora|top", g.rotate((180, 0, 0)).translate((0, 0, 20)))], d + g.translate((-14, 14, 20.1))


@dom(894, "Dziesięć na dziesięć elementów po 22 mm, bez obrazka i prawie bez różnic. Dwa kształty: ramka i środek.", "Ten by ten pieces of 22 mm with no picture and hardly any differences.", kam=(-80, 52), tyl=False)
def bez_obrazka():
    n, a, c = 10, 22.0, .11
    q = np.random.default_rng(8)
    dz = lambda: unary_union([P(0, 4.2, 3.0, 24), Polygon([(-1.9, -.4), (1.9, -.4), (2.2, 2.4), (-2.2, 2.4)])])
    ks = [[box(a * i, a * j, a * i + a, a * j + a) for j in range(n)] for i in range(n)]
    for i in range(n):
        for j in range(n):
            for (di, dj) in ((1, 0), (0, 1)):
                if i + di >= n or j + dj >= n:
                    continue
                s = 1 if q.random() < .5 else -1
                z = dz() if s > 0 else affinity.scale(dz(), 1, -1, origin=(0, 0))
                z = affinity.rotate(z, -90, origin=(0, 0)) if di else z
                z = affinity.translate(z, a * (i + 1), a * (j + .5)) if di else affinity.translate(z, a * (i + .5), a * (j + 1))
                A, B = (i, j), (i + di, j + dj)
                if s < 0:
                    A, B = B, A
                ks[A[0]][A[1]] = ks[A[0]][A[1]].union(z)
                ks[B[0]][B[1]] = ks[B[0]][B[1]].difference(z)
    L = [prism(ks[i][j].buffer(-c), 0, 2.4) for i in range(n) for j in range(n)]
    m = Manifold.batch_boolean(L, OpType.Add)
    return [("puzzle|puzzle", m, n * n)]


@dom(895, "Dwanaście takich samych kotów 5 cm: uszy wchodzą między łapy tego wyżej, ogon w wycięcie obok.", "Twelve identical 5 cm cats: the ears fit between the paws above and the tail into the notch next door.", kam=(-80, 50), tyl=False)
def escher():
    a, b = 40.0, 46.0
    g_ = [(0, 0), (4, 0), (7, 11), (13, 5), (27, 5), (33, 11), (36, 0), (40, 0)]       # gora i dol: uszy
    s_ = [(0, 0), (0, 10), (6, 12), (9, 20), (5, 25), (0, 22), (0, 46)]                # boki: ogon
    k = Polygon([(x, y) for x, y in g_] + [(a + x, y) for x, y in s_[1:]] + [(x, b + y) for x, y in g_[::-1][1:]] + [(x, y) for x, y in s_[::-1][1:-1]]).buffer(0)
    k = gladko(k, .8)
    tw = unary_union([P(13, 37, 1.9, 20), P(27, 37, 1.9, 20), Polygon([(18, 32), (22, 32), (20, 29.6)]), LineString([(20, 30), (17, 27), (14.6, 28)]).buffer(.5), LineString([(20, 30), (23, 27), (25.4, 28)]).buffer(.5)])
    m = fazowany(k.buffer(-.14), 0, 3, .4) - prism(tw, 2.3, 9)
    return wiele("kot|cat", m, 12), suma(m.translate((a * (i % 4), b * (i // 4), 0)) for i in range(12))


@dom(896, "Pięć suwaków w jednej skrzynce. Każdy następny ruszy dopiero, gdy poprzedni jest wysunięty, a pod ostatnim jest schowek 5 x 1 cm.", "Five sliders in one tray. Each one moves only after the previous one, and a 5 x 1 cm hiding place waits under the last.", kam=(-68, 42), tyl=False, zmiany=ZM)
def suwaki5():
    w, L, sk, h = 16.0, 80.0, 14.0, 6.0
    W = 5 * w
    m = fazowany(box(-4, -4, W + 4, L + sk + 4).buffer(-2).buffer(2), 0, 13, .8) - klocek(0, W, 0, L + sk, 2 + 4, 40)
    m -= klocek(4 * w + 2, 5 * w - 2, 4, 58, 1.6, 9)
    s_ = []
    for i in range(5):
        g = box(w * i + .15, .2, w * i + w - .15, L - .2)
        if i < 4:                                                          # rowek po prawej na wypustke sasiada
            g = g.difference(box(w * i + w - 3.4, 40 - sk - .3, w * i + w + 1, 40 + 6.3))
        if i > 0:
            g = g.union(box(w * i - 3.0, 40, w * i + 1, 46))
        q = prism(gladko(g, .3), 0, h) + klocek(w * i + 4, w * i + w - 4, 8, 11, h - .1, h + 5)
        s_.append(q)
    c = prism(box(.3, .3, W - .3, L + sk - .3).difference(unary_union([box(w * i + 3.4, 7, w * i + w - 3.4, 12 + sk + .6) for i in range(5)])), 0, .1)
    # pokrywa wciska sie w skrzynke nad suwakami
    ok = unary_union([box(w * i + 3.2, 7.4, w * i + w - 3.2, 11.6 + sk) for i in range(5)])
    c = prism(box(.12, .12, W - .12, L + sk - .12).difference(ok), 0, .8 + .8)
    m2 = m
    wid = m2 + suma(q.translate((0, sk if i < 2 else 0, 6)) for i, q in enumerate(s_)) + c.translate((0, 0, 12.2))
    return [("skrzynka|tray", m2), ("pokrywa|cover", c)] + [(f"suwak_{i + 1}|slider_{i + 1}", q) for i, q in enumerate(s_)], wid


@dom(897, "Pudełko 11 x 8 cm. W wieku jest labirynt na kulkę 6 mm (`D`): przykryj go folią, kulka wychodzi dopiero na końcu.", "An 11 x 8 cm box. The lid holds a maze for a 6 mm ball (`D`): cover it with film, the ball only gets out at the end.", kam=(-65, 40), tyl=False)
def labirynt_wieko():
    D = 6.0
    nx, ny, a = 11, 8, 9.4
    q = np.random.default_rng(4)
    zob, st_, kr = {(0, 0)}, [(0, 0)], []
    while st_:
        x, y = st_[-1]
        s_ = [n for n in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)) if 0 <= n[0] < nx and 0 <= n[1] < ny and n not in zob]
        if not s_:
            st_.pop()
            continue
        n = s_[q.integers(len(s_))]
        kr.append(((x, y), n))
        zob.add(n)
        st_.append(n)
    X = lambda p: ((p[0] - (nx - 1) / 2) * a, (p[1] - (ny - 1) / 2) * a)
    r = D / 2 + .6
    ro = unary_union([LineString([X(u), X(v)]).buffer(r, cap_style=3) for u, v in kr])
    A, B = nx * a + 6, ny * a + 6
    v = fazowany(R(A, B, 5), 0, 9.4, .8) - prism(ro, 2.0, 20) - walec(r, 1.2, 9, *X((nx - 1, ny - 1)), n=32)
    v = v
    b = pudlo(R(A, B, 5), 40, 1.7, 1.6)
    v += prism(R(A - 3.7, B - 3.7, 3.3).difference(R(A - 6.6, B - 6.6, 2)), -4, .1)
    d = v
    return [("pudelko|box", b), ("labirynt|maze", (v - klocek(-200, 200, -200, 200, -9, 0))), ("kolnierz|collar", prism(R(A - 3.7, B - 3.7, 3.3).difference(R(A - 6.6, B - 6.6, 2)), 0, 8))], b + (v - klocek(-200, 200, -200, 200, -9, 0)).translate((0, 0, 40.2))


@dom(898, "Pięć pierścieni po dwanaście liter. Tubka otwiera się tylko na haśle, domyślnie KOTEK (w wersji angielskiej KITTY). Hasło zmienisz w pliku (`HASLO`). Schowek 14 mm.", "Five rings with twelve letters each. The tube opens only on the password, KITTY by default (`HASLO` in the source). A 14 mm hiding place.", kam=(-60, 22), tyl=False, zmiany=ZM)
def kryptex(en=False):
    HASLO = "KITTY" if en else "KOTEK"
    n, h, zb = 12, 12.0, 4.0
    r1, r2 = 9.6, 13.0                                                     # wnetrze i zewnetrze rury
    rz = 16.6                                                              # czubek zeba
    LIT = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    q = np.random.default_rng(2)
    H = 5 * h
    ru = walec(r2, 0, 8 + H + 7, n=96) + fazowany(P(0, 0, 23, 24), 0, 8, 1) - walec(r1, 2, 200, n=64) - klocek(0, 40, -zb / 2 - .3, zb / 2 + .3, 8.0, 200)
    # trzpien drukowany glowica w dol, zeby zeby mialy skos od spodu
    gl = fazowany(P(0, 0, 23, 24), 0, 8, 1) + walec(r1 - .35, 7.9, 8 + H + 4, n=64)
    zz = [8 + 7.2 + .4 + h * (4 - i) for i in range(5)]
    zab_ = lambda z: Manifold.batch_hull([klocek(0, rz, -zb / 2, zb / 2, z + 1.2, z + 3.4), klocek(0, r1 - .4, -zb / 2, zb / 2, z + 1.2 - (rz - r1), z + 3.4)])
    tr = gl + suma(zab_(z) for z in zz) - walec(7.0, 20, 200, n=48)
    out = []
    K = []
    for i, z in enumerate(HASLO):
        los = [l for l in q.permutation(list(LIT)) if l != z][:n - 1]
        lit = [z] + los
        p = fazowany(P(0, 0, 23, 24), 0, h - .3, .6)
        # dolna polowa trzyma zab, gorna to komora, w ktorej zab chodzi dookola
        p -= walec(r2 + .35, -1, 40, n=96) + Manifold.batch_hull([walec(rz + .6, 6.0, 40, n=96), walec(r2 + .3, 6.0 - (rz - r2), 6.0 - (rz - r2) + .1, n=96)])
        p -= klocek(0, rz + .6, -zb / 2 - .5, zb / 2 + .5, -1, 40)
        for j, l in enumerate(lit):
            p -= prism(N(l, 7, 8), -.8, 4).rotate((90, 0, 90)).translate((22.75, 0, h / 2)).rotate((0, 0, -30 * j))
        out.append((f"pierscien_{i + 1}|ring_{i + 1}", p))
        K.append(p)
    ko = fazowany(P(0, 0, 23, 24), 0, 5, .8) - walec(r2 + .06, -1, 40, n=96) - klocek(0, rz + .8, -zb / 2 - .5, zb / 2 + .5, -1, 40)
    wid = ru + suma(k.rotate((0, 0, 30 * [0, 2, 5, 1, 0][i])).translate((0, 0, 8.1 + h * i)) for i, k in enumerate(K)) + ko.translate((0, 0, 8.2 + H)) + tr.translate((70, 0, 0))
    return [("rura|tube", ru), ("trzpien|shaft", tr), ("kolnierz|collar", ko)] + out, wid


@dom(899, "Dwie tarcze z alfabetem. Przesuwasz wewnętrzną o ustaloną liczbę liter i szyfrujesz.", "Two dials with the alphabet. Shift the inner one by an agreed number of letters and encrypt.", kam=(-78, 50), tyl=False)
def cezar(en=False):
    L = "ABCDEFGHIJKLMNOPQRSTUVWXYZ" if en else "AĄBCĆDEĘFGHIJKLŁMNŃOÓPRSŚTUWYZŹŻ"
    n = len(L)
    f = lambda r, h: unary_union([przes(zmiesc(z, h, h), r * np.sin(2 * np.pi * i / n), r * np.cos(2 * np.pi * i / n), -360 * i / n) for i, z in enumerate(L)])
    a = fazowany(P(0, 0, 62, 160), 0, 3, .4) - prism(f(55, 7), 2.3, 9) - walec(3.2, -1, 9)
    b = fazowany(P(0, 0, 48.6, 160), 0, 2.4, .4) - prism(f(42.6, 5.6), 1.7, 9) - walec(3.2, -1, 9) + walec(4, 2.3, 7, 0, 26, n=32)
    k = walec(5.6, 0, 1.6) + walec(3.0, 1.5, 9, n=48) + walec(3.0, 7.4, 8.0, r2=3.6) + walec(3.6, 8.0, 9, r2=2.8) - klocek(-.6, .6, -9, 9, 4, 20)
    return [("tarcza|dial", a), ("srodek|inner", b), ("nit|rivet", k)], a.translate((0, 0, 1.7)) + b.rotate((0, 0, 360 / n * 3)).translate((0, 0, 4.8)) + k


@dom(900, "Klatka na monetę do 24 mm (`D`). Dno kręci się w drugą stronę niż każda śruba, jaką znasz, i to cały sekret.", "A cage for a coin up to 24 mm (`D`). The base turns the opposite way to every screw you know, and that's the whole secret.", kam=(-60, 24), tyl=False, zmiany=ZM)
def moneta():
    D = 24.0
    f = P(.8, 0, 17.2, 72)
    m = walec(21, 0, 3, n=96) - walec(6, -1, 9) + suma(klocek(15.4, 20.4, -2.2, 2.2, 0, 34).rotate((0, 0, 45 * i)) for i in range(8)) + walec(21, 33.9, 46, n=96) - walec(15.4, 3, 34, n=96)
    m -= skret(f.buffer(.38), 11, -360 * 11 / 3.4, co=.25).translate((0, 0, 35.2)) + Manifold.batch_hull([walec(15.4, 33.8, 33.9, n=96), walec(16.4, 35.2, 35.3, n=96)])
    d = walec(20.8, 0, 3, n=96) + skret(f, 8, -360 * 8 / 3.4, co=.25).translate((0, 0, 2.9)) - prism(P(0, 0, 5), -1, .7)
    return [("klatka|cage", m), ("dno|base", d)], (m.rotate((180, 0, 0)).translate((0, 0, 49)) + d) + walec(D / 2 - .5, 0, 2, n=64).rotate((74, 0, 0)).translate((0, 2, 23))


@dom(901, "Dwadzieścia cztery ogniwa, które spinasz na klik. Drukujesz na płasko, rozepniesz podważając paznokciem.", "Twenty-four links that click together. They print flat and come apart if you pry them with a nail.", kam=(-62, 32), tyl=False, zmiany=ZM)
def lancuch():
    g = gladko(P(-8, 0, 6).union(P(8, 0, 6)).union(box(-8, -6, 8, 6)).difference(unary_union([P(0, 11.6, 8.4), P(0, -11.6, 8.4)])), .4)
    m = fazowany(g, 0, 3.6, .5) - walec(3.05, -1, 9, 8, 0, n=48) - walec(3.05, -1, .9, 8, 0, r2=2.6, n=48) + walec(2.75, 3.5, 7.0, -8, 0, n=48) + walec(2.75, 7.0, 7.5, -8, 0, r2=3.2, n=48) + walec(3.2, 7.5, 8.4, -8, 0, r2=2.4, n=48) - klocek(-8.5, -7.5, -5, 5, 4.6, 20)
    wid, x = Manifold(), 0
    for i in range(12):
        wid += m.translate((-16 * i, 0, 0)) if i % 2 == 0 and False else m.rotate((0, 0, 0)).translate((-16.0 * i, 0, 3.8 * (0 if i % 2 == 0 else 0)))
    q = np.linspace(0, 2 * np.pi, 13)[:-1]
    R_ = 8 / np.sin(np.pi / 12)
    wid = suma(m.rotate((0, 0, np.degrees(a) + 90)).translate((R_ * np.cos(np.pi / 12) * np.cos(a), R_ * np.cos(np.pi / 12) * np.sin(a), 3.8 * i)) for i, a in enumerate(q[:9]))
    return wiele("ogniwo|link", m, 24), wid


@dom(902, "Sto dwadzieścia kółek 12 mm ze szczeliną. Przekładasz jedno przez cztery sąsiednie, na serial i odpoczynek. PETG mniej pęka.", "A hundred and twenty 12 mm split rings. Link each one through its four neighbours, a job for a TV evening. PETG breaks less.", kam=(-66, 40), tyl=False, zmiany=ZM)
def kolczuga():
    k = prism(P(0, 0, 6.2, 24).difference(P(0, 0, 4.0, 24)).difference(box(0, -.75, 9, .75)), 0, 2)
    c = suma(k.rotate((28 if (i + j) % 2 else -28, 0, 0)).translate((9.2 * i, 7.2 * j, 4)) for i in range(8) for j in range(6))
    return wiele("kolko|ring", k, 120), c


@dom(903, "Osiem kostek 24 mm na ośmiu zawiasach. Obracasz w nieskończoność i zawsze wracasz do sześcianu. Układ zawiasów sprawdzony w programie.", "Eight 24 mm cubes on eight hinges. Turn it forever and it always returns to a cube. The hinge layout was checked in a simulation.", kam=(-58, 30), tyl=False, zmiany=ZM)
def nieskonczona():
    a, sc = 24.0, 4.6
    cyk = [(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0), (0, 1, 1), (1, 1, 1), (1, 0, 1), (0, 0, 1)]
    w = (0, 1, 0, 2, 1, 0, 1, 2)
    c = np.array(cyk) * 2 + 1
    H = []
    for i in range(8):
        A, B = c[i], c[(i + 1) % 8]
        d, m = (B - A) // 2, (A + B) // 2
        ax = [k for k in range(3) if d[k] == 0]
        op = []
        for o in ax:
            j = [k for k in ax if k != o][0]
            for s in (-1, 1):
                p = m.copy()
                p[j] += s
                op.append((p, o))
        H.append(op[w[i]])
    baza = Manifold.batch_hull([klocek(-a / 2 + (0 if k == 0 else sc), a / 2 - (0 if k == 0 else sc), -a / 2 + (0 if k == 1 else sc), a / 2 - (0 if k == 1 else sc), -a / 2 + (0 if k == 2 else sc), a / 2 - (0 if k == 2 else sc)) for k in range(3)])
    baza = baza.scale((.985, .985, .985))
    ro, L = 2.95, a - 2 * sc - .6
    OS = {0: (0, 90, 0), 1: (-90, 0, 0), 2: (0, 0, 0)}
    def tul(z0, z1, o, p, srodek, r=ro):
        b = walec(r, z0, z1, n=24).rotate(OS[o]).translate(tuple(p))
        if r < ro:
            return b
        ku = np.array(p) * 1.0
        d = -np.sign(ku) * (np.arange(3) != o)
        jad = klocek(-1.6, 1.6, -1.6, 1.6, z0, z1).rotate(OS[o]).translate(tuple(np.array(p) + d * 4.4))
        return Manifold.batch_hull([b, jad])
    czesci, wid = [], Manifold()
    for i in range(8):
        m = baza
        osie = []
        for k, rola in ((i, 0), ((i - 1) % 8, 1)):
            p, o = H[k]
            q = (p - c[i]) * a / 2.0
            q = q * (np.arange(3) != o)
            u = L / 3
            if rola == 0:
                m += tul(-L / 2, -u / 2 - .2, o, q, None) + tul(u / 2 + .2, L / 2, o, q, None)
                m -= klocek(-ro - .5, ro + .5, -ro - .5, ro + .5, -u / 2 - .2, u / 2 + .2).rotate(OS[o]).translate(tuple(q)) ^ walec(ro + .45, -u, u, n=24).rotate(OS[o]).translate(tuple(q))
            else:
                m -= walec(ro + .45, -L, L, n=24).rotate(OS[o]).translate(tuple(q)) - walec(ro + .45, -u / 2 + .2, u / 2 - .2, n=24).rotate(OS[o]).translate(tuple(q))
                m += tul(-u / 2 + .2, u / 2 - .2, o, q, None)
            m -= walec(1.42, -L, L, n=16).rotate(OS[o]).translate(tuple(q))
            osie.append((q, o))
        wid += m.translate(tuple(c[i] * a / 2.0))
        # do druku: jeden zawias pionowo, drugi u gory
        naj = None
        for rx in range(4):
            for ry in range(4):
                for rz in range(2):
                    r = m.rotate((90 * rx, 0, 0)).rotate((0, 90 * ry, 0)).rotate((90 * rz, 0, 0)) if rz else m.rotate((90 * rx, 0, 0)).rotate((0, 90 * ry, 0))
                    b = r.bounding_box()
                    dol = r.slice(b[2] + .3).area()
                    if naj is None or dol > naj[0] + 1:
                        naj = (dol, r.translate((0, 0, -b[2])))
        czesci.append((f"kostka_{i + 1}|cube_{i + 1}", naj[1]))
    pr = drazek(L - .2, 1.3)
    return czesci + wiele("kolek|pin", pr, 8), wid
