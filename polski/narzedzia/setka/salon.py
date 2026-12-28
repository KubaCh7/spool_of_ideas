"""276-425: salon, sypialnia, kable, okna, meble."""
from .domowe import *  # noqa: F403


@dom(301, "Trzy komory 56 x 40 mm na piloty, telefon albo okulary. Szeroka podstawa nie daje mu się przewrócić.",
     "Three compartments, 56 x 40 mm each, for remotes, a phone or glasses. The wide base keeps it from tipping.", kam=(-60, 24))
def piloty():
    g = R(180, 44, 8)
    m = fazowany(R(190, 84, 12), 0, 2.4, .6) + fazowany(g, 0, 92, .8).trim_by_plane((0, 0, -1), -88) - prism(g.buffer(-1.6, 16), 2, 99)
    m += klocek(-30, -28.4, -21, 21, 1, 80) + klocek(28.4, 30, -21, 21, 1, 80)
    q = unary_union([siatka(box(x - 25, 10, x + 25, 84), 15, 2.8, 1.5, 2) for x in (-59, 0, 59)])
    m += suma(bok(Polygon([(s * 21, 2), (s * 41, 2), (s * 21, 26)]), x - 1.2, x + 1.2) for x in (-70, 0, 70) for s in (-1, 1))
    return [("stojak|stand", m - przod(q, -30, -18))]


@dom(305, "Na podłokietnik szerokości 17 cm (`W`). Zmierz swój. Obrączkę wciśnij kołkami od góry, kubek do 86 mm stoi w środku.",
     "For an arm 17 cm wide (`W`). Measure yours. Press the ring in from above, a mug up to 86 mm stands inside it.", kam=(-52, 30), tyl=False)
def podlokietnik():
    W = 170.0
    zew, wew = (gladko(box(-W / 2 - d, -300, W / 2 + d, d2), r) for d, d2, r in ((4.4, 4, 32), (1, 0, 29)))
    g = zew.difference(wew).intersection(box(-200, -92, 200, 20)).union(box(-52, -.2, 52, 4))
    m = prism(g, 0, 98)
    K = [(43 * np.cos(q), 43 * np.sin(q)) for q in np.radians((90, 210, 330))]
    m -= suma(walec(2.62, -9, 9, n=8).rotate((90, 0, 0)).translate((x, 0, 49 + y)) for x, y in K)
    p = fazowany(P(0, 0, 47, 96).difference(P(0, 0, 43.4, 96)).union(unary_union([P(x, y, 4.4) for x, y in K])).difference(P(0, 0, 43.4, 96)), 0, 8, .8)
    p += suma(walec(2.5, 7.9, 11.4, x * 1.02, y * 1.02, r2=2.3, n=32) for x, y in K)
    m -= suma(walec(2.62, -9, 9, n=8).rotate((90, 0, 0)).translate((x * 1.02, 0, 49 + y * 1.02)) for x, y in K)
    wid = m.transform(XZ).translate((0, 49, 0)) + p.rotate((180, 0, 0)).translate((0, 0, 12.1))
    return [("nakladka|saddle", m), ("obraczka|ring", p)], wid


def _kot(h=150):
    k = h / 150
    g = unary_union([affinity.scale(P(0, 0, 1), 38, 46).buffer(0), affinity.translate(affinity.scale(P(0, 0, 1), 26, 50), 14, 58), affinity.translate(affinity.scale(P(0, 0, 1), 25, 21), 24, 112),
                     Polygon([(3, 116), (7, 148), (22, 130)]), Polygon([(26, 131), (42, 148), (47, 116)]), Polygon([(16, 0), (40, 0), (36, 60), (16, 60)]), krzywa2([(-28, 8), (-56, 9), (-70, 26), (-60, 44)], 40).buffer(6.5)])
    return affinity.scale(gladko(g.intersection(box(-200, 0, 200, 400)), 2), k, k, origin=(0, 0))


@dom(310, "Blaszka wchodzi pod książki i ich ciężar trzyma podpórkę. Figurki są puste w środku, więc można dosypać do nich monet albo śrubek.",
     "The flat foot goes under the books and their weight holds it. The figures are hollow, so you can add coins or bolts for weight.", kam=(-70, 14))
def podporki():
    c = _kot(132).difference(box(31, -9, 200, 300)).union(box(29, 0, 32, 112))
    a = fazowany(c, 0, 42, .8) - prism(c.buffer(-3), 2.4, 60) + prism(box(28, 0, 88, 2.6), 0, 42)
    o = gladko(unary_union([krzywa2([(3, 4), (28, 6), (56, 22), (68, 52), (58, 82), (36, 86)], 60).buffer(8), Polygon([(0, 0), (40, 0), (0, 40)])]), 2).intersection(box(0, 0, 200, 200)).union(box(0, 0, 3, 90))
    b = fazowany(o, 0, 42, .8) - prism(o.buffer(-3), 2.4, 60) + prism(box(-56, 0, 2, 2.6), 0, 42)
    A, B = (q.transform(XZ).mirror((0, 1, 0)).mirror((0, 1, 0)) for q in (a, b))
    return [("kot|cat", a), ("ogon|tail", b)], A.translate((-60, 0, 0)).mirror((0, 1, 0)) + B.translate((60 + 32, 0, 0)).mirror((0, 1, 0))


