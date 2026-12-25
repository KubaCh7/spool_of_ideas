"""21-30: rzeczy na tablice IKEA SKADIS (otwory 5 x 15 mm, co 40 mm). Zaczep taki sam jak w hakach na pudelka."""
from pudelka_skadis import HAK, SZYJA, gladko as gl, zab
from .wspolne import *  # noqa: F403

DNO, SZ, PLECY = 4.0, 22.0, 8.0        # spod plecow, wysokosc szyjki nad zerem, grubosc plecow


def haczyk():
    """Zaczep wkladany w plecy od spodu, bez kleju. Drukowany na plask."""
    g = zab(0).union(box(-1, 0, 6.1, SZYJA)).union(Polygon([(2.7, 0), (6.1, 0), (6.1, 15), (5.3, 16), (3.5, 16), (2.7, 15)]))
    return prism(g, 0, HAK)


HAKI = [("zaczep_1|hook_1", haczyk()), ("zaczep_2|hook_2", haczyk())]


def plecy(w, h=42.0):
    """Plyta przy tablicy: x wzdluz, y od 0 do PLECY, z od -DNO."""
    return przod(box(-w / 2, -DNO, w / 2, h).buffer(-5).buffer(5).union(box(-w / 2, -DNO, w / 2, 18)), 0, PLECY)


def kieszenie(m, xs=(-20, 20)):
    for x in xs:
        s = HAK / 2
        m -= klocek(x - s - .2, x + s + .2, -1, 2.6, -DNO - 1, SZ + SZYJA + .2)
        m -= klocek(x - s - .2, x + s + .2, 2.6, 6.4, -DNO - 1, 14)
        m -= klocek(x - s - .075, x + s + .075, 2.6, 6.4, 13, SZ + 16.6)
    return m


def zmontowane(m, xs=(-20, 20)):
    h = haczyk().transform(np.array([[0, 0, 1, -HAK / 2], [1, 0, 0, 0], [0, 1, 0, SZ]], float))
    return m + suma(h.translate((x, 0, 0)) for x in xs)


UZ = ("Wciśnij oba zaczepy w plecy od spodu, włóż je w otwory tablicy i opuść w dół.", "Push both hooks into the back from below, put them into the pegboard holes and lower the part.")


@projekt(21, "kuweta-na-drobiazgi", "pegboard-bin", 20, kam=(60, 28), uz=UZ)
def kuweta():
    w, g = 84, 54
    m = plecy(w) + (prism(box(-w / 2, 2, w / 2, PLECY + g).buffer(-5).buffer(5), -DNO, 34) - prism(box(-w / 2, 2, w / 2, PLECY + g).buffer(-6.3).buffer(5), -DNO + 1.2, 40) - klocek(-60, 60, 0, PLECY, 0, 50))
    m = m ^ bok(Polygon([(-1, -9), (90, -9), (90, 20), (56, 20), (30, 34), (8.01, 34), (8.01, 50), (-1, 50)]), -60, 60)
    m = kieszenie(m)
    return [("kuweta|bin", m)] + HAKI, zmontowane(m)


@projekt(22, "uchwyt-na-nozyczki", "pegboard-scissors-holder", 20, kam=(60, 30),
         uz=(UZ[0] + " Szczelina 40 x 11 mm, ostrze wkładasz z góry.", UZ[1] + " The slot is 40 x 11 mm, the blades go in from the top."))
def nozyczki():
    b = box(-32, 2, 32, 34).buffer(-6).buffer(6).union(box(-32, 0, 32, 8))
    m = plecy(64) + prism(b.difference(affinity.translate(R(40, 11, 5), 0, 20)), -DNO, 12)
    m = kieszenie(m)
    return [("uchwyt|holder", m)] + HAKI, zmontowane(m)


@projekt(23, "uchwyt-na-miarke", "pegboard-tape-measure-holder", 20, kam=(60, 28),
         uz=(UZ[0] + " Klips miarki wsuwasz z góry na przednią ściankę.", UZ[1] + " The belt clip of the tape measure slides over the front wall from above."))
def miarka_h():
    p = Polygon([(7, -DNO), (20.2, -DNO), (20.2, 32), (19, 34), (17.6, 32), (17.6, 1), (15, -1), (7, -1)])
    m = plecy(60) + bok(gladko(p, .3), -21, 21)
    m = m ^ (przod(box(-21, -DNO, 21, 34).buffer(-5).buffer(5).union(box(-30, -DNO, 30, 8)), 8.01, 60) + klocek(-90, 90, -1, 8.02, -9, 90))
    m = kieszenie(m)
    return [("uchwyt|holder", m)] + HAKI, zmontowane(m)


