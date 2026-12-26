"""Zabawki: 926-950."""
from .domowe import *  # noqa: F403
from .salon import _kot
from .mechanizmy import oska, galka, zebate

ZM = {**TYL, "wall_loops": "4"}
MOC = {**TYL, "wall_loops": "6", "sparse_infill_density": "25%"}
LEKKI = {**TYL, "wall_loops": "3", "sparse_infill_density": "8%"}
NIE = (" Na wydruku jeszcze niesprawdzone.", " Not yet tested on a real print.")
MALE = (" Małe części, nie dla dzieci do 3 lat.", " Small parts, not for children under 3.")
N = lambda t, h, w, x=0.0, y=0.0, k=0.0: przes(zmiesc(t, h, w), x, y, k)
WY = np.array([[0, 0, 1, 0], [1, 0, 0, 0], [0, 1, 0, 0]], float)


@dom(926, "Prosta, zakręt, lejek i cztery słupki na kulkę do 16 mm. Elementy łączysz językiem i wycięciem, a wysokość robisz słupkami. Wydrukuj plik kilka razy.", "A straight, a curve, a funnel and four posts for a ball up to 16 mm. Sections join with a tongue and notch and the posts set the height. Print the file a few times.", kam=(-60, 34), tyl=False)
def tor():
    W, D = 26.0, 18.0
    pr = Polygon([(-W / 2, 0), (W / 2, 0), (W / 2, 13), (D / 2 + 1, 13), (D / 2 + 1, 9), (4, 3.4), (-4, 3.4), (-D / 2 - 1, 9), (-D / 2 - 1, 13), (-W / 2, 13)])
    jz = lambda c: Polygon([(-4 - c, -.1), (4 + c, -.1), (6 + c, 7 + c), (-6 - c, 7 + c)])
    gn = walec(5.15, -1, 2.2, n=8)
    p = bok(pr, 0, 110) - prism(affinity.rotate(jz(.2), -90, origin=(0, 0)), -1, 3.41) + prism(affinity.translate(affinity.rotate(jz(0), -90, origin=(0, 0)), 110, 0), 0, 3.0)
    p -= gn.translate((20, 0, 0)) + gn.translate((90, 0, 0))
    r = 52.0
    z = obrot([(r + x, y) for x, y in pr.exterior.coords[:-1]], 160) ^ prism(Polygon([(0, 0), (200, 0), (200, 200), (0, 200)]), -1, 60)
    z = z - prism(affinity.translate(jz(.2), r, 0), -1, 3.41) + prism(affinity.translate(affinity.rotate(jz(0), 90, origin=(0, 0)), 0, r), 0, 3.0)
    z -= gn.translate((r * np.cos(np.radians(25)), r * np.sin(np.radians(25)), 0)) + gn.translate((r * np.cos(np.radians(65)), r * np.sin(np.radians(65)), 0))
    l = obrot([(11, 0), (13, 0), (13, 8), (46, 30), (46, 42), (44, 42), (44, 31), (11, 9)], 128) + suma(klocek(-2, 2, 12, 34, 0, 20).rotate((0, 0, k)) for k in ()) + obrot([(13, 0), (20, 0), (20, 2), (13, 8)], 96)
    s_ = walec(9, 0, 1.6, n=8) + walec(7, 1.5, 44, n=8) + walec(5.0, 43.9, 46, n=8) - walec(5.15, -1, 2.2, n=8)
    wid = p.translate((0, 0, 44)) + s_.translate((20, 0, 0)) + s_.translate((90, 0, 0)) + z.rotate((0, 0, -90)).translate((117, r, 44)) + l.translate((190, 100, 0)) + s_.translate((60, 60, 0))
    return [("prosta|straight", p), ("zakret|curve", z), ("lejek|funnel", l)] + wiele("slupek|post", s_, 4), wid


@dom(927, "Śmigło 16 cm, łożysko z hakiem, tylny hak i łącznik skrzydeł. Kadłub to patyk 6 x 6 mm (`B`), skrzydła wytnij z pianki, gumka 3 mm.", "A 16 cm propeller, a bearing with a hook, a rear hook and a wing clip. The body is a 6 x 6 mm stick (`B`), cut the wings from foam, use 3 mm rubber.", kam=(-60, 34), tyl=False, zmiany=ZM)
def samolocik():
    B = 6.2
    t = 1.4
    pl = gladko(Polygon([(0, -5), (9, -5), (24, -8), (56, -8), (74, -4.6), (76, 0), (74, 3), (56, 5), (24, 5.4), (0, 5)]), 1)
    lo = prism(pl, 0, t - .4) + prism(pl.buffer(-1.6), t - .5, t)              # platki drukuja sie plasko, kat robi szczelina w piascie
    s_ = fazowany(P(0, 0, 9, 48), 0, 11, .8) - walec(1.0, -1, 20, n=16)
    sz = klocek(1.8, 20, -5.06, 5.06, -t / 2 - .04, t / 2 + .04).rotate((32, 0, 0)).translate((0, 0, 5.5))
    s_ -= sz + sz.rotate((0, 0, 180))
    l = klocek(-5.4, 5.4, 0, 26, 0, 5.4) + klocek(-5.4, 5.4, 20, 26, 0, 17) - walec(1.1, -40, 40, n=8).rotate((90, 0, 0)).translate((0, 0, 11.6))
    l -= klocek(-B / 2, B / 2, -1, 19, 1.6, 20)
    l += klocek(-B / 2 - 2.2, -B / 2, 0, 19, 0, 8) + klocek(B / 2, B / 2 + 2.2, 0, 19, 0, 8)
    h = profil(gladko(unary_union([box(0, 0, B + 4.4, 1.8), box(0, 0, 2.2, 8), box(B + 2.2, 0, B + 4.4, 8), krzywa2([(5.3, .5), (5.3, -5), (10, -9), (14.6, -5)], 30).buffer(1.5)]), .2), 12, .3)
    k = profil(gladko(unary_union([box(-B / 2 - 2.2, 0, B / 2 + 2.2, 9)]).difference(box(-B / 2, 2.2, B / 2, 20)).union(box(-22, 0, 22, 2.2)), .3), 40, .4)
    lw = lo.translate((2, 0, -t / 2)).rotate((32, 0, 0)).translate((0, 0, 5.5))
    w = s_ + lw + lw.rotate((0, 0, 180))
    return [("piasta|hub", s_)] + wiele("lopata|blade", lo, 2) + [("lozysko|bearing", l), ("hak_tyl|rear_hook", h), ("lacznik|wing_clip", k)], w + l.translate((60, 40, 0)) + h.translate((-50, 40, 0)) + k.translate((0, 40, 0))


