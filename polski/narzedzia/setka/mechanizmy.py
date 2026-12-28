"""Mapy i mechanizmy: 892, 893, 904-925."""
import json
from pathlib import Path
from .podpieranie import podparte
from .domowe import *  # noqa: F403

ZM = {**TYL, "wall_loops": "4"}
MOC = {**TYL, "wall_loops": "6", "sparse_infill_density": "25%"}
NIE = (" Na wydruku jeszcze niesprawdzone.", " Not yet tested on a real print.")
SMAR = (" Kropla smaru silikonowego i kręci się lżej.", " A drop of silicone grease makes it turn more easily.")
N = lambda t, h, w, x=0.0, y=0.0, k=0.0: przes(zmiesc(t, h, w), x, y, k)
WY = np.array([[0, 0, 1, 0], [1, 0, 0, 0], [0, 1, 0, 0]], float)
MAPY = json.loads((Path(__file__).resolve().parent / "mapy.json").read_text(encoding="utf-8"))


def zebate(z, m, alfa=20.0, ha=1.0, hf=1.2, lz=.12):
    """Kolo zebate o z zebach i module m, zeby ewolwentowe, luz lz na kazdym boku. Zab nr 0 w osi +x."""
    a = np.radians(alfa)
    r = m * z / 2
    rb, ra, rf = r * np.cos(a), r + ha * m, r - hf * m
    inv = lambda q: np.tan(q) - q
    ys = np.linspace(max(rb, rf), ra, 8)
    kat = [np.pi / 2 / z + inv(a) - inv(np.arccos(min(1, rb / q))) for q in ys]
    zb = [(rf, kat[0])] + list(zip(ys, kat))
    p = []
    for i in range(z):
        c = 2 * np.pi * i / z
        p += [(q * np.cos(c - k), q * np.sin(c - k)) for q, k in zb] + [(q * np.cos(c + k), q * np.sin(c + k)) for q, k in zb[::-1]]
    return Polygon(p).buffer(0).buffer(-lz)


def oska(h, x=0.0, y=0.0, z=0.0, r=4.0):
    """Kolek ze sprezystym lbem: na niego nasuwasz kolo o grubosci h i otworze r + 0,2."""
    m = walec(r, z, z + h + .5, x, y, n=48) + walec(r, z + h + .3, z + h + 1.0, x, y, r2=r + .55, n=48) + walec(r + .55, z + h + 1.0, z + h + 2.6, x, y, r2=r - .5, n=48)
    return m - klocek(x - .7, x + .7, y - 9, y + 9, z + max(1.0, h - 6), z + h + 9)


def galka(r=4.6, h=12, x=0.0, y=0.0, z=0.0):
    return walec(r, z, z + h, x, y, r2=r - .4, n=32)


# ---------- mapy ----------
@dom(892, "Szesnaście województw w ramce 23 cm, wszystko drukuje się na raz. Obrysy z Natural Earth (domena publiczna), lekko uproszczone.", "Sixteen voivodeships in a 23 cm frame, all printed in one go. Outlines from Natural Earth (public domain), slightly simplified.", kam=(-85, 56), tyl=False)
def polska():
    W = {k: affinity.scale(Polygon(v[0]).buffer(0), 1.13, 1.13, origin=(0, 0)) for k, v in MAPY["pl"].items()}
    return _mapa(W)


@dom(893, "Mapa 23 cm z morzem jako ramką: większe kraje osobno, najmniejsze połączone w grupy, żeby dało się je złapać. Obrysy z Natural Earth (domena publiczna).", "A 23 cm map with the sea as a frame: larger countries on their own, the smallest joined into groups so you can pick them up. Outlines from Natural Earth (public domain).", kam=(-85, 56), tyl=False)
def europa():
    E = {k: [Polygon(p).buffer(0) for p in v] for k, v in MAPY["eu"].items()}
    krym = min(E["RUS"][1:], key=lambda g: g.distance(E["UKR"][0]) + (0 if g.distance(E["RUS"][0]) < 6 else 50))
    W = {k: v[0] for k, v in E.items() if k != "CYP"}
    W["UKR"] = W["UKR"].union(krym.buffer(.5)).buffer(0)
    GR = {"BENELUX": ("BEL", "NLD", "LUX"), "BALKANY": ("SVN", "HRV", "BIH", "MNE", "SRB", "KOS", "ALB", "MKD"), "BALTYK": ("LTU", "LVA", "EST")}
    for n, L in GR.items():
        g = unary_union([W.pop(q).buffer(.3) for q in L]).buffer(-.3)
        W[n] = max(getattr(g, "geoms", [g]), key=lambda q: q.area)
    W = {k: max(getattr(g, "geoms", [g]), key=lambda q: q.area) for k, g in W.items()}
    W = {k: affinity.scale(g, 1.12, 1.12, origin=(0, 0)) for k, g in W.items()}
    x0, y0, x1, y1 = unary_union(list(W.values())).bounds
    return _mapa(W, gladko(box(x0 - 4, y0 - 4, x1 + 4, y1 + 4), 5))


def _mapa(W, morze=None):
    """Ramka i kawalki drukowane razem, kazdy na swoim miejscu (dict nazwa -> obrys)."""
    cale = unary_union([g.buffer(.12) for g in W.values()]).buffer(.4).buffer(-.4)
    cz = unary_union([Polygon(g.exterior) for g in getattr(cale, "geoms", [cale])])
    dz = unary_union([g.buffer(-.4).buffer(.35) for g in getattr(cz, "geoms", [cz])]).buffer(.35)
    zew = morze or Polygon(gladko(cz.buffer(5), 2).exterior)
    ram = max(prism(zew.difference(dz), 0, 2.6).decompose(), key=lambda q: q.volume())
    kaw = []
    for k, g in W.items():
        c = g.buffer(-.75).buffer(.6)
        kaw.append(prism(Polygon(max(getattr(c, "geoms", [c]), key=lambda q: q.area).exterior), 0, 3.8))
    m = Manifold.batch_boolean([ram] + kaw, OpType.Add)
    b = m.bounding_box()
    return [("mapa|map", m.translate((-(b[0] + b[3]) / 2, -(b[1] + b[4]) / 2, 0)), len(kaw) + 1)]


# ---------- lamiglowki z zawiasami ----------
@dom(904, "Płaska siatka 23 x 11 cm z cienkimi zawiasami. Składasz w pierścień sześciu czworościanów, sklejasz taśmą i kręcisz w kółko. PETG wytrzyma dłużej.", "A flat 23 x 11 cm net with thin hinges. Fold it into a ring of six tetrahedra, tape it and turn it forever. PETG lasts longer.", kam=(-80, 52), tyl=False, zmiany={**TYL, "bottom_shell_layers": "6"})
def kalejdocykl():
    a, h, t, s_ = 37.0, 37.0, 1.4, 2.5
    T = []
    for i in range(6):
        x0, x1 = h * i, h * i + h
        f0, f1 = (0, a / 2) if i % 2 == 0 else (a / 2, 0)
        for j in range(2):
            T.append(Polygon([(x0, f0 + a * j), (x0, f0 + a * j + a), (x1, f0 + a * j + a / 2)]))
            y = f1 + a * j
            T.append(Polygon([(x1, y), (x1, y + a), (x0, y + a / 2)]))
    zak = [Polygon([(h * 6, a / 2 * 0 + q), (h * 6, q + a), (h * 6 + 7, q + a - 6), (h * 6 + 7, q + 6)]) for q in (0, a)]
    g = unary_union([q.buffer(.05) for q in T + zak])
    m = prism(g, 0, .42)
    for q in T + zak:
        m += Manifold.batch_hull([prism(q.buffer(-.5, join_style=2), .4, .5), prism(q.buffer(-s_, join_style=2), t, t + .1)])
    return [("siatka|net", m)]


