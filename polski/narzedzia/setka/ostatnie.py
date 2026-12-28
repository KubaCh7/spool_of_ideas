"""Breloki, bizuteria i nauka: 1051-1100."""
from .domowe import *  # noqa: F403
from .fidgety import F
from .mechanizmy import galka, oska
from .ozdoby2 import symbol_st
from .salon import _kot
from .zwierzeta import kap, kula

ZM = {**TYL, "wall_loops": "4"}
MOC = {**TYL, "wall_loops": "6", "sparse_infill_density": "25%"}
LEKKI = {**TYL, "wall_loops": "3", "sparse_infill_density": "10%"}
NIE = (" Na wydruku jeszcze niesprawdzone.", " Not yet tested on a real print.")
MALE = (" Małe części, nie dla dzieci do 3 lat.", " Small parts, not for children under 3.")
N = lambda t, h, w, x=0.0, y=0.0, k=0.0: przes(zmiesc(t, h, w), x, y, k)
WY = np.array([[0, 0, 1, 0], [1, 0, 0, 0], [0, 1, 0, 0]], float)
sr = lambda g: affinity.translate(g, -(g.bounds[0] + g.bounds[2]) / 2, -(g.bounds[1] + g.bounds[3]) / 2)


def ucho(g, x, y, r=5.0, d=2.4):
    """Dokleja oczko na kolko."""
    return g.union(P(x, y, r)).difference(P(x, y, d))


# ---------- breloki ----------
@dom(1051, "Fala 7 cm. Wysokości słupków wpiszesz w pliku (`A`), weź je z obrazka utworu w dowolnym edytorze dźwięku.", "A 7 cm waveform. Set the bar heights in the source (`A`); read them off the track in any audio editor.", kam=(-75, 44), tyl=False, zmiany=ZM)
def fala_dz():
    A = [2, 3, 5, 4, 7, 9, 6, 10, 12, 8, 11, 14, 9, 13, 10, 7, 12, 14, 11, 8, 10, 6, 9, 5, 7, 4, 5, 3, 2]
    g = unary_union([gladko(box(-30 + 2.2 * i - .65, -a / 1.0 * .85, -30 + 2.2 * i + .65, a * .85), .1) for i, a in enumerate(A)] + [box(-34, -1.2, 34, 1.2)])
    return wiele("brelok|keychain", prism(ucho(g, -36, 0), 0, 3), 2), rowno([prism(ucho(g, -36, 0), 0, 3)] * 2, 1, 1, 34)


@dom(1052, "Tabliczka 5 x 3 cm ze szpilką mapy. Współrzędne wpiszesz w pliku (`T`), domyślnie Greenwich.", "A 5 x 3 cm tag with a map pin. Set the coordinates in the source (`T`); the default is Greenwich.", kam=(-78, 46), tyl=False, zmiany=ZM)
def wspolrz():
    T = ("51.4779° N", "0.0015° W")
    g = ucho(R(56, 28, 6), -31, 0, 6, 2.8)
    pin = P(0, 5, 5).union(Polygon([(-4.4, 2.8), (4.4, 2.8), (0, -7)])).difference(P(0, 5, 2))
    return wiele("brelok|keychain", profil(g, 3, .4) - prism(N(T[0], 6.4, 34, 8, 6).union(N(T[1], 6.4, 32, 8, -5.4)).union(affinity.translate(pin, -17, 0)), 2.2, 9), 2), rowno([profil(g, 3, .4) - prism(N(T[0], 6.4, 34, 8, 6).union(N(T[1], 6.4, 32, 8, -5.4)).union(affinity.translate(pin, -17, 0)), 2.2, 9)] * 2, 1, 1, 38)


@dom(1053, "Kółko 5 cm z ulicami, rzeką i parkiem. To przykładowe miasto: swoje ulice wpiszesz w pliku (`U`).", "A 5 cm circle with streets, a river and a park. The town is an example; put your own streets in the source (`U`).", kam=(-78, 46), tyl=False, zmiany=ZM)
def osiedle():
    U = [[(-30, 8), (-6, 5), (12, 9), (30, 6)], [(-30, -10), (-8, -8), (30, -14)], [(-12, 30), (-10, 5), (-14, -30)], [(8, 30), (10, 8), (6, -12), (10, -30)], [(-6, 5), (6, -12)], [(-30, 20), (-11, 16)], [(9, 19), (30, 18)], [(-13, -20), (8, -21)], [(17, 8), (20, -12)], [(-22, 8), (-22, -10)]]
    rz = krzywa2([(-30, -2), (-16, -1), (0, -3), (14, -3), (30, 0)], 40).buffer(1.6)
    k = P(0, 0, 25, 96)
    g = ucho(k, 0, 29)
    m = profil(g, 2, .3) + prism(k.difference(k.buffer(-1.6)), 1.9, 3.4)
    ul = unary_union([LineString(u).buffer(.85 if i < 4 else .6) for i, u in enumerate(U)]).intersection(k)
    m += prism(ul, 1.9, 3.2) + prism(unary_union([P(14 + a, 13 + b, 1.0, 10) for a, b in ((0, 0), (3, 1), (1, 3), (-2, 2))]).intersection(k), 1.9, 3.0)
    return [("brelok|keychain", m - prism(rz.difference(ul).intersection(k.buffer(-1.6)), 1.2, 9))]


@dom(1054, "Dwa breloki 3 cm, które pasują tylko do siebie: na jednym jest pół serca, na drugim druga połowa.", "Two 3 cm keychains that only fit each other: half a heart on each.", kam=(-75, 46), tyl=False, zmiany=ZM)
def puzzle2():
    a = 32.0
    z = unary_union([P(4.6, 1, 4.4), Polygon([(-1, -1.8), (3, -1.2), (3, 3.2), (-1, 3.8)])])
    L_, P_ = box(-a, -a / 2, 0, a / 2), box(0, -a / 2, a, a / 2)
    L_, P_ = L_.union(z), P_.difference(z.buffer(.14))
    s = affinity.scale(sr(symbol("♥", 24)), 1, 1)
    out = []
    for n, g, x in (("lewy|left", L_, -a), ("prawy|right", P_, a)):
        g = ucho(gladko(g, .8), x * 1.06, a / 2 - 3, 5.4, 2.5)
        out.append((n, profil(g, 4, .4) - prism(affinity.translate(s, 1, 0), 3.2, 9)))
    return out, out[0][1].translate((-7, 0, 0)) + out[1][1].translate((7, 0, 0))


@dom(1055, "Żeton 3 cm: na jednej stronie TAK, na drugiej NIE. Rzucasz i masz decyzję.", "A 3 cm chip with YES on one side and NO on the other. Flip it and you've decided.", kam=(-75, 46), tyl=False, zmiany=ZM)
def takniekol(en=False):
    A, B = ("YES", "NO") if en else ("TAK", "NIE")
    g = ucho(fala(16, .5, 26, 208), 0, 19, 4.6, 2.2)
    m = fazowany(g, 0, 3.6, .4) - prism(N(A, 9, 24), 2.9, 9) - prism(affinity.scale(N(B, 9, 24), -1, 1, origin=(0, 0)), -1, .7)
    return wiele("zeton|chip", m, 2), m + m.rotate((0, 180, 0)).translate((44, 0, 3.6))


@dom(1056, "Długość 7 cm. Tępy ząb rozcina taśmę na paczce, a palca nie zrani.", "7 cm long. The blunt tooth opens parcel tape but won't cut a finger.", kam=(-70, 42), tyl=False, zmiany=MOC)
def paczki():
    g = gladko(unary_union([Polygon([(-24, -7), (-24, 7), (10, 6), (34, 1.4), (38, -2), (34, -4), (24, -4), (18, -8)]), P(-24, 0, 7)]), 1.2).difference(P(-24, 0, 2.8))
    m = fazowany(g, 0, 4, .6)
    m -= suma(przod(box(-14 + 5 * i, 3.3, -12.4 + 5 * i, 9), -20, 20) for i in range(4))
    return wiele("brelok|keychain", m, 2), rowno([m] * 2, 1, 1, 22)


@dom(1057, "Końcówka 1,6 x 10 mm na monetowe śruby i mała 0,9 x 4 mm. Do baterii w pilocie, nie do zardzewiałych śrub.", "A 1.6 x 10 mm tip for coin slots and a small 0.9 x 4 mm one. For battery covers, not rusty screws.", kam=(-68, 38), tyl=False, zmiany={**TYL, "wall_loops": "8", "sparse_infill_density": "80%"})
def wkretak():
    g = gladko(unary_union([box(-12, -5, 14, 5), P(0, 0, 9)]), 1.4).difference(P(0, 0, 3))
    m = fazowany(g, 0, 4, .6)
    m += Manifold.batch_hull([klocek(13, 14, -5, 5, 0, 4), klocek(20, 27, -5, 5, 0, 1.6)]) + Manifold.batch_hull([klocek(-13, -12, -4, 4, 0, 4), klocek(-22, -17, -2, 2, 0, .95)])
    return wiele("brelok|keychain", m, 2), rowno([m] * 2, 1, 1, 26)


@dom(1058, "Równe 10 cm z podziałką co milimetr. Sprawdź z prawdziwą linijką, wydruk może się lekko skurczyć.", "Exactly 10 cm with millimetre marks. Check it against a real ruler, prints can shrink slightly.", kam=(-80, 50), tyl=False, zmiany=ZM)
def miarka10():
    g = ucho(gladko(box(0, 0, 100, 14), .3).union(box(0, 0, 100, 3)), -1, 9, 5, 2.4)
    g = gladko(box(0, 0, 100, 14), .3).union(box(0, 0, 100, 3)).union(P(103, 8, 6)).difference(P(104, 8, 2.8))
    kr = unary_union([box(i - .2, -1, i + .2, 5.4 if i % 10 == 0 else 4 if i % 5 == 0 else 2.6) for i in range(1, 100)] + [N(str(i), 4.6, 7, 10 * i, 9.4) for i in range(1, 10)])
    return wiele("miarka|ruler", prism(g, 0, 2.4) - prism(kr, 1.8, 9), 2), rowno([prism(g, 0, 2.4) - prism(kr, 1.8, 9)] * 2, 1, 1, 22)


@dom(1059, "Na diodę 5 mm (`D`) i baterię CR2032 z miejscem na mały przełącznik. Baterię zakręć wieczkiem: połknięta jest śmiertelnie groźna, więc trzymaj z dala od dzieci.", "For a 5 mm LED (`D`) and a CR2032 cell, with room for a small switch. Screw the cap shut: a swallowed cell can kill, so keep it away from children.", kam=(-60, 30), tyl=False, zmiany=ZM)
def lampka_br():
    D = 5.0
    f = P(.7, 0, 13.6, 64)
    m = fazowany(P(0, 0, 16.4, 64).union(box(-9, 8, 9, 22)).union(P(0, 22, 9)), 0, 9, .8) - walec(10.4, 1.8, 20, n=64) - walec(D / 2 + .15, 4, 40, n=12).rotate((-90, 0, 0)).translate((0, 0, 4.8)) - klocek(-4, 4, 6, 14, 2, 20)
    m = fazowany(gladko(P(0, 0, 17, 64).union(P(0, -18, 6)).union(box(-6, 8, 6, 24)), 1.4).difference(P(0, -19.4, 2.7)), 0, 9, .8)
    m -= walec(10.4, 1.6, 30, n=64) + skret(f.buffer(.36), 6, 360 * 6 / 3.0, co=.25).translate((0, 0, 4.4)) + walec(D / 2 + .15, 6, 40, n=8).rotate((-90, 0, 0)).translate((0, 0, 4.6))
    w = walec(16.4, 0, 1.8, n=64) + skret(f, 3.8, 360 * 3.8 / 3.0, co=.25).translate((0, 0, 1.7)) - klocek(-8, 8, -.9, .9, -1, 1.0)
    return [("oprawka|body", m), ("wieczko|cap", w)], m + w.rotate((180, 0, 0)).translate((44, 0, 5.5))


@dom(1060, "Oprawka na jeden przełącznik typu MX (14 x 14 mm) z uchem. Klikasz bez końca, nakładkę weź z pomysłu 712.", "A housing for one MX-type switch (14 x 14 mm) with an eye. Click away, and use a keycap from idea 712.", kam=(-60, 34), tyl=False, zmiany=ZM)
def klawisz_br():
    m = fazowany(R(20, 20, 4).union(P(0, 14, 5)).union(box(-5, 6, 5, 14)), 0, 13, 1) - klocek(-7, 7, -7, 7, 11.5, 30) - klocek(-7.7, 7.7, -7.7, 7.7, 1.6, 11.51) - walec(2.4, -1, 30, 0, 14.6, n=32)
    m = fazowany(gladko(R(20, 20, 4).union(P(0, 15, 5)), 1).difference(P(0, 15.6, 2.4)), 0, 13, 1) - klocek(-7, 7, -7, 7, 11.4, 30)
    # komora poszerza sie pod rantem 1,5 mm; skos 45 stopni zamiast sufitu
    m -= klocek(-7.8, 7.8, -7.8, 7.8, 1.6, 10.6) + Manifold.batch_hull([klocek(-7.8, 7.8, -7.8, 7.8, 10.5, 10.6), klocek(-7, 7, -7, 7, 11.4, 11.5)])
    return wiele("oprawka|housing", m, 2), m + m.translate((34, 0, 0))