@dom(928, "Wirnik 13 cm z obręczą, rączka i szpulka: nawijasz sznurek, ciągniesz i leci. Tylko pod sufit albo na dworze i nigdy w stronę twarzy.", "A 13 cm rotor with a rim, a handle and a spool: wind the string, pull and it flies. Indoors under a high ceiling or outside, never towards a face.", kam=(-60, 32), tyl=False, zmiany=ZM)
def helikopter():
    t = 1.2
    lo = prism(gladko(box(0, -7, 56, 7), 1.2), 0, t - .3) + prism(gladko(box(1, -5.4, 55, 5.4), 1), t - .4, t)
    pi = fazowany(P(0, 0, 11.4, 64), 0, 9, .8) - suma(walec(2.3, -1, 20, 6.6 * np.cos(q), 6.6 * np.sin(q), n=24) for q in np.radians((60, 240))) - walec(2.4, -1, 20, n=24)
    ob = obrot([(61.4, 0), (64, 0), (64, 9), (61.4, 9)], 128) + suma(klocek(57.6, 62, -8.4, 8.4, 0, 9).rotate((0, 0, 120 * i)) for i in range(3))
    sz = suma(klocek(7.6, 63, -7.06, 7.06, -t / 2 - .04, t / 2 + .04).rotate((16, 0, 0)).translate((0, 0, 4.5)).rotate((0, 0, 120 * i)) for i in range(3))
    pi, ob = pi - sz, ob - (sz ^ walec(61.2, -9, 30, n=96))
    r = Manifold.batch_hull([walec(12, 0, 1, n=48), walec(14, 5, 80, n=48), walec(11, 92, 93, n=48)]) + walec(4.6, 92.9, 114.6, n=48)
    s_ = obrot([(5.0, 0), (13, 0), (13, 2), (8.4, 6), (8.4, 16), (13, 20.6), (13, 22), (5.0, 22)], 64) + suma(walec(2.0, 21.9, 29, 6.6 * np.cos(q), 6.6 * np.sin(q), r2=1.6, n=24) for q in np.radians((60, 240))) - walec(1.2, -30, 30, n=8).rotate((90, 0, 0)).translate((0, 0, 11)) - walec(4.95, -1, 60, n=48)
    w = pi + ob + suma(lo.translate((6 - 0, 0, -t / 2)).rotate((16, 0, 0)).translate((0, 0, 4.5)).rotate((0, 0, 120 * i)) for i in range(3))
    return [("piasta|hub", pi), ("obrecz|rim", ob)] + wiele("lopata|blade", lo, 3) + [("raczka|handle", r), ("szpulka|spool", s_)], r + s_.translate((0, 0, 93.4)) + w.translate((0, 0, 115.6))


def _plat(p, h, sk=.42):
    """Plat o profilu lotniczym: plaski spod, wypukla gora."""
    m = Manifold()
    for i, q in enumerate(np.linspace(0, 1, 7)[:-1]):
        m += prism(p.buffer(-sk * 10 * q ** 1.7), h * i / 6, h * (i + 1) / 6 + .01)
    return m


@dom(929, "Trzy ramiona, rozpiętość 19 cm, waży kilkanaście gramów. Rzucasz prawie pionowo, z mocnym skrętem nadgarstka. Krawędzie zostaw tępe.", "Three arms, 19 cm across and very light. Throw it almost upright with a firm flick. Keep the edges blunt.", kam=(-68, 42), tyl=False, zmiany=ZM)
def bumerang():
    r = gladko(Polygon([(-12, -11), (30, -12), (84, -14), (95, -6), (96, 5), (88, 12), (30, 12), (-12, 11)]), 4)
    g = gladko(unary_union([affinity.rotate(r, 120 * i, origin=(0, 0)) for i in range(3)]), 6)
    return [("bumerang|boomerang", _plat(g, 3.0))]


@dom(930, "Pierścień 21 cm szeroki na 2,8 cm. Leci dalej niż talerz, więc rzucaj na pustym polu.", "A 21 cm ring, 2.8 cm wide. It flies further than a disc, so throw it in an empty field.", kam=(-68, 38), tyl=False, zmiany=ZM)
def latajace():
    return [("ringo|ring", obrot([(77, 0), (104, 0), (105.4, 1.0), (105, 2.2), (98, 3.0), (90, 3.2), (82, 2.6), (77, 1.0)], 200) + obrot([(103.4, 0), (105.4, 0), (105.4, 4.0), (104.2, 4.6), (103.4, 3)], 200))]


@dom(931, "Krokodyl 17 cm na dwa palce: kciuk w dolną szczękę, reszta w górną.", "A 17 cm crocodile for your fingers: thumb in the lower jaw, the rest in the upper.", kam=(-125, 24), tyl=False, zmiany=LEKKI)
def krokodyl():
    ob = gladko(Polygon([(-30, -24), (24, -24), (60, -15), (120, -13), (128, -8), (128, 8), (120, 13), (60, 15), (24, 24), (-30, 24)]), 4)
    zb = lambda s: suma(Manifold.batch_hull([walec(3, 0, .1, x, y * s_ - 0, n=12), walec(.5, 5, 5.1, x, y * s_, n=8)]) for x, y in ((118, 9), (104, 10), (90, 10.4), (76, 11), (64, 12)) for s_ in (-1, 1))
    pl = lambda h: prism(ob, 0, h)
    gora = Manifold.batch_hull([prism(ob, 0, 8), prism(ob.buffer(-7).intersection(box(-40, -40, 60, 40)), 26, 27)]) + suma(Manifold.sphere(8, 32).translate((14, s * 14, 27)) for s in (-1, 1)) + suma(Manifold.sphere(3.6, 24).translate((121, s * 6, 8)) for s in (-1, 1))
    gora = gora.trim_by_plane((0, 0, 1), 0) - bok(gladko(box(-18, 4, 18, 20), 6), -60, 20) - suma(Manifold.sphere(3, 20).translate((20.4, s * 14, 29)) for s in (-1, 1))
    # druk: gora lezy plasko spodem, zeby wciskane od spodu
    dol = prism(ob, 0, 9) - walec(0.1, -1, 0) + prism(gladko(affinity.translate(P(0, 0, 14).difference(P(0, 0, 10.4)), -4, 0), .1), 0, .1)
    pt = przod(P(-6, -8, 13).difference(P(-6, -8, 10)).intersection(box(-40, -40, 40, .1)), -9, 9)
    usz = lambda y0, y1, z0: przod(P(-34, 0, 7, 32).union(Polygon([(-34, -7), (-24, -7), (-24, 7), (-34, 7)])).difference(P(-34, 0, 2.7)), y0, y1)
    A = gora
    zeb = zb(1)
    dol = prism(ob, 0, 9) + zeb.translate((3, 0, 8.9))
    dol = dol + suma(klocek(-40, -22, s * 21 - 3, s * 21 + 3, 0, 9) + przod(P(-34, 13, 6.4, 32).union(box(-40.4, 0, -27.6, 13)).difference(P(-34, 13, 2.75)), s * 21 - 3, s * 21 + 3) for s in (-1, 1))
    dol -= suma(prism(P(-2, 0, 11.4), -1, 9 - 0) for _ in (0,))
    gora = gora - suma(klocek(-60, -26, min(s * 17.4, s * 40), max(s * 17.4, s * 40), -1, 60) for s in (-1, 1))
    gora += suma(przod(P(-34, 4, 4.0 + 2.4, 32).union(box(-34, -0, -24, 10)).difference(P(-34, 4, 2.75)).intersection(box(-60, 0, 0, 40)), min(s * 11.6, s * 17.2), max(s * 11.6, s * 17.2)) for s in (-1, 1))
    os_ = drazek(50, 2.6)
    w = dol + gora.translate((34, 0, -4)).rotate((0, -18, 0)).translate((-34, 0, 13)) + os_.rotate((0, 0, 90)).translate((-34, 0, 13 - 2.4))
    return [("gora|upper", gora), ("dol|lower", dol), ("os|axle", os_)], w


