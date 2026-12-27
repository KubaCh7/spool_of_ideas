"""Obraca na stole figurki, zeby kamera P2S widziala twarz.
Kamera siedzi z przodu po lewej (policzone ze zdjecia: x -32, y 37, z 147 mm), wiec najlepiej widzi strone -x, a slabiej -y.
Reszta modeli ma przod w strone -y: kamera widzi go z ukosa, a szew zostaje z tylu.
python obrot.py  -> poprawia gotowe pliki .3mf; ustaw_druk.py bierze ta sama tabele przy zapisie."""
import re
import zipfile
from pathlib import Path

import numpy as np

R = Path(__file__).resolve().parent.parent.parent
# Tylko rzeczy z twarza. Plaskie modele, pudelka, uchwyty i pojazdy zostaja, jak byly.
TYLEM = [980, 981, 988, 989, 991, 994, 995, 996, 998, 999, 1000, 936,
         "kot-na-telefon", "loaf-cat-phone-stand", "kot-lezy-telefon", "loaf-cat-phone-bed"]                      # przod w +x
BOKIEM = [42, 46, 47, "kot", "kaczka", "loaf-cat", "duck", 987, 990, 993, 997, 1022, 1023, 1032, 1038, 1039, 1073, "maine-coon", "maine-coon-cat"]          # przod w -y
OBROT = {**dict.fromkeys(TYLEM, 180), **dict.fromkeys(BOKIEM, -45)}


def kat(plik):
    """Obrot dla pliku .3mf, po numerze albo nazwie folderu."""
    for d in Path(plik).parts[-3:-1]:
        m = re.match(r"(\d{3,4})-", d)
        k = int(m[1]) if m else d
        if k in OBROT:
            return OBROT[k]
    return 0


def macierz(st, x, y, z, srodek=128.0):
    """Wpis transform z 3mf: obrot wokol osi pionowej i polozenie obrocone wokol srodka stolu."""
    c, s = np.round(np.cos(np.radians(st)), 9) + 0.0, np.round(np.sin(np.radians(st)), 9) + 0.0
    dx, dy = x - srodek, y - srodek
    l = lambda v: f"{v:.6f}".rstrip("0").rstrip(".") if v % 1 else f"{v:.0f}"
    return f"{l(c)} {l(s)} 0 {l(-s)} {l(c)} 0 0 0 1 {srodek + c * dx - s * dy:.4f} {srodek + s * dx + c * dy:.4f} {z:.4f}"


def popraw(plik):
    """Podmienia tylko polozenia w pliku. Zwraca True, gdy cos sie zmienilo."""
    st = kat(plik)
    with zipfile.ZipFile(plik) as z:
        D = [(i, z.read(i)) for i in z.namelist()]
    x = dict(D)["3D/3dmodel.model"].decode()
    if not st or 'transform="1 0 0 0 1 0 0 0 1' not in x:
        return False
    x = re.sub(r'transform="1 0 0 0 1 0 0 0 1 (\S+) (\S+) (\S+)"', lambda m: f'transform="{macierz(st, *map(float, m.groups()))}"', x)
    with zipfile.ZipFile(plik, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for n, b in D:
            z.writestr(n, x if n == "3D/3dmodel.model" else b)
    return True


if __name__ == "__main__":
    n = 0
    for kt in ("polski", "english"):
        for f in sorted((R / kt).rglob("*.3mf")):
            if ".gcode" not in f.name and "narzedzia" not in f.parts:
                n += popraw(f)
    print("obrocone:", n)