@projekt(24, "listwa-na-breloki", "pegboard-keychain-rail", 20, kam=(62, 26), uz=UZ)
def breloki():
    m = plecy(172, 40)
    for i in range(8):
        x = -73.5 + 21 * i
        k = walec(2.9, -3, 22, n=32) + Manifold.sphere(3.7, 32).translate((0, 0, 22))
        m += (k.rotate((-45, 0, 0)).translate((x, 7, 4))).trim_by_plane((0, 1, 0), 3)
    m -= przod(siatka(box(-80, 26, 80, 36), 9, 2.4, .8, 1).difference(unary_union([box(x - 6, 0, x + 6, 60) for x in (-60, -20, 20, 60)])), -1, 9)
    m = kieszenie(m, (-60, -20, 20, 60))
    return [("listwa|rail", m)] + HAKI, zmontowane(m, (-60, 60))


@projekt(25, "uchwyt-na-czolowke", "pegboard-headlamp-holder", 20, kam=(58, 24),
         uz=(UZ[0] + " Pasek zakładasz na okrągłe siodło, próg nie daje mu się zsunąć.", UZ[1] + " The strap goes over the round saddle and the lip stops it from sliding off."))
def czolowka():
    kr = P(0, 4, 30, 96)
    pr = Polygon([(7, -26), (9, -26), (46, 11), (46, 40), (41, 40), (41, 34), (7, 34)])
    m = bok(pr, -40, 40) ^ (przod(kr, 0, 41) + przod(P(0, 4, 34, 96), 41, 50))
    m -= przod(Polygon([(-18, -40), (18, -40), (18, 5), (0, 24), (-18, 5)]), 11, 60)
    m = plecy(62) + m.trim_by_plane((0, 0, 1), -DNO)
    m = kieszenie(m)
    return [("uchwyt|holder", m)] + HAKI, zmontowane(m)


@projekt(26, "walek-na-tasmy", "pegboard-tape-roller", 20, zmiany={**TYL, "wall_loops": "3"}, osobne={"walek|rod": BRIM}, kam=(58, 24),
         uz=("Ramiona wieszasz w tym samym rzędzie, 120 mm od siebie. Wałek kładziesz w wycięcia, a listwę z ząbkami wciskasz w szczeliny z przodu. Rolki z otworem od 20 mm.", "Hang the arms in the same row, 120 mm apart. Lay the rod in the notches and press the toothed strip into the slots at the front. For rolls with a hole of 20 mm or more."))
def walek():
    p = Polygon([(0, -16), (8, -16), (70, 16), (70, 30), (60, 30), (40, 30), (24, 30), (5, 26), (5, 30), (0, 30)])
    p = gladko(p, 1).difference(P(34, 24, 7.4)).difference(box(26.6, 24, 41.4, 60)).difference(box(63, 21, 65.7, 60)).difference(gladko(Polygon([(7, -6), (7, 16), (22, 16), (40, 11.5), (50, 12)]), 1))
    a = prism(p, 0, 6) + prism(zab(SZ - 1.5), 0, HAK)
    r = walec(9.4, 0, 137)
    for z in (4, 125.6):
        r -= obrot([(6.9, z), (12, z - 2.6), (12, z + 9.9), (6.9, z + 7.4)], 64)
    zeb = [(x, 0) for x in (-66, 66)] + [(66, 11)] + [q for i in range(44) for q in ((66 - 3 * i, 11), (64.5 - 3 * i, 13.4))] + [(-66, 11)]
    l = prism(Polygon(zeb).buffer(0).difference(unary_union([box(x - 3.15, -1, x + 3.15, 5) for x in (-60, 60)])), 0, 2.4)
    A = np.array([[0, 0, 1, -3], [1, 0, 0, 0], [0, 1, 0, 0]], float)
    wid = suma([a.transform(A).translate((x, 0, 0)) for x in (-60, 60)] + [r.rotate((0, 90, 0)).translate((-68.5, 34, 24)), l.rotate((90, 0, 0)).translate((0, 65.5, 26))])
    return [("ramie_1|arm_1", a), ("ramie_2|arm_2", a), ("walek|rod", r), ("listwa_z_zabkami|toothed_strip", l)], wid


@projekt(27, "polka-na-model-auta", "pegboard-model-car-shelf", 20, kam=(60, 22),
         uz=("Ramiona wieszasz 80 mm od siebie, a płytę wciskasz na ich ząbki. Mieści auto do 160 x 80 mm i pochyla je o 12 stopni.", "Hang the arms 80 mm apart and press the plate onto their tabs. Fits a car up to 160 x 80 mm and tilts it by 12 degrees."))
