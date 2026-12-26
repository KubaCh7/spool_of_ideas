"""Sport, kemping i zima: 801-850."""
from .domowe import *  # noqa: F403

ZM = {**TYL, "wall_loops": "4"}
MOC = {**TYL, "wall_loops": "6", "sparse_infill_density": "25%"}
MAX = {**TYL, "wall_loops": "8", "sparse_infill_density": "35%"}
LEKKI = {**TYL, "wall_loops": "3", "sparse_infill_density": "8%"}
WK = (" Na wkręty 4 mm z kołkami.", " For 4 mm screws with wall plugs.")
NIE = (" Na wydruku jeszcze niesprawdzone.", " Not yet tested on a real print.")
N = lambda t, h, w, x=0.0, y=0.0, k=0.0: przes(zmiesc(t, h, w), x, y, k)
WY = np.array([[0, 0, 1, 0], [1, 0, 0, 0], [0, 1, 0, 0]], float)


@dom(801, "Jeden hak na skakankę i dwa kołki na rączki." + WK[0], "One hook for the rope and two pegs for the handles." + WK[1], kam=(-56, 26), zmiany=ZM)
def skakanka():
    m = haki(150, [-52, 0, 52], 46, 44, 7, sruby=[-26, 26])
    return [("wieszak|hanger", m)], m.rotate((90, 0, 0))


@dom(802, "Dwie rączki 13 cm i kulki, które kręcą się w gnieździe. Linka do 4 mm przechodzi przez środek, supeł chowa się w kulce.", "Two 13 cm handles with balls that spin in a socket. The cord (up to 4 mm) runs through the middle and the knot hides in the ball.", kam=(-60, 20), tyl=False, zmiany=MOC)
def raczki_skak():
    r = 9.0
    a = Manifold.batch_hull([walec(13, 0, 1, n=48), walec(14.5, 6, 100, n=48), walec(15.5, 112, 128, n=48)]) - Manifold.sphere(r + .35, 48).translate((0, 0, 119)) - walec(5.4, 118, 140, n=48) - walec(r - .8, 119, 124.5, n=48) - walec(r + .35, 60, 119, n=48)
    a = Manifold.batch_hull([walec(13, 0, 1, n=48), walec(14.5, 6, 122, n=48), walec(13.5, 127, 128, n=48)]) - walec(r + .4, -1, 112, n=48) - Manifold.batch_hull([walec(r + .4, 111.9, 112, n=48), walec(4.6, 116.8, 117, n=48)]) - walec(4.6, 116, 140, n=48)
    k = obrot([(2.2, 0), (r, 0), (r, 9), (4.4, 13.6), (2.2, 13.6)], 48) - walec(5.2, -1, 5, n=48) - walec(5.2, 4.9, 7.9, r2=2.2, n=48)
    z = fazowany(P(0, 0, 13, 48), 0, 3, .6) + walec(r + .25, 2.9, 12, r2=r - .1, n=48) - walec(r - 2, 3, 20, n=48)
    return wiele("raczka|handle", a, 2) + wiele("kulka|spinner", k, 2) + wiele("zaslepka|plug", z, 2), a.translate((0, 0, 3)) + z + a.translate((50, 0, 3)) + z.translate((50, 0, 0)) + k.translate((90, 0, 0))


@dom(803, "Dwie podpórki 13 cm. Drukuj z 8 ściankami i zacznij od rozgrzewki na kolanach. Połóż na macie, bo na panelach się ślizgają." + NIE[0], "Two 13 cm bars. Print with 8 walls and start with a warm-up on your knees. Use them on a mat, they slide on a smooth floor." + NIE[1], kam=(-55, 24), tyl=False, zmiany={**TYL, "wall_loops": "8", "sparse_infill_density": "45%"})
def pompki_mini():
    g = gladko(unary_union([box(-65, 0, 65, 12), Polygon([(-65, 0), (-30, 0), (-42, 66), (-65, 66)]).intersection(box(-65, 0, 0, 70)), Polygon([(65, 0), (30, 0), (42, 66), (65, 66)]), affinity.translate(R(130, 30, 14), 0, 62)]), 4)
    m = fazowany(g, 0, 44, 6)
    m = profil(g, 34, 5)
    return [("podporka_1|bar_1", m), ("podporka_2|bar_2", m)], m.transform(XZ) + m.transform(XZ).translate((0, 110, 0))


@dom(804, "Pięć haków z numerami od 1 do 5, od najsłabszej do najmocniejszej gumy." + WK[0], "Five hooks numbered 1 to 5, from the lightest to the strongest band." + WK[1], kam=(-58, 26), zmiany=ZM)
def gumy():
    m = haki(230, [-92, -46, 0, 46, 92], 44, 50, 7, sruby=[-69, 69])
    return [("wieszak|hanger", m)], m.rotate((90, 0, 0))


@dom(805, "Para hantli do 2 kg leży w półokrągłych gniazdach 32 mm (`D`). Dwa boki i dwie listwy.", "A pair of dumbbells up to 2 kg rests in 32 mm half-round seats (`D`). Two sides and two bars.", kam=(-55, 26), tyl=False, zmiany=MOC)
def hantle():
    D = 34.0
    b = gladko(Polygon([(-90, 0), (90, 0), (90, 10), (76, 40), (-76, 40), (-90, 10)]).difference(unary_union([P(s * 42, 42, D / 2, 64) for s in (-1, 1)])), 2).difference(gladko(Polygon([(-14, 9), (14, 9), (14, 31), (-14, 31)]), 3)).difference(unary_union([box(s * 42 - 12.1, 5, s * 42 + 12.1, 10.2) for s in (-1, 1)]))
    b = prism(b, 0, 10)
    l = prism(box(-35, -14, 35, 14).union(box(-45, -12, 45, 12)), 0, 5)
    return wiele("bok|side", b, 2) + wiele("listwa|bar", l, 2), suma(b.transform(WY).translate((s, 0, 0)) for s in (-45, 35)) + suma(l.translate((0, s * 42, 5.1)) for s in (-1, 1))


def _dwa_kola(z1, z2, r=16.0, h=5.0, W=104.0, H=64.0, dod=None):
    """Dwie tarcze z cyframi dookola, drukowane na miejscu."""
    m = fazowany(gladko(R(W, H, 8) if dod is None else R(W, H, 8).union(dod), 1), 0, h, .6)
    for s, Z in ((-1, z1), (1, z2)):
        k, d = obrotowe(r, h)
        m -= d.translate((s * W / 4, 0, 0))
        m += (k - prism(Polygon([(-3, 5), (3, 5), (0, r - 3)]), h - .8, 9) - prism(R(13, 4.6, 2), h - 1.2, 9).translate((0, -5, 0))).translate((s * W / 4, 0, 0))
        m -= prism(unary_union([N(z, 6.4, 6.4, s * W / 4 + (r + 6.2) * np.sin(2 * np.pi * i / len(Z)), (r + 6.2) * np.cos(2 * np.pi * i / len(Z))) for i, z in enumerate(Z)]), h - .7, 9)
    return m


@dom(806, "Lewa tarcza to dziesiątki, prawa jedności. Przesuwasz kciukiem, bez baterii.", "The left dial counts tens, the right one units. Turn it with your thumb, no battery.", kam=(-75, 46), tyl=False)
def powtorzenia():
    Z = [str(i) for i in range(10)]
    return [("licznik|counter", _dwa_kola(Z, Z, dod=P(0, 32, 9)) - walec(4, -1, 9, 0, 34), 3)]


