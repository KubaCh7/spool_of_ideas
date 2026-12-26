# 750. Zegar zużycia szpuli

![Zegar zużycia szpuli](podglad.jpg)

*To rendery, nie zdjęcia wydruku. Model nie był jeszcze drukowany.*

**Co to:** ile gramów zostało, przykładasz do krążka.

**Zanim wydrukujesz, zmierz** miejsce, do którego ma pasować. Wymiary w pliku są typowe, nie Twoje.

**Wymiary:** 74 x 26 x 9 mm.

## Druk (Bambu Lab P2S)

Otwórz `zegar_zuzycia_szpuli.3mf` w Bambu Studio, kliknij **Slice plate** i drukuj. Ustawienia są w pliku: PLA, dysza 0,4, warstwa 0,20 mm, bez podpór. Zużycie: ok. 6 g, ok. 22 min.

## Jak używać

Na szpulę o krążku 200 mm i rdzeniu 80 mm (`D`, `d`), szerokość 67 mm. Przykładasz do rantu: kreska przy filamencie pokazuje gramy. Liczone dla PLA 1,24 g/cm3 i nawijania z upakowaniem 0,9.

## Pliki

- `zegar_zuzycia_szpuli.3mf`: do druku
- [`setka/drukarka.py`](../../narzedzia/setka/drukarka.py): źródło, funkcja `gramy`

Tylko do użytku własnego, nie na sprzedaż: [LICENCJA.md](../../LICENCJA.md). [Lista 1000 pomysłów](../../POMYSLY_1000.md)