@dom(326, "Zakładasz na bok łóżka grubości do 26 mm (`T`). Zmierz swój. Tackę wciśnij na ząbki wsporników. Do około kilograma, na wydruku jeszcze niesprawdzone.",
     "Hangs on a bed side up to 26 mm thick (`T`). Measure yours. Press the tray onto the tabs of the brackets. Up to about a kilo, not yet tested on a real print.", kam=(-50, 26), zmiany={**TYL, "wall_loops": "4"})
def polka_lozko():
    T = 26.0
    g = unary_union([box(-5, -78, 0, 5), box(-5, 0, T + 5, 5), box(T + .4, -34, T + 5, 5), box(-112, -30, 0, -25), Polygon([(-5, -78), (-5, -27), (-104, -27), (-104, -31)])])
    g = g.difference(gladko(Polygon([(-11, -62), (-11, -35), (-66, -35)]), 1.5)).union(box(-94, -27, -76, -22.8)).union(box(-34, -27, -16, -22.8)).union(P(T + .6, -30, 1.2))
    m = profil(g, 5)
    q = R(154, 110, 10)
    t = prism(q, 0, 2.2) + prism(q.difference(q.buffer(-1.8)), 2, 13)
    t -= suma(klocek(s * 55 - 2.6, s * 55 + 2.6, y - 9.12, y + 9.12, -1, 5) for s in (-1, 1) for y in (-26, 34))
    return wiele("wspornik|bracket", m, 2) + [("tacka|tray", t)], suma(stoi(m, s * 55 - 2.5) for s in (-1, 1)) + t.translate((0, -59, -25))


def _hak_kieszen(prof, gl=50.0, sz=22.0):
    return profil(prof, sz, .5)


@dom(327, "Długie ramiona haków wsuwasz pod materac, krótkie w kanały z tyłu kieszeni. Mieści książkę do 16 cm szerokości, telefon i okulary.",
     "The long arms go under the mattress, the short ones into the channels at the back. Fits a book up to 16 cm wide, a phone and glasses.", kam=(-52, 22))
def ksiazka_lozko():
    m = kieszen(172, 44, 130, (-55, 55))
    h = _hak_kieszen(unary_union([box(0, -50, 4.2, 4), box(0, 0, 150, 4), Polygon([(4, 0), (14, 0), (4, -10)])]))
    return [("kieszen|pocket", m)] + wiele("hak|hook", h, 2), m + suma(stoi(h, x - 11, 22.6, 130) for x in (-55, 55))


@dom(330, "Na blat do 24 mm (`T`). Trzy kable wciskasz od przodu, wtyczki zostają na górze.",
     "For a top up to 24 mm thick (`T`). Snap three cables in from the front, the plugs stay on top.", kam=(-40, 30), zmiany={**TYL, "wall_loops": "4"})
def kabel_lozko():
    T = 24.0
    g = unary_union([box(-46, 0, 14, 4.6), box(0, -T - 5, 5, 4.6), box(-34, -T - 4.8, 5, -T - .4), P(-32, -T - .5, 1.3), box(4, -6, 15, 4.6)])
    m = profil(g, 62, .8)
    for z in (11, 28, 45):
        m -= prism(P(9.5, z, 2.9).union(affinity.rotate(box(9.5, z - 1.8, 26, z + 1.8), 45, origin=(9.5, z))), -30, 30).transform(np.array([[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0]], float))
    return [("uchwyt|holder", m)], m.transform(XZ)


@dom(351, "Na listwę grubości 16 mm (`L`). Cienki język wchodzi za listwę od góry, kabel do 6 mm wciskasz w oczko. Dziesięć sztuk.",
     "For a skirting board 16 mm thick (`L`). The thin tongue slides behind the board from above, a cable up to 6 mm snaps into the ring. You get ten.", kam=(-40, 28), tyl=False)
def listwa_kabel():
    L = 16.0
    g = unary_union([box(0, -15, 1.3, 2), box(-L - 2, 0, 1.3, 2.2), box(-L - 2, -16, -L, 2.2), P(-L - 5.6, -11, 5.2)]).difference(P(-L - 5.6, -11, 3.2)).difference(Polygon([(-L - 5.6, -11), (-L - 12, -2), (-L - 5, -1)]))
    m = prism(gladko(g, .3), 0, 10)
    return wiele("zaczep|clip", m, 10), rowno([m] * 10, 34, 5, 26)