@dom(807, "Pierścień 20 mm (`D`) z tarczą od 0 do 11. Przestawiasz co okrążenie.", "A 20 mm ring (`D`) with a dial from 0 to 11. Turn it once per lap.", kam=(-62, 40), tyl=False)
def okrazenia():
    D = 20.0
    k, d = obrotowe(9, 4)
    m = fazowany(P(0, 0, 19, 96), 0, 4, .5) - d + k - prism(Polygon([(-2, 1), (2, 1), (0, 7.6)]), 3.3, 9)
    m -= prism(unary_union([N(str(i), 4.2, 5, 14.2 * np.sin(np.pi / 6 * i), 14.2 * np.cos(np.pi / 6 * i)) for i in range(12)]), 3.4, 9)
    m += prism(gladko(P(0, -30, D / 2 + 3).union(box(-8, -24, 8, -15)).difference(P(0, 0, 18.4)).difference(P(0, -30, D / 2)), .8).union(box(-6, -20, 6, -17)).difference(P(0, 0, 17.6)).difference(P(0, -30, D / 2)), 0, 4)
    return [("licznik|counter", m, 2)]


@dom(808, "Dwie ramki po dwie cyfry i dwa komplety kart od 0 do 9. Karty wieszasz na kołkach.", "Two frames with two digits each and two sets of cards from 0 to 9. The cards hang on pegs.", kam=(-70, 24), tyl=False)
def wyniki():
    m = fazowany(R(150, 96, 6), 0, 4, .6) + suma(walec(2.6, 3.9, 9, x, 30, n=24) + walec(2.6, 8.9, 9.6, x, 30, r2=3.2, n=24) for x in (-55, -19, 19, 55)) + prism(box(-1, -40, 1, 40), 3.9, 5) + klocek(-60, 60, -48, -44, 0, 26)
    k = [(f"cyfra_{z}_{j + 1}|digit_{z}_{j + 1}", prism(gladko(box(-15, -36, 15, 16), 3).difference(P(0, 10, 3.1)), 0, 1.6) + prism(N(str(z), 32, 24, 0, -15), 1.5, 2.4)) for j in (0, 1) for z in range(10)]
    w = m + suma(k[z][1].translate((x, 20, 4.2)) for x, z in ((-55, 0), (-19, 3), (19, 0), (55, 2)))
    return [("tablica|board", m)] + k, w.rotate((90, 0, 0)).translate((0, 0, 48))


@dom(809, "Trzy medale 6 cm, które różnią się kształtem: gwiazda dla pierwszego, tarcza dla drugiego, koło dla trzeciego. Oczko na wstążkę 2 cm.", "Three 6 cm medals that differ in shape: a star for first, a shield for second, a circle for third. A slot for a 2 cm ribbon.", kam=(-76, 46), tyl=False)
def medale():
    K = [Polygon([((33 if i % 2 == 0 else 23) * np.sin(np.pi / 8 * i), (33 if i % 2 == 0 else 23) * np.cos(np.pi / 8 * i)) for i in range(16)]), Polygon([(-26, 28), (26, 28), (26, -4), (0, -33), (-26, -4)]), P(0, 0, 30, 96)]
    out = []
    for i, k in enumerate(K):
        k = gladko(k, 2)
        g = k.union(affinity.translate(R(30, 14, 4), 0, 34)).difference(affinity.translate(R(22, 5, 2), 0, 36))
        m = fazowany(gladko(g, .5), 0, 4, .5) + prism(k.buffer(-2).difference(k.buffer(-3.6)), 3.9, 4.8) + prism(N(str(i + 1), 26, 26), 3.9, 5.2)
        out.append((f"medal_{i + 1}|medal_{i + 1}", m))
    return out, rowno([m for _, m in out], 74, 3)


@dom(810, "Osiem pachołków 6 cm. Są puste i wchodzą jeden w drugi. Nie stawaj na nich.", "Eight 6 cm cones. They are hollow and stack into each other. Don't step on them.", kam=(-60, 26), tyl=False)
def pacholki():
    m = prism(R(56, 56, 8).difference(P(0, 0, 20.4)), 0, 1.6) + obrot([(20.2, 0), (22, 0), (22, 1.6), (8, 60), (4.6, 60), (4.6, 58.6), (6.8, 58.6), (20.2, 1.6)], 64)
    return wiele("pacholek|cone", m, 8), rowno([m] * 4, 64, 4) + suma(m.translate((0, 80, 9 * i)) for i in range(4))


@dom(811, "Dołek z chorągiewką, mostek i górka na piłeczkę golfową, szerokość toru 6 cm.", "A hole with a flag, a bridge and a hill for a golf ball, 6 cm wide.", kam=(-56, 28), tyl=False)
def golf():
    d = Manifold.batch_hull([walec(52, 0, .8, n=96), walec(38, 9, 9.1, n=96)]) - walec(29, 1.2, 40, n=96)
    d += walec(5, 1, 14, n=32) - walec(2.2, 1.2, 40, n=24)
    f = prism(gladko(box(-2, 0, 2, 120), .3).union(Polygon([(1, 120), (1, 92), (40, 106)])), 0, 3.9) - Manifold()
    y = np.linspace(-80, 80, 60)
    g = bok(Polygon([(-80, 0)] + [(t, 1.0 + 15 * np.cos(np.pi * t / 160) ** 2) for t in y] + [(80, 0)]), -31, 31)
    m = bok(Polygon([(-80, 0), (-80, .8), (-28, 34), (28, 34), (80, .8), (80, 0), (52, 0), (28, 16), (0, 29), (-28, 16), (-52, 0)]), -31, 31)
    m += suma(bok(Polygon([(-74, 2), (-28, 32), (28, 32), (74, 2), (74, 8), (28, 42), (-28, 42), (-74, 8)]), s * 29.5 - 1.5, s * 29.5 + 1.5) for s in (-1, 1))
    f = f - klocek(-3, 3, -1, 13, 3.0, 9)
    return [("dolek|hole", d), ("choragiewka|flag", f), ("gorka|hill", g), ("mostek|bridge", m)], d.translate((0, 120, 0)) + f.transform(XZ).translate((0, 122, 1.2)) + g.translate((-60, -40, 0)) + m.translate((60, -40, 0))


@dom(812, "Na kij 22-25 mm (`D`), wciskasz i dokręcasz wkrętem. Główka 9 cm.", "For a 22 to 25 mm stick (`D`): push it in and add a screw. The head is 9 cm wide.", kam=(-55, 26), tyl=False, zmiany=MOC)
def kij():
    D = 25.0
    m = fazowany(R(92, 34, 6), 0, 26, 1.4) + Manifold.batch_hull([walec(17, 20, 21, 26, 0, n=64), walec(17, 66, 67, 26, 0, n=64)])
    m -= walec(D / 2 + .15, 24, 90, 26, 0, n=64) + (walec(1.7, 0, 40, n=8).rotate((90, 0, 0)).translate((26, -5, 54)))
    return [("glowka|head", m)]