@dom(932, "Kot, miś, królik, robot i duch. Naparstki na palec do 18 mm (`D`).", "A cat, a bear, a rabbit, a robot and a ghost. They fit fingers up to 18 mm wide (`D`).", kam=(-68, 22), tyl=False)
def teatrzyk():
    D = 18.0
    r = D / 2 + 1.8
    b = obrot([(0, 0), (r + 2, 0), (r + .4, 16), (r + .6, 24), (r, 33), (r * .62, 39.6), (0, 41.4)], 64) - obrot([(0, -1), (D / 2 + 1.0, -1), (D / 2, 20), (D / 2 - .6, 30), (0, 38.4)], 48)
    ocz = lambda dx=4.0, z=28, R_=1.5: suma(Manifold.sphere(R_, 16).translate((s * dx, -np.sqrt(max((r + .3) ** 2 - dx ** 2, 0)) + .1, z)) for s in (-1, 1))
    nos = Manifold.sphere(1.3, 12).translate((0, -r - .1, 25))
    uch = lambda p, g=4: przod(gladko(p, .4), -g / 2, g / 2)
    kot = b + ocz() + nos + suma(uch(Polygon([(s * 2, 36), (s * 10.6, 30), (s * 10.4, 47)])) for s in (-1, 1))
    mis = b + ocz() + Manifold.sphere(3.4, 24).translate((0, -r + .8, 24.4)) + suma(uch(P(s * 8, 38, 4.6).union(Polygon([(s * 2, 26), (s * 8.6, 26), (s * 12.0, 36), (s * 5, 38)]))) for s in (-1, 1))
    kro = b + ocz() + nos + suma(uch(affinity.translate(affinity.rotate(affinity.scale(P(0, 0, 1), 3.6, 12), -s * 8, origin=(0, 0)), s * 5.4, 47), 3.6) for s in (-1, 1))
    rb = prism(R(2 * r + 3, 2 * r + 2, 2), 0, 38) - walec(D / 2 + .4, -1, 30, n=48) - walec(D / 2 + .4, 29.9, 36, r2=3, n=48) + walec(1.4, 37.9, 44, n=16) + Manifold.sphere(2.6, 20).translate((0, 0, 45)) + suma(przod(P(s * 5, 27, 2.6), -r - 2, -r) for s in (-1, 1)) + przod(box(-5, 17, 5, 19.4), -r - 1.9, -r)
    du = b + ocz(4, 28, 1.8) - przod(affinity.scale(P(0, 0, 1), 2, 2.8).buffer(0), -30, 0).translate((0, 0, 21.4)) ^ klocek(-99, 99, -99, 99, 0, 99)
    fal = suma(walec(3.2, 0, 7, (r + 1.0) * np.cos(q), (r + 1.0) * np.sin(q), r2=1, n=16) for q in np.linspace(0, 2 * np.pi, 9)[:-1]) - walec(D / 2 + .9, -1, 20, n=48)
    L = [("kot|cat", kot), ("mis|bear", mis), ("krolik|rabbit", kro), ("robot|robot", rb), ("duch|ghost", du + fal)]
    return L, rowno([m for _, m in L], 34, 5)


@dom(933, "Robot 13 cm z ośmioma stawami kulowymi: głowa, barki, łokcie, biodra. Kulki wciskasz w gniazda, PETG trzyma dłużej." + MALE[0], "A 13 cm robot with ball joints for the head, shoulders, elbows and hips. The balls press into sockets; PETG lasts longer." + MALE[1], kam=(-62, 16), tyl=False, zmiany=ZM)
def robot():
    rk = 4.6
    gn = lambda: Manifold.sphere(rk + .12, 32) + walec(rk * .86, 0, 9, n=32) + klocek(-.6, .6, -9, 9, -1.6, 9) + klocek(-9, 9, -.6, .6, -1.6, 9)
    ku = lambda dl: walec(2.5, -.1, dl, n=24) + Manifold.sphere(rk, 32).translate((0, 0, dl + rk - .7))
    tu = fazowany(R(38, 24, 4), 0, 44, 1.6)
    zg = 3.0                                                                # gniazdo wpuszczone: srodek kulki pod powierzchnia
    tu -= gn().translate((0, 0, 44 - zg)) + suma(gn().rotate((0, 90 * s, 0)).translate((s * (19 - zg), 0, 35)) for s in (-1, 1)) + suma(gn().rotate((180, 0, 0)).translate((s * 10, 0, zg)) for s in (-1, 1))
    tu -= przod(R(20, 14, 2), -13, -11.2).translate((0, 0, 18)) - przod(unary_union([P(-5, 0, 2.4), box(1, -3, 7, -1.4), box(1, 1.4, 7, 3)]), -13, -11.2).translate((0, 0, 18))
    gl = fazowany(R(28, 22, 4), 0, 24, 1.6)
    gl = gl - suma(przod(P(s * 6, 14, 3.4), -12, -10.2) for s in (-1, 1)) - przod(box(-6, 5, 6, 7), -12, -10.2) + walec(1.6, 23.9, 30, n=16) + Manifold.sphere(3, 20).translate((0, 0, 31))
    gl2 = gl
    kg = ku(3.0).rotate((180, 0, 0))
    # glowa: kulka osobno od spodu bylaby nawisem, wiec szyja to osobny laczik z dwiema kulkami
    gl -= gn().rotate((180, 0, 0)).translate((0, 0, zg))
    l2 = lambda dl: Manifold.sphere(rk, 32) + bok(P(0, 0, 2.5, 24), 0, dl) + Manifold.sphere(rk, 32).translate((dl, 0, 0))
    ko = lambda dl: l2(dl).trim_by_plane((0, 0, 1), -2.1).translate((0, 0, 2.1))
    sz = ko(11.4)
    ra = fazowany(gladko(R(30, 14, 5), .1), 0, 14, 1.4)
    ra = ra - gn().rotate((0, 90, 0)).translate((15 - zg, 0, 7)) - gn().rotate((0, -90, 0)).translate((-15 + zg, 0, 7))
    dl_ = fazowany(gladko(R(16, 14, 5), .1), 0, 14, 1.4).translate((0, 0, 0)) + fazowany(gladko(P(14, 0, 8).difference(P(14, 0, 4)).difference(box(14, -3, 40, 3)), .3), 0, 11, .8)
    dl_ = dl_ - gn().rotate((0, -90, 0)).translate((-8 + zg, 0, 7))
    no = fazowany(R(17, 18, 4), 0, 36, 1.4) + fazowany(affinity.translate(R(18, 30, 5), 0, -5), 0, 9, 1.4) - gn().translate((0, 0, 36 - zg))
    lz = 11.4
    m = tu.translate((0, 0, 36 + 5.4)) + gl.translate((0, 0, 36 + 5.4 + 44 + 5.4)) + suma(no.translate((s * 10, 0, 0)) for s in (-1, 1))
    kr = lambda: l2(lz)
    m += kr().rotate((0, -90, 0)).translate((0, 0, 82.4)) + suma(kr().rotate((0, -90, 0)).translate((s * 10, 0, 33)) for s in (-1, 1))
    for s in (-1, 1):
        rr = ra.translate((15 + 5.4, 0, -7)) + dl_.translate((8 + 5.4 + 30 + 5.4, 0, -7)) + kr().translate((-zg, 0, 0)) + kr().translate((30 + 5.4 - zg, 0, 0))
        rr = rr.rotate((0, 58, 0))
        rr = rr if s > 0 else rr.mirror((1, 0, 0))
        m += rr.translate((s * 19, 0, 36 + 5.4 + 35))
    return [("tulow|body", tu), ("glowa|head", gl)] + wiele("ramie|arm", ra, 2) + wiele("dlon|hand", dl_, 2) + wiele("noga|leg", no, 2) + wiele("laczik|joint", sz, 7), m


