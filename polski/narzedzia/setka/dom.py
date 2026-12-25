"""81-90: do domu."""
from .wspolne import *  # noqa: F403

LEZY = np.array([[0, 0, 1, 0], [1, 0, 0, 0], [0, 1, 0, 0]], float)


@projekt(81, "taca-na-doniczki", "plant-tray", 20, zmiany={**TYL, "wall_loops": "3"}, kam=(-58, 34),
         uz=("Mieści doniczki do 9 cm średnicy, dwie albo trzy obok siebie. Zanim postawisz ją na parapecie, nalej wody nad zlewem i sprawdź, czy nie przecieka.", "Holds two or three pots up to 9 cm wide side by side. Before you put it on the windowsill, pour some water in over the sink and check that it doesn't leak."))
def taca():
    g = R(232, 98, 14)
    m = Manifold.batch_hull([prism(g.buffer(-5, 16), 0, .1), prism(g, 14, 14.1)]) - Manifold.batch_hull([prism(g.buffer(-6.6, 16), 1.4, 1.5), prism(g.buffer(-1.6, 16), 14.2, 14.3)])
    f = unary_union([LineString([(x, -60), (x + 40, 60)]).buffer(.9) for x in range(-150, 130, 13)]).intersection(g.buffer(-13, 16))
    return [("taca|tray", m + prism(f, 1.3, 3.4))]


@projekt(82, "tabliczki-do-roslin", "plant-labels", 20, kam=(-88, 50), tyl=False,
         uz=("Sześć tabliczek z ziołami. Inną nazwę wpiszesz w pliku `dom.py`, na liście ZIOLA.", "Six herb labels. Put in your own names in `dom.py`, in the list ZIOLA."))
def tabliczki(en=False):
    ZIOLA = ("BASIL", "MINT", "PARSLEY", "CHIVES", "ROSEMARY", "THYME") if en else ("BAZYLIA", "MIĘTA", "PIETRUSZKA", "SZCZYPIOREK", "ROZMARYN", "TYMIANEK")
    out = []
    for i, n in enumerate(ZIOLA):
        g = unary_union([R(66, 20, 8), Polygon([(-6, -9), (6, -9), (4.4, -70), (0, -84), (-4.4, -70)])])
        g = gladko(g, 1.6)
        t = affinity.translate(napis(n, 7), 0, -3.5)
        t = affinity.scale(t, min(1, 55 / (t.bounds[2] - t.bounds[0])), 1, origin=(0, 0))
        l = lambda x, k: przes(platek(0, 9, 4.6, 1), x, -13, k)
        m = prism(g, 0, 1.8) + prism(t, 1.7, 2.8) + prism(R(66, 20, 8).difference(R(63.4, 17.4, 6.8)), 1.7, 2.4) + prism(unary_union([l(0, 125), l(0, -125)]).intersection(g.buffer(-.3)), 1.7, 2.4)
        out.append((f"tabliczka_{i + 1}|label_{i + 1}", m))
    return out


@projekt(83, "klin-do-okna", "window-wedge", 20, zmiany={**TYL, "wall_loops": "4"}, kam=(45, 24),
         uz=("Wsuń klin w szparę uchylonego okna, aż ząbek zaskoczy na ramie. Pasuje do szpar od 5 do 25 mm.", "Slide the wedge into the gap of the open window until a step catches the frame. Fits gaps from 5 to 25 mm."))
def klin_okno():
    p = [(0, 0), (112, 0), (112, 26)]
    for i in range(9):
        x = 100 - 11 * i
        h = 25 - 2.4 * i
        p += [(x, h + 1.0), (x, h - 1.6)]
    g = Polygon(p + [(0, 3.4)]).buffer(0)
    g = gladko(g.union(P(122, 13, 13)), .5).difference(P(122, 13, 8))
    g = g.difference(gladko(Polygon([(52, 4), (100, 4), (100, 19), (52, 9.4)]), 1.4))
    m = fazowany(g, 0, 24, .7)
    return [("klin|wedge", m)], m.transform(LEZY)


