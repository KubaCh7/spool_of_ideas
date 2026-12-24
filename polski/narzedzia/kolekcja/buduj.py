"""Buduje fidgety, gry, rzeczy na biurko i ozdoby: python buduj.py [nazwa ...]  ->  polski/<folder>/<nazwa>.3mf
Wersje angielskie robi ../english.py, tylko kot z angielskim napisem powstaje tutaj (kot_en, kot_3x_en).
Potem ustawienia druku: ../ustaw_druk.py"""
import importlib
import sys
from pathlib import Path
TU = Path(__file__).resolve().parent
sys.path[:0] = [str(TU), str(TU.parent)]
from bryly import zapisz  # noqa: E402

GDZIE = {"kot_3x": "kot/kot_3x", "kot_en": "../english/loaf-cat/loaf_cat", "kot_3x_en": "../english/loaf-cat/loaf_cat_3x"}   # reszta: <nazwa>/<nazwa>
WSZYSTKIE = {}
for modul in ("fidgety", "gry", "przydatne", "ozdoby", "figurki"):
    if (TU / f"{modul}.py").exists():
        WSZYSTKIE.update(importlib.import_module(modul).PROJEKTY)

if __name__ == "__main__":
    for n in sys.argv[1:] or WSZYSTKIE:
        zapisz(TU.parent.parent / (GDZIE.get(n, f"{n.replace('_', '-')}/{n}") + ".3mf"), WSZYSTKIE[n]())
