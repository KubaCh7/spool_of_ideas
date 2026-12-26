"""Scenki: jak pomysl z listy 1000 wyglada w uzyciu. Czarne = wydruk, reszta to otoczenie.
To szkice pogladowe, nie modele do druku. python sceny.py katalog [nazwa ...] -> katalog/<nr>.npz, potem render.py"""
import sys
from pathlib import Path
import numpy as np

TU = Path(__file__).resolve().parent
sys.path.insert(0, str(TU.parent))
from setka.wspolne import (LineString, Manifold, P, Polygon, R, affinity, bok, box, fala, fazowany, gladko, klocek, napis, obrot, platek, prism, przes, przod,  # noqa: E402
                           suma, unary_union, walec)

SCENY = {}
rng = np.random.default_rng(4)


class S:
    def __init__(self, az=-60, el=18, wyp=.8):
        self.kam, self.L = (az, el, wyp), []

    def d(self, *m):                                                       # wydruk
        self.L += [("druk", q, True) for q in m]
        return self

    def k(self, kolor, *m):                                                # otoczenie, ktore ma byc w kadrze
        self.L += [(kolor, q, True) for q in m]
        return self

    def t(self, kolor, *m):                                                # tlo poza kadrem
        self.L += [(kolor, q, False) for q in m]
        return self

    def sciana(self, y=0, kolor="sciana"):
        return self.t(kolor, klocek(-4000, 4000, y, y + 30, -4000, 4000))

    def blat(self, z=0, kolor="jasne", y0=-4000, y1=600):
        return self.t(kolor, klocek(-4000, 4000, y0, y1, z - 30, z))

    def pokoj(self, z=0, y=260, blat="jasne", sciana="sciana"):
        return self.blat(z, blat, y1=y + 5).sciana(y, sciana)


def scena(nazwa, pl, en):
    def f(fun):
        SCENY[nazwa] = (fun, pl, en)
        return fun
    return f


# ---------- rekwizyty ----------
def kula(r, x=0, y=0, z=0, n=32, s=(1, 1, 1)):
    return Manifold.sphere(r, n).scale(s).translate((x, y, z))


def rura(pk, r, n=14):
    K = [kula(r, *p, n=n) for p in pk]
    return suma(Manifold.batch_hull([a, b]) for a, b in zip(K, K[1:]))


