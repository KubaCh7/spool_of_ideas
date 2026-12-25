"""Sto pomyslow: kazdy dzial to osobny plik. Budowanie: python -m setka [numer ...] w folderze narzedzia."""
import importlib
from .wspolne import REJESTR  # noqa: F401
for _m in ("drukarka", "biurko", "tablica", "telefon", "koty", "pojazdy", "fidgety", "gry", "dom", "ozdoby"):
    try:
        importlib.import_module(f"setka.{_m}")
    except ModuleNotFoundError as e:
        if f"setka.{_m}" not in str(e):
            raise