@dom(813, "Dwie rakietki do 16 mm grubości w szczelinach, sześć piłeczek 40 mm w rurze." + WK[0], "Two bats up to 16 mm thick in the slots and six 40 mm balls in a tube." + WK[1], kam=(-55, 24))
def pingpong():
    m = klocek(-80, 80, -4, 0, 0, 120)
    m -= przod(siatka(box(-74, 30, 74, 96), 20, 5, 1.3, 4), -9, 9)
    r = 21.2
    m += walec(r + 1.8, 0, 120, 52, -r - 3, n=96) - walec(r, 2, 130, 52, -r - 3, n=96) - przod(Polygon([(41, 10), (63, 10), (63, 98), (52, 109), (41, 98)]), -60, -r - 12)
    p = klocek(-78, 28, -48, -1, 0, 34) - klocek(-34, -16, -60, -5, -1, 90) - klocek(-70, 20, -44, -26, 3, 90) - klocek(-70, 20, -22, -5, 3, 90)
    m += p
    m -= suma(wkret(x, 108, -9, 1) for x in (-64, 0))
    return [("uchwyt|rack", glowna(m))]


@dom(814, "Dwa ściski na stół do 34 mm (`T`) i dwa słupki 15 cm. Siatkę albo sznurek z materiałem wieszasz na haczykach.", "Two clamps for tables up to 34 mm thick (`T`) with 15 cm posts. Hang a net or a cord with fabric on the hooks.", kam=(-55, 24), tyl=False, zmiany=MOC)
def siatka_pp():
    T = 34.0
    g = gladko(unary_union([box(0, 0, 56, 11), box(0, 0, 11, T + 26), box(0, T + 13, 56, T + 26), Polygon([(10, 10), (22, 10), (10, 22)])]), 1.6)
    m = profil(g, 24, 1.6)
    f = P(.9, 0, 7.6, 64)
    m -= skret(f.buffer(.38), 20, 360 * 20 / 3.6, co=.3).rotate((-90, 0, 0)).translate((42, T + 9, 12))
    m = m
    s_ = fazowany(fala(14, 1, 10), 0, 8, 1) + skret(f, 30, 360 * 30 / 3.6, co=.3).translate((0, 0, 7.9)) + walec(6.4, 37.8, 40, r2=5.4, n=48)
    p = prism(gladko(unary_union([box(0, 0, 150, 12), box(140, 10, 146, 18), box(30, 10, 36, 18)]), .8), 0, 7)
    g2 = klocek(0, 12.2, -20, .1, 0, 24) - klocek(-1, 12.3 - 0, -14.6, -7.4, 5.9, 18.1)
    g2 = klocek(0, 22, -13, .1, 0, 24) - klocek(3, 30, -10.6, -3.4, 5.9, 18.1)
    m = m + g2
    w = m
    return wiele("scisk|clamp", m, 2) + wiele("sruba|screw", s_, 2) + wiele("slupek|post", p, 2), stoi(m) + s_.translate((60, 60, 0)) + p.rotate((0, 0, 0)).translate((60, 90, 0))


@dom(815, "Obręcz 16 cm na piłkę do 11 cm. Wieszak na drzwi do 42 mm (`T`), sznurek na siatkę przewlekasz przez otwory. Nie do wsadów.", "A 16 cm hoop for a ball up to 11 cm. Hangs over a door up to 42 mm thick (`T`); lace a net through the holes. No dunking.", kam=(-55, 26), tyl=False, zmiany=MOC)
def kosz_drzwi():
    T, r = 42.5, 78.0
    o = P(0, 0, r, 160).difference(P(0, 0, r - 8, 160)).union(box(-56, -r - 11, 56, -r + 5).difference(P(0, 0, r - 4)))
    o = fazowany(gladko(o, 1), 0, 8, 1) - suma(walec(1.8, -1, 9, (r - 4) * np.cos(q), (r - 4) * np.sin(q), n=12) for q in np.radians(range(-50, 231, 20)))
    h = unary_union([box(0, -78, 5, 5), box(0, 0, T + 10, 5), box(T + 5, -40, T + 10, 5), box(-13, -78, 0, -74), box(-13, -78, -9.5, -58), box(-13, -65.6, 1, -62)]).difference(box(-9.5, -74, 0, -65.6))
    h = profil(gladko(h, .3), 24, .8)                                      # listwa obreczy wchodzi od boku w gniazdo 9,5 x 8,4
    w = o.translate((0, r + 11 + .1, -73.9)).rotate((0, 0, 180)) + suma(h.transform(np.array([[0, 0, 1, x - 12], [1, 0, 0, 9.5], [0, 1, 0, 0]], float)) for x in (-40, 40))
    return [("obrecz|hoop", o)] + wiele("wieszak|hanger", h, 2), w


@dom(816, "Pięć kręgli z numerami od 1 do 5 i trzy ringa. Rzucasz i liczysz punkty.", "Five pins numbered 1 to 5 and three rings. Throw and add up the points.", kam=(-60, 24), tyl=False)
def celownik():
    out = []
    for i in range(5):
        k = obrot([(0, 0), (16, 0), (18, 10), (16, 26), (9, 44), (9, 52), (11, 60), (8, 69), (0, 72)], 64) - obrot([(0, -1), (13.4, -1), (15.8, 10), (13.8, 25), (5, 42), (0, 47)], 48)
        k -= przod(N(str(i + 1), 13, 12, 0, 13), -30, -16.6)
        out.append((f"kregiel_{i + 1}|pin_{i + 1}", k))
    r = [(f"ringo_{i + 1}|ring_{i + 1}", obrot([(29, 0), (33, 0), (35, 2), (35, 4), (33, 6), (29, 6), (27, 4), (27, 2)], 96)) for i in range(3)]
    return out + r, rowno([m for _, m in out], 52, 3, 52) + suma(m.translate((190, 60 * i, 0)) for i, (_, m) in enumerate(r))


@dom(817, "Dziesięć kręgli po 12 cm i kula 6 cm. Puste w środku, dno otwarte, więc idzie mało filamentu.", "Ten 12 cm pins and a 6 cm ball. Hollow with an open base, so they use little filament.", kam=(-60, 20), tyl=False, zmiany={**TYL, "wall_loops": "2", "sparse_infill_density": "8%"})
def kregle():
    z = [(0, 14), (18, 17), (40, 19.5), (62, 15), (84, 8.6), (92, 8.2), (104, 11), (113, 9), (118, 5)]
    k = obrot([(0, 0)] + [(r, h) for h, r in z] + [(0, 120)], 64) - obrot([(0, -1), (12.3, -1)] + [(r - 1.7, h) for h, r in z[:5]] + [(0, 93)], 48)
    b = Manifold.sphere(26, 96).translate((0, 0, 25)).trim_by_plane((0, 0, 1), 0)
    return wiele("kregiel|pin", k, 10) + [("kula|ball", b)], suma(k.translate((46 * (j - i / 2), 40 * i, 0)) for i in range(4) for j in range(i + 1)) + b.translate((0, -90, 0))


