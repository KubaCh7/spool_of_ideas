"""Cztery podkladki pod kubek, kazda z innym kwiatem. Wymiary w mm.

pip install numpy shapely trimesh manifold3d matplotlib lxml networkx
python podkladki.py  ->  coasters_podkladki.3mf
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "narzedzia"))
from bryly import KWIATY, Point, affinity, fazowany, plaski, prism, zapisz  # noqa: E402

R = 46.0                              # promien podkladki; w srodku miesci sie kubek do 84 mm
SPOD, KWIAT, RANT = 2.0, 3.4, 4.6     # wysokosci: tlo, plaski kwiat (na nim stoi kubek), rant


def podkladka(rodzaj):
    k = KWIATY[rodzaj](R - 4.5)
    m = fazowany(Point(0, 0).buffer(R, 96), 0, RANT, .6) - prism(Point(0, 0).buffer(R - 3, 96), SPOD, 20)
    return m + prism(plaski(k, 1.1, rodzaj == "roza"), SPOD - .2, KWIAT)


if __name__ == "__main__":
    zapisz(Path(__file__).parent / "coasters_podkladki.3mf",
           [(f"podkladka_{n}", podkladka(n), (98 * (i % 2), 98 * (i // 2))) for i, n in enumerate(KWIATY)])
