"""61-70: fidgety."""
import importlib.util
from pathlib import Path
from .wspolne import *  # noqa: F403

_s = importlib.util.spec_from_file_location("fidgety_kolekcja", Path(__file__).resolve().parent.parent / "kolekcja" / "fidgety.py")
F = importlib.util.module_from_spec(_s)
_s.loader.exec_module(F)
RAZ = ("Wychodzi z drukarki już złożone. Za pierwszym razem poruszaj delikatnie, aż części puszczą.", "It comes off the printer already assembled. Move it gently the first time until the parts break free.")


@projekt(61, "koci-klikacz", "cat-clicker", 20, zmiany={**TYL, "wall_loops": "4"}, kam=(-85, 55), tyl=False,
         uz=("Naciskasz głowę kciukiem, dwa języczki przeskakują przez garbki i klika. Sprężyny są wydrukowane razem z resztą, nic nie składasz.", "Press the head with your thumb, two small tongues jump over bumps and it clicks. The springs are printed with the rest, nothing to assemble."))
def klikacz():
    r = R(54, 42, 8).difference(affinity.translate(R(46, 34.5, 5), 0, 0)).difference(box(-6, 10, 6, 30))
    st = box(-5.2, -13.6, 5.2, 26)
    gb = unary_union([Polygon([(s * 5, -8.2), (s * 6.35, -6.6), (s * 5, -5.0)]) for s in (-1, 1)])
    spr = []
    for s in (-1, 1):
        y0 = 14.0
        spr.append(LineString([(s * 4.8, y0), (s * 18.6, y0), (s * 19.6, y0 - 1.5), (s * 18.6, y0 - 3), (s * 9.4, y0 - 3), (s * 8.4, y0 - 4.5), (s * 9.4, y0 - 6), (s * 23.4, y0 - 6)]).buffer(.43, 12))
        spr.append(LineString([(s * 4.8, -1.2), (s * 18.6, -1.2), (s * 19.6, .3), (s * 18.6, 1.8), (s * 9.4, 1.8), (s * 8.4, 3.3), (s * 9.4, 4.8), (s * 23.4, 4.8)]).buffer(.43, 12))
        spr.append(LineString([(s * 11.5, -18.6), (s * 8.3, -5.6)]).buffer(.6, 12).union(Polygon([(s * 10.2, -13.2), (s * 5.75, -11.2), (s * 5.75, -10.6), (s * 9.3, -9.2)])))
    gl = affinity.scale(P(0, 38, 1), 17.5, 14).union(unary_union([Polygon([(s * 16, 41), (s * 14, 59), (s * 4, 50)]).buffer(1, 8) for s in (-1, 1)]))
    gl = gladko(gl, 1)
    g = unary_union([gladko(r, .6), st, gb, *spr])
    m = prism(g, 0, 8) + fazowany(gl, 0, 8, 1.0)
    f = [Polygon([(-2, 35.6), (2, 35.6), (0, 33.4)]).buffer(.4)]
    for s in (-1, 1):
        f += [LineString([(s * 7.4 + 3.2 * q, 39 + 2.1 * q * q) for q in np.linspace(-1, 1, 12)]).buffer(.6), LineString([(0, 33.2), (s * 2, 31.2), (s * 4.2, 32)]).buffer(.45)]
        f += [LineString([(s * 10.5, 35.4 - 2.2 * k), (s * 15.6, 36.2 - 3.4 * k)]).buffer(.4) for k in (0, 1)]
    return [("klikacz|clicker", m - prism(unary_union(f), 7.3, 9))]


@projekt(62, "kostka-fidget", "fidget-cube", 16, kam=(-55, 32),
         uz=(RAZ[0] + " Na środku pokrętło na wylot, w dwóch rogach wałki do kręcenia, na bokach fala, wgłębienie na kciuk, labirynt i grzebień.", RAZ[1] + " A dial goes right through the middle, two corners have rollers, and the sides have a wave, a thumb dish, a maze and a comb."))