@dom(934, "Stawiasz na desce pochylonej o 5-10 stopni i sama schodzi, kołysząc się na boki. Dwie nogi na jednej osi, stopy są zaokrąglone." + NIE[0], "Put it on a board sloping 5 to 10 degrees and it walks down by itself, rocking from side to side. Two legs on one axle with rounded feet." + NIE[1], kam=(-60, 20), tyl=False, zmiany=LEKKI)
def chodzik():
    r = 52.0
    st = P(0, r, r, 160).intersection(box(-30, 0, 30, 60))
    n = gladko(unary_union([st.intersection(box(-19, 0, 19, 12)), Polygon([(-9, 8), (9, 8), (7, 58), (-7, 58)]), P(0, 58, 9)]), 1).difference(P(0, 58, 3.35))
    n = prism(n, 0, 13)
    # stopa zaokraglona takze na bok, zeby sie kolysala
    n = n ^ Manifold.sphere(80, 160).translate((0, 80 - .0, 0))
    gl = gladko(unary_union([box(-13, -14, 13, 18), P(0, 26, 16), Polygon([(-15, 30), (-13, 50), (-3, 40)]), Polygon([(15, 30), (13, 50), (3, 40)])]), .8).difference(P(0, 0, 3.05))
    g = fazowany(gl, 0, 10, 1) - prism(unary_union([P(-6, 28, 2), P(6, 28, 2), Polygon([(-2, 23), (2, 23), (0, 21)])]), 9.2, 20) - prism(unary_union([P(-6, 28, 2), P(6, 28, 2)]), -1, .8)
    o = drazek(41, 3.0)
    c = fazowany(P(0, 0, 6.4, 32), 0, 5, .6) - walec(3.02, 1, 9, n=8)
    A = np.array([[0, 0, 1, 0], [1, 0, 0, 0], [0, 1, 0, 0]], float)
    w = g.transform(A).translate((-5, 0, 58)) + suma(n.transform(A).translate((5.4 if s > 0 else -18.4, 0, 0)) for s in (-1, 1)) + o.translate((0, 0, 58 - 2.8)) + suma(c.rotate((0, -90 * s, 0)).translate((s * 23.6, 0, 58)) for s in (-1, 1))
    return wiele("noga|leg", n, 2) + [("cialo|body", g), ("os|axle", o)] + wiele("czapka|cap", c, 2), w


@dom(935, "Ptak o rozpiętości 16 cm stoi na końcu dzioba, bo skrzydła sięgają do przodu i niżej. Środek ciężkości policzony. Stojak w zestawie.", "A bird with a 16 cm wingspan balances on the tip of its beak because the wings reach forward and lower. The centre of mass was calculated. Stand included.", kam=(-60, 24), tyl=False, zmiany={**TYL, "sparse_infill_density": "80%", "wall_loops": "8"})
def ptaszek():
    sk = lambda s: gladko(Polygon([(-10, s * 5), (14, s * 6), (50, s * 30), (82, s * 62), (92, s * 76), (80, s * 82), (46, s * 62), (8, s * 34), (-12, s * 12)]), 2)
    ci = gladko(unary_union([affinity.scale(P(-2, 0, 1), 20, 9, origin=(-2, 0)), P(17, 0, 7.4), Polygon([(-18, -4), (-42, -11), (-39, 0), (-42, 11), (-18, 4)])]), 1.2)
    dz = Polygon([(20, -5), (34, 0), (20, 5)])
    def ptak(k):
        m = prism(unary_union([ci, sk(1), sk(-1)]), 0, 3) + prism(ci.buffer(-1.6), 2.9, 6) + prism(gladko(unary_union([ci.intersection(box(-30, -9, 26, 9)).buffer(-2.8)]), .3), 5.9, 9)
        m += suma(prism(gladko(sk(s).intersection(box(k, -99, 99, 99)).buffer(-1.0), .3), 2.9, 8.0) for s in (-1, 1))
        return m
    # dziob musi stac dokladnie pod srodkiem ciezkosci: dobieramy, jak daleko siega ciezszy koniec skrzydel
    naj = None  # (srodek ciezkosci, granica)
    for k in np.arange(24, 80, 2.0):
        m = ptak(k)
        t = m.to_mesh()
        v = np.array(t.vert_properties)[:, :3][np.array(t.tri_verts)]
        o = np.einsum("ij,ij->i", v[:, 0], np.cross(v[:, 1], v[:, 2])) / 6
        cx = (o[:, None] * v.sum(1) / 4).sum(0)[0] / o.sum()
        if naj is None or abs(cx - 27.0) < abs(naj[0] - 27.0):
            naj = (cx, k)
    cx, k = naj
    xb = max(cx, 25.0)
    m = ptak(k)
    # dziob: stozek skierowany w dol w uzyciu, w druku w gore (ptak drukuje sie grzbietem do stolu)
    m += Manifold.batch_hull([prism(P(19, 0, 5.4, 24), 2, 6), walec(1.0, 13, 13.6, xb, 0, n=16), walec(2.4, 8, 8.1, xb - 1.6, 0, n=16)])
    st_ = fazowany(P(0, 0, 26, 96), 0, 5, 1) + obrot([(0, 4.9), (14, 4.9), (5, 20), (3.4, 78), (3.4, 80), (2.2, 80), (0, 78.6)], 48)
    assert abs(cx - xb) < 1.0, (cx, xb)
    return [("ptak|bird", m), ("stojak|stand", st_)], st_ + m.rotate((180, 0, 0)).translate((-xb, 0, 78.8 + 13.6))


@dom(936, "Kaczka 10 cm na czterech kółkach. Osie siedzą poza środkiem kółek, więc przy ciągnięciu kłania się i kołysze.", "A 10 cm duck on four wheels. The axles sit off-centre, so it bobs and bows as you pull it.", kam=(-58, 24), tyl=False, zmiany=LEKKI)
def kaczka():
    k = Manifold.batch_hull([Manifold.sphere(1, 48).scale((34, 20, 19)).translate((0, 0, 24)), Manifold.sphere(5, 20).translate((-40, 0, 38))]) + Manifold.sphere(16.5, 48).translate((22, 0, 52)) + Manifold.batch_hull([Manifold.sphere(3, 20).scale((1, 2.4, .7)).translate((43, 0, 50)), Manifold.sphere(6, 20).translate((32, 0, 51))])
    k += suma(Manifold.sphere(1, 32).scale((20, 5, 10)).rotate((0, 12, 0)).translate((-8, s * 18, 28)) for s in (-1, 1))
    k = k.trim_by_plane((0, 0, 1), 5) + klocek(-26, 26, -13, 13, 5, 16)
    k = k.translate((0, 0, -5)) - suma(Manifold.sphere(2.2, 16).translate((34.6, s * 7.6, 51)) for s in (-1, 1))
    k -= suma(przod(P(x, 5.4, 3.35).union(Polygon([(x - 2.4, 7.7), (x + 2.4, 7.7), (x, 10.1)])), -40, 40) for x in (-17, 17)) + bok(P(0, 22, 1.6), 24, 60) + walec(4, 0, 8, n=8).rotate((0, 0, 0)).translate((0, 0, -20))
    ko = fazowany(P(0, 0, 15, 96), 0, 8, 1) - walec(3.06, 1.6, 20, 5, 0, n=8) - prism(unary_union([P(-6, 0, 3.4)]), -1, .8)
    o = drazek(45, 3.0)
    w = k.translate((0, 0, 8)) + suma(ko.translate((-5, 0, 0)).rotate((90, 0, 0)).translate((x, s * 19 + (8 if s > 0 else 0), 13.4)) for x in (-17, 17) for s in (-1, 1)) + suma(o.rotate((0, 0, 90)).translate((x, 0, 13.4 - 2.8)) for x in (-17, 17))
    return [("kaczka|duck", k)] + wiele("kolo|wheel", ko, 4) + wiele("os|axle", o, 2), w