@dom(1061, "Osiem kawałków pizzy 5 cm z salami, razem tworzą całą. Każdy z paczki dostaje jeden.", "Eight 5 cm slices with salami that make a whole pizza. One for everyone in the group.", kam=(-68, 42), tyl=False)
def pizza():
    q = np.random.default_rng(4)
    out, w = [], Manifold()
    al = np.pi / 8
    for i in range(8):
        g = Polygon([(0, 0)] + [(48 * np.cos(a), 48 * np.sin(a)) for a in np.linspace(-al, al, 12)]).buffer(-.6)
        m = prism(gladko(g, 1).difference(P(38.6, 0, 1.0)), 0, 3)
        br = P(0, 0, 47.4, 128).difference(P(0, 0, 41.4, 128)).intersection(g)
        m += prism(gladko(br, .8), 2.9, 5.2)
        L = []
        for _ in range(200):
            r, a = q.uniform(13, 37), q.uniform(-al, al)
            p = Point(r * np.cos(a), r * np.sin(a))
            if g.buffer(-4.4).contains(p) and all(p.distance(o) > 9.4 for o in L):
                L.append(p)
        m += suma(walec(4.0, 2.9, 4.4, p.x, p.y, n=24) - suma(walec(.7, 3.8, 9, p.x + dx, p.y + dy, n=8) for dx, dy in ((-1.6, .6), (1.2, 1.3), (.6, -1.7))) for p in L)
        m = m - walec(2.0, -1, 9, 44.4, 0, n=20)
        out.append((f"kawalek_{i + 1}|slice_{i + 1}", m))
        w += m.translate((2.4, 0, 0)).rotate((0, 0, 45 * i)) if i else m.translate((16, 0, 0))
    return out, w


@dom(1062, "Rakieta 6 cm, a w środku gwizdek. Dmuchasz od strony dyszy.", "A 6 cm rocket with a whistle inside. Blow into the nozzle.", kam=(-62, 34), tyl=False, zmiany={**TYL, "layer_height": "0.16", "wall_loops": "3"})
def rakieta():
    w = 14.0
    g = gladko(unary_union([box(0, 0, 44, 18), Polygon([(43, 0), (52, 2), (64, 9), (52, 16), (43, 18)]), Polygon([(2, 17), (16, 17), (4, 27), (-3, 27)]), Polygon([(2, 1), (16, 1), (4, -9), (-3, -9)]), box(-6, 8, 2, 16)]), .8)
    m = fazowany(g, 0, w, 1.2)
    m -= klocek(-9, 17.1, 11.2, 13.0, 2.2, w - 2.2) + prism(Polygon([(17, 3), (40, 3), (40, 14), (24, 14), (17, 12.9)]), 2.2, w - 2.2) + prism(Polygon([(17, 12.8), (22.0, 12.8), (29, 18.1), (17, 18.1)]), 2.2, w - 2.2)
    m -= prism(P(55, 9, 2.4), -1, 30)
    return wiele("rakieta|rocket", m, 2), rowno([m.transform(XZ)] * 2, 1, 1, 34)


@dom(1063, "Pad 6 cm: krzyżak buja się na sprężynującej nóżce, a cztery guziki wciskają się na języczkach.", "A 6 cm pad: the D-pad rocks on a springy stem and four buttons press on tongues.", kam=(-68, 42), tyl=False, zmiany=ZM)
def pad():
    g = gladko(unary_union([box(-22, -4, 22, 15), P(-21, 4, 12), P(21, 4, 12), affinity.rotate(affinity.scale(P(-25, -8, 1), 8, 13), -18), affinity.rotate(affinity.scale(P(25, -8, 1), 8, 13), 18)]), 2)
    g = ucho(g, 0, 19, 5, 2.4)
    m = fazowany(g, 0, 6, 1)
    m -= walec(8, 1.2, 20, -20, 5, n=48)
    kr = unary_union([box(-6, -2.1, 6, 2.1), box(-2.1, -6, 2.1, 6)])
    m += walec(1.5, 1.1, 5, -20, 5, n=20) + Manifold.batch_hull([prism(affinity.translate(P(0, 0, 1.5), -20, 5), 3.4, 3.5), prism(affinity.translate(P(0, 0, 3), -20, 5), 4.9, 5)]) + prism(affinity.translate(kr, -20, 5), 4.9, 7.4)
    for i in range(4):
        a = np.pi / 2 * i
        x, y = 20 + 5.4 * np.cos(a), 5 + 5.4 * np.sin(a)
        m -= prism(P(x, y, 2.9).difference(P(x, y, 2.3)).difference(przes(box(0, -1, 9, 1), x, y, 90 * i)), -1, 9)
        m += walec(2.1, 5.9, 7.2, x, y, n=20)
    m -= prism(unary_union([affinity.translate(R(6, 2, .9), s * 5, 7) for s in (-1, 1)]), 5.2, 9) + walec(4.2, 5.0, 9, -8.6, -2.6, n=32) + walec(4.2, 5.0, 9, 8.6, -2.6, n=32)
    m += walec(2.9, 4.9, 7.4, -8.6, -2.6, n=32) + walec(2.9, 4.9, 7.4, 8.6, -2.6, n=32)
    return [("pad|gamepad", glowna(m))]


@dom(1064, "Kaseta 7 cm. Dwie rolki z ząbkami drukują się na miejscu i kręcą się.", "A 7 cm cassette. Two toothed reels print in place and turn.", kam=(-72, 44), tyl=False, zmiany=ZM)
def kaseta(en=False):
    t = 6.0
    m = fazowany(gladko(R(70, 44, 4).union(P(-32, 22, 6)), 1).difference(P(-32.6, 22.6, 2.6)), 0, t, .8)
    m -= prism(affinity.translate(R(58, 25, 3), 0, 5).difference(affinity.translate(R(56.6, 23.6, 2.4), 0, 5)), t - .7, 9) + prism(affinity.translate(R(20, 8, 1.4), 0, 2), t - 1.4, 9) + prism(N("MIX 1" if not en else "MIX 1", 6, 30, 0, 12), t - .7, 9)
    m += prism(gladko(Polygon([(-24, -22), (24, -22), (20, -11), (-20, -11)]), .6), t - .1, t + 1.2)
    out = Manifold()
    for s in (-1, 1):
        k, d = obrotowe(6.2, t, 1.1, .4)
        m -= d.translate((s * 17, 2, 0))
        k -= prism(P(0, 0, 3.4).difference(unary_union([przes(box(2.4, -.7, 5, .7), 0, 0, 60 * i) for i in range(6)])), -1, 20)
        out += k.translate((s * 17, 2, 0))
    m -= suma(walec(1.5, -1, 20, x, -17, n=20) for x in (-13, 13)) + suma(walec(1.2, t - .8, 20, x, y, n=16) for x in (-31, 31) for y in (-18, 16) if not (x < 0 and y > 0))
    return [("kaseta|cassette", m + out, 3)]


@dom(1065, "Aparat 5 cm z obiektywem, który się kręci, i spustem, który się wciska.", "A 5 cm camera with a lens that turns and a shutter button that presses.", kam=(-68, 38), tyl=False, zmiany=ZM)
def aparat():
    t = 9.0
    g = gladko(unary_union([R(50, 32, 5), box(-10, 14, 10, 21), P(-26, 14, 5.4)]), 1).difference(P(-26.6, 14.6, 2.5))
    m = fazowany(g, 0, t, 1)
    k, d = obrotowe(10.5, t, 1.2, .4)
    m -= d
    k += obrot([(0, t - .1), (9.6, t - .1), (9.6, t + 5), (8.8, t + 6), (7, t + 6), (4.6, t + 3), (0, t + 3)], 64) + kula(0, 0, t + 1.6, 4.4, 4.4, 2.4, n=32) - suma(walec(.7, t + .6, t + 9, 9.8 * np.cos(a), 9.8 * np.sin(a), n=10) for a in np.linspace(0, 2 * np.pi, 25)[:-1])
    m -= prism(affinity.translate(R(8, 4.4, 1), 0, 16.6), t - .8, 20) + prism(affinity.translate(R(7, 4, 1), -17, 11), t - .8, 20)
    # spust na jezyczku
    m -= prism(box(13.2, 8, 13.8, 20).union(box(19.4, 8, 20, 20)), -1, 20)
    m += klocek(14.6, 18.6, 15.8, 18, 1, t - 1)
    return [("aparat|photo_camera", m + k, 2)]


# ---------- bizuteria ----------
@dom(1066, "Wisiorek 4 cm z siedmiu fal, jedna wyżej od drugiej, z uchem na łańcuszek.", "A 4 cm pendant of seven waves, each higher than the last, with an eye for a chain.", kam=(-70, 40), tyl=False, zmiany={**TYL, "layer_height": "0.12"})
def naszyjnik():
    k = P(0, 0, 20, 128)
    m = prism(ucho(k, 0, 22.6, 4, 2), 0, 1.6)
    x = np.linspace(-21, 21, 80)
    for i in range(7):
        y0 = -14 + 5.0 * i
        w = Polygon(list(zip(x, y0 + 2.4 * np.sin(x / 3.6 + i * .9))) + [(21, 30), (-21, 30)]).intersection(k)
        m += prism(w, 1.5, 2.2 + .62 * i)
    return [("wisiorek|pendant", m)]


@dom(1067, "Trzy pary: trójkąty, sześciokąty i półksiężyce, każda sztuka waży około grama. Dziurka 1,6 mm na bigiel.", "Three pairs: triangles, hexagons and half moons, about a gram each. A 1.6 mm hole for the hook.", kam=(-72, 42), tyl=False, zmiany={**TYL, "layer_height": "0.12"})
def kolczyki():
    r_ = lambda g, d: g.difference(g.buffer(-d, join_style=2))
    tr = lambda r: Polygon([(r * np.cos(q), r * np.sin(q)) for q in np.radians((90, 210, 330))])
    K = [("trojkat|triangle", r_(tr(17), 1.5).union(affinity.translate(affinity.rotate(r_(tr(9), 1.3), 180, origin=(0, 0)), 0, 0)), 17), ("szesciokat|hexagon", unary_union([r_(affinity.rotate(szesciokat(r), 30, origin=(0, 0)), 1.3) for r in (13, 9, 5)] + [box(-.7, -13, .7, 14)]), 14), ("polksiezyc|half_moon", P(0, 0, 14, 64).intersection(box(-20, -20, 20, 2)).difference(unary_union([Polygon([(9.6 * np.cos(q - .13), 9.6 * np.sin(q - .13)), (12 * np.cos(q), 12 * np.sin(q)), (9.6 * np.cos(q + .13), 9.6 * np.sin(q + .13)), (4 * np.cos(q), 4 * np.sin(q))]) for q in np.radians(range(200, 341, 28))])).union(LineString([(-11, 1), (0, 14), (11, 1)]).buffer(.7)), 14)]
    out = []
    for n, g, y in K:
        g = g.union(P(0, y + .8, 2.3)).difference(P(0, y + .9, .85))
        out += [(f"{n.split('|')[0]}_{i}|{n.split('|')[1]}_{i}", glowna(prism(g, 0, 1.6))) for i in (1, 2)]
    return out, rowno([m for _, m in out], 38, 6)


@dom(1068, "Bransoletka z dwudziestu jeden ogniw, około 21 cm rozwinięta (`N_`). Drukuje się w całości, zapięcie na wcisk.", "A bracelet of twenty-one links, about 21 cm long when open (`N_`). It prints in one piece with a push clasp.", kam=(-66, 42), tyl=False, zmiany=ZM)
def bransoletka():
    N_, p = 21, 10.6
    t = 6.0
    X = np.array([-p * (N_ - 1) / 2 + p * i for i in range(N_)])
    g = unary_union([affinity.scale(P(x, 0, 1, 6), 6.0, 7.4) for x in X] + [box(X[0], -2.6, X[-1], 2.6)] + [box(X[0] - 9, -2.4, X[0], 2.4), box(X[-1], -4.4, X[-1] + 11, 4.4)])
    j = [(x + 4.3, .56) for x in X[:-1]]
    m, k = F.ruchomy(g, j, t, [])
    m -= prism(P(X[-1] + 7.4, 0, 2.35).union(box(X[-1] + 7.4, -.5, X[-1] + 20, .5)), -1, 20)
    m -= klocek(X[0] - 20, X[0] - 4.6, -9, 9, 2.4, 20)
    m += walec(2.1, 2.3, 7.4, X[0] - 7, 0, n=24) + walec(2.1, 7.0, 7.6, X[0] - 7, 0, r2=2.6, n=24) + walec(2.6, 7.6, 8.6, X[0] - 7, 0, r2=1.8, n=24)
    return [("bransoletka|bracelet", m, k)]


