"""Rower, samochod, plecak i podroz: 601-675."""
from .domowe import *  # noqa: F403
from .salon import _kot

ZM = {**TYL, "wall_loops": "4"}
MOC = {**TYL, "wall_loops": "6", "sparse_infill_density": "25%"}
LEKKI = {**TYL, "wall_loops": "3", "sparse_infill_density": "8%"}
PET = (" PETG: w aucie na słońcu PLA się wygina.", " PETG: PLA bends in a hot car.")


def _opaska_rura(D, szer, dod=None, sruba=3.2, gr=4.4):
    """Obejma na rure o srednicy D zaciskana sruba M3, z ksztaltem dod doklejonym z przodu (+y)."""
    g = P(0, 0, D / 2 + gr, 96).union(affinity.translate(R(13, 15, 2), 0, -D / 2 - 7))
    if dod is not None:
        g = g.union(dod)
    g = gladko(g, 1).difference(P(0, 0, D / 2 + .1, 96)).difference(box(-1.2, -D / 2 - 40, 1.2, 0))
    m = fazowany(g, 0, szer, .8)
    return m - walec(sruba / 2 + .1, -30, 30, n=8).rotate((0, 90, 0)).translate((0, -D / 2 - 9, szer / 2)) - prism(szesciokat(3.25), 4.6, 9).rotate((0, 90, 0)).translate((0, -D / 2 - 9, szer / 2))


# ---------- rower i hulajnoga ----------
@dom(601, "Trzy łyżki 11 cm z otworem na kółko, więc trzymasz je razem. PETG, bo PLA pęka na zimnie. Trzymaj koło obiema rękami i podważaj po trochu.", "Three 11 cm levers with a hole for a ring that keeps them together. PETG, because PLA snaps in the cold. Lever a bit at a time.", kam=(-65, 38), tyl=False, zmiany={**TYL, "wall_loops": "8", "sparse_infill_density": "40%"})
def lyzki_opon():
    g = gladko(unary_union([box(-55, 0, 40, 7), Polygon([(34, 0), (52, 3.6), (58, 6.6), (55, 9.6), (49, 7.6), (34, 7)]), Polygon([(-55, 0), (-55, 7), (-60, 9), (-61, 3)])]), .8)
    m = fazowany(g, 0, 15, 1.4)
    m -= walec(3.1, -9, 20, n=24).rotate((-90, 0, 0)).translate((-32, 0, 7.5))
    return wiele("lyzka|lever", m, 3), rowno([m.transform(XZ)] * 3, 1, 1, 26)


@dom(602, "Na kierownicę 31,8 mm (`D`) i licznik z ćwierćobrotem typu Garmin. Śruba M3 x 16. PETG. Sprawdź mocowanie na postoju i załóż smyczkę.", "For a 31.8 mm handlebar (`D`) and a quarter-turn computer mount. An M3 x 16 bolt. PETG. Test it while parked and add a tether.", kam=(-55, 30), tyl=False, zmiany=MOC)
def licznik_rower():
    D = 31.8
    m = _opaska_rura(D, 16, box(-9, 0, 9, D / 2 + 44))
    t = walec(17, 0, 16, 0, D / 2 + 44, n=96)
    m += t - (t ^ walec(D / 2, -1, 20))
    c = (0, D / 2 + 44)
    m -= walec(11.9, 9, 30, *c, n=64) + (walec(14.6, 12.2, 14.4, *c, n=64)) + prism(affinity.translate(box(-15, -5.4, 15, 5.4).intersection(P(0, 0, 14.6)), *c), 12, 30)
    return [("uchwyt|mount", m)]


@dom(603, "Na kierownicę 31,8 mm (`D`) i lampkę z zaczepem 20 mm. Lampkę przypinasz jej własną gumką za dwa rogi. Śruba M3 x 16.", "For a 31.8 mm handlebar (`D`). The light straps on with its own rubber band around the two horns. An M3 x 16 bolt.", kam=(-55, 30), tyl=False, zmiany=MOC)
def lampka_rower():
    D = 31.8
    g = unary_union([box(-15, 0, 15, D / 2 + 9), Polygon([(-15, D / 2 + 3), (-24, D / 2 + 4), (-25, D / 2 + 10), (-21, D / 2 + 9), (-15, D / 2 + 9)]), Polygon([(15, D / 2 + 3), (24, D / 2 + 4), (25, D / 2 + 10), (21, D / 2 + 9), (15, D / 2 + 9)])])
    return [("uchwyt|mount", _opaska_rura(D, 24, g))]


@dom(604, "Na otwór 18 mm (`D`). Trzy pary wzorów: gwiazda, piorun i kot. Bez zaślepek nie jeździj: goły koniec rurki tnie jak nóż.", "For an 18 mm bore (`D`). Three pairs: star, lightning and cat. Never ride without plugs: a bare tube end cuts like a knife.", kam=(-60, 34), tyl=False, zmiany=ZM)
def kierownica():
    D = 18.0
    Z = [symbol("★", 17), symbol("⚡", 17), affinity.scale(_kot(150), .115, .115, origin=(0, 0))]
    out = []
    for i, z in enumerate(Z):
        c = z.centroid
        z = affinity.translate(z, -c.x, -c.y)
        m = fazowany(P(0, 0, 14.5, 96), 0, 4.4, 1.2) - prism(affinity.scale(z, -1, 1, origin=(0, 0)), -1, .8) + walec(D / 2 - .5, 4.3, 24, r2=D / 2 - .1, n=64) - walec(D / 2 - 3, 4.4, 40, n=48) - suma(klocek(-1.1, 1.1, -20, 20, 8, 40).rotate((0, 0, 90 * k)) for k in range(2))
        out += [(f"wzor_{i + 1}_{k + 1}|pattern_{i + 1}_{k + 1}", m) for k in range(2)]
    return out, rowno([m.rotate((180, 0, 0)).translate((0, 0, 24)) for _, m in out], 40, 2)


@dom(605, "Na wentyl samochodowy (Schrader): gwint 7,7 mm. Dwie korony, dwie kości i dwie kocie głowy.", "For car-type (Schrader) valves with a 7.7 mm thread. Two crowns, two dice and two cat heads.", kam=(-60, 26), tyl=False, zmiany=MOC)
def wentyle():
    gw = skret(P(.28, 0, 3.86, 40), 9, 360 * 9 / .794, co=.1).translate((0, 0, -.1)) + walec(3.3, 8, 10.4) + walec(4.5, -1, .6, r2=3.9)
    a = walec(6.4, 0, 9, r2=7.6, n=32) + suma(Manifold.batch_hull([klocek(4, 7.4, -2.6, 2.6, 8.8, 9), klocek(6.6, 7.6, -.5, .5, 14.6, 15)]).rotate((0, 0, 60 * i)) for i in range(6)) + walec(5, 0, 12, n=32)
    b = fazowany(R(13, 13, 2), 0, 13, 1.2)
    for o, k in (((90, 0, 0), [(0, 0)]), ((90, 0, 90), [(-3, 3), (3, -3)]), ((90, 0, 180), [(-3, 3), (0, 0), (3, -3)]), ((90, 0, 270), [(-3, -3), (-3, 3), (3, -3), (3, 3)]), ((0, 0, 0), [(-3, -3), (-3, 3), (3, -3), (3, 3), (0, 0)])):
        b -= suma(walec(1.2, 5.9, 9, x, y, n=16) for x, y in k).rotate(o).translate((0, 0, 6.5))
    c = Manifold.batch_hull([walec(6, 0, .1, n=32), walec(8, 5, 9, n=32), walec(6, 13, 13.1, n=32)]) + suma(Manifold.batch_hull([klocek(s * 4.6 - 2.6, s * 4.6 + 2.6, -1.8, 1.8, 10, 11), klocek(s * 6 - .4, s * 6 + .4, -.6, .6, 17, 17.2)]) for s in (-1, 1))
    return [(f"{n}_{i}|{e}_{i}", m - gw) for n, e, m in (("korona", "crown", a), ("kosc", "die", b), ("kot", "cat", c)) for i in (1, 2)], rowno([a, b, c], 24, 3)


@dom(606, "Na dwie śruby bidonu M5 co 64 mm i pompkę do 24 mm (`D`). Zakładasz pod koszyk.", "Uses the two M5 bottle bolts, 64 mm apart, and holds a pump up to 24 mm wide (`D`). It fits under the cage.", kam=(-55, 34), tyl=False, zmiany=MOC)
def pompka():
    D = 24.0
    m = fazowany(gladko(R(18, 88, 8), 1), 0, 3.6, .6) - suma(prism(R(5.4, 10, 2.6), -1, 9).translate((0, s * 32, 0)) for s in (-1, 1))
    x, y = D / 2 + 14, D / 2 + 3.4
    c = P(x, y, D / 2 + 3, 64).union(box(6, 0, x + 6, 3.6)).difference(P(x, y, D / 2 + .1, 64)).difference(Polygon([(x, y), (x - 14, 60), (x + 14, 60)]))
    c = c.intersection(box(-99, 0, 99, 99))
    m += suma(przod(gladko(c, .5), y - 7, y + 7) for y in (-34, 34))
    return [("uchwyt|clip", m)]