@dom(354, "Oczko wciskasz na kabel do 7 mm. Sześć znaków: prąd, telefon, muzyka, światło, dom i ustawienia.",
     "Snap the ring onto a cable up to 7 mm thick. Six signs: power, phone, music, light, home and settings.", kam=(-80, 52), tyl=False)
def metki():
    out = []
    for i, z in enumerate("⚡☎♪☀⌂⚙"):
        g = gladko(R(40, 28, 5).union(P(25, 0, 6.4)), 1).difference(P(25, 0, 3.6)).difference(Polygon([(25, 0), (40, -7), (40, 7)]))
        out.append((f"metka_{i + 1}|tag_{i + 1}", profil(g, 3.2, .5) - prism(przes(symbol(z, 17), -3, 0), 2.2, 9)))
    return out, rowno([m for _, m in out], 58, 3, 38)


@dom(355, "Ramkę zakładasz na gniazdko, a zasilacz wtyka się przez otwór 46 mm i ją trzyma. Zmierz zasilacz, zanim wydrukujesz (`O`).",
     "The frame goes over the socket and the charger plugs in through the 46 mm opening and holds it. Measure your charger first (`O`).", kam=(-52, 26))
def gniazdko():
    O = 46.0
    m = fazowany(gladko(R(92, 92, 10), 1), 0, 3, .6) - prism(R(O, O, 5), -1, 9)
    m += klocek(-80, 80, 42, 46, 0, 82) + suma(bok(Polygon([(43, 2), (O / 2 + 3, 2), (43, 58)]), x - 1.5, x + 1.5) for x in (-34, 34))
    m += bok(Polygon([(45, 70), (55, 80), (55, 82), (45, 82)]), -80, 80)
    m = m ^ (klocek(-99, 99, -99, 40, -1, 99) + prism(R(160, 164, 12).union(box(-80, -82, 80, 60)), -1, 99).rotate((90, 0, 0)).translate((0, 60, 0)))
    return [("polka|shelf", m)], m.rotate((90, 0, 0))


@dom(380, "Liść kładziesz na zebranej zasłonie, a patyczek przewlekasz za nią przez oba otwory. Dwa komplety, na lewą i prawą stronę.",
     "Lay the leaf over the gathered curtain and thread the stick behind it through both holes. Two sets, for the left and right side.", kam=(-80, 40), tyl=False)
def zaslona():
    li = affinity.translate(platek(-82, 82, 74, 1), 0, 0)
    rowki = unary_union([LineString([(0, -70), (0, 70)]).buffer(1)] + [LineString([(0, -52 + 21 * i), (s * 40, -30 + 21 * i)]).buffer(.8) for i in range(6) for s in (-1, 1)]).intersection(li.buffer(-3))
    dz = [affinity.scale(P(0, y, 1), 9, 6, origin=(0, y)) for y in (-50, 50)]
    m = profil(li.difference(unary_union(dz)), 3.2, .7) - prism(rowki.difference(unary_union([d.buffer(2) for d in dz])), 2.4, 9)
    s_ = drazek(150, 3.6) + Manifold.sphere(6.5, 32).translate((75, 0, 3.6)).trim_by_plane((0, 0, 1), 0)
    s_ = s_.trim_by_plane((1, 0, .0), -75)
    return wiele("lisc|leaf", m, 2) + wiele("patyk|stick", s_, 2), m + m.translate((96, 0, 0)) + suma(s_.rotate((0, 0, 90)).translate((x, 0, -3.2)) for x in (0, 96))


@dom(388, "Na parapet grubości 22 mm (`T`). Wspornik obejmuje brzeg od góry i od dołu. Na doniczkę do około 1,5 kg, na wydruku jeszcze niesprawdzone. Drukuj z PETG, jeśli parapet grzeje się w słońcu.",
     "For a sill 22 mm thick (`T`). The bracket grips the edge from above and below. For a pot up to about 1.5 kg, not yet tested on a real print. Use PETG if the sill gets hot in the sun.", kam=(-46, 24), zmiany={**TYL, "wall_loops": "5"})