@projekt(84, "wyciskacz-do-tubek", "tube-squeezer", 20, zmiany={**TYL, "wall_loops": "4"}, kam=(-70, 42), tyl=False,
         uz=("Wsuń koniec tubki między zęby i kręć. Dwa rozmiary: do tubek o szerokości 45 i 62 mm.", "Slide the end of the tube between the prongs and turn. Two sizes: for tubes up to 45 and 62 mm wide."))
def wyciskacz():
    out = []
    for w in (46, 63):
        g = unary_union([box(-3, -5.4, w + 6, 5.4).buffer(-2).buffer(2), fala(14, 1.1, 8)])
        g = g.union(box(8, -5.4, 20, 5.4)).difference(box(16, -.95, w + 20, .95)).difference(P(16, 0, 1.7)).difference(P(0, 0, 4))
        out.append((f"kluczyk_{w - 1}mm|key_{w - 1}mm", fazowany(g, 0, 7, 1.0)))
    return out


@projekt(85, "podstawka-pod-gabke", "sponge-stand", 20, kam=(-58, 34),
         uz=("Ruszt stoi w tacce, woda spływa pod gąbkę. Tackę wyjmujesz i wylewasz.", "The rack stands in the tray and the water drains below the sponge. Lift the rack and empty the tray."))
def gabka():
    g = R(124, 82, 12)
    t = fazowany(g, 0, 16, .7).trim_by_plane((0, 0, -1), -15) - prism(g.buffer(-1.6, 16), 1.4, 30)
    r = g.buffer(-2.1, 16)
    s = prism(r.difference(siatka(r, 15, 2.8, 1.1, 4)), 0, 2.2)
    s += suma(walec(4, 0, 9.4, x * 48, y * 27, r2=3) for x in (-1, 1) for y in (-1, 1)) + walec(4, 0, 9.4, r2=3)
    s += prism(r.difference(r.buffer(-1.4)), 0, 4.6)
    return [("tacka|tray", t), ("ruszt|rack", s)], t + s.rotate((180, 0, 0)).translate((0, 0, 11.2))


@projekt(86, "mydelniczka-z-fala", "wavy-soap-dish", 20, kam=(-52, 30),
         uz=("Mydło leży tylko na grzbietach fali, więc schnie z każdej strony. Tackę opróżniasz osobno.", "The soap only touches the crests of the wave, so it dries on every side. The tray empties separately."))
def mydelniczka():
    g = R(122, 86, 20)
    t = fazowany(g, 0, 13, .8).trim_by_plane((0, 0, -1), -12) - prism(g.buffer(-1.7, 16), 1.4, 30)
    r = g.buffer(-2.2, 16)
    x = np.linspace(-62, 62, 200)
    f = lambda ph: Polygon([(-62, 0)] + [(q, 13.5 + 2.6 * np.sin(q / 6.6 + ph) + 2.4 * (q / 60) ** 2) for q in x] + [(62, 0)])
    s = suma(przod(f(.42 * i), y - 1.1, y + 1.1) for i, y in enumerate(np.arange(-35, 36, 7.0)))
    s += przod(box(-62, 0, 62, 3), -41, 41) ^ (klocek(-44, -40, -50, 50, 0, 9) + klocek(40, 44, -50, 50, 0, 9) + klocek(-2, 2, -50, 50, 0, 9))
    s = s ^ prism(r, 0, 40)
    s = max(s.decompose(), key=lambda q: q.volume())
    return [("tacka|tray", t), ("fala|wave", s)], t + s.translate((0, 0, 1.5))


@projekt(87, "hak-na-drzwi", "over-door-hook", 20, zmiany={**TYL, "wall_loops": "5"}, kam=(48, 20),
         uz=("Pasuje na drzwi grubości 40 mm. Zmierz swoje i w razie czego zmień `DRZWI` w pliku. Na kurtkę albo plecak do około 3 kg, na wydruku jeszcze niesprawdzone.", "Fits a door 40 mm thick. Measure yours and change `DRZWI` in the file if needed. For a jacket or a backpack up to about 3 kg, not yet tested on a real print."))