@dom(607, "Na bidon 74 mm (`D`), śruby M5 co 64 mm. PETG. Obręcz jest rozcięta, więc ściska butelkę.", "For a 74 mm bottle (`D`), M5 bolts 64 mm apart. PETG. The rings are split, so they grip the bottle.", kam=(-60, 22), tyl=False, zmiany=MOC)
def bidon():
    D = 74.0
    r = D / 2 + .3
    ob = P(0, 0, r + 4, 128).difference(P(0, 0, r, 128))
    m = prism(ob, 0, 12) + prism(P(0, 0, r + 1, 96).difference(P(0, 0, r - 8, 96)), 0, 4)
    m += (prism(ob, 0, 130) ^ przod(gladko(unary_union([box(-15, 0, 15, 130), box(-60, 92, 60, 112), Polygon([(-15, 50), (15, 50), (40, 96), (-40, 96)])]), 5), 0, 99))
    m += (prism(ob, 0, 130) ^ przod(unary_union([LineString([(s * 40, 4), (s * 15, 100)]).buffer(5) for s in (-1, 1)] + [box(-60, 96, 60, 108)]), -99, 0))
    m = m - klocek(-9, 9, -99, 0, 14, 200)
    m += klocek(-11, 11, r + 1, r + 7, 0, 116)
    m -= suma((walec(2.8, 0, 40, n=8) + walec(5, 0, 9.2, n=32)).rotate((-90, 0, 0)).translate((0, r - 6, z)) for z in (22, 86))
    return [("koszyk|cage", glowna(m))]


@dom(608, "Obejma na nogawkę: zakładasz nad kostką od strony łańcucha. Dwie sztuki.", "A band for the trouser leg: put it above the ankle on the chain side. You get two.", kam=(-60, 34), tyl=False)
def nogawka():
    g = affinity.scale(P(0, 0, 1, 64), 50, 40).difference(affinity.scale(P(0, 0, 1, 64), 47.6, 37.6)).difference(Polygon([(0, 0), (90, 40), (90, -40)])).union(unary_union([P(44.6, s * 19.0, 2.6) for s in (-1, 1)]))
    m = prism(gladko(g, .4), 0, 26)
    return wiele("opaska|band", m, 2), m + m.translate((120, 0, 0))


@dom(609, "Na hak o średnicy 10 mm (`D`). Nasuwasz na hak i obręcz się nie rysuje. Dwie sztuki.", "For a hook 10 mm thick (`D`). Slide them on and the rim stays unscratched. You get two.", kam=(-60, 32), tyl=False, zmiany=ZM)
def hak_oslona():
    D = 10.0
    g = P(0, 0, D / 2 + 4.4).difference(P(0, 0, D / 2 + .1)).difference(Polygon([(0, 0), (-8, -20), (8, -20)]))
    m = fazowany(gladko(g, .6), 0, 60, 1.2)
    return wiele("oslona|sleeve", m, 2), m.rotate((90, 0, 0)) + m.rotate((90, 0, 0)).translate((40, 0, 0))


@dom(610, "Na oponę do 55 mm (`W`). Dwa boki i trzy łączniki na wcisk. Stawiaj tylne koło. Do lekkiego roweru.", "For tyres up to 55 mm wide (`W`). Two sides and three press-fit bars. Put the rear wheel in. For a light bike.", kam=(-55, 24), zmiany={**TYL, "wall_loops": "5"})
def kolo():
    W = 55.0
    zew = gladko(Polygon([(-118, 0), (118, 0), (118, 12), (60, 100), (-60, 100), (-118, 12)]).difference(P(0, 330, 262, 160)), 3)
    b = zew.difference(gladko(Polygon([(-92, 12), (-14, 12), (-14, 52), (-58, 72)]), 5)).difference(gladko(Polygon([(92, 12), (14, 12), (14, 52), (58, 72)]), 5))
    LI = ((-100, 3), (100, 3), (0, 3))
    b = b.difference(unary_union([box(x - 8.1, z, x + 8.1, z + 5.2) for x, z in LI]))
    b = prism(b, 0, 5)
    l = prism(gladko(box(-W / 2, -13, W / 2, 13), 1).union(box(-W / 2 - 5, -8, W / 2 + 5, 8)), 0, 5)
    wid = suma(b.transform(LEZY).translate((s * (W / 2 + 2.5) - 2.5, 0, 0)) for s in (-1, 1)) + suma(l.translate((0, x, z + .1)) for x, z in LI)
    return wiele("bok|side", b, 2) + wiele("lacznik|bar", l, 3), wid


@dom(611, "Tabliczka 11 x 5 cm z dwoma oczkami na opaski zaciskowe. Napis wpiszesz w pliku (`T`).", "An 11 x 5 cm plate with two eyes for cable ties. Set the text in the source (`T`).", kam=(-80, 46), tyl=False, zmiany=ZM)
def tablica(en=False):
    T = "TURBO"
    g = R(114, 50, 8).difference(unary_union([affinity.translate(R(9, 4, 1.8), s * 44, 18) for s in (-1, 1)]))
    m = profil(g, 3.4, .6) + prism(affinity.translate(zmiesc(T, 24, 96), 0, -5), 3.3, 5) + prism(R(110, 46, 6.4).difference(R(106, 42, 5)).difference(unary_union([affinity.translate(R(16, 12, 2), s * 44, 18) for s in (-1, 1)])), 3.3, 4.4)
    return [("tabliczka|plate", m)]


@dom(612, "Na sztycę 27,2 mm (`D`) i zapięcie w spirali. Śruba M3 x 16. PETG.", "For a 27.2 mm seat post (`D`) and a coiled lock. An M3 x 16 bolt. PETG.", kam=(-55, 30), tyl=False, zmiany=MOC)
def zapiecie():
    D = 27.2
    h = krzywa2([(0, D / 2), (0, D / 2 + 14), (16, D / 2 + 24), (38, D / 2 + 20), (42, D / 2 + 6)], 60).buffer(5)
    return [("uchwyt|holder", _opaska_rura(D, 24, h.union(box(-10, 0, 10, D / 2 + 10))))]


@dom(613, "Trzy komory z wysuwanym wiekiem, 9 x 6 cm.", "Three compartments with a sliding lid, 9 x 6 cm.", kam=(-60, 34), tyl=False)
def latki():
    m, v = z_wiekiem(88, 56, 20)
    m += klocek(-8, -6.8, -28.5, 28.5, 1, 20) + klocek(-7, 44.5, -.6, .6, 1, 20)
    return [("pudelko|box", m), ("wieko|lid", v)], m + v.translate((30, 0, 21.4))


@dom(614, "Pierwszy koniec ma 120,2 mm, drugi 120,9 mm. Jak kołek drugiego wpada między ogniwa, łańcuch jest do wymiany. To orientacyjnie: metalowa miarka jest dokładniejsza.", "One end measures 120.2 mm, the other 120.9 mm. If the peg of the second end drops between the links, replace the chain. A rough check: a metal gauge is more exact.", kam=(-78, 44), tyl=False, zmiany=MOC)
def lancuch():
    g = unary_union([box(-72, -6, 72, 6), P(-60, -9, 3.7, 32), box(-63.7, -9, -56.3, 0), box(56.5, -12.6, 60.2, 0), P(-60, 9, 3.7, 32), box(-63.7, 0, -56.3, 9), box(57.2, 0, 60.9, 12.6)])
    m = prism(gladko(g, .3), 0, 2.4)
    return [("miarka|gauge", m - prism(unary_union([affinity.translate(zmiesc("0.5", 5, 12), 0, -2.6), affinity.translate(zmiesc("0.75", 5, 14), 20, 2.6)]), 1.9, 9))]


@dom(615, "Na dwie linki 5 mm i ramę: przelotkę zaciskasz opaską zaciskową. Dziesięć sztuk.", "For two 5 mm cables: a zip tie holds the guide to the frame. You get ten.", kam=(-65, 42), tyl=False)
def linki():
    g = R(18, 10, 3).difference(unary_union([P(s * 4.4, 1.6, 2.6).union(box(s * 4.4 - 1.8, 1.6, s * 4.4 + 1.8, 9)) for s in (-1, 1)])).difference(P(0, -23, 19.6, 96))
    m = prism(gladko(g, .3), 0, 14)
    m -= klocek(-20, 20, -3.0, -1.3, 4.6, 9.4)
    return wiele("przelotka|guide", m, 10), rowno([m] * 10, 26, 5, 20)


@dom(616, "Płaski arkusz 23 x 13 cm: zginasz na dwóch rowkach i zakładasz na pręty siodła opaskami. PETG.", "A flat 23 x 13 cm sheet: bend it along the two grooves and tie it to the saddle rails. PETG.", kam=(-75, 42), tyl=False, zmiany={**TYL, "bottom_shell_layers": "8"})
def blotnik():
    g = gladko(Polygon([(-115, -22), (-88, -34), (60, -62), (104, -54), (116, -20), (116, 20), (104, 54), (60, 62), (-88, 34), (-115, 22)]), 6)
    g = g.difference(unary_union([affinity.translate(R(5, 12, 2.2), x, s * 17) for x in (-104, -84) for s in (-1, 1)]))
    m = prism(g, 0, 1.2) - prism(unary_union([LineString([(-120, s * 11), (120, s * 26)]).buffer(.7) for s in (-1, 1)]), .5, 9)
    return [("blotnik|mudguard", m)]


@dom(617, "Na rurkę 16 mm (`D`) i odblask 50 mm na śrubę M5. Śruba zacisku M3 x 16.", "For a 16 mm stay (`D`) and a 50 mm reflector with an M5 bolt. The clamp uses an M3 x 16 bolt.", kam=(-55, 30), tyl=False, zmiany=MOC)
def odblask():
    D = 16.0
    m = _opaska_rura(D, 18, box(-9, 0, 9, D / 2 + 26))
    return [("uchwyt|bracket", m - walec(2.7, -30, 30, n=8).rotate((0, 90, 0)).translate((0, D / 2 + 17, 9)))]