def parapet():
    T = 22.0
    g = unary_union([box(-112, 0, 52, 5), box(-6, -T - 7, 0, 5), box(-6, -T - 7, 46, -T - .5), Polygon([(-1, -T - 7), (-1, 1), (-106, 1), (-106, -2)]), P(44, -T - .6, 1.2)])
    g = g.difference(gladko(Polygon([(-12, -T + 2), (-12, -5), (-70, -5)]), 1.2)).union(box(-96, 3, -78, 7.3)).union(box(-34, 3, -16, 7.3))
    m = profil(g, 6)
    q = P(0, 0, 58, 96)
    t = prism(q, 0, 2.4) + prism(q.difference(q.buffer(-1.8)), 2.2, 10)
    t -= suma(klocek(s * 26 - 3.16, s * 26 + 3.16, y - 9.16, y + 9.16, -1, 5) for s in (-1, 1) for y in (-31, 31))
    t -= suma(klocek(s * 26 - 3.5, s * 26 + 3.5, y - 9.5, y + 9.5, -1, .4) for s in (-1, 1) for y in (-31, 31))         # miejsce na zaokraglenie u nasady zaczepow
    return wiele("wspornik|bracket", m, 2) + [("tacka|tray", t)], suma(stoi(m, s * 26 - 3) for s in (-1, 1)) + t.translate((0, -56, 5))


@dom(400, "Wciśnij kota w podstawkę i postaw na parapecie. Wysokość 19 cm. Efekt widać po zmroku, gdy w pokoju świeci się światło.",
     "Press the cat into the foot and stand it on the windowsill. 19 cm high. It works after dark, when the light is on inside.", kam=(-74, 8), tyl=False)
def cien():
    k = _kot(188)
    m = prism(k.union(box(-30, -5, 40, 6)), 0, 4)
    b = fazowany(R(110, 46, 12), 0, 8, 1) - klocek(-35.1, 35.1, -2.06, 2.06, 3, 20)
    return [("kot|cat", m), ("podstawka|foot", b)], b + m.transform(XZ).translate((-5, 2, 8))


@dom(410, "Dwa wkręty 4 mm w blat od spodu i gotowe. Plecak do około 6 kg, na wydruku jeszcze niesprawdzone. Blat musi mieć przynajmniej 18 mm.",
     "Two 4 mm screws up into the desktop and it is done. For a backpack up to about 6 kg, not yet tested on a real print. The desktop must be at least 18 mm thick.", kam=(-50, 14), zmiany={**TYL, "wall_loops": "6"})
def hak_blat():
    g = unary_union([box(-54, -6.5, 36, 0), krzywa2([(10, -4), (12, -34), (2, -52), (-18, -55), (-30, -42), (-30, -32)], 50).buffer(5), Polygon([(4, -6), (30, -6), (13, -24)])])
    m = profil(g, 26, 1.4)
    for x in (-45, 26):
        m -= (walec(2.4, -20, 20, n=24) + walec(2.4, -6.6, -3.4, r2=2.4, n=24)).rotate((90, 0, 0)).translate((x, 0, 13)) + (walec(5.4, 0, 60, n=32) + walec(7.6, 0, 60, n=4)).rotate((90, 0, 0)).translate((x, -6.5 + 2.6, 13)) + walec(5.0, 0, 3, r2=2.4, n=32).rotate((-90, 0, 0)).translate((x, -3.9, 13))
    return [("hak|hook", m)], stoi(m)


@dom(415, "Do kostki o wnętrzu 335 mm. Ten sam plik wydrukuj cztery razy: wychodzą cztery ścianki i cztery krzyżaki, które łączysz w plus. Inny wymiar: zmień `K`.",
     "For a cube 335 mm wide inside. Print the same file four times: you get four panels and four cross joints that make a plus. For another size change `K`.", kam=(-60, 26), tyl=False)
def kostka():
    K = 335.0
    L = K / 2 - 2.4
    g = box(0, 0, L, 230)
    m = prism(g.difference(siatka(box(12, 0, L, 230), 24, 4.4, 1.2, 8)), 0, 2.6)
    x = gladko(R(22, 22, 3), .5).difference(unary_union([przes(box(1.9, -1.42, 20, 1.42), 0, 0, 90 * i) for i in range(4)]))
    x = prism(x, 0, 50)
    wid = suma(m.transform(XZ).translate((2.2, 1.3, 0)).rotate((0, 0, 90 * i)) for i in range(4)) + suma(x.translate((0, 0, z)) for z in (0, 60, 120, 180))
    return [("scianka|panel", m), ("krzyzak|joint", x)], wid


@dom(416, "Na półkę albo bok regału grubości 18 mm (`T`). Haki wsuwasz w kanały z tyłu kieszeni. Mieści gazety, tablet do 19 cm i piloty.",
     "For a shelf or side panel 18 mm thick (`T`). The hooks slide into the channels at the back. Fits magazines, a tablet up to 19 cm wide and remotes.", kam=(-50, 22))
def boczna():
    T = 18.0
    m = kieszen(200, 46, 160, (-65, 65))
    h = _hak_kieszen(unary_union([box(0, -50, 4.2, 4), box(0, 0, T + 9, 4), box(T + 4.8, -24, T + 9, 4), P(T + 5, -21, 1.1)]))
    return [("kieszen|pocket", m)] + wiele("hak|hook", h, 2), m + suma(stoi(h, x - 11, 23.6, 160) for x in (-65, 65))
