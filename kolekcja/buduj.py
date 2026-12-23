"""Buduje pliki kolekcji: python buduj.py [nazwa ...]  ->  <nazwa>.3mf obok skryptu. Potem ustawienia: ../narzedzia/ustaw_druk.py"""
import importlib
import sys
from pathlib import Path
TU = Path(__file__).resolve().parent
sys.path[:0] = [str(TU), str(TU.parent / "narzedzia")]
from bryly import zapisz  # noqa: E402

WSZYSTKIE = {}
for modul in ("fidgety", "gry", "przydatne", "ozdoby", "figurki"):
    if (TU / f"{modul}.py").exists():
        WSZYSTKIE.update(importlib.import_module(modul).PROJEKTY)

if __name__ == "__main__":
    for n in sys.argv[1:] or WSZYSTKIE:
        zapisz(TU / f"{n}.3mf", WSZYSTKIE[n]())