def hak_drzwi():
    DRZWI = 40.0
    g = LineString([(-1.4, -34), (-1.4, 1.2), (DRZWI + 1.9, 1.2), (DRZWI + 1.9, -104), (DRZWI + 9, -116), (DRZWI + 26, -116), (DRZWI + 36, -104), (DRZWI + 38, -92)])
    g = unary_union([box(-2.8, -36, 0, 2.4), box(-2.8, 0, DRZWI + 4.4, 2.4), box(DRZWI + .4, -108, DRZWI + 4.6, 2.4), LineString(list(g.coords)[3:]).buffer(2.9, 12), P(DRZWI + 38.4, -90, 4.4), Polygon([(DRZWI + 4, -86), (DRZWI + 4, -116), (DRZWI + 18, -116)]), Polygon([(0, .1), (0, -5), (5, .1)]).difference(P(5, -5, 5)), P(0.2, -33, 1.4)])
    g = gladko(g, .5)
    m = fazowany(g, 0, 26, .8)
    return [("hak|hook", m)], m.transform(LEZY)


@projekt(88, "pudelko-na-baterie", "battery-box", 20, kam=(-60, 34),
         uz=("Osiem AA i osiem AAA. Pełne wkładaj plusem do góry, puste plusem w dół, wtedy od razu widać, co jest co.", "Eight AA and eight AAA. Put full ones in with the plus up and empty ones with the plus down, and you can tell them apart at a glance."))
def baterie():
    W, D, hb = 128.0, 40.0, 27.0
    X = [(-W / 2 + 13 + 16.4 * i, s * 8.4, 7.5) for i in range(4) for s in (-1, 1)] + [(12.6 + 13 * i + 4, s * 7.2, 5.45) for i in range(4) for s in (-1, 1)]
    g = R(W, D, 6)
    m = fazowany(g, 0, 17, .7).trim_by_plane((0, 0, -1), -16) + fazowany(g.buffer(-1.75, 16), 10, hb, .5)
    m -= suma(walec(r, 1.4, 60, x, y, n=48) + walec(r, hb - .8, hb + .01, x, y, r2=r + .9, n=48) for x, y, r in X)
    m += suma(walec(.6, hb - 5.5, hb - 3.6, x, s * (D / 2 - 1.75), n=16) for x in (-40, 0, 40) for s in (-1, 1))
    p = fazowany(g, 0, 40, .8).trim_by_plane((0, 0, -1), -36.6)
    p -= prism(g.buffer(-1.6, 16), 1.6, 60)
    for x, t in ((-34, "AA"), (36, "AAA")):
        p -= prism(affinity.translate(affinity.scale(affinity.translate(napis(t, 13), 0, -6.5), -1, 1, origin=(0, 0)), -x, 0), -1, .7)
    wid = m + p.rotate((0, 180, 0)).translate((0, 62, 36.6)) + suma(walec(r - .3, 1.5, 51 if r > 6 else 45, x, y, n=48) + walec(2.6, 40, 52.2 if r > 6 else 46, x, y, n=24) for x, y, r in X)
    return [("podstawa|base", m), ("pokrywka|lid", p)], wid


@projekt(89, "pudelko-na-leki", "weekly-pill-box", 20, kam=(-62, 38),
         uz=("Siedem komór na cały tydzień. Załóż klapki, przełóż przez nie pręt i gotowe. Leki trzymaj z dala od małych dzieci: to pudełko się przed nimi nie zamyka.", "Seven compartments for the whole week. Put the flaps in place, push the rod through them and you are done. Keep medicines away from small children: this box is not childproof."))