# ---------- zebatki ----------
def _nieokragle(r1, n, lob=(1, 1)):
    """Para kol nieokraglych: r1(t) promien toczny kola 1, n zebow. Kolo 2 wyciete torem kola 1. Zwraca (g1, g2, rozstaw)."""
    t = np.linspace(0, 2 * np.pi, 1441)
    r = r1(t)
    lo, hi = r.max() * 1.05, r.max() * 6
    for _ in range(60):
        C = (lo + hi) / 2
        s = np.trapezoid(r / (C - r), t)
        lo, hi = (C, hi) if s > 2 * np.pi * lob[0] / lob[1] else (lo, C)
    t2 = np.r_[0, np.cumsum((r / (C - r))[:-1] * np.diff(t))]
    x, y = r * np.cos(t), r * np.sin(t)
    dl = np.r_[0, np.cumsum(np.hypot(np.diff(x), np.diff(y)))]
    L = dl[-1]
    p = L / n
    mo = p / np.pi
    toczne = Polygon(np.c_[x, y][:-1])
    zb = []
    for k in range(n):
        s = p * k
        i = np.searchsorted(dl, s, side="right") - 1
        q0 = np.array([np.interp(s, dl, x), np.interp(s, dl, y)])
        tg = np.array([x[(i + 6) % 1440] - x[i - 6 if i >= 6 else i - 6 + 1440], y[(i + 6) % 1440] - y[i - 6 if i >= 6 else i - 6 + 1440]])
        tg /= np.linalg.norm(tg)
        no = np.array([tg[1], -tg[0]])
        w = lambda a, b: tuple(q0 + tg * a + no * b)
        zb.append(Polygon([w(-p * .34, -1.1 * mo), w(-p * .25, 0), w(-p * .13, .85 * mo), w(p * .13, .85 * mo), w(p * .25, 0), w(p * .34, -1.1 * mo)]))
    g1 = toczne.buffer(-1.05 * mo).union(unary_union(zb)).buffer(.01)
    x2, y2 = -(C - r) * np.cos(t2), (C - r) * np.sin(t2)                    # kolo 2 kreci sie odwrotnie
    b2 = Polygon(np.c_[x2, y2][:-1]).buffer(0).buffer(.85 * mo)
    sl = []
    for k in range(0, 1440, max(1, 1440 // (n * 14))):
        g = affinity.rotate(g1, -np.degrees(t[k]), origin=(0, 0))          # kolo 1 tak, zeby styk byl na osi x
        g = affinity.translate(g, -C, 0)
        sl.append(affinity.rotate(g, np.degrees(-t2[k]), origin=(0, 0)))
    g2 = b2.difference(unary_union(sl))
    g2 = max(getattr(g2, "geoms", [g2]), key=lambda q: q.area)
    return g1, g2, C


def _stol(g1, g2, C, h=7.0, znak1=None, znak2=None, gk=16.0):
    """Podstawka z dwoma kolkami i dwa kola z galkami."""
    R1 = max(np.hypot(*np.array(g1.exterior.coords).T))
    R2 = max(np.hypot(*np.array(g2.exterior.coords).T))
    pl = fazowany(gladko(P(0, 0, 13).union(P(C, 0, 13)).union(box(0, -8, C, 8)), 2), 0, 4, .8) + walec(7, 3.9, 5, n=48) + walec(7, 3.9, 5, C, 0, n=48) + oska(h, 0, 0, 4.9) + oska(h, C, 0, 4.9)
    out = [("podstawka|base", pl)]
    wid = pl
    for i, (g, x, zn) in enumerate(((g1, 0, znak1), (g2, C, znak2))):
        m = prism(g.buffer(-.14), 0, h) - walec(4.22, -1, 20, n=48) + (galka(4, 10, gk, 0, h - .1) if i == 0 else Manifold())
        if zn is not None:
            m -= prism(zn, h - .8, 20)
        out.append((f"kolo_{i + 1}|gear_{i + 1}", m))
        wid += m.translate((x, 0, 5.1))
    return out, wid


@dom(905, "Dwa serca toczą się po sobie bez przerwy, raz szybciej, raz wolniej." + SMAR[0], "Two hearts roll around each other, speeding up and slowing down." + SMAR[1], kam=(-78, 46), tyl=False, zmiany=ZM)
def zeb_serca():
    d = lambda t, c: (t - c + np.pi) % (2 * np.pi) - np.pi
    r = lambda t: 25 - 9.4 * np.exp(-(d(t, 0) / .42) ** 2) + 9.4 * np.exp(-(d(t, np.pi) / .42) ** 2)
    g1, g2, C = _nieokragle(r, 26)
    return _stol(g1, g2, C, znak1=None)


@dom(906, "Kręcisz równo jedną, a druga przyspiesza i zwalnia dwa razy na obrót." + SMAR[0], "Turn one evenly and the other speeds up and slows down twice per turn." + SMAR[1], kam=(-78, 46), tyl=False, zmiany=ZM)
def zeb_oval():
    g1, g2, C = _nieokragle(lambda t: 23.5 / (1 + .3 * np.cos(2 * t)), 26)
    return _stol(g1, g2, C)


@dom(907, "Dwa zębate kwadraty ze ściętymi rogami. Wygląda, jakby nie miało prawa działać." + SMAR[0], "Two square gears with rounded corners. They look like they shouldn't work." + SMAR[1], kam=(-78, 46), tyl=False, zmiany=ZM)
def zeb_kwadrat():
    g1, g2, C = _nieokragle(lambda t: 25.5 / (1 + .12 * np.cos(4 * t)), 28)
    return _stol(g1, g2, C)


@dom(908, "Kręcisz korbką bez przerwy, a krzyż skacze o jedną szóstą obrotu i czeka. Tak przesuwa się film w starym projektorze.", "Turn the crank steadily and the cross jumps a sixth of a turn, then waits. Old film projectors work this way.", kam=(-75, 44), tyl=False, zmiany=ZM)
def maltanski():
    n, C, rk = 6, 52.0, 3.0
    a, b = C * np.sin(np.pi / n), C * np.cos(np.pi / n)
    rs = a - rk - 4.0
    kz = P(0, 0, b, 128)
    for i in range(n):
        q = 360 / n * i
        kz = kz.difference(affinity.rotate(box(C - a - rk - .8, -rk - .25, 99, rk + .25), q, origin=(0, 0))).difference(affinity.rotate(P(C, 0, rs + .45, 96), q + 180 / n, origin=(0, 0)))
    kz = prism(gladko(kz, .3), 0, 6) - walec(4.22, -1, 20, n=48) - prism(P(17, 0, 2.6), 5, 9)
    tl = P(0, 0, rs, 96).difference(P(C, 0, b + 1.2, 128))
    na = walec(a + 7, 0, 3.4, n=128) + prism(tl, 3.3, 9.8) + walec(rk, 3.3, 9.8, a, 0, n=32) - walec(4.22, -1, 30, n=48)
    kor = walec(4.4, 9.7, 20, -rs * .55, 0, n=32)
    na += kor
    pl = fazowany(gladko(P(0, 0, 14).union(P(C, 0, 14)).union(box(0, -9, C, 9)), 2), 0, 4, .8) + oska(9.8, 0, 0, 3.9) + walec(7, 3.9, 7.7, C, 0, n=48) + oska(6, C, 0, 7.6)
    kz_ = kz.rotate((0, 0, 180 / n))
    return [("podstawka|base", pl), ("naped|driver", na), ("krzyz|cross", kz)], pl + na.rotate((0, 0, 150)).translate((0, 0, 4.1)) + kz_.rotate((0, 0, 180)).translate((C, 0, 7.9))


@dom(909, "Dwadzieścia obrotów korbki to jeden obrót koła, a kołem korbki nie ruszysz." + SMAR[0], "Twenty turns of the crank make one turn of the wheel, and the wheel can't turn the crank." + SMAR[1], kam=(-60, 34), tyl=False, zmiany=ZM)
def slimak():
    mo, z, rs, al = 2.4, 20, 10.0, np.radians(38)
    p = np.pi * mo
    ha = .8 * mo
    # slimak: profil skrecany, os pionowo
    q = np.linspace(0, 2 * np.pi, 97)[:-1]
    prof = lambda u: np.clip(ha - np.maximum(0, np.abs(u) * p - (p / 4 - ha * np.tan(al))) / np.tan(al), -ha - .3, ha)
    pk = [((rs + prof(((x / (2 * np.pi) + .5) % 1) - .5)) * np.cos(x), (rs + prof(((x / (2 * np.pi) + .5) % 1) - .5)) * np.sin(x)) for x in q]
    L = 5 * p
    sl = skret(Polygon(pk).buffer(-.12), L, 360 * L / p, co=.35)
    s_ = walec(5, 0, 12.1, n=48) + sl.translate((0, 0, 12)) + walec(5, 12 + L - .1, 12 + L + 11, n=48) + walec(3.9, 12 + L + 10.9, 12 + L + 19, n=8)
    s_ = s_ + walec(8, 11.0, 12.2, n=48)
    r = mo * z / 2
    C = r + rs
    # kolo: wycinane zebatka (listwa) toczona po kole
    zab = lambda k, u: Polygon([(p * (k + .5) + u + s * (p / 4 + e), y) for s, e, y in ((-1, 0 + ha * np.tan(al) + .1, r + ha + .1), (-1, -ha * np.tan(al), r - ha - .25), (1, -ha * np.tan(al), r - ha - .25), (1, ha * np.tan(al) + .1, r + ha + .1))])
    bl = P(0, 0, r + ha * .9, 160)
    sl2 = []
    for i in range(z * 12):
        f = 2 * np.pi * i / (z * 12)
        u = (f * r) % p
        sl2.append(affinity.rotate(unary_union([zab(k, u - p) for k in range(-2, 3)]), np.degrees(f), origin=(0, 0)))
    kol = bl.difference(unary_union(sl2)).buffer(-.1)
    kol = max(getattr(kol, "geoms", [kol]), key=lambda g: g.area)
    h = 9.0
    kk = skret(kol, h, np.degrees(h * np.tan(np.arcsin(mo / 2 / rs)) / r), co=.4) - walec(4.22, -1, 30, n=48) - prism(P(14, 0, 3), h - 1, 20)
    zs = 5 + 6.0                                                            # wysokosc osi slimaka nad stolem
    zs = 16.0
    pl = fazowany(gladko(unary_union([P(0, 0, 14), box(-34, -C - 11, 34, -C + 11), box(-10, -C, 10, 0)]), 2), 0, 4, .8) + walec(7, 3.9, zs - h / 2 - .1, n=48) + oska(h, 0, 0, zs - h / 2 - .2)
    x0 = -(12 + L / 2)
    for x in (x0 + 4, -x0 - 2 - 5):
        st_ = Polygon([(-C - 9, 3.9), (-C + 9, 3.9), (-C + 9, zs + 8), (-C - 9, zs + 8)])
        pl += bok(gladko(st_, .8).difference(P(-C, zs, 5.25, 48)).difference(Polygon([(-C - 4.7, zs + .5), (-C + 4.7, zs + .5), (-C + 6, zs + 9), (-C - 6, zs + 9)])), x, x + 5.6)
    ko = fazowany(gladko(box(-7, -7, 30, 7), 6), 0, 6, .8) - walec(4.02, -1, 20, n=8) + walec(4.6, 5.9, 20, 23, 0, r2=4.2, n=32)
    ws = s_.rotate((0, 90, 0)).translate((x0, -C, zs))
    return [("podstawka|base", pl), ("slimak|worm", s_), ("kolo|wheel", kk), ("korbka|crank", ko)], pl + ws + kk.translate((0, 0, zs - h / 2)) + ko.rotate((0, 90, 0)).translate((x0 + 12 + L + 11.4, -C, zs))


@dom(910, "Dwa widełki i krzyżak: obracasz jeden koniec, a drugi kręci się pod kątem do 40 stopni. Takie same siedzą w wałach ciężarówek.", "Two forks and a cross: turn one end and the other spins at up to 40 degrees. Trucks have the same in their drive shafts.", kam=(-60, 28), tyl=False, zmiany=MOC)
def cardan():
    f = walec(9, 0, 34, n=8) + obrot([(0, 22), (8.4, 22), (16, 30), (16, 38), (0, 38)], 64)
    f += suma(klocek(min(s * 11.4, s * 16), max(s * 11.4, s * 16), -7, 7, 32, 50) + bok(P(0, 50, 7, 48), min(s * 11.4, s * 16), max(s * 11.4, s * 16)) for s in (-1, 1)) ^ walec(16, 0, 90, n=64)
    f -= walec(3.2, -40, 40, n=8).rotate((0, 90, 0)).translate((0, 0, 50)) - Manifold()
    f -= suma(prism(box(min(s * 11.3, s * 12.6), -3.2, max(s * 11.3, s * 12.6), 3.2), 50, 90) for s in (-1, 1))
    k = drazek(29.6, 3.0)
    x = fazowany(R(13, 13, 2), 0, 5.6, .8) + drazek(31, 2.95) + drazek(31, 2.95).rotate((0, 0, 90))
    c = np.array([0, 0, 50.0])
    A = f
    B = f.rotate((180, 0, 90)).translate((0, 0, 100)).translate((0, 0, -50)).rotate((0, 30, 0)).translate((0, 0, 50))
    return [("widelki_1|fork_1", f), ("widelki_2|fork_2", f), ("krzyzak|cross", x)], (A + B + x.translate((0, 0, 50 - 2.8))).rotate((90, 0, 0)).translate((0, 0, 16))


@dom(911, "Dziesięć kół na dwóch osiach, każdy stopień 5 do 1. Pierwsze kręcisz palcem, dziesiąte zrobi obrót po 1 953 125 twoich. Przy jednym obrocie na sekundę to 23 dni bez przerwy.", "Ten gears on two axles, five to one at every step. You turn the first with a finger and the tenth goes round once per 1,953,125 of your turns. At one turn a second that is 23 days nonstop.", kam=(-60, 28), tyl=False, zmiany=ZM)
def miliony():
    mo, h = 1.25, 4.2
    C = 24 * mo
    D, M_ = zebate(40, mo, 25, .9, 1.15, .12), zebate(8, mo, 25, 1.0, 1.0, .12)
    kd = prism(D, 0, h - .3) - walec(2.9, -1, 20, n=32)
    zl = kd + prism(M_, h - .4, 2 * h - .3) - walec(2.9, -1, 20, n=32)
    pi = zl + galka(3.4, 8, 17, 0, h - .4)
    pl = fazowany(gladko(P(0, 0, 15).union(P(C, 0, 15)).union(box(0, -9, C, 9)), 2), 0, 4, .8)
    pl += walec(2.65, 3.9, 4 + 9 * h + 3, 0, 0, n=32) + walec(5, 3.9, 4.6, n=32) + walec(2.65, 3.9, 4 + 10 * h + 3, C, 0, n=32) + walec(5, 3.9, 4.6 + h, C, 0, n=32)
    n = fazowany(P(0, 0, 5.4, 32), 0, 5, .6) - walec(2.79, 1, 20, n=32)
    out = [("podstawka|base", pl), ("kolo_01|gear_01", pi)] + [(f"kolo_{i + 1:02d}|gear_{i + 1:02d}", zl) for i in range(1, 9)] + [("kolo_10|gear_10", kd - prism(P(15, 0, 3), h - 1.2, 20))] + wiele("czapka|cap", n, 2)
    wid = pl
    for i, (_, g) in enumerate(out[1:11]):
        wid += g.rotate((0, 0, 4.5 if i % 2 else 0)).translate((C if i % 2 else 0, 0, 4.7 + h * i))
    return out, wid


@dom(912, "Koło z piętnastoma zębami, kotwica i wahadło 20 cm na jednej płytce. Tyka, gdy na sznurku wisi ciężarek około 200 g. Pewnie trzeba będzie podpiłować kotwicę." + NIE[0], "A fifteen-tooth wheel, an anchor and a 20 cm pendulum on one plate. It ticks with a weight of about 200 g on the string. The anchor may need some filing." + NIE[1], kam=(-72, 24), tyl=False, zmiany=ZM)
def wychwyt():
    z, R_ = 15, 34.0
    pol = np.radians(3.5 * 360 / z / 2)
    D = R_ / np.cos(pol)
    kz = P(0, 0, R_ - 8.4, 96).union(unary_union([Polygon([((R_ - 9) * np.cos(a), (R_ - 9) * np.sin(a)), (R_ * np.cos(a + .10), R_ * np.sin(a + .10)), ((R_ - .3) * np.cos(a + .135), (R_ - .3) * np.sin(a + .135)), ((R_ - 9) * np.cos(a + .26), (R_ - 9) * np.sin(a + .26))]) for a in 2 * np.pi * np.arange(z) / z]))
    kz = prism(gladko(kz, .15), 0, 5) - prism(unary_union([przes(P(16, 0, 5.4), 0, 0, 72 * i) for i in range(5)]), -1, 9) + obrot([(0, 4.9), (12, 4.9), (10, 7), (10, 13), (12.4, 15.4), (12.4, 16.4), (0, 16.4)], 64) - walec(4.22, -1, 30, n=48)
    rp = R_ * np.tan(pol)                                                   # promien palet liczony od osi kotwicy
    g = P(0, 0, 9)
    for s in (-1, 1):
        a0 = np.pi * 1.5 + s * (np.pi / 2 - pol)
        lu = [(rp * np.cos(a0 + s * q), rp * np.sin(a0 + s * q)) for q in np.linspace(-.06, .5, 14)]
        ram = LineString([(0, 0), (rp * 1.12 * np.cos(a0 + s * .52), rp * 1.12 * np.sin(a0 + s * .52))]).buffer(3.6)
        pal = LineString(lu).buffer(2.4, cap_style=2)
        g = g.union(ram.difference(P(0, 0, rp - 2.4))).union(LineString([(0, 0), (rp * np.cos(a0 + s * .48), rp * np.sin(a0 + s * .48))]).buffer(3.4)).union(pal)
    g = gladko(g, .4)
    kot = prism(g, 0, 5) + walec(8, 4.9, 9, n=48)
    kot = kot + klocek(-4, 4, 5, 26, 0, 5) - walec(4.22, -1, 30, n=48)
    kot -= klocek(-2.1, 2.1, 9, 40, 1.4, 9)
    wa = prism(gladko(unary_union([box(-2, -178, 2, 14), P(0, -178, 17)]), 1).difference(P(0, -178, 11)), 0, 4)
    pl = fazowany(gladko(unary_union([box(-26, -30, 26, D + 40), P(0, D + 40, 12)]), 4).difference(P(0, D + 42, 3)), 0, 4, .8) - prism(siatka(box(-22, -26, 22, D + 30), 22, 8, 1.1, 4).difference(P(0, 0, 13)).difference(P(0, D, 13)), -1, 9)
    pl += walec(7, 3.9, 6, n=48) + oska(16.4, 0, 0, 5.9) + walec(7, 3.9, 6, 0, D, n=48) + oska(9, 0, D, 5.9)
    m = pl + kz.translate((0, 0, 6.2)) + kot.translate((0, D, 6.2)) + wa.rotate((0, 0, 0)).translate((0, D, 15.4))
    kr = klocek(-2, 2, 9.1, 24, 0, 5)
    # wahadlo wchodzi na wcisk w rowek kotwicy: przedluzenie w gore, a drazek schodzi przed kolem
    wa = prism(gladko(unary_union([box(-5, -170, 5, 26), P(0, -170, 17)]), 1).difference(P(0, -170, 11)).difference(P(0, 0, 6)).union(box(-9, -8, 9, 8)).difference(P(0, 0, 5.2)), 0, 3) - klocek(-2.1, 2.1, 9, 24, -1, 9)
    lac = klocek(-2.0, 2.0, 9.3, 23.7, 0, 24)
    lac = klocek(-2.0, 2.0, 9.3, 23.7, 0, 22.6)
    return [("plyta|plate", pl), ("kolo|wheel", kz), ("kotwica|anchor", kot), ("wahadlo|pendulum", wa), ("lacznik|key", lac.rotate((0, 90, 0)).translate((0, 0, 2)))], (pl + kz.translate((0, 0, 6.2)) + kot.translate((0, D, 6.2)) + wa.translate((0, D, 25)) + lac.translate((0, D, 7.7))).rotate((90, 0, 0)).translate((0, 0, 150))


def _silnik(katy, rc=13.0, l=52.0, rt=9.0):
    """Plaski silnik: wal z czopem, korbowody i tloki w prowadnicach. Pierwszy korbowod jest glowny, reszta wisi na jego tarczy."""
    n = len(katy)
    S = rc + l + 14.0                                                       # koniec cylindra
    g0 = l - rc - 12.0
    rh = 11.0 if n > 2 else 7.6
    ks = P(0, 0, 25, 96)
    cyl = Manifold()
    for a in katy:
        ks = ks.union(affinity.rotate(gladko(box(0, -rt - 4.6, S + 3, rt + 4.6), 2), a, origin=(0, 0)))
        sc = klocek(g0, S, rt + .35, rt + 4.4, 3.9, 17) + klocek(g0, S, -rt - 4.4, -rt - .35, 3.9, 17) + klocek(S - .1, S + 3, -rt - 4.4, rt + 4.4, 3.9, 17)
        cyl += sc.rotate((0, 0, a))
    pl = fazowany(gladko(ks, 1), 0, 4, .8) + cyl + walec(9, 3.9, 5, n=48) + oska(5, 0, 0, 4.9)
    # wal: tarcza z czopem; galka na czopie
    wa = walec(rc + 8, 0, 5, n=96) - walec(4.22, -1, 20, n=48) + walec(8, 0, 5, n=48) - walec(4.22, -1, 20, n=48)
    wa += oska(6.2 if n > 2 else 9.6, rc, 0, 4.9, 3.2)
    wa -= suma(prism(przes(P(-13, 0, 4.4), 0, 0, k), -1, 9) for k in (-40, 0, 40))
    out, wid = [("blok|block", pl), ("wal|crank", wa)], pl
    f = np.radians(35.0)
    cz = np.array([rc * np.cos(f), rc * np.sin(f)])
    wid += wa.rotate((0, 0, np.degrees(f))).translate((0, 0, 5.1))
    zk = 10.3
    tl = fazowany(R(2 * rt, 2 * rt - .0, 2), 0, 10, .8)
    tl = fazowany(box(-9, -rt, 9, rt).buffer(-1).buffer(1), 0, 6.0, .6) + oska(4.4, -1, 0, 5.9, 3.0)
    for i, a in enumerate(katy):
        e = np.array([np.cos(np.radians(a)), np.sin(np.radians(a))])
        if n > 2 and i > 0:                                                 # sworzen na tarczy korbowodu glownego
            pin = cz + 8.0 * np.array([np.cos(gl0 + np.radians(a - katy[0])), np.sin(gl0 + np.radians(a - katy[0]))])
            L_ = l - 8.0
        else:
            pin, L_ = cz, l
        rz = pin @ e
        od = pin - rz * e
        s = rz + np.sqrt(L_ ** 2 - od @ od)
        t = s * e
        fi = np.arctan2(*(t - pin)[::-1])
        if i == 0:
            gl0 = fi
        if n > 2 and i == 0:
            g = P(0, 0, 13.4, 64).union(box(0, -4, l, 4)).union(P(l, 0, 6))
            r = prism(gladko(g, 1).difference(P(0, 0, 3.4)).difference(P(l, 0, 3.2)), 0, 3) + suma(oska(3, 8 * np.cos(np.radians(k - katy[0])), 8 * np.sin(np.radians(k - katy[0])), 2.9, 1.9) for k in katy[1:])
        elif n > 2:
            r = prism(gladko(P(0, 0, 4.2).union(box(0, -3, L_, 3)).union(P(L_, 0, 6)), 1).difference(P(0, 0, 2.1)).difference(P(L_, 0, 3.2)), 0, 3)
        else:
            r = prism(gladko(P(0, 0, rh).union(box(0, -4, l, 4)).union(P(l, 0, 6)), 1).difference(P(0, 0, 3.4)).difference(P(l, 0, 3.2)), 0, 4.4)
        hr = 3.0 if n > 2 else 4.4
        z = zk + (3.2 if n > 2 and i else 4.7 * i if n <= 2 else 0)
        dz = z - .2 - 6.0 - 4.1                                            # tlok podnosi sie do poziomu korbowodu
        tk = fazowany(box(-9, -rt, 9, rt).buffer(-1).buffer(1), 0, z - 4.3, .6) + oska(hr, -1, 0, z - 4.4, 3.0)
        out += [(f"korbowod_{i + 1}|rod_{i + 1}", r), (f"tlok_{i + 1}|piston_{i + 1}", tk)]
        wid += r.rotate((0, 0, np.degrees(fi))).translate((pin[0], pin[1], z)) + tk.translate((1, 0, 0)).rotate((0, 0, a)).translate((t[0], t[1], 4.15))
    return out, wid


@dom(913, "Dwa tłoki w układzie V na jednym czopie. Kręcisz wałem i widać, jak ruch w kółko robi się ruchem w górę i w dół.", "Two pistons in a V on one crank pin. Turn the shaft and watch circular motion become up and down.", kam=(-78, 42), tyl=False, zmiany=ZM)
def silnik():
    return _silnik([45, 135], 12.0, 46.0)


@dom(914, "Pięć cylindrów w gwieździe, jeden korbowód główny i cztery boczne, jak w samolotach z lat 30.", "Five cylinders in a star with one master rod and four slaves, like aircraft of the 1930s.", kam=(-78, 46), tyl=False, zmiany=ZM)
def gwiazdowy():
    return _silnik([90, 162, 234, 306, 18], 12.0, 60.0, 8.0)


@dom(915, "Przesuwasz podwójne koło w lewo albo w prawo i zmienia się przełożenie: 1 do 1 albo 1 do 2." + SMAR[0], "Slide the double gear left or right to change the ratio: 1 to 1 or 1 to 2." + SMAR[1], kam=(-60, 30), tyl=False, zmiany=ZM)
def biegi():
    mo, h = 2.0, 8.0
    C = 36.0
    z = {k: zebate(k, mo, 22, .95, 1.15, .14) for k in (12, 24, 18)}
    kw = lambda c: R(8 + c, 8 + c, .8)
    pod = prism(z[12], 0, h) + prism(P(0, 0, 9.4), h - .1, h + 12) + prism(z[18], h + 11.9, 2 * h + 12) - prism(kw(.5), -1, 60)
    pod = prism(z[18], 0, h) + walec(9.4, h - .1, h + 6, n=48) + walec(9.4, h + 5.9, h + 10, n=48) + prism(z[12], h + 9.9, 2 * h + 10) - prism(kw(.5), -1, 60)
    kA = prism(z[18], 0, h) - prism(kw(.12), -1, 60)
    kB = prism(z[24], 0, h) - prism(kw(.12), -1, 60)
    L = 78.0
    osx = lambda dl: (Manifold.batch_hull([klocek(0, dl, -4, 4, -3.2, 3.2), klocek(0, dl, -3.2, 3.2, -4, 4)]))
    wal = klocek(0, L + 26, -4, 4, 0, 8) ^ bok(R(8, 8, .8).buffer(0), 0, L + 26).translate((0, 0, 4))
    wal = bok(affinity.translate(R(8, 8, .8), 0, 4), 0, L + 26)
    lo = 5.95
    tu = prism(P(0, 0, lo, 48).difference(R(8.12, 8.12, .8)), 0, 7.4)
    zs = 30.0
    sc = gladko(box(-14, 0, C + 14, zs + 10), 3).difference(unary_union([P(0, zs, lo + .25), P(C, zs, lo + .25)])).difference(unary_union([box(x - lo + .5, zs, x + lo - .5, zs + 30) for x in (0, C)])).difference(gladko(box(8, 8, C - 8, zs + 4), 4))
    sc = prism(sc.union(box(-6, 0, C + 6, 4)), 0, 7)
    # podstawa: dwie sciany na wcisk
    pd = fazowany(box(-8, -20, L + 8, C + 20).buffer(-4).buffer(4), 0, 5, .8)
    sc = sc
    za = box(-6, -4, C + 6, .1)
    sc += prism(za, 0, 7)
    pd -= suma(klocek(x - .12, x + 7.12, -6.15, C + 6.15, .9, 9) for x in (0, L - 7))
    X1, X2 = 12.0, 12 + h + 26.0
    A = sc.transform(WY)
    wid = pd + A.translate((0, 0, 5)) + A.translate((L - 7, 0, 5))
    zz = 5 + zs
    ob = lambda m, x, y: m.rotate((0, 90, 0)).translate((x, y, zz))
    wid += wal.translate((-10, 0, zz - 4)) + wal.translate((-10, C, zz - 4)) + suma(ob(tu, x - .2, y) for x in (0, L - 7) for y in (0, C))
    wid += ob(kA, 12, C) + ob(kB, 12 + 2 * h + 18, C) + ob(pod, 12, 0)
    ko = fazowany(gladko(box(-8, -8, 34, 8), 7), 0, 7, .8) - prism(kw(.14), -1, 20) + walec(4.6, 6.9, 22, 27, 0, r2=4.2, n=32)
    wid += ob(ko, L + 8, 0)
    return [("podstawa|base", pd)] + wiele("sciana|wall", sc, 2) + wiele("wal|shaft", wal, 2) + wiele("lozysko|bush", tu, 4) + [("kolo_18|gear_18", kA), ("kolo_24|gear_24", kB), ("przesuwka|slider", pod), ("korbka|crank", ko)], wid


@dom(916, "Cztery koła stożkowe w ramce. Przytrzymaj jedno wyjście, a drugie kręci się dwa razy szybciej, i już wiesz, czemu auto skręca bez piszczenia.", "Four bevel gears in a frame. Hold one output and the other spins twice as fast, which is why a car turns without squealing.", kam=(-60, 34), tyl=False, zmiany=ZM)
def dyferencjal():
    z, r1, r0 = 14, 22.0, 12.0
    mo = 2 * r1 / z
    def st_(faza):
        g = affinity.rotate(zebate(z, mo, 22, .8, .95, .16), faza * 360 / z, origin=(0, 0))
        return skret(g, r1 - r0, 0.0, r0 / r1, 6.0)
    kw = R(8.14, 8.14, .8)
    bo = st_(0) - prism(kw, -1, 30)
    pl_ = st_(.5) - walec(4.25, -1, 30, n=48)
    H = 26.0
    ra = 4.6 + r1
    m = fazowany(R(2 * ra + 14, 2 * ra + 14, 10).difference(R(2 * ra, 2 * ra, 5)), 0, H, 1)
    ot = lambda r: Manifold.batch_hull([walec(r, -99, 99, n=48), walec(.6, -99, 99, r + .0, 0, n=4)]).rotate((0, 90, 0))
    m -= ot(6.2).rotate((0, 0, 0)).translate((0, 0, H / 2)) + walec(4.05, -99, 99, n=8).rotate((90, 0, 0)).translate((0, 0, H / 2))
    wa = bok(affinity.translate(R(8, 8, .8), 0, 4), 0, 52)
    tu = prism(P(0, 0, 5.95, 48).difference(R(8.12, 8.12, .8)), 0, 7 + 4.2)
    os_ = drazek(24, 4.0)
    wid = m
    for s in (0, 180):
        wid += bo.translate((0, 0, -r1)).rotate((0, 90, 0)).rotate((0, 0, s)).translate((0, 0, H / 2)) + (tu.rotate((0, 90, 0)).translate((r1 + .3, 0, 0)) + wa.translate((r1 - 9, 0, -4))).rotate((0, 0, s)).translate((0, 0, H / 2))
        wid += (pl_.translate((0, 0, -r1)).rotate((0, 90, 0)) + os_.translate((r1 + 1, 0, -3.7))).rotate((0, 0, s + 90)).translate((0, 0, H / 2))
    return [("ramka|frame", m)] + wiele("kolo_boczne|side_gear", bo, 2) + wiele("satelita|planet_gear", pl_, 2) + wiele("wal|shaft", wa, 2) + wiele("lozysko|bush", tu, 2) + wiele("os|axle", os_, 2), wid


@dom(917, "Kręcisz korbką, bęben nawija sznurek, a zapadka nie puszcza z powrotem. Odchylasz ją palcem i ciężarek zjeżdża. Do 1 kg.", "Turn the crank, the drum winds the string and the pawl won't let it go back. Lift it with a finger to lower the weight. Up to 1 kg.", kam=(-62, 28), tyl=False, zmiany=MOC)
def zapadka():
    z = 16
    kz = Polygon([p for i in range(z) for p in ((19 * np.cos(2 * np.pi * i / z), 19 * np.sin(2 * np.pi * i / z)), (24 * np.cos(2 * np.pi * i / z + .02), 24 * np.sin(2 * np.pi * i / z + .02)))])
    b = prism(gladko(kz, .2), 0, 6) + obrot([(0, 5.9), (12, 5.9), (12, 22), (20, 30), (20, 32), (0, 32)], 64)
    b -= walec(4.25, -1, 60, n=48) + walec(1.6, -30, 30, n=8).rotate((90, 0, 0)).translate((0, 0, 16))
    b += galka(4.6, 16, 14, 0, 31.9)
    pl = fazowany(gladko(unary_union([box(-34, -34, 34, 44), P(0, 44, 16)]), 5).difference(unary_union([P(-26, -26, 2.3), P(26, -26, 2.3), P(0, 50, 2.3)])), 0, 5, .8) + walec(8, 4.9, 6, n=48) + oska(32, 0, 0, 5.9)
    px, py = 27.0, 24.0
    pl += walec(6, 4.9, 6, px, py, n=48) + oska(6, px, py, 5.9, 3.0)
    ko = np.array([21.6 * np.cos(.98), 21.6 * np.sin(.98)]) - (px, py)
    a = np.array([19.6 * np.cos(2 * np.pi * 2 / z + .1), 19.6 * np.sin(2 * np.pi * 2 / z + .1)]) - (px, py)
    za = gladko(unary_union([P(0, 0, 6), Polygon([(-5, 3), (4, -4), tuple(a + (2.6, -.6)), tuple(a)]), Polygon([(-3, 2), (3, 5), (14, 22), (8, 25)])]), .4).difference(P(0, 0, 3.2))
    za = prism(za, 0, 6)
    return [("plyta|plate", pl), ("beben|drum", b), ("zapadka|pawl", za)], pl + b.translate((0, 0, 6.2)) + za.translate((px, py, 6.2))


@dom(918, "Sześć blaszek i pierścień z rączką. Obracasz i otwór zmienia się od 3 cm prawie do zera." + SMAR[0], "Six blades and a ring with a lever. Turn it and the opening goes from 3 cm to almost nothing." + SMAR[1], kam=(-75, 46), tyl=False, zmiany=ZM)
def iris():
    n, k_ = 6, .79                                                        # k_ = skala calosci, luzy i kolki zostaja
    R0, ri, ro = 36.0 * k_, 20.5 * k_, 41.0 * k_
    piv = np.array([R0, 0.0])
    kat = np.radians(62)
    peg = np.array([R0 * np.cos(kat), R0 * np.sin(kat)])                    # kolek napedowy w polozeniu otwartym
    li = P(0, 0, ro, 128).difference(P(0, 0, ri + 1, 128)).intersection(Polygon([(0, 0)] + [(99 * np.cos(q), 99 * np.sin(q)) for q in np.linspace(np.radians(-9), np.radians(128), 24)]))
    li = gladko(li, 1.2)
    gb = 1.2
    bl = prism(li, 0, gb) + walec(1.9, gb - .1, gb + 3, *peg, n=24)
    bl = bl - walec(2.15, -1, 9, *piv, n=24)
    lk = walec(4, 0, 1, n=24)
    st_ = 2.6 + n * 0
    ba = prism(P(0, 0, 52 * k_, 160).difference(P(0, 0, ri, 128)), 0, 2.4) + prism(P(0, 0, 52 * k_, 160).difference(P(0, 0, 45.4 * k_, 128)), 2.3, 13) + suma(walec(1.9, 2.3, 9.0, *(R0 * np.cos(2 * np.pi * i / n), R0 * np.sin(2 * np.pi * i / n)), n=24) for i in range(n))
    r_, t_ = [], []
    for f in np.linspace(0, np.radians(58), 12):                            # tor kolka przy zamykaniu
        c, s = np.cos(f), np.sin(f)
        d = peg - piv
        q = piv + np.array([c * d[0] - s * d[1], s * d[0] + c * d[1]])
        r_.append(np.hypot(*q))
        t_.append(np.arctan2(q[1], q[0]))
    sz = LineString([(min(r_) - .4, 0), (max(r_) + .4, 0)]).buffer(2.2)
    pi = P(0, 0, 45 * k_, 160).difference(P(0, 0, ri, 128)).difference(unary_union([affinity.rotate(sz, np.degrees(t_[0]) + 360 / n * i, origin=(0, 0)) for i in range(n)]))
    r2 = prism(pi, 0, 2.4)
    a0 = np.radians(30)
    r2 += walec(3.2, 2.3, 14, 41.2 * k_ * np.cos(a0), 41.2 * k_ * np.sin(a0), n=32)
    po = prism(P(0, 0, 52 * k_, 160).difference(P(0, 0, 38.4 * k_, 128)), 0, 1.6)
    luk = [(41.2 * k_ * np.cos(q), 41.2 * k_ * np.sin(q)) for q in np.linspace(a0 - .1, a0 + (t_[-1] - t_[0]) + .1, 20)]
    po -= prism(LineString(luk).buffer(3.6), -1, 9)
    po = prism(P(0, 0, 52 * k_, 160).difference(P(0, 0, 35 * k_, 128)), 0, 1.6) - prism(LineString(luk).buffer(3.6), -1, 9) + prism(P(0, 0, 45.2 * k_, 160).difference(P(0, 0, 43.4 * k_, 128)), 1.5, 1.6)
    wid = Manifold()
    f = np.radians(26)
    i_ = int(26 / 58 * 11)
    wid = ba + suma(bl.translate((-R0, 0, 0)).rotate((0, 0, 26)).translate((R0, 0, 0)).rotate((0, 0, 360 / n * i)).translate((0, 0, 2.6 + .9 * i)) for i in range(n)) + r2.rotate((0, 0, np.degrees(t_[i_] - t_[0]))).translate((0, 0, 9.4))
    return [("podstawa|base", ba)] + wiele("blaszka|blade", bl, n) + [("pierscien|ring", r2), ("pokrywa|cover", po)], wid


@dom(919, "Dziesięć par nożyc w pierścieniu: ściągnięty ma 9 cm, rozciągnięty 17 cm. Dwadzieścia ogniw spinasz na klik.", "Ten pairs of scissors in a ring: 9 cm closed, 17 cm open. Twenty links click together.", kam=(-78, 48), tyl=False, zmiany=ZM)
def hoberman():
    n, l = 10, 27.0
    al = np.pi / n
    A = np.array([-l * np.cos(al), -l * np.sin(al)])
    B = np.array([l * np.cos(al), -l * np.sin(al)])
    g = gladko(unary_union([LineString([tuple(A), (0, 0), tuple(B)]).buffer(3.6), P(0, 0, 4.6), P(*A, 4.6), P(*B, 4.6)]), .5)
    K = [(0.0, 0.0), tuple(A), tuple(B)]
    d = prism(g, 0, 3) + suma(oska(3, x, y, 2.9, 2.2) for x, y in K)
    u = prism(g.difference(unary_union([P(x, y, 2.42) for x, y in K])), 0, 3)
    # widok: rozchylenie o kat f; srodek nozyc w odleglosci rr od osi
    f = np.radians(38)
    # koniec w kierunku lokalnym (a, b); warunek: koncowki leza na promieniach +-pi/n
    wid = Manifold()
    q1, q2 = f, -f
    rot = lambda v, a: np.array([np.cos(a) * v[0] - np.sin(a) * v[1], np.sin(a) * v[0] + np.cos(a) * v[1]])
    p = rot(B, f)                                                           # prawy koniec ogniwa 1 (gora)
    rr = p[0] / np.tan(al) - p[1]
    p2 = rot(B, -f)
    for i in range(n):
        a = 360 / n * i
        wid += (d.rotate((0, 0, np.degrees(f))) + u.rotate((0, 0, -np.degrees(f))).translate((0, 0, 3.1))).translate((0, rr, 0)).rotate((0, 0, a))
    return wiele("ogniwo_kolki|link_pins", d, n) + wiele("ogniwo_dziury|link_holes", u, n), wid


@dom(920, "Naciskasz raz i przycisk zostaje na dole, naciskasz drugi raz i wraca, jak w długopisie. Wnętrze jest na wierzchu, więc widać, jak kołek chodzi po serduszku.", "Press once and the button stays down, press again and it comes back, like a pen. The inside is open so you can watch the peg travel around the heart.", kam=(-75, 42), tyl=False, zmiany=ZM)
def klik():
    # obudowa z prowadnicami, sprezynka i ramie z kolkiem; suwak z rowkiem
    W, L = 40.0, 74.0
    m = fazowany(R(W, L, 6), 0, 11, .8) - klocek(-11.2, 11.2, -L / 2 + 5, L / 2 + 1, 2, 30)
    # sprezyna plaska: zygzak na dole kieszeni
    z = [(-9.6, -L / 2 + 5)] + [((9.0 if i % 2 else -9.0), -L / 2 + 8.4 + 3.3 * i) for i in range(5)]
    s_ = LineString([(0, -L / 2 + 4), (0, -L / 2 + 7)] + [((9.2 if i % 2 else -9.2), -L / 2 + 7 + 2.9 * i) for i in range(1, 6)] + [(0, -L / 2 + 24.2), (0, -L / 2 + 26)]).buffer(.55, join_style=1)
    s_ = prism(affinity.translate(s_.intersection(box(-20, -L / 2 + 5.4, 20, 90)).union(box(-9, -L / 2 + 5.3, 9, -L / 2 + 6.5)).union(box(-6, -L / 2 + 25.2, 6, -L / 2 + 26.4)), 0, 0), 0, 5.6)
    # ramie z kolkiem: idzie od gory z boku obudowy
    su = prism(gladko(box(-10.8, -9, 10.8, 40), 1), 0, 7.6)
    cx, cy = 0.0, 8.0
    ro = [(0, -14), (0, -7), (-3.6, -1), (-3.6, 4.4), (0, 1.8), (3.6, 4.4), (3.6, -1), (0, -7)]
    row = LineString([(cx + x, cy + y) for x, y in ro]).buffer(1.5)
    su -= prism(row, 4.2, 20)
    su += prism(gladko(box(-7, 38, 7, 52), 2), 0, 7.6)
    ra = prism(gladko(LineString([(-16.4, 30), (-16.4, 24), (0, 24), (0, 12 - 0)]).buffer(1.0), .1), 8.6, 10.6)
    k = fazowany(box(-W / 2, 14, W / 2, 32).buffer(-3).buffer(3), 0, 2.4, .4)
    k = prism(gladko(unary_union([box(-W / 2 + .5, 22, W / 2 - .5, 32), box(-1.3, -6, 1.3, 24), P(0, -6, 2.6)]).difference(unary_union([P(s * 15.6, 27, 2.1) for s in (-1, 1)])), .4), 0, 1.6) + walec(1.2, 1.5, 5.2, 0, -6, n=20)
    m += suma(oska(1.6, s * 15.6, 27, 10.9, 1.9) for s in (-1, 1))
    wid = m + s_.translate((0, 0, 2.1)) + su.translate((0, -2.0, 2.2)) + k.rotate((0, 180, 0)).translate((0, 0, 12.6))
    return [("obudowa|housing", m), ("suwak|slider", su), ("sprezynka|spring", s_), ("ramie|arm", k)], wid


@dom(921, "Dźwignia przeskakuje przez garb na sprężynującym języku. Do niczego nie służy, tylko klika.", "The lever jumps over a hump on a springy tongue. It does nothing but click.", kam=(-58, 28), tyl=False, zmiany=MOC)
def przelacznik():
    m = fazowany(R(56, 36, 6), 0, 26, 1) - klocek(-22, 22, -8.3, 8.3, 2, 40)
    m -= przod(P(0, 18, 3.15, 24).union(Polygon([(-2.2, 20.2), (2.2, 20.2), (0, 22.4)])), -30, 30)
    jz = przod(gladko(unary_union([LineString([(-22.5, 5), (-12, 6.4), (0, 8.6), (12, 6.4), (22.5, 5)]).buffer(.8), Polygon([(-3.4, 8.4), (3.4, 8.4), (0, 11.6)])]), .2), -7.8, 7.8)
    m += jz
    d = gladko(unary_union([P(0, 0, 8), Polygon([(-6, 3), (6, 3), (4, 34), (-4, 34)]), P(0, 34, 5.4), Polygon([(-6.4, -4), (-3.4, -8.6), (0, -6.0), (3.4, -8.6), (6.4, -4)])]), .3)
    d = profil(d, 15.4, 1.2) - walec(3.1, -1, 30, n=32)
    o = drazek(35.6, 3.08)
    return [("obudowa|housing", m), ("dzwignia|lever", d), ("os|axle", o)], m + d.transform(XZ).translate((0, 7.7, 0)).rotate((0, 24, 0)).translate((0, 0, 18)) + o.rotate((0, 0, 90)).translate((0, 0, 15.2))


@dom(922, "Pokrętło 6 cm z cyframi co osiem. Dwa języczki klikają dwanaście razy na obrót.", "A 6 cm knob with numbers in steps of eight. Two tongues click twelve times per turn.", kam=(-62, 36), tyl=False, zmiany=ZM)
def sejf():
    b = fazowany(P(0, 0, 38, 128), 0, 5, .8) + prism(Polygon([(-3, 37), (3, 37), (0, 32)]), 4.9, 6) + oska(9, 0, 0, 4.9, 5.0)
    # jezyczki: luki sprezynujace na plycie
    for s in (0, 180):
        lu = [(21 * np.cos(q), 21 * np.sin(q)) for q in np.linspace(0, 1.25, 24)]
        g = LineString(lu).buffer(.8).union(P(*lu[-1], 1.5)).union(affinity.rotate(box(18.4, -5, 23.6, 1), 0, origin=(0, 0)))
        b -= prism(g.buffer(.7).difference(box(17, -9, 25, .8)), -1, 9).rotate((0, 0, s))      # okienko w plycie, jezyczek drukuje sie od stolu
        b += prism(g, 0, 9.4).rotate((0, 0, s))
    we = P(0, 0, 24.2, 96).union(unary_union([P(23.7 * np.cos(np.radians(30 * i)), 23.7 * np.sin(np.radians(30 * i)), 2.0, 20) for i in range(12)]))
    we = P(0, 0, 21.4, 96).union(unary_union([P(21.2 * np.cos(np.radians(30 * i)), 21.2 * np.sin(np.radians(30 * i)), 1.7, 20) for i in range(12)]))
    k = fazowany(P(0, 0, 31, 128), 0, 9, .8)
    k = k - prism(we.buffer(.9), -1, 5.2) + walec(8, 0, 5.3, n=48) - walec(5.25, -1, 30, n=48)
    k += Manifold.batch_hull([walec(17, 8.9, 9, n=12), walec(15, 21, 22, n=12)]) - walec(7, 8, 40, n=48)
    k -= prism(unary_union([przes(zmiesc(str(8 * i), 5, 7), 25.6 * np.sin(np.radians(30 * i)), 25.6 * np.cos(np.radians(30 * i)), -30 * i) for i in range(12)]), 8.3, 9.01)
    # druk: galka u gory, od spodu komora z sufitem -> odwracamy: plaska strona z cyframi na stole nie pasuje do galki
    ko = k
    return [("podstawa|base", b), ("pokretlo|dial", ko)], b + ko.translate((0, 0, 5.1))


@dom(923, "Dwanaście kopułek na płaskich sprężynach, drukuje się w całości. Naciskasz, odskakuje, i tak do końca lekcji.", "Twelve domes on flat springs, printed in one piece. Press, it pops back, repeat until class ends.", kam=(-65, 38), tyl=False, zmiany=ZM)
def babelki():
    m = fazowany(R(118, 90, 10), 0, 9, 1) - prism(unary_union([P(-42 + 28 * i, -28 + 28 * j, 12.4) for i in range(4) for j in range(3)]), -1, 20)
    for i in range(4):
        for j in range(3):
            sp = []
            for k in range(3):
                q = np.linspace(0, 4.2, 40)
                sp.append(LineString([((6.6 + 6.6 * t / 4.2) * np.cos(t + 2.094 * k), (6.6 + 6.6 * t / 4.2) * np.sin(t + 2.094 * k)) for t in q]).buffer(.62))
            g = unary_union(sp).intersection(P(0, 0, 12.8))
            b = prism(g, 0, 1.4) + walec(6.9, 0, 5, n=48) + (Manifold.sphere(6.9, 48).translate((0, 0, 5)).trim_by_plane((0, 0, 1), 4.9))
            m += b.translate((-42 + 28 * i, -28 + 28 * j, 0))
    return [("babelki|popper", m)]


@dom(924, "Kostka 38 mm i sześć kulek 12 mm, które wciskasz po druku. Kręcą się w gniazdach pod palcem.", "A 38 mm cube and six 12 mm balls you press in after printing. They roll in their sockets under your finger.", kam=(-55, 32), tyl=False, zmiany=ZM)
def kostka_kulki():
    a, r = 38.0, 6.0
    m = Manifold.batch_hull([prism(R(a - 4, a - 4, 3), 0, .1), prism(R(a, a, 5), 2, a - 2), prism(R(a - 4, a - 4, 3), a - .1, a)])
    osie = [(0, 0, 0), (180, 0, 0), (90, 0, 0), (-90, 0, 0), (0, 90, 0), (0, -90, 0)]
    gn = Manifold.sphere(r + .22, 48).translate((0, 0, a / 2 - 3.9)) + walec(2.7, a / 2 - 13, a / 2 - 6, n=16)
    na = suma(klocek(-.5, .5, -r - 2.4, r + 2.4, a / 2 - 5, a / 2 + 1).rotate((0, 0, k)) for k in (45, 135))
    m = m.translate((0, 0, -a / 2)) - suma((gn + na).rotate(o) for o in osie)
    # boczne gniazda maja daszek zamiast plaskiego sufitu
    m -= suma(Manifold.batch_hull([Manifold.sphere(r + .22, 48), klocek(-.3, .3, -.3, .3, 8.6, 8.8)]).translate(v) for v in ((a / 2 - 3.9, 0, 0), (3.9 - a / 2, 0, 0), (0, a / 2 - 3.9, 0), (0, 3.9 - a / 2, 0)))
    k = Manifold.sphere(r, 48)
    kd = k.trim_by_plane((0, 0, 1), -r + .5)
    m = podparte(m)
    return [("kostka|cube", m.translate((0, 0, a / 2)))] + wiele("kulka|ball", kd.translate((0, 0, r - .5)), 6), (m + suma(k.translate((0, 0, a / 2 - 3.9)).rotate(o) for o in osie)).translate((0, 0, a / 2))


@dom(925, "Przełączasz dźwignię, kręcisz korbką i wychodzi palec, który przełącza ją z powrotem. Bez prądu i bez sensu." + NIE[0], "Flip the lever, turn the crank and a finger comes out to flip it back. No power and no point." + NIE[1], kam=(-72, 26), tyl=False, zmiany=ZM)
def bezuzyteczna():
    pl = fazowany(gladko(unary_union([box(-50, -34, 50, 30), box(-50, 28, -30, 44)]), 3), 0, 4, .8) + klocek(-50, 50, -34, -30, 3.9, 24)
    kx, ky = 8.0, -8.0
    ax, ay = -22.0, -8.0                                                    # os palca
    dx, dy = -36.0, 34.0                                                    # os dzwigni
    pl += walec(7, 3.9, 5, kx, ky, n=48) + oska(7, kx, ky, 4.9) + walec(7, 3.9, 5, ax, ay, n=48) + oska(7, ax, ay, 4.9) + walec(6, 3.9, 5, dx, dy, n=48) + oska(7, dx, dy, 4.9, 3.4)
    t = np.linspace(0, 2 * np.pi, 120)[:-1]
    kr = 9 + 11 * ((1 - np.cos(t)) / 2) ** 1.5
    kz = prism(Polygon(np.c_[kr * np.cos(t), kr * np.sin(t)]), 0, 6.6) - walec(4.22, -1, 20, n=48) + galka(3.6, 12, -14, 0, 6.5)
    pa = gladko(unary_union([P(0, 0, 8), LineString([(0, 0), (6, 20), (2, 44), (-8, 56)]).buffer(4), LineString([(0, 0), (20, 12)]).buffer(4)]), 1).difference(P(0, 0, 4.22))
    pa = prism(pa, 0, 6.6)
    dz = prism(gladko(unary_union([P(0, 0, 7), box(-3.4, 0, 3.4, 34), P(0, 34, 5)]), 1).difference(P(0, 0, 3.6)), 0, 6.6)
    wid = pl + kz.rotate((0, 0, 120)).translate((kx, ky, 5.1)) + pa.translate((ax, ay, 5.1)) + dz.rotate((0, 0, 30)).translate((dx, dy, 5.1))
    return [("plyta|plate", pl), ("krzywka|cam", kz), ("palec|finger", pa), ("dzwignia|lever", dz)], wid.rotate((90, 0, 0)).translate((0, 0, 34))