@dom(818, "Skorupy 7 cm na gwint: wsypujesz ryż, więc nie dudnią o podłogę. Cztery bule i świnka 3,5 cm.", "7 cm shells on a thread: fill them with rice so they don't thud. Four boules and a 3.5 cm jack.", kam=(-60, 28), tyl=False, zmiany=ZM)
def bule():
    r = 35.0
    f = P(.8, 0, 16.4, 72)
    a = Manifold.sphere(r, 80).translate((0, 0, r)).trim_by_plane((0, 0, 1), 2.4) - obrot([(0, 5), (18, 5), (31.6, 20), (32.4, 35), (28, 48), (17.4, 59), (17.4, 90), (0, 90)], 64)
    a -= skret(f.buffer(.38), 14, 360 * 14 / 3.6, co=.3).translate((0, 0, 57)) - Manifold()
    a = Manifold.sphere(r, 80).translate((0, 0, r)).trim_by_plane((0, 0, 1), 2.4) - obrot([(0, 5), (13, 5), (28.4, 20), (32.4, 35), (27, 47), (15.2, 58), (0, 58)], 64) - skret(f.buffer(.38), 16, 360 * 16 / 3.6, co=.3).translate((0, 0, 57)) - walec(20, 66.4, 90, n=96)
    k = walec(19.7, 0, 2.2, n=96) + skret(f, 6.6, 360 * 6.6 / 3.6, co=.3).translate((0, 0, 2.1)) - klocek(-8, 8, -1.2, 1.2, -1, 1.4)
    s_ = Manifold.sphere(17.5, 64).translate((0, 0, 16.6)).trim_by_plane((0, 0, 1), 0)
    a = a.translate((0, 0, -2.4))
    return wiele("bula|boule", a, 4) + wiele("korek|plug", k, 4) + [("swinka|jack", s_)], rowno([a + k.rotate((180, 0, 0)).translate((0, 0, 66.2))] * 4, 84, 2) + s_.translate((180, 40, 0))


@dom(819, "Na bidon do 75 mm (`D`). Szeroka podstawa z otwartym bokiem na uchwyt.", "For bottles up to 75 mm wide (`D`). A wide base with an open side for the handle.", kam=(-58, 28), tyl=False)
def bidon_mata():
    D = 75.0
    m = fazowany(P(0, 0, 62, 128), 0, 5, 1) - prism(siatka(P(0, 0, 58).difference(P(0, 0, 43)), 12, 4, 1.1, .5), -1, 9) + walec(D / 2 + 2.6, 4.9, 34, n=128) - walec(D / 2 + .4, 3, 99, n=128) - klocek(20, 90, -11, 11, 5, 99)
    return [("podstawa|base", m)]


@dom(820, "Rozcięta obręcz na rulon 11-13 cm (`D`), wsuwasz ją na zwiniętą matę. Na jedną matę wydrukuj plik dwa razy. Oczka na pasek do noszenia.", "A split ring for a rolled mat 11 to 13 cm wide (`D`). Print the file twice for one mat. Slots take a carrying strap.", kam=(-60, 26), tyl=False, zmiany=ZM)
def mata():
    D = 116.0
    r = D / 2
    g = P(0, 0, r + 3, 128).difference(P(0, 0, r, 128)).difference(Polygon([(0, 0), (-60, -120), (60, -120)])).union(affinity.translate(R(40, 16, 5), 0, r + 7).difference(affinity.translate(R(28, 5, 2), 0, r + 9))).difference(P(0, 0, r))
    g = g.union(unary_union([P(s * (r + 1.5) * .4472, -(r + 1.5) * .8944, 3.6) for s in (-1, 1)]))
    m = prism(gladko(g, .8), 0, 18)
    return [("obrecz|ring", m)], m.rotate((90, 0, 0)) + m.rotate((90, 0, 0)).translate((0, 160, 0))


@dom(821, "Trzy głębokie haki: na torbę, kask i ochraniacze. Do 5 kg na hak." + WK[0] + NIE[0], "Three deep hooks for the bag, helmet and pads. Up to 5 kg per hook." + WK[1] + NIE[1], kam=(-56, 26), zmiany=MAX)
def stroj():
    m = haki(220, [-80, 0, 80], 74, 64, 10, sruby=[-40, 40])
    return [("wieszak|hanger", m)], m.rotate((90, 0, 0))


@dom(822, "Tubka 9 cm na cztery igły i smar, wieczko na wcisk.", "A 9 cm tube for four needles and grease, with a push-on cap.", kam=(-60, 22), tyl=False)
def igly():
    a = walec(11, 0, 58, n=64) + walec(9.4, 57.9, 66, n=64) - walec(7.8, 2, 90, n=64)
    b = walec(11, 0, 30, n=64) - walec(9.55, 20.0, 60, n=64) - walec(7.8, 2, 40, n=64)
    b = walec(11, 0, 30, n=64) - walec(9.6, 21.4, 60, n=64) - Manifold.batch_hull([walec(7.8, 2, 19.5, n=64), walec(9.6, 21.3, 21.4, n=64)])
    return [("tubka|tube", a), ("wieczko|cap", b)], a + b.translate((36, 0, 0))


@dom(823, "Sprężynująca kulka 5 cm z ośmiu żeber. PETG, myj od razu po użyciu, bo w warstwach zostaje mleko.", "A springy 5 cm ball made of eight ribs. PETG, and rinse it straight after use since milk stays between the layers.", kam=(-60, 26), tyl=False, zmiany=ZM)
def odzywka():
    r = 25.0
    m = Manifold()
    q = np.linspace(-68, 68, 40)
    zeb = LineString([(r * np.cos(np.radians(t)), r * np.sin(np.radians(t)) + 23.2) for t in q]).buffer(1.5)
    for i in range(8):
        m += przod(zeb, -1.5, 1.5).rotate((0, 0, 45 * i))
    m += walec(10.6, 0, 2.6, n=64) - walec(6, -1, 9, n=48) + walec(10.6, 44.6, 47, n=64) - walec(6, 40, 60, n=48)
    return [("kulka|whisk_ball", m.trim_by_plane((0, 0, 1), 0))]


@dom(824, "Dociskasz klips do buta i chowasz końcówki. Cztery sztuki, na sznurówki do 6 mm.", "Slide it down to the shoe and tuck the ends in. You get four, for laces up to 6 mm.", kam=(-66, 42), tyl=False, zmiany=ZM)
def sznurowki():
    g = R(30, 16, 6).difference(unary_union([P(-6, 0, 3), P(6, 0, 3), Polygon([(-6, 1.0), (6, 1.0), (6, -1.0), (-6, -1.0)])]))
    m = profil(gladko(g, .5), 10, 1)
    return wiele("klips|clip", m, 4), rowno([m] * 4, 40, 2)


def _gwizdek(L=46.0, w=15.0):
    """Gwizdek prosty (rurka z krawedzia), lezy na boku; bez kulki."""
    H = 17.0
    m = fazowany(gladko(box(0, 0, L, H), 2), 0, w, 1)
    # kanal powietrza 0,. do okna; komora za oknem
    m -= klocek(-1, 17.1, 11.2, 13.0, 2.2, w - 2.2)
    m -= prism(Polygon([(17, 3), (L - 4, 3), (L - 4, 14), (24, 14), (17, 12.9)]), 2.2, w - 2.2)
    m -= prism(Polygon([(17, 12.8), (22.0, 12.8), (29, H + .1), (17, H + .1)]), 2.2, w - 2.2)
    return m


@dom(825, "Rurka z krawędzią, bez kulki. Trzy sztuki. Głośny z bliska, więc nie gwiżdż nikomu przy uchu.", "A tube with a sharp edge and no pea. You get three. Loud up close, so never blow it next to anyone's ear.", kam=(-60, 34), tyl=False, zmiany={**TYL, "layer_height": "0.16", "wall_loops": "3"})
def gwizdek():
    m = _gwizdek() + prism(P(50, 8.5, 6).difference(P(51, 8.5, 3)).difference(box(0, 0, 45.6, 20)), 0, 5)
    return wiele("gwizdek|whistle", m, 3), rowno([m.transform(XZ)] * 3, 66, 1, 34)


