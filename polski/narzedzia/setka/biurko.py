"""11-20: rzeczy na biurko. Krawedz nadstawki albo blatu ma 22 mm."""
from .wspolne import *  # noqa: F403

KR = 22.0                              # grubosc plyty, na ktora wchodza klipsy
szyna = lambda pkt, g: LineString(pkt).buffer(g / 2, 12)


def szczeka(gl=26.0, g=3.0):
    """Profil zacisku na krawedz plyty: plyta wchodzi od strony +x, y od 0 do KR."""
    p = box(-g, -g, gl, KR + .3 + g).difference(box(0, 0, gl + 1, KR + .3))
    return p.union(Polygon([(gl - 7, -.1), (gl - 3.5, 1.1), (gl, -.1)])).difference(Polygon([(gl - 1.6, KR + .2), (gl + 1, KR + .2), (gl + 1, KR + 2)]))


@projekt(11, "klipsy-na-kable", "cable-clips", 20, kam=(-70, 42),
         uz=("Wciśnij klips na krawędź płyty 22 mm, a kable wepnij od góry w obejmy. Inna grubość płyty: zmień `KR`.", "Push the clip onto the edge of a 22 mm board and snap the cables into the rings from above. For a different thickness change `KR`."))
def klipsy():
    g = szczeka()
    for y, r in ((17, 3.7), (4.5, 3.0)):
        x = -3 - r - 1.6
        g = g.union(P(x, y, r + 2.0)).union(box(x, y - 2, -1, y + 2)).difference(P(x, y, r)).difference(Polygon([(x - r * .62, y), (x + r * .62, y), (x + r * .8, y + r + 2.3), (x - r * .8, y + r + 2.3)]))
    m = fazowany(gladko(g, .4), 0, 10, .5)
    return [(f"klips_{i}|clip_{i}", m) for i in range(1, 5)]


@projekt(12, "oslona-na-srube", "bolt-cover", 20, zmiany={**TYL, **BRIM}, kam=(-60, 30),
         uz=("Nasuń na wystający gwint M8 od dołu. Trzy żeberka w środku trzymają osłonę na wcisk.", "Slide it onto the exposed M8 thread from below. Three ribs inside hold it by friction."))
def oslona():
    m = obrot([(0, 0), (6.5, 0), (8, 1.5), (8, 78), (10.5, 84), (10.5, 86), (0, 86)], 96) - obrot([(0, 2), (4.3, 2), (4.3, 83), (6.5, 87), (0, 87)], 64)
    m += suma(walec(.7, 1.9, 82, 4.75 * np.cos(a), 4.75 * np.sin(a), n=16) for a in np.radians((90, 210, 330)))
    m -= suma(prism(przes(R(1.6, 60, .7), 0, 0), 0, 3).transform(XZ).translate((0, -6.6, 42)).rotate((0, 0, k * 60)) for k in range(6))
    return [("oslona|cover", m)]


@projekt(13, "koszyk-na-listwe", "power-strip-basket", 20, zmiany={**TYL, "wall_loops": "4"}, kam=(-65, 32),
         uz=("Dwa ramiona wsuwasz na krawędź blatu 22 mm, mniej więcej 25 cm od siebie, i kładziesz na nich listwę. Miejsce na listwę: 76 mm szerokości.", "Slide the two arms onto the edge of a 22 mm desktop, about 25 cm apart, and lay the power strip across them. Room for a strip up to 76 mm wide."))
def koszyk():
    g = szczeka(48, 4.4).union(szyna([(14, -2.2), (14, -56), (97, -56), (97, -30)], 4.4)).union(szyna([(46, -2.2), (16, -26)], 3.6)).union(szyna([(97, -31), (92.5, -27)], 4.4))
    m = fazowany(gladko(g, .8), 0, 16, .6)
    return [("ramie_1|arm_1", m), ("ramie_2|arm_2", m)]