def polka_auto():
    t = np.tan(np.radians(-12))
    y1 = 88
    g = Polygon([(0, -44), (5, -44), (y1, y1 * t - 6), (y1, y1 * t), (0, 0)]).union(box(0, -44, 5, 30))
    g = g.difference(gladko(Polygon([(9, -30), (9, -6), (66, 66 * t - 5.2)]), 1.2))
    for y in (16, 66):
        g = g.union(affinity.rotate(affinity.translate(box(-6, -1, 6, 3.2), y, y * t), -12, origin=(y, y * t)))
    a = prism(gladko(g, .4), 0, 6) + prism(zab(SZ), 0, HAK)
    b = R(164, 86, 6)
    pl = prism(b.difference(siatka(b, 16, 3, 1.1, 7).difference(unary_union([box(x - 8, -50, x + 8, 50) for x in (-40, 40)]))), 0, 2.4)
    pl += prism(box(-60, -43, 60, -40.6), 0, 7)
    pl -= suma(klocek(x - 3.1, x + 3.1, y - 6.15, y + 6.15, -1, 9) for x in (-40, 40) for y in (-25, 25))
    A = np.array([[0, 0, 1, -3], [1, 0, 0, 0], [0, 1, 0, 0]], float)
    wid = suma(a.transform(A).translate((x, 0, 0)) for x in (-40, 40)) + pl.rotate((0, 0, 180)).translate((0, 41, 0)).rotate((-12, 0, 0))
    return [("ramie_1|arm_1", a), ("ramie_2|arm_2", a), ("plyta|plate", pl)], wid


@projekt(28, "obrecz-na-doniczke", "pegboard-plant-ring", 20, zmiany={**TYL, "wall_loops": "4"}, kam=(60, 26),
         uz=("Obręcz ma 100 mm w środku. Wciśnij ramię w gniazdo i powieś. Na lekką doniczkę, do około pół kilo, na wydruku jeszcze niesprawdzone.", "The ring is 100 mm inside. Press the arm into the socket and hang it. For a light pot, up to about half a kilo, not yet tested on a real print."))
def obrecz():
    o = P(0, 0, 55, 128).union(box(-9, 48, 9, 76).buffer(-2).buffer(2)).difference(P(0, 0, 50, 128))
    o = fazowany(o, 0, 16, .8) - klocek(-3.1, 3.1, 58, 90, 3, 30)
    a = gladko(Polygon([(0, -34), (6, -34), (17, -4), (17, 0), (35.5, 0), (35.5, 13), (6, 13), (6, 30), (0, 30)]), .5)
    a = prism(a, 0, 6) + prism(zab(SZ), 0, HAK)
    A = np.array([[0, 0, 1, -3], [1, 0, 0, 0], [0, 1, 0, 0]], float)
    return [("obrecz|ring", o), ("ramie|arm", a)], a.transform(A) + o.rotate((0, 0, 180)).translate((0, 94, -3))


@projekt(29, "hak-na-sluchawki", "pegboard-headphone-hook", 20, kam=(120, 30),
         uz=("Jedna część, drukowana na płask. Ząb w otwór, opuść w dół, pałąk na siodło.", "One part, printed flat. Tooth into the hole, lower it, headband on the saddle."))
def sluchawki():
    g = Polygon([(0, -34), (5, -34), (60, 2), (62, 14), (57, 14), (54, 8), (30, 4), (8, 8), (5, 14), (5, 30), (0, 30)])
    g = gladko(g, 1.2).difference(gladko(Polygon([(9, -22), (9, 1), (30, -3), (40, -2.4)]), 1.2))
    m = fazowany(g, 0, 26, .9)
    A = np.array([[0, 0, 1, 0], [1, 0, 0, 0], [0, 1, 0, 0]], float)
    m += prism(zab(SZ), 0, HAK)
    return [("hak|hook", m)], m.transform(A)


@projekt(30, "literki-do-tablicy", "pegboard-letters", 20, kam=(-90, 55), tyl=False,
         uz=("Alfabet A-Z i serce. Każda płytka ma z tyłu rozcięty kołek, który wciskasz w otwór tablicy. Drukuj tylko te litery, których potrzebujesz: resztę usuń ze stołu w Bambu Studio.", "The alphabet A-Z and a heart. Every tile has a split peg at the back that presses into a pegboard hole. Print only the letters you need: delete the rest from the plate in Bambu Studio."))
def literki():
    out = []
    for z in "ABCDEFGHIJKLMNOPQRSTUVWXYZ♥":
        t = affinity.translate(napis(z, 12), 0, -6) if z != "♥" else symbol(z, 13.5).difference(symbol(z, 13.5).buffer(-1.7))
        t = affinity.scale(t, min(1, 14.4 / (t.bounds[2] - t.bounds[0])), 1, origin=(0, 0))
        m = fazowany(R(18, 26, 3), 0, 2.4, .4) - prism(affinity.scale(t, -1, 1, origin=(0, 0)), -1, .6)
        k = LineString([(0, -4.7), (0, 4.7)]).buffer(2.38, 16)
        m += prism(k, 2.3, 8.2) + prism(LineString([(0, -4.7), (0, 4.7)]).buffer(2.6, 16), 7.6, 8.6) + prism(k.buffer(-.4), 8.6, 9)
        m -= klocek(-.6, .6, -9, 9, 3.4, 12)
        n = "serce|heart" if z == "♥" else f"{z}|{z}"
        out.append((n, m))
    wid = suma(m.rotate((0, 180, 0)).translate((22 * (i % 7), -31 * (i // 7), 0)) for i, (_, m) in enumerate(out))
    return out, wid
