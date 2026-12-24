"""Breloki z kwiatem, opcjonalnie z imieniem albo napisem. Wymiary w mm.

pip install numpy shapely trimesh manifold3d matplotlib lxml networkx
python brelok.py                          ->  flower_keychains_breloki.3mf (trzy kwiaty bez napisu)
python brelok.py plik.3mf NAPIS1 NAPIS2   ->  z napisami, kolejne kwiaty po kolei
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "narzedzia"))
from bryly import KWIATY, Manifold, Point, affinity, box, fazowany, napis, obrys, prism, relief, unary_union, zapisz  # noqa: E402

R, GRUB = 18.0, 2.6          # promien kwiatu i grubosc plytki
WYS_LITER, WYPUKLE = 8.0, 1.2
OCZKO_R = 2.2                # otwor na kolko
RODZAJE = ("stokrotka", "wisnia", "slonecznik")


def brelok(rodzaj, tekst=""):
    k = KWIATY[rodzaj](R)
    tyl = [obrys(k).buffer(1.6).buffer(-.8, 16)]
    oko = Point(0, R + 2.6)
    tyl += [oko.buffer(OCZKO_R + 2.2, 32), box(-3, R - 4, 3, R + 1)]
    if tekst:
        t = affinity.translate(napis(tekst, WYS_LITER), 0, -R - WYS_LITER - 1.6)
        b = t.bounds
        tyl += [t.buffer(2.2, 16), box(b[0] + 2, b[1] + 1, b[2] - 2, b[3] - 1), box(-9, b[3] - 2, 9, -R + 4)]
    g = unary_union(tyl).buffer(2, 16).buffer(-2, 16)
    m = fazowany(g, 0, GRUB, .4) + relief(k, GRUB - .4, 1.8, .7)
    if tekst:
        m += prism(t, GRUB - .4, GRUB + WYPUKLE)
    return m - Manifold.cylinder(20, OCZKO_R, OCZKO_R, 48).translate((oko.x, oko.y, -5))


if __name__ == "__main__":
    plik = sys.argv[1] if len(sys.argv) > 1 else Path(__file__).parent / "flower_keychains_breloki.3mf"
    teksty = sys.argv[2:] or [""] * 3
    zapisz(plik, [(f"brelok_{RODZAJE[i % 3]}_{i + 1}", brelok(RODZAJE[i % 3], t), (62 * i, 0)) for i, t in enumerate(teksty)])