@projekt(14, "listwa-maskujaca", "cable-screen", 20, kam=(-75, 40),
         uz=("Dwa klipsy idą na krawędź płyty 22 mm, a panel wsuwasz w nie od góry. Paneli możesz dać kilka obok siebie.", "The two clips go onto the edge of a 22 mm board and the panel slides into them from above. Put several panels side by side if you need."))
def listwa():
    g = R(236, 84, 5)
    pan = prism(g.difference(siatka(g, 15, 3, 1.3, 6)), 0, 1.8)
    k = szczeka(30, 3.2).union(box(-12.2, -34, -3.1, KR + 3.5)).difference(box(-8.75, -30, -6.65, 40))
    k = fazowany(gladko(k, .3), 0, 14, .5)
    wid = pan.rotate((90, 0, 0)).translate((0, 0, 12)) + suma(k.rotate((90, 0, 0)).rotate((0, 0, 90)).translate((x, 7.7, 0)) for x in (-80, 66))
    return [("panel|panel", pan), ("klips_1|clip_1", k), ("klips_2|clip_2", k)], wid


@projekt(15, "podstawki-pod-glosniki", "speaker-wedges", 20, kam=(-60, 34),
         uz=("Głośnik stoi na kratownicy pochylonej o 8 stopni, niższy bok do Ciebie. Para, 110 x 130 mm każda.", "The speaker stands on a lattice tilted by 8 degrees, the lower side towards you. A pair, 110 x 130 mm each."))
def glosniki():
    g = R(110, 130, 9)
    t = np.tan(np.radians(8))
    m = prism(g.difference(g.buffer(-1.3)), 0, 40) + prism(g.buffer(-1).difference(siatka(g, 30, .9, 1.1, .5)), 0, 40)
    m = m ^ bok(Polygon([(-70, -1), (70, -1), (70, 10 + 130 * t), (-65, 10)]), -60, 60)
    lip = bok(Polygon([(-65, 0), (-61.6, 0), (-61.6, 15), (-64, 15), (-65, 14)]), -40, 40)
    return [("podstawka_1|wedge_1", m + lip), ("podstawka_2|wedge_2", m + lip)]


@projekt(16, "pionowy-stojak-na-laptopa", "vertical-laptop-stand", 20, zmiany={**TYL, "wall_loops": "4"}, kam=(-52, 26),
         uz=("Szczelina ma 18 mm. Zmierz zamkniętego laptopa: musi mieć mniej niż 17,5 mm.", "The slot is 18 mm. Measure your closed laptop: it must be under 17.5 mm."))
def laptop():
    b = R(140, 96, 9)
    m = fazowany(b, 0, 4, .7)
    sc = gladko(Polygon([(-58, 0), (58, 0), (58, 40), (40, 66), (-40, 66), (-58, 40)]), 4)
    sc = sc.difference(siatka(sc, 12, 3.4, 1.5, 5))
    for y in (-22.5, 0):
        m += przod(sc, y, y + 4.5).translate((0, 0, 3.4))
    for x in (-48, 48):
        m += bok(Polygon([(-46, 3), (-22, 3), (-22, 34)]), x - 1.6, x + 1.6) + bok(Polygon([(34, 3), (4.4, 3), (4.4, 34)]), x - 1.6, x + 1.6)
    return [("stojak|stand", m)]


@projekt(17, "nozki-do-klawiatury", "keyboard-feet", 20, kam=(-60, 34),
         uz=("Dwie pary: niższa podnosi tył o 8 mm, wyższa o 16 mm. Klawiatura opiera się o próg, więc nie zjeżdża.", "Two pairs: the low one lifts the back by 8 mm, the high one by 16 mm. The keyboard rests against a lip so it doesn't slide."))
def nozki():
    out = []
    for i, h in enumerate((8, 8, 16, 16)):
        g = Polygon([(0, 0), (62, 0), (62, h + 9), (57, h + 9), (56, h + .6), (0, 2.6)])
        g = gladko(g, .6).difference(gladko(Polygon([(26, 3), (52, 3), (52, h - 1.5), (26, 1.6 + h * .3)]), .8) if h > 9 else Polygon())
        for k in range(6):
            g = g.difference(P(6 + 10 * k, -.5, 1.2, 16))
        out.append((f"nozka_{h}mm_{i % 2 + 1}|foot_{h}mm_{i % 2 + 1}", fazowany(g, 0, 16, .5)))
    return out