@dom(1069, "Liść 8 cm z otworami i patyczek 14 cm. Przekładasz go przez kucyk i liść.", "An 8 cm leaf with slots and a 14 cm stick that goes through the hair and the leaf.", kam=(-62, 32), tyl=False, zmiany=MOC)
def spinka():
    t = np.linspace(0, 1, 50)
    w = 20 * np.sin(np.pi * t ** .85) ** .9
    ob = Polygon(np.r_[np.c_[-40 + 80 * t, w], np.c_[-40 + 80 * t, -w][::-1]]).buffer(0)
    zy = unary_union([LineString([(-40, 0), (40, 0)]).buffer(1.3)] + [LineString([(-30 + 12 * i, 0), (-18 + 12 * i, s * 20)]).buffer(.95) for i in range(5) for s in (-1, 1)])
    g = ob.difference(ob.buffer(-2.6)).union(zy.intersection(ob))
    # luk: wyginamy przez przesuniecie w z w plasterkach
    n = 40
    L = []
    for i in range(n):
        x0, x1 = -40 + 80 * i / n, -40 + 80 * (i + 1) / n + .02
        z = lambda x: 9 * (1 - (x / 40) ** 2)
        c = g.intersection(box(x0, -30, x1, 30))
        if c.is_empty:
            continue
        L.append(prism(c, 0, 2.6).transform(np.array([[1, 0, 0, 0], [0, 1, 0, 0], [(z(x1) - z(x0)) / (x1 - x0), 0, 1, z(x0) - (z(x1) - z(x0)) / (x1 - x0) * x0]], float)))
    m = Manifold.batch_boolean(L, OpType.Add)
    # druk na boku wymagalby podpor, wiec drukuje sie lukiem do gory z cienka scianka pod spodem? nie: plaska wersja i osobne nozki
    f = prism(gladko(g, .3), 0, 2.6)
    nz = profil(gladko(unary_union([box(-12, 0, 12, 2.6), Polygon([(-12, 0), (-7, 0), (-7, 14), (-12, 14)]), Polygon([(12, 0), (7, 0), (7, 14), (12, 14)])]), .6), 5, .5)
    m = f + suma(prism(P(s * 26, 0, 6.4).difference(P(s * 26, 0, 3.6)), 0, 3.6) for s in (-1, 1)) - suma(walec(3.6, -1, 9, s * 26, 0, n=32) for s in (-1, 1))
    pa = drazek(140, 2.7)
    pa = Manifold.batch_hull([bok(P(0, 2.4, 2.6, 2), 0, 118), kula(138, 0, 1.3, 1.2, n=8)]).trim_by_plane((0, 0, 1), 0) + kula(0, 0, 3.4, 5.4, 5.4, 5.4, n=24).trim_by_plane((0, 0, 1), 0)
    return [("lisc|leaf", m), ("patyczek|stick", pa)], m + pa.rotate((0, 0, 0)).translate((-66, 0, 3.8))


@dom(1070, "15 cm, grubość 1 mm. Cytat wpiszesz w pliku (`T`), litery są wycięte na wylot.", "15 cm long and 1 mm thick. Set the quote in the source (`T`); the letters are cut right through.", kam=(-80, 50), tyl=False)
def cytat(en=False):
    T = ("ONE MORE", "CHAPTER", "AND SLEEP") if en else ("JESZCZE", "JEDEN ROZDZIAŁ", "I IDĘ SPAĆ")
    g = gladko(box(0, -17, 152, 17), 5).difference(P(8, 0, 2.6))
    t = unary_union([N(a, 8, 118, 84, 9.6 - 9.6 * i) for i, a in enumerate(T)])
    mo = unary_union([box(20, 9.6 - 9.6 * i + d - .3, 148, 9.6 - 9.6 * i + d + .3) for i in range(3) for d in (-1.2, 1.4)])
    return [("zakladka|bookmark", glowna(prism(g.difference(t.difference(mo)), 0, 1.0)))]


@dom(1071, "Pudełko 6 cm: sześć płatków zamyka się nad pierścionkiem. Kręcisz górnym pierścieniem i kwiat się otwiera." + NIE[0], "A 6 cm box whose six petals close over the ring. Lift the petals and the flower opens." + NIE[1], kam=(-60, 32), tyl=False, zmiany=ZM)
def pudelko_pier():
    r = 24.0
    b = obrot([(0, 0), (27, 0), (30, 4), (28, 16), (18, 16), (18, 14), (0, 14)], 96)
    b += Manifold.batch_hull([klocek(-9, 9, -4, 4, 13.9, 14), klocek(-8, 8, -3, 3, 20, 21)]) - klocek(-20, 20, -1.2, 1.2, 15.4, 40)
    # zawiasy: szesc widelek na rancie
    fi = [60 * i for i in range(6)]
    for f in fi:
        b -= klocek(20, 40, -3.7, 3.7, 9.6, 30).rotate((0, 0, f))
        b += (przod(P(24, 13.6, 3.4, 24).union(box(20.6, 6, 27.4, 13.6)), 3.7, 7.4) + przod(P(24, 13.6, 3.4, 24).union(box(20.6, 6, 27.4, 13.6)), -7.4, -3.7) - przod(P(24, 13.6, 1.4, 16), -20, 20)).rotate((0, 0, f))
    # platek: w lokalnym ukladzie os zawiasu w (0, 0), platek idzie w gore i do srodka
    pr = [(0, 0), (2.4, 10), (0, 24), (-9, 36), (-22, 42)]
    lu = krzywa2(pr, 40).buffer(1.2)
    sz = lambda z: np.interp(z, [0, 8, 20, 32, 43], [3.4, 11, 13.4, 9.4, 1.2])
    pl = Manifold()
    for z0, z1 in zip(np.linspace(0, 43, 23)[:-1], np.linspace(0, 43, 23)[1:]):
        pl += przod(lu.intersection(box(-40, z0, 20, z1 + .02)), -sz((z0 + z1) / 2), sz((z0 + z1) / 2))
    pl += przod(P(0, 0, 3.2, 24), -3.4, 3.4)
    pl -= przod(P(0, 0, 1.45, 16), -20, 20)
    # platek drukuje sie na plecach: rozprostowany, dlatego robimy go plaskim lisciem
    li = gladko(Polygon([(-3.4, 0), (-9.4, 8), (-11.6, 20), (-8, 32), (0, 41), (8, 32), (11.6, 20), (9.4, 8), (3.4, 0)]), 1.4)
    pp = Manifold.batch_hull([prism(li, 0, 1), prism(li.buffer(-3), 2.2, 2.3)]) + bok(P(0, 2.6, 2.6, 24).union(box(-0, 0, 6, 2.4)), -3.4, 3.4) - bok(P(0, 2.6, 1.45, 16), -20, 20) + prism(LineString([(0, 6), (0, 36)]).buffer(.6), 2.0, 2.9)
    ko = drazek(14.6, 1.33)
    w = b
    for i, f in enumerate(fi):
        w += (pp.translate((0, 0, -2.6)).rotate((62, 0, 0)).rotate((0, 0, -90))).translate((24, 0, 13.6)).rotate((0, 0, f)) + ko.rotate((0, 0, 90)).translate((24, 0, 12.3)).rotate((0, 0, f))
    return [("spod|base", b)] + wiele("platek|petal", pp, 6) + wiele("kolek|pin", ko, 6), w


@dom(1072, "Dziesięć żetonów 4 cm: śniadanie, spacer, zmywanie, kino, kawa, przytulas i inne.", "Ten 4 cm tokens: breakfast, a walk, the dishes, cinema, coffee, a hug and more.", kam=(-75, 44), tyl=False)
def kupony(en=False):
    T = ("BREAKFAST", "WALK", "DISHES", "CINEMA", "COFFEE", "HUG", "PIZZA", "NO CHORES", "GAME NIGHT", "JOKER") if en else ("ŚNIADANIE", "SPACER", "ZMYWANIE", "KINO", "KAWA", "PRZYTULAS", "PIZZA", "WOLNE", "PLANSZÓWKI", "JOKER")
    out = []
    for i, t in enumerate(T):
        g = fala(20, .7, 20, 200)
        m = fazowany(g, 0, 3, .4) + prism(P(0, 0, 18.4).difference(P(0, 0, 17.4)), 2.9, 3.6) - prism(N(t, 7, 31), 2.2, 9) - prism(affinity.translate(sr(symbol("♥", 6)), 0, 10.4).union(affinity.translate(sr(symbol("♥", 6)), 0, -10.4)), 2.2, 9)
        out.append((f"zeton_{i + 1:02d}|token_{i + 1:02d}", m))
    return out, rowno([m for _, m in out], 46, 5)


@dom(1073, "Statuetka 11 cm: ludzik z gwiazdą na cokole. Powód wpiszesz w pliku (`T`), domyślnie ODKURZANIE.", "An 11 cm statuette: a figure with a star on a plinth. Set the reason in the source (`T`); VACUUMING by default.", kam=(-68, 16), zmiany=LEKKI)
def statuetka(en=False):
    T = "VACUUMING" if en else "ODKURZANIE"
    p = fazowany(R(50, 40, 2), 0, 5, 1) + klocek(-21, 21, -16, 16, 4.9, 26) + Manifold.batch_hull([klocek(-21, 21, -16, 16, 21, 22), klocek(-24, 24, -19, 19, 25, 28)]) - przod(N(T, 8, 38, 0, 14), -30, -15.2)
    c = Manifold.batch_hull([kula(-4, 0, 30, 4.6, 5, 3), kula(-4.6, 0, 52, 5, 5, 4)]) + Manifold.batch_hull([kula(4, 0, 30, 4.6, 5, 3), kula(4.6, 0, 52, 5, 5, 4)]) + Manifold.batch_hull([kula(0, 0, 52, 9.4, 5.6, 5), kula(0, 0, 70, 12, 6.4, 5)]) + kap((0, 0, 72), (0, 0, 78), 4.6, 4) + kula(0, 0, 84, 7.4, 7.6, 8.6)
    c += suma(kap((s * 11, 0, 71), (s * 17, -1, 82), 4, 3.4, 20) + kap((s * 17, -1, 82), (s * 6.4, -1, 97), 3.4, 3, 20) for s in (-1, 1))
    g = przod(affinity.rotate(symbol_st(17, 5, .5), 90, origin=(0, 0)), -3.4, 1.6).translate((0, 0, 106))
    m = p + c + g + Manifold.batch_hull([klocek(-6, 6, -3.4, 1.6, 95, 96), klocek(-9, 9, -3.4, 1.6, 100, 101)])
    return [("statuetka|statuette", glowna(m))]


@dom(1074, "Miarka około 10 g kawy, a na jej rączce klips do 8 cm paczki.", "A scoop for about 10 g of coffee with an 8 cm bag clip as its handle.", kam=(-55, 32), tyl=False, zmiany=ZM)
def kawa():
    m = obrot([(0, 0), (15, 0), (17, 2), (20, 27), (18.4, 27), (15.4, 3), (0, 1.8)], 96)
    g = gladko(affinity.translate(R(100, 15, 7), 66, 0), .5).difference(box(40, -.4, 130, .4)).difference(P(40, 0, 2.6)).difference(Polygon([(108, 0), (122, 6), (122, -6)]))
    m += fazowany(g.union(box(17, -6, 26, 6)), 0, 9, 1) - walec(16.6, -1, 90, n=96)
    return [("miarka|scoop", m)]


@dom(1075, "Sylwetka 14 cm na stojaku. Obrys swojego zwierzaka wpiszesz w pliku (`PK`), wystarczy odrysować zdjęcie z boku.", "A 14 cm silhouette on a stand. Put your own pet's outline in the source (`PK`); just trace a side-on photo.", kam=(-72, 18), tyl=False)
def portret():
    PK = [(-34, 0), (-36, 30), (-30, 56), (-14, 78), (-6, 92), (-8, 104), (-2, 122), (6, 110), (16, 112), (28, 126), (30, 108), (42, 98), (56, 94), (60, 88), (54, 82), (40, 80), (30, 70), (26, 48), (30, 24), (40, 6), (38, 0)]
    k = Polygon(list(krzywa2(PK, 220).coords)).buffer(0)
    k = gladko(max(getattr(k, "geoms", [k]), key=lambda g: g.area), 1)
    ram = affinity.scale(P(6, 62, 1, 128), 62, 74).difference(affinity.scale(P(6, 62, 1, 128), 58, 70))
    k = k.union(ram).difference(P(34, 98, 2.2))
    m = prism(glo(k.union(box(-26, -14, 36, 1).intersection(affinity.scale(P(6, 62, 1, 128), 62, 80)))), 0, 3)
    m = m + klocek(-20, 32, -17, -9, 0, 3)
    b = fazowany(R(90, 40, 12), 0, 8, 1.2) - klocek(-26.1, 26.1, -1.55, 1.55, 2, 20)
    return [("portret|portrait", m), ("podstawka|stand", b)], b + m.transform(XZ).translate((-6, 1.5, 2 + 17))


def glo(g):
    return max(getattr(g, "geoms", [g]), key=lambda q: q.area)


