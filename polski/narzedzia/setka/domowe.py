"""Wspolne dla rzeczy do domu (numery od 101): nazwy bierze z ../tysiac/*.txt, zeby byly takie same jak na liscie."""
from pathlib import Path
from .wspolne import *  # noqa: F403
from .wspolne import projekt

def gladko(g, r=.7):
    """Zaokraglone rogi, bez setek punktow na luku: mniejsze pliki, blad do 0,01 mm."""
    return g.buffer(-r).buffer(2 * r, 8).buffer(-r, 8).simplify(.01)


def fazowany(g, z0, z1, f=.5):
    """Jak w bryly.py, ale ze schodkami co 0,2 mm (tyle ma warstwa)."""
    g = g.simplify(.01)
    n = max(1, round(f / .2))
    m = prism(g, z0 + f, z1 - f)
    for i in range(n):
        q = g.buffer(-f * (1 - (i + .5) / n), 8).simplify(.01)
        m += prism(q, z0 + f * i / n, z0 + f * (i + 1) / n + .04) + prism(q, z1 - f * (i + 1) / n - .04, z1 - f * i / n)
    return m


LEZY = np.array([[0, 0, 1, 0], [1, 0, 0, 0], [0, 1, 0, 0]], float)         # profil (y, z) lezacy na stole -> stoi, grubosc w strone +x
LISTA = {}
_n = 101
for _p in "1234":
    for _l in (Path(__file__).resolve().parent.parent / "tysiac" / f"{_p}.txt").read_text(encoding="utf-8").splitlines():
        if _l and not _l.startswith("# "):
            LISTA[_n] = _l.split("|")
            _n += 1


def slug(t):
    t = t.lower().translate(str.maketrans("ąćęłńóśźż", "acelnoszz")).replace("'", "")
    return "-".join("".join(c if c.isalnum() else " " for c in t).split())


def dom(nr, pl, en, kam=(-60, 24), **kw):
    n = LISTA[nr]
    kw.setdefault("zmiany", {**TYL, "wall_loops": "3"})
    return projekt(nr, slug(n[0]), slug(n[2]), 20, kam=kam, uz=(pl, en), **kw)


def profil(g, h, f=.6):
    """Plaski ksztalt lezacy na stole, mocny w swojej plaszczyznie."""
    return fazowany(gladko(g, .4), 0, h, f)


def glowna(m):
    """Najwieksza czesc, bez okruszkow po odejmowaniu."""
    return max(m.decompose(), key=lambda q: q.volume())


def stoi(m, x=0.0, y=0.0, z=0.0):
    return m.transform(LEZY).translate((x, y, z))


def wiele(nazwa, m, n):
    a, b = nazwa.split("|")
    return [(f"{a}_{i + 1}|{b}_{i + 1}", m) for i in range(n)]


def wkret(x, z, y0, y1, r=2.2):
    """Otwor na wkret w poprzek sciany (os y), z daszkiem, zeby sie wydrukowal bez podpor."""
    return przod(P(x, z, r, 24).union(Polygon([(x - r * .72, z + r * .69), (x + r * .72, z + r * .69), (x, z + r * 1.42)])), y0, y1)


def drazek(L, r=8.0):
    """Osmiokatny pret lezacy wzdluz x, plaski spod."""
    o = Polygon([(r * np.cos(np.pi / 8 + np.pi / 4 * i), r * np.cos(np.pi / 8) + r * np.sin(np.pi / 8 + np.pi / 4 * i)) for i in range(8)])
    return bok(o, -L / 2, L / 2)