@dom(618, "Na kolumnę 50 mm (`D`), śruba M3 x 20. Do około 3 kg: ciężka torba zmienia prowadzenie hulajnogi. Na wydruku jeszcze niesprawdzone.", "For a 50 mm column (`D`), an M3 x 20 bolt. Up to about 3 kg: a heavy bag changes how the scooter steers. Not yet tested on a real print.", kam=(-55, 28), tyl=False, zmiany={**TYL, "wall_loops": "7", "sparse_infill_density": "30%"})
def hulajnoga_hak():
    D = 50.0
    h = unary_union([box(-12, 0, 12, D / 2 + 8), krzywa2([(0, D / 2 + 4), (-2, D / 2 + 22), (12, D / 2 + 36), (30, D / 2 + 30), (32, D / 2 + 16)], 60).buffer(5.4)])
    return [("hak|hook", _opaska_rura(D, 28, h, gr=5))]


@dom(619, "Na drążek 35 mm (`D`) i dzwonek z obejmą 22 mm. Śruba M3 x 16.", "For a 35 mm bar (`D`) and a bell with a 22 mm clamp. An M3 x 16 bolt.", kam=(-55, 30), tyl=False, zmiany=MOC)
def dzwonek_ad():
    D = 35.0
    m = _opaska_rura(D, 16, box(-9, 0, 9, D / 2 + 8))
    return [("adapter|adapter", m + (walec(10.9, 0, 26, 0, D / 2 + 17, n=64) - walec(D / 2, -1, 60)))]


@dom(620, "Na gniazdo 12 mm (`D`) z paskiem, więc się nie zgubi. Lepsza z TPU. Dwie sztuki. Zwykłe PLA nie jest wodoszczelne.", "For a 12 mm socket (`D`) with a strap so it won't get lost. TPU works better. You get two. Plain PLA is not waterproof.", kam=(-65, 42), tyl=False)
def hul_port():
    D = 12.0
    m = fazowany(P(0, 0, D / 2 + 5, 64), 0, 2.4, .6) + obrot([(0, 2.3), (D / 2 - .1, 2.3), (D / 2 + .15, 6), (D / 2 - .4, 9), (0, 9)], 64) - walec(D / 2 - 2, 3, 20, n=48)
    m += prism(box(0, -2.2, 32, 2.2).union(P(34, 0, 6)).difference(P(34, 0, 3)).difference(P(0, 0, D / 2 + 4)), 0, .8)
    return wiele("zatyczka|plug", m, 2), m + m.translate((0, 30, 0))


@dom(621, "Na koło do 50 mm szerokości (`W`). Hulajnoga stoi prosto bez nóżki.", "For wheels up to 50 mm wide (`W`). The scooter stands upright without its kickstand.", kam=(-55, 26), zmiany={**TYL, "wall_loops": "4"})
def hul_stojak():
    W = 51.0
    b = gladko(Polygon([(-100, 0), (100, 0), (100, 10), (66, 70), (-66, 70), (-100, 10)]).difference(P(0, 122, 104, 128)), 2)
    m = suma(przod(b.difference(siatka(b, 26, 7, 1.0, 9)), s * (W / 2 + 2) - 2, s * (W / 2 + 2) + 2) for s in (-1, 1)) + prism(R(200, W + 60, 10).difference(siatka(R(200, W + 60, 10), 28, 7, 1.1, 10)).union(box(-100, -W / 2 - 5, 100, -W / 2 + 1)).union(box(-100, W / 2 - 1, 100, W / 2 + 5)), 0, 3)
    m += suma(bok(Polygon([(s * (W / 2 + 3), 2), (s * (W / 2 + 26), 2), (s * (W / 2 + 3), 36)]), x - 1.5, x + 1.5) for x in (-60, 60) for s in (-1, 1))
    return [("stojak|stand", m)]


@dom(622, "Na złącze kwadratowe typu Quad Lock 23 mm (`A`): zasłania mocowanie, żeby nie wchodził brud. Zmierz swoje.", "For a square twist mount of about 23 mm (`A`): keeps dirt out when the phone is off. Measure yours.", kam=(-60, 36), tyl=False, zmiany=ZM)
def quad():
    A = 23.0
    m = fazowany(P(0, 0, 22, 96), 0, 3, .8) + prism(P(0, 0, 18, 96).difference(R(A + .4, A + .4, 2)).difference(P(0, 0, 13)), 2.9, 7)
    return [("zaslepka|cover", m - prism(affinity.scale(symbol("★", 22), -1, 1, origin=(0, 0)), -1, .8))]


@dom(623, "Na pasek 15-20 mm, płasko trzyma dwa paski razem. Osiem sztuk. Nie zmieniaj regulacji samego kasku.", "For 15 to 20 mm straps, keeps two straps flat together. You get eight. Don't change the helmet's own adjustment.", kam=(-65, 42), tyl=False)
def kask_pasek():
    m = profil(R(28, 14, 4).difference(R(20.6, 4.4, 1)).difference(box(-1.2, 0, 1.2, 9)), 6, .7)
    return wiele("spinka|clip", m, 8), rowno([m] * 8, 36, 4, 22)


@dom(624, "Klocek pod dźwignię i opaska z oczkiem na gumkę. Tylko do parkowania, na przykład w pociągu: przed jazdą zawsze zdejmij.", "A block for the lever and an eye for a rubber band. For parking only, on a train for example: always take it off before riding.", kam=(-60, 34), tyl=False, zmiany=MOC)
def hamulec():
    g = gladko(unary_union([box(-16, 0, 16, 16), P(-22, 8, 8), P(22, 8, 8)]), 1.4).difference(P(0, 26, 15.9, 64)).difference(P(-22, 8, 3)).difference(P(22, 8, 3))
    m = fazowany(g, 0, 16, 1.4)
    return wiele("klocek|block", m, 2), m + m.translate((0, 40, 0))


@dom(625, "Trzydzieści sześć koralików na szprychy 2 mm. Zatrzaskują się z boku, koła nie zdejmujesz.", "Thirty-six beads for 2 mm spokes. They snap on from the side, so the wheel stays on.", kam=(-65, 44), tyl=False)
def szprychy():
    out = []
    K = [P(0, 0, 6.4), Polygon([(6.8 * np.cos(q), 6.8 * np.sin(q)) for q in np.radians(range(0, 360, 60))]), Polygon([((8 if i % 2 == 0 else 4.6) * np.cos(np.pi / 5 * i), (8 if i % 2 == 0 else 4.6) * np.sin(np.pi / 5 * i)) for i in range(10)]).buffer(.6)]
    for j, k in enumerate(K):
        m = prism(gladko(k, .3).difference(P(0, 0, 1.25, 16)).difference(box(0, -.8, 20, .8)), 0, 12)
        out += [(f"koralik_{j + 1}_{i + 1}|bead_{j + 1}_{i + 1}", m) for i in range(12)]
    return out, rowno([m for _, m in out], 20, 12)


# ---------- samochod ----------
@dom(626, "Na prowadnice zagłówka do 14 mm (`D`). Dwa haki, po około 3 kg." + PET[0], "For headrest posts up to 14 mm thick (`D`). Two hooks, about 3 kg each." + PET[1], kam=(-55, 26), tyl=False, zmiany=MOC)
def zaglowek():
    D = 14.0
    g = unary_union([krzywa2([(-D / 2 - 3, -4), (-D / 2 - 3, 6), (0, D / 2 + 4), (D / 2 + 3, 5), (D / 2 + 3, -20), (D / 2 + 1, -56), (D / 2 + 14, -70), (D / 2 + 32, -66), (D / 2 + 36, -52)], 90).buffer(3.6)])
    m = profil(g.difference(P(0, 0, D / 2 + .1)), 18, 1.4)
    return wiele("hak|hook", m, 2), stoi(m) + stoi(m, 50)


@dom(627, "Do kieszeni w drzwiach: 20 x 8 cm (`A`, `B`), wysoki na 15 cm, z klapką. Zmierz kieszeń." + PET[0], "For a door pocket: 20 x 8 cm (`A`, `B`), 15 cm high, with a lid. Measure the pocket." + PET[1], kam=(-56, 26))
def kosz_auto():
    from .kuchnia2 import _klapa
    return _klapa(196, 76, 150)


@dom(628, "Naklejasz mały klips w rogu szyby, tam gdzie nie zasłania widoku kierowcy. Dwie sztuki." + PET[0], "Tape the small clip into a corner of the windscreen where it doesn't block the driver's view. You get two." + PET[1], kam=(-60, 34), tyl=False)
def bilet():
    g = unary_union([box(-15, 0, 15, 1.6), LineString([(-13, .8), (-13, 4), (13, 2.8), (16, 4.6)]).buffer(.6)])
    m = prism(gladko(g, .15), 0, 30)
    return wiele("klips|clip", m, 2), m.transform(XZ) + m.transform(XZ).translate((40, 0, 0))