@dom(826, "Sześć śledzi 18 cm, przekrój w kształcie krzyża. Tylko na miękką ziemię, wbijaj dłonią. PETG.", "Six 18 cm pegs with a cross-shaped section. Soft ground only, push them in by hand. PETG.", kam=(-62, 34), tyl=False, zmiany=MAX)
def sledzie():
    g = gladko(Polygon([(-90, 0), (-66, -5), (70, -6.4), (70, -14), (76, -14), (82, -7), (88, -7), (88, 7), (-66, 5)]), 1)
    m = prism(g, 0, 4) + prism(Polygon([(-88, -.4), (-66, -1.6), (84, -1.6), (84, 1.6), (-66, 1.6), (-88, .4)]), 3.9, 9)
    m += prism(Polygon([(-88, -.4), (-66, -1.6), (84, -1.6), (84, 1.6), (-66, 1.6), (-88, .4)]), 0, 1)
    return wiele("sledz|peg", m, 6), rowno([m] * 6, 1, 1, 24)


@dom(827, "Trzy otwory na linkę 2-4 mm: przesuwasz i linka sama się klinuje. Osiem sztuk, PETG.", "Three holes for a 2 to 4 mm line: slide it and the line jams by itself. You get eight, PETG.", kam=(-66, 42), tyl=False, zmiany=MOC)
def linka():
    g = gladko(R(46, 13, 5), .5).difference(unary_union([P(-16, 0, 2.3), P(0, 0, 2.3), P(16, 0, 2.3)]))
    return wiele("napinacz|tensioner", profil(g, 5, .9), 8), rowno([profil(g, 5, .9)] * 8, 56, 2, 22)


@dom(828, "Ramka z okienkiem 24 x 40 mm na naklejkę odblaskową, klips na linkę do 4 mm. Sześć sztuk.", "A frame with a 24 x 40 mm window for a reflective sticker and a clip for lines up to 4 mm. You get six.", kam=(-68, 42), tyl=False, zmiany=ZM)
def odblaski():
    g = R(32, 50, 5)
    m = fazowany(g, 0, 2.4, .4) - prism(R(24.4, 40.4, 2), 1.6, 9)
    k = P(0, 30, 5.2).difference(P(0, 30, 2.1)).difference(Polygon([(0, 30), (-4, 42), (4, 42)])).union(box(-6, 24, 6, 26))
    m += prism(gladko(k, .3), 0, 6)
    return wiele("ramka|frame", m, 6), rowno([m] * 6, 42, 3, 68)


@dom(829, "Koszyk na latarkę do 32 mm (`D`) i karabińczyk u góry. Światło idzie w dół przez kratkę.", "A basket for a torch up to 32 mm (`D`) with a hook at the top. The light shines down through the grille.", kam=(-55, 22), tyl=False, zmiany=ZM)
def latarka_nam():
    D = 32.0
    m = walec(D / 2 + 2, 0, 60, n=96) - walec(D / 2 + .3, 2, 99, n=96) - walec(D / 2 - 3, -1, 9, n=96)
    m -= suma(przod(gladko(Polygon([(-6, 18), (0, 11), (6, 18), (6, 40), (0, 48), (-6, 40)]), 1), -40, 0).rotate((0, 0, 60 * i + 30)) for i in range(6))
    m += przod(unary_union([krzywa2([(-D / 2 - .6, 56), (-D / 2 + 1, 74), (0, 86), (D / 2 - 1, 74), (D / 2 + .6, 56)], 80).buffer(2.4), P(0, 93, 8).difference(P(0, 93, 4))]).difference(box(-D / 2 - .0, 0, D / 2 + .0, 60)), -4, 4)
    return [("koszyk|basket", m)]


@dom(830, "Dwie szczęki i klin: im mocniej ciągnie wiatr, tym mocniej trzyma. Cztery sztuki, PETG, do plandeki do 1 mm.", "Two jaws and a wedge: the harder the wind pulls, the tighter it grips. You get four, PETG, for tarps up to 1 mm thick.", kam=(-60, 34), tyl=False, zmiany=MAX)
def plandeka():
    z = lambda y, s: unary_union([Polygon([(-20 + 5 * i, y), (-17.5 + 5 * i, y + s * 1.4), (-15 + 5 * i, y)]) for i in range(8)])
    s1 = Polygon([(-24, 0), (24, 0), (24, 5), (-24, 10)]).union(affinity.translate(unary_union([Polygon([(-20 + 5 * i, .1), (-17.5 + 5 * i, -1.3), (-15 + 5 * i, .1)]) for i in range(8)]), 0, 0))
    j = prism(gladko(s1, .15), 0, 22)
    k = gladko(Polygon([(-34, -17), (24, -13), (24, 13), (-34, 17)]), 2).difference(Polygon([(-26, -11.9), (30, -6.6), (30, 6.6), (-26, 11.9)])).union(gladko(affinity.translate(R(18, 22, 6), -38, 0).difference(P(-39, 0, 4.4)), .5))
    k = prism(k, 0, 22)
    return wiele("klin|jaw", j, 8) + wiele("obejma|sleeve", k, 4), k + j.translate((2, .9, 0)) + j.mirror((0, 1, 0)).translate((2, -.9, 0)) + k.translate((0, 50, 0))


@dom(831, "Na szyjkę 28-32 mm (`D`) i zakrętkę 30 mm: pasek trzyma obie razem, a oczko mieści karabińczyk. PETG albo TPU.", "For a 28 to 32 mm neck (`D`) and a 30 mm cap: the strap keeps them together and the eye takes a carabiner. PETG or TPU.", kam=(-70, 44), tyl=False, zmiany=ZM)
def korek_kar():
    D = 28.6
    g = unary_union([P(-38, 0, D / 2 + 3).difference(P(-38, 0, D / 2)), P(38, 0, 18.4).difference(P(38, 0, 15.4)), box(-22.6, -4, 21.6, 4), P(-61, 0, 7).difference(P(-62, 0, 3.6))]).difference(P(-38, 0, D / 2)).difference(P(38, 0, 15.4))
    return wiele("pasek|strap", prism(gladko(g, .5), 0, 2.4), 2), rowno([prism(gladko(g, .5), 0, 2.4)] * 2, 1, 1, 46)


@dom(832, "Zakręcana tuba 6 cm na trzydzieści zapałek, draska wklejona w wieczko. Dodaj oring 24 mm, bo sam wydruk nie jest wodoszczelny.", "A 6 cm screw tube for thirty matches, with the striker glued into the lid. Add a 24 mm O-ring: a print alone is not waterproof.", kam=(-60, 24), tyl=False, zmiany=ZM)
def zapalki():
    f = P(.7, 0, 13.4, 64)
    a = fazowany(P(0, 0, 17, 64), 0, 46, 1) + skret(f, 9, 360 * 9 / 3.2, co=.25).translate((0, 0, 45.9)) - walec(10.8, 2.4, 80, n=64)
    b = fazowany(fala(17, .6, 18), 0, 20, 1) - skret(f.buffer(.36), 11, 360 * 11 / 3.2, co=.25).translate((0, 0, 9.4)) - walec(10.8, 2.4, 10, n=64)
    return [("tuba|tube", a), ("wieczko|lid", b)], a + b.translate((46, 0, 0))