def kostka():
    a, L = 38.0, .4
    m = Manifold.batch_hull([prism(R(a - 3, a - 3, 4), 0, .1), prism(R(a, a, 5), 1.5, a - 1.5), prism(R(a - 3, a - 3, 4), a - .1, a)])
    r = 11.5
    pr = [(0, 0), (r - .8, 0), (r, .8), (r, 6), (r - 5.5, 11.5), (r - 5.5, a - 11.5), (r, a - 6), (r, a + .6), (r - 1, a + 1.6), (0, a + 1.6)]
    w = obrot(pr, 96)
    d = obrot([(0, -1), (r + L + .2, -1), (r + L + .2, .3), (r + L, .6), (r + L, 6.2), (r - 5.5 + L, 11.7), (r - 5.5 + L, a - 11.7 - L), (r + L, a - 6.2 - L), (r + L, a + 9), (0, a + 9)], 96)
    w -= suma(walec(.9, a - 4, a + 5, (r + .3) * np.cos(q), (r + .3) * np.sin(q), n=16) for q in np.linspace(0, 2 * np.pi, 21)[:-1])
    w -= suma(walec(.9, -1, 4, (r + .3) * np.cos(q), (r + .3) * np.sin(q), n=16) for q in np.linspace(0, 2 * np.pi, 21)[:-1])
    m -= d
    kr = []
    for s in (-1, 1):                                                      # walki w dwoch rogach
        x = y = s * (a / 2 - 4.0)
        b = obrot([(0, 0), (3.1, 0), (4.2, a / 2), (3.1, a), (0, a)], 48)
        dz = obrot([(0, -1), (3.1 + L + .2, -1), (3.1 + L + .2, 0), (3.1 + L, .3), (4.2 + L, a / 2), (3.1 + L, a), (3.1 + L, a + 2), (0, a + 2)], 48)
        m -= dz.translate((x, y, 0))
        b -= suma(walec(.5, -1, a + 1, 4.1 * np.cos(q), 4.1 * np.sin(q), n=8) for q in np.linspace(0, 2 * np.pi, 13)[:-1])
        kr.append(b.translate((x, y, 0)))
    m -= Manifold.sphere(1, 64).scale((8.6, 3.0, 10)).translate((2.5, -a / 2 - .4, a / 2))                      # wglebienie na kciuk
    for i in range(6):                                                     # fala
        m -= walec(1.5, 5, a - 5, a / 2 + .5, -13 + 3.9 * i, n=20)
    lab = LineString([(-10, 8), (-10, 30), (2, 30), (2, 14), (-4, 14), (-4, 24)]).buffer(1.3, 8)
    m -= prism(lab, 0, 2.2).transform(np.array([[-1, 0, 0, 3], [0, 0, 1, a / 2 - 1.4], [0, 1, 0, 0]], float))
    for i in range(5):
        m -= przod(Polygon([(-9, 8 + 5 * i), (9, 8 + 5 * i), (9, 9.6 + 5 * i), (-9, 9.6 + 5 * i)]), 0, 1.6).rotate((0, 0, 90)).translate((-a / 2 + 1.2, 3, 0))
    m = max(m.decompose(), key=lambda q: q.volume())
    assert luz(m, w) > .3 and luz(m, kr[0]) > .3 and luz(w, kr[0]) > .5, (luz(m, w), luz(m, kr[0]), luz(w, kr[0]))
    return [("kostka|cube", m + w + kr[0] + kr[1], 4)]


@projekt(63, "waz-z-klinow", "wedge-snake", 20, osobne={f"kolek_{i}|pin_{i}": {"wall_loops": "4"} for i in range(1, 16)}, kam=(-60, 34), tyl=False,
         uz=("Łącz kliny kołkami, aż klikną: kołek trzyma, ale klin może się kręcić. Potem przekręcasz po ćwierć obrotu i układasz kształty.", "Join the wedges with the pins until they click: the pin holds but the wedge can turn. Then turn them a quarter at a time and fold shapes."))