def leki(en=False):
    DNI = ("MO", "TU", "WE", "TH", "FR", "SA", "SU") if en else ("PN", "WT", "ŚR", "CZ", "PT", "SO", "ND")
    n, a, d, h, s = 7, 26.0, 30.0, 19.0, 1.6
    W, D = n * a + s, d + 2 * s
    m = fazowany(R(W, D, 3), 0, h + 2, .7).trim_by_plane((0, 0, -1), -h)
    X = lambda i: -W / 2 + s / 2 + i * a
    for i in range(n):
        m -= prism(affinity.translate(R(a - s, d, 3), X(i) + a / 2, 0), 1.4, 60)
    yo, zo = D / 2 + 3.2, h - 1.6                                            # os zawiasu
    for i in range(n + 1):
        t = 2.2
        x = X(i) - t / 2 + (t / 2 - s / 2 if i == 0 else -t / 2 + s / 2 if i == n else 0)
        m += bok(P(yo, zo, 3.1, 32).union(Polygon([(D / 2 - 1, zo - 11.4), (D / 2 - 1, zo + 1.6), (yo, zo + 3.0), (yo + 2.2, zo - 2.2)])), x, x + t)
    m -= walec(1.75, -W, W, n=24).rotate((0, 90, 0)).translate((0, yo, zo))
    m -= suma(klocek(X(i) + 8, X(i) + a - 8, -D / 2 - 1, -D / 2 + .5, h - 5.2, h - 3.6) for i in range(n))
    out = [("pudelko|box", m)]
    w = a - 2.2 - .7
    y0 = -D / 2 - 1.9
    wid = m + walec(1.5, -W / 2, W / 2, n=24).rotate((0, 90, 0)).translate((0, yo, zo))
    for i, dz in enumerate(DNI):
        # klapka do gory nogami: wierzch na stole (z = 0 to gora, h + 1.8 w pudelku)
        gora = h + 2.0
        k = prism(affinity.translate(R(w, yo - y0, 2), 0, (yo + y0) / 2), 0, 1.8)
        k += bok(P(yo, gora - zo, 3.0, 32).union(box(yo - 3.0, 0, yo + 1.0, gora - zo)).intersection(box(-99, 0, 99, 99)), -w / 2, w / 2)
        k += klocek(-4.6, 4.6, y0, y0 + 1.5, 1.7, 7.6) + bok(Polygon([(y0 + 1.4, 5.4), (y0 + 2.2, 6.1), (y0 + 2.2, 6.5), (y0 + 1.4, 7.4)]), -4.6, 4.6)
        k -= walec(1.85, -40, 40, n=24).rotate((0, 90, 0)).translate((0, yo, gora - zo))
        k -= prism(affinity.scale(affinity.translate(napis(dz, 8), 0, -4), -1, 1, origin=(0, 0)), -1, .6)
        out.append((f"klapka_{i + 1}|flap_{i + 1}", k))
        q = k.rotate((0, 180, 0)).translate((0, 0, gora))
        assert (q.translate((X(i) + a / 2, 0, 0)) ^ m).volume() < .6, (i, (q.translate((X(i) + a / 2, 0, 0)) ^ m).volume())
        if i in (1, 4):
            q = q.translate((0, -yo, -zo)).rotate((-105, 0, 0)).translate((0, yo, zo))
        wid += q.translate((X(i) + a / 2, 0, 0))
    pr = P(0, 0, 1.5, 24).intersection(box(-9, -1.1, 9, 9))
    out.append(("pret|rod", bok(affinity.translate(pr, 0, 1.1), -W / 2, W / 2)))
    return out, wid


@projekt(90, "klucz-do-wozka", "trolley-token", 20, zmiany={**TYL, "wall_loops": "5"}, kam=(-80, 50), tyl=False,
         uz=("Wciśnij krążek w miejsce monety i od razu wyciągnij: wózek jest odblokowany, a breloczek zostaje u Ciebie. Trzy rozmiary, jak 2 zł, 1 zł i 5 zł.", "Push the disc in where the coin goes and pull it straight out: the trolley is unlocked and the keychain stays with you. Three sizes: 21.5, 23.2 and 24.2 mm."))
def zeton():
    out = []
    for d in (21.5, 23.2, 24.2):
        g = unary_union([P(0, 0, d / 2, 96), box(0, -4.4, 40, 4.4), P(44, 0, 9.5)]).difference(P(45, 0, 4.2))
        g = gladko(g, 1.2).union(P(0, 0, d / 2, 96))
        m = prism(g.buffer(-.25), 0, .25) + prism(g, .24, 1.75) + prism(g.buffer(-.25), 1.74, 2.0)
        m += prism(P(44, 0, 9.5).union(box(24, -4.4, 44, 4.4)).buffer(-.8).difference(P(45, 0, 4.8)), 1.9, 3.4)
        out.append((f"zeton_{str(d).replace('.', '_')}|token_{str(d).replace('.', '_')}", m))
    return out