# ---------- nauka ----------
@dom(1076, "Osiem planet w jednej skali: Jowisz ma 6 cm, Ziemia 5,5 mm. Słońce miałoby 58 cm, więc jest tylko jego brzeg.", "Eight planets to one scale: Jupiter is 6 cm and Earth 5.5 mm. The Sun would be 58 cm, so only its edge is here.", kam=(-68, 34), tyl=False, zmiany=LEKKI)
def uklad():
    D = [("M", 2.1), ("W", 5.2), ("Z", 5.5), ("M", 2.9), ("J", 60.0), ("S", 50.4), ("U", 21.9), ("N", 21.2)]
    b = fazowany(R(234, 78, 8), 0, 5, 1)
    x = -117 + 12
    sl = obrot([(284, 4.9), (290, 4.9), (290, 6.4), (284, 7)], 720).translate((-117 + 7 - 290, 0, 0)) ^ prism(R(230, 74, 7), 0, 20)
    b += sl
    m = b
    for i, (z, d) in enumerate(D):
        r = d / 2
        x += r
        p = Manifold.sphere(r, 96 if r > 9 else 32).translate((x, 4, 5)).trim_by_plane((0, 0, 1), 4.9)
        if i == 4:
            p = p - suma(klocek(-200, 200, y - .5, y + .5, 5, 90).translate((0, 4, 0)) for y in (-18, -9, -3, 7, 14, 21)) + (Manifold.sphere(r - .8, 96).translate((x, 4, 5)).trim_by_plane((0, 0, 1), 4.9))
        if i == 5:
            p = p + suma(prism(P(x, 4, a, 128).difference(P(x, 4, c, 128)).intersection(box(-200, -31, 200, 37)), 4.9, 6.4) for a, c in ((31, 28),))
        m += p
        x += r + (5.4 if i < 3 else 5.0 if i != 5 else 7.0)
    return [("uklad|solar_system", m)], m


@dom(1077, "Przekrój 9 cm z czterech misek jedna w drugiej: skorupa, płaszcz, jądro zewnętrzne i wewnętrzne.", "A 9 cm section made of four nested bowls: crust, mantle, outer core and inner core.", kam=(-60, 36), tyl=False, zmiany=LEKKI)
def ziemia():
    R_ = [46.0, 43.0, 25.0, 10.0]
    pol = lambda r, n=96: Manifold.sphere(r, n).trim_by_plane((0, 0, 1), 0)
    q = np.random.default_rng(8)
    out = []
    L = [("skorupa|crust", 46.0, 43.2), ("plaszcz|mantle", 43.0, 25.2), ("jadro_zewnetrzne|outer_core", 25.0, 10.2), ("jadro_wewnetrzne|inner_core", 10.0, 0)]
    for i, (n, a, c) in enumerate(L):
        m = pol(a)
        if c:
            m -= pol(c)
        if i == 0:                                                         # kontynenty: wypukle laty
            la = []
            for k in range(26):
                v = np.array([q.normal(), q.normal(), abs(q.normal())])
                v /= np.linalg.norm(v)
                e, f = np.degrees(np.arcsin(v[2])), np.degrees(np.arctan2(v[1], v[0]))
                la.append(walec(q.uniform(5, 12), 30, 47, n=7).rotate((0, 90 - e, 0)).rotate((0, 0, f)))
            m += (pol(47.0) - pol(45.5)) ^ Manifold.batch_boolean(la, OpType.Add)
        # drukuje sie plaska strona na stole, sklepienie do 45 stopni niesie sie samo, wyzej jest stozek
        if c:
            m = m - Manifold.batch_hull([walec(.72 * c, 0, .7 * c, n=96), walec(.3, c * 1.38, c * 1.4, n=12)]).trim_by_plane((0, 0, -1), -min(c * 1.36, a - 1.6))
        if i:
            s = c if c else 0
            m += Manifold()
        out.append((n, glowna(m)))
    # stozki na szczytach pasuja do wnek: dopelnienie
    G = []
    for i, (n, m) in enumerate(out):
        if i:
            c = L[i - 1][2]
            st_ = Manifold.batch_hull([walec(.72 * c - .3, 0, .7 * c, n=96), walec(.3, c * 1.36, c * 1.38, n=12)]).trim_by_plane((0, 0, -1), -min(c * 1.34, L[i - 1][1] - 2.0)).trim_by_plane((0, 0, 1), .66 * c)
            m = m + st_
            if L[i][2]:
                m -= Manifold.batch_hull([walec(.72 * L[i][2], 0, .7 * L[i][2], n=96), walec(.3, L[i][2] * 1.38, L[i][2] * 1.4, n=12)]).trim_by_plane((0, 0, -1), -min(L[i][2] * 1.36, L[i][1] - 1.6)) + pol(L[i][2])
        G.append((n, m))
    w = G[0][1].rotate((180, 0, 0)).translate((0, 0, 47))
    for i, (n, m) in enumerate(G[1:]):
        w += m.rotate((180, 0, 0)).translate((0, 0, 47 + 9 * (i + 1)))
    return G, w


@dom(1078, "Cztery węgle, trzy tleny, dwa azoty, dziesięć wodorów i dwadzieścia wiązań. Woda, metan i etanol składają się na klik.", "Four carbons, three oxygens, two nitrogens, ten hydrogens and twenty bonds. Water, methane and ethanol click together.", kam=(-60, 28), tyl=False, zmiany=ZM)
def czasteczki():
    te = 109.47
    def at(r, kier, zn):
        m = Manifold.sphere(r, 64).translate((0, 0, r * .9)).trim_by_plane((0, 0, 1), 0)
        for e, a in kier:
            m -= walec(2.12, r - 5.6, r + 3, n=8).rotate((0, 90 - e, 0)).rotate((0, 0, a)).translate((0, 0, r * .9))
        return m - prism(affinity.scale(N(zn, r * .7, r), -1, 1, origin=(0, 0)), -1, .6)
    d = 90 - te
    C4 = [(90, 0)] + [(d, k) for k in (0, 120, 240)]
    c = at(11, C4, "C")
    n = at(10, C4[:1] + C4[1:3], "N")
    o = at(10, [(90, 0), (90 - 104.5, 0)], "O")
    h = at(7, [(90, 0)], "H")
    w = walec(2.05, 0, 17, n=8)
    wd = o + suma(walec(2.05, 0, 17, n=8).translate((0, 0, 10 - 5)).rotate((0, k, 0)).translate((0, 0, 9)) + Manifold.sphere(7, 48).translate((0, 0, 24)).rotate((0, k, 0)).translate((0, 0, 9)) for k in (0, 104.5))
    mt = Manifold.sphere(11, 64) + suma((walec(2.05, 6, 20, n=8) + Manifold.sphere(7, 48).translate((0, 0, 25))).rotate((0, 90 - e, 0)).rotate((0, 0, a)) for e, a in C4)
    wid = wd.rotate((0, 0, 0)).rotate((0, 0, 0)).translate((0, 0, 12)) + mt.translate((74, 0, 18)) + c.translate((130, 0, 0)) + n.translate((130, 34, 0)) + h.translate((150, 12, 0)) + w.translate((160, 34, 0))
    return wiele("wegiel|carbon", c, 4) + wiele("tlen|oxygen", o, 3) + wiele("azot|nitrogen", n, 2) + wiele("wodor|hydrogen", h, 10) + wiele("wiazanie|bond", w, 20), wid


PIER = "H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi Po At Rn Fr Ra Ac Th Pa U Np Pu Am Cm Bk Cf Es Fm Md No Lr Rf Db Sg Bh Hs Mt Ds Rg Cn Nh Fl Mc Lv Ts Og".split()


@dom(1079, "Tablica 24 x 13 cm ze stu osiemnastoma polami, w każdym symbol pierwiastka. Metale, półmetale i gazy szlachetne mają różne wysokości.", "A 24 x 13 cm board with a hundred and eighteen fields, each with its symbol. Metals, metalloids and noble gases have different heights.", kam=(-85, 56), tyl=False)
def okresowy():
    a = 13.0
    def pole(z):
        if z == 1: return 0, 0
        if z == 2: return 17, 0
        if z <= 4: return z - 3, 1
        if z <= 10: return z + 7, 1
        if z <= 12: return z - 11, 2
        if z <= 18: return z - 1, 2
        if z <= 36: return z - 19, 3
        if z <= 54: return z - 37, 4
        if z <= 56: return z - 55, 5
        if z <= 71: return z - 57 + 2.5, 7.4
        if z <= 86: return z - 69, 5
        if z <= 88: return z - 87, 6
        if z <= 103: return z - 89 + 2.5, 8.4
        return z - 101, 6
    b = prism(R(238, 126, 5), 0, 2)
    m = [b]
    PM, SZ = {5, 14, 32, 33, 51, 52, 85}, {2, 10, 18, 36, 54, 86, 118}
    NM = {1, 6, 7, 8, 9, 15, 16, 17, 34, 35, 53}
    kaf, tx = {2.8: [], 3.4: [], 4.0: [], 4.6: []}, {2.8: [], 3.4: [], 4.0: [], 4.6: []}
    for z, s in enumerate(PIER, 1):
        k, w = pole(z)
        x, y = (k - 8.5) * a, 54 - w * a * .995
        h = 4.6 if z in SZ else 4.0 if z in NM else 3.4 if z in PM else 2.8
        kaf[h].append(affinity.translate(R(12.2, 12.2, 1), x, y))
        tx[h].append(N(s, 5.6, 9, x, y - 1.2))
        tx[h].append(N(str(z), 2.6, 6, x - 2.6 if z < 100 else x - 1.6, y + 4))
    for h in kaf:
        m.append(prism(unary_union(kaf[h]), 1.9, h) - prism(unary_union(tx[h]), h - .6, 9))
    return [("tablica|table", Manifold.batch_boolean(m, OpType.Add))]


@dom(1080, "Helisa 15 cm: szesnaście par nasuwasz na pręt, każda skręca o 36 stopni. Zasady A, T, C i G różnią się nacięciami.", "A 15 cm helix: sixteen pairs slide onto a rod, each turned by 36 degrees. Bases A, T, C and G have different notches.", kam=(-60, 14), tyl=False, zmiany=ZM)
def dna():
    h = 9.0
    kl = lambda c: unary_union([P(0, 0, 3.05 + c, 2)])
    def para(typ):
        g = gladko(unary_union([box(-22, -2.4, 22, 2.4), P(0, 0, 6.4)]), 1.2)
        m = prism(g, 0, 4) + suma(Manifold.batch_hull([walec(4.8, 0, 4, s * 24, 0, n=32)] + [walec(4.8, 0, 4, s * 24 * np.cos(f), s * 24 * np.sin(f), n=32).translate((0, 0, h - 4)) for f in (np.radians(18),)]) for s in (-1, 1)) + walec(6.4, 0, h, n=48)
        m = m - prism(P(0, 0, 3.15, 48), -1, 20)
        # klucz: kolek pod nastepne pietro obrocony o 36 stopni
        m += walec(1.4, h - .1, h + 1.4, 4.75 * np.cos(np.radians(36)), 4.75 * np.sin(np.radians(36)), n=16)
        m -= walec(1.6, -1, 1.9, 4.75, 0, n=16)
        a, c = {"AT": (1, 2), "CG": (3, 0)}[typ]
        m -= suma(klocek(-18 + 3 * i, -16.8 + 3 * i, -9, 9, 3.2, 4.1) for i in range(a)) + suma(klocek(16.8 - 3 * i, 18 - 3 * i, -9, 9, 3.2, 4.1) for i in range(c)) + klocek(-9.4, -8.6, -9, 9, 2.8, 4.1)
        return m
    A, C_ = para("AT"), para("CG")
    n = 16
    b = fazowany(P(0, 0, 30, 96), 0, 6, 1) - walec(3.14, 1.2, 20, n=48)
    pr = drazek(n * h + 10, 3.0)
    cz = fazowany(P(0, 0, 6.4, 48), 0, 6, 1) - walec(3.14, -1, 4.4, n=48)
    w = b + suma((A if (3 * i) % 5 < 2 else C_).rotate((0, 0, 36 * i)).translate((0, 0, 6.1 + h * i)) for i in range(n)) + cz.translate((0, 0, 6.2 + n * h))
    na = sum(1 for i in range(n) if (3 * i) % 5 < 2)
    return wiele("para_AT|pair_AT", A, na) + wiele("para_CG|pair_CG", C_, n - na) + [("podstawka|base", b), ("pret|rod", pr), ("czapka|cap", cz)], w


