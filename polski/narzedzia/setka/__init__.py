"""Sto pomyslow i 60 rzeczy do domu (od 101): kazdy dzial to osobny plik. Budowanie: python -m setka [numer ...] w folderze narzedzia."""
import importlib
import pasowanie  # noqa: F401  (musi byc przed modelami)
from .wspolne import REJESTR  # noqa: F401
for _m in ("drukarka", "biurko", "tablica", "telefon", "koty", "pojazdy", "fidgety", "gry", "dom", "ozdoby", "kuchnia", "lazienka", "salon", "warsztat", "kuchnia2", "lazienka2", "szafa", "salon2", "kable", "naprawy", "ogrod", "biuro2", "droga", "szkola", "drukarka", "sport", "gry2", "mechanizmy", "zabawki", "maszyny", "zwierzeta", "ozdoby2", "ostatnie"):
    try:
        importlib.import_module(f"setka.{_m}")
    except ModuleNotFoundError as e:
        if f"setka.{_m}" not in str(e):
            raise