def krzywa(pk, n=40):
    """Gladka krzywa (Catmull-Rom) przez punkty."""
    p = np.array([pk[0], *pk, pk[-1]], float)
    out = []
    m = max(2, n // (len(pk) - 1))
    for i in range(1, len(p) - 2):
        for t in np.linspace(0, 1, m, endpoint=False):
            out.append(.5 * (2 * p[i] + (p[i + 1] - p[i - 1]) * t + (2 * p[i - 1] - 5 * p[i] + 4 * p[i + 1] - p[i + 2]) * t ** 2 + (3 * p[i] - p[i - 1] - 3 * p[i + 1] + p[i + 2]) * t ** 3))
    return [tuple(q) for q in out] + [tuple(p[-2])]


def kubek(r=40, h=92):
    """Srodek dna w zerze, ucho w strone +x."""
    m = obrot([(0, 0), (r - 4, 0), (r, 4), (r, h), (r - 3.5, h), (r - 3.5, 5), (0, 5)], 72)
    return m + przod(P(r + 8, h / 2, 26).difference(P(r + 8, h / 2, 18)).difference(box(-99, 0, r - 2, h)), -5, 5)


def sloik(r=22, h=62):
    return walec(r, 0, h, n=48), walec(r + 1.5, h, h + 13, n=48)


def butla(r, h, szyjka=9):
    return obrot([(0, 0), (r - 3, 0), (r, 3), (r, h * .72), (szyjka + 1, h * .86), (szyjka, h * .9), (szyjka, h * .93), (0, h * .93)], 56), walec(szyjka + 3, h * .91, h, n=40)


def spray(x, y, z):
    """Butelka z atomizerem, spust w strone -y; zero = dno."""
    b = obrot([(0, 0), (34, 0), (37, 4), (37, 110), (14, 165), (14, 178), (0, 178)], 48)
    g = bok(gladko(Polygon([(-52, 208), (-52, 222), (24, 224), (30, 196), (14, 176), (-14, 176), (-16, 206)]), 3), -11, 11) + bok(gladko(Polygon([(-20, 208), (-34, 208), (-44, 168), (-38, 166)]), 1.5), -6, 6)
    return b.translate((x, y, z)), g.translate((x, y, z))


def ksiazka(x, g, h, w, y=0, z=0):
    """Grzbiet w strone -y, na polce: x..x+g."""
    o = klocek(x, x + g, y, y + w, z, z + h) - klocek(x + 2, x + g - 2, y + 4, y + w + 1, z + 3, z + h + 1) + klocek(x, x + 2, y, y + w, z, z + h) + klocek(x + g - 2, x + g, y, y + w, z, z + h)
    return o, klocek(x + 2, x + g - 2, y + 4, y + w - 3, z + 3, z + h - 3)


def telefon(w=72, h=150, g=8):
    """Lezy ekranem do gory, srodek w zerze."""
    return fazowany(R(w, h, 11), 0, g, 1), prism(R(w - 6, h - 6, 9), g - .1, g + .3)


def lyzka(dl=170):
    m = kula(1, 0, dl * .4, 3, s=(19, 29, 5)) + Manifold.batch_hull([walec(4, 0, 2.4, 0, dl * .28), walec(8, 0, 2.4, 0, -dl * .5)])
    return m


def tkanina(x0, x1, y0, z1, z0, g=3, fale=3.5, ile=5):
    """Zwisajacy material z faldami, lico na y0."""
    x = np.linspace(x0, x1, 90)
    f = y0 + fale * np.sin((x - x0) / (x1 - x0) * 2 * np.pi * ile)
    return prism(Polygon(np.r_[np.c_[x, f], np.c_[x[::-1], f[::-1] + g]]), z0, z1)


def kot(h=150):
    """Siedzacy kot z profilu, stopy na zerze, srodek w x = 0."""
    k = h / 150
    g = unary_union([affinity.scale(P(0, 0, 1), 38, 46).buffer(0), affinity.translate(affinity.scale(P(0, 0, 1), 26, 50), 14, 58), affinity.translate(affinity.scale(P(0, 0, 1), 25, 21), 24, 112),
                     Polygon([(3, 116), (7, 148), (22, 130)]), Polygon([(26, 131), (42, 148), (47, 116)]), Polygon([(16, 0), (40, 0), (36, 60), (16, 60)]), LineString([(-28, 8), (-58, 8), (-70, 24), (-62, 42)]).buffer(6.5)])
    return affinity.scale(gladko(g.intersection(box(-200, 0, 200, 400)), 2), k, k, origin=(0, 0))


def roslina(x, y, z, h=130, ile=11, sze=17, ziarno=1):
    """Kepka lisci."""
    q = np.random.default_rng(ziarno)
    out = []
    for i in range(ile):
        l = h * q.uniform(.65, 1)
        a = Manifold.batch_hull([kula(1, 0, 0, l * .62, n=16, s=(sze, 2.2, l * .38)), kula(1.6, 0, 0, 0, n=10)])
        out.append(a.rotate((float(q.uniform(6, 48)), 0, 0)).rotate((0, 0, 360 / ile * i + float(q.uniform(-12, 12)))))
    return suma(out).translate((x, y, z))


def donica(r, h, x=0, y=0, z=0):
    return obrot([(0, 0), (r * .72, 0), (r, h), (r - 4, h), (r - 5, h - 10), (0, h - 10)], 64).translate((x, y, z)), walec(r - 5, h - 14, h - 8, x, y, n=48).translate((0, 0, z))


def but(kier=1):
    """Sneaker noskiem w +x: (cholewka, podeszwa)."""
    p = gladko(Polygon([(-130, -38), (90, -46), (138, -20), (140, 18), (100, 44), (-130, 36)]), 24)
    s = prism(p, 0, 26)
    a = lambda k, z, dx=0, sx=1: prism(affinity.translate(affinity.scale(p, sx, k, origin=(0, 0)), dx, 0), z, z + 1)
    c = Manifold.batch_hull([a(.94, 25), a(.8, 52, -4, .94)]) + Manifold.batch_hull([a(.8, 52, -4, .94), a(.62, 100, -58, .52)]) - Manifold.batch_hull([a(.5, 55, -58, .46), a(.52, 104, -58, .46)])
    return c, s


def wieszak():
    """Druciany wieszak na ubrania, hak w zerze, plaszczyzna xz."""
    t = np.linspace(-.35 * np.pi, np.pi, 18)
    return rura([(18 * np.cos(q), 0, 18 * np.sin(q)) for q in t[::-1]][::-1], 2.2) + rura([(18 * np.cos(-.35 * np.pi), 0, 18 * np.sin(-.35 * np.pi)), (0, 0, -34), (0, 0, -60)], 2.2)


def ramiona(w=400):
    return rura([(0, 0, -58), (-w / 2, 0, -150), (w / 2, 0, -150), (0, 0, -58)], 4.5)


def koszulka(w=430, h=560, g=10):
    p = gladko(Polygon([(-w * .16, 0), (w * .16, 0), (w * .5, -90), (w * .62, -250), (w * .46, -275), (w * .4, -190), (w * .4, -h), (-w * .4, -h), (-w * .4, -190), (-w * .46, -275), (-w * .62, -250), (-w * .5, -90)]).difference(P(0, 10, w * .13)), 6)
    return przod(p, -g / 2, g / 2)


def gwozdz(dl=50):
    return walec(1.4, 0, dl, n=16) + walec(3.4, dl, dl + 1.4, n=24)


# ---------- kuchnia ----------
@scena("Przegródki do szuflady na wcisk", "W szufladzie na sztućce, w biurku albo w komodzie.", "In a cutlery drawer, a desk or a chest of drawers.")
def s():
    r = S(-68, 52, .88)
    r.k("jasne", klocek(-210, 210, -160, 160, 0, 80) - klocek(-198, 198, -148, 148, 8, 90)).k("bialy", klocek(-225, 225, -180, -160, -10, 92)).k("metal", rura([(-50, -200, 45), (50, -200, 45)], 5) + rura([(-50, -200, 45), (-50, -178, 45)], 4) + rura([(50, -200, 45), (50, -178, 45)], 4))
    r.d(klocek(-198, 198, 28, 31, 8, 58), klocek(-70, -67, -148, 28, 8, 58), klocek(58, 61, -148, 28, 8, 58), klocek(20, 23, 31, 148, 8, 58))
    r.k("metal", *[lyzka().translate((-160 + 32 * i, -62, 10 + i)) for i in range(3)], *[(klocek(-9, 9, 0, 95, 0, 2) + klocek(-6, 6, -80, 0, 0, 4)).translate((-35 + 26 * i, -65, 10)) for i in range(4)])
    r.k("drewno", rura([(90, -120, 18), (160, 5, 18)], 7), rura([(120, -120, 18), (184, -10, 18)], 7)).k("czerwony", walec(24, 8, 40, -150, 90), walec(24, 8, 40, -90, 90)).k("zolty", klocek(45, 170, 60, 120, 8, 34)).k("turkus", walec(18, 8, 44, -30, 90))
    return r.blat(-14, "podloga")


@scena("Schodki na przyprawy", "W szafce albo na blacie: słoiki z tyłu stoją wyżej, więc widać każdy.", "In a cupboard or on the worktop: the back jars stand higher, so you see them all.")
def s():
    r = S(-66, 20).pokoj(0, 140, "drewno", "bialy")
    r.d(bok(Polygon([(-90, 0), (90, 0), (90, 90), (30, 90), (30, 48), (-30, 48), (-30, 8), (-90, 8)]).difference(gladko(Polygon([(-20, 6), (80, 6), (80, 80), (40, 80), (40, 38), (-20, 38)]), 2)), -125, 125))
    K = ["czerwony", "zolty", "zielony", "ziemia", "glina"]
    for j, z in enumerate((8, 48, 90)):
        for i in range(5):
            a, b = sloik()
            p = (-98 + 49 * i, -60 + 60 * j, z)
            r.k(K[(i + 2 * j) % 5], walec(20, 0, 50, n=40).translate(p)).k("szklo", (a - walec(20.2, 1.5, 70, n=40)).translate(p)).k("metal", b.translate(p))
    return r


@scena("Haczyki na kubki pod półkę", "Pod półką albo szafką w kuchni. Nakładasz na deskę, bez wiercenia.", "Under a kitchen shelf or cupboard. Slides onto the board, no drilling.")
def s():
    r = S(-62, 8, .86).sciana(0, "sciana").t("drewno", klocek(-900, 900, -190, 0, 0, 20))
    r.k("kadr", klocek(-190, 190, -190, 0, 0, 20))
    for i, k in enumerate(("czerwony", "bialy", "turkus")):
        x = -115 + 115 * i
        r.d(bok(box(-196, -5, -100, 25).difference(box(-190.5, -.2, -90, 20.2)), x - 9, x + 9), rura([(x, -150, -3), (x, -150, -28), (x, -142, -38), (x, -128, -38), (x, -121, -28), (x, -121, -20)], 4))
        m = kubek().translate((-48, 0, -46)).rotate((0, -90, 0))
        r.k(k, m.rotate((0, 0, 0)).translate((x, -135, -60)))
    return r.k("zielony", roslina(150, -80, 70, 90, 9, 12)).k("glina", donica(32, 55, 150, -80, 20)[0])


@scena("Ociekacz na szklanki", "Obok zlewu, zamiast ręcznika rozłożonego na blacie.", "Next to the sink, instead of a towel spread on the worktop.")
def s():
    r = S(-58, 26).pokoj(0, 180, "jasne", "bialy")
    g = R(200, 200, 18)
    r.d(fazowany(g, 0, 12, 1) - prism(g.buffer(-4), 3, 20), *[walec(9, 3, 95, x, y, r2=6) for x in (-48, 48) for y in (-48, 48)])
    r.d(prism(unary_union([LineString([(-90, y), (90, y)]).buffer(2) for y in range(-80, 81, 16)]), 2, 8))
    s_ = obrot([(0, 118), (27, 118), (30, 115), (36, 0), (34, 0), (28, 113), (0, 114)], 64)
    r.k("szklo", *[s_.translate((x, y, 10)) for x, y in ((-48, 48), (48, 48), (48, -48))])
    r.k("metal", rura(krzywa([(-190, 120, 0), (-190, 120, 170), (-190, 80, 215), (-190, 20, 190), (-190, 15, 165)]), 10) + walec(18, 0, 14, -190, 120))
    return r


@scena("Stojak na ręcznik papierowy", "Na blacie w kuchni albo na stole w warsztacie.", "On a kitchen worktop or a workshop bench.")
def s():
    r = S(-60, 18).pokoj(0, 230, "drewno", "sciana")
    r.d(fazowany(fala(74, 1.5, 24), 0, 9, 1), walec(11, 8, 285), kula(17, 0, 0, 292), walec(6, 8, 200, 66, 0) + kula(8, 66, 0, 202))
    r.k("papier", walec(56, 10, 240) - walec(20, 0, 260), klocek(-57, -56, -4, 95, 10, 240))
    return r.k("niebieski", kubek().translate((-160, -20, 0))).k("czerwony", *[kula(30, 140, 60, 28), kula(29, 175, 5, 27)]).k("zielony", *[rura([(140, 60, 56), (144, 60, 68)], 2), rura([(175, 5, 54), (172, 5, 64)], 2)])


@scena("Pierścień na garnek z łyżką", "Na brzegu garnka: łyżka nie brudzi blatu. Z PETG, bo garnek jest gorący.", "On the rim of a pot, so the spoon stays off the worktop. Use PETG, the pot is hot.")
def s():
    r = S(-50, 32).pokoj(0, 330, "ziemia", "bialy")
    r.k("metal", obrot([(0, 0), (108, 0), (110, 3), (110, 120), (113, 122), (113, 124), (107, 124), (107, 4), (0, 4)], 96), *[rura([(s * 108, -28, 98), (s * 145, -24, 100), (s * 145, 24, 100), (s * 108, 28, 98)], 5) for s in (-1, 1)])
    r.k("czerwony", walec(106.5, 60, 92, n=96)).k("zielony", *[kula(6, float(80 * np.cos(q) * v), float(80 * np.sin(q) * v), 92, s=(1.6, .8, .3)) for q, v in zip(rng.uniform(0, 6.3, 14), rng.uniform(.1, 1, 14))])
    kl = bok(gladko(box(-125, 98, -99, 134).difference(box(-114.5, 90, -105.5, 125)), 1), -20, 20) + przod(gladko(box(-20, 130, 20, 158).difference(P(0, 156, 12)).difference(box(-9, 156, 9, 170)), 1), 99, 125).mirror((0, 1, 0))
    r.d(kl)
    ly = (rura([(0, 0, -140), (0, 0, 170)], 7) + kula(1, 0, 0, -165, s=(24, 9, 34))).rotate((68, 0, 0)).translate((0, -60, 129))
    return r.k("drewno", ly)


@scena("Uchwyt na torby z zakupami", "W drodze ze sklepu: kilka siatek w jednej dłoni i nic nie wrzyna się w palce.", "On the way back from the shop: several bags in one hand and nothing cuts into your fingers.")
def s():
    r = S(-40, 12).sciana(500, "niebo")
    u = gladko(unary_union([LineString([(-62, 8), (-30, 18), (0, 21), (30, 18), (62, 8)]).buffer(12)] + [LineString([(q * 62, 6), (q * 66, -22), (q * 52, -32), (q * 36, -28), (q * 34, -18)]).buffer(5.5) for q in (-1, 1)]), 2)
    r.d(fazowany(u, -13, 13, 3).transform(np.array([[1, 0, 0, 0], [0, 0, -1, 0], [0, 1, 0, 0]], float)))
    for q, k in ((-1, "papier"), (1, "zolty")):
        x = q * 50
        r.k(k, rura([(x, 0, -25), (x, -52, -150)], 3.2), rura([(x, 0, -25), (x, 52, -150)], 3.2), Manifold.batch_hull([klocek(x - 7, x + 7, -72, 72, -155, -152), klocek(x - 36, x + 36, -76, 76, -330, -326)]))
    return r


@scena("Podajnik na puszki", "W szafce albo spiżarce: bierzesz dolną, następna zjeżdża sama.", "In a cupboard or pantry: take the bottom one and the next rolls down.")
def s():
    r = S(-52, 18).pokoj(0, 170, "bialy", "sciana")
    p = gladko(Polygon([(-150, 0), (120, 0), (120, 215), (-118, 175), (-118, 100), (-150, 60)]).difference(Polygon([(-108, 110), (104, 142), (104, 196), (-108, 163)]).buffer(-2)).difference(Polygon([(-120, 14), (106, 40), (106, 120), (-108, 88), (-138, 52), (-138, 14)]).buffer(-4)), 2)
    r.d(bok(p, -62, -57), bok(p, 57, 62), bok(LineString([(-116, 100), (85, 131)]).buffer(2.5), -60, 60), bok(LineString([(-146, 8), (110, 34)]).buffer(2.5), -60, 60), klocek(-60, 60, -150, -146, 0, 26))
    pu = lambda y, z: (walec(33, -52, 52, n=48) + walec(34.5, -53, -50, n=48) + walec(34.5, 50, 53, n=48)).rotate((0, 90, 0)).translate((0, y, z))
    P1 = [(-110, 47), (-41, 54), (28, 61)]
    P2 = [(-74, 142), (-5, 152), (64, 162)]
    return r.k("metal", *[pu(*q) for q in P1 + P2]).k("czerwony", *[walec(33.4, -40, 40, n=48).rotate((0, 90, 0)).translate((0, *q)) for q in P1 + P2])


@scena("Wieszak na banany", "Na blacie: banany wiszą i nie robią się brązowe od leżenia.", "On the worktop: the bananas hang and don't get brown from lying down.")
def s():
    r = S(-70, 14).pokoj(0, 200, "drewno", "sciana")
    r.d(fazowany(P(0, 10, 80, 96), 0, 9, 1.5), rura(krzywa([(0, 70, 5), (0, 78, 150), (0, 55, 262), (0, 5, 285), (0, -22, 262), (0, -14, 246)], 60), 8))
    B = []
    for i in range(5):
        a = -10 + 5 * i
        pk = krzywa([(0, 0, 0), (0, -26, -40), (0, -34, -95), (0, -14, -150)], 24)
        K = [kula(float(5 + 13 * np.sin(np.pi * (.12 + .82 * j / (len(pk) - 1))) ** .7), *q, n=18) for j, q in enumerate(pk)]
        B.append(suma(Manifold.batch_hull([u, v]) for u, v in zip(K, K[1:])).rotate((0, 11 * (i - 2), a)).translate((0, -10, 246)))
    return r.k("zolty", *B).k("ziemia", kula(9, 0, -12, 247)).k("zielony", kula(34, -130, 30, 32), kula(33, -150, -40, 31))


# ---------- lazienka i pranie ----------
@scena("Półka na papier toaletowy z telefonem", "Nad rolką w toalecie: telefon leży na półce, a nie na podłodze.", "Above the toilet roll: your phone lies on a shelf, not on the floor.")
def s():
    r = S(-58, 24).sciana(0, "bialy")
    r.d(fazowany(affinity.translate(R(190, 120, 14), 0, -64), 60, 67, 1), klocek(-95, 95, -4, 0, -30, 66), *[bok(gladko(Polygon([(0, 60), (-100, 60), (-78, -14), (-50, -14), (0, 20)]), 4), x, x + 6) for x in (-95, 89)], walec(10, -92, 92, n=32).rotate((0, 90, 0)).translate((0, -64, 0)), klocek(-95, 95, -124, -120, 60, 74))
    r.k("papier", (walec(52, -50, 50) - walec(20, -60, 60)).rotate((0, 90, 0)).translate((0, -64, -8)), klocek(-50, 50, -117, -115.5, -110, -8))
    a, b = telefon()
    return r.k("szary", a.rotate((0, 0, 90)).translate((0, -62, 67))).k("ekran", b.rotate((0, 0, 90)).translate((0, -62, 67)))


@scena("Uchwyt na maszynkę do golenia", "Na płytkach pod prysznicem albo przy lustrze, ostrze schnie w powietrzu.", "On the tiles in the shower or by the mirror, the blade dries in the air.")
def s():
    r = S(-55, 14).sciana(0, "bialy")
    r.t("szary", *[klocek(-900, 900, -.6, 1, z, z + 3) for z in range(-450, 451, 150)], *[klocek(x, x + 3, -.6, 1, -900, 900) for x in range(-441, 451, 150)])
    r.d(fazowany(R(46, 60, 10), 0, 6, 1).rotate((90, 0, 0)), prism(gladko(affinity.translate(R(40, 38, 8), 0, -22).difference(affinity.translate(R(13, 30, 5), 0, -32)), 1), 4, 11))
    r.k("turkus", rura(krzywa([(0, -24, 14), (0, -25, -30), (0, -20, -80), (0, -26, -118)], 20), 5.4))
    r.k("metal", Manifold.batch_hull([klocek(-20, 20, -42, -26, 14, 17), klocek(-20, 20, -50, -40, 24, 26)]), kula(8, 0, -24, 14))
    return r.k("roz", (klocek(-28, 28, -40, -4, -100, -20)).translate((95, 0, 0))).k("metal", rura([(95, -20, -20), (95, -20, -4), (95, 0, -4)], 1.6))


@scena("Podstawka pod szampony", "Na brzegu wanny albo na półce pod prysznicem: butelka stoi na głowie i schodzi do ostatniej kropli.", "On the edge of the bath or a shower shelf: the bottle stands on its head and gives up the last drop.")
def s():
    r = S(-60, 16).pokoj(0, 90, "bialy", "turkus")
    g = R(200, 82, 16)
    m = fazowany(g, 0, 46, 1.5)
    for x in (-52, 48):
        m -= walec(20, 8, 60, x, 0) + walec(20, 30, 47, x, 0, r2=31)
    r.d(m)
    for x, k, r_ in ((-52, "zolty", 33), (48, "roz", 30)):
        a, b = butla(r_, 190, 13)
        r.k(k, a.rotate((180, 0, 0)).translate((x, 0, 200))).k("bialy", b.rotate((180, 0, 0)).translate((x, 0, 200)))
    return r


@scena("Klips na pary skarpet", "Zapinasz przed praniem i wyjmujesz parę z pralki razem.", "Clip it on before washing and the pair comes out together.")
def s():
    r = S(-72, 40).blat(0, "jasne")
    sk = lambda dx, kol: gladko(Polygon([(-26, 0), (26, 0), (28, 130), (60, 175), (92, 196), (88, 232), (52, 240), (-6, 204), (-26, 150)]), 12)
    a = sk(0, 0)
    r.k("niebieski", poduszka_(affinity.translate(affinity.rotate(a, 8, origin=(0, 0)), -20, -190), 0, 9)).k("niebieski", poduszka_(affinity.translate(affinity.rotate(a, -14, origin=(0, 0)), 14, -190), 9.2, 18))
    r.k("bialy", *[prism(affinity.translate(affinity.rotate(box(-26, y, 26, y + 7), k, origin=(0, 0)), x, -190), z, z + .5) for y in (14, 30) for k, x, z in ((-14, 14, 18),)])
    u = P(0, 0, 25).difference(P(0, 0, 16)).difference(box(3, -4, 40, 4))
    return r.d(fazowany(u, 0, 26, 1.2).rotate((90, 0, 30)).translate((8, -160, 20)), fazowany(P(0, 0, 25).difference(P(0, 0, 16)).difference(box(3, -4, 40, 4)), 0, 8, 1).translate((-90, -80, 0)), fazowany(P(0, 0, 25).difference(P(0, 0, 16)).difference(box(3, -4, 40, 4)), 0, 8, 1).rotate((0, 0, 100)).translate((-100, -10, 0)))


def poduszka_(g, z0, z1):
    return fazowany(g, z0, z1, 3)


@scena("Uchwyt na butelkę płynu", "Na półce nad pralką: butelka leży, a krople lecą do nakrętki.", "On the shelf above the washer: the bottle lies down and the drips land in the cap.")
def s():
    r = S(-48, 18).pokoj(0, 260, "jasne", "bialy")
    p = Polygon([(-80, 0), (130, 0), (130, 70), (-80, 46)])
    r.d(*[bok(gladko(p, 5), x, x + 6) for x in (-66, 60)], *[bok(box(y, 0, y + 14, 6), -62, 62) for y in (-80, 116)], bok(LineString([(-78, 40), (128, 64)]).buffer(3), -62, 62))
    cz = klocek(-55, 55, -95, 115, 0, 78)
    b = Manifold.batch_hull([fazowany(affinity.translate(R(104, 200, 24), 0, 20), 0, 80, 14)])
    b = b + walec(17, 0, 34).rotate((90, 0, 0)).translate((0, -78, 26))
    r.k("niebieski", b.rotate((6.5, 0, 0)).translate((0, 0, 58))).k("bialy", klocek(-34, 34, -30, 80, 138, 139.5).rotate((6.5, 0, 0)).translate((0, 0, 1.6)))
    n = obrot([(0, 0), (26, 0), (28, 42), (25, 42), (23.5, 3), (0, 3)], 48)
    return r.k("bialy", n.translate((0, -122, 0))).k("ekran", walec(24, 3, 14, 0, -122)).k("niebieski", kula(3.2, 0, -122, 40, s=(1, 1, 1.5)))


@scena("Karuzela na skarpetki", "Na drążku pod prysznicem albo na suszarce: dwanaście skarpetek na jednym haku.", "On the shower rail or a drying rack: twelve socks on one hook.")
def s():
    r = S(-60, 4, .84).sciana(500, "sciana").k("metal", walec(11, -230, 230, n=40).rotate((0, 90, 0)).translate((0, 0, 120)))
    r.d(rura([(0, 0, 0), (0, 0, 70)] + [(0, 18 + 18 * np.cos(q), 108 + 26 * np.sin(q)) for q in np.linspace(np.pi, .1, 14)], 4), fazowany(unary_union([P(0, 0, 112).difference(P(0, 0, 102))] + [przes(box(0, -4, 108, 4), 0, 0, 60 * i) for i in range(6)]), -4, 4, 1))
    K = ["niebieski", "roz", "bialy", "turkus", "szary", "zolty"]
    sk = gladko(Polygon([(-20, 0), (20, 0), (20, -105), (46, -128), (42, -152), (10, -154), (-18, -132)]), 8)
    for i in range(10):
        q = 36 * i + 10
        f = lambda m: m.translate((107, 0, 0)).rotate((0, 0, q))
        r.d(f(klocek(-4, 4, -5, 5, -30, 0))).k(K[(i // 2) % 6], f(bok(sk, -3.5, 3.5).translate((0, 0, -22))))
    return r


# ---------- sprzatanie ----------
@scena("Uchwyt na miotłę", "Na ścianie w schowku albo za drzwiami: wciskasz kij i trzyma.", "On the wall of a utility cupboard or behind a door: push the handle in and it holds.")
def s():
    r = S(-58, 12, .86).sciana(0).t("bialy", klocek(-900, 900, -14, 0, -900, -330))
    for x, k in ((-60, "czerwony"), (60, "turkus")):
        c = P(0, -34, 21).difference(P(0, -34, 14.4)).difference(Polygon([(0, -34), (-20, -70), (20, -70)])).union(box(-16, -16, 16, 0))
        r.d(prism(gladko(c, 1.5), -18, 18).translate((x, 0, 0)), fazowany(R(46, 78, 8), 0, 6, 1).rotate((90, 0, 0)).translate((x, 0, 0)))
        r.k(k, walec(14, -230, 170, x, -34)).k("bialy", kula(14, x, -34, 170))
    r.t("zolty", Manifold.batch_hull([klocek(-120, 0, -52, -16, -232, -230), klocek(-140, 20, -60, -8, -330, -328)]))
    return r


@scena("Uchwyt na worki na śmieci", "W szafce pod zlewem, na ściance: odrywasz worek jedną ręką.", "In the cupboard under the sink, on the side wall: tear off a bag with one hand.")
def s():
    r = S(-55, 16).sciana(0, "jasne").t("jasne", klocek(-190, -170, -600, 0, -900, 900))
    for x in (-128, 120):
        r.d(bok(gladko(box(-66, -26, 0, 34).difference(P(-38, 6, 8.6)).difference(box(-46.6, 6, -29.4, 60)), 3), x, x + 8))
    r.d(walec(8, -140, 140, n=32).rotate((0, 90, 0)).translate((0, -38, 6)), klocek(-128, 128, -5, 0, -26, -8))
    r.k("niebieski", walec(30, -112, 112, n=56).rotate((0, 90, 0)).translate((0, -38, 6)), tkanina(-112, 112, -68, 6, -120, 1.2, 1.6, 3))
    but_, g = spray(-60, -60, -330)
    return r.k("zolty", but_).k("bialy", g)


@scena("Stojak na butelki z atomizerem", "Na drzwiczkach szafki pod zlewem: płyny wiszą i nie zajmują dna.", "On the door of the sink cupboard: cleaners hang up and free the floor.")
def s():
    r = S(-60, 10, .84).sciana(0, "bialy")
    for x in (-170, 170):
        r.d(bok(gladko(Polygon([(0, 24), (-14, 24), (-78, 12), (-78, -8), (-14, -34), (0, -34)]), 4), x - 5, x + 5))
    r.d(walec(8, -182, 182, n=32).rotate((0, 90, 0)).translate((0, -66, 2)))
    for x, k in ((-105, "niebieski"), (0, "zielony"), (105, "roz")):
        a, g = spray(x, -52, -188)
        r.k(k, a).k("bialy", g)
    return r


# ---------- szafa, przedpokoj ----------
@scena("Schodkowe haczyki na wieszak", "W ciasnej szafie: kilka koszulek wisi jedna pod drugą na jednym miejscu drążka.", "In a tight wardrobe: several shirts hang one below another in one spot on the rail.")
def s():
    r = S(-48, 6, .9).sciana(380, "jasne").k("metal", walec(13, -260, 260, n=40).rotate((0, 90, 0)))
    for i, k in enumerate(("bialy", "niebieski", "czerwony")):
        z, y = -14 - 105 * i, -8 - 32 * i
        r.k("drewno", (wieszak() + ramiona(360)).translate((0, y, z))).k(k, koszulka(390, 420, 9).translate((0, y, z - 62)))
        if i < 2:
            r.d(przod(gladko(P(0, 0, 11).difference(P(0, 0, 5.5)).union(box(-6, -92, 6, -9)).union(P(0, -98, 15)).difference(P(0, -97, 8)), 1), -4, 4).translate((0, y - 15, z - 42)))
    return r


@scena("Wieszak na paski", "W szafie na drążku: osiem pasków, każdy widać.", "On the wardrobe rail: eight belts, all visible.")
def s():
    r = S(-64, 8, .84).sciana(400, "jasne").k("metal", walec(13, -230, 230, n=40).rotate((0, 90, 0)).translate((0, 0, 95)))
    h = krzywa([(0, 0, 6), (0, 0, 60), (0, -17, 80), (0, -17, 104), (0, 0, 118), (0, 17, 104), (0, 18, 92)], 40)
    g = box(-170, -10, 170, 12)
    r.d(rura(h, 5), przod(gladko(g, 6), -5, 5), *[rura([(x, 0, -4), (x, -34, -8), (x, -40, 4)], 3.6) for x in range(-150, 151, 60)])
    K = ["ziemia", "drewno", "czerwony", "ziemia", "szary", "niebieski"]
    for i, x in enumerate(range(-150, 151, 60)):
        r.k(K[i], klocek(x - 14, x + 14, -26, -22.5, -330, -30)).k("metal", przod(R(40, 34, 5).difference(R(30, 24, 3)), 20, 25).translate((x, 0, -13)))
    return r


@scena("Przegródki na skarpetki", "W szufladzie komody: każda para zwinięta w swoim plastrze.", "In a chest of drawers: every rolled pair sits in its own cell.")
def s():
    r = S(-66, 50, .88)
    r.k("jasne", klocek(-215, 215, -160, 160, 0, 95) - klocek(-203, 203, -148, 148, 8, 100)).k("bialy", klocek(-230, 230, -180, -160, -12, 105)).k("metal", kula(13, 0, -196, 48))
    a, c, K = 44, [], ["niebieski", "bialy", "szary", "czerwony", "turkus", "zolty", "roz"]
    hx = lambda x, y, q: Polygon([(x + q * np.cos(t), y + q * np.sin(t)) for t in np.radians(range(0, 360, 60))])
    g = []
    for i in range(-3, 4):
        for j in range(-2, 3):
            x, y = i * a * 1.5, j * a * np.sqrt(3) + (i % 2) * a * np.sqrt(3) / 2
            if hx(x, y, a).within(box(-203, -148, 203, 148).buffer(3)):
                g.append(hx(x, y, a + 1).difference(hx(x, y, a - 1.2)))
                c.append((x, y))
    r.d(prism(unary_union(g), 8, 72))
    for n, (x, y) in enumerate(c):
        if n % 6 != 4:
            z = obrot([(0, 0), (24, 0), (31, 8), (31, 46), (24, 56), (20, 50), (15, 56), (11, 50), (6, 56), (0, 52)], 40)
            r.k(K[(n * 3) % 7], z.translate((x, y, 10)))
    return r.blat(-14, "podloga")


@scena("Półka na buty jeden nad drugim", "W szafce na buty albo w przedpokoju: para zajmuje miejsce jednego buta.", "In a shoe cabinet or the hallway: a pair takes the space of a single shoe.")
def s():
    r = S(-70, 14).pokoj(0, 170, "podloga", "bialy")
    p = gladko(Polygon([(-140, 0), (150, 0), (150, 8), (8, 8), (-90, 134), (150, 104), (150, 112), (-128, 148), (-140, 140), (-20, 8), (-140, 8)]), 2)
    r.d(przod(p, -38, 38), klocek(-140, 150, -44, 44, 0, 5))
    a, b = but()
    c, d = but()
    T = lambda m: m.rotate((0, 7.2, 0)).translate((14, 0, 131))
    r.k("czerwony", a.translate((14, 0, 6))).k("bialy", b.translate((14, 0, 6))).k("czerwony", T(c)).k("bialy", T(d))
    return r


@scena("Uchwyt na parasole", "Przy drzwiach wejściowych: woda spływa do miski na dole.", "By the front door: the water drips into the bowl below.")
def s():
    r = S(-60, 16, .88).pokoj(0, 200, "podloga", "sciana").t("bialy", klocek(-900, 900, 186, 200, 0, 90))
    g = R(170, 170, 26)
    m = fazowany(g, 0, 230, 2).trim_by_plane((0, 0, -1), -228) - prism(g.buffer(-4), 40, 300)
    o = unary_union([Polygon([(x - 13, z), (x, z - 32), (x + 13, z), (x, z + 32)]) for x in (-45, 0, 45) for z in (80, 145)] + [Polygon([(x - 13, z), (x, z - 32), (x + 13, z), (x, z + 32)]) for x in (-22.5, 22.5) for z in (112, 178)])
    m -= przod(o, -200, 200) + bok(o, -200, 200)
    r.d(m)
    for x, y, a, k in ((-30, 20, 5, "niebieski"), (35, -5, -7, "czerwony")):
        p = obrot([(0, 0), (4, 6), (30, 250), (26, 300), (8, 390), (5, 395), (0, 395)], 12) + walec(4, 390, 470)
        h = rura([(0, 0, 468)] + [(24 - 24 * np.cos(q), 0, 480 + 24 * np.sin(q)) for q in np.linspace(0, np.pi, 12)] + [(48, 0, 462)], 8)
        r.k(k, p.rotate((0, a, 0)).translate((x, y, 45))).k("drewno", h.rotate((0, a, 0)).translate((x, y, 45)))
    return r


@scena("Haczyk na siatkę na klamkę", "Na klamce drzwi: wieszasz zakupy i szukasz kluczy obiema rękami.", "On the door handle: hang the shopping and look for your keys with both hands.")
def s():
    r = S(-52, 12, .84).sciana(0, "drewno").t("bialy", klocek(180, 900, -30, 0, -2000, 2000))
    r.k("metal", fazowany(R(42, 190, 16), 0, 8, 2).rotate((90, 0, 0)).translate((110, 0, -30)), rura([(110, 0, 0), (110, -52, 0), (104, -56, 0), (-28, -56, 0)], 9.5), walec(7, 0, 3).rotate((90, 0, 0)).translate((110, -8, -80)))
    h = P(-56, 0, 17).difference(P(-56, 0, 9.8)).union(box(-61, -70, -51, -14)).union(P(-68, -72, 24).difference(P(-68, -72, 13)).difference(box(-110, -72, -68, 0)))
    r.d(bok(gladko(h.difference(P(-56, 0, 9.8)), 1), 14, 40))
    x, y, z = 27, -68, -80
    return r.k("papier", rura([(x, y, z), (x - 62, y, z - 130)], 3.4), rura([(x, y, z), (x + 62, y, z - 130)], 3.4), Manifold.batch_hull([klocek(x - 68, x + 68, y - 8, y + 8, z - 135, z - 132), klocek(x - 74, x + 74, y - 44, y + 40, z - 300, z - 296)])).k("zielony", *[kula(1, x - 40 + 13 * i, y, z - 122 + 5 * (i % 2), s=(7, 5, 34)) for i in range(4)]).k("czerwony", kula(23, x + 32, y, z - 122))


# ---------- salon, sypialnia ----------
@scena("Uchwyt na piloty", "Na stoliku albo na szafce pod telewizorem.", "On the coffee table or the TV cabinet.")
def s():
    r = S(-58, 20).pokoj(0, 260, "drewno", "sciana")
    m = Manifold.batch_hull([fazowany(R(190, 84, 10), 0, 60, 2), klocek(-90, 90, 20, 38, 80, 92)])
    for i in range(3):
        m -= fazowany(R(50, 26, 5), 6, 130, 1).rotate((-10, 0, 0)).translate((-60 + 60 * i, 2, 0))
    r.d(m)
    for i, (h, k) in enumerate(((190, "ekran"), (160, "bialy"), (205, "szary"))):
        T = lambda q: q.rotate((-10, 0, 0)).translate((-60 + 60 * i, 2, 7))
        r.k(k, T(fazowany(R(44, 19, 5), 0, h, 3)))
        r.k("czerwony", T(walec(5, 0, 1.6).rotate((90, 0, 0)).translate((-10, -9.4, h - 16)))).k("papier" if k != "bialy" else "szary", *[T(walec(3.6, 0, 1.6, n=24).rotate((90, 0, 0)).translate((-11 + 11 * a, -9.4, h - 36 - 14 * b))) for a in range(3) for b in range(4)])
    return r


@scena("Podstawka na kubek na podłokietnik", "Na podłokietniku kanapy: płaskie miejsce, z którego kubek nie zjedzie.", "On the arm of the sofa: a flat spot the mug won't slide off.")
def s():
    r = S(-52, 24).sciana(420).t("szary", fazowany(affinity.translate(R(900, 900, 40), 560, 0), -260, -90, 30))
    a = przod(gladko(box(-85, -400, 85, 0), 34), -260, 260)
    r.t("szary", a).k("kadr", przod(gladko(box(-85, -150, 85, 0), 34), -110, 110))
    p = gladko(box(-93, -120, 93, 8), 38).difference(gladko(box(-86.5, -400, 86.5, 1.5), 34)).union(box(-60, 1, 60, 9))
    m = przod(p, -62, 62) - walec(43, 5, 20) + prism(P(0, 0, 47).difference(P(0, 0, 43.5)), 8, 15)
    return r.d(m).k("turkus", kubek().rotate((0, 0, -30)).translate((0, 0, 5.5))).k("ziemia", walec(36, 80, 84).translate((0, 0, 5.5)))


@scena("Podpórki do książek koty", "Na regale: kot z jednej strony, ogon z drugiej.", "On a bookshelf: the cat on one side, its tail on the other.")
def s():
    r = S(-72, 10, .86).pokoj(0, 190, "drewno", "sciana")
    x = -118
    for g, h, w, k in ((28, 210, 140, "niebieski"), (22, 190, 130, "czerwony"), (36, 225, 150, "zielony"), (18, 180, 125, "zolty"), (30, 205, 140, "turkus"), (24, 195, 135, "bialy"), (34, 215, 145, "roz"), (26, 185, 130, "glina")):
        a, b = ksiazka(x, g, h, w, -60)
        r.k(k, a).k("papier", b)
        x += g + 1.2
    c = kot(165).difference(box(38, -9, 200, 300))
    r.d(przod(c, -20, 24).translate((-157, 0, 0)), klocek(-215, -119, -50, 60, 0, 4))
    og = gladko(unary_union([LineString([q[:2] for q in krzywa([(4, 3, 0), (34, 6, 0), (66, 24, 0), (80, 60, 0), (68, 96, 0), (44, 100, 0)], 50)]).buffer(8), box(-1, 0, 8, 110), Polygon([(0, 0), (40, 0), (0, 60)])]), 2).intersection(box(-1, 0, 200, 200))
    return r.d(przod(og, -20, 24).translate((x + 1, 0, 0)), klocek(x, x + 86, -50, 60, 0, 4))


@scena("Półka na ramę łóżka", "Na boku łóżka, gdy nie ma miejsca na stolik nocny.", "On the side of the bed when there is no room for a bedside table.")
def s():
    r = S(-50, 26, .84).sciana(700).t("podloga", klocek(-4000, 4000, -4000, 700, -420, -400))
    r.t("drewno", klocek(-900, 900, 0, 26, -160, 0)).k("kadr", klocek(-150, 150, 0, 26, -100, 0)).t("bialy", fazowany(affinity.translate(R(1800, 900, 40), 0, 480), -40, 120, 25)).t("niebieski", fazowany(affinity.translate(R(1500, 880, 50), 330, 492), 110, 160, 22))
    b = bok(gladko(Polygon([(-6, -70), (-6, 0), (0, 6), (32, 6), (32, -40), (27, -40), (27, .6), (-1, .6), (-1, -70)]), .3), -80, 80)
    r.d(b, fazowany(affinity.translate(R(200, 166, 14), 0, -85), -26, -20, 1), prism(affinity.translate(R(200, 166, 14).difference(R(194, 160, 12)), 0, -85), -21, -8), *[bok(Polygon([(-5, -72), (-5, -24), (-110, -24)]), x, x + 5) for x in (-70, 65)])
    a, e = telefon()
    r.k("szary", a.rotate((0, 0, 5)).translate((48, -86, -20))).k("ekran", e.rotate((0, 0, 5)).translate((48, -86, -20)))
    s_ = obrot([(0, 0), (28, 0), (32, 95), (30, 95), (26, 4), (0, 4)], 56)
    return r.k("szklo", s_.translate((-52, -70, -20))).k("szklo", walec(26, 4, 60, -52, -70, r2=28).translate((0, 0, -20)))


@scena("Uchwyt na kabel przy łóżku", "Na krawędzi stolika nocnego: końcówka ładowarki czeka tam, gdzie ją zostawisz.", "On the edge of the bedside table: the charger end waits where you left it.")
def s():
    r = S(-40, 28).sciana(320).t("drewno", klocek(-500, 60, -200, 320, -24, 0), klocek(-480, 40, -190, 320, -700, -24))
    c = gladko(box(-46, -34, 12, 10).difference(box(-70, -24.4, .4, .3)), 1).union(P(18, 2, 9.5))
    m = przod(c, -30, 30).translate((60, -60, 0))
    for y in (-18, 0, 18):
        m -= prism(P(0, 0, 3).union(box(-1.6, 0, 1.6, 30)).buffer(0), -40, 40).rotate((0, 0, -90)).translate((78, -60 + y, 0))
    r.d(m)
    for y, k, kon in ((-78, "bialy", 1), (-60, "czerwony", 1), (-42, "szary", 1)):
        r.k(k, rura(krzywa([(78, y, 4), (79, y, -40), (100 + y / 4, y - 10, -95), (92, y + 20, -160)], 30), 2.1), fazowany(R(11, 7, 2.4), 9, 32, 1).translate((78, y, 0))).k("metal", klocek(74, 82, y - 1.3, y + 1.3, 32, 39))
    a, e = telefon()
    r.k("szary", a.rotate((0, 0, 75)).translate((-70, -70, 0))).k("ekran", e.rotate((0, 0, 75)).translate((-70, -70, 0)))
    return r


@scena("Kieszeń na książkę przy łóżku", "Płaski język wsuwasz pod materac, a książka i okulary wiszą z boku.", "The flat tongue slides under the mattress, and the book and glasses hang at the side.")
def s():
    r = S(-52, 18, .84).sciana(700).t("podloga", klocek(-4000, 4000, -4000, 700, -420, -400)).t("drewno", klocek(-900, 900, 10, 700, -160, -4))
    r.t("bialy", fazowany(affinity.translate(R(1800, 900, 30), 0, 460), 3, 170, 24)).t("turkus", fazowany(affinity.translate(R(1600, 900, 40), 380, 455), 150, 200, 22))
    g = R(190, 58, 8)
    m = pud(g, 130, 3).translate((0, -30, -150)) - przod(unary_union([Polygon([(x - 11, z), (x, z - 20), (x + 11, z), (x, z + 20)]) for x in (-60, -30, 0, 30, 60) for z in (-110, -62)]), -100, 100) .translate((0, -58, 0))
    r.d(m, klocek(-80, 80, -4, 0, -30, 2), klocek(-80, 80, -4, 200, -1, 2.6))
    a, b = ksiazka(-20, 26, 190, 40, -50, -144)
    r.k("czerwony", klocek(-75, 45, -45, -22, -146, 30)).k("papier", klocek(-73, 47, -42.5, -24.5, -144, 28))
    return r.k("niebieski", klocek(56, 84, -46, -30, -140, -6), rura([(58, -46, -8), (58, -46, 4), (82, -46, 4), (82, -46, -8)], 2))


def pud(g, h, s=2):
    return fazowany(g, 0, h + 5, 1).trim_by_plane((0, 0, -1), -h) - prism(g.buffer(-s), 3, h + 9)


# ---------- kable, okna, meble ----------
@scena("Zaczepy na kable do listwy przypodłogowej", "Wzdłuż ściany: kabel idzie po listwie, a nie po podłodze.", "Along the wall: the cable follows the skirting board instead of the floor.")
def s():
    r = S(-48, 20, .84).pokoj(0, 0, "podloga", "sciana").t("bialy", bok(gladko(Polygon([(0, 0), (-16, 0), (-16, 62), (-8, 78), (0, 78)]), 1), -900, 900))
    r.k("kadr", bok(Polygon([(0, 0), (-16, 0), (-16, 62), (-8, 78), (0, 78)]), -170, 200))
    c = gladko(Polygon([(-20, 40), (-20, 64), (-10, 82), (0, 82), (0, 78.5), (-8, 78.5), (-16.4, 62), (-16.4, 40)]).union(P(-24, 46, 8).difference(P(-24, 46, 4.2))).difference(Polygon([(-24, 46), (-34, 58), (-22, 60)])), .4)
    r.d(*[bok(c, x - 9, x + 9) for x in (-120, 0, 120)])
    K = rura([(-900, -24, 46), (150, -24, 46)], 3.6) + rura(krzywa([(150, -24, 46), (175, -26, 70), (178, -14, 130), (178, -14, 150)], 20), 3.6)
    r.t("szary", K).k("bialy", fazowany(R(84, 84, 8), 0, 9, 2).rotate((90, 0, 0)).translate((178, 0, 180)))
    return r.k("szary", walec(19, 0, 34).rotate((90, 0, 0)).translate((178, -6, 180)), kula(14, 178, -36, 172))


@scena("Uchwyt na ładowarkę do gniazdka", "Przy kontakcie: telefon leży na półce i się ładuje.", "By the socket: the phone lies on a shelf while it charges.")
def s():
    r = S(-55, 22).sciana(0)
    r.k("bialy", fazowany(R(84, 84, 8), 0, 9, 2).rotate((90, 0, 0)), fazowany(R(40, 40, 6), 0, 30, 3).rotate((90, 0, 0)).translate((0, -8, 0)))
    p = gladko(R(100, 100, 10).difference(R(46, 46, 6)), 1)
    r.d(prism(p, 0, 3).rotate((90, 0, 0)).translate((0, -9, 0)), fazowany(affinity.translate(R(170, 80, 12), 0, -49), 50, 55, 1), prism(affinity.translate(R(170, 80, 12).difference(R(164, 74, 10)), 0, -49), 54, 62), *[bok(Polygon([(-9, 4), (-9, 52), (-60, 52)]), x, x + 4) for x in (-50, 46)])
    a, e = telefon()
    T = lambda q: q.rotate((0, 0, 90)).translate((0, -48, 55.5))
    r.k("szary", T(a)).k("ekran", T(e))
    return r.k("bialy", rura(krzywa([(0, -38, -18), (0, -44, -40), (60, -60, -48), (110, -58, 0), (108, -50, 52), (82, -48, 60)], 40), 2.2))


@scena("Metki na kable", "Przy listwie zasilającej: wiesz, co wyciągasz.", "At the power strip: you know what you are unplugging.")
def s():
    r = S(-62, 34).blat(0, "jasne").sciana(420)
    r.k("bialy", fazowany(R(300, 62, 12), 0, 34, 3))
    ik = [gladko(box(-12, -8, 12, 7), 1).difference(box(-10, -6, 10, 5)).union(box(-6, -11, 6, -8.6)), unary_union([P(0, 0, 9).difference(P(0, 0, 7)), box(-1, -9, 1, 4)]), Polygon([(-2, 10), (6, 10), (1, 2), (7, 2), (-4, -11), (-1, -2), (-7, -2)])]
    for i, x in enumerate((-95, 0, 95)):
        r.k("szary", walec(19, 34, 60, x, 0), rura(krzywa([(x, 0, 58), (x, -14, 74), (x, -52, 60), (x + 6, -96, 24), (x + 14, -160, 4), (x + 30, -240, 4)], 36), 3.4))
        T = lambda q: q.rotate((24, 0, 0)).translate((x + 5, -96, 30))
        r.d(T(fazowany(R(64, 46, 7), 0, 4, .6) + klocek(-9, 9, -23, 23, -9, 0))).k("papier", T(prism(affinity.scale(ik[i], 1.45, 1.45, origin=(0, 0)), 3.9, 4.9)))
    return r


@scena("Upięcie do zasłon liść", "Przy oknie: liść trzyma zasłonę, w dzień wpuszcza światło.", "By the window: a leaf holds the curtain and lets the daylight in.")
def s():
    r = S(-68, 6, .84).sciana(0).t("niebo", klocek(-20, 700, -8, -4, -500, 900)).t("bialy", klocek(-50, -14, -30, 0, -500, 900), klocek(300, 330, -26, 0, -500, 900), klocek(-50, 700, -60, 0, -330, -300))
    W = []
    for z0, z1, w0, w1 in ((-280, -120, 92, 78), (-120, -8, 78, 44), (-8, 8, 44, 44), (8, 130, 44, 86), (130, 300, 86, 112)):
        f = lambda w: unary_union([P(-w + 2 * w * i / 6 - 90, -48 - 5 * (i % 2), w / 5.2) for i in range(7)])
        for i in range(7):
            W.append(Manifold.batch_hull([walec(w0 / 4.6, z0, z0 + 1, -w0 + 2 * w0 * i / 6 - 90, -48 - 7 * (i % 2), n=20), walec(w1 / 4.6, z1 - 1, z1, -w1 + 2 * w1 * i / 6 - 90, -48 - 7 * (i % 2), n=20)]))
    r.k("turkus", *W)
    o = affinity.scale(P(0, 0, 1), 66, 27).difference(affinity.scale(P(0, 0, 1), 61, 22))
    r.d(prism(affinity.translate(o, -90, -51), -12, 12))
    li = platek(-6, 104, 44, 1).difference(LineString([(0, 4), (0, 84)]).buffer(1.4)).difference(unary_union([LineString([(0, 22 + 15 * i), (s * 22, 40 + 15 * i)]).buffer(1) for i in range(4) for s in (-1, 1)]))
    return r.d(prism(affinity.translate(affinity.rotate(li, -62, origin=(0, 0)), -128, -18), 74, 80).rotate((90, 0, 0)).translate((0, 0, 0)))


@scena("Podkładki pod doniczki na wąski parapet", "Na parapecie, który jest za wąski na doniczkę.", "On a windowsill that is too narrow for a pot.")
def s():
    r = S(-50, 14, .84).sciana(0).t("niebo", klocek(-400, 500, -4, -1, 40, 900)).t("bialy", klocek(-420, 520, -80, 0, -22, 0), klocek(-440, -400, -30, 0, -22, 900), klocek(40, 70, -26, 0, 0, 900))
    for x in (-95, 95):
        r.d(bok(gladko(Polygon([(-150, 1), (-4, 1), (-4, 6), (-150, 6)]).union(Polygon([(-82, 2), (-82, -58), (-88, -58), (-150, 1), (-150, 6), (-82, 6)])).union(box(-88, -28, -60, -22.6)), .6), x - 62, x + 62))
        r.d(prism(P(x, -82, 58).difference(P(x, -82, 54)), 5, 14))
    a, z1 = donica(56, 92, -95, -82, 6)
    b, z2 = donica(56, 92, 95, -82, 6)
    r.k("glina", a).k("bialy", b).k("ziemia", z1, z2).k("zielony", roslina(-95, -82, 86, 150, 13, 20))
    return r.k("zielony", *[kula(20, 95 + dx, -82 + dy, 112 + dz, s=(1, 1, 1.5)) for dx, dy, dz in ((0, 0, 12), (-20, 6, 0), (19, -6, -4))])


@scena("Cień kot na szybę", "Na parapecie wieczorem: z ulicy wygląda, jakby w oknie siedział kot.", "On the windowsill in the evening: from the street it looks like a cat in the window.")
def s():
    r = S(-74, 6, .8).t("bialy", klocek(-900, 900, -90, 60, -26, 0), klocek(-15, 15, 20, 50, 0, 900).translate((-170, 0, 0)), klocek(240, 270, 20, 50, 0, 900), klocek(-900, 900, 20, 50, 420, 450)).t("niebo", klocek(-900, 900, 60, 64, -200, 900))
    q = kot(190)
    r.d(przod(q, -2.5, 2.5), fazowany(R(120, 40, 10), 0, 5, 1))
    a, z1 = donica(40, 66, -120, -20)
    return r.k("glina", a).k("ziemia", z1).k("zielony", roslina(-120, -20, 58, 120, 10, 14, 5))


@scena("Haczyk pod blat na plecak", "Pod biurkiem: plecak wisi, a nie leży pod nogami.", "Under the desk: the backpack hangs instead of lying at your feet.")
def s():
    r = S(-48, 2, .84).sciana(500).t("jasne", klocek(-700, 260, -260, 500, 0, 24)).t("metal", rura([(220, -220, 0), (220, -220, -720)], 14), rura([(-640, 440, 0), (-640, 440, -720)], 14))
    h = gladko(box(-40, -7, 40, 0).union(LineString([(14, -4), (14, -44), (4, -56), (-18, -58), (-30, -50), (-32, -38)]).buffer(4)), 1.5)
    r.d(bok(h, -11, 11).translate((0, -170, 0)))
    y, z = -190, -46
    b = Manifold.batch_hull([fazowany(R(260, 120, 40), 0, 220, 20), fazowany(affinity.translate(R(190, 100, 40), 0, 6), 250, 320, 26)])
    k = Manifold.batch_hull([fazowany(R(200, 40, 18), 24, 150, 10)]).translate((0, -70, 0))
    r.k("niebieski", b.translate((0, y + 10, z - 345))).k("turkus", k.translate((0, y + 10, z - 345))).k("ziemia", rura([(-30, y + 6, z - 34), (-26, y, z - 8), (0, y, z), (26, y, z - 8), (30, y + 6, z - 34)], 5))
    return r.k("kadr", klocek(-150, 150, -260, -60, 0, 24)).k("zolty", rura([(-80, y - 82, z - 212), (80, y - 82, z - 212)], 2.5))


@scena("Wkład do kostki z regału", "W kwadratowej półce regału: cztery przegródki zamiast jednej wielkiej.", "In a square shelf unit: four compartments instead of one big one.")
def s():
    r = S(-72, 14, .9)
    A = 168
    r.k("kadr", klocek(-A - 20, A + 20, 0, 330, -A - 20, A + 20)).t("bialy", przod(box(-3 * A - 60, -A - 20, 3 * A + 60, A + 20).difference(unary_union([box(-A + d, -A, A + d, A) for d in (-2 * A - 20, 0, 2 * A + 20)])), 0, 330)).sciana(340)
    r.d(klocek(-A, A, 30, 320, -2.5, 2.5), klocek(-2.5, 2.5, 30, 320, -A, A))
    x = -A + 6
    for g, h, k in ((24, 150, "czerwony"), (30, 140, "zielony"), (20, 155, "zolty"), (28, 146, "niebieski")):
        a, b = ksiazka(x, g, h, 120, 60, 3)
        r.k(k, a).k("papier", b)
        x += g + 2
    a, z1 = donica(40, 60, 85, 110, -A)
    r.k("glina", a).k("ziemia", z1).k("zielony", roslina(85, 110, -A + 52, 88, 10, 11, 3))
    r.k("turkus", kubek(36, 80).translate((60, 110, 3))).k("bialy", kubek(30, 70).translate((128, 150, 3)))
    return r.k("roz", *[przod(gladko(box(-A + 14, -A + 40 * i + 2, -20, -A + 40 * i + 38), 14), 60, 220) for i in range(3)])


@scena("Boczna kieszeń do regału", "Zaczepiona o krawędź półki: gazety, tablet albo piloty.", "Hooked over the edge of a shelf: magazines, a tablet or remotes.")
def s():
    r = S(-42, 16, .84).sciana(320).t("drewno", klocek(-700, 0, -20, 320, -20, 0), klocek(-20, 0, -20, 320, -900, -20))
    r.k("kadr", klocek(-180, 0, -20, 260, -20, 0))
    m = pud(R(60, 220, 8), 190, 3).translate((36, 120, -230))
    o = unary_union([Polygon([(y - 15, z), (y, z - 26), (y + 15, z), (y, z + 26)]) for y in range(45, 200, 38) for z in (-180, -118)] + [Polygon([(y - 15, z), (y, z - 26), (y + 15, z), (y, z + 26)]) for y in range(64, 190, 38) for z in (-149,)])
    m -= bok(o, 40, 100)
    r.d(m, *[przod(Polygon([(1, -60), (1, 5), (-50, 5), (-50, .4), (-4, .4), (-4, 0), (5, 0), (5, -60)]).buffer(0).union(box(1, -60, 6, 5)), y, y + 24) for y in (50, 166)])
    r.k("czerwony", klocek(16, 22, 30, 190, -225, 10)).k("zolty", klocek(26, 31, 40, 205, -225, -10)).k("szary", fazowany(R(230, 160, 10), 0, 7, 1).rotate((0, 90, 0)).translate((44, 118, -110)))
    r.k("glina", donica(34, 58, -100, 110)[0]).k("zielony", roslina(-100, 110, 48, 90, 10, 12, 7))
    return r


# ---------- naprawy, warsztat, montaz ----------
@scena("Pokrętło do pralki", "Zamiast pękniętego: mierzysz trzpień i drukujesz nowe.", "In place of the cracked one: measure the shaft and print a new knob.")
def s():
    r = S(-64, 14, .82).sciana(0, "bialy").t("szary", klocek(-900, 900, -1, 0, -62, -60)).k("szary", walec(62, 0, 1.2, n=96).rotate((90, 0, 0)))
    r.t("szary", *[klocek(-2, 2, -1.4, 0, 48, 58).rotate((0, 30 * i, 0)) for i in range(12)]).k("ekran", fazowany(R(120, 46, 6), 0, 2, .5).rotate((90, 0, 0)).translate((150, 0, 0))).k("zielony", *[klocek(x, x + 14, -3, -1.8, -9, 9) for x in (122, 142, 166)])
    r.d(fazowany(fala(39, 1.4, 20), 0, 26, 3).rotate((90, 0, 0)).translate((0, -2, 0)) - klocek(-2, 2, -40, -25, 6, 36))
    r.k("papier", klocek(-1.4, 1.4, -27.6, -25, 8, 34))
    return r


@scena("Klamra do plecaka", "Na pasku plecaka albo torby, gdy oryginalna pękła.", "On the strap of a backpack or bag when the original snaps.")
def s():
    r = S(-66, 42, .84).blat(0, "drewno")
    f = lambda g, z0, z1: fazowany(gladko(g, 1.5), z0, z1, 1)
    gn = R(46, 44, 8).difference(box(-18, 15, 18, 19.5)).difference(box(-16, -30, 16, -4)).union(box(-3, -16, 3, 0))
    r.d(f(R(46, 44, 8).difference(box(-17, 13, 17, 18)), 2, 14) - klocek(-17, 17, -30, 10, 5, 11) - klocek(-30, -16, -10, 6, 4, 12) - klocek(16, 30, -10, 6, 4, 12))
    wt = unary_union([box(-20, -48, 20, -26).difference(box(-17, -42, 17, -37)), box(-3.5, -28, 3.5, 6), Polygon([(-17, -28), (-10, -28), (-13, -4), (-20, 0), (-24, -8), (-17, -12)]), Polygon([(17, -28), (10, -28), (13, -4), (20, 0), (24, -8), (17, -12)])])
    r.d(prism(gladko(wt, .6), 5.4, 10.6).translate((0, -14, 0)))
    r.k("kadr", klocek(-40, 40, -95, 80, 0, 12)).t("niebieski", fazowany(box(-16.5, 15, 16.5, 190), 5, 7.4, .5) + fazowany(box(-16.5, 16, 16.5, 90), 9, 11.4, .5), fazowany(box(-16.5, -230, 16.5, -53), 5, 7.4, .5) + fazowany(box(-16.5, -130, 16.5, -54), 9, 11.4, .5))
    return r.t("turkus", fazowany(R(230, 150, 40), 0, 34, 14).translate((0, 200, 0)))


@scena("Zaślepka na rurkę", "Na nogę krzesła ogrodowego albo suszarki: nie rysuje podłogi i nie zbiera wody.", "On the leg of a garden chair or a drying rack: no scratched floor and no water inside.")
def s():
    r = S(-52, 20, .84).pokoj(0, 700, "jasne", "sciana")
    n = lambda x, y, a, b: rura([(x, y, 24), (x + a, y + b, 420)], 13, 24)
    r.t("bialy", n(0, 0, 26, 30), n(210, 0, -26, 30), n(0, 200, 26, -60)).k("kadr", rura([(0, 0, 24), (11, 13, 190)], 13, 28)).t("bialy", rura([(26, 30, 418), (184, 30, 418)], 13))
    k = obrot([(0, 0), (17, 0), (20, 3), (18, 40), (13.4, 40), (13.4, 6), (0, 6)], 64)
    r.d(k.rotate((-4, 4, 0)))
    r.d(k.translate((86, -50, 0)), k.rotate((90, 0, 40)).translate((60, -96, 20)))
    r.t("bialy", *[klocek(20, 190, 40 + 38 * i, 66 + 38 * i, 418, 430) for i in range(4)])
    return r


@scena("Stojak na wiertła", "Na stole w warsztacie: numer przy każdym otworze.", "On the workbench: a number next to every hole.")
def s():
    r = S(-62, 28).pokoj(0, 260, "drewno", "sciana")
    m = Manifold.batch_hull([fazowany(R(200, 84, 8), 0, 24, 2), klocek(-98, 98, 12, 38, 46, 48)])
    wi = []
    t = np.degrees(np.arctan2(24, 48))
    for i in range(10):
        d, x = 2 + .9 * i, -84 + 18.6 * i
        m -= walec(d / 2 + .4, 8, 90, x, 16)
        wi.append(walec(d / 2, 10, 70 + 7 * i, x, 16, n=20) - suma(klocek(-9, 9, -.24 * d, .24 * d, 60 + 0 * j, 62) for j in (0,)))
        sk = suma(prism(Polygon([(-d / 2, -.16 * d), (d / 2, -.16 * d), (d / 2, .16 * d), (-d / 2, .16 * d)]), 0, 1.2).rotate((0, 0, 16 * j)).translate((x, 16, 34 + 1.15 * j)) for j in range(int((34 + 7 * i) / 1.15)))
        wi[-1] = walec(d / 2, 10, 38, x, 16, n=20) + walec(d * .3, 34, 68 + 7 * i, x, 16, n=12) + sk
    r.d(m).k("metal", *wi)
    nr = suma(prism(przes(affinity.translate(napis(str(2 + i), 7), 0, -3.5), -84 + 18.6 * i, 0), 0, 1.2) for i in range(10))
    return r.k("papier", nr.rotate((np.degrees(np.arctan2(23, 51)) + 0, 0, 0)).translate((0, -20, 34.6)))


@scena("Tacka magnetyczna na śrubki", "Przy naprawie: śrubki nie turlają się po stole. Magnesy siedzą pod dnem.", "During a repair: screws don't roll off the table. The magnets sit under the floor.")
def s():
    r = S(-60, 38).blat(0, "jasne")
    r.d(obrot([(0, 0), (52, 0), (55, 2), (68, 20), (66, 21), (52, 5), (0, 5)], 96))
    q = np.random.default_rng(8)
    W = []
    for i in range(18):
        a, d = q.uniform(0, 6.28), q.uniform(6, 42)
        s_ = walec(1.6, 0, 16, n=12) + walec(3.4, 16, 19, n=6)
        W.append(s_.rotate((90, 0, float(q.uniform(0, 360)))).translate((float(d * np.cos(a)), float(d * np.sin(a)), 8.4 + float(q.uniform(0, 4)))))
    r.k("metal", *W)
    r.k("metal", rura([(-10, -96, 6), (60, -100, 6)], 2.6)).k("czerwony", Manifold.batch_hull([kula(9, 70, -100, 9), kula(9, 130, -104, 9)]))
    a, e = telefon()
    return r.k("szary", a.rotate((0, 180, 20)).translate((-130, 10, 8))).k("zielony", klocek(-24, 20, -40, 30, 0, 2).rotate((0, 0, 20)).translate((-125, 12, 8)))


@scena("Uchwyt na śrubokręty", "Na ścianie nad stołem: widać, którego brakuje.", "On the wall above the bench: you see which one is missing.")
def s():
    r = S(-60, 22, .86).sciana(0, "jasne")
    g = affinity.translate(R(270, 46, 8), 0, -23)
    X = [-110, -66, -22, 22, 66, 110]
    r.d(prism(g.union(box(-135, -10, 135, 0)).difference(unary_union([P(x, -25, 5.4) for x in X])), 0, 9), klocek(-135, 135, -5, 0, -36, 9), *[bok(Polygon([(-4, 1), (-36, 1), (-4, -32)]), x, x + 4) for x in (-90, 86)])
    for i, x in enumerate(X):
        if i != 4:
            k = ("czerwony", "zolty", "czerwony", "turkus", "", "zolty")[i]
            r.k("metal", walec(2.6 + .3 * i, -92 - 6 * i, 10, x, -25, n=20)).k(k, obrot([(0, 9), (9, 9), (12, 16), (10, 26), (13, 44), (13, 84), (9, 94), (0, 96)], 10).translate((x, -25, 0)))
    return r


@scena("Szablon do wieszania obrazków", "Przykładasz do ściany, bąbelek pokazuje poziom, zaznaczasz dwa punkty.", "Hold it on the wall, the bubble shows level, mark two points.")
def s():
    r = S(-66, 10, .84).sciana(0)
    g = gladko(R(260, 34, 8).union(affinity.translate(R(70, 34, 8), 0, 16)), 3).difference(unary_union([P(x, 0, 2.4) for x in range(-110, 111, 20) if abs(x) > 20])).difference(affinity.translate(R(46, 13, 6), 0, 16))
    r.d(prism(g, 0, 5).rotate((90, 0, 0)))
    r.k("zielony", fazowany(R(45, 12, 5.8), 0, 4, 1).rotate((90, 0, 0)).translate((0, 0, 16))).k("papier", kula(4.6, 0, -4, 16.5, s=(1.7, .5, .8))).k("ziemia", klocek(-9, -8, -4.4, -3.8, 10, 22), klocek(8, 9, -4.4, -3.8, 10, 22))
    r.k("zolty", rura([(110, -6, 0), (150, -74, 44)], 3.6, 8)).k("jasne", Manifold.batch_hull([kula(3.4, 110, -6, 0, 10), kula(.8, 107, -1, -3.4, 8)]))
    r.k("drewno", przod(box(-95, -190, 95, -50).difference(box(-82, -177, 82, -63)), 2, 16).mirror((0, 1, 0))).k("niebo", klocek(-82, 82, -8, -4, -177, -63)).k("zielony", przod(Polygon([(-82, -177), (82, -177), (82, -140), (40, -100), (10, -135), (-30, -95), (-82, -145)]), 8, 10).mirror((0, 1, 0)))
    return r


@scena("Trzymak do gwoździa", "Przy wbijaniu: palce są daleko od młotka.", "When hammering: your fingers are far from the hammer.")
def s():
    r = S(-50, 26, .82).blat(0, "drewno", y1=500).t("jasne", klocek(-4000, 4000, 500, 530, -4000, 4000))
    g = unary_union([LineString([(0, 0), (150, 0)]).buffer(9), P(0, 0, 15), P(150, 0, 15)]).difference(Polygon([(-1.2, 0), (1.2, 0), (6, -30), (-6, -30)])).difference(P(0, 0, 2.2)).difference(P(150, 0, 8))
    r.d(fazowany(gladko(g, 1), 14, 21, 1).rotate((0, 0, 24)))
    r.k("metal", gwozdz(58).translate((0, 0, -6)))
    # mlotek nad gwozdziem, glowa w dol
    r.k("metal", (walec(15, -34, 0) + Manifold.batch_hull([klocek(-13, 13, -13, 13, 0, 24), klocek(-11, 11, -11, 11, 26, 30)]) + Manifold.batch_hull([klocek(-11, 11, -11, 11, 28, 30), klocek(-11, 11, -2, 2, 70, 72)])).rotate((0, 14, 0)).translate((-20, 0, 126)))
    return r.k("jasne", rura([(-20, 0, 138), (-250, 0, 196)], 11, 24))


@scena("Trójnóg do malowania", "Pod drzwiczkami albo deską: malujesz drugą stronę, zanim pierwsza wyschnie.", "Under a door or a board: paint the second side before the first is dry.")
def s():
    r = S(-56, 22, .86).blat(0, "karton")
    p = lambda x, y: suma(Manifold.batch_hull([kula(2.4, 0, 0, 44, 10), klocek(-3, 3, 24, 30, 0, 3)]).rotate((0, 0, 120 * i)) for i in range(3)).translate((x, y, 0)) + prism(P(0, 0, 27).difference(P(0, 0, 22)), 0, 4).translate((x, y, 0))
    r.d(*[p(x, y) for x in (-130, 130) for y in (-80, 80)], p(-215, -120))
    r.k("jasne", klocek(-180, 180, -115, 115, 46.5, 64)).k("turkus", klocek(-180, 60, -115, 115, 64, 65.4), *[klocek(60, 78 + int(8 * np.sin(i)), -115 + 23 * i, -92 + 23 * i, 64, 65.4) for i in range(10)])
    r.k("drewno", rura([(74, -8, 82), (170, 60, 128)], 7)).k("metal", klocek(48, 74, -30, 14, 72, 86).rotate((0, 0, 0))).k("turkus", Manifold.batch_hull([klocek(50, 72, -28, 12, 70, 72), klocek(34, 46, -26, 10, 65, 66)]))
    return r.k("metal", (walec(42, 0, 76) - walec(39.5, 4, 90)).translate((235, -90, 0))).k("turkus", walec(39, 4, 58, 235, -90))


# ---------- rosliny, piwnica, biuro, zwierzaki ----------
@scena("Doniczka z podwójnym dnem", "Na parapecie: wlewasz wodę z boku i roślina pije sama. Widok z wyciętą ćwiartką.", "On the windowsill: fill it from the side and the plant drinks by itself. A quarter is cut away.")
def s():
    r = S(-50, 14).pokoj(0, 170, "bialy", "sciana")
    w = klocek(0, 200, -200, 0, -10, 400)
    z = obrot([(0, 0), (62, 0), (66, 4), (74, 130), (70, 130), (62, 5), (0, 5)], 96)
    wk = obrot([(0, 34), (18, 34), (18, 8), (21, 8), (21, 38), (61, 38), (69, 126), (76, 126), (76, 130), (66, 130), (58, 42), (0, 42)], 96)
    r.d(z - w, wk - w)
    r.k("ziemia", (walec(57.5, 42, 114, r2=65) + walec(17.5, 9, 43)) - w).k("ekran", (walec(61, 5.2, 26) - walec(21.2, 0, 60)) - w)
    r.k("zielony", roslina(-6, 6, 108, 170, 13, 21, 2))
    return r.k("metal", obrot([(0, 0), (42, 0), (45, 4), (45, 84), (42, 84), (42, 4), (0, 4)], 48).translate((-170, 30, 0)), rura([(-130, 30, 20), (-84, 12, 96)], 5), rura(krzywa([(-206, 38, 14), (-240, 44, 40), (-236, 42, 80), (-206, 38, 80)], 16), 4))


@scena("Kolec do butelki", "W doniczce przed wyjazdem: zwykła butelka podlewa powoli.", "In a pot before a trip: a plain bottle waters slowly.")
def s():
    r = S(-58, 12, .86).pokoj(0, 300, "drewno", "sciana")
    a, z = donica(95, 120)
    r.k("glina", a).k("ziemia", z).k("zielony", roslina(-28, 22, 108, 210, 12, 24, 4))
    b, n = butla(30, 200, 12)
    T = lambda q: q.translate((0, 0, -200)).rotate((180, 0, 0)).rotate((0, 9, 0)).translate((36, -36, 158))
    r.k("szklo", T(b)).k("ekran", T(obrot([(0, 40), (28, 40), (28, 140), (10, 172), (0, 172)], 48)))
    r.d(T(walec(17, 178, 206, n=24)), T(walec(13, 204, 262, r2=2.5)))
    k = walec(17, 0, 28, n=24) + walec(13, 27, 86, r2=2.5) - walec(12, -1, 20)
    return r.d(k.rotate((96, 0, 60)).translate((170, -90, 17)))


@scena("Drabinka do pnączy", "Wbijasz w doniczkę, a pnącze wspina się po szczeblach.", "Push it into the pot and the plant climbs the rungs.")
def s():
    r = S(-66, 10, .86).pokoj(0, 260, "jasne", "sciana")
    a, z = donica(68, 100)
    r.k("bialy", a).k("ziemia", z)
    L = [LineString([(0, 40), (0, 400)]), LineString([(-14, 40), (-52, 380)]), LineString([(14, 40), (52, 380)])] + [LineString([(-22 - 7 * i, 130 + 58 * i), (22 + 7 * i, 130 + 58 * i)]) for i in range(5)]
    r.d(przod(gladko(unary_union([l.buffer(3.2) for l in L]), 1), -3, 3))
    p = krzywa([(20, 6, 92), (30, -10, 150), (-22, -9, 200), (26, 9, 250), (-34, -10, 300), (10, -9, 345), (36, 6, 372)], 80)
    li = Manifold.batch_hull([kula(1, 0, 0, 15, n=14, s=(12, 2, 15)), kula(1, 0, 0, 0, n=8)])
    q = np.random.default_rng(3)
    r.k("zielony", rura(p, 2, 8), *[li.rotate((float(q.uniform(20, 80)), 0, float(q.uniform(-120, 120)))).translate(p[i]) for i in range(3, len(p), 3)])
    return r.k("glina", donica(40, 60, 150, 20)[0]).k("zielony", *[kula(22, 150, 20, 74, s=(1, 1, 1.4))])


@scena("Klipsy do rur na ścianę", "W garażu albo piwnicy: kije, wędki i narty stoją pionowo.", "In the garage or basement: poles, rods and skis stand upright.")
def s():
    r = S(-56, 10, .88).sciana(0, "bialy").t("szary", klocek(-4000, 4000, -4000, 0, -470, -440))
    X, R_, K = (-120, -45, 25, 100), (16, 11, 8, 14), ("drewno", "zolty", "niebieski", "czerwony")
    for x, q, k in zip(X, R_, K):
        c = gladko(P(0, -q - 12, q + 5).difference(P(0, -q - 12, q + .4)).difference(Polygon([(0, -q - 12), (-q - 6, -3 * q - 26), (q + 6, -3 * q - 26)])).union(box(-14, -12, 14, 0)).difference(P(0, -q - 12, q + .4)), 1)
        for z in (-90, 90):
            r.d(prism(c, z - 11, z + 11).translate((x, 0, 0)), klocek(x - 24, x + 24, -5, 0, z - 11, z + 11)).k("metal", *[walec(4, 0, 1.6, n=20).rotate((90, 0, 0)).translate((x + d, -5, z)) for d in (-18.5, 18.5)])
        r.k(k, walec(q, -180, 180, x, -q - 12, n=32)).t(k, walec(q, -440, 400, x, -q - 12, n=32))
    return r


@scena("Pojemnik na śrubki pod półkę", "Pod półką w warsztacie: odkręcasz słoik i masz całe pudełko śrubek.", "Under a workshop shelf: unscrew the jar and you have the whole box of screws.")
def s():
    r = S(-60, -4, .86).sciana(0, "jasne").t("drewno", klocek(-900, 900, -170, 0, 0, 22)).k("kadr", klocek(-170, 170, -170, 0, 0, 22))
    q = np.random.default_rng(5)
    for i, x in enumerate((-108, 0, 108)):
        r.d((walec(44, -20, 0, x, -90, n=72) - walec(39.5, -30, -5, x, -90, n=72)))
        r.k("szklo", (obrot([(0, 0), (37, 0), (41, 4), (41, 84), (36, 92), (36, 104), (0, 104)], 64) - obrot([(0, 3), (34, 3), (38, 7), (38, 83), (33, 91), (33, 106), (0, 106)], 64)).translate((x, -90, -112)))
        s_ = (walec(1.7, 0, 18, n=8) + walec(4, 17, 20, n=6), walec(5.4, 0, 4, n=6) - walec(2.4, -1, 9, n=12), walec(1.3, 0, 26, n=8) + walec(3, 26, 27, n=10))[i]
        r.k("metal" if i != 1 else "zolty", *[s_.rotate((float(q.uniform(0, 180)), float(q.uniform(0, 180)), 0)).translate((x + float(d * np.cos(a)), -90 + float(d * np.sin(a)), -106 + float(h))) for a, d, h in zip(q.uniform(0, 6.3, 46), q.uniform(0, 29, 46), q.uniform(6, 46, 46))])
    return r


@scena("Uchwyt na piłki", "Na ścianie w garażu albo pokoju: piłki nie turlają się po podłodze.", "On the wall of the garage or a bedroom: balls stop rolling around.")
def s():
    r = S(-52, 14, .86).sciana(0, "sciana")
    for x, k, q in ((-125, "czerwony", 100), (125, "bialy", 100)):
        r.d(fazowany(P(x, -112, 78, 96).difference(P(x, -112, 68, 96)), -14, 0, 1.5), bok(gladko(Polygon([(0, 36), (0, -60), (-8, -60), (-44, -14), (-44, 0), (-10, 0), (-8, 36)]), 2), x - 14, x + 14))
        z = float(np.sqrt(q ** 2 - 68 ** 2))
        r.k(k, kula(q, x, -112, z, 72))
        if k == "bialy":
            r.k("ziemia", *[(kula(q + .9, 0, 0, 0, 72) ^ prism(P(0, 0, 30, 2).buffer(0), 0, 200)).rotate(a).translate((x, -112, z)) for a in ((0, 0, 0), (62, 0, 0), (62, 0, 72), (62, 0, -72), (118, 0, 36), (118, 0, -36), (118, 0, 0))])
        else:
            r.k("ziemia", *[(obrot([(q - 2, -1.6), (q + .9, -1.6), (q + .9, 1.6), (q - 2, 1.6)], 72)).rotate(a).translate((x, -112, z)) for a in ((0, 0, 0), (90, 0, 20), (0, 90, 20))])
    return r


@scena("Tacki na dokumenty jedna na drugiej", "Na biurku: do zrobienia, w toku, do schowania.", "On the desk: to do, in progress, to file.")
def s():
    r = S(-58, 24, .86).pokoj(0, 330, "jasne", "sciana")
    q = np.random.default_rng(2)
    for i in range(3):
        z = 78 * i
        g = R(236, 316, 10)
        m = (prism(g, z, z + 3) - prism(unary_union([Polygon([(x - 13, y), (x, y - 22), (x + 13, y), (x, y + 22)]) for x in range(-80, 81, 40) for y in range(-110, 111, 55)]), z - 1, z + 9)) + prism(g.difference(g.buffer(-3)).difference(box(-70, -200, 70, -100)), z, z + 34)
        r.d(m, *[klocek(sx * 112 - 6, sx * 112 + 6, sy * 140 - 14, sy * 140 + 14, z, z + 78) for sx in (-1, 1) for sy in (-1, 1) if i < 2])
        r.k("papier", *[klocek(-105, 105, -148, 148, 0, 1.2).rotate((0, 0, float(q.uniform(-2, 2)))).translate((0, 0, z + 4 + 1.6 * j)) for j in range((9, 5, 3)[i])])
    r.k("czerwony", klocek(-104, 104, -146, 146, 164, 166))
    return r.k("turkus", kubek().translate((210, -60, 0))).k("zolty", rura([(196, -62, 20), (188, -70, 150)], 3.6, 8)).k("czerwony", rura([(214, -56, 20), (226, -40, 145)], 3.6, 8))


@scena("Podajnik na taśmę klejącą kot", "Na biurku: ogon to taśma, odrywasz go o ząbki.", "On the desk: the tail is the tape, tear it off on the teeth.")
def s():
    r = S(-68, 18).pokoj(0, 240, "jasne", "sciana")
    c = gladko(unary_union([affinity.scale(P(0, 0, 1), 74, 52).buffer(0), box(-74, -46, 66, 0), P(-68, 44, 34), Polygon([(-98, 58), (-94, 96), (-70, 74)]), Polygon([(-66, 76), (-44, 96), (-38, 56)]), Polygon([(50, -46), (100, -46), (100, -8), (50, 8)])]).intersection(box(-200, -46, 200, 200)), 3)
    c = affinity.translate(c, 0, 46)
    b = c.difference(affinity.translate(P(0, 0, 36), 6, 48))
    r.d(przod(b, -16, -12), przod(b, 12, 16), przod(c.intersection(box(-200, 0, 200, 12)), -16, 16), walec(12.6, -14, 14).rotate((90, 0, 0)).translate((6, 0, 48)), przod(c.intersection(box(-200, 0, -46, 200)), -16, 16))
    r.k("zolty", (walec(33, -9, 9) - walec(13, -20, 20)).rotate((90, 0, 0)).translate((6, 0, 48)), przod(LineString([(6, 80.4), (98, 42)]).buffer(.6), -9, 9))
    r.d(*[przod(Polygon([(98, 34), (102, 42), (96, 40)]), y, y + 2.4) for y in np.arange(-14, 12, 3.2)])
    oc = lambda y0, y1: przod(LineString([(-78, 92), (-74, 88.5), (-69, 88.5), (-65, 92)]).buffer(1.1), y0, y1)
    return r.k("papier", oc(15.6, 16.6), przod(LineString([(-94, 82), (-108, 85)]).buffer(.6), 15.8, 16.6), przod(LineString([(-94, 78), (-108, 77)]).buffer(.6), 15.8, 16.6)).k("czerwony", klocek(-60, 70, -120, -50, 0, 34)).k("zolty", klocek(-61, 71, -92, -80, -.5, 34.6) + klocek(-2, 10, -121, -49, -.5, 34.6))


@scena("Kalendarz wieczny z kostek", "Na biurku albo półce: przekładasz kostki, papieru nie potrzebujesz.", "On the desk or a shelf: swap the cubes, no paper needed.")
def s():
    r = S(-66, 20).pokoj(0, 240, "drewno", "sciana")
    r.d(fazowany(R(130, 74, 8), 0, 28, 2) - klocek(-56, 56, -28, 28, 10, 60))
    k = fazowany(R(52, 52, 4), 0, 52, 2)
    T = lambda x: (x, 0, 28)
    for x, t in ((-27.5, "2"), (27.5, "6")):
        r.k("bialy", k.translate((x, 0, 28))).k("ziemia", prism(affinity.translate(napis(t, 34), 0, -17), 0, 1).rotate((90, 0, 0)).translate((x, -26, 54)), prism(affinity.translate(napis("0", 34), 0, -17), 0, 1).translate((x, 0, 79.6)))
    r.k("papier", prism(affinity.translate(napis("12", 15), 0, -7.5), 0, .8).rotate((90, 0, 0)).translate((0, -36.6, 14)))
    r.k("glina", donica(34, 56, 130, 40)[0]).k("zielony", roslina(130, 40, 46, 90, 10, 11, 6))
    return r


@scena("Podwyższona miska: stojak", "W kuchni na podłodze: kot je, nie schylając głowy.", "On the kitchen floor: the cat eats without bending down.")
def s():
    r = S(-58, 22).pokoj(0, 260, "podloga", "bialy")
    g = R(260, 130, 50)
    X = (-62, 62)
    m = Manifold.batch_hull([prism(g.buffer(6), 0, 4), prism(g, 92, 96)]) - Manifold.batch_hull([prism(g.buffer(1), -1, 1), prism(g.buffer(-5), 88, 90)])
    m -= suma(walec(52, 60, 120, x, 0) for x in X)
    kk = lambda x, z: unary_union([P(x, z, 11), *[P(x + dx, z + dz, 5) for dx, dz in ((-14, 11), (-5, 18), (5, 18), (14, 11))]])
    m -= przod(unary_union([kk(-62, 40), kk(0, 40), kk(62, 40)]), -200, 0)
    r.d(m)
    mi = obrot([(0, 58), (38, 58), (50, 94), (60, 97), (60, 99), (49, 97), (37, 61), (0, 61)], 72)
    r.k("metal", *[mi.translate((x, 0, 0)) for x in X])
    q = np.random.default_rng(1)
    r.k("glina", *[kula(5, X[0] + float(d * np.cos(a)), float(d * np.sin(a)), 74 + float(h), 12, (1, 1, .7)) for a, d, h in zip(q.uniform(0, 6.3, 60), 36 * np.sqrt(q.uniform(0, 1, 60)), q.uniform(-4, 10, 60))])
    return r.k("ekran", walec(43, 61, 80, X[1], 0, r2=46))


@scena("Tor na piłeczkę", "Na podłodze w salonie: kot pcha piłeczkę łapą, a ona nie ucieka pod kanapę.", "On the living room floor: the cat bats the ball and it never rolls under the sofa.")
def s():
    r = S(-56, 34, .84).pokoj(0, 330, "podloga", "sciana")
    t = obrot([(68, 0), (142, 0), (146, 4), (146, 44), (128, 50), (126, 46), (140, 40), (140, 8), (72, 8), (72, 40), (84, 46), (82, 50), (66, 44), (66, 4)], 120)
    r.d(t, prism(P(0, 0, 70).difference(unary_union([przes(platek(16, 58, 26, 1), 0, 0, 60 * i) for i in range(6)])), 0, 5))
    r.k("czerwony", kula(19, 70, -80, 27)).k("zolty", kula(19, -104, 20, 27))
    ko = Manifold.batch_hull([kula(20, 180, -60, 60), kula(17, 118, -64, 74)]) + Manifold.batch_hull([kula(17, 118, -64, 74), kula(15, 92, -72, 58)]) + Manifold.batch_hull([kula(20, 180, -60, 60), kula(40, 260, -40, 70)])
    return r.k("szary", ko).k("papier", kula(12, 84, -74, 52))


@scena("Drapaczka do czesania na róg", "Na rogu ściany albo framugi: kot ociera się i sam się czesze.", "On a wall corner or door frame: the cat rubs against it and brushes itself.")
def s():
    r = S(-45, 14, .84).t("sciana", klocek(-900, 0, 0, 900, -600, 900)).t("podloga", klocek(-4000, 4000, -4000, 4000, -190, -170)).t("bialy", klocek(-900, 12, -12, 900, -170, -90)).sciana(1500, "bialy")
    q = Polygon([(-50, 0), (0, 0), (0, 50), (6, 50), (14, 20), (14, -14), (-20, -14), (-50, -6)])
    m = prism(gladko(q, 1), -75, 75)
    for z in range(-64, 65, 12):
        for i in range(9):
            a = np.radians(-150 + 20 * i + 6 * ((z // 12) % 2) + 25)
            p = np.array([2 + 12 * np.cos(a), -2 + 12 * np.sin(a)])
            e = p + 15 * np.array([np.cos(a), np.sin(a)])
            m += rura([(p[0], p[1], z), (e[0], e[1], z)], 1.7, 8)
    r.d(m)
    k = Manifold.batch_hull([kula(34, 0, 0, 0, s=(1.7, 1, 1)), kula(30, 60, 0, 4)]) + kula(29, 116, 0, 34, s=(1.05, 1, .95)) + Manifold.batch_hull([kula(28, 66, 0, 6), kula(20, 104, 0, 26)]) + suma(rura([(x, y, -10), (x, y, -72)], 9) for x in (-28, 66) for y in (-14, 14)) + rura(krzywa([(-50, 0, 10), (-88, 0, 30), (-100, 0, 80), (-86, 0, 108)], 20), 8) + suma(Manifold.batch_hull([kula(8, 112, 14 * s_, 56), kula(2, 112, 21 * s_, 78)]) for s_ in (-1, 1))
    return r.k("szary", k.rotate((0, 0, 225)).translate((112, 72, -89)))


def eksport(nazwa, plik):
    s_ = SCENY[nazwa][0]()
    W = {"kamera": np.array(s_.kam, float)}
    n = 0
    druk = suma(m for k, m, _ in s_.L if k == "druk")                       # jedna bryla, bez pokrywajacych sie scian
    for k, m, l in [("druk", druk, True)] + [q for q in s_.L if q[0] != "druk"]:
        g = m.to_mesh()
        if len(g.tri_verts) == 0:
            print("PUSTE", nazwa, k)
            continue
        W[f"v{n}"], W[f"t{n}"], W[f"k{n}"], W[f"l{n}"] = np.asarray(g.vert_properties[:, :3], np.float32), np.asarray(g.tri_verts), k, l
        n += 1
    np.savez(plik, n=n, **W)


def numery():
    n, w = 101, {}
    for p in "1234":
        for l in (TU / f"{p}.txt").read_text(encoding="utf-8").splitlines():
            if l and not l.startswith("# "):
                w[l.split("|")[0]] = (n, l.split("|"))
                n += 1
    return w


if __name__ == "__main__":
    N = numery()
    brak = [k for k in SCENY if k not in N]
    assert not brak, brak
    for k in [q for q in SCENY if not sys.argv[2:] or str(N[q][0]) in sys.argv[2:]]:
        try:
            eksport(k, f"{sys.argv[1]}/{N[k][0]}.npz")
        except Exception as e:
            import traceback
            print("BLAD", N[k][0], k, repr(e)[:150], traceback.format_exc().splitlines()[-4:-2])
    print(len(SCENY), "scen")
