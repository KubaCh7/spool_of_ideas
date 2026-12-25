"""71-80: gry i lamiglowki."""
from .wspolne import *  # noqa: F403


@projekt(71, "statki", "battleships", 20, kam=(-60, 46), tyl=False,
         uz=("Na każdego gracza: plansza z dwoma polami 8 x 8, pięć statków (4, 3, 3, 2, 2) i kołki. Wysokie kołki to trafienia, niskie to pudła. Zasłońcie się książką.", "Each player gets a board with two 8 x 8 grids, five ships (4, 3, 3, 2, 2) and pegs. Tall pegs are hits, low ones are misses. Put a book between you."))
def statki():
    p, n = 9.4, 8
    w = n * p + 9
    g = R(2 * w, w + 2, 5)
    m = fazowany(g, 0, 3.4, .6)
    dz, li = [], []
    for s in (-1, 1):
        cx = s * w / 2 + 1.6
        for i in range(n):
            q = (i - (n - 1) / 2) * p
            li.append(przes(affinity.translate(napis("ABCDEFGH"[i], 3.6), 0, -1.8), cx + q, w / 2 - 3.4))
            li.append(przes(affinity.translate(napis(str(i + 1), 3.6), 0, -1.8), cx - n * p / 2 - 2.6, 1.2 - q - 2.6))
            for j in range(n):
                dz.append(P(cx + q, (j - (n - 1) / 2) * p - 1.6, 1.85, 16))
    m -= prism(unary_union(dz), -1, 9) + prism(unary_union(li).union(box(-.4, -w / 2 + 3, .4, w / 2 - 3)), 2.8, 9)
    out = [("plansza_1|board_1", m), ("plansza_2|board_2", m)]
    S = []
    for k in (4, 3, 3, 2, 2):
        L = k * p
        s = Polygon([(-L / 2 + 1, -3.3), (L / 2 - 4, -3.3), (L / 2 - .6, 0), (L / 2 - 4, 3.3), (-L / 2 + 1, 3.3)])
        t = fazowany(gladko(s, .5), 0, 3.6, .6) - prism(unary_union([P((i - (k - 1) / 2) * p, 0, 1.9, 24).difference(P((i - (k - 1) / 2) * p, 0, 1.2, 24)) for i in range(k)]), -1, .6)
        t += suma(walec(1.68, 3.5, 6.6, x, 0, r2=1.6, n=24) for x in (-(k - 1) / 2 * p, (k - 1) / 2 * p))
        S.append(t)
    for g_ in (1, 2):
        out += [(f"statek_{g_}{'abcde'[i]}|ship_{g_}{'abcde'[i]}", t) for i, t in enumerate(S)]
    kol = lambda h: walec(2.9, 0, h, n=24) + walec(1.7, h - .1, h + 3.4, r2=1.6, n=24)
    out += [(f"trafienia_{i}|hits_{i}", suma(kol(4.2).translate((7.4 * (q % 9), 7.4 * (q // 9), 0)) for q in range(18)), 18) for i in (1, 2)]
    out += [(f"pudla_{i}|misses_{i}", suma(kol(1.4).translate((7.4 * (q % 9), 7.4 * (q // 9), 0)) for q in range(27)), 27) for i in (1, 2)]
    wid = m + suma(t.rotate((180, 0, 0)).rotate((0, 0, 90 * (i % 2))).translate((-w / 2 + 1.6 + x * p, y * p - 1.6, 7.0)) for i, (t, x, y) in enumerate(zip(S, (0, -3.5, -.5, 2.5, 1), (2.5, 0, -.5, -2, -3.5))))
    wid += suma(kol(4.2 if i % 3 == 0 else 1.4).rotate((180, 0, 0)).translate((w / 2 + 1.6 + (x - 3.5) * p, (y - 3.5) * p - 1.6, 3.4 + (4.2 if i % 3 == 0 else 1.4))) for i, (x, y) in enumerate(((1, 6), (2, 6), (4, 3), (4, 4), (6, 1), (0, 2), (3, 0))))
    return out, wid


@projekt(72, "cztery-w-rzedzie", "four-in-a-row", 20, kam=(-62, 20),
         uz=("Wciśnij nóżki, włóż od spodu listwę i wrzucajcie żetony od góry. Po grze wyciągnij listwę, a żetony wypadną. Jeden gracz ma gładkie, drugi z dziurką.", "Press the feet on, slide the bar in at the bottom and drop the discs from the top. After the game pull the bar out and the discs fall down. One player has plain discs, the other has discs with a hole."))
def cztery():
    p, r, k, w = 17.0, 7.6, 7, 6
    W, H, sl, sc = k * p + 3, w * p + 7, 4.0, 1.5
    gl = sl + 2 * sc
    m = fazowany(R(W, gl, 1.2), 0, H, .5)                                   # drukowane do gory nogami: z = 0 to gora planszy
    for i in range(k):
        x = (i - (k - 1) / 2) * p
        m -= klocek(x - 7.95, x + 7.95, -sl / 2, sl / 2, -1, H + 1)
        m -= bok(Polygon([(-sl / 2 - 1, -.1), (sl / 2 + 1, -.1), (sl / 2, 1.2), (-sl / 2, 1.2)]), x - 7.95, x + 7.95)
        for j in range(w):
            z = 1.5 + (j + .5) * p
            m -= przod(P(x, z, 5.7, 40).union(Polygon([(x - 4, z + 4), (x + 4, z + 4), (x, z + 8)]).intersection(box(-99, 0, 99, z + 6.6))), -9, 9)
    zl = H - 3.4
    m -= klocek(-W / 2 - 1, W / 2 + 1, -1.75, 1.75, zl - 1.6, zl + 1.6)
    for s in (-1, 1):
        m += Manifold.batch_hull([klocek(min(s * (W / 2 - 1.5), s * W / 2), max(s * (W / 2 - 1.5), s * W / 2), -gl / 2 + .5, gl / 2 - .5, H - 40, H + 14), klocek(min(s * W / 2, s * (W / 2 + 7)), max(s * W / 2, s * (W / 2 + 7)), -gl / 2 + .5, gl / 2 - .5, H - 30, H + 14)])
        a, b = sorted((s * (W / 2 - 3), s * (W / 2 + 9)))
        m -= klocek(a, b, -1.75, 1.75, zl - 1.6, zl + 1.6)
    st = fazowany(R(14, 58, 5), 0, 9, .8) - klocek(-4.4, 4.4, -gl / 2 + .38, gl / 2 - .38, -1, 20)
    li = klocek(0, W + 26, -1.5, 1.5, 0, 2.8) + klocek(0, 4, -5, 5, 0, 2.8)
    z1 = fazowany(P(0, 0, r, 64), 0, 3, .5) - prism(P(0, 0, 5.4).difference(P(0, 0, 4.5)), 2.4, 9)
    z2 = fazowany(P(0, 0, r, 64), 0, 3, .5) - walec(3.4, -1, 9)
    kr = lambda z: suma(z.translate((16.4 * (i % 7), 16.4 * (i // 7), 0)) for i in range(21))
    st1 = m.rotate((180, 0, 0)).translate((0, 0, H + 14))
    wid = st1 + suma(st.translate((s * (W / 2 + 2.75), 0, 0)) for s in (-1, 1)) + li.translate((-W / 2 - 12, 0, 14 + 3.4 - 1.4))
    for i, j, t in ((0, 0, 1), (1, 0, 2), (2, 0, 1), (3, 0, 1), (4, 0, 2), (3, 1, 2), (2, 1, 2), (4, 1, 1), (3, 2, 1), (2, 2, 2)):
        q = (z1 if t == 1 else z2).rotate((90, 0, 0)).translate(((i - 3) * p, 1.5, 14 + 5.5 + r + j * 15.4))
        wid += q
    return [("plansza|frame", m), ("nozka_1|foot_1", st), ("nozka_2|foot_2", st), ("listwa|bar", li), ("zetony_gladkie|plain_discs", kr(z1), 21), ("zetony_z_dziurka|holed_discs", kr(z2), 21)], wid


@projekt(73, "szachy", "chess", 16, kam=(-70, 32), tyl=False,
         uz=("32 figury. Jedna strona jest gładka, druga ma dwa rowki dookoła. Plansza z polami od 28 mm.", "32 pieces. One side is smooth, the other has two grooves around it. Use a board with squares of at least 28 mm."))
def szachy():
    O = lambda pk, n=8: obrot([(0, 0)] + pk + [(0, pk[-1][1])], n)
    dol = lambda r: [(r - .8, 0), (r, .8), (r, 4), (r - 2.4, 6)]
    pion = O(dol(9) + [(4, 15), (6, 16.4), (3.4, 18), (5.6, 21), (5.6, 24), (3, 27.4)])
    wieza = O(dol(10) + [(6, 20), (8, 23), (8, 29)]) - walec(4.6, 26, 40, n=8) - suma(klocek(-1.4, 1.4, -20, 20, 26.6, 40).rotate((0, 0, a)) for a in (22.5, 112.5))
    gon = O(dol(10) + [(4.4, 21), (7, 22.6), (4, 24.4), (6.6, 29), (5.4, 33.4), (1.6, 38), (1.8, 39.4), (.8, 40.6)]) - (klocek(-20, 20, 0, 1.6, 30, 50).rotate((35, 0, 0)).translate((0, 17, 6)) ^ walec(20, 28, 38))
    het = O(dol(11) + [(4.8, 27), (7.6, 28.8), (4.8, 30.6), (8.4, 38)]) - walec(5.4, 36, 50, n=8) - suma(walec(1.8, 35.5, 50, 8.4 * np.cos(a), 8.4 * np.sin(a), n=12) for a in np.radians(np.arange(0, 360, 45))) + O([(5.2, 34), (5.2, 37), (1.6, 41.6), (2, 43), (.8, 44.4)])
    krol = O(dol(11) + [(5, 30), (8, 31.8), (5, 33.6), (8, 41), (3, 44.4)]) + klocek(-1.3, 1.3, -1.3, 1.3, 43, 52) + Manifold.batch_hull([klocek(-1.3, 1.3, -1.3, 1.3, 44.6, 44.7), klocek(-3.6, 3.6, -1.3, 1.3, 47, 49.4)])
    kn = Polygon([(-6.4, 5), (6, 5), (6.6, 12), (4.4, 19), (5.6, 26), (3.0, 31.6), (.8, 34.4), (.2, 31.8), (-3.6, 28.6), (-8.6, 25.6), (-8.2, 23.6), (-3.2, 18.4), (-3.6, 16), (-6.4, 12)])
    kon = O(dol(10)) + fazowany(gladko(kn, .6), 0, 8.4, 1.6).transform(XZ).translate((0, 4.2, 0))
    kon -= przod(P(-2.0, 26.4, .9, 12), -9, 9) + suma(przod(LineString([(6.6, 14.6 + 4 * i), (3.4, 13 + 4 * i)]).buffer(.5), -9, 9) for i in range(5))
    typy = (("pion", "pawn", pion, 8, 9), ("wieza", "rook", wieza, 2, 10), ("kon", "knight", kon, 2, 10), ("goniec", "bishop", gon, 2, 10), ("hetman", "queen", het, 1, 11), ("krol", "king", krol, 1, 11))
    out = []
    for str_, st_en in (("gladki", "smooth"), ("w_paski", "striped")):
        for n, e, m, ile, r in typy:
            if str_ != "gladki":
                m = m - obrot([(r - .8, 1.5), (r + 3, .9), (r + 3, 2.9), (r - .8, 2.3)], 8) - obrot([(r - .8, 3.0), (r + 3, 3.0), (r + 3, 3.9), (r - .8, 3.7)], 8)
            out += [(f"{n}_{str_}_{i + 1}|{e}_{st_en}_{i + 1}", m) for i in range(ile)]
    w = {q[0].split("_")[0] + ("p" if "paski" in q[0] else "g"): q[1] for q in out}
    rz = "wieza kon goniec hetman krol goniec kon wieza".split()
    wid = suma(w[n + "g"].rotate((0, 0, 90 if n == "kon" else 0)).translate((25 * i, 0, 0)) for i, n in enumerate(rz)) + suma(w["piong"].translate((25 * i, -25, 0)) for i in range(8))
    wid += suma(w["pionp"].translate((25 * i, -62, 0)) for i in range(8))
    return out, wid


@projekt(74, "domino", "dominoes", 20, kam=(-60, 36),
         uz=("28 kostek od 0-0 do 6-6. Po grze wkładasz je na sztorc do pudełka, dwa rzędy po 14.", "28 tiles from 0-0 to 6-6. After the game they stand on edge in the box, two rows of 14."))
def domino():
    a, b, t = 36.0, 18.0, 5.0
    U = {0: [], 1: [4], 2: [0, 8], 3: [0, 4, 8], 4: [0, 2, 6, 8], 5: [0, 2, 4, 6, 8], 6: [0, 2, 3, 5, 6, 8]}
    oczka = lambda n, x: [P(x + 4.6 * (i % 3 - 1), 4.6 * (i // 3 - 1), 1.55, 20) for i in U[n]]
    k0 = fazowany(R(a, b, 2.4), 0, t, .7) - klocek(-.45, .45, -6.8, 6.8, t - .7, 9)
    out = []
    for i in range(7):
        for j in range(i, 7):
            q = oczka(i, -a / 4) + oczka(j, a / 4)
            out.append((f"kostka_{i}{j}|tile_{i}{j}", k0 - prism(unary_union(q), t - .9, 9) if q else k0))
    m, v = z_wiekiem(71.5, 74, b + .6)
    m += klocek(-36, 36, -.4, .4, 1, 9)
    wid = m + v.translate((44, 0, b + 1.9)) + suma(out[i][1].rotate((0, 0, 20 * (-1) ** n)).translate((-12 + 40 * n, -78, 0)) for n, i in enumerate((27, 12, 20)))
    return out + [("pudelko|box", m), ("wieko|lid", v)], wid


@projekt(75, "mankala", "mancala", 20, kam=(-62, 42), tyl=False,
         uz=("Złącz połówki na zatrzask i włóż po cztery kamyki do każdego małego dołka. Zasady kalaha są w internecie, uczy się ich w dwie minuty.", "Click the halves together and put four pebbles in each small pit. Look up the rules of kalah online, they take two minutes to learn."))
def mankala():
    L, D, h = 112.0, 92.0, 13.0
    cz = Polygon([(-7, -.1), (-10, 8), (10, 8), (7, -.1)])
    g = box(-L + 0, -D / 2, 0, D / 2)
    g = g.difference(box(-L, -D / 2, 0, D / 2).difference(box(-L, -D / 2, 60, D / 2).buffer(-9).buffer(9, 24)))
    g = g.union(przes(gladko(cz, .5), -.1, 23, -90)).difference(przes(cz.buffer(.15), 0, -23, 90))
    m = fazowany(g, 0, h, .9)
    dol = lambda rx, ry: Manifold.sphere(1, 96).scale((rx, ry, 11))
    for i in range(3):
        for s in (-1, 1):
            m -= dol(12.6, 17.5).translate((-15 - 27.4 * i, s * 22, h + .8))
    m -= dol(9.6, 37).translate((-L + 14.4, 0, h + .8))
    o = obrot([(0, 0), (3.2, 0), (5, 1.9), (5, 3.6), (3, 5.6), (0, 5.8)], 7)
    kam = suma(o.rotate((0, 0, 23 * i)).translate((11.6 * (i % 12), 11.6 * (i // 12), 0)) for i in range(48))
    wid = m + m.rotate((0, 0, 180))
    rng = np.random.default_rng(3)
    for s in (-1, 1):
        for i in range(6):
            x = (15 + 27.4 * (i % 3)) * (1 if i > 2 else -1)
            wid += suma(o.rotate((0, 0, float(rng.uniform(0, 50)))).translate((x + 5.4 * dx, s * 22 + 5.6 * dy, 3.2)) for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1)))
    return [("polowa_1|half_1", m), ("polowa_2|half_2", m), ("kamyki|pebbles", kam, 48)], wid


ZNAKI = "☀☂☃★☎☕ ☘☠☯♚♛♞ ♥♫⚑⚓⚔⚖ ⚙⚡⚽✂✈✉ ✎❄⌚⌛⌂♨ ☾☁♿⚛☄✿ ♣♠☹☺☝✌ ⚒⛵♻⚗☣⚠ ❓❗➹♜⚐☮".split()


@projekt(76, "kostki-z-obrazkami", "story-cubes", 16, kam=(-55, 34),
         uz=("Rzuć wszystkie dziewięć kostek i wymyśl historię, w której jest każdy obrazek. Można po jednym zdaniu na zmianę.", "Roll all nine cubes and make up a story that uses every picture. You can take turns, one sentence each."))
def obrazki():
    from matplotlib import font_manager as fm
    ft = fm.get_font(fm.findfont("DejaVu Sans"))
    a, out = 19.0, []
    for i, zn in enumerate(ZNAKI):
        m = Manifold.batch_hull([prism(R(a - 2, a - 2, 2), 0, .1), prism(R(a, a, 2.4), 1, a - 1), prism(R(a - 2, a - 2, 2), a - .1, a)])
        zn = [c if ft.get_char_index(ord(c)) else "★" for c in zn]
        assert len(zn) == 6, zn
        S = [prism(symbol(c, 11.5).buffer(.12), -.6, 2) for c in zn]
        h = a / 2
        m -= S[0].translate((0, 0, a)) + S[5].rotate((180, 0, 0))
        for k in range(4):
            m -= S[k + 1].transform(np.array([[1, 0, 0, 0], [0, 0, -1, -h], [0, 1, 0, h]], float)).rotate((0, 0, 90 * k))
        m = max(m.decompose(), key=lambda q: q.volume())
        out.append((f"kostka_{i + 1}|cube_{i + 1}", m))
    return out, rowno([m for _, m in out], 26, 3)


@projekt(77, "wieza-do-kosci", "dice-tower", 20, kam=(-58, 24),
         uz=("Wrzucasz kości od góry, odbijają się od trzech ramp i wypadają na tacę. Taca wsuwa się pod wieżę.", "Drop the dice in at the top, they bounce off three ramps and roll out onto the tray. The tray slides under the tower."))
def wieza_kosci():
    a, h, s = 72.0, 142.0, 1.7
    zew = R(a, a, 5)
    m = fazowany(zew, 0, h, .6) - prism(R(a - 2 * s, a - 2 * s, 4), -1, h + 1)
    w = a / 2 - s + .1
    for z, k in ((102, 1), (66, -1), (30, 1)):                             # rampy 45 stopni, na zmiane
        d = 44
        r = Polygon([(k * w, z), (k * (w - d), z - d), (k * (w - d), z - d - 2.4), (k * w, z - 2.4)]).buffer(0)
        m += bok(r.intersection(box(-w, .0, w, 200)), -w, w)
    m -= przod(Polygon([(-24, -1), (24, -1), (24, 20), (0, 44), (-24, 20)]), -60, -w + 6)
    for i in range(6):                                                     # blanki
        for q in (0, 90):
            m -= klocek(-27 + 10.8 * i - 2.7, -27 + 10.8 * i + 2.7, -60, 60, h - 9, h + 5).rotate((0, 0, q))
    for q in range(1, 4):                                                  # strzelnice
        for z in (62, 98):
            m -= przod(Polygon([(-2, z), (2, z), (2, z + 12), (0, z + 16), (-2, z + 12)]), -60, -a / 2 + .9).rotate((0, 0, 90 * q))
    mur = []
    for r_ in range(13):
        for c in range(-3, 4):
            mur.append(box(c * 13 + (r_ % 2) * 6.5 - .35, 8 + 9.6 * r_, c * 13 + (r_ % 2) * 6.5 + .35, 17.6 + 9.6 * r_))
        mur.append(box(-60, 8 + 9.6 * r_ - .35, 60, 8 + 9.6 * r_ + .35))
    mur = unary_union(mur).intersection(box(-a / 2 + 5, 6, a / 2 - 5, h - 12))
    for q in range(4):
        m -= przod(mur, -60, -a / 2 + .5).rotate((0, 0, 90 * q))
    t = fazowany(R(a + 8, 150, 6), 0, 18, .6) - prism(R(a + 8 - 2 * s, 150 - 2 * s, 4.4), 1.2, 30)
    t = t.translate((0, -34, 0))
    m = max(m.decompose(), key=lambda q: q.volume())
    return [("wieza|tower", m), ("taca|tray", t)], t + m.translate((0, 0, 1.3))


@projekt(78, "podstawka-na-karty", "card-holder", 20, kam=(-60, 30),
         uz=("Dwa łuki, każdy ma dwie pochylone szczeliny na pięć, sześć kart. Dla dwóch graczy albo dla jednego z dużą ręką.", "Two arcs, each with two slanted slots for five or six cards. For two players, or for one with a big hand."))
def karty():
    r = 190.0
    luk = lambda r0, r1, k: Polygon([(r0 * np.sin(q), r0 * np.cos(q) - r) for q in np.linspace(-k, k, 60)] + [(r1 * np.sin(q), r1 * np.cos(q) - r) for q in np.linspace(k, -k, 60)])
    m = fazowany(gladko(luk(r - 17, r + 17, .40), 4), 0, 20, 1.0)
    for d in (-7.5, 5.5):
        s = prism(luk(r + d - .85, r + d + .85, .6), 0, 40).transform(np.array([[1, 0, 0, 0], [0, 1, .24, 0], [0, 0, 1, 0]], float)).translate((0, 0, 4))
        m -= s
    return [("podstawka_1|holder_1", m), ("podstawka_2|holder_2", m)]


@projekt(79, "skrzynka-z-sekretem", "secret-box", 20, kam=(-58, 28),
         uz=("Sztuczka: w wieku są dwa luźne kołki, które grawitacja wpycha w dziurki w ścianach. Trzeba odwrócić skrzynkę do góry dnem i dopiero wtedy przesunąć wieko. Składanie: połóż wieko do góry nogami, wrzuć kołki w dziurki i wsuń na nie odwróconą skrzynkę.", "The trick: two loose pins in the lid are pulled by gravity into holes in the walls. You have to turn the box upside down and only then slide the lid. Assembly: put the lid upside down, drop the pins into its holes and slide the upside-down box onto it."))
def sekret():
    w, d, h, sw, sk = 72.0, 46.0, 36.0, 8.0, 3.0
    W, D = w + 2 * sk, d + 2 * sw
    m = fazowany(R(W, D, 3), 0, h, .8).trim_by_plane((0, 0, 1), 0) - klocek(-w / 2, w / 2, -d / 2, d / 2, 1.6, h + 9)
    jas = lambda c: Polygon([(-d / 2 - c, h + .1), (d / 2 + c, h + .1), (d / 2 + c, h - .8), (d / 2 + 2.6 + c, h - 3.4), (d / 2 + 2.6 + c, h - 4.6), (d / 2 + c, h - 7.2), (-d / 2 - c, h - 7.2), (-d / 2 - 2.6 - c, h - 4.6), (-d / 2 - 2.6 - c, h - 3.4), (-d / 2 - c, h - .8)])
    m -= bok(jas(.2), -w / 2 - .2, W)
    for s in (-1, 1):
        m -= walec(2.83, h - 6.5, h + 1, -14, s * (d / 2 + 4.87), n=32)
    p = fazowany(R(W, D, 3), 0, 9, .9)                                      # wieko: gora na stole
    j = bok(affinity.translate(affinity.scale(jas(0), 1, -1, origin=(0, 0)), 0, h).union(box(-d / 2, -.2, d / 2, .5)), -w / 2, W / 2 - .3)
    j = j ^ klocek(-w / 2 + .2, W / 2 - .3, -40, 40, 0, 6.6)
    v = p + j.translate((0, 0, 8.9))
    for s in (-1, 1):
        v -= walec(2.93, 1.4, 20, -14, s * (d / 2 + 4.87), n=32)
    k = prism(plaski(KWIATY["roza"](17), 1.0, True), -1, .7)
    v -= k
    kol = walec(2.5, 0, 6.4, n=32) + walec(2.5, 6.3, 7.0, r2=2.0, n=32)
    zam = v.rotate((180, 0, 0)).translate((0, 0, h + 9))
    assert (zam ^ m).volume() < .5, (zam ^ m).volume()
    assert all((zam.translate((s, 0, 0)) ^ m).volume() < .5 for s in (5, 30, 60)), "wieko nie wychodzi"
    return [("skrzynka|box", m), ("wieko|lid", v), ("kolek_1|pin_1", kol), ("kolek_2|pin_2", kol)], m + zam.translate((26, 0, 0))


@projekt(80, "przesuwanka-pietnastka", "fifteen-puzzle", 16, kam=(-75, 52), tyl=False,
         uz=("Wychodzi z drukarki już złożona i ułożona. Poruszaj najpierw kafelkiem przy pustym polu, aż puści, potem kolejnymi. Pomieszaj i układaj.", "It comes off the printer assembled and solved. First wiggle the tile next to the empty space until it breaks free, then the others. Shuffle and solve."))
def pietnastka():
    a, l, h, g = 20.0, .32, 8.0, 2.2
    sk = lambda q, z0, z1, d0, d1: prism(q, 0, z1 - z0).transform(np.array([[1, 0, (d1 - d0) / (z1 - z0), d0], [0, 1, (d1 - d0) / (z1 - z0), d0], [0, 0, 1, z0]], float))
    V = lambda q: sk(q, 0, h / 2, 0, g) + sk(q, h / 2 - .001, h, g, 0)
    kaf = box(l / 2, l / 2, a - l / 2, a - l / 2).buffer(-1.0).buffer(1.0, 8)
    W = 4 * a
    out = Manifold()
    for i in range(15):
        x, y = (i % 4) * a, (3 - i // 4) * a
        k = V(kaf)
        k = grawer(k, str(i + 1), 8.4, a / 2, a / 2, h, .8)
        k -= prism(kaf.difference(kaf.buffer(-.5)), h - .4, h + 1) + prism(kaf.difference(kaf.buffer(-.35)), -1, .3)
        out += k.translate((x, y, 0))
    r = fazowany(affinity.translate(R(W + 15, W + 15, 5), W / 2 + g / 2, W / 2 + g / 2), 0, h, 1.0)
    dz = box(-l / 2, -l / 2, W + l / 2, W + l / 2)
    r -= V(dz) + prism(dz.buffer(.3), -1, .3) + prism(dz, h - .01, h + 5)
    assert luz(r, out) > .2, luz(r, out)
    return [("przesuwanka|puzzle", r + out, 16)]