@dom(1081, "Płaskorzeźba 11 cm: dwa przedsionki, dwie komory, zastawki i strzałki, którędy płynie krew. Model do nauki, uproszczony.", "An 11 cm relief: two atria, two ventricles, valves and arrows for the blood flow. Simplified, for learning.", kam=(-78, 44), tyl=False, zmiany=LEKKI)
def serce_prz():
    ob = Polygon(list(krzywa2([(0, -52), (-22, -40), (-38, -18), (-42, 6), (-36, 26), (-22, 32), (-6, 28), (8, 30), (24, 30), (36, 20), (40, 0), (34, -24), (18, -44), (0, -52)], 160).coords)).buffer(0)
    na = unary_union([Polygon([(-34, 20), (-22, 20), (-22, 54), (-34, 54)]), Polygon([(-34, -20), (-24, -20), (-24, -56), (-34, -56)]), LineString([(-4, 20), (-4, 44), (8, 56), (24, 52), (28, 40)]).buffer(6.4), LineString([(8, 26), (2, 38), (-14, 44)]).buffer(5.4), LineString([(30, 18), (48, 22)]).buffer(4), LineString([(32, 10), (50, 10)]).buffer(4)])
    k = gladko(ob.union(na), 1)
    m = prism(k, 0, 8)
    pp = Polygon(list(krzywa2([(-30, 22), (-34, 8), (-26, 2), (-12, 4), (-8, 14), (-16, 24), (-30, 22)], 60).coords)).buffer(0)
    kp = Polygon(list(krzywa2([(-32, -4), (-28, -24), (-10, -40), (-6, -24), (-6, -4), (-18, -1), (-32, -4)], 60).coords)).buffer(0)
    pl = Polygon(list(krzywa2([(10, 22), (6, 10), (14, 4), (28, 5), (32, 14), (24, 24), (10, 22)], 60).coords)).buffer(0)
    kl = Polygon(list(krzywa2([(4, -2), (4, -24), (8, -38), (24, -24), (28, -4), (16, -1), (4, -2)], 60).coords)).buffer(0)
    zy = unary_union([box(-31, 14, -25, 60), LineString([(-29, 4), (-29, -60)]).buffer(2.8).difference(kp.buffer(1)), LineString([(1, -4), (-4, 22), (-4, 44), (8, 56), (24, 52), (28, 41)]).buffer(3.4), LineString([(-10, -8), (0, 24)]).buffer(.01), LineString([(28, 17), (52, 22.6)]).buffer(1.8), LineString([(28, 10), (54, 10)]).buffer(1.8)])
    m -= prism(unary_union([pp, kp, pl, kl]).buffer(-.2), 3, 20) + prism(zy.intersection(k.buffer(2)), 3.6, 20)
    m -= prism(unary_union([LineString([(-20, 4), (-20, -4)]).buffer(3.2), LineString([(18, 6), (17, -3)]).buffer(3.2)]), 3, 20)
    m += prism(unary_union([LineString([(-23, .4), (-20.6, -2)]).buffer(.7), LineString([(-17, .4), (-19.4, -2)]).buffer(.7), LineString([(14.4, 2.4), (17, 0)]).buffer(.7), LineString([(20.6, 2.4), (18.4, 0)]).buffer(.7)]), 2.9, 7)
    st_ = lambda x, y, a, s=1.0: przes(affinity.scale(Polygon([(-1, -5), (1, -5), (1, 0), (3, 0), (0, 5), (-3, 0), (-1, 0)]), s, s, origin=(0, 0)), x, y, a)
    m += prism(unary_union([st_(-21, 13, 170), st_(-18, -14, 175), st_(-14, -26, -10, .8), st_(19, 14, 175), st_(17, -14, 170), st_(10, -24, 10, .8)]), 2.9, 4.6)
    m -= prism(unary_union([N("PP", 4, 8, -12, 17.6), N("PK", 4, 8, -26, -8), N("LP", 4, 8, 26, 17), N("LK", 4, 8, 22, -9)]), 2.4, 3.1)
    return [("serce|heart", glowna(m))]


@dom(1082, "Komórka 12 cm i osiem elementów na kołkach: jądro, mitochondria, aparat Golgiego, siateczka, lizosomy i wakuola. Podpisy na spodzie.", "A 12 cm cell with pegged parts: nucleus, mitochondria, Golgi body, reticulum, lysosomes and vacuole, labelled underneath.", kam=(-66, 38), tyl=False, zmiany=LEKKI)
def komorka(en=False):
    L = ("NUCLEUS", "MITOCH.", "GOLGI", "ER", "LYSO.", "VACUOLE") if en else ("JĄDRO", "MITOCH.", "GOLGI", "SIATECZKA", "LIZOSOM", "WAKUOLA")
    ob = Polygon([((60 + 3 * np.sin(5 * a)) * np.cos(a), (52 + 3 * np.cos(4 * a)) * np.sin(a)) for a in np.linspace(0, 2 * np.pi, 121)[:-1]])
    m = prism(ob, 0, 3) + prism(ob.difference(ob.buffer(-3)), 2.9, 11)
    M = {"j": [(8, 4)], "m": [(-36, 22), (34, -28), (-20, -34)], "g": [(-30, -8)], "s": [(12, 34)], "l": [(-8, 30), (44, 6)], "w": [(8, -34)]}
    kw = lambda x, y: prism(affinity.translate(R(5.2, 5.2, .4), x, y), 1.2, 9)
    m -= suma(kw(*p) for v in M.values() for p in v)
    kk = klocek(-2.5, 2.5, -2.5, 2.5, 0, 6)
    def el(g, t, sz=20, h=7.0):
        return g
    sp = lambda q, t, w, y=0: q - prism(affinity.scale(N(t, 4, w, 0, y), -1, 1, origin=(0, 0)), -1, .6) - prism(R(5.16, 5.16, .4), -1, 2.0)
    j = (kula(0, 0, 0, 17, 17, 14, n=64) - kula(9, -9, 14, 12, 12, 12, n=48) + kula(3, -3, 2, 7, 7, 7, n=32)).trim_by_plane((0, 0, 1), 0)
    j = sp(glowna(j), L[0], 24, 8)
    mi = kula(0, 0, 0, 12, 7, 6.4, n=48).trim_by_plane((0, 0, 1), 0)
    mi -= prism(unary_union([krzywa2([(-9.4, 0), (-7, 4 * 1), (-4.6, -3.4), (-1.6, 4), (1.6, -4), (4.6, 3.4), (7, -3.4), (9.4, 0)], 50).buffer(.7)]), 3.0, 20)
    mi = sp(mi, L[1], 17, 4.4)
    go = suma(prism(LineString([(9 * np.cos(a) * (1 + .0 * i), 9 * np.sin(a) - 9 + 3.4 * i) for a in np.linspace(.5, np.pi - .5, 14)]).buffer(1.15), 0, 7 - .5 * i) for i in range(4)) + prism(gladko(box(-7, -4, 7, 8), 2), 0, 2.4)
    go = sp(go, L[2], 12, 5.4)
    si = suma(prism(krzywa2([(-15, -5 + 4 * i), (-7, -2 + 4 * i), (0, -5.4 + 4 * i), (8, -2 + 4 * i), (15, -5 + 4 * i)], 40).buffer(1.0), 0, 5.6) for i in range(3)) + prism(gladko(box(-13, -5, 13, 5), 3), 0, 2.4)
    si += suma(kula(x, y, 5.6, 1.1, n=8) for x in (-11, -3.6, 4, 11.4) for y in (-3.4, .6, 4.6))
    si = sp(glowna(si), L[3], 22, 5.4 - 9)
    ly = sp(kula(0, 0, 0, 6.4, 6.4, 6, n=32).trim_by_plane((0, 0, 1), 0), "L", 4, 4.4)
    wa = sp(kula(0, 0, 0, 11, 9, 7, n=48).trim_by_plane((0, 0, 1), 0) - kula(3, -3, 7.4, 5, 5, 4, n=24), L[5], 15, 5)
    E_ = {"j": j, "m": mi, "g": go, "s": si, "l": ly, "w": wa}
    NZ = {"j": "jadro|nucleus", "m": "mitochondrium|mitochondrion", "g": "golgi|golgi", "s": "siateczka|reticulum", "l": "lizosom|lysosome", "w": "wakuola|vacuole"}
    out, w = [("komorka|cell", m)], m
    for z, v in M.items():
        for i, p in enumerate(v):
            a, b = NZ[z].split("|")
            out.append((f"{a}_{i + 1}|{b}_{i + 1}", E_[z]))
            w += E_[z].rotate((0, 0, (25, -30, 60)[i])).translate((*p, 3.1))
    ko = klocek(-2.52, 2.52, -2.52, 2.52, 0, 3.4)
    return out + wiele("kolek|peg", ko, 9), w


@dom(1083, "Czaszka drapieżnego dinozaura 16 cm. Żuchwa rusza się na wydrukowanym nicie, stoi na stojaku.", "A 16 cm skull of a meat-eating dinosaur. The jaw moves on a printed rivet and it sits on a stand.", kam=(-68, 16), zmiany=ZM)
def dino():
    g = Polygon(list(krzywa2([(-70, 34), (-74, 56), (-60, 74), (-30, 78), (-6, 82), (10, 76), (40, 70), (66, 58), (78, 42), (80, 28), (70, 22), (40, 24), (6, 22), (-20, 16), (-40, 10), (-56, 14), (-70, 34)], 200).coords)).buffer(0)
    ot = [Polygon([(-34, 62), (-20, 68), (-12, 56), (-16, 40), (-26, 36), (-32, 48)]), Polygon([(-58, 60), (-46, 64), (-42, 46), (-48, 32), (-58, 40)]), Polygon([(4, 58), (24, 60), (34, 46), (20, 36), (2, 38)]), Polygon([(62, 48), (70, 44), (70, 38), (60, 42)])]
    g2 = g.difference(unary_union([gladko(q, 2.4) for q in ot]))
    ze = [Polygon([(x, 25 - .02 * (x - 40) ** 2 * .05), (x + 6.4, 25), (x + 1.6, 24 - h)]) for x, h in ((70, 7), (62, 11), (54, 13), (46, 12), (38, 13), (30, 11), (22, 10), (14, 9), (6, 7), (-2, 5))]
    cz = lambda q, t, f=1.4: fazowany(q, 0, t, f)
    m = cz(gladko(g2.union(unary_union(ze)), .4), 26, 2.4)
    zu = Polygon(list(krzywa2([(-58, 14), (-66, 6), (-60, -8), (-36, -14), (0, -12), (40, -6), (70, 6), (74, 16), (66, 18), (40, 10), (0, 6), (-30, 10), (-58, 14)], 160).coords)).buffer(0)
    zd = [Polygon([(x, y), (x + 6, y + .6), (x + 2, y + h)]) for x, y, h in ((60, 15, 9), (52, 12.6, 9), (44, 10.4, 10), (36, 8.4, 9), (28, 7, 9), (20, 6, 8), (12, 5.4, 7), (4, 5, 6))]
    zu = gladko(zu.difference(gladko(Polygon([(-44, 4), (-24, 5), (-26, -4), (-42, -4)]), 1.6)).union(unary_union(zd)), .4)
    px, py = -58.0, 24.0
    ram = gladko(Polygon([(-64, 0), (-50, 4), (-51, 27), (-65, 27)]), 2)
    pol = cz(zu, 7, 1.4) + prism(ram.union(P(px, py, 7)), 0, 5)
    # zuchwa: dwie galezie po bokach czaszki spotykaja sie z przodu; tu dwie polowki na wcisk
    jl = pol - walec(3.2, -1, 20, px, py, n=32)
    m -= walec(3.2, -9, 60, px, py, n=32)
    wsp = Manifold()
    lk = drazek(26.6 + 2 * 5.2, 3.05)
    ro = walec(3.05, 0, 37.4, n=48)
    X = [(58, 4), (-10, -6)]
    jl -= suma(walec(2.05, 1.4, 20, x, y, n=16) for x, y in X)
    jp = jl.mirror((0, 0, 1)).translate((0, 0, 0))
    jp = jl.mirror((1, 0, 0))
    ko = walec(1.95, 0, 5.6 * 2 + 26.6 - 14, n=16)
    st_ = fazowany(R(96, 46, 10), 0, 6, 1.2) - walec(4.1, 1.4, 20, n=8)
    pr = drazek(44, 4.0)
    m -= walec(4.12, -1, 14, n=8).rotate((-90, 0, 0)).translate((-28, 6, 13))
    f = -9
    def poz(q, z):
        return q.translate((-px, -py, 0)).rotate((0, 0, f)).translate((px, py, z))
    w = m + poz(jl, -5.2) + poz(jl.mirror((0, 0, 1)), 26 + 5.2) + ro.translate((px, py, -5.4)) + poz(suma(ko.translate((x, y, 0)) for x, y in X), 1.1)
    w = w.rotate((90, 0, 0)).translate((28, 13, 44)) + st_ + pr.rotate((0, -90, 0)).translate((3.6, 0, 23.6))
    return [("czaszka|skull", m), ("zuchwa_1|jaw_1", jl), ("zuchwa_2|jaw_2", jp), ("os|axle", ro)] + wiele("kolek|pin", ko, 2) + [("stojak|stand", st_), ("pret|rod", pr)], w


@dom(1084, "Szkielet dinozaura 11 cm w kawałkach i foremka 14 x 10 cm. Zalewasz gipsem, dajesz komuś pędzel i patyczek, a on kopie.", "An 11 cm dinosaur skeleton in pieces and a 14 x 10 cm mould. Pour in plaster, hand over a brush and a stick, and let them dig.", kam=(-66, 38), tyl=False, zmiany=ZM)
def skamielina():
    ko = lambda L, r=1.7: gladko(unary_union([box(0, -r, L, r)] + [P(x, s * r, r * 1.35) for x in (0, L) for s in (-1, 1)]), .5)
    cz = gladko(Polygon([(0, 0), (-3, 9), (6, 15), (20, 13), (33, 7), (34, 1), (22, 2), (12, -2)]), 1).difference(unary_union([P(7, 9, 2.6), P(16, 8.4, 2), P(28, 6, 1)])).union(unary_union([Polygon([(14 + 4 * i, 1.6), (17 + 4 * i, 1.6), (15.5 + 4 * i, -2.4)]) for i in range(5)]))
    kr = unary_union([krzywa2([(-46, 4), (-20, 0), (6, 8), (34, 6)], 60).buffer(1.6)] + [P(x, y, 2.6, 12) for x, y in krzywa2([(-46, 4), (-20, 0), (6, 8), (34, 6)], 13).coords] + [krzywa2([(x, 5), (x - 3, -5), (x + 2, -14 + abs(x - 12) * .3)], 16).buffer(1.1) for x in range(-2, 28, 5)])
    og = unary_union([P(5.4 * i, .05 * i * i, 3.2 - .22 * i, 12) for i in range(11)] + [LineString([(5.4 * i, .05 * i * i) for i in range(11)]).buffer(.8)])
    st_ = unary_union([ko(12)] + [LineString([(12, 0), (12 + 8 * np.cos(a), 8 * np.sin(a))]).buffer(1.1) for a in (-.6, 0, .6)])
    K = [("czaszka|skull", cz), ("tulow|ribs", kr), ("ogon|tail", og), ("udo_1|thigh_1", ko(24, 2.2)), ("udo_2|thigh_2", ko(24, 2.2)), ("golen_1|shin_1", ko(20)), ("golen_2|shin_2", ko(20)), ("lapa_1|foot_1", st_), ("lapa_2|foot_2", st_), ("raczka_1|arm_1", affinity.scale(st_, .6, .6)), ("raczka_2|arm_2", affinity.scale(st_, .6, .6))]
    out = [(n, fazowany(gladko(g, .2), 0, 4, .7)) for n, g in K]
    f = Manifold.batch_hull([prism(R(134, 94, 10), 0, .1), prism(R(144, 104, 12), 30, 30.1)]) - Manifold.batch_hull([prism(R(130, 90, 8), 1.6, 1.7), prism(R(140.4, 100.4, 10), 30.1, 30.2)])
    po = [(34, 14, 20), (-6, 4, 0), (-50, 6, 160), (-22, -10, -70), (-30, -14, -110), (-18, -34, -60), (-42, -32, -120), (-2, -36, 10), (-58, -36, 200), (22, -14, -60), (30, -18, -30)]
    w = f + suma(m.rotate((0, 0, a)).translate((x + 6, y + 4, 8)) for (_, m), (x, y, a) in zip(out, po)) + prism(R(131, 91, 8), 1.6, 8.2)
    return [("foremka|mould", f)] + out, w