@dom(629, "Tarcza 15 x 11 cm z godziną przyjazdu. Obracasz kółko i kładziesz za szybą. Wzór tarczy w innych krajach bywa ustalony przepisami, sprawdź przed wyjazdem." + PET[0], "A 15 x 11 cm disc with your arrival time. Turn the wheel and leave it behind the windscreen. Some countries prescribe the design, so check before you travel." + PET[1], kam=(-80, 48), tyl=False)
def zegar_park():
    m = fazowany(R(150, 112, 8), 0, 2.4, .4)
    ok = Polygon([(-26, 12), (26, 12), (34, 42), (-34, 42)])
    m -= prism(gladko(ok, 3), -1, 9) + walec(3.2, -1, 9)
    m -= prism(affinity.translate(affinity.scale(napis("P", 44), 1, 1), 0, -48).intersection(box(-60, -52, 60, -8)), 1.7, 9) + prism(Polygon([(-2.4, 44), (2.4, 44), (0, 40)]), -1, 9)
    k = fazowany(P(0, 0, 52, 160), 0, 2.4, .4)
    t = []
    for i in range(24):
        q = 2 * np.pi * i / 24
        t.append(przes(zmiesc(str((i // 2 - 1) % 12 + 1), 9, 11) if i % 2 == 0 else box(-.5, -3, .5, 3), 36 * np.sin(q), 36 * np.cos(q), -np.degrees(q)))
    k -= prism(unary_union(t), 1.7, 9) + walec(3.2, -1, 9)
    n = walec(6, 0, 1.6) + walec(3.0, 1.5, 7.2, n=48) + walec(3.0, 5.4, 6.2, r2=3.7) + walec(3.7, 6.2, 7.2, r2=2.8) - klocek(-.6, .6, -9, 9, 3, 20)
    return [("okladka|cover", m), ("kolo|wheel", k), ("nit|rivet", n)], k.translate((0, 0, 1.7)) + m.translate((0, 0, 4.4)) + n


@dom(630, "Rurki na 5, 2, 1 zł i 50 gr w uchwycie na kubek 70 mm (`D`)." + PET[0], "Tubes for four coin sizes (24, 21.5, 23 and 20.5 mm) in a 70 mm cup holder (`D`)." + PET[1], kam=(-60, 32), tyl=False)
def monety_auto():
    D = 70.0
    m = walec(D / 2 - 2, 0, 64, r2=D / 2, n=96)
    for i, d in enumerate((24.0, 23.0, 21.5, 20.5)):
        q = np.pi / 2 * i + np.pi / 4
        x, y = 19.6 * np.cos(q), 19.6 * np.sin(q)
        m -= walec(d / 2 + .5, 2, 90, x, y, n=64) + prism(przes(box(-4, 0, 4, 40), x, y, np.degrees(q) - 90), 30, 90)
    return [("schowek|holder", m)]


@dom(631, "Moduł 23 x 11 cm (`A`, `B`) z trzema przegrodami na sztorc. Zmierz schowek." + PET[0], "A 23 x 11 cm module (`A`, `B`) with three upright dividers. Measure the glovebox." + PET[1], kam=(-58, 32))
def schowek():
    return [("wklad|insert", przegrodki(230, 108, 72, 4, 1, 1.4, 1.4, 6, krata=True))]


@dom(632, "Na otwór 40 x 21 mm (`A`, `B`). Zatrzaski z dwóch stron. Zmierz sąsiedni przycisk po wyjęciu.", "For a 40 x 21 mm slot (`A`, `B`). Snaps on both sides. Measure a neighbouring switch once it is out.", kam=(-60, 36), tyl=False, zmiany=ZM)
def przycisk():
    A, B = 40.0, 21.0
    m = fazowany(R(A + 4, B + 4, 2), 0, 2.4, .8) + prism(R(A - .3, B - .3, 1).difference(R(A - 3.6, B - 3.6, .6)), 2.3, 13)
    m -= suma(klocek(s * A / 2 - 3, s * A / 2 + 3, y - .6, y + .6, 4, 20) for s in (-1, 1) for y in (-5, 5))
    m += suma(przod(Polygon([(s * (A / 2 - .4), 6), (s * (A / 2 + 1.0), 8.4), (s * (A / 2 - .4), 11.6)]), -4.4, 4.4) for s in (-1, 1))
    return wiele("zaslepka|blank", m, 2), m.rotate((180, 0, 0)).translate((0, 0, 13)) + m.translate((0, 40, 0))


@dom(633, "Na kable do 6 mm, na taśmę dwustronną przy konsoli. Osiem sztuk." + PET[0], "For cables up to 6 mm, fixed with double-sided tape near the console. You get eight." + PET[1], kam=(-62, 38), tyl=False)
def kabel_auto():
    g = unary_union([box(-10, 0, 10, 2), P(0, 6, 5)]).difference(P(0, 6, 3.05)).difference(Polygon([(0, 6), (-5, 16), (5, 16)]))
    m = prism(gladko(g, .4), 0, 16)
    return wiele("klips|clip", m, 8), rowno([m.transform(XZ)] * 8, 28, 4, 24)


@dom(634, "Szerokość 11 cm. Kieszeń na rękawicę to otwarta rączka: wkładasz w nią dłoń w rękawicy. PETG, bo PLA pęka na mrozie.", "11 cm wide. The open handle leaves room for a gloved hand. PETG, because PLA cracks in the frost.", kam=(-60, 34), tyl=False, zmiany=MOC)
def szyby():
    g = gladko(unary_union([Polygon([(-55, 0), (55, 0), (44, 56), (-44, 56)]), affinity.translate(R(112, 74, 24), 0, 88)]), 6).difference(affinity.translate(R(82, 40, 18), 0, 90))
    m = fazowany(g, 0, 7, 1.6)
    m -= bok(Polygon([(-1, .8), (-1, 20), (26, 20), (26, 7.01)]), -99, 99)
    m += suma(klocek(x - .9, x + .9, 26, 44, 6.9, 8.2) for x in range(-32, 33, 8))
    return [("skrobak|scraper", m)]


@dom(635, "Osiem klinów do aut w skali 1:18 i 1:24, z rączką jak prawdziwe.", "Eight chocks for 1:18 and 1:24 models, with a handle like the real ones.", kam=(-55, 32), tyl=False)
def kliny_auto():
    out = []
    for k, n in ((1.0, "1_18"), (.72, "1_24")):
        g = Polygon([(0, 0), (20, 0), (20, 13)]).difference(P(4, 21, 19, 96)).union(box(17, 0, 20, 13))
        g = affinity.scale(gladko(g, .3), k, k, origin=(0, 0)).union(affinity.scale(P(21, 9, 4).difference(P(21, 9, 2)).intersection(box(20, 0, 40, 40)), k, k, origin=(0, 0)))
        m = prism(g, 0, 12 * k)
        out += [(f"klin_{n}_{i + 1}|chock_{n}_{i + 1}", m) for i in range(4)]
    return out, rowno([m.transform(XZ) for _, m in out], 34, 4, 24)


@dom(636, "Na osłonę przeciwsłoneczną do 22 mm (`T`), okulary wieszasz za zausznik." + PET[0], "For a sun visor up to 22 mm thick (`T`). The glasses hang by one arm." + PET[1], kam=(-55, 30), tyl=False, zmiany=ZM)
def oslona_okulary():
    T = 22.0
    g = unary_union([box(-3, 0, 0, T + 3), box(-3, T, 52, T + 3), box(-3, -3, 52, 0), P(50, T + .2, 1.4), P(50, -.2, 1.4), box(6, -10, 40, -7.6), box(6, -9, 9, -1), Polygon([(37, -8.4), (40, -8.4), (40, -4.4)])])
    m = profil(gladko(g, .5), 24, .9)
    return [("klips|clip", m)], stoi(m)


@dom(637, "Na oczko dywanika 12 mm (`D`). Grzybek przykręcasz do starego kołka M6 albo naklejasz na wykładzinę rzepem. Bez zamocowania dywanik może wejść pod pedały, więc sprawdź po założeniu.", "For a 12 mm mat eyelet (`D`). Fit the stud to the old M6 pin or fix it to the carpet with hook tape. A loose mat can slide under the pedals, so check it afterwards.", kam=(-60, 32), tyl=False, zmiany=MOC)
def dywanik_auto():
    D = 12.0
    a = obrot([(0, 0), (20, 0), (20, 2.4), (6, 3.4), (5.6, 7), (7.0, 9.4), (6.4, 12), (0, 12)], 64) - walec(2.6, 3, 20, n=32) - klocek(-.8, .8, -9, 9, 6, 20)
    b = obrot([(6.3, 0), (13, 0), (14, 1), (14, 3), (12, 4.6), (6.3, 4.6)], 64) - suma(klocek(5, 9.4, -.7, .7, -1, 9).rotate((0, 0, 60 * i)) for i in range(6))
    return wiele("grzybek|stud", a, 2) + wiele("pierscien|ring", b, 2), a + b.translate((0, 0, 6.2)) + a.translate((50, 0, 0))


@dom(638, "Na otwór 8 mm (`D`), trzon 18 mm. Dziesięć kołków z żeberkami, wciskasz ręką. PETG.", "For an 8 mm hole (`D`), 18 mm long. Ten ribbed push pins. PETG.", kam=(-60, 32), tyl=False, zmiany=MOC)
def tapicerka():
    D = 8.0
    p = [(0, 0), (9, 0), (9.6, .8), (9, 2), (3.0, 2.4)]
    for i in range(4):
        z = 5 + 3.4 * i
        p += [(3.0, z), (D / 2 + .5 - .12 * i, z + .4), (3.0, z + 2.6)]
    m = obrot(p + [(3.0, 18), (1.6, 20.4), (0, 20.4)], 48) - klocek(-.6, .6, -9, 9, 5, 30)
    return wiele("kolek|clip", m, 10), rowno([m] * 10, 26, 5)


@dom(639, "Trzy końcówki: płaska szeroka, wąska i z rozcięciem na spinki. PETG albo PLA, bo mają być miększe od lakieru.", "Three tools: wide flat, narrow, and forked for clips. PETG or PLA, since they should be softer than the paint.", kam=(-65, 40), tyl=False, zmiany={**TYL, "wall_loops": "8", "sparse_infill_density": "40%"})
def plastiki():
    def f(w, roz):
        g = gladko(unary_union([box(-100, -9, 40, 9), Polygon([(30, -9), (30, 9), (60, w / 2), (92, w / 2), (92, -w / 2), (60, -w / 2)])]), 2).union(box(80, -w / 2, 92, w / 2))
        if roz:
            g = g.difference(Polygon([(93, -5), (93, 5), (74, 2.4), (74, -2.4)]))
        return fazowany(g, 0, 8, 1.6) - przod(Polygon([(93, .8), (93, 20), (46, 20), (46, 8.01)]), -99, 99) - walec(3.4, -1, 20, -91, 0)
    out = [("szeroka|wide", f(40, 0)), ("waska|narrow", f(16, 0)), ("rozcieta|forked", f(26, 1))]
    return out, suma(m.translate((0, 46 * i, 0)) for i, (_, m) in enumerate(out))


@dom(640, "Lejek 10 cm i dwie rury po 20 cm na wcisk. Do płynu do spryskiwaczy i wody, nie do oleju ani paliwa. Silnik ma być zimny. PETG.", "A 10 cm funnel and two 20 cm press-on tubes. For washer fluid and water, not for oil or fuel. The engine must be cold. PETG.", kam=(-60, 16), tyl=False, zmiany=ZM)
def spryskiwacz():
    a = obrot([(50, 0), (51.8, 0), (51.8, 3), (13.4, 44), (13.4, 62), (11.6, 62), (11.6, 43), (49.8, 2)], 128)
    r = obrot([(13.6, 0), (15.6, 0), (15.6, 18), (12.6, 24), (12.6, 200), (10.8, 200), (10.8, 23), (13.5, 18)], 64)
    r2 = obrot([(12.8, 0), (14.8, 0), (14.8, 18), (11.8, 24), (10.6, 200), (9.0, 200), (10.0, 23), (12.7, 18)], 64)
    return [("lejek|funnel", a), ("rura_1|tube_1", r), ("rura_2|tube_2", r2)], a.rotate((180, 0, 0)).translate((0, 0, 430)) + r.rotate((180, 0, 0)).translate((0, 0, 386)) + r2.rotate((180, 0, 0)).translate((0, 0, 204))


@dom(641, "Trzy schodki: 1,6 mm (minimum w Polsce), 3 mm (letnie) i 4 mm (zimowe). Wkładasz w rowek bieżnika: jak podstawa dotyka gumy, opona ma więcej.", "Three steps: 1.6 mm (legal minimum), 3 mm (summer) and 4 mm (winter). Push it into the groove: if the base touches the rubber there is more tread left.", kam=(-78, 46), tyl=False, zmiany=MOC)
def bieznik():
    g = gladko(R(74, 26, 6), .5)
    zz = unary_union([box(-28 + 24 * i - 4, 12, -28 + 24 * i + 4, 13 + h) for i, h in enumerate((1.6, 3.0, 4.0))])
    m = prism(g.union(zz), 0, 2.4)
    return [("miarka|gauge", m - prism(unary_union([affinity.translate(zmiesc(t, 6.4, 16), -28 + 24 * i, 4) for i, t in enumerate(("1.6", "3", "4"))]), 1.7, 9) - walec(2.4, -1, 9, 0, -8))]


@dom(642, "Sześć przegródek 30 x 34 mm z wiekiem na H7, W5W i bezpieczniki." + PET[0], "Six 30 x 34 mm compartments with a lid for H7, W5W and fuses." + PET[1], kam=(-60, 34), tyl=False)
def zarowki_auto():
    m, v = z_wiekiem(100, 72, 58)
    m += suma(klocek(-50 + 33.3 * i - .6, -50 + 33.3 * i + .6, -36.5, 36.5, 1, 58) for i in (1, 2)) + klocek(-50.5, 50.5, -.6, .6, 1, 58)
    return [("pudelko|box", m), ("wieko|lid", v)], m + v.translate((36, 0, 59.4))


@dom(643, "Pierwsza tarcza to poziom od -3 do 4, druga sektor od A do H. Ustaw, zanim odejdziesz od auta.", "The first dial is the level from -3 to 4, the second the zone from A to H. Set it before you walk away.", kam=(-78, 48), tyl=False)
def parking():
    a = tarcza(["-3", "-2", "-1", "0", "1", "2", "3", "4"], 20, 6, 4, False, 9)
    b = tarcza(list("ABCDEFGH"), 20, 6, 4, False, 9)
    x = fazowany(gladko(box(-10, -16, 10, 16).union(P(0, 26, 7)), 2), 0, 4, .5) - walec(3, -1, 9, 0, 27)
    cz = x ^ (klocek(-60, 60, -60, 60, 0, 9) - walec(23, -1, 9, -22, 0) - walec(23, -1, 9, 22, 0))
    return [("brelok|keychain", a.translate((-22, 0, 0)) + b.translate((22, 0, 0)) + cz + klocek(-3, 3, -10, 10, 0, 4), 3)]


@dom(644, "Na tablet do 11 cali. Dwa haki na prowadnice zagłówka do 14 mm (`D`) i półka z progiem. PETG. Zdejmij, gdy nikt nie używa: luźne rzeczy są groźne w wypadku.", "For tablets up to 11 inches. Two hooks for headrest posts up to 14 mm (`D`) and a ledge. PETG. Take it down when unused: loose objects are dangerous in a crash.", kam=(-56, 24), zmiany=MOC)
def tablet_auto():
    D = 14.0
    h = unary_union([P(8, 0, D / 2 + 4).difference(P(8, 0, D / 2 + .2)).difference(box(8, -20, 40, -1)), box(-2.6, -150, 1.4, 4), box(-22, -150, 0, -146), box(-22, -150, -18, -134)])
    h = profil(gladko(h, .5), 20, .8)
    l = prism(gladko(R(200, 18, 3).difference(unary_union([box(s * 80 - 10.15, -2.1, s * 80 + 10.15, 2.1) for s in (-1, 1)])), .1), 0, 4)
    return wiele("hak|hook", h, 2) + [("listwa|bar", l)], suma(stoi(h, s * 80 - 10) for s in (-1, 1)) + l.translate((0, -.6, -70))


@dom(645, "Na oczko bagażnika albo krawędź do 4 mm (`T`). Osiem haczyków." + PET[0], "For a boot eyelet or an edge up to 4 mm thick (`T`). Eight hooks." + PET[1], kam=(-60, 32), tyl=False, zmiany=MOC)
def bagaznik_haki():
    g = krzywa2([(2, 14), (-2, 20), (-9, 18), (-9, 8), (-4, 0), (3, -8), (3, -18), (-4, -22), (-10, -17)], 90).buffer(2.4)
    m = profil(g, 8, 1)
    return wiele("hak|hook", m, 8), rowno([m] * 8, 26, 4, 54)


@dom(646, "Kątownik 22 x 14 cm: spód trzyma się wykładziny na rzepie, ścianka opiera zakupy. Dwie sztuki." + PET[0], "A 22 x 14 cm angle: hook tape under the foot grips the carpet and the wall props up the shopping. You get two." + PET[1], kam=(-50, 26), zmiany=ZM)
def przegrody_auto():
    w = prism(gladko(box(0, 0, 220, 110), 8).union(box(0, 0, 220, 20)).difference(siatka(box(0, 0, 220, 110), 34, 8, 1.2, 14)).union(unary_union([box(x, -4, x + 30, 1) for x in (30, 160)])), 0, 4)
    f = prism(gladko(box(0, 0, 220, 90), 6).difference(siatka(box(0, 0, 220, 90), 34, 8, 1.2, 14).difference(box(0, 34, 220, 56))).difference(unary_union([box(x - .15, 42.9, x + 30.15, 47.1) for x in (30, 160)])), 0, 4)
    return [("scianka|wall", w), ("stopa|foot", f)], f + w.transform(XZ).translate((0, 47, 4))


@dom(647, "Rura 23 cm na złożony parasol (do 60 mm). Dno zbiera wodę, korek odkręcasz i wylewasz. PETG. Mocujesz rzepem z boku fotela.", "A 23 cm tube for a folded umbrella (up to 60 mm). The bottom collects the water: unscrew the cap to empty it. PETG. Fix it to the side of the seat with hook tape.", kam=(-60, 18), tyl=False, zmiany=ZM)
def parasol_auto():
    r = 31.0
    f = P(1.0, 0, 34.4, 128)
    m = walec(r + 2, 0, 228, n=96) + skret(f, 12, 360 * 12 / 4.5, co=.3) - walec(r, -1, 300, n=96)
    m = m.trim_by_plane((0, 0, 1), 0)
    c = fazowany(fala(40, 1.0, 30), 0, 34, 1.4) - skret(f.buffer(.4), 14, 360 * 14 / 4.5, co=.3).translate((0, 0, 20.4)) - walec(33, 2, 21, n=96)
    return [("rura|tube", m), ("kubek|cap", c)], m.translate((0, 0, 21)) + c


@dom(648, "Na kratkę do 4 mm (`T`). W koszyku kulka 16 mm z waty z olejkiem albo gotowa. Nie zasłaniaj wskaźników." + PET[0], "For vent slats up to 4 mm (`T`). The basket takes a 16 mm scented cotton ball. Don't cover the gauges." + PET[1], kam=(-60, 30), tyl=False)
def odswiezacz():
    g = P(0, 0, 13, 48)
    m = prism(g.difference(siatka(P(0, 0, 13), 6, 2, 1.0, 1.4)), 0, 1.6) + prism(g.difference(P(0, 0, 11.4, 48)), 0, 19)
    m -= suma(bok(Polygon([(-2.6, 8), (0, 3.6), (2.6, 8), (2.6, 13), (0, 16.6), (-2.6, 13)]), 5, 30).rotate((0, 0, 45 * i)) for i in range(8))
    k = profil(unary_union([box(-14.4, -2, 14.4, 0), P(0, 0, 14.4, 64).difference(P(0, 0, 13.15, 64)).difference(box(-8, 0, 8, 40)).union(unary_union([box(-5.4, -14, -3.6, -1), box(3.6, -14, 5.4, -1)]))]).intersection(box(-20, -14, 20, 20)).difference(P(0, 0, 13.15, 64)).union(unary_union([Polygon([(-4.4, -13), (-1.9, -13), (-1.9, -26), (-3.6, -26)]), Polygon([(4.4, -13), (1.9, -13), (1.9, -26), (3.6, -26)])])), 8, .4)
    return wiele("koszyk|basket", m, 2) + wiele("klips|clip", k, 2), m + k.translate((40, 0, 0))


@dom(649, "Podest 20 x 10 cm na model 1:18 do 1:24. Napis wpiszesz w pliku (`T`).", "A 20 x 10 cm plinth for 1:18 to 1:24 models. Set the text in the source (`T`).", kam=(-65, 24), tyl=False, zmiany=LEKKI)
def podstawka_auto():
    T = "RS 1994"
    m = Manifold.batch_hull([fazowany(R(210, 110, 8), 0, 6, 1), prism(R(196, 96, 6), 19, 20)])
    m -= suma(klocek(-90, 90, y - .4, y + .4, 19.3, 30) for y in (-14, 14))
    kat = np.degrees(np.arctan2(14, 7))
    return [("podest|plinth", m - prism(zmiesc(T, 8, 120), -.8, 5).rotate((kat, 0, 0)).translate((0, -51.6, 12.6)))]


@dom(650, "Obrys auta 18 cm z hakiem na kluczyk. Na taśmę albo dwa wkręty.", "An 18 cm car outline with a hook for the key. Fix it with tape or two screws.", kam=(-70, 22), zmiany=ZM)
def kluczyk():
    g = gladko(Polygon([(-88, 6), (-88, 26), (-62, 32), (-40, 54), (22, 56), (48, 34), (84, 28), (90, 14), (88, 6)]).union(unary_union([P(-52, 6, 15), P(54, 6, 15)])), 3)
    ob = g.difference(g.buffer(-4)).union(unary_union([P(x, 6, 15).difference(P(x, 6, 8)) for x in (-52, 54)])).union(unary_union([LineString([(-34, 50), (-46, 34), (40, 34), (20, 51)]).buffer(1.6), box(-10, 34, -7, 54), box(-60, 8, 60, 12)]))
    m = prism(ob.intersection(g), 0, 4) + prism(P(0, 22, 13).union(box(-13, 10, 13, 20)), 0, 4)
    m += bok(gladko(unary_union([krzywa2([(16, 3), (14, 14), (22, 22), (30, 22 + 8)], 40).buffer(2.8), Polygon([(8, 3), (24, 3), (15, 13)])]), .8), -5, 5)
    return [("wieszak|holder", m - suma(walec(2.2, -1, 9, x, 22, n=24) for x in (-9, 9)))], (m - suma(walec(2.2, -1, 9, x, 22, n=24) for x in (-9, 9))).rotate((90, 0, 0))


# ---------- plecak i podroz ----------
@dom(651, "Karteczka 74 x 34 mm chowa się w środku, a klapkę odsuwasz. Telefonu i nazwiska nie widać z zewnątrz.", "A 74 x 34 mm card hides inside and the cover slides open. Your name and number can't be seen from outside.", kam=(-70, 42), tyl=False, zmiany=ZM)
def walizka_et():
    m, v = z_wiekiem(76, 36, 1.8, dno=1.4)
    m += prism(gladko(box(-52, -10, -38, 10), 3), 0, 5.4) - prism(affinity.translate(R(4, 12, 1.8), -46.6, 0), -1, 9)
    return [("etykieta|tag", m), ("klapka|cover", v)], m + v.translate((20, 0, 3.2))


@dom(652, "Cztery kable do 5 mm, każdy nawijasz w swoim torze. Płaskie, wchodzi do kieszeni.", "Four cables up to 5 mm, each in its own lane. Flat enough for a pocket.", kam=(-70, 42), tyl=False)
def kable_podroz():
    g = R(110, 92, 8).difference(unary_union([Polygon([(s * 60, y - 8), (s * 60, y + 8), (s * 36, y + 6.4), (s * 36, y - 6.4)]) for s in (-1, 1) for y in (-33, -11, 11, 33)]))
    m = profil(gladko(g, 1.4), 5, 1.2)
    return [("nawijak|wrap", m)]


@dom(653, "Trzy komory 27 x 34 mm z wysuwanym wiekiem, wysokość 1,6 cm. Leki trzymaj z dala od małych dzieci.", "Three 27 x 34 mm compartments with a sliding lid, 1.6 cm high. Keep medicines away from small children.", kam=(-60, 36), tyl=False)
def leki():
    m, v = z_wiekiem(86, 34, 11)
    m += suma(klocek(-14.3 + 28.6 * i - .6, -14.3 + 28.6 * i + .6, -17.5, 17.5, 1, 11) for i in (0, 1))
    return [("pudelko|box", m), ("wieko|lid", v)], m + v.translate((30, 0, 12.4))


@dom(654, "Uniwersalny korek 36-44 mm, dwa haczyki na sznurek i sześć przelotek z zaciskiem.", "A universal 36 to 44 mm plug, two line hooks and six cord clips.", kam=(-60, 32), tyl=False, zmiany=ZM)
def pranie():
    k = obrot([(0, 0), (17, 0), (18, 1), (22.4, 18), (24, 20), (0, 20)], 96) + bok(P(0, 23, 8).union(box(-8, 18, 8, 23)).difference(P(0, 24, 4)), -2.4, 2.4)
    h = profil(gladko(unary_union([krzywa2([(-12, 10), (-10, 20), (0, 24), (11, 18), (10, 6), (0, -2), (0, -16)], 60).buffer(3), P(0, -20, 7)]), .5).difference(P(0, -20, 3)), 7, 1)
    p = profil(gladko(R(22, 14, 5), .5).difference(unary_union([P(-4.6, 0, 2.4), P(4.6, 0, 2.4), box(-4.6, -.8, 4.6, .8)])), 7, 1)
    return [("korek|plug", k)] + wiele("haczyk|hook", h, 2) + wiele("zacisk|cord_clip", p, 6), k + h.translate((44, 0, 0)) + h.translate((76, 0, 0)) + suma(p.translate((44 + 28 * (i % 3), 34 + 20 * (i // 3), 0)) for i in range(6))


@dom(655, "Paszport i bilet stoją oparte, a z przodu jest miejsce na kartę do pokoju.", "Your passport and ticket lean back, with a slot for the room card in front.", kam=(-60, 26))
def paszport():
    g = gladko(unary_union([box(-32, 0, 46, 4), Polygon([(-32, 0), (-27.6, 0), (-22, 24), (-26, 24)]), Polygon([(-20.4, 0), (-16, 0), (-6, 42), (-10, 42)]), Polygon([(4, 0), (8.4, 0), (28, 82), (24, 82)]), Polygon([(36, 0), (46, 0), (20, 52), (18, 44)])]), 1)
    m = prism(g, 0, 96)
    return [("stojak|stand", m)], stoi(m, -48)


@dom(656, "Krążek leży na blacie, a hak zwisa pod nim. Do około 4 kg, na wydruku jeszcze niesprawdzone.", "The disc sits on the tabletop and the hook hangs below. Up to about 4 kg, not yet tested on a real print.", kam=(-55, 28), tyl=False, zmiany={**TYL, "wall_loops": "8", "sparse_infill_density": "40%"})
def stolik_hak():
    d = fazowany(P(0, 0, 21, 96), 0, 5.4, 1) - klocek(-10.15, 10.15, -7.15, 7.15, 1.8, 9)
    g2 = krzywa2([(0, 9), (30, 9), (45, 0), (45, -40), (32, -60), (8, -70), (-14, -62), (-20, -46)], 120).buffer(4.6).union(box(-10, 0, 10, 13.6))
    m = profil(g2, 14, 2)
    return [("hak|hook", m), ("krazek|disc", d)], m.transform(XZ).translate((0, 7, 0)) + d.translate((0, 0, -1.8))


@dom(657, "Dwa ramiona i hak: rozkłada się na 38 cm i składa na 20 cm. Śruba M4 x 20 z nakrętką. PETG.", "Two arms and a hook: 38 cm open and 20 cm folded. An M4 x 20 bolt and nut. PETG.", kam=(-72, 20), tyl=False, zmiany=MOC)
def wieszak_skl():
    a = gladko(krzywa2([(0, 0), (60, -8), (130, -34), (186, -62)], 80).buffer(8).union(P(0, 0, 12)), 1)
    r = fazowany(a.difference(P(0, 0, 2.15)), 0, 6, 1.4)
    h = gladko(unary_union([P(0, 0, 12), box(-6, 0, 6, 34), krzywa2([(0, 32), (0, 40), (12, 50), (12, 66), (-4, 74), (-18, 64)], 70).buffer(4)]), 1).difference(P(0, 0, 2.15))
    h = fazowany(h, 0, 6, 1.4)
    return wiele("ramie|arm", r, 2) + [("hak|hook", h)], r.transform(XZ) + r.mirror((1, 0, 0)).transform(XZ).translate((0, 6.2, 0)) + h.transform(XZ).translate((0, -6.2, 0))


@dom(658, "Na stolik do 22 mm (`T`), telefon do 12 mm z etui. Klips wchodzi na krawędź zamkniętego stolika.", "For a tray up to 22 mm thick (`T`) and phones up to 12 mm with a case. It hooks over the edge of the closed tray.", kam=(-52, 24), zmiany=ZM)
def samolot():
    T = 22.0
    g = unary_union([box(0, 0, 4, 66), box(0, 62, T + 8, 66), box(T + 4, 30, T + 8, 66), box(-16, 0, 4, 4), box(-16, 0, -12.6, 13), P(T + 4.2, 32, 1.2)])
    m = profil(gladko(g, .6), 60, 1)
    return [("uchwyt|clip", m)], stoi(m, -30)


@dom(659, "Na kostkę do 9 x 6 cm. Dolna część ma żeberka i otwory, górna się wciska.", "For a bar up to 9 x 6 cm. The lower half has ribs and holes, the upper half presses on.", kam=(-60, 32), tyl=False)
def mydlo():
    g = R(104, 74, 14)
    a = fazowany(g, 0, 26, 1).trim_by_plane((0, 0, -1), -20) - prism(g.buffer(-1.8, 16), 1.8, 60) + prism(g.buffer(-2.0, 16).difference(g.buffer(-3.4, 16)), 1.7, 25)
    a += suma(klocek(-46, 46, y - 1, y + 1, 1.7, 5) for y in (-22, -11, 0, 11, 22)) - suma(walec(2, -1, 9, x, y, n=16) for x in range(-40, 41, 16) for y in (-16.5, -5.5, 5.5, 16.5))
    b = fazowany(g, 0, 26, 1).trim_by_plane((0, 0, -1), -20) - prism(g.buffer(-1.8, 16), 1.8, 60)
    return [("dol|bottom", a), ("gora|top", b)], a + b.rotate((180, 0, 0)).translate((0, 0, 40.2))


@dom(660, "Pod zakrętkę 28 mm (`D`): krążek dociska się gwintem i zatyka otwór. Sześć sztuk.", "Goes under a 28 mm cap (`D`): the thread presses the disc over the opening. You get six.", kam=(-65, 42), tyl=False)
def szampon():
    D = 23.4
    m = walec(D / 2, 0, 1.0, n=64) + obrot([(5.6, .9), (8.6, .9), (8.2, 3.4), (5.8, 3.4)], 64)
    return wiele("krazek|disc", m, 6), rowno([m] * 6, 30, 3)


@dom(661, "Szpulka z nitką, igła pod wieczkiem na magnesie 8 x 3 mm i dwa guziki.", "A thread reel, a needle held by an 8 x 3 mm magnet under the lid, and two buttons.", kam=(-60, 28), tyl=False, zmiany=ZM)
def szycie():
    f = P(.7, 0, 15.4, 64)
    a = fazowany(P(0, 0, 19, 64), 0, 34, 1) + skret(f, 8, 360 * 8 / 3.2, co=.25).translate((0, 0, 33.9)) - walec(13.4, 2, 60, n=64)
    b = fazowany(fala(19, .5, 20), 0, 13, 1) - skret(f.buffer(.36), 10, 360 * 10 / 3.2, co=.25).translate((0, 0, 4.4)) - walec(4.1, 1.4, 5, n=32)
    s_ = obrot([(0, 0), (12.6, 0), (12.6, 1.6), (5, 6), (5, 26), (12.6, 31.4), (12.6, 33), (0, 33)], 48) - walec(2.4, -1, 60) - klocek(9.4, 20, -.5, .5, 30, 40)
    g = P(0, 0, 7.5).difference(unary_union([P(x, y, .9, 12) for x in (-1.6, 1.6) for y in (-1.6, 1.6)]))
    return [("pojemnik|case", a), ("wieczko|lid", b), ("szpulka|reel", s_)] + wiele("guzik|button", profil(g, 2.4, .4), 2), a + b.rotate((180, 0, 0)).translate((0, 0, 47.4)) + s_.translate((50, 0, 0))


@dom(662, "Do 31 dni. Codziennie rano przesuwasz strzałkę o jeden.", "Up to 31 days. Move the arrow by one every morning.", kam=(-75, 48), tyl=False)
def dni():
    t, d = obrotowe(15, 4.0)
    m = fazowany(gladko(P(0, 0, 36, 96).union(box(-8, 0, 8, 46)), 2), 0, 4, .5) - d - walec(3, -1, 9, 0, 40)
    m -= suma(prism(affinity.translate(zmiesc(str(i + 1), 5, 5.6), (30.4 if i % 2 else 22.6) * np.sin(2 * np.pi * i / 31), (30.4 if i % 2 else 22.6) * np.cos(2 * np.pi * i / 31)), 3.4, 9) for i in range(31))
    t -= prism(Polygon([(-3, -10), (3, -10), (2, 4), (5, 4), (0, 13.4), (-5, 4), (-2, 4)]), 3.2, 9)
    return [("tarcza|dial", m + t, 2)]


@dom(663, "Długość 6 cm, sprężynujące ramię wydrukowane razem z resztą. PETG. Do kluczy i butelki do 1 kg, nigdy do wspinania ani zabezpieczania ludzi.", "6 cm long with a printed spring gate. PETG. For keys and bottles up to 1 kg, never for climbing or holding people.", kam=(-72, 42), tyl=False, zmiany={**TYL, "wall_loops": "6", "sparse_infill_density": "40%"})
def karabin():
    ob = R(60, 32, 14).difference(R(48, 20, 8.6))
    g = ob.difference(Polygon([(-16, 4), (18, 4), (18, 30), (-16, 30)]))
    br = unary_union([LineString([(-18, 13), (15.5, 13)]).buffer(1.7, cap_style=2), Polygon([(13, 11.3), (17, 11.3), (19.6, 9), (21.6, 10.4), (17.4, 14.7), (13, 14.7)])])
    g = gladko(g, .5).union(br.difference(Polygon([(17.2, 20), (30, 20), (30, 8.4), (20.4, 10.0), (17.2, 13.4)]).buffer(0)))
    return wiele("karabinczyk|carabiner", profil(g.buffer(0), 6, .8), 3), rowno([profil(g.buffer(0), 6, .8)] * 3, 70, 3)


@dom(664, "Na dwie taśmy 25 mm (`W`): klamry wchodzą na szelki, a środkowa taśma 20 mm łączy je na klatce. PETG.", "For two 25 mm straps (`W`): the buckles slide onto the straps and a 20 mm webbing joins them across the chest. PETG.", kam=(-65, 42), tyl=False, zmiany=MOC)
def szelki():
    W = 25.6
    g = R(W + 9, 46, 5).difference(unary_union([box(-W / 2, y - 2, W / 2, y + 2) for y in (-15, -6)])).difference(box(W / 2 - 2, -13.1, W / 2 + 12, -7.9)).difference(box(-10.6, 10, 10.6, 14))
    m = profil(gladko(g, .5), 4.4, .8)
    return wiele("klamra|buckle", m, 2), m + m.mirror((1, 0, 0)).translate((60, 0, 0))


@dom(665, "Odcinki po 23 cm, średnica 7 cm w środku, łączone na wcisk, i dwa denka. Na plakat A2 drukujesz plik dwa razy.", "23 cm sections, 7 cm inside, push together, with two caps. For an A2 poster print the file twice.", kam=(-60, 14), tyl=False)
def tubus():
    r = 35.0
    m = obrot([(r, 0), (r + 1.8, 0), (r + 1.8, 210), (r + 3.8, 213), (r + 3.8, 232), (r + 2.1, 232), (r + 2.0, 213.6), (r, 211)], 128)
    c = obrot([(0, 0), (r + 3.8, 0), (r + 3.8, 2), (r + 1.65, 2), (r + 1.6, 16), (r - .2, 16), (r - .2, 2), (0, 2)], 128)
    c2 = obrot([(0, 0), (r + 3.8, 0), (r + 3.8, 18), (r + 2.05, 18), (r + 1.95, 2), (0, 2)], 128)
    return [("rura|tube", m), ("denko_gora|top_cap", c), ("denko_dol|bottom_cap", c2)], c2 + m.translate((0, 0, 2)) + c.rotate((180, 0, 0)).translate((0, 0, 236))


@dom(666, "Twarde etui 16 x 6,5 x 4 cm, dwie połówki z zawiasem na pręt i zatrzaskiem. Do środka wklej kawałek filcu.", "A hard 16 x 6.5 x 4 cm case: two halves with a rod hinge and a snap. Line it with a bit of felt.", kam=(-58, 28), tyl=False, zmiany=ZM)
def etui_ok():
    g = R(164, 66, 20)
    h = 21.0
    b = Manifold.batch_hull([prism(g.buffer(-5), 0, .1), prism(g, 6, h)]) - Manifold.batch_hull([prism(g.buffer(-6.6), 1.8, 1.9), prism(g.buffer(-1.9), 7, h + 1)])
    yo = 33 + 3.6
    u = P(yo, h, 3.6, 24).union(Polygon([(32, h - 12), (32, h), (yo, h), (yo + 3, h - 2)])).intersection(box(0, 0, 99, h + 9)).difference(P(yo, h, 1.75, 16))
    n = lambda X: suma(bok(u, x, x + 11.4) for x in X)
    a = b + n((-60, -36, 24.6, 48.6)) - klocek(-9, 9, -40, -31, h - 6.5, h - 4.5)
    zat = bok(gladko(unary_union([box(-36.0, h - 9, -33.0, h + 6.6), Polygon([(-36, h - 9), (-32, h - 13), (-32, h), (-36, h)]), Polygon([(-33.2, h + 6.4), (-31.8, h + 5.4), (-33.2, h + 4.2)])]), .2), -8, 8)
    c = b + n((-48.2, -24.2, 12.8, 36.8))
    c += zat
    p = bok(affinity.translate(P(0, 0, 1.55, 24).intersection(box(-9, -1.2, 9, 9)), 0, 1.2), -62, 62)
    wid = a + c.mirror((1, 0, 0)).rotate((180, 0, 0)).mirror((0, 1, 0)).translate((0, 0, 2 * h)) + p.translate((0, yo, h - 1.2))
    return [("dol|bottom", a), ("gora|top", c), ("pret|rod", p)], wid


@dom(667, "Na szelkę do 45 mm. Słuchawki wciskasz w dwa gniazda, kabel owijasz dookoła. Dwie sztuki.", "For straps up to 45 mm. Push the earbuds into the two seats and wrap the cable around. You get two.", kam=(-68, 42), tyl=False)
def sluch_szelka():
    g = gladko(R(58, 40, 9), .6).difference(unary_union([box(-23, 9, 23, 12), box(-23, -12, 23, -9)]))
    m = profil(g, 3, .6) + suma(walec(9, 2.9, 9, s * 13, 0, n=48) - walec(7.1, 2, 20, s * 13, 0, n=48) - klocek(s * 13 - 2.4, s * 13 + 2.4, -20, 0, 3, 20) for s in (-1, 1))
    return wiele("uchwyt|holder", m, 2), m + m.translate((74, 0, 0))


@dom(668, "Kot 6 cm z walizką, oczko na karabińczyk.", "A 6 cm cat with a suitcase and an eye for a carabiner.", kam=(-75, 40), tyl=False, zmiany=ZM)
def kot_podroz():
    k = _kot(58)
    w = affinity.translate(R(24, 17, 3), 34, 9).union(affinity.translate(R(11, 7, 3).difference(R(6.4, 3.4, 1)), 34, 19)).union(box(12, 2, 26, 6))
    g = gladko(k.union(w), .5).union(P(-6, 62 - 14, 5.4)).union(box(-6, 40, 4, 48)).difference(P(-6, 48, 2.6))
    m = profil(g, 5, .8)
    m -= prism(unary_union([box(28, 3, 29.4, 15), box(38.6, 3, 40, 15), LineString([(4, 44), (7, 42.6), (10, 44)]).buffer(.5), LineString([(12, 44), (15, 42.6), (18, 44)]).buffer(.5)]), 4.3, 9)
    return [("zawieszka|charm", m)]


@dom(669, "Uproszczone kontynenty na mapie 24 x 13 cm, w kropkach co 6 mm: w każdą wchodzi pinezka z druku. Dwadzieścia pinezek.", "Simplified continents on a 24 x 13 cm map of dots 6 mm apart, each with room for a printed pin. Twenty pins.", kam=(-78, 46), tyl=False)
def mapa():
    M = ["....................................", "..######..###......#.....####.......", ".########.###...########.########...", "..#######..#...###################..", "...######.....##.################...", "....#####......####.############....", ".....###.......######.########.#....", "......##......########.####.##......", ".......###....########..##..#.#.....", ".......#####...#######...#...##.....", "........#####...#####........####...", "........####....####.#......######..", "........###......###.#......######..", "........###......##.........####.#..", "........##.......................#..", ".........#.........................."]
    pt = [(-114 + 6.5 * c, 50 - 6.5 * r) for r, w in enumerate(M) for c, z in enumerate(w) if z == "#"]
    m = fazowany(R(240, 116, 8), 0, 3, .5) + suma(walec(2.7, 2.9, 4.6, x, y, n=16) for x, y in pt) - suma(walec(1.05, 1.2, 9, x, y, n=10) for x, y in pt)
    p = walec(3.6, 0, 3, r2=2.6, n=24) + walec(.95, 2.9, 7, n=12)
    return [("mapa|map", m)] + wiele("pinezka|pin", p, 20), m + suma(p.rotate((180, 0, 0)).translate((pt[i][0], pt[i][1], 8.4)) for i in (30, 77, 120, 160, 190))


@dom(670, "Dwanaście gniazd na monety do 27 mm, z wysuwanym wiekiem.", "Twelve seats for coins up to 27 mm, with a sliding lid.", kam=(-65, 40), tyl=False)
def monety():
    m, v = z_wiekiem(124, 94, 6)
    m += prism(box(-62.5, -47.5, 62.5, 47.5).difference(unary_union([P(-46 + 30.6 * i, -30.6 + 30.6 * j, 13.8) for i in range(4) for j in range(3)])), 1, 5)
    return [("pudelko|box", m), ("wieko|lid", v)], m + v.translate((60, 0, 7.4))


@dom(671, "Róg i cztery listwy składasz w kątownik 44 x 24 cm z podziałką co 5 cm. Limity linii się zmieniają, więc sprawdź swój bilet.", "A corner and four bars make a 44 x 24 cm angle with marks every 5 cm. Airline limits change, so check your ticket.", kam=(-60, 30), tyl=False, zmiany=ZM)
def bagaz():
    def l(L, dziob):
        g = box(0, 0, L, 16).difference(Polygon([(-.1, 4.4), (9, 2.6), (9, 13.4), (-.1, 11.6)])).union(Polygon([(L - .1, 4.6), (L + 8.6, 2.9), (L + 8.6, 13.1), (L - .1, 11.4)]) if dziob else Polygon())
        m = fazowany(g, 0, 5, .5)
        return m - suma(klocek(50 * i - .5, 50 * i + .5, 8, 20, 4.2, 9) for i in range(1, int(L // 50) + 1))
    a, b = l(200, True), l(200, False)
    r = fazowany(box(0, 0, 40, 16).union(box(0, 0, 16, 40)).union(Polygon([(39.9, 4.6), (48.6, 2.9), (48.6, 13.1), (39.9, 11.4)])).union(Polygon([(4.6, 39.9), (2.9, 48.6), (13.1, 48.6), (11.4, 39.9)])), 0, 5, .5)
    return [("rog|corner", r)] + wiele("srodek|middle", a, 1) + wiele("koniec|end", b, 3), r + a.translate((40, 0, 0)) + b.translate((240, 0, 0)) + b.rotate((0, 0, 90)).translate((16, 40, 0))


@dom(672, "Tabliczka 5 x 3 cm. Napis z podpowiedzią wpiszesz w pliku (`T`). Nigdy nie pisz na niej samego kodu.", "A 5 x 3 cm tag. Set your hint in the source (`T`). Never write the code itself.", kam=(-78, 46), tyl=False, zmiany=ZM)
def klodka(en=False):
    T = ("DAD'S CAR", "+ FLOOR") if en else ("AUTO TATY", "+ PIĘTRO")
    m = profil(R(56, 32, 6).union(P(-32, 0, 7)).difference(P(-33, 0, 3)), 3, .5)
    return [("tabliczka|tag", m - prism(affinity.translate(zmiesc(T[0], 7, 44), 2, 6).union(affinity.translate(zmiesc(T[1], 7, 44), 2, -6)), 2.2, 9))]


@dom(673, "Na szyjkę butelki PET pod kołnierzem (28-33 mm) i karabińczyk. Dwie sztuki, PETG.", "Fits around the neck of a PET bottle under the collar (28 to 33 mm) and takes a carabiner. You get two, PETG.", kam=(-68, 42), tyl=False, zmiany=MOC)
def butelka():
    g = P(0, 0, 19.4).difference(P(0, 0, 14.2)).difference(Polygon([(0, 0), (-40, 14), (-40, -14)])).union(P(25, 0, 8)).difference(P(26, 0, 4.4)).difference(P(0, 0, 14.2))
    m = profil(gladko(g, .8), 5, 1)
    return wiele("obrecz|ring", m, 2), m + m.translate((60, 0, 0))


@dom(674, "Dwa suwaki 2,6 cm: nasuwasz na zapięcie worka i ciągniesz, a szczęki dociskają je równo.", "Two 2.6 cm sliders: put one over the seal and pull, and the jaws press it evenly.", kam=(-60, 32), tyl=False, zmiany=ZM)
def suwak():
    k = unary_union([box(-13, 0, 13, 3.4), Polygon([(-13, 0), (-9, 0), (-1.0, 18), (-1.0, 26), (-5, 26), (-13, 6)]), Polygon([(13, 0), (9, 0), (1.0, 18), (1.0, 26), (5, 26), (13, 6)])])
    m = prism(gladko(k, .4), 0, 26)
    return wiele("suwak|slider", m, 2), m.transform(XZ) + m.transform(XZ).translate((50, 0, 0))


@dom(675, "Plansza 5 cm: w każdym polu suwak ma trzy położenia, kółko, puste i krzyżyk. Suwaki drukują się na miejscu.", "A 5 cm board: every field has a slider with three positions, nought, empty and cross. The sliders print in place.", kam=(-72, 46), tyl=False)
def krzyzyk():
    m = fazowany(gladko(R(64, 60, 6).union(P(0, 34, 8)), 1), 0, 5, .5) - walec(3, -1, 9, 0, 35)
    su = Manifold()
    for i in range(9):
        x, y = -20 + 20 * (i % 3), 19 - 18.4 * (i // 3)
        m -= bok(affinity.translate(_s(.4), y - 3, 0).union(box(y - 3 - 3.9, -1, y - 3 + 3.9, .01)), x - 8, x + 8)
        su += bok(affinity.translate(_s(0), y - 3, 0), x - 2.6, x + 2.6) + klocek(x - .6, x + .6, y - 4.4, y - 1.6, 4.9, 6)
        m -= prism(P(x - 5.4, y + 4, 1.9).difference(P(x - 5.4, y + 4, 1.0)).union(unary_union([przes(box(-2, -.45, 2, .45), x + 5.4, y + 4, k) for k in (45, -45)])), 4.4, 9)
    return [("plansza|board", m + su, 10)]


def _s(c):
    return Polygon([(-3.5 - c, 0), (3.5 + c, 0), (2.0 + c, 5), (-2.0 - c, 5)])