@projekt(18, "tacka-na-drobiazgi", "catch-all-tray", 20, kam=(-55, 38),
         uz=("Długa przegródka na długopisy, duża na klucze i portfel, mała z pełnym dnem na monety.", "A long compartment for pens, a big one for keys and a wallet, a small one with a solid floor for coins."))
def tacka():
    m = kosz(180, 110, 26, 12)
    q = siatka(box(-78, 1, 78, 24), 13, 2.6, 1.45, 3)
    m += przod(box(-89.6, 0, 89.6, 24).difference(q), 20, 20.87) + bok(box(-54.6, 0, 20.5, 24), 34, 34.87)
    return [("tacka|tray", m + klocek(34.5, 82, -48, 20.2, 0, .8))]


@projekt(19, "stojak-na-pada", "controller-stand", 20, kam=(-50, 24),
         uz=("Pad leży na dwóch łukach z progiem, a zwinięty kabel wieszasz na haczyku z tyłu.", "The controller rests on the two curved arms and the coiled cable hangs on the hook at the back."))
def pad():
    t = 6.5
    g = szyna([(0, t / 2), (100, t / 2)], t).union(szyna([(62, 3), (82, 76)], t)).union(szyna([(70, 32), (50, 28), (28, 34), (18, 48)], t)).union(szyna([(22, 3), (43, 29)], 4.5)).union(szyna([(80, 68), (98, 62), (104, 72)], 5))
    m = fazowany(gladko(g, 1.6), 0, 46, .8)
    lek = m.rotate((90, 0, 0)).rotate((0, 0, 90))
    return [("stojak|stand", m)], lek


@projekt(20, "koci-zwijacz-kabla", "cat-cable-winder", 16, kam=(-85, 55), tyl=False,
         uz=("Wciśnij początek kabla w szczelinę przy uchu, nawijaj w talii, a koniec wciśnij przy ogonie. Są dwie sztuki.", "Press the start of the cable into the slot by the ear, wind it around the waist and press the end in by the tail. You get two."))
def zwijacz():
    gl = affinity.scale(P(0, 24, 1), 19, 14.5)
    uszy = unary_union([Polygon([(s * 17.6, 27), (s * 14.5, 46), (s * 4, 36.5)]).buffer(1.2) for s in (-1, 1)])
    dol = affinity.scale(P(0, -24, 1), 21, 14)
    ogon = LineString([(16, -30), (27, -30), (31, -22), (27, -14)]).buffer(3.6, 16)
    g = gladko(unary_union([gl, uszy, dol, ogon, box(-9.5, -24, 9.5, 24)]), 1.4)
    for x, y, k in ((-19.5, 21, 0), (-20.5, -23, 0)):
        g = g.difference(box(x - 4, y - 1.6, x + 6, y + 1.6)).difference(P(x + 6, y, 2.1))
    m = fazowany(g, 0, 4.4, .8)
    f = [LineString([(s * 8 + 3.4 * np.cos(a), 24.5 + 2.4 * np.sin(a)) for a in np.linspace(np.pi, 2 * np.pi, 14)]).buffer(.55) for s in (-1, 1)]
    f += [Polygon([(-1.7, 20), (1.7, 20), (0, 18)]).buffer(.3)] + [LineString([(0, 18), (s * 1.8, 15.9), (s * 3.8, 16.8)]).buffer(.45) for s in (-1, 1)]
    f += [LineString([(s * 10, 19 - k), (s * 16, 19.6 - 2.4 * k)]).buffer(.4) for s in (-1, 1) for k in (0, 2)]
    f += [LineString([(s * 5, -34), (s * 5, -29)]).buffer(.45) for s in (-1, 1)]
    m -= prism(unary_union(f), 3.7, 9)
    return [("kot_1|cat_1", m), ("kot_2|cat_2", m)]
