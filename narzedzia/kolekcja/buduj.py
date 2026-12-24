"""Buduje fidgety, gry, rzeczy na biurko i ozdoby: python buduj.py [nazwa ...]  ->  projekty/<folder>/<PLIK[nazwa]>.3mf
Potem ustawienia druku: ../ustaw_druk.py"""
import importlib
import sys
from pathlib import Path
TU = Path(__file__).resolve().parent
sys.path[:0] = [str(TU), str(TU.parent)]
from bryly import zapisz  # noqa: E402
from nazwy import PLIK  # noqa: E402

FOLDER = {"kot_3x": "kot", "kot_en": "kot"}               # dodatkowe wersje leza obok zwyklej
WSZYSTKIE = {}
for modul in ("fidgety", "gry", "przydatne", "ozdoby", "figurki"):
    if (TU / f"{modul}.py").exists():
        WSZYSTKIE.update(importlib.import_module(modul).PROJEKTY)

if __name__ == "__main__":
    for n in sys.argv[1:] or WSZYSTKIE:
        zapisz(TU.parent.parent / "projekty" / FOLDER.get(n, n.replace("_", "-")) / f"{PLIK[n]}.3mf", WSZYSTKIE[n]())