@dom(937, "Konik 12 cm na biegunach, dwa boki i trzy łączniki.", "A 12 cm horse on rockers, made of a body and two rockers.", kam=(-62, 20), tyl=False, zmiany=LEKKI)
def konik():
    g = gladko(unary_union([affinity.scale(P(0, 62, 1), 33, 15, origin=(0, 62)), Polygon([(16, 60), (30, 96), (24, 106), (34, 112), (56, 96), (58, 88), (50, 85), (42, 88), (36, 60)]), Polygon([(-28, 62), (-46, 70), (-56, 46), (-48, 44), (-40, 58), (-28, 54)]),
                            Polygon([(16, 60), (30, 58), (40, 20), (31, 18), (18, 48)]), Polygon([(-16, 60), (-30, 58), (-38, 20), (-29, 18), (-18, 48)])]), 1.4)
    b = fazowany(g, 0, 16, 2) - prism(P(44, 100, 1.8), -1, 1) - prism(P(44, 100, 1.8), 15, 20) - prism(unary_union([LineString([(22 + 1.6 * i, 74 + 7 * i), (29 + 1.6 * i, 72 + 7 * i)]).buffer(.6) for i in range(5)]), 15.2, 20)
    lu = P(0, 150, 150, 200).difference(P(0, 150, 141, 200)).intersection(box(-74, -9, 74, 40))
    bi = gladko(lu.union(Polygon([(25, 4), (45, 6), (43, 24), (31, 24)])).union(Polygon([(-25, 4), (-45, 6), (-41, 24), (-29, 24)])), 1).difference(unary_union([P(35, 20.4, 3.05, 2), P(-34, 20.4, 3.05, 2)]))
    bi = prism(bi, 0, 6)
    b -= prism(unary_union([P(35.2, 26, 3.05, 2), P(-33.6, 26, 3.05, 2)]), -1, 30)
    bi = prism(gladko(lu.union(Polygon([(25, 4), (45, 6), (42, 31), (29, 31)])).union(Polygon([(-25, 4), (-45, 6), (-40, 31), (-27, 31)])), 1).difference(unary_union([P(35.2, 26, 3.05, 2), P(-33.6, 26, 3.05, 2)])), 0, 6)
    k = drazek(27.6, 3.0)
    kl = klocek(-9, 9, -30, 30, 0, 4)
    w = b.transform(XZ).translate((0, 8, 0)) + suma(bi.transform(XZ).translate((0, y, 0)) for y in (14.1, -8.1)) + suma(k.rotate((0, 0, 90)).translate((x, 0, 26 - 2.8)) for x in (35.2, -33.6))
    return [("kon|horse", b)] + wiele("biegun|rocker", bi, 2) + wiele("kolek|pin", k, 2), w


@dom(938, "Bączek, wyrzutnia i zębaty pasek 18 cm. Wkładasz pasek, ciągniesz i bączek zostaje na stole.", "A top, a launcher and an 18 cm toothed strip. Insert the strip, pull and the top is off.", kam=(-60, 32), tyl=False, zmiany=MOC)
def baczek():
    mo, z = 1.6, 9
    g = zebate(z, mo, 25, .9, 1.0, .12)
    ra = mo * z / 2
    b = obrot([(0, 0), (1.4, 0), (4, 4), (8, 9), (21, 13), (24, 16), (24, 21), (20, 23), (0, 23)], 96) + prism(g, 22.9, 32) + walec(3.4, 31.9, 38, n=32)
    b = b
    # drukowany czubkiem w gore: plaska gora z zebatka osobno
    dl = obrot([(0, 0), (20, 0), (24, 2), (24, 7), (21, 10), (8, 14), (4, 19), (1.6, 23), (0, 23.6)], 96) - walec(3.6, -1, 8, n=8)
    wl = walec(3.0, 0, 5, n=32) + prism(g, 4.9, 13.5) + walec(3.5, 13.4, 21, n=8)
    p = mo * np.pi
    n = 30
    li = unary_union([box(0, 0, p * n, 5)] + [Polygon([(p * i + p * .06, 4.9), (p * i + p * .94, 4.9), (p * i + p * .66, 4.9 + 1.75 * mo), (p * i + p * .34, 4.9 + 1.75 * mo)]) for i in range(n)])
    li = prism(li.union(gladko(P(-12, 3, 12).difference(P(-12, 3, 7)), .1)).union(box(-3, 0, 1, 6)), 0, 4)
    yk = ra + .9 * mo - .1                                                  # odleglosc osi od grzbietu zebow
    ob = gladko(box(-16, -14, 16, 18), 5)
    m = fazowany(ob, 0, 14, 1) - prism(P(0, 0, ra + .95 * mo + .5, 48), 2.4, 20) - walec(3.3, -1, 9, n=32) - klocek(-40, 40, ra - 1.0 * mo, ra + .85 * mo + 5.3, 5, 9.4)
    m = fazowany(gladko(unary_union([box(-16, -14, 16, 18), affinity.translate(R(22, 80, 9), 0, -46)]), 3), 0, 14, 1.4) - prism(P(0, 0, ra + .95 * mo + .5, 48), 2.4, 40) - walec(3.3, -1, 9, n=32) - klocek(-40, 40, ra - .95 * mo, ra + .8 * mo + 5.4, 6, 40)
    c = fazowany(box(-16, -14, 16, 18).buffer(-5).buffer(5), 0, 2.4, .4) - walec(4.4, -1, 9, n=32) - suma(walec(1.6, -1, 9, x, y, n=16) for x, y in ((-12, -10), (12, -10)))
    m -= suma(walec(1.25, 4, 40, x, y, n=16) for x, y in ((-12, -10), (12, -10)))
    ko = walec(3, 0, 1.6, n=24) + walec(1.3, 1.5, 9, n=16)
    wid = m + dl.translate((60, 0, 0)) + wl.translate((60, 40, 0)) + li.translate((-40, 40, 0)) + c.translate((0, 0, 14.1))
    return [("baczek|top", dl), ("walek|pinion", wl), ("wyrzutnia|launcher", m), ("pokrywa|cover", c), ("pasek|strip", li)] + wiele("kolek|pin", ko, 2), wid


@dom(939, "Stół, cztery krzesła, łóżko z poduszką i szafka w skali 1:12. Wszystko w jednym wydruku.", "A table, four chairs, a bed with a pillow and a cabinet in 1:12 scale. All in one print.", kam=(-58, 30), tyl=False, zmiany=LEKKI)
def mebelki():
    st_ = fazowany(R(84, 56, 4), 0, 4, .8) + suma(walec(3.4, 3.9, 60, x * 34, y * 20, r2=2.6, n=24) for x in (-1, 1) for y in (-1, 1))
    kr = klocek(-15, 15, -3, 0, 0, 72) - przod(unary_union([box(-10 + 7.4 * i, 44, -5.6 + 7.4 * i, 66) for i in range(3)]).union(Polygon()), -9, 9) + klocek(-15, 15, -32, 0, 34, 37.4)
    # krzeslo lezy na oparciu: profil boczny wyciagniety
    ks = gladko(unary_union([box(0, 0, 3.4, 76), box(0, 34, 32, 38), box(28.6, 0, 32, 36)]), .5)
    kr = prism(ks, 0, 30) - klocek(-9, 9, 44, 70, 5, 13.4) - klocek(-9, 9, 44, 70, 16.6, 25)
    lo = fazowany(R(150, 84, 4), 0, 16, 1) + bok(gladko(box(-42, 0, 42, 60), 9).union(box(-42, 0, 42, 20)), -75, -70) + bok(gladko(box(-42, 0, 42, 38), 9).union(box(-42, 0, 42, 20)), 70, 75) + Manifold.batch_hull([prism(affinity.translate(R(26, 60, 6), -53, 0), 15.9, 16), prism(affinity.translate(R(18, 52, 6), -53, 0), 21, 22)])
    sz = klocek(-24, 24, -14, 14, 0, 62) - suma(przod(gladko(box(-21, z, 21, z + 17), 1), -20, -12.6) for z in (3, 22.6, 42)) + suma(Manifold.sphere(1.8, 16).translate((0, -13, z + 8.5)) for z in (3, 22.6, 42))
    kk = kr.transform(XZ)
    w = st_.rotate((180, 0, 0)).translate((0, 0, 60)) + suma(kr.transform(XZ).translate((-16, 15, 0)).rotate((0, 0, k)).translate((x, y, 0)) for x, y, k in ((-58, 0, 0), (58, 0, 180), (0, 46, 270), (0, -46, 90))) + lo.translate((0, 130, 0)) + sz.translate((110, 130, 0))
    return [("stol|table", st_), ("lozko|bed", lo), ("szafka|cabinet", sz)] + wiele("krzeslo|chair", kr, 4), w


