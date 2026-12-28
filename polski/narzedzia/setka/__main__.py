"""python -m setka [numer ...] [katalog z profilami BBL]
Zapisuje ../pomysly/<nr>-<nazwa>/<nazwa>.3mf i ../../english/ideas/<nr>-<nazwa>/<nazwa>.3mf.
Z katalogiem profili (patrz ustaw_druk.py) dopisuje od razu ustawienia druku."""
import inspect
import json
import os
import sys
from pathlib import Path
from . import REJESTR
from .wspolne import rozloz, to_trimesh
from bryly import zapisz
import pasowanie

PL = Path(__file__).resolve().parent.parent.parent / "pomysly"
EN = PL.parent.parent / "english" / "ideas"


PASUJ = set(json.loads((Path(__file__).parent / "dane" / "pasowanie.json").read_text()))       # numery, w ktorych gniazda byly za ciasne


def wczytany_szczelny(plik):
    """Czy siatki sa szczelne po zapisie i ponownym wczytaniu, czyli takie, jakie dostaje slicer."""
    import trimesh
    # ustaw_druk zapisuje wspolrzedne z czterema miejscami po przecinku
    return all(trimesh.Trimesh(g.vertices.round(4), g.faces).is_watertight for g in trimesh.load(plik).geometry.values())


def szczelna(m, lekka=False, od=0):
    """Zlewa wierzcholki tak, zeby siatka w pliku byla szczelna. lekka = mniejszy plik, blad do 0,012 mm."""
    for t in ((.012, .016, .008, .02, .025, .03, .04, .05, .004, 0) if lekka else (0, .008, .015, .025, .04))[od:]:
        q = m.simplify(t) if t else m
        if to_trimesh(q).is_watertight:
            return q
    raise AssertionError("nieszczelna")


def zbuduj(nr):
    p = REJESTR[nr]
    czesci = {}
    for j, kat in ((0, PL), (1, EN)):
        n = p["en" if j else "pl"]
        plik = kat / f"{nr:03d}-{n}" / f"{n.replace('-', '_')}.3mf"
        plik.parent.mkdir(parents=True, exist_ok=True)
        dwa = "en" in inspect.signature(p["fun"]).parameters                 # model z napisem w dwoch jezykach
        w = p["fun"](en=bool(j)) if dwa else czesci.get(0) or p["fun"]()
        czesci[0 if not dwa else j] = w
        c = w[0] if isinstance(w, tuple) else w
        if nr in PASUJ:
            c = pasowanie.popraw(c, w[1])[0]
        for od in range(9 if nr > 100 else 4):                                # inne uproszczenie, gdy zaokraglenie w pliku otwiera siatke
            zapisz(plik, [(q[0].split("|")[j], szczelna(q[1], nr > 100, od), *q[2:]) for q in rozloz(c)])
            if wczytany_szczelny(plik):
                break
        else:
            raise AssertionError(f"{plik.name}: siatka nieszczelna po zapisie")
    return czesci


def ustawienia(nr):
    """Wpisy do ustaw_druk.PROJEKTY dla obu jezykow."""
    import ustaw_druk as u
    p, w = REJESTR[nr], {}
    for j, kat in ((0, PL), (1, EN)):
        n = p["en" if j else "pl"]
        plik = os.path.relpath(kat / f"{nr:03d}-{n}" / f"{n.replace('-', '_')}.3mf", u.REPO)
        w[plik] = (u._W[p["warstwa"]], p["zmiany"], {k.split("|")[j]: v for k, v in p["osobne"].items()})
    return w


if __name__ == "__main__":
    numery = [int(a) for a in sys.argv[1:] if a.isdigit()] or sorted(REJESTR)
    profile = [a for a in sys.argv[1:] if not a.isdigit()]
    for n in numery:
        print(n, REJESTR[n]["pl"])
        zbuduj(n)
    if profile:
        import ustaw_druk as u
        u.PROJEKTY = {k: v for n in numery for k, v in ustawienia(n).items()}
        u.main(Path(profile[0]))