@dom(1085, "Dwanaście kołków stoi na skręconym wałku. Kręcisz korbką i fala biegnie od końca do końca. Kulki 10 mm na czubki są opcjonalne.", "Twelve pins stand on a twisted shaft. Turn the crank and a wave runs from end to end. 10 mm balls for the tips are optional.", kam=(-62, 24), zmiany=ZM)
def fala_masz():
    n, p = 12, 12.0
    L = n * p
    e, r = 6.0, 6.4
    wl = skret(P(e, 0, r, 48), L, 360 * 1.5, co=.8)
    wl = wl ^ Manifold.batch_hull([walec(8.7, 0, .1, n=48), walec(14, 5, L + 9, n=48)])
    kon = 540 % 360
    w0 = obrot([(0, 0), (5, 0), (5, 8.3), (8.7, 12), (8.7, 12.1), (0, 12.1)], 48) + wl.translate((0, 0, 12)) + Manifold.batch_hull([walec(r - .1, 11.9 + L, 12 + L, e * np.cos(np.radians(kon)), e * np.sin(np.radians(kon)), n=48), walec(5, 15.8 + L, 15.9 + L, n=48)]) + walec(5, 15.8 + L, 24 + L, n=48) + walec(4.0, 23.9 + L, 32 + L, n=8)
    hs = 22.0
    bo = gladko(Polygon([(-24, 0), (24, 0), (16, hs + 8), (-16, hs + 8)]), 2).difference(P(0, hs, 5.3)).difference(box(-4.7, hs, 4.7, 60))
    pl = fazowany(R(L + 40, 56, 6), 0, 5, .8) - suma(klocek(x - .1, x + 6.1, -24.1, 24.1, 1.4, 9) for x in (-L / 2 - 10, L / 2 + 4))
    B = prism(bo.union(box(-24, -3.6, 24, 1)), 0, 6)
    # gorna listwa z otworami prowadzi kolki
    kw = 3.1
    go = fazowany(R(L + 34, 22, 4), 0, 5, .8) - suma(prism(affinity.translate(R(2 * kw, 2 * kw, .6), -L / 2 + p * (i + .5), 0), -1, 20) for i in range(n)) - suma(klocek(x - .1, x + 6.1, -8.1, 8.1, -1, 2.6) for x in (-L / 2 - 10, L / 2 + 4))
    B2 = gladko(Polygon([(-24, 0), (24, 0), (12, 30), (8, 54), (-8, 54), (-12, 30)]), 1.4)
    B2 = B2.difference(P(0, hs, 5.3)).union(box(-24, -3.6, 24, 1)).union(box(-8, 50, 8, 56.4))
    B2 = prism(B2, 0, 6)
    k = klocek(-kw + .2, kw - .2, -5.4, 5.4, 0, 2.4) + klocek(-kw + .2, kw - .2, -kw + .2, kw - .2, 0, 58)
    k = klocek(-kw + .2, kw - .2, -kw + .2, kw - .2, 0, 58) + Manifold.batch_hull([klocek(-kw + .2, kw - .2, -kw + .2, kw - .2, 5, 5.1), klocek(-kw + .2, kw - .2, -9, 9, 0, 2)]) + Manifold.batch_hull([kula(0, 0, 58, 1.6, n=16), walec(1.6, 57, 58, n=16)])
    ko = fazowany(gladko(box(-7, -7, 28, 7), 6), 0, 6, .8) - walec(4.06, -1, 20, n=8) + walec(4.6, 5.9, 20, 21, 0, r2=4.2, n=32)
    w = pl + suma(B2.transform(WY).translate((x, 0, 5)) for x in (-L / 2 - 10, L / 2 + 4)) + go.translate((0, 0, 5 + 53.8)) + w0.rotate((0, 90, 0)).translate((-L / 2 - 12, 0, 5 + hs)) + ko.rotate((0, 90, 0)).translate((L / 2 + 12.4, 0, 5 + hs))
    for i in range(n):
        x = -L / 2 + p * (i + .5)
        a = np.radians(540 * (i + .5) / n)
        # os x walka po obrocie patrzy w dol: kierunek mimosrodu
        zt = (-e * np.cos(a)) + r
        w += k.translate((x, 0, 5 + hs + zt + .05))
    return [("podstawa|base", pl), ("bok_1|side_1", B2), ("bok_2|side_2", B2), ("listwa|guide", go), ("walek|shaft", w0), ("korbka|crank", ko)] + wiele("kolek|pin", k, n), w


@dom(1086, "Rama 11 cm na pięć stalowych kulek 16 mm (`D`). Kulki przyklejasz do żyłki albo wieszasz w koszyczkach z zestawu.", "An 11 cm frame for five 16 mm steel balls (`D`). They hang in the small cradles that come with it.", kam=(-60, 20), zmiany=ZM)
def newton():
    D = 16.0
    A, B, H = 104.0, 56.0, 86.0
    b = fazowany(R(A + 16, B + 16, 8), 0, 8, 1.2) - suma(klocek(sx * A / 2 - 5.1, sx * A / 2 + 5.1, sy * B / 2 - 3.1, sy * B / 2 + 3.1, 2, 20) for sx in (-1, 1) for sy in (-1, 1))
    f = gladko(Polygon([(-A / 2 - 5, -6), (-A / 2 - 5, H), (A / 2 + 5, H), (A / 2 + 5, -6)]), 6).difference(gladko(Polygon([(-A / 2 + 5, -9), (-A / 2 + 5, H - 9), (A / 2 - 5, H - 9), (A / 2 - 5, -9)]), 4))
    f = f.union(unary_union([box(s * A / 2 - 5, -6, s * A / 2 + 5, 10) for s in (-1, 1)]))
    R_ = prism(f, 0, 6) - suma(klocek(-2 * (D + .3) + (D + .3) * i - .45, -2 * (D + .3) + (D + .3) * i + .45, H - 2.4, H + 5, -1, 20) + walec(1.0, -1, 20, -2 * (D + .3) + (D + .3) * i, H - 4.4, n=12) for i in range(5))
    ko = prism(P(0, 0, D / 2 * .8 + 1.8, 48).difference(P(0, 0, D / 2 * .8, 48)).union(P(0, D / 2 * .8 + 2.6, 2.4)).union(P(0, -D / 2 * .8 - 2.6, 2.4)).difference(unary_union([P(0, s * (D / 2 * .8 + 2.8), .9) for s in (-1, 1)])), 0, 2.4)
    w = b + suma(R_.transform(XZ).translate((0, s * B / 2 + 3, 8)) for s in (-1, 1))
    for i in range(5):
        x = -2 * (D + .3) + (D + .3) * i
        a = np.radians(-38 if i == 0 else 0)
        zc = 24.0
        dl = H + 8 - 4 - zc
        cx, cz = x + dl * np.sin(a), H + 4 - dl * np.cos(a)
        w += Manifold.sphere(D / 2, 48).translate((cx, 0, cz))
        for s in (-1, 1):
            w += Manifold.batch_hull([kula(cx, s * 5, cz + 5, .45, n=6), kula(x, s * B / 2, H + 4, .45, n=6)])
    return [("podstawa|base", b)] + wiele("rama|frame", R_, 2) + wiele("koszyczek|cradle", ko, 5), w


@dom(1087, "Ślimak 18 cm w półotwartej rynnie, korbka i stojak pod kątem 30 stopni. Podnosi wodę, groch albo ryż o 8 cm.", "An 18 cm screw in an open trough with a crank and a 30 degree stand. It lifts water, peas or rice by 8 cm.", kam=(-60, 24), zmiany=ZM)
def archimedes():
    r, L = 17.0, 160.0
    g = P(0, 0, 5.4).union(unary_union([Polygon([(0, 0)] + [((r) * np.cos(q + k), r * np.sin(q + k)) for q in np.linspace(-.12, .12, 6) for a in (0,)]) for k in (0, np.pi)]))
    s_ = skret(g, L, 360 * 3.0, co=.5)
    # skok 53 mm na 17 mm promienia: pochylenie okolo 26 stopni od pionu przy osi, 63 przy krawedzi -> dwa zwoje zamiast jednego
    s_ = skret(P(0, 0, 5.4).union(gladko(affinity.scale(P(0, 0, 1, 48), r, 4.4), .1)), L, 360 * 1.6, co=.5) ^ (Manifold.batch_hull([walec(5.2, 0, .1, n=48), walec(18, 14, 14.1, n=48)]) + walec(18, 14, 300, n=48))
    s_ = s_ + walec(5.0, -8, .1, n=32) + walec(4.0, L - .1, L + 16, n=8)
    s_ = s_.translate((0, 0, 8))
    ry = P(0, 0, r + 3.4, 96).difference(P(0, 0, r + .8, 96)).difference(box(-60, 9, 60, 60))
    ry = ry.union(Polygon([(-r - 3.4, 9), (-r - .8, 9), (-r - .8, 4), (-r - 3.4, 4)]))
    T = prism(ry, 0, L + 4) + prism(P(0, 0, r + 3.4, 96).difference(box(-60, 9, 60, 60)), 0, 4) - walec(5.4, -1, 9, n=32)
    T -= prism(unary_union([P(12 * np.cos(q), 12 * np.sin(q), 3.4) for q in np.radians(range(180, 361, 45))]), -1, 9)
    th = np.radians(30)
    st_ = lambda h: bok(gladko(Polygon([(-34, 0), (34, 0), (28, h + 8), (-28, h + 8)]), 2).difference(P(0, h + 24.4, 24.0, 96)), 0, 8)
    # stojak: dwie nogi pod rynna, ciecie skosem
    n1 = prism(gladko(Polygon([(-32, 0), (32, 0), (26, 34), (-26, 34)]), 2).difference(P(0, 31, r + 3.6, 96)).union(box(-32, 0, 32, 7)), 0, 9)
    n2 = prism(gladko(Polygon([(-36, 0), (36, 0), (26, 104), (-26, 104)]), 2).difference(P(0, 104, (r + 3.6), 96)).difference(gladko(Polygon([(-20, 12), (20, 12), (13, 74), (-13, 74)]), 4)), 0, 9)
    ko = fazowany(gladko(box(-8, -8, 34, 8), 7), 0, 7, .8) - walec(4.06, -1, 20, n=8) + walec(4.8, 6.9, 22, 26, 0, r2=4.4, n=32)
    ob = lambda q: q.rotate((0, 90 - 30, 0)).translate((-80, 0, 30))
    lez = lambda q: q.rotate((0, 0, -90)) 
    w = ob(lez(T)) + ob(lez(s_).translate((0, 0, -4 + .2))) + ob(ko.translate((0, 0, L + 8)))
    w += n1.transform(WY).translate((-66, 0, 6)) + n2.transform(WY).translate((36, 0, 0)).translate((0, 0, -2))
    return [("slimak|screw", s_), ("rynna|trough", T), ("korbka|crank", ko), ("noga_niska|low_leg", n1), ("noga_wysoka|high_leg", n2)], w