@dom(940, "Trzy garnki 7, 6 i 5 cm z pokrywkami i patelnia. Tylko do zabawy, nie na kuchenkę.", "Three pots of 7, 6 and 5 cm with lids, and a pan. For play only, never on a stove.", kam=(-58, 30), tyl=False)
def garnki():
    out, wid = [], Manifold()
    for i, d in enumerate((70, 60, 50)):
        r = d / 2
        g = walec(r, 0, d * .55, n=96) - walec(r - 2, 2, 99, n=96)
        u = prism(gladko(P(r + 5, 0, 8).difference(P(r + 5, 0, 4.6)), .1).difference(P(0, 0, r - 1)), 0, 5)
        z = d * .55 - 9
        u = suma((Manifold.batch_hull([klocek(r - 1.2, r, -8, 8, z - 10, z), klocek(r - 1.2, r + 9, -8, 8, z, z + 5)]) - klocek(r + 1.6, r + 6, -5, 5, z - 20, z + 9)).rotate((0, 0, k)) for k in (0, 180))
        p = fazowany(P(0, 0, r, 96), 0, 2.4, .6) + obrot([(0, 2.3), (5, 2.3), (4, 6), (7, 10), (7, 12), (5, 13.6), (0, 13.6)], 48)
        p2 = p + obrot([(r - 4.4, 2.3), (r - 2.4, 2.3)] + [(r - 2.4, 2.4), (r - 4.4, 2.4)], 96)
        out += [(f"garnek_{i + 1}|pot_{i + 1}", g + u), (f"pokrywka_{i + 1}|lid_{i + 1}", p)]
        wid += (g + u + p.translate((0, 0, d * .55 + .1))).translate((94 * i - 4 * i * i, 0, 0))
    pa = walec(34, 0, 13, r2=38, n=96) - walec(32, 2, 13.1, r2=36.2, n=96) + fazowany(gladko(affinity.translate(R(80, 13, 6), 72, 0), .3).difference(P(105, 0, 2.6)), 6, 13, 1.4) - walec(32, 2, 13.1, r2=36.2, n=96) + Manifold.batch_hull([klocek(33, 34, -6, 6, 0, 1), klocek(33, 60, -6, 6, 6, 7)]) - walec(32, 2, 13.1, r2=36.2, n=96)
    pa = walec(34, 0, 13, r2=38, n=96) - walec(32, 2, 13.1, r2=36.2, n=96) + (fazowany(gladko(affinity.translate(R(84, 13, 6), 72, 0), .3).difference(P(107, 0, 2.6)), 0, 6, 1.2) - walec(33, -1, 20, n=96))
    out.append(("patelnia|pan", pa))
    return out, wid + pa.translate((40, 80, 0))


@dom(941, "Marchewka, pomidor, ogórek i bułka z połówek na wcisk. Kroisz plastikowym nożem i składasz z powrotem.", "A carrot, a tomato, a cucumber and a roll, each in push-together halves. Cut them with a plastic knife and put them back.", kam=(-60, 26), tyl=False, zmiany=ZM)
def warzywa():
    k = lambda r: walec(r * .34, -.1, 7, r2=r * .34 - .3, n=8)
    d = lambda r: walec(r * .34 + .12, -7.4, .1, n=8)
    def pol(m, zc, r):
        a = m.trim_by_plane((0, 0, 1), zc).translate((0, 0, -zc)) - d(r).mirror((0, 0, 1))
        b = m.trim_by_plane((0, 0, -1), -zc).mirror((0, 0, 1)).translate((0, 0, zc)) - d(r).mirror((0, 0, 1))
        return a, b
    ma = obrot([(0, 0), (3, 1), (9, 40), (13, 72), (13, 80), (9, 85), (0, 86)], 48) - suma(obrot([(8 + .1 * z, z), (16, z - .6), (16, z + .6)], 48) for z in (30, 52, 66)) + suma(walec(2, 84, 98, 3.4 * np.cos(q), 3.4 * np.sin(q), r2=1, n=12) for q in (0, 2.1, 4.2))
    po = Manifold.sphere(1, 64).scale((23, 23, 19)).translate((0, 0, 19)) + prism(unary_union([affinity.rotate(Polygon([(-2.6, 0), (0, 13), (2.6, 0)]), 72 * i, origin=(0, 0)) for i in range(5)]), 35, 38.6)
    og = Manifold.batch_hull([Manifold.sphere(12, 48).translate((0, 0, 12)), Manifold.sphere(12, 48).translate((0, 0, 74))]) + suma(Manifold.sphere(1.2, 10).translate((12, 0, 12 + 9 * j)).rotate((0, 0, 60 * i + 30 * (j % 2))) for i in range(6) for j in range(8))
    bu = Manifold.sphere(1, 64).scale((26, 17, 14)).translate((0, 0, 14)).rotate((0, 90, 0)).translate((-14, 0, 26))
    out, wid = [], Manifold()
    for i, (n, m, z, r) in enumerate((("marchewka|carrot", ma, 46, 9.6), ("pomidor|tomato", po, 19, 20), ("ogorek|cucumber", og, 43, 12), ("bulka|roll", bu, 26, 13))):
        a, b = pol(m, z, r)
        p, e = n.split("|")
        kl = walec(r * .34, 0, 14.2, n=8)
        out += [(f"{p}_1|{e}_1", a), (f"{p}_2|{e}_2", b), (f"{p}_kolek|{e}_pin", kl)]
        wid += m.rotate((0, 0, 20)).translate((58 * i, 0, 0)) if i % 2 else b.mirror((0, 0, 1)).translate((58 * i, 0, z)) + a.translate((58 * i, 0, z + 14)) + kl.translate((58 * i, 0, z - 1))
    return out, wid