def krzywa2(pk, n=60):
    """Gladka krzywa przez punkty w plaszczyznie."""
    p = np.array([pk[0], *pk, pk[-1]], float)
    out, m = [], max(2, n // (len(pk) - 1))
    for i in range(1, len(p) - 2):
        for t in np.linspace(0, 1, m, endpoint=False):
            out.append(.5 * (2 * p[i] + (p[i + 1] - p[i - 1]) * t + (2 * p[i - 1] - 5 * p[i] + 4 * p[i + 1] - p[i + 2]) * t ** 2 + (3 * p[i] - p[i - 1] - 3 * p[i + 1] + p[i + 2]) * t ** 3))
    return LineString([tuple(q) for q in out] + [tuple(p[-2])])


def obejma(q, h=22.0):
    """Zatrzask na kij o promieniu q, do przykrecenia. Drukuje sie na stojaco."""
    y = -(q + 10)
    c = P(0, y, q + 4.2).difference(Polygon([(0, y + q * .25), (-q * 1.35, y - q - 9), (q * 1.35, y - q - 9)])).union(box(-9, y + q + 1, 9, 0)).difference(P(0, y, q + .25))
    c = gladko(c, .9).union(R(2 * q + 32, 5, 1).buffer(0))
    c = c.union(affinity.translate(R(2 * q + 32, 5, 1), 0, -2.5)).intersection(box(-99, -99, 99, 0))
    m = prism(c, 0, h)
    return m - suma(wkret(s * (q + 10.5), h / 2, -9, 1) + walec(4.4, 0, 9, n=32).rotate((90, 0, 0)).translate((s * (q + 10.5), -4.0, h / 2)) for s in (-1, 1))


def wspornik(gl, r):
    """Ramie do sciany z ukosnym gniazdem na drazek; plyta na stole, z = odleglosc od sciany, y = gora."""
    ram = Polygon([(-34, 0), (26, 0), (26, 8), (r + 6, gl + r + 3), (-r - 5, gl + r + 3), (-r - 6, gl - r)])
    ram = gladko(ram, 1).difference(P(0, gl, r + .35).union(affinity.translate(affinity.rotate(box(0, -r - .35, 80, r + .35), 45, origin=(0, 0)), 0, gl)))
    m = bok(ram, 0, 8) + fazowany(box(0, -34, 34, 26).buffer(-4).buffer(4), 0, 5, .6)
    return m - walec(2.3, -1, 9, 22, -22) - walec(2.3, 2.8, 5.1, 22, -22, r2=4.6) - walec(2.3, -1, 9, 22, 14) - walec(2.3, 2.8, 5.1, 22, 14, r2=4.6)


def kieszen(w, d, h, xs, gl=52.0):
    """Kieszen z kratki z kanalami na plaskie haki z tylu. Srodek w zerze, plecy na y = d / 2."""
    g = R(w, d, 8)
    m = pudlo(g, h, 1.3, 1.2)
    m -= przod(siatka(box(-w / 2 + 9, 4, w / 2 - 9, h - 4), 17, 2.8, 1.5, 3), -d / 2 - 1, -d / 2 + 1.5)
    for x in xs:
        m += prism(box(x - 14, d / 2 - 1, x + 14, d / 2 + 7), 0, h) - klocek(x - 11.2, x + 11.2, d / 2 + .4, d / 2 + 5.0, h - gl, h + 1)
    return m


# ---------- rodziny ksztaltow, z ktorych sklada sie wiekszosc rzeczy ----------
def przegrody(w, d, xs, h, t=2.0, dno=2.2, a=17):
    """Podstawa z kratki i pionowe scianki w miejscach xs."""
    g = R(w, d, 8)
    pas = unary_union([box(x - 5, -d, x + 5, d) for x in xs])
    m = prism(g.difference(siatka(g, a, 3.2, 1.1, 7).difference(pas)), 0, dno)
    p = gladko(Polygon([(-d / 2 + 3, 0), (d / 2 - 3, 0), (d / 2 - 3, h * .72), (d / 2 - 3 - h * .28, h), (-d / 2 + 3 + h * .28, h), (-d / 2 + 3, h * .72)]), 3).union(box(-d / 2 + 3, 0, d / 2 - 3, 8))
    p = p.difference(siatka(p.intersection(box(-d, 4, d, h)), 30, 6, 1.3, 7))
    return m + suma(bok(p, x - t / 2, x + t / 2) for x in xs)


def plyta(w, h, sruby=True, gr=4.5, r=8):
    """Plyta scienna lezaca na stole, os y = gora. Dwa wkrety w pionie albo poziomie."""
    m = fazowany(R(w, h, r), 0, gr, .7)
    if sruby:
        P_ = [(s * (w / 2 - 11), 0) for s in (-1, 1)] if w > h else [(0, s * (h / 2 - 10)) for s in (-1, 1)]
        m -= suma(walec(2.3, -1, 9, x, y, n=24) + walec(2.3, gr - 2.2, gr + .05, x, y, r2=4.6, n=32) for x, y in P_)
    return m


def haki(L, xs, gl=30.0, w=32.0, r=4.6, sruby=None):
    """Listwa scienna z kolkami odchylonymi w gore."""
    m = fazowany(R(L, w, 8), 0, 5, .8)
    k = (walec(r + 2.4, 0, 6, r2=r) + walec(r, 0, gl) + Manifold.sphere(r + 1.4, 32).translate((0, 0, gl))).trim_by_plane((0, 0, 1), -3).rotate((-22, 0, 0))
    m += suma(k.translate((x, -3, 4)) for x in xs)
    s = sruby or [-(L / 2 - 9), L / 2 - 9]
    m = m.trim_by_plane((0, 0, 1), 0)
    return m - suma(walec(2.3, -1, 9, x, 5, n=24) + walec(2.3, 2.8, 5.05, x, 5, r2=4.6, n=32) for x in s)


def jot(gl, prz, tyl, szer, t=3.4, sciana=False, dno=0.0):
    """Hak w ksztalcie litery J do przykrecenia: glebokosc gl, przod prz, plecy tyl. Drukuje sie na boku."""
    g = unary_union([box(0, 0, t, tyl), box(0, 0, gl + 2 * t, t), box(gl + t, 0, gl + 2 * t, prz), Polygon([(t, t), (t + 5, t), (t, t + 5)])])
    m = prism(gladko(g, .8), 0, szer)
    if sciana:
        m += prism(gladko(box(0, 0, gl + 2 * t, prz), .8), 0, 2)
    for z in ((szer / 2,) if szer < 34 else (9, szer - 9)):
        o = walec(2.3, -9, 99, n=24).rotate((0, 90, 0)).translate((0, tyl - 10, z)) ^ klocek(-1, t + 1, 0, tyl, 0, szer)
        m -= o + walec(2.3, 0, 2.3, r2=4.6, n=32).rotate((0, 90, 0)).translate((t - 2.25, tyl - 10, z))
    return m


def jot_stoi(m, x=0.0):
    """J z drukowania do uzycia: sciana na y = 0, hak w strone -y."""
    return m.transform(np.array([[0, 0, 1, x], [-1, 0, 0, 0], [0, 1, 0, 0]], float))


def kieszen_wkret(w, d, h, krata=True, dno=True, tyl=24.0, s=1.6):
    """Kieszen scienna: pudelko z wyzszymi plecami i dwoma otworami na wkrety."""
    g = R(w, d, min(6, d / 2 - 1))
    m = pudlo(g, h, s, 1.6)
    if not dno:
        m -= prism(siatka(g.buffer(-1), 9, 2, 1.1, 2), -1, 9)
    if krata:
        m -= przod(siatka(box(-w / 2 + 7, 4, w / 2 - 7, h - 3), 14, 2.6, 1.5, 2), -d / 2 - 1, -d / 2 + s + .2)
    pl = przod(gladko(box(-w / 2 + 2, 2, w / 2 - 2, h + tyl).union(box(-w / 2 + 2, 0, w / 2 - 2, 9)), .1).buffer(-5).buffer(5).union(box(-w / 2 + 2, 0, w / 2 - 2, 20)), d / 2 - 3.2, d / 2)
    m += pl
    X = (-w / 2 + 12, w / 2 - 12) if w > 44 else (0,)
    return m - suma(wkret(x, h + tyl - 11, d / 2 - 9, d / 2 + 1) for x in X)


def kubki(n, r, h, krata=True):
    """Kilka polaczonych kubkow w rzedzie, z odplywem."""
    X = [(i - (n - 1) / 2) * (2 * r + 6) for i in range(n)]
    g = unary_union([P(x, 0, r + 1.8, 96) for x in X] + ([box(X[0], -r * .4, X[-1], r * .4)] if n > 1 else []))
    m = fazowany(gladko(g, 2), 0, h + 4, .7).trim_by_plane((0, 0, -1), -h) - suma(walec(r, 1.8, h + 9, x, 0, n=96) for x in X)
    m -= suma(prism(affinity.translate(unary_union([box(-r * .6, y - 1.2, r * .6, y + 1.2) for y in np.linspace(-r * .4, r * .4, 4)]), x, 0), -1, 9) for x in X)
    if krata:
        o = unary_union([Polygon([(q - 6, h * .55), (q, h * .55 - 10), (q + 6, h * .55), (q, h * .55 + 10)]) for x in X for q in (x - r * .5, x, x + r * .5)])
        m -= przod(o, -r - 9, r + 9)
    return m


def przegrodki(w, d, h, nx, ny, s=1.2, dno=1.2, r=6.0, krata=False):
    """Pudelko podzielone na nx x ny rownych pol."""
    g = R(w, d, r)
    m = pudlo(g, h, s, dno)
    if krata:
        q = siatka(box(-w / 2 + r + 2, 4, w / 2 - r - 2, h - 2), 15, 2.8, 1.45, 2)
        m -= przod(q, -d / 2 - 1, -d / 2 + s + .1) + przod(q, d / 2 - s - .1, d / 2 + 1)
    m += suma(klocek(-w / 2 + w / nx * i - .5, -w / 2 + w / nx * i + .5, -d / 2 + .5, d / 2 - .5, .5, h - 1.5) for i in range(1, nx))
    return m + suma(klocek(-w / 2 + .5, w / 2 - .5, -d / 2 + d / ny * i - .5, -d / 2 + d / ny * i + .5, .5, h - 1.5) for i in range(1, ny))


def pochyly(kat, wys, polka, prog, szer, t=3.6, noga=None):
    """Podstawka z jednego profilu: oparcie pochylone o kat od pionu, polka z progiem. Drukuje sie na boku."""
    s, c = np.sin(np.radians(kat)), np.cos(np.radians(kat))
    A = lambda u, v: (u * c + v * s, 10 - u * s + v * c)                   # u w glab, v w gore oparcia
    L = noga or wys * s + 34
    g = [LineString([A(0, wys), A(0, 0), A(-polka, 0), A(-polka, prog)]).buffer(t / 2), LineString([(A(-polka, 0)[0], 1.9), (L, 1.9)]).buffer(1.9, cap_style=2),
         LineString([A(0, wys * .72), (L - 3, 2)]).buffer(t / 2), LineString([A(-polka, 0), (A(-polka, 0)[0] + 1, 1)]).buffer(t / 2), LineString([A(0, 0), (A(0, 0)[0] + 2, 1)]).buffer(t / 2)]
    g = gladko(unary_union(g), 1.4).intersection(box(-400, 0, 400, 400))
    return prism(g, 0, szer)


def zawieszka(T, przod_, tyl, reszta, szer=20.0, t=3.4):
    """Hak zakladany na krawedz grubosci T: z przodu (x < 0) dlugosc przod_, z tylu tyl, plus dodatkowy ksztalt."""
    g = unary_union([box(-t, -przod_, 0, t), box(-t, 0, T + t, t), box(T, -tyl, T + t, t), P(T + .2, -tyl + 2, 1.0), reszta])
    return profil(g, szer, .7)


def hak_plytki(T, szer=24.0, tyl=22.0, t=3.4, gr=3.4):
    """Osobny hak na krawedz grubosci T, wciskany w szczeliny plaskiej plytki o grubosci gr.
    Zwraca (hak do druku, funkcja szczelina(x, y), funkcja na_plytce(x, y)). Plytka lezy licem na stole, plecy u gory, y = gora."""
    g = unary_union([box(-gr, 0, .1, t), box(0, -5, 3, t), box(0, 0, T + 3.4, t), box(T, -tyl, T + 3.4, t), P(T + .2, -tyl + 2, 1.1)])
    h = profil(gladko(g, .3).union(box(-gr, 0, .1, t)), szer, .4)
    sz = lambda x, y: klocek(x - szer / 2 - .12, x + szer / 2 + .12, y - .06, y + t + .06, -1, gr + 1)
    na = lambda x, y: h.transform(np.array([[0, 0, 1, x - szer / 2], [0, 1, 0, y], [1, 0, 0, gr]], float))
    return h, sz, na


def z_oczkiem(ksz, x, r=3.4, gr=3.0):
    """Plaska zawieszka z oczkiem na wcisk na kabel, ucho albo pasek."""
    g = ksz.union(P(x, 0, r + 2.8)).union(box(min(0, x), -3, max(0, x), 3).difference(P(x, 0, r)))
    s = 1 if x > 0 else -1
    return profil(g.difference(P(x, 0, r)).difference(Polygon([(x, 0), (x + s * 20, -11), (x + s * 20, 11)])), gr, .4)


def szyna_sloikow(D, H, n, dl=None):
    """Szyny pod polke: zakretka o srednicy D i wysokosci H wisi na rantach."""
    pr = Polygon([(D / 2, 2.9), (D / 2 + 3.2, 2.9), (D / 2 + 3.2, 3.6 + H + 6.4), (D / 2 - 3.4, 3.6 + H + 6.4), (D / 2 - 3.4, 3.6 + H + 4.0), (D / 2, 3.6 + H)])
    b, l, m = D + 10.2, D + 8, Manifold()
    for i in range(n):
        c = prism(R(b, l, 4), 0, 3.6) - prism(siatka(R(D, D, 4), 16, 5, 1.1, 4).difference(box(-D, -7, D, 7)), -1, 9)
        c += przod(pr, -l / 2, l / 2) + przod(affinity.scale(pr, -1, 1, origin=(0, 0)), -l / 2, l / 2) + klocek(-D / 2 - 1, D / 2 + 1, l / 2 - 3, l / 2, 3, 3.6 + H - 2)
        c -= suma(walec(2.3, -1, 9, x, 0, n=24) + walec(2.3, 1.5, 3.7, x, 0, r2=4.6, n=24) for x in (-D * .3, D * .3))
        m += c.translate(((i - (n - 1) / 2) * (b - .2), 0, 0))
    return m


def nozki_stolu(w, d, h, t=2.6):
    """Plyta z kratki na dwoch plaskich nogach, na wcisk: (plyta, noga)."""
    g = R(w, d, 8)
    X = w / 2 - 18
    pas = unary_union([box(s * X - 8, -d, s * X + 8, d) for s in (-1, 1)])
    p = prism(g.difference(siatka(g, 18, 3.6, 1.1, 7).difference(pas)), 0, 2.6) + prism(box(-w / 2 + 14, -d / 2, w / 2 - 14, -d / 2 + 1.6).union(box(-w / 2 + 14, d / 2 - 1.6, w / 2 - 14, d / 2)), 0, 8)
    Y = (-d / 4, d / 4)
    p -= suma(klocek(s * X - 2.1, s * X + 2.1, y - 9.12, y + 9.12, -1, 5) for s in (-1, 1) for y in Y)
    n = box(-d / 2 + 6, 0, d / 2 - 6, h).difference(gladko(Polygon([(-d / 2 + 18, -9), (d / 2 - 18, -9), (d / 2 - 26, h - 14), (-d / 2 + 26, h - 14)]), 6))
    n = n.union(unary_union([box(y - 9, h - 1, y + 9, h + 2.5) for y in Y]))
    n = prism(n, 0, 4)
    return p, n, p.translate((0, 0, h)) + suma(stoi(n, s * X - 2) for s in (-1, 1))


def zmiesc(t, wys, szer):
    """Napis o wysokosci wys, zwezony tak, zeby zmiescil sie w szerokosci szer. Srodek w zerze."""
    g = affinity.translate(napis(t, wys), 0, -wys / 2)
    k = min(1, szer / (g.bounds[2] - g.bounds[0]))
    return affinity.scale(g, k, k, origin=(0, 0))


def _suw(c, a=5.4, b=3.2, h=5.0):
    return Polygon([(-a - c, 0), (a + c, 0), (b + c, h), (-b - c, h)])


def suwaki(T, kol=2, wys=7.0, sz=50.0, skok=19.2, bieg=26.0, uchwyt=True):
    """Tabliczka z napisami i suwakami drukowanymi na miejscu. Zwraca (bryla, ile kawalkow)."""
    n = -(-len(T) // kol)
    W, H = kol * (sz + bieg + 18) + 6, n * skok + 14 + (8 if uchwyt else 0)
    m, su = fazowany(R(W, H, 8), 0, 5, .6), Manifold()
    for i, t in enumerate(T):
        x = -W / 2 + 3 + (i // n) * (sz + bieg + 18)
        y = H / 2 - (15 if uchwyt else 7) - skok * (i % n + .5)
        m -= prism(affinity.translate(zmiesc(t, wys, sz), x + 6 + sz / 2, y), 4.3, 9)
        X = x + sz + 10 + bieg / 2
        m -= bok(affinity.translate(_suw(.42), y, 0).union(box(y - 5.82, -1, y + 5.82, .01)), X - bieg / 2, X + bieg / 2)
        su += bok(affinity.translate(_suw(0), y, 0), X - bieg / 2 + .5, X - bieg / 2 + 11.5) + klocek(X - bieg / 2 + 4.6, X - bieg / 2 + 7.4, y - 3, y + 3, 4.9, 6.4)
    if uchwyt:
        m -= walec(2.4, -1, 9, 0, H / 2 - 7, n=24)
    return m + su, len(T) + 1


def przesuwka(a, b, W=150.0, H=46.0, wys=11.0):
    """Dwa napisy i zaslona, ktora zakrywa jeden z nich. Zaslona drukuje sie na miejscu."""
    m = fazowany(R(W, H, 7), 0, 7, .7)
    pr = lambda c: Polygon([(-H / 2 + 8 - c, 2.2 - c * .7), (H / 2 - 8 + c, 2.2 - c * .7), (H / 2 - 8 + c, 3.4), (H / 2 - 11.4 + c, 7.2), (-H / 2 + 11.4 - c, 7.2), (-H / 2 + 8 - c, 3.4)])
    m -= bok(pr(.4), -W / 2 + 6, W / 2 - 6)
    for s, t in ((-1, a), (1, b)):
        m -= prism(affinity.translate(zmiesc(t, wys, W / 2 - 16), s * (W / 4 - 3), 0), 1.2, 3)
    z = bok(pr(0), -W / 2 + 6.5, -1.5)
    z = z - suma(klocek(x - .7, x + .7, -9, 9, 6.3, 9) for x in (-W / 4 - 8, -W / 4 - 3, -W / 4 + 2))
    return m + z


def tarcza(etyk, r=26.0, wys=5.0, gr=4.0, ucho=True, rt=12.0, wyb=0.0):
    """Zawieszka z pokretlem drukowanym na miejscu i napisami dookola."""
    t, d = obrotowe(rt, gr)
    g = P(0, 0, r + 4, 96)
    if ucho:
        g = g.union(box(-7, 0, 7, r + 13).buffer(-3).buffer(3))
    m = fazowany(gladko(g, 2), 0, gr, .5) - d
    if ucho:
        m -= walec(2.6, -1, 9, 0, r + 7.5, n=24)
    for i, e in enumerate(etyk):
        q = 2 * np.pi * i / len(etyk)
        w = zmiesc(e, wys, 2 * np.pi * (r - 4) / len(etyk) * .86)
        m -= prism(affinity.translate(w, (r - 3.4) * np.sin(q), (r - 3.4) * np.cos(q)), gr - .6, 9)
    t -= prism(affinity.scale(Polygon([(-3, -9), (3, -9), (2, 3), (5, 3), (0, 11.0), (-5, 3), (-2, 3)]), rt / 13, rt / 13, origin=(0, 0)), gr - .8, 9)
    return m + t


def spinacz(L=60.0, W=16.0, h=10.0, zab=True):
    """Klamerka z jednej czesci: dwa ramiona i sprezysty luk."""
    a = unary_union([Polygon([(0, .35), (L * .42, .35), (L * .46, 2.6), (L * .74, 2.6), (L, 5), (L, 9.4), (L * .72, 6.6), (4, 5.6), (0, 3)]), Polygon([(L * .3, .3), (L * .36, .3), (L * .33, -.4)]) if zab else Polygon()])
    g = unary_union([a, affinity.scale(a.intersection(box(-9, .3, 999, 99)), 1, -1, origin=(0, 0)), P(L * .6, 0, 4.4).difference(P(L * .6, 0, 2.6))])
    return prism(gladko(g, .3), 0, h)


def spodek(w, d, h, r=14.0, zebra=True, s=1.8):
    """Tacka z zeberkami."""
    g = R(w, d, r)
    m = fazowany(g, 0, h + 1, .8).trim_by_plane((0, 0, -1), -h) - prism(g.buffer(-s, 16), 1.4, h + 9)
    if zebra:
        n = int((w + d) / 13) + 2
        m += prism(unary_union([LineString([(-w / 2 - d / 2 + 13 * i, -d / 2 - 5), (-w / 2 - d / 2 + 13 * i + d * .4, d / 2 + 5)]).buffer(.9) for i in range(n)]).intersection(g.buffer(-s - 4)), 1.3, 4.6)
    return m