@dom(833, "Długość 21 cm, sprężynuje na końcu. PETG. Szkło i igły zostaw komuś z odpowiednim sprzętem.", "21 cm long with a springy end. PETG. Leave glass and needles to someone with the right gear.", kam=(-66, 34), tyl=False, zmiany=MOC)
def szczypce():
    q = [(-96, 3), (-98, 12), (-88, 17), (-40, 21), (40, 18), (106, 5)]
    r = krzywa2(q, 90).buffer(2.4)
    g = r.union(affinity.scale(r, 1, -1, origin=(0, 0))).union(P(-97, 0, 7)).union(unary_union([Polygon([(80 + 8 * i, s * (9.2 - 1.6 * i)), (88 + 8 * i, s * (7.4 - 1.6 * i)), (84 + 8 * i, s * (4.6 - 1.6 * i))]) for i in range(3) for s in (-1, 1)]))
    m = prism(gladko(g, .5), 0, 16)
    return [("szczypce|tongs", m)], m


@dom(834, "Na szkiełko 50 mm (`D`) grubości do 8 mm: oprawka z dwóch połówek na wcisk i rączka. Nie zostawiaj lupy na słońcu, bo może zapalić papier.", "For a 50 mm glass (`D`) up to 8 mm thick: a two-part press-fit frame with a handle. Never leave a magnifier in the sun, it can start a fire.", kam=(-70, 34), tyl=False, zmiany=ZM)
def lupa():
    D = 50.4
    g = P(0, 0, D / 2 + 6, 128).union(gladko(affinity.translate(R(100, 20, 9), D / 2 + 50, 0), 2))
    g = gladko(g, 2)
    a = fazowany(g, 0, 9, 1.4) - walec(D / 2, 1.6, 30, n=128) - walec(D / 2 - 2, -1, 9, n=128) - walec(D / 2 + 2.6, 6.6, 30, n=128) - walec(3, -1, 20, D / 2 + 92, 0)
    b = walec(D / 2 + 2.45, 0, 2.4, n=128) - walec(D / 2 - 2, -1, 9, n=128) + suma(klocek(D / 2 + 1, D / 2 + 2.65, -2, 2, 0, 2.4).rotate((0, 0, 45 * i)) for i in range(8))
    return [("oprawka|frame", a), ("pierscien|ring", b)], a + b.translate((0, 90, 0))


@dom(835, "Słoiczek 7 cm z siatką 1,5 mm i miejscem na okrągłą szybkę z folii 58 mm w wieczku. Wypuść gościa po kilku minutach.", "A 7 cm jar with 1.5 mm slots and a seat for a 58 mm disc of clear film in the lid. Let your guest go after a few minutes.", kam=(-60, 30), tyl=False)
def robaki():
    m = walec(35, 0, 46, n=128) - walec(33, 2, 60, n=128) - suma(klocek(0, 60, -.75, .75, 12, 36).rotate((0, 0, 9 * i)) for i in range(40))
    w = fazowany(P(0, 0, 37.6, 128), 0, 12, .8) - walec(35.2, 4.4, 30, n=128) - walec(29.4, 2, 5, n=96) - walec(26, -1, 9, n=96)
    p = walec(29.3, 0, 1.2, n=96) - walec(26, -1, 9, n=96)
    return [("sloik|jar", m), ("wieczko|lid", w), ("pierscien|ring", p)], m + w.rotate((180, 0, 0)).translate((0, 0, 50.6))


@dom(836, "Na igłę kompasu do 45 mm na ostrzu szpilki. Podziałka co 15 stopni i kierunki. Do nauki, w góry weź prawdziwy.", "For a compass needle up to 45 mm on a pin. Marks every 15 degrees. For learning; take a real one hiking.", kam=(-68, 38), tyl=False)
def kompas(en=False):
    m = fazowany(P(0, 0, 32, 128).union(P(0, 34, 7)), 0, 12, .8) - walec(28, 2.4, 30, n=128) - walec(4, -1, 20, 0, 36, n=32) + walec(4, 2.3, 5, r2=2) - walec(.45, 1, 20, n=10)
    m += obrot([(24, 2.3), (28.1, 2.3), (28.1, 7), (27, 7)], 96)
    K = ("N", "E", "S", "W")
    m -= prism(unary_union([N(z, 5.6, 6, 17 * np.sin(np.pi / 2 * i), 17 * np.cos(np.pi / 2 * i)) for i, z in enumerate(K)] + [affinity.rotate(box(-.3, 21.4, .3, 23.6), 15 * i, origin=(0, 0)) for i in range(24)]), 1.8, 2.41)
    p = walec(27.9, 0, 1.0, n=96) - walec(25, -1, 9, n=96)
    return [("obudowa|case", m), ("pierscien|ring", p)], m


@dom(837, "Liczony dla 52 stopni szerokości (`F`), czyli środkowej Polski. Ustaw trójkąt na północ. Latem dodaj godzinę.", "Calculated for 52 degrees north (`F`). Point the triangle north. Add an hour in summer.", kam=(-62, 34), tyl=False)
def sloneczny():
    F = np.radians(52.0)
    m = fazowany(P(0, 0, 70, 160), 0, 5, .8)
    y0 = -24.0
    t = []
    for h in range(5, 20):
        H = np.radians(15 * (h - 12))
        a = np.arctan2(np.sin(F) * np.sin(H), np.cos(H))
        ln = LineString([(8 * np.sin(a), y0 + 8 * np.cos(a)), (120 * np.sin(a), y0 + 120 * np.cos(a))]).buffer(.45).intersection(P(0, 0, 54))
        q = LineString([(0, y0), (160 * np.sin(a), y0 + 160 * np.cos(a))]).intersection(P(0, 0, 61).exterior)
        t.append(ln)
        if not q.is_empty:
            q = q if q.geom_type == "Point" else max(q.geoms, key=lambda p: p.distance(P(0, y0, .1)))
            t.append(N(str(h), 5.6, 8, q.x, q.y))
    m -= prism(unary_union(t).difference(box(-2.4, y0 - 4, 2.4, 60)), 4.3, 9) + klocek(-1.6, 1.6, y0 - .1, y0 + 62.1, 1.6, 9)
    g = prism(Polygon([(0, 0), (62, 0), (62, 3.3), (62, 3.3 + (62) * np.tan(F) * .985), (0, 3.3)]), 0, 3)
    A = np.array([[0, 0, 1, -1.5], [1, 0, 0, y0], [0, 1, 0, 1.7]], float)
    return [("tarcza|dial", m), ("gnomon|gnomon", g)], m + g.transform(A)


@dom(838, "Gwizdek z miejscem na okrągłe lusterko 25 mm (`D`) i oczkiem. Lusterkiem puszczasz zajączka, gdy potrzebujesz pomocy.", "A whistle with a seat for a 25 mm round mirror (`D`) and an eye. Flash the mirror when you need help.", kam=(-60, 34), tyl=False, zmiany={**TYL, "layer_height": "0.16", "wall_loops": "3"})
def szlak():
    D = 25.4
    m = _gwizdek() + fazowany(P(60, 8.5, 16.4, 64).difference(box(0, -20, 45.9, 40)), 0, 7, .8) + prism(P(80, 8.5, 6).difference(P(81, 8.5, 3)).difference(P(60, 8.5, 16)), 0, 5)
    return [("brelok|keychain", m - walec(D / 2, 4.6, 20, 61, 8.5, n=64))]


@dom(839, "Na widelec i nóż do 21 cm długości i 28 mm szerokości. Wieko się wysuwa. Sztućce wkładaj suche.", "For a fork and knife up to 21 cm long and 28 mm wide. A sliding lid. Pack them dry.", kam=(-60, 34), tyl=False)
def sztucce():
    m, v = z_wiekiem(218, 62, 18)
    m += klocek(-109, 109, -.7, .7, 1, 18)
    return [("etui|case", m), ("wieko|lid", v)], m + v.translate((70, 0, 19.4))