@dom(1088, "Koło 11 cm z dwunastoma kubełkami na stojaku. Pod kranem kręci się od razu.", "An 11 cm wheel with twelve buckets on a stand. It spins as soon as you put it under a tap.", kam=(-58, 22), zmiany=ZM)
def kolo_wodne():
    r, w_ = 54.0, 30.0
    ta = P(0, 0, r, 160).difference(P(0, 0, r - 5, 160)).union(P(0, 0, 11)).union(unary_union([affinity.rotate(box(-r + 2, -3, r - 2, 3), 60 * i, origin=(0, 0)) for i in range(3)]))
    lop = unary_union([affinity.rotate(LineString([(r - 22, 0), (r - 10, 1), (r - 2.4, 9)]).buffer(1.1), 30 * i, origin=(0, 0)) for i in range(12)]).union(P(0, 0, r - 21, 96).difference(P(0, 0, r - 23, 96)))
    A = prism(ta.union(P(0, 0, r - 3, 160).difference(P(0, 0, r - 23.4, 160))), 0, 2.4) + prism(lop, 2.3, w_) + walec(11, 0, w_, n=48) - walec(4.3, -1, 90, n=48)
    B = prism(ta.union(P(0, 0, r - 3, 160).difference(P(0, 0, r - 23.4, 160))), 0, 2.4) - walec(4.3, -1, 9, n=48)
    # druga tarcza na wcisk: szesc kolkow
    X = [((r - 14) * np.cos(q), (r - 14) * np.sin(q)) for q in np.radians(np.arange(15, 375, 60))]
    A += suma(walec(3.6, 2.3, w_, x, y, n=24) for x, y in X) - suma(walec(1.95, w_ - 7, 90, x, y, n=16) for x, y in X)
    B -= suma(walec(1.95, -1, 9, x, y, n=16) for x, y in X)
    ko = walec(3.6, 0, 1.4, n=24) + walec(1.86, 1.3, 9, n=16)
    no = gladko(Polygon([(-35, 0), (35, 0), (35, 6), (9, 69), (-9, 69), (-35, 6)]).difference(gladko(Polygon([(-24, 6), (24, 6), (4, 50), (-4, 50)]), 3)), 2).difference(P(0, 62, 4.1, 48)).difference(box(-3.6, 62, 3.6, 99))
    no = prism(no.union(box(-35, -4, 35, 1)), 0, 6)
    b = fazowany(R(84, 84, 8), 0, 6, 1) - suma(klocek(-35.1, 35.1, s * 26 - 3.06, s * 26 + 3.06, 2, 20) for s in (-1, 1))
    o = walec(3.95, 0, 64, n=48)
    w = b + suma(no.transform(XZ).translate((0, s * 26 + 3, 6)) for s in (-1, 1)) + (A + B.translate((0, 0, w_ + .05)) + o.translate((0, 0, -15.8))).rotate((90, 0, 0)).translate((0, 16.2, 68))
    return [("kolo|wheel", A), ("tarcza|side", B)] + wiele("kolek|pin", ko, 6) + wiele("noga|leg", no, 2) + [("podstawa|base", b), ("os|axle", o)], w


@dom(1089, "Trzy łopaty po 8 cm i piasta na wałek silniczka 2 mm (`D`). Łopaty wciskasz w piastę, w ruchu trzymaj palce z daleka.", "Three 8 cm blades and a hub for a 2 mm motor shaft (`D`). The blades press into the hub; keep fingers away while it spins.", kam=(-60, 30), tyl=False, zmiany=ZM)
def turbina():
    D = 2.0
    P_ = [(0, 11, 24), (18, 15, 17), (45, 11, 9), (72, 7, 5), (80, 4, 4)]
    pf = lambda w, k: affinity.rotate(gladko(Polygon([(-w * .3, 0), (-w * .22, w * .1), (0, w * .13), (w * .3, w * .08), (w * .7, 0), (w * .3, -w * .02), (0, -w * .03)]), .1), k, origin=(0, 0))
    lo = Manifold()
    for (z0, w0, k0), (z1, w1, k1) in zip(P_, P_[1:]):
        lo += Manifold.batch_hull([prism(pf(w0, k0), z0, z0 + .05), prism(pf(w1, k1), z1, z1 + .05)])
    st_ = prism(R(7.8, 5.8, .8), -9, .1)
    lo = (lo.translate((0, 0, 3)) + Manifold.batch_hull([prism(R(7.8, 5.8, .8), 0, .1), prism(pf(11, 24), 3, 3.1)]) + st_).translate((0, 0, 9))
    pi = fazowany(szesciokat(13), 0, 14, 1.2) + Manifold.batch_hull([walec(12.4, 13.9, 14, n=48), walec(5, 22, 23, n=48)])
    pi -= suma(klocek(4.4, 30, -3.98, 3.98, 4.0, 9.96).rotate((0, 0, 120 * i)) for i in range(3)) + walec(D / 2 - .04, -1, 12, n=16)
    w = pi.translate((0, 0, 0)) + suma(lo.rotate((90, 0, 0)).mirror((0, 1, 0)).rotate((0, 0, -90 + 120 * i)).translate((4.6 * np.cos(2 * np.pi / 3 * i), 4.6 * np.sin(2 * np.pi / 3 * i), 7)) for i in range(3))
    return [("piasta|hub", pi)] + wiele("lopata|blade", lo, 3), w


@dom(1090, "Podwozie 12 cm, cztery koła i dysza 8 mm na zwykły balon. Nadmuchujesz przez dyszę, zatykasz palcem i puszczasz.", "A 12 cm chassis, four wheels and an 8 mm nozzle for an ordinary balloon. Blow it up through the nozzle, cover it with a finger and let go.", kam=(-56, 24), zmiany=LEKKI)
def auto_balon():
    from .pojazdy import kola, os_z_kolami, tunel
    m = Manifold.batch_hull([klocek(-58, 50, -13, 13, 2, 3), klocek(-56, 44, -11, 11, 9, 10), klocek(50, 60, -7, 7, 3, 6)])
    m -= suma(tunel(x, 5.6) for x in (-38, 34)) + prism(siatka(box(-26, -10, 22, 10), 14, 4, 1.0, 1), -1, 30)
    m += klocek(-30, -20, -8, 8, 9.9, 12) + bok(gladko(Polygon([(-8, 9), (8, 9), (8, 34), (-8, 34)]), 2), -30, -20) - walec(6.05, -60, 0, n=48).rotate((0, 90, 0)).translate((0, 0, 24))
    m -= bok(box(-3.6, 24, 3.6, 60), -40, -10)
    r = 16.0
    d = walec(9, 0, 3, n=48) + walec(6.0, 2.9, 34, n=48) + obrot([(5.9, 28), (7.4, 30.4), (7.4, 32), (5.9, 34)], 48) - walec(4, -1, 60, n=32)
    sz = 5.0
    y = 13.6
    k1 = kola(2, r - 5, sz, y)
    w = m + suma(os_z_kolami(x, 5.6, y, r - 5, sz) for x in (-38, 34)) + d.rotate((0, 90, 0)).translate((-36, 0, 24)) + kula(26, 0, 40, 30, 24, 22, n=64)
    return [("podwozie|chassis", m), ("dysza|nozzle", d)] + k1, w.translate((0, 0, 5.4))


@dom(1091, "Trzy mosty 20 cm: belka, kratownica i łuk, każdy z tej samej ilości plastiku. Kładziesz między dwoma krzesłami i dokładasz książki, aż któryś się podda.", "Three 20 cm bridges: a beam, a truss and an arch, each using about the same plastic. Lay them between two chairs and add books until one gives up.", kam=(-60, 26), tyl=False, zmiany={**TYL, "wall_loops": "3"})
def mosty_test():
    L, t = 200.0, 16.0
    be = box(0, 0, L, 9.4)
    kr = unary_union([box(0, 0, L, 3), box(20, 31, L - 20, 34)] + [LineString([(20 * i, 1.5 if i % 2 == 0 else 32.5), (20 * i + 20, 32.5 if i % 2 == 0 else 1.5)]).buffer(1.5) for i in range(10)])
    lu = unary_union([box(0, 31, L, 34), box(0, 0, 9, 34), box(L - 9, 0, L, 34)] + [LineString([(x, 1 + 30 * (1 - ((x - L / 2) / (L / 2 - 4)) ** 2)) for x in np.linspace(4, L - 4, 60)]).buffer(2.1)] + [box(x - 1.1, 1 + 30 * (1 - ((x - L / 2) / (L / 2 - 4)) ** 2), x + 1.1, 32) for x in (24, 42, 60, 140, 158, 176)])
    out = [(n, prism(gladko(g, .4).intersection(box(0, 0, L, 40)), 0, t)) for n, g in (("belka|beam", be), ("kratownica|truss", kr), ("luk|arch", lu))]
    return out, suma(m.transform(XZ).translate((0, 60 * i, 0)) for i, (_, m) in enumerate(out))