@dom(942, "Kasa 12 x 11 cm z wysuwaną szufladą na cztery rodzaje monet i dwanaście guzików, które się wciskają.", "A 12 x 11 cm register with a sliding drawer for four kinds of coins and twelve buttons that press in.", kam=(-60, 26), tyl=False, zmiany=LEKKI)
def kasa():
    A, B = 120.0, 110.0
    pr = Polygon([(-B / 2, 0), (B / 2, 0), (B / 2, 92), (B / 2 - 24, 92), (-B / 2, 48)])
    m = bok(gladko(pr, 1.4), -A / 2, A / 2) - klocek(-A / 2 + 3.2, A / 2 - 3.2, -B / 2 - 1, B / 2 - 4, 2.4, 34)
    k = np.arctan2(44, B - 24)
    G = [(-30 + 20 * i, 16 + 20 * j) for i in range(4) for j in range(3)]
    ot = suma((walec(6.6, -10, 9, x, y, n=32)) for x, y in G)
    m -= ot.rotate((np.degrees(k), 0, 0)).translate((0, -B / 2, 48))
    sz = klocek(-A / 2 + 3.7, A / 2 - 3.7, 0, B - 8, 0, 30) - suma(klocek(-A / 2 + 5.7 + 27.4 * i, -A / 2 + 5.7 + 26 + 27.4 * i, 4, B - 10, 2, 60) for i in range(4)) + klocek(-14, 14, -8, .1, 0, 6) + klocek(-14, 14, -8, -5, 0, 12)
    g = walec(6.2, 0, 13, n=32) + walec(6.2, 12.9, 14, r2=5.4, n=32)
    out = [("kasa|register", m), ("szuflada|drawer", sz)]
    zn = "789456123+0="
    P_ = []
    for i, z in enumerate(zn):
        P_.append((f"guzik_{i + 1:02d}|button_{i + 1:02d}", (walec(5.4, 0, 1.1, r2=6.2, n=32) + walec(6.2, 1.0, 13, n=32)) - prism(affinity.scale(N(z, 6, 7), -1, 1, origin=(0, 0)), -1, .7)))
    w = m + sz.translate((0, -B / 2 - 34, 2.6))
    R_ = suma(q.rotate((180, 0, 0)).translate((x, y, 13 - 9.8)) for (_, q), (x, y) in zip(P_, [(-30 + 20 * (i % 4), 56 - 20 * (i // 4)) for i in range(12)]))
    return out + P_, w + R_.rotate((np.degrees(k), 0, 0)).translate((0, -B / 2, 48))


@dom(943, "Sześć klocków 48 x 48 i trzy 48 x 96 mm na okrągłe kołki. Pasują tylko do siebie, celowo nie do znanych marek.", "Six blocks of 48 x 48 and three of 48 x 96 mm with round studs. They only fit each other, on purpose not any known brand.", kam=(-58, 28), tyl=False)
def klocki():
    a, h, rk = 24.0, 22.0, 8.0
    def k(nx, ny):
        w, d = nx * a, ny * a
        m = fazowany(R(w - .3, d - .3, 2), 0, h, .6) - prism(R(w - 4.4, d - 4.4, 1.4), -1, h - 2.2)
        m = m
        X = [((i - (nx - 1) / 2) * a, (j - (ny - 1) / 2) * a) for i in range(nx) for j in range(ny)]
        m += suma(walec(rk, h - .1, h + 6, x, y, n=48) - walec(rk - 2, h - 3, h + 9, x, y, n=48) for x, y in X)
        # zebra dociskajace kolki sasiada
        m += suma(suma(klocek(rk + .05, a / 2 + .4, -.8, .8, 0, h - 2).rotate((0, 0, 90 * q)) for q in range(4)).translate((x, y, 0)) for x, y in X) ^ prism(R(w - .3, d - .3, 2), 0, h)
        return m
    A, B = k(2, 2), k(2, 4)
    # drukowane do gory nogami nie: strop 2,2 mm to most miedzy zebrami
    w = B + A.translate((66, 24, 0)) + A.translate((0, 24, 22.05)) + A.translate((70, -40, 0))
    return wiele("klocek_2x2|block_2x2", A, 6) + wiele("klocek_2x4|block_2x4", B, 3), w


@dom(944, "Z jednej strony końcówka do drewnianych torów (szerokość 40 mm), z drugiej płytka na klocki dla maluchów 2 x 2 (`A` 31,8 mm). Zmierz swoje.", "One end fits wooden train tracks (40 mm wide), the other holds a 2 x 2 toddler brick (`A` 31.8 mm). Measure yours.", kam=(-60, 32), tyl=False, zmiany=ZM)
def tory():
    A = 31.8
    gn = lambda c: P(12.4, 0, 6 + c).union(box(-1, -3.2 - c, 9, 3.2 + c))
    g = box(-40, -20, 40, 20)
    m = prism(g, 0, 12)
    m = fazowany(g.buffer(-1).buffer(1), 0, 12, .8) - suma(bok(box(y - 3.2, 9, y + 3.2, 20), -60, -6) for y in (-12.9, 12.9))
    m -= prism(affinity.translate(gn(.35), -40, 0), -1, 20)
    ko = [(4 + 16 * i + 6, -8 + 16 * j) for i in range(2) for j in range(2)]
    m += suma(walec(4.7, 11.9, 16.4, x, y, n=48) - walec(3.3, 10, 20, x, y, n=48) for x, y in ko)
    l = prism(affinity.scale(affinity.translate(gn(0), 0, 0), 1, 1).union(affinity.scale(gn(0), -1, 1, origin=(0, 0))), 0, 11)
    return wiele("lacznik|adapter", m, 2) + wiele("spinka|connector", l, 2), m + l.translate((-70, 0, 0)) + m.translate((0, 60, 0))


@dom(945, "Pudełko 11 cm z wiekiem i sześć klocków: koło, kwadrat, trójkąt, gwiazda, krzyż i serce. Klocki mają ponad 3,5 cm, więc nie da się ich połknąć.", "An 11 cm box with a lid and six blocks: circle, square, triangle, star, cross and heart. The blocks are over 3.5 cm, too big to swallow.", kam=(-60, 34), tyl=False, zmiany=ZM)
def sorter():
    A = 116.0
    s_ = symbol("★", 38)
    c = s_.centroid
    he = symbol("♥", 32)
    h = he.centroid
    K = [("kolo|circle", P(0, 0, 14.6)), ("kwadrat|square", box(-13, -13, 13, 13)), ("trojkat|triangle", Polygon([(17 * np.cos(q), 17 * np.sin(q) - 2) for q in np.radians((90, 210, 330))])), ("gwiazda|star", affinity.translate(s_, -c.x, -c.y).buffer(1)), ("krzyz|cross", box(-15, -5.4, 15, 5.4).union(box(-5.4, -15, 5.4, 15))), ("serce|heart", affinity.translate(he, -h.x, -h.y))]
    po = [(-36 + 36 * (i % 3), 18 - 36 * (i // 3)) for i in range(6)]
    b = pudlo(R(A, 84, 8), 78, 2.0, 1.8)
    w = fazowany(R(A, 84, 8), 0, 3, .6) + prism(R(A - 4.3, 79.7, 6).difference(R(A - 8, 76, 5)), 2.9, 9)
    w -= prism(unary_union([affinity.translate(gladko(k, .8).buffer(.9), x, y) for (_, k), (x, y) in zip(K, po)]), -1, 20)
    L = [(n, fazowany(gladko(k, .8), 0, 36, 1)) for n, k in K]
    return [("pudelko|box", b), ("wieko|lid", w)] + L, b + w.rotate((180, 0, 0)).translate((0, 0, 81)) + suma(m.translate((90 + 40 * (i % 2), -40 + 40 * (i // 2), 0)) for i, (_, m) in enumerate(L))


@dom(946, "Cyfry 5 cm w ramce 23 x 12 cm. Pod każdą jest tyle kropek, ile wynosi.", "5 cm digits in a 23 x 12 cm frame. Under each one are as many dots as its value.", kam=(-75, 46), tyl=False)
def cyfry():
    C, X = [], []
    for i in range(10):
        g = napis(str(i), 46).buffer(1.6)
        g = max(getattr(g, "geoms", [g]), key=lambda q: q.area)
        c = g.envelope.centroid
        C.append(affinity.translate(g, -c.x, -c.y))
        X.append((-88 + 44 * (i % 5), 28 - 56 * (i // 5)))
    r = fazowany(R(230, 118, 8), 0, 8, 1) - prism(unary_union([affinity.translate(Polygon(g.exterior).buffer(.5), x, y) for g, (x, y) in zip(C, X)]), 3, 20)
    kr = []
    for i, (x, y) in enumerate(X):
        g = affinity.translate(C[i].buffer(-3.2), x, y)
        b = g.bounds
        pk = [Point(u, v) for v in np.arange(b[3] - .5, b[1], -5.2) for u in np.arange(b[0] + .5, b[2], 5.2)]
        pk = [p for p in pk if g.contains(p)]
        for p in [pk[int(j)] for j in np.linspace(0, len(pk) - 1, i)] if i else []:
            kr.append(P(p.x, p.y, 1.7, 16))
    r -= prism(unary_union(kr), 2.0, 9)
    L = [(f"cyfra_{i}|digit_{i}", fazowany(g, 0, 9, .8)) for i, g in enumerate(C)]
    return ([("ramka|frame", r)] + L), r + suma(m.translate((x, y, 3)) for (_, m), (x, y), i in zip(L, X, range(10)) if i not in (3, 8))


@dom(947, "Na dwie puszki 99 mm (`D`): nakładka z rantem i dwa otwory na sznurek. Do 30 kg, na trawie i pod okiem dorosłego." + NIE[0], "For two 99 mm cans (`D`): a cap with a rim and two holes for the rope. Up to 30 kg, on grass and with an adult watching." + NIE[1], kam=(-60, 28), tyl=False, zmiany={**TYL, "wall_loops": "6", "sparse_infill_density": "35%"})
def szczudla():
    D = 99.0
    m = obrot([(0, 0), (D / 2 + 3, 0), (D / 2 + 5, 2), (D / 2 + 5, 22), (D / 2 + 1, 22), (D / 2 + .5, 8), (0, 8)], 160)
    m -= suma(walec(4, -40, 40, n=8).rotate((90, 0, 0)).translate((s * 0 + 0, s * D / 2, 15)) for s in ()) + suma(walec(3.6, -1, 9, 0, s * (D / 2 - 7), n=32) for s in (-1, 1)) + prism(unary_union([P(0, 0, r).difference(P(0, 0, r - 2)) for r in (12, 20, 28, 36)]), -1, .8)
    return [("nakladka|cap", m)], m.rotate((180, 0, 0)).translate((0, 0, 22))


@dom(948, "Wiatraczek 15 cm na ołówek 7-8 mm. Nasuwasz tulejkę i kręci się na wydrukowanym kołku.", "A 15 cm pinwheel for a 7 to 8 mm pencil. Slide the sleeve on and it spins on a printed pin.", kam=(-66, 34), tyl=False, zmiany=ZM)
def wiatraczek():
    n, t = 6, 1.2
    pl = gladko(Polygon([(0, -4), (8, -4), (34, -13), (60, -12), (62, 0), (56, 9), (30, 8), (8, 4), (0, 4)]), 1.6)
    lo = prism(pl, 0, t)
    p = fazowany(P(0, 0, 14, 64), 0, 10, 1) - walec(2.5, -1, 30, n=32)
    sz = klocek(5.4, 30, -4.06, 4.06, -t / 2 - .04, t / 2 + .04).rotate((38, 0, 0)).translate((0, 0, 5))
    p -= suma(sz.rotate((0, 0, 60 * i)) for i in range(n))
    w = p + suma(lo.translate((5.6, 0, -t / 2)).rotate((38, 0, 0)).translate((0, 0, 5)).rotate((0, 0, 60 * i)) for i in range(n))
    k = walec(5.4, 0, 2.4, n=32) + walec(2.15, 2.3, 21.4, n=32)
    t_ = prism(P(0, 0, 7.4, 48).difference(box(-.6, 0, .6, 20)), 0, 26) + klocek(-5, 5, -16, -4, 9, 21) + Manifold.batch_hull([klocek(-5, 5, -16, -4, 9, 9.1), klocek(-5, 5, -6, -4, 0, .1)]) - walec(4.1, -1, 40, n=48) - walec(2.2, 0, 11, n=8).rotate((90, 0, 0)).translate((0, -4.6, 15)) - klocek(-.6, .6, 0, 20, -1, 40)
    wid = t_ + w.rotate((90, 0, 0)).translate((0, -17.0, 15)) + k.rotate((-90, 0, 0)).translate((0, -29.8, 15)) + walec(3.9, -90, 24, n=6)
    return [("piasta|hub", p)] + wiele("lopata|blade", lo, n) + [("tulejka|sleeve", t_), ("trzpien|pin", k)], wid.translate((0, 0, 90))


@dom(949, "Obręcze: koło, serce, gwiazda, kot i siedem małych kółek, plus tacka 14 x 11 cm na płyn.", "Wands: circle, heart, star, cat and seven small rings, plus a 14 x 11 cm tray for the liquid.", kam=(-68, 40), tyl=False)
def banki():
    he, st_, ko = symbol("♥", 42), symbol("★", 44).buffer(1.6), _kot(46)
    O = [("kolo|circle", P(0, 0, 22)), ("serce|heart", he), ("gwiazda|star", st_), ("kot|cat", ko)]
    out = []
    for n, g in O:
        g = gladko(g, 1)
        b = g.bounds
        g = affinity.translate(g, -(b[0] + b[2]) / 2, -b[1])
        r = g.difference(g.buffer(-3)).union(affinity.translate(R(9, 52, 4), 0, -23).difference(g.buffer(-3)))
        r = max(getattr(r, "geoms", [r]), key=lambda q: q.area)
        m = prism(r, 0, 3) - suma(prism(g.buffer(-.9 - 0).difference(g.buffer(-1.8)), 2.2, 9) for _ in (0,))
        out.append((n, glowna(m)))
    k7 = unary_union([P(0, 22, 8).difference(P(0, 22, 5.8))] + [P(13.8 * np.cos(q), 22 + 13.8 * np.sin(q), 8).difference(P(13.8 * np.cos(q), 22 + 13.8 * np.sin(q), 5.8)) for q in np.radians(range(30, 390, 60))] + [affinity.translate(R(9, 52, 4), 0, -20.4).difference(P(0, 8.2, 5.8))])
    out.append(("siedem|seven", glowna(prism(k7, 0, 3))))
    t = fazowany(R(142, 112, 12), 0, 14, 1) - prism(R(138, 108, 10), 2, 40)
    return out + [("tacka|tray", t)], suma(m.translate((50 * i, 0, 0)) for i, (_, m) in enumerate(out)) + t.translate((100, -120, 0))


@dom(950, "Dwa kubki 6 cm z cienkim dnem. Naciągasz mocny sznurek do 10 m, supeł w środku, i słychać cię na drugim końcu.", "Two 6 cm cups with a thin base. Pull a strong string of up to 10 m tight, knot it inside, and you can be heard at the other end.", kam=(-58, 26), tyl=False, zmiany={**TYL, "bottom_shell_layers": "2", "layer_height": "0.2"})
def telefon_sznurek():
    m = obrot([(0, 0), (27, 0), (31, 66), (32.4, 68), (32.4, 70), (30.4, 70), (29.2, 66), (25.4, .4), (0, .4)], 128) + walec(4, 0, 1.6, n=32) - walec(.9, -1, 9, n=12)
    return wiele("kubek|cup", m, 2), m + m.translate((82, 0, 0))