@dom(840, "Na rurkę 16-20 mm (`D`) i kubek do 82 mm. PETG, śruba M4 x 25. Nie na wrzątek.", "For a 16 to 20 mm tube (`D`) and a mug up to 82 mm. PETG, an M4 x 25 bolt. Not for boiling drinks.", kam=(-55, 28), tyl=False, zmiany=MOC)
def krzeslo_kubek():
    D, K = 18.0, 82.0
    y = K / 2 + D / 2 + 10
    g = unary_union([P(0, 0, D / 2 + 5), box(-10, D / 2, 10, D / 2 + 14), affinity.translate(R(14, 16, 2), 0, -D / 2 - 8)])
    m = fazowany(gladko(g, 1).difference(P(0, 0, D / 2 + .1)).difference(box(-1.4, -60, 1.4, 0)), 0, 26, 1)
    m -= walec(2.2, -30, 30, n=8).rotate((0, 90, 0)).translate((0, -D / 2 - 10, 13))
    m += (walec(K / 2 + 3, 0, 26, 0, y, n=128) - walec(D / 2 + .1, -1, 60, n=96)) - walec(K / 2, 2.6, 60, 0, y, n=128) - walec(K / 2 - 9, -1, 9, 0, y, n=96)
    return [("uchwyt|holder", m)]


@dom(841, "Na nogę 20-24 mm (`D`), talerz 9 cm. Cztery sztuki, wchodzą na wcisk. PETG.", "For 20 to 24 mm legs (`D`), 9 cm feet. You get four, they press on. PETG.", kam=(-58, 28), tyl=False, zmiany=MOC)
def piasek_nogi():
    D = 22.0
    m = fazowany(P(0, 0, 46, 96), 0, 4, .8) - prism(siatka(P(0, 0, 44).difference(P(0, 0, 19)), 14, 5, 1.1, 1), -1, 9) + walec(D / 2 + 4, 0, 26, n=64) + suma(bok(Polygon([(12, 3.9), (42, 3.9), (12, 24)]), -1.6, 1.6).rotate((0, 0, 60 * i)) for i in range(6)) - walec(D / 2 + .2, 3, 40, n=64) - klocek(-1, 1, -40, 40, 12, 40)
    return wiele("stopa|foot", m, 4), rowno([m] * 4, 100, 2)


@dom(842, "Świder 20 cm z rączką, na maszt do 32 mm (`D`). PETG. W silny wiatr złóż parasol, żadna kotwica z druku go nie utrzyma." + NIE[0], "A 20 cm auger with a handle for poles up to 32 mm (`D`). PETG. Fold the umbrella in strong wind; no printed anchor will hold it." + NIE[1], kam=(-60, 16), tyl=False, zmiany=MAX)
def kotwica():
    D = 32.0
    g = P(0, 0, 11).union(affinity.scale(P(0, 0, 1, 64), 25, 8))
    sw = skret(gladko(g, 1), 130, 330, .6, 1.0)
    sw = sw + Manifold.batch_hull([walec(10, 0, 120, n=48), walec(1.5, 149, 150, n=24)])
    a = walec(D / 2 + 6, 0, 66, n=96) + klocek(-60, 60, -9, 9, 0, 16) - walec(D / 2 + .4, 0 - 1, 60, n=96)
    a = walec(D / 2 + 6, 0, 60, n=96) + prism(gladko(R(130, 20, 9), 1), 0, 16) - walec(D / 2 + .4, -1, 50, n=96) - suma(walec(2.4, 0, 60, n=8).rotate((0, 90, 0)).translate((0, 0, 30)) for _ in (0,))
    c = a + sw.translate((0, 0, 59.9))
    return [("kotwica|anchor", c)], c.rotate((180, 0, 0)).translate((0, 0, 210))


@dom(843, "Wieża 10 cm z blankami i kawałek muru. Mokry piasek ubijasz, odwracasz i zdejmujesz. PETG.", "A 10 cm tower with battlements and a piece of wall. Pack wet sand, flip and lift. PETG.", kam=(-60, 28), tyl=False, zmiany=ZM)
def zamek():
    o = walec(48, 0, 100, r2=52, n=96)
    blank = suma(klocek(20, 60, -9, 9, 0, 14).rotate((0, 0, 60 * i)) for i in range(6)) ^ (walec(45.6, 0, 14, r2=46, n=96) - walec(26, -1, 20, n=96))
    w = blank.translate((0, 0, 2)) + walec(45.6, 15.9, 101, r2=49.6, n=96)
    a = o - w
    m = Manifold.batch_hull([prism(R(90, 34, 3), 0, .1), prism(R(100, 44, 4), 60, 60.1)])
    wm = Manifold.batch_hull([prism(R(85, 29, 2), 13.9, 14), prism(R(95.4, 39.4, 3), 60.1, 60.2)]) + suma(Manifold.batch_hull([klocek(x - 8, x + 8, -13.4, 13.4, 2, 2.1), klocek(x - 9, x + 9, -14.4, 14.4, 14, 14.1)]) for x in (-32, 0, 32))
    return [("wieza|tower", a), ("mur|wall", m - wm)], a + (m - wm).translate((110, 0, 0))


@dom(844, "Łódka 18 cm z ładownią i mostkiem. Pływa po wannie i kałuży. Trzy ścianki wystarczą, żeby nie ciekła od razu.", "An 18 cm boat with a hold and a bridge. Fine for the bath or a puddle. Three walls keep the water out for a while.", kam=(-55, 26), tyl=False, zmiany=ZM)
def lodeczka():
    k = lambda s, w: gladko(Polygon([(-80 * s, -w), (30 * s, -w), (70 * s, -w * .62), (96 * s, 0), (70 * s, w * .62), (30 * s, w), (-80 * s, w)]), 3)
    m = Manifold.batch_hull([prism(k(.86, 24), 0, .1), prism(k(1, 36), 34, 34.1)]) - Manifold.batch_hull([prism(k(.86, 24).buffer(-1.4), 1.8, 1.9), prism(k(1, 36).buffer(-2), 34.1, 34.2)])
    m += fazowany(affinity.translate(R(36, 40, 4), -50, 0), 1, 50, 1) - Manifold()
    m -= suma(przod(gladko(box(x - 5, 36, x + 5, 44), 1.4), -40, -18.8) for x in (-58, -42)) + klocek(-34, -31.4, -14, 14, 36, 44)
    m += walec(6, 49, 66, -54, 0, r2=5, n=48) - walec(3.6, 52, 80, -54, 0, n=32)
    return [("lodka|boat", m)]


@dom(845, "Szpula 11 cm z rączką w środku, mieści około 60 m sznurka.", "An 11 cm reel with a grip in the middle; holds about 60 m of line.", kam=(-60, 34), tyl=False, zmiany=ZM)
def latawiec_szp():
    g = P(0, 0, 58, 128)
    ok = affinity.translate(R(74, 28, 13), 0, 20).union(affinity.translate(R(74, 28, 13), 0, -20))
    a = fazowany(g.difference(ok), 0, 3.4, .8) + prism(P(0, 0, 47, 128).difference(P(0, 0, 44, 128)), 3.3, 22)
    b = fazowany(g.difference(ok), 0, 3.4, .8) + prism(P(0, 0, 43.8, 128).difference(P(0, 0, 41, 128)).difference(ok), 3.3, 18) - klocek(50, 60, -1, 1, -1, 9)
    return [("polowa_1|half_1", a), ("polowa_2|half_2", b)], a + b.rotate((180, 0, 0)).translate((0, 0, 25.5))


