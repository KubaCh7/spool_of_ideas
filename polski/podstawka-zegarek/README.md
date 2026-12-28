# Podstawka pod stojak na Apple Watch

![Podstawka pod stojak na Apple Watch](podglad.jpg)

![Widok z tyłu](tyl.jpg)

*To rendery, nie zdjęcia wydruku.*

**Co to:** podstawka z logo i napisem WATCH oraz bolec, do stojaka „Modern Apple Watch Charging Stand" (autor: LemonArts, MakerWorld). Stojak zapada się w środek podstawki, a bolec trzyma go od góry. Samego stojaka tu nie ma, pobierz go u autora.

**Po co:** z ciężkim zegarkiem stojak przewraca się do przodu, bo środek ciężkości wypada przed miejscem, w którym styka się ze stołem. Stojak siedzi 13 mm w podstawce, w gnieździe wyciętym pod jego spód, i nie wyjdzie, dopóki nie wyjmiesz bolca. Płyta sięga dalej do przodu, a z tyłu opada, żeby zapięty pasek o nią nie zahaczał. Policzona pod Apple Watch Ultra 2 z paskiem.

**Wymiary:** 82 x 86 x 15 mm.

## Druk (Bambu Lab P2S)

Otwórz `podstawka.3mf` w Bambu Studio, kliknij **Slice plate** i drukuj. Ustawienia są w pliku. `podstawka.gcode.3mf` jest już pocięty dla P2S (dysza 0,4, PLA, płyta Textured PEI), do druku z pendrive'a.

| Ustawienie | Wartość |
|---|---|
| Filament | PLA |
| Dysza | 0,4 mm |
| Warstwa | 0,20 mm |
| Wypełnienie | podstawka 10%, bolec 40% |
| Podpory | wyłączone |
| Zużycie | ok. 32 g, ok. 1 h 6 min |

## Składanie (bez kleju)

![Montaż krok po kroku: podstawka ciemna, stojak jasny, bolec pomarańczowy](montaz.jpg)

Jasny stojak na obrazku to model LemonArts, pokazany tylko po to, żeby było widać, gdzie wchodzi.

1. Przeciągnij kabel ładowarki przez stojak i wyprowadź go tyłem, przez rowek.
2. Wpuść stojak z góry w podstawkę, aż dojdzie do dna. Napis ma być z przodu.
3. Wsuń bolec z prawej strony, płaską stroną do góry, pod kablem. Ma wchodzić luźno, bez wciskania.
4. Na końcu bolec sam opada i zaczepia się o ściankę. Żeby go wyjąć, unieś łebek i pociągnij.

## Pliki

- `podstawka.3mf`: do druku
- `podstawka.gcode.3mf`: pocięty plik prosto do drukarki
- `podstawka.py`: źródło; wymiary i luzy zmienisz na górze pliku, logo i napis bierze z `../stojak-watch/stojak.py`

Projekt fanowski do użytku prywatnego, niezwiązany z Apple. Logo i nazwa są znakami towarowymi Apple Inc. Kształt logo: [Simple Icons](https://simpleicons.org) (CC0), czcionka: Inter (OFL).

## Licencja

Tylko do użytku własnego, nie na sprzedaż. Nie sprzedawaj plików ani wydruków. Szczegóły: [LICENCJA.md](../LICENCJA.md).

Teksty na MakerWorld (po angielsku): [makerworld.md](../../english/watch-stand-base/makerworld.md)