@dom(1092, "Dziewięć klinów, dwa przyczółki i krążyna 16 cm. Układasz kliny na krążynie, wkładasz zwornik i zabierasz ją spod spodu.", "Nine wedges, two abutments and a 16 cm centring. Lay the wedges over it, drop in the keystone and pull the centring away.", kam=(-68, 20), tyl=False, zmiany=LEKKI)
def luk():
    r1, r2, n, t = 42.0, 62.0, 9, 26.0
    out = []
    for i in range(n):
        a0, a1 = np.pi * i / n, np.pi * (i + 1) / n
        ro = r2 + (5 if i == n // 2 else 0)
        ri = r1 - (3 if i == n // 2 else 0)
        g = Polygon([(ri * np.cos(a), ri * np.sin(a)) for a in np.linspace(a0, a1, 10)] + [(ro * np.cos(a), ro * np.sin(a)) for a in np.linspace(a1, a0, 10)]).buffer(-.12)
        c = g.centroid
        g = affinity.translate(affinity.rotate(affinity.translate(g, -c.x, -c.y), 90 - np.degrees((a0 + a1) / 2), origin=(0, 0)), 0, 0)
        m = fazowany(g, 0, t, .8)
        out.append((f"klin_{i + 1}|wedge_{i + 1}" if i != n // 2 else "zwornik|keystone", m, (c.x, c.y, np.degrees((a0 + a1) / 2) - 90)))
    pz = Polygon([(r1 - 1, 0), (r2 + 16, 0), (r2 + 16, 24), (r2 + 4, 30), (r2 + 4, 24.0), (r1 - 1, 24.0)])
    pz = gladko(Polygon([(r1 - 1, 0), (r2 + 14, 0), (r2 + 14, 32), (r2 + 1.0, 32), (r2 + 1.0, 20), (r1 - 1, 20)]), .5)
    p = prism(affinity.translate(pz, -r1, 0), 0, t)
    kr = gladko(P(0, 0, r1 - .4, 128).intersection(box(-60, 0, 60, 60)).difference(P(0, 0, r1 - 9, 96).intersection(box(-60, 6, 60, 60))), 1).difference(box(-9, r1 - 5.4, 9, 60))
    kr = prism(kr, 0, t - 4)
    w = suma((m.rotate((0, 0, a)).translate((x, y + 20.1, 0))).transform(XZ) for _, m, (x, y, a) in out) + p.translate((r1, 0, 0)).transform(XZ) + p.mirror((1, 0, 0)).translate((-r1, 0, 0)).transform(XZ)
    return [(n_, m) for n_, m, _ in out] + wiele("przyczolek|abutment", p, 2) + [("krazyna|centring", kr)], w + kr.transform(XZ).translate((130, 0, 0))


@dom(1093, "Dwadzieścia sześć łączników na patyczki 3-3,5 mm (`D`) do kopuły 2V. Potrzebujesz 30 krótszych i 35 dłuższych patyczków: na kopułę 40 cm tnij je na około 9 i 11 cm.", "Twenty-six joints for 3 to 3.5 mm sticks (`D`) for a 2V dome. You need 30 shorter and 35 longer sticks: about 9 and 11 cm for a 40 cm dome.", kam=(-62, 40), tyl=False, zmiany=ZM)
def geodezyjna():
    D = 3.4
    def l(K):
        m = walec(6.4, 0, 6, n=32)
        for a in K:
            m += (klocek(0, 20, -3.1, 3.1, -3, 3) - walec(D / 2, 7.4, 40, n=8).rotate((0, 90, 0))).rotate((0, 13, 0)).rotate((0, 0, a)).translate((0, 0, 6.2))
        m = m.trim_by_plane((0, 0, 1), 0)
        return m - suma(walec(D / 2, 7.4, 40, n=8).rotate((0, 90, 0)).rotate((0, 13, 0)).rotate((0, 0, a)).translate((0, 0, 6.2)) for a in K)
    L5, L6, L4 = l([72 * i for i in range(5)]), l([60 * i for i in range(6)]), l([0, 60, 120, 180])
    return wiele("lacznik_5|joint_5", L5, 6) + wiele("lacznik_6|joint_6", L6, 10) + wiele("lacznik_4|joint_4", L4, 10), rowno([L5] * 3 + [L6] * 3 + [L4] * 3, 52, 3)


@dom(1094, "Peryskop 24 cm na dwa lusterka 40 x 56 mm (`A`, `B`), składany z dwóch połówek. Nigdy nie kieruj go na słońce.", "A 24 cm periscope for two 40 x 56 mm mirrors (`A`, `B`), made of two halves. Never point it at the sun.", kam=(-62, 16), zmiany=ZM)
def peryskop():
    A, B, t = 40.6, 56.6, 2.0
    W, H = 44.0, 236.0
    # profil boczny (x, z): rura kwadratowa W x W; lusterka pod 45 stopni w obu koncach
    d = B / np.sqrt(2)
    zew = box(0, 0, W + 2 * t, H)
    wn = box(t, t, W + t, H - t)
    def pol():
        m = prism(zew, 0, W / 2 + t) - prism(wn, t, 99)
        # okna: dolne w -x, gorne w +x
        m -= prism(box(-1, t + 3, t + 1, t + 41), t + 1.6, 99) + prism(box(W + t - 1, H - t - 41, W + 2 * t + 1, H - t - 3), t + 1.6, 99)
        # prowadnice lusterek: rowki 3 mm w bocznej scianie, zrobione z dwoch zeberek
        for (x0, z0), s in (((t, t + W), 1), ((t + W, H - t - W), -1)):
            pass
        li = [LineString([(t, t + d), (t + d, t)]), LineString([(W + t, H - t - d), (W + t - d, H - t)])]
        for l in li:
            a = l.buffer(3.4, cap_style=2).difference(l.buffer(1.3, cap_style=2)).intersection(wn)
            m += prism(a, t - .1, t + 2.6)
        return m
    m = pol()
    kol = [(t / 2 + 2.6, 60), (W + 2 * t - t / 2 - 2.6, 60), (t / 2 + 2.6, H - 60), (W + 2 * t - t / 2 - 2.6, H - 60)]
    for x, z in kol:
        m += prism(P(x, z, 3.4).intersection(zew), 0, W / 2 + t)
    m -= suma(walec(1.6, W / 2 + t - 6, 99, x, z, n=16) for x, z in kol)
    n = m.mirror((1, 0, 0)).translate((W + 2 * t, 0, 0))
    k = walec(1.52, 0, 11.4, n=16)
    # druga polowka to lustro w z: na stole lezy odbita w x
    m2 = m.mirror((1, 0, 0)).translate((W + 2 * t, 0, 0))
    w = m.transform(XZ).translate((0, W / 2 + t, 0)) + m.mirror((0, 0, 1)).transform(XZ).translate((0, -W / 2 - t, 0))
    return [("polowa_1|half_1", m), ("polowa_2|half_2", m2)] + wiele("kolek|pin", k, 4), w.translate((-W / 2, 0, 0))


@dom(1095, "Pudełko 9 x 9 x 11 cm z otworkiem 0,6 mm i wysuwana ramka na kalkę. Zakryj głowę kocem i patrz, jak obraz staje do góry nogami.", "A 9 x 9 x 11 cm box with a 0.6 mm pinhole and a sliding frame for tracing paper. Cover your head with a blanket and watch the image turn upside down.", kam=(-120, 24), tyl=False, zmiany=ZM)
def otworkowa():
    A = 90.0
    m = prism(R(A, A, 4), 0, 110) - prism(R(A - 4, A - 4, 2.4), 2, 200) - walec(6, .6, 9, n=48) - walec(.35, -1, 9, n=8)
    r = prism(R(A - 4.6, A - 4.6, 2.2), 0, 60) - prism(R(A - 8.6, A - 8.6, 1.4), -1, 99) + prism(R(A - 4.6, A - 4.6, 2.2).difference(R(A - 18, A - 18, 2)), 0, 2)
    kl = prism(R(A - 9, A - 9, 1.2).difference(R(A - 18, A - 18, 2)), 0, 1.6)
    w = m + r.translate((0, 0, 74)) + kl.translate((0, 0, 76.1))
    return [("pudelko|box", m), ("ramka|slider", r), ("docisk|clamp", kl)], w.rotate((90, 0, 0)).translate((0, 60, A / 2))


@dom(1096, "Klips na telefon do 13 mm grubości z oprawką na soczewkę 7 mm (`D`), na przykład ze starego lasera albo kamerki. Ostrzy z około 1 cm.", "A clip for phones up to 13 mm thick with a seat for a 7 mm lens (`D`), such as one from an old laser or webcam. It focuses at about 1 cm.", kam=(-55, 30), tyl=False, zmiany=ZM)
def mikroskop():
    D = 7.0
    T = 13.0
    g = gladko(unary_union([box(0, 0, 60, 3), Polygon([(0, 0), (4, 0), (4, T + 6), (0, T + 6)]), Polygon([(0, T + 3), (52, T + .6), (58, T + 3.4), (52, T + 4), (0, T + 6.6)]), P(50, T + .8, 1.5)]), .5)
    m = prism(g, 0, 20)
    m = m
    # soczewka siedzi w dolnym ramieniu: otwor w poprzek, z progiem
    m -= walec(D / 2 + .06, -1, 2.2, n=32).rotate((-90, 0, 0)).translate((48, 0, 10)) + walec(D / 2 - 1.0, -1, 20, n=8).rotate((-90, 0, 0)).translate((48, 0, 10)) ^ klocek(0, 99, -9, 9, -9, 99)
    st_ = fazowany(R(76, 40, 6), 0, 3, .6) + suma(walec(3.4, 2.9, 12, s * 32, 0, n=24) for s in (-1, 1)) - klocek(-13, 13, -40, 40, 1.8, 9)
    return [("klips|clip", m), ("stolik|stage", st_)], m.rotate((90, 0, 0)).translate((0, 10, 14)) + st_.translate((48, 0, 0))


@dom(1097, "Osiem suwaków od 128 do 1. W górę to 1, w dół to 0, a sumę liczysz sam: do 255.", "Eight sliders from 128 to 1. Up is 1, down is 0, and you add it up yourself, to 255.", kam=(-75, 46), tyl=False, zmiany=ZM)
def binarny():
    n, p = 8, 19.0
    h = 5.0
    m = fazowany(R(n * p + 12, 70, 6), 0, h, .6)
    pr = lambda c: Polygon([(-5.4 - c, 0), (5.4 + c, 0), (3.2 + c, h), (-3.2 - c, h)])
    s_ = Manifold()
    q = (0, 1, 0, 0, 1, 1, 0, 1)
    tx = []
    for i in range(n):
        x = (i - (n - 1) / 2) * p
        m -= przod(pr(.42).union(box(-5.9, -1, 5.9, .01)), -13, 15).translate((x, 0, 0))
        y = 6.6 if q[i] else -5.0
        s_ += przod(pr(0), y - 7.4, y + 7.4).translate((x, 0, 0)) + klocek(x - 2, x + 2, y - 1, y + 1, h - .1, h + 1.4)
        tx += [N(str(2 ** (n - 1 - i)), 7, 15, x, 24.6), N("1", 5, 5, x + 7.6, 11), N("0", 5, 5, x + 7.6, -9)]
    m -= prism(unary_union(tx + [N("= ?", 7, 20, 0, -25)]), h - .7, 20)
    return [("licznik|counter", m + s_, n + 1)]


@dom(1098, "Suwak 21 cm ze skalami C i D oraz okienkiem. Ustaw 1 nad pierwszą liczbą, znajdź drugą i przeczytaj wynik pod nią.", "A 21 cm slide rule with C and D scales and a cursor. Put 1 over the first number, find the second and read the answer below it.", kam=(-78, 46), tyl=False, zmiany=ZM)
def suwak_log():
    L = 200.0
    x = lambda v: -L / 2 + L * np.log10(v)
    def sk(s, y):
        g = []
        for k in range(100, 1001):
            v = k / 100
            if k % 100 == 0:
                d = 6.4
            elif k % 50 == 0:
                d = 5.2
            elif k % 10 == 0:
                d = 4.0
            elif (k < 200 and k % 5 == 0) or (200 <= k < 400 and k % 5 == 0):
                d = 2.6
            else:
                continue
            g.append(box(x(v) - .18, min(y, y + s * d), x(v) + .18, max(y, y + s * d)))
        g += [N(str(v % 10 or 1) if v == 10 else str(v), 4, 5, x(v), y + s * 8.8) for v in range(1, 11)]
        g += [N(f".{v}", 2.4, 5, x(1 + v / 10), y + s * 7) for v in range(2, 10, 2)]
        return unary_union(g)
    t = 8.0
    sz = lambda c: Polygon([(-7 - c, 3 - c * .5), (7 + c, 3 - c * .5), (9.4 + c, 5.5), (7 + c, 8), (-7 - c, 8), (-9.4 - c, 5.5)])
    b = fazowany(box(-106, -23, 106, 23).buffer(-2).buffer(2), 0, t, .5) - bok(sz(.22).union(box(-7.22, 7.9, 7.22, 20)), -200, 200)
    b -= prism(sk(-1, -7.4), t - .6, 20) + prism(N("D", 5, 6, -102.6, -13), t - .6, 20)
    s_ = bok(affinity.translate(sz(0), 0, -3), -106, 106) - prism(sk(1, -6.7), 5 - .6, 20) - prism(N("C", 5, 6, -102.6, 1), 5 - .6, 20)
    k = profil(gladko(box(-26, -2.6, 26, 11), 1), 14, .5) - klocek(-23.3, 23.3, 0, 8.4, -1, 20) - klocek(-20, 20, 5, 20, 3, 11)
    k += klocek(-20.1, 20.1, 8.4, 11, 6.7, 7.3)
    A = np.array([[0, 0, 1, 0], [1, 0, 0, 0], [0, 1, 0, 0]], float)
    return [("korpus|body", b), ("suwak|slide", s_), ("okienko|cursor", k)], b + s_.translate((x(2) - x(1), 0, 3)) + k.transform(A).translate((x(6) - 7, 0, 0))


@dom(1099, "Dziesięć prętów po dziesięć koralików, rama 17 x 21 cm.", "Ten rods with ten beads each in a 17 x 21 cm frame.", kam=(-72, 26), tyl=False, zmiany=LEKKI)
def liczydlo():
    n, p = 10, 18.0
    H = n * p + 10
    W = 150.0
    b = prism(gladko(box(-6, 0, 6, H), 2), 0, 12) - suma(walec(2.72, 3.4, 20, 0, 5 + p * (i + .5), n=8) for i in range(n))
    r = drazek(W + 17, 2.58)
    k = fazowany(P(0, 0, 6.8, 12).union(P(0, 0, 6.8, 3)), 0, 9, 2) - walec(2.95, -1, 20, n=32)
    st_ = prism(gladko(box(-26, 0, 26, 12), 3), 0, 0.1)
    w = suma(b.transform(np.array([[0, 0, -s, s * (W / 2 + 12)], [1, 0, 0, 0], [0, 1, 0, 0]], float)) if s < 0 else b.mirror((1, 0, 0)).transform(np.array([[0, 0, -1, W / 2 + 12], [1, 0, 0, 0], [0, 1, 0, 0]], float)) for s in (1, -1))
    for i in range(n):
        z = 5 + p * (i + .5)
        w += r.translate((0, 0, z - 2.4))
        g = (3 * i + 2) % 11
        for q in range(10):
            x = -W / 2 + 1 + 9.2 * q if q < g else W / 2 - 1 - 9.2 * (10 - q)
            w += k.rotate((0, 90, 0)).translate((x, 0, z))
    no = prism(gladko(Polygon([(-30, 0), (30, 0), (30, 5), (10, 15), (-10, 15), (-30, 5)]), 1).difference(box(-6.1, 4, 6.1, 20)), 0, 12)
    w = w.translate((0, 0, 4)) + suma(no.transform(WY).translate((x, 0, 0)) for x in (-W / 2 - 12, W / 2))
    return wiele("bok|side", b, 2) + wiele("pret|rod", r, n) + wiele("koralik|bead", k, 10 * n) + wiele("stopa|foot", no, 2), w


@dom(1100, "Trzy pochylnie na kulki 8 mm (`D`): AND przepuszcza dopiero drugą kulkę, OR łączy dwa tory, a w NOT kulka z boku wyłapuje tę ze środka." + NIE[0], "Three ramps for 8 mm balls (`D`): AND only lets the second ball through, OR merges two tracks, and in NOT the side ball catches the middle one." + NIE[1], kam=(-66, 34), tyl=False, zmiany=LEKKI)
def bramki():
    D = 8.0
    W, L = 74.0, 110.0
    w = D / 2 + .7
    def pl(tor, dz, nap):
        m = Manifold.batch_hull([prism(R(W, L, 5), 0, .1), klocek(-W / 2 + 1, W / 2 - 1, -L / 2 + 1, -L / 2 + 2, 0, 12), klocek(-W / 2 + 1, W / 2 - 1, L / 2 - 2, L / 2 - 1, 0, 28)])
        # rowki rownolegle do pochylni: tniemy w ukladzie pochylonym
        k = np.degrees(np.arctan2(16, L - 3))
        ob = lambda q: q.rotate((k, 0, 0)).translate((0, 0, 20))
        m -= ob(prism(unary_union([LineString(t).buffer(w) for t in tor]), -5.4, 20))
        for x, y, g in dz:
            m -= ob(prism(P(x, y, w + .3), -5.4 - g, 20))
        m -= ob(prism(N(nap, 8, 24, 24, -44), -.8, 20))
        return m
    y0, y1 = 60, -60
    AND = pl([[(-20, y0), (-20, 26), (0, 6), (0, y1)], [(20, y0), (20, 26), (0, 6)]], [(0, -12, 3.6)], "AND")
    OR = pl([[(-20, y0), (-20, 26), (0, 2), (0, y1)], [(20, y0), (20, 26), (0, 2)]], [], "OR")
    NOT = pl([[(0, y0), (0, y1)], [(-22, y0), (-22, 20), (-6, 2)]], [(-7, 0, 3.0)], "NOT")
    k = Manifold.sphere(D / 2, 32).translate((0, 0, D / 2 - .3)).trim_by_plane((0, 0, 1), 0)
    out = [("and|and", AND), ("or|or", OR), ("not|not", NOT)]
    return out + wiele("kulka|ball", k, 9), suma(m.translate((84 * i, 0, 0)) for i, (_, m) in enumerate(out)) + suma(k.translate((x, 50, 21.6)) for x in (-20, 20, 64, 168))