@dom(846, "Krzyżak i cztery końcówki na kije 6 mm (`D`). Folię 60 x 80 cm przyklejasz taśmą. Nie puszczaj przy liniach energetycznych.", "A cross and four end caps for 6 mm sticks (`D`). Tape on a 60 x 80 cm sheet. Never fly near power lines.", kam=(-65, 40), tyl=False, zmiany=ZM)
def latawiec():
    D = 6.2
    m = fazowany(gladko(unary_union([R(64, 15, 5), R(15, 64, 5)]), 2), 0, 11, 1)
    m -= suma(walec(D / 2, 4, 60, n=8).rotate((0, 90, 0)).rotate((0, 0, 90 * i)).translate((0, 0, 5.5)) for i in range(4)) + walec(1.6, -1, 20, n=16)
    k = fazowany(gladko(R(26, 14, 5), 1).difference(P(-8.6, 0, 1.6)), 0, 11, 1) - walec(D / 2, -4, 30, n=8).rotate((0, 90, 0)).translate((0, 0, 5.5))
    return [("krzyzak|cross", m)] + wiele("koncowka|end_cap", k, 4), m + suma(k.translate((56, 0, 0)).rotate((0, 0, 90 * i)) for i in range(4))


@dom(847, "24 cm: z jednej strony centymetry, z drugiej „ta się nie liczy”, „prawie”, „foto” i „nikt nie uwierzy”.", "24 cm: centimetres on one side and \"doesn't count\", \"almost\", \"photo\" and \"no one will believe it\" on the other.", kam=(-80, 50), tyl=False)
def ryby(en=False):
    T = ("DOESN'T COUNT", "ALMOST", "PHOTO!", "NO ONE WILL BELIEVE") if en else ("NIE LICZY SIĘ", "PRAWIE", "FOTO!", "NIKT NIE UWIERZY")
    g = gladko(box(-120, -17, 120, 17), 2).union(gladko(Polygon([(-118, 0), (-124, 14), (-118, 17), (-118, -17), (-124, -14)]), .5)).intersection(box(-122, -20, 122, 20))
    kr = unary_union([box(-116 + i * 5 - .3, 17 - (9 if i % 10 == 0 else 7 if i % 2 == 0 else 4), -116 + i * 5 + .3, 20) for i in range(47)] + [N(str(i), 5.4, 9, -116 + 10 * i, 3) for i in range(1, 23)])
    ts = unary_union([N(t, 8, 50, x, 0) for t, x in zip(T, (-86, -30, 24, 84))] + [box(x - .5, -13, x + .5, 13) for x in (-58, -3, 52)])
    return [("miarka|ruler", prism(g, 0, 3.4) - prism(kr, 2.7, 9) - prism(affinity.scale(ts, -1, 1, origin=(0, 0)), -1, .7))]


@dom(848, "Pudełko 12 x 7 cm, w środku miejsce na piankę 8 mm, w którą wbijasz haczyki. Wieko zamyka się na wcisk.", "A 12 x 7 cm box with room for 8 mm foam to hold the hooks. The lid slides shut.", kam=(-60, 36), tyl=False)
def haczyki_ryb():
    m, v = z_wiekiem(120, 70, 17)
    m += klocek(28, 29.2, -35.5, 35.5, 1, 17) + klocek(28.5, 60.5, -.6, .6, 1, 17)
    return [("pudelko|box", m), ("wieko|lid", v)], m + v.translate((44, 0, 18.4))


@dom(849, "Cegła 20 x 11 x 9 cm. Ubijasz śnieg, odwracasz i zdejmujesz za uchwyty. PETG, bo PLA pęka na mrozie.", "A 20 x 11 x 9 cm brick. Pack the snow, flip and lift by the handles. PETG, since PLA cracks in the frost.", kam=(-56, 30), tyl=False, zmiany=ZM)
def igloo():
    a = Manifold.batch_hull([prism(R(196, 104, 6), 0, .1), prism(R(208, 116, 8), 88, 88.1)])
    w = Manifold.batch_hull([prism(R(191.6, 99.6, 5), 2.2, 2.3), prism(R(203.6, 111.6, 7), 88.1, 88.2)])
    m = a - w - suma(walec(5, -1, 9, x, 0, n=32) for x in (-60, 0, 60))
    u = fazowany(gladko(R(236, 90, 14).difference(unary_union([affinity.translate(R(18, 62, 8), s * 109.5, 0) for s in (-1, 1)])), 1), 76, 88, 1.4)
    u = suma(Manifold.batch_hull([klocek(s * 100 - 2, s * 100 + 2, y - 4, y + 4, 60, 61), klocek(min(s * 100, s * 120), max(s * 100, s * 120), y - 4, y + 4, 80, 88)]) for s in (-1, 1) for y in (-34, 34)) + suma(klocek(min(s * 114, s * 122), max(s * 114, s * 122), -38, 38, 80, 88) for s in (-1, 1))
    return [("forma|mould", m + (u - a))]


@dom(850, "Dwie połówki na zawiasie, kaczka 6 cm. PETG. Śnieg musi być mokry, z puchu nic się nie ulepi.", "Two hinged halves, a 6 cm duck. PETG. The snow must be wet, powder won't stick.", kam=(-60, 34), tyl=False, zmiany=MOC)
def kaczka_sniezka():
    k = Manifold.batch_hull([Manifold.sphere(1, 40).scale((27, 20, 18)).translate((0, 0, 0)), Manifold.sphere(5, 20).translate((-31, 0, 8))]) + Manifold.sphere(14.6, 40).translate((14, 0, 25)) + Manifold.batch_hull([Manifold.sphere(3.4, 20).translate((32, 0, 23)), Manifold.sphere(6, 20).translate((22, 0, 24))])
    k = k.rotate((90, 0, 0))                                                 # podzial w plaszczyznie symetrii (z = 0)
    ob = gladko(unary_union([Polygon(p) for p in k.slice(0).to_polygons()]).buffer(4), 3)
    s_ = prism(ob, 0, 25) - k.translate((0, 0, 25.01))
    s_ = s_
    r = gladko(box(-9, -120, 9, -12).union(ob.intersection(box(-9, -99, 9, 0))), 1)
    A = s_ + prism(gladko(affinity.translate(R(18, 112, 8), 0, -70), 1).difference(ob.buffer(-2)), 0, 25)
    o = P(0, -118, 9)
    zaw = lambda z0, z1: Manifold()
    A = A
    ucho = lambda xs: suma(bok(P(-122, 25, 6, 24).union(Polygon([(-122, 19), (-108, 5), (-108, 25), (-122, 31)])).intersection(box(-140, 5, -100, 31)), x, x + 5.6) for x in xs) - walec(1.75, -20, 20, n=8).rotate((0, 90, 0)).translate((0, -122, 25))
    p = drazek(24, 1.6)
    a, b = A + ucho((-9, 3.2)), A.mirror((1, 0, 0)) + ucho((-3.0,))
    return [("polowa_1|half_1", a), ("polowa_2|half_2", b), ("kolek|pin", p)], a + b.translate((90, 0, 0)) + p.translate((45, 40, 0))