def waz_klinow():
    a = 21.0
    g = Polygon([(0, 0), (a, 0), (0, a)])
    k = fazowany(gladko(g.buffer(0), .01).buffer(-.9).buffer(.9, 8), 0, a, .9)
    dz = lambda: walec(3.15, -1, 6.6, n=48) + obrot([(0, 3.4), (3.15, 3.4), (3.8, 4.1), (3.8, 5.6), (3.15, 6.6), (0, 6.6)], 48) + walec(3.7, -1, .5, n=48)
    k -= dz().rotate((90, 0, 0)).rotate((0, 0, 180)).translate((a / 2 - 1.2, 0, a / 2)) + dz().rotate((0, 90, 0)).translate((0, a / 2 - 1.2, a / 2))
    p = Polygon([(0, 0), (0, 2.15), (3.5, 2.15), (4.1, 3.0), (4.6, 3.0), (6.0, 1.7), (6.0, .7), (.9, .7), (.9, 0)])
    p = unary_union([affinity.scale(p, sx, sy, origin=(0, 0)) for sx in (-1, 1) for sy in (-1, 1)]).buffer(.01)
    kl = fazowany(p, 0, 3.9, .3)
    out = [(f"klin_{i + 1}|wedge_{i + 1}", k) for i in range(16)] + [(f"kolek_{i + 1}|pin_{i + 1}", kl) for i in range(15)]
    # obrazek: zygzak
    wid = Manifold()
    for i in range(16):
        q = k if i % 2 == 0 else k.rotate((0, 0, 180)).translate((a, a, 0))
        wid += q.translate((-(i // 2) * (a + .3) * 1.0 + (a + .3) * 4, (i // 2) * (a + .3) * 0 + (.25 if i % 2 else 0), 0))
    return out, wid


@projekt(64, "grzechotka", "ratchet", 20, zmiany={**TYL, "wall_loops": "3"}, kam=(-60, 38),
         uz=("Wciśnij pokrętło na trzpień, aż kliknie. W jedną stronę terkocze, w drugą trzyma.", "Push the knob onto the post until it clicks. It rattles one way and holds the other."))
def grzechotka():
    n, R1, R2 = 24, 17.2, 19.0
    z = []
    for i in range(n):
        a0, a1 = 2 * np.pi * i / n, 2 * np.pi * (i + 1) / n
        z += [(R2 * np.cos(a0), R2 * np.sin(a0)), (R1 * np.cos(a1 - .02), R1 * np.sin(a1 - .02))]
    k = fazowany(fala(23.6, .7, 12), 0, 10.4, .9) - prism(Polygon(z).buffer(0), 2.4, 20)
    t = walec(3.6, 2.3, 13.6) + obrot([(0, 10.7), (3.6, 10.7), (4.35, 11.5), (4.35, 12.1), (3.1, 13.8), (0, 13.8)], 64)
    k += t - klocek(-.9, .9, -9, 9, 5.5, 20) - klocek(-9, 9, -.9, .9, 5.5, 20)
    g = fazowany(fala(23.6, .7, 12), 0, 4, .9)
    rdz = [P(0, 0, 7)]
    for i in range(3):
        a = np.radians(np.linspace(10, 88, 20))
        rr = np.linspace(9.0, 16.3, 20)
        l = LineString([(5 * np.cos(a[0]), 5 * np.sin(a[0]))] + [(r * np.cos(q), r * np.sin(q)) for r, q in zip(rr, a)]).buffer(.75, 12)
        e = a[-1]
        nos = Polygon([(15.4 * np.cos(e - .13), 15.4 * np.sin(e - .13)), (18.5 * np.cos(e + .06), 18.5 * np.sin(e + .06)), (18.4 * np.cos(e + .09), 18.4 * np.sin(e + .09)), (15.6 * np.cos(e + .08), 15.6 * np.sin(e + .08))])
        rdz += [affinity.rotate(l.union(nos), 120 * i, origin=(0, 0))]
    g -= prism(unary_union(rdz[1:]).buffer(.8), -1, 9)                      # okna: sprezyny drukuja sie od samego stolu
    g += prism(unary_union(rdz), 0, 11.2)
    g += prism(unary_union([affinity.rotate(LineString([(5, 0), (9.0, 1.6)]).buffer(1.2), 120 * i, origin=(0, 0)) for i in range(3)]), 0, 11.2)
    g -= walec(3.85, -1, 30) + obrot([(0, -1), (4.9, -1), (4.9, 1.6), (3.85, 2.8), (0, 2.8)], 64)
    g = max(g.decompose(), key=lambda q: q.volume())
    wid = k + g.rotate((180, 0, 0)).translate((0, 0, 14.6 + 9))
    return [("podstawa|base", k), ("pokretlo|knob", g)], wid


@projekt(65, "suwak", "haptic-slider", 16, zmiany={**TYL, "wall_loops": "3"}, kam=(-55, 34),
         uz=("Wsuń wózek od rozciętego końca szyny, ściskając ten koniec palcami. Potem już nie spadnie i przeskakuje co 5 mm.", "Push the carriage on from the split end of the rail while squeezing that end. After that it stays on and jumps every 5 mm."))
def suwak():
    w = 9.0
    g = box(-52, -w, 52, w)
    for i in range(17):
        x = -40 + 5 * i
        g = g.difference(unary_union([Polygon([(x - 1.9, s * (w + .1)), (x, s * (w - 1.1)), (x + 1.9, s * (w + .1))]) for s in (-1, 1)]))
    g = g.union(unary_union([Polygon([(s * 47, t * (w - .1)), (s * 49, t * (w + 1.1)), (s * 50.6, t * (w + 1.1)), (s * 53, t * (w - 1)), (s * 53, 0), (s * 47, 0)]) for s in (-1, 1) for t in (-1, 1)]))
    g = g.difference(LineString([(38, 0), (60, 0)]).buffer(1.5)).difference(unary_union([P(x, 0, 3.2) for x in (-38, -26, -14, -2, 10, 22)]))
    s1 = fazowany(g, 0, 6, .5)
    o = R(30, 31, 5)
    c = fazowany(o, 0, 11, 1.2) - klocek(-40, 40, -w - .3, w + .3, 2.0, 8.4) - bok(Polygon([(-w - .3, 8.3), (w + .3, 8.3), (w - 1.6, 9.4), (-w + 1.6, 9.4)]), -40, 40)
    for t in (-1, 1):                                                      # sprezyste jezyczki z garbkiem
        y0, y1 = t * (w + .2), t * (w + 1.5)
        c -= klocek(-11, 11, min(y1, y1 + t * 1.2), max(y1, y1 + t * 1.2), -1, 20)
        c -= klocek(9.6, 11, min(y0 - t, y1 + t), max(y0 - t, y1 + t), -1, 20) + klocek(-11, 11, min(y0 - t, y1), max(y0 - t, y1), 7.6, 20)
        c += walec(1.5, 2.3, 7.2, 0, t * (w + .85), n=24) ^ klocek(-5, 5, -30, 30, 0, 20)
    c -= prism(unary_union([przes(R(16, 1.6, .7), 0, y) for y in (-6, -2, 2, 6)]), 10.2, 20)
    return [("szyna|rail", s1), ("wozek|carriage", c)], s1.translate((0, 0, 2.2)) + c.translate((-15, 0, 0))


@projekt(66, "stozki-spiralne", "spiral-cones", 20, kam=(-60, 22), tyl=False,
         uz=("Puść mniejszy stożek w większy: sam się wkręci, obracając się po drodze. Każdy można też kręcić na czubku jak bąka.", "Drop a smaller cone into a bigger one: it screws itself in, spinning on the way. You can also spin each one on its tip."))
def stozki():
    B = []
    for i, r in enumerate((26.0, 19.4, 12.8)):
        g = fala(r, r * .15, 5)
        h = 74 - 15 * i
        k = .1
        st = 150.0 * h / 74
        z = skret(g, h, st, skala=k)
        w = skret(g.buffer(-1.7), h * .93, st * .93, skala=1 - .93 * (1 - k) * 1.02).translate((0, 0, -.01)) if i < 2 else None
        m = z - w if w is not None else z - skret(g.buffer(-2.4), h * .6, st * .6, skala=.42).translate((0, 0, -.01))
        B.append(m.trim_by_plane((0, 0, -1), -(h - 1.2)))
    wid = B[0] + B[1].translate((52, 0, 0)) + B[2].translate((92, 0, 0))
    return [(f"stozek_{i + 1}|cone_{i + 1}", m) for i, m in enumerate(B)], wid


@projekt(67, "krecacy-sie-pierscien", "spinner-ring", 12, kam=(-60, 34), tyl=False,
         uz=(RAZ[0] + " Trzy rozmiary: 17, 19 i 21 mm w środku. Zmierz pierścionek, który pasuje, i wydrukuj tylko swój.", RAZ[1] + " Three sizes: 17, 19 and 21 mm inside. Measure a ring that fits and print only your size."))
def pierscien():
    out = []
    for i, d in enumerate((17, 19, 21)):
        r, h, c = d / 2, 7.6, .35
        a = obrot([(r + .3, 0), (r + 1.4, 0), (r + 2.3, h / 2), (r + 1.4, h), (r + .3, h), (r, h - .5), (r, .5)], 128)
        b = obrot([(r + 1.4 + c + .25, 0), (r + 1.4 + c + .25, .2), (r + 2.3 + c, h / 2), (r + 1.4 + c, h), (r + 3.9, h), (r + 4.6, h - .7), (r + 4.6, .7), (r + 3.9, 0)], 128)
        n = 20
        q = lambda s: suma(prism(Polygon([(-1.05, 0), (0, -2.3), (1.05, 0), (0, 2.3)]), 0, 2).transform(np.array([[0, 0, 1, r + 4.1], [1, 0, 0, 0], [0, 1, 0, h / 2]], float)).rotate((0, 0, 360 / n * (k + s))) for k in range(n))
        b -= q(0)
        out.append((f"pierscien_{d}|ring_{d}", a + b, 2))
    return out


@projekt(68, "maly-zamek-szyfrowy", "mini-combination-lock", 16, zmiany={**TYL, "wall_loops": "3"}, osobne={"kablak|shackle": {"wall_loops": "5"}}, kam=(-62, 24),
         uz=("Wsuń trzy tarcze w szczeliny korpusu (napis A, B, C na tarczy, po kolei od kabłąka) i wsuń kabłąk. Otwiera się tylko przy kodzie 7-2-4 ustawionym z przodu. To zabawka, a nie zabezpieczenie roweru.", "Slide the three dials into the slots of the body (they are marked A, B and C, starting from the shackle) and push the shackle in. It opens only with the code 7-2-4 set at the front. It is a toy, not a bike lock."))
def zamek():
    kod = (7, 2, 4)
    R0, gt, gk, rp = 17.0, 3.0, 5.2, 4.0                                   # tarcza: bramka i komora; promien preta
    L, zc, ZG = 62.0, 21.0, 48.0
    b = fazowany(R(58, 26, 5), 0, L, 1.4).transform(np.array([[0, 0, 1, 0], [0, 1, 0, 0], [1, 0, 0, 29]], float))         # os x wzdluz preta, z 0..58
    b -= walec(rp + .3, -1, L - 4, n=48).rotate((0, 90, 0)).translate((0, 0, zc))
    pl = klocek(-1, L - 4, -1.9, 1.9, zc, zc + 7.6)                          # kanal na pioro preta
    b -= pl
    X = [9.0, 26.0, 43.0]
    for x in X:
        b -= klocek(x - .25, x + gt + gk + .25, -40, 40, zc - R0 - .5, zc + R0 + .5)
    b -= walec(rp + .3, -1, 10.5, n=48).rotate((0, 90, 0)).translate((0, 0, ZG))
    T = []
    for i, (x, k) in enumerate(zip(X, kod)):
        d = fazowany(P(0, 0, R0, 120), 0, gt + gk, .7)
        d -= walec(rp + .35, -1, 20) + walec(8.0, gt, 20)
        d -= klocek(-2.1, 2.1, 0, 8.0, -1, 9)                              # wciecie bramki pokazuje +y tarczy
        for c in range(10):
            a = np.radians(90 + 90 - 36 * (c - k))                         # przy kodzie z przodu bramka patrzy w gore
            M = np.array([[-np.sin(a), 0, np.cos(a), (R0 - .7) * np.cos(a)], [np.cos(a), 0, np.sin(a), (R0 - .7) * np.sin(a)], [0, 1, 0, 0]], float)
            d -= prism(affinity.translate(napis(str(c), 5.0), 0, 1.6), 0, 3).transform(M)
            a += np.radians(18)
            d -= walec(1.0, -1, 20, (R0 + .35) * np.cos(a), (R0 + .35) * np.sin(a), n=16)
        d = grawer(d, "ABC"[i], 4, 0, -12.6, gt + gk, .6)
        T.append(d)
    ob = lambda pk: suma(Manifold.batch_hull([Manifold.sphere(rp, 32).translate(p), Manifold.sphere(rp, 32).translate(q)]) for p, q in zip(pk, pk[1:]))
    luk = [(-16 - 13.5 * np.sin(t), 0, zc + 13.5 - 13.5 * np.cos(t)) for t in np.linspace(0, np.pi, 20)]
    kb = ob([(L - 9, 0, zc)] + luk + [(5.6, 0, ZG)])
    kb += suma(klocek(x + gt + .7, x + gt + gk - .7, -1.55, 1.55, zc, zc + 7.0) for x in X)
    plask = 3.1                                                            # splaszczony: drukuje sie na lezaco
    kb = kb ^ klocek(-60, 90, -plask, plask, 0, 90)
    polozony = kb.rotate((-90, 0, 0)).translate((0, 0, plask))
    A = np.array([[0, 0, 1, 0], [1, 0, 0, 0], [0, 1, 0, zc]], float)
    wid = b + kb + suma(d.transform(A).translate((x, 0, 0)) for d, x in zip(T, X))
    zam = kb.translate((0, 0, 0))
    for d, x in zip(T, X):                                                 # sprawdzenie: przy kodzie kablak wychodzi, po obrocie trzyma
        q = d.transform(A).translate((x, 0, 0))
        assert all((q ^ zam.translate((-s, 0, 0))).volume() < .05 for s in (0, 3, 6, 9)), "kod nie otwiera"
        zle = d.rotate((0, 0, 36)).transform(A).translate((x, 0, 0))
        assert (zle ^ zam.translate((-4, 0, 0))).volume() > 1, "zly kod nie trzyma"
    assert (b ^ zam).volume() < .05, (b ^ zam).volume()
    return [("korpus|body", b)] + [(f"tarcza_{c}|dial_{c}", d) for c, d in zip("ABC", T)] + [("kablak|shackle", polozony)], wid


@projekt(69, "labirynt-z-kulka", "ball-maze", 16, kam=(-75, 48), tyl=False,
         uz=("Kulka drukuje się w środku, w dołku z oznaczeniem startu, i trzyma się go jedną cienką warstwą. Popchnij ją od spodu, a potem przechylaj labirynt do gwiazdki.", "The ball prints inside, in the start pit, held by one thin layer. Push it from below, then tilt the maze to get it to the star."))
def labirynt():
    n, c, sz = 7, 12.4, 9.6
    rng = np.random.default_rng(11)
    sc, st, od = set(), [(0, 0)], {(0, 0)}
    while st:                                                              # labirynt z jedna droga
        x, y = st[-1]
        s = [(x + a, y + b) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)) if 0 <= x + a < n and 0 <= y + b < n and (x + a, y + b) not in od]
        if not s:
            st.pop()
            continue
        q = s[rng.integers(len(s))]
        od.add(q)
        sc.add(((x, y), q))
        st.append(q)
    X = lambda i: (i - (n - 1) / 2) * c
    kor = unary_union([box(min(X(a[0]), X(b[0])) - sz / 2, min(X(a[1]), X(b[1])) - sz / 2, max(X(a[0]), X(b[0])) + sz / 2, max(X(a[1]), X(b[1])) + sz / 2) for a, b in sc])
    W = n * c + 5
    rk, dno = 3.7, 1.6
    m = fazowany(R(W, W, 7), 0, 11.6, 1.0) - prism(kor.buffer(-.8).buffer(.8, 8), dno, 7.6)
    for i in range(12):                                                    # daszek 45 stopni zostawia szczeline wezsza niz kulka
        m -= prism(kor.buffer(-.2 * (i + .5), join_style=2), 7.59 + .2 * i, 7.61 + .2 * (i + 1))
    m -= prism(kor.buffer(-2.3, join_style=2), 9.9, 20)
    sx, sy = X(0), X(0)
    zk = 3.0
    k = Manifold.sphere(rk, 64).translate((sx, sy, zk)).trim_by_plane((0, 0, 1), 0)
    m -= obrot([(0, -1), (3.1, -1), (3.1, .2), (4.5, dno), (4.5, dno + .1), (0, dno + .1)], 64).translate((sx, sy, 0))
    gw = Polygon([((3.9 if i % 2 == 0 else 1.7) * np.cos(np.pi / 2 + np.pi * i / 5), (3.9 if i % 2 == 0 else 1.7) * np.sin(np.pi / 2 + np.pi * i / 5)) for i in range(10)])
    m -= prism(affinity.translate(gw, X(n - 1), X(n - 1)), dno - .7, 5)
    assert luz(m, k) > .3, luz(m, k)
    return [("labirynt|maze", m + k, 2)]


@projekt(70, "ruchomy-smok", "articulated-dragon", 16, kam=(-60, 45), tyl=False, uz=RAZ)
def smok():
    t = 10.0
    g = F.sylwetka([(-116, 1), (-100, 3.4), (-70, 5.4), (-40, 7.6), (-14, 11), (6, 12), (22, 8.6), (44, 7.6), (56, 8.4), (64, 12), (76, 11.5), (86, 7.4), (96, 6.4), (100, 3.6)])
    ogon = Polygon([(-112, 0), (-122, 9), (-134, 0), (-122, -9)]).buffer(1, 8)
    skrz, zeb = [], []
    for s in (-1, 1):
        p = [(6, s * 9), (10, s * 26), (2, s * 52), (-4, s * 40), (-13, s * 44), (-13, s * 32), (-19, s * 32), (-19, s * 20), (-17, s * 9)]
        skrz.append(gladko(Polygon(p), .8))
        zeb += [LineString([(6, s * 11), (10, s * 26), (3, s * 50)]).buffer(1.3), LineString([(9, s * 25), (-12, s * 42)]).buffer(.9), LineString([(8, s * 23), (-17, s * 31)]).buffer(.9)]
        skrz.append(LineString([(-42, s * 5), (-47, s * 14), (-43, s * 18)]).buffer(3.2, 12))
        skrz += [LineString([(-43, s * 18), (-38, s * (18 + q))]).buffer(1.2, 8) for q in (-3, 0, 3)]
        skrz.append(Polygon([(66, s * 9), (56, s * 20), (54, s * 14), (60, s * 8)]).buffer(.8, 8))
    j = [(-97, .75), (-83, .85), (-68, .95), (-53, 1.0), (-30, 1.2), (24, 1.1), (38, 1.05), (51, 1.05)]
    d = [(-2, prism(unary_union(zeb).intersection(unary_union(skrz)), t - .3, t + 1.0))]
    ost = -999
    for x in np.arange(-108, 60, 1.0):
        if F.wolne(x, j, 2.0) and x - ost > 6.4:
            ost = x
            h = 3.2 + 2.6 * np.exp(-((x + 4) / 40) ** 2)
            d.append((x, Manifold.batch_hull([prism(box(x - 2.6, -.9, x + 2.6, .9), t - .2, t - .1), prism(box(x - 3.0, -.35, x - 2.0, .35), t + h - .1, t + h)])))
    d += [(74, F.oczy(73, 7.2, t - .3, 2.0)), (70, Manifold.sphere(1, 48).scale((11, 9.5, 5)).translate((71, 0, t - 1)).trim_by_plane((0, 0, 1), t - .4)), (94, F.oczy(95, 2.9, t - .3, 1.2))]
    m, n = F.ruchomy(unary_union([g, ogon, *skrz]), j, t, d)
    return [("smok|dragon", m, n)]
