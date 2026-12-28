# Podstawka pod stojak na Apple Watch

![Podstawka pod stojak na Apple Watch](podglad.jpg)

![Widok z tyłu](tyl.jpg)

*To rendery, nie zdjęcia wydruku.*

**Co to:** podstawka z logo i napisem WATCH do stojaka „Modern Apple Watch Charging Stand" (autor: LemonArts, MakerWorld). Jedna część: stojak wkładasz z góry w gniazdo i gotowe. Samego stojaka tu nie ma, pobierz go u autora.

**Po co:** z ciężkim zegarkiem stojak przewraca się do przodu, bo środek ciężkości wypada przed miejscem, w którym styka się ze stołem. Gniazdo jest wycięte dokładnie pod miejsca, w których stojak dotyka stołu, i ma spadek 10° do tyłu, więc zegarek sam dociska stojak. Tylne stopy chwytają dwie sprężyste blaszki, a płyta sięga o 4 cm dalej do przodu. Policzona pod Apple Watch Ultra 2 z paskiem.

**Wymiary:** 82 x 91 x 15 mm.

## Druk (Bambu Lab P2S)

Otwórz `podstawka.3mf` w Bambu Studio, kliknij **Slice plate** i drukuj. Ustawienia są w pliku. `podstawka.gcode.3mf` jest już pocięty dla P2S (dysza 0,4, PLA, płyta Textured PEI), do druku z pendrive'a.

| Ustawienie | Wartość |
|---|---|
| Filament | PLA |
| Dysza | 0,4 mm |
| Warstwa | 0,20 mm |
| Wypełnienie | 15%, 3 ściany |
| Podpory | wyłączone |
| Zużycie | ok. 26 g, ok. 56 min |

## Składanie (bez kleju)

![Montaż krok po kroku: podstawka ciemna, stojak jasny](montaz.jpg)

Jasny stojak na obrazku to model LemonArts, pokazany tylko po to, żeby było widać, gdzie wchodzi.

1. Przeciągnij kabel ładowarki przez stojak i wyprowadź go tyłem.
2. Wstaw stojak z góry, napis ma być z przodu. Zaokrąglony przód siada w siodle, a tylne stopy wchodzą między ściankę i blaszki.
3. Dociśnij tył, aż stopy dojdą do dna. Kabel ułóż w rowku z tyłu.

Gdyby tył wchodził za ciężko albo za luźno, zmień `DOCISK` na górze pliku `podstawka.py`.

## Pliki

- `podstawka.3mf`: do druku
- `podstawka.gcode.3mf`: pocięty plik prosto do drukarki
- `podstawka.py`: źródło; wymiary, spadek i docisk zmienisz na górze pliku, logo i napis bierze z `../stojak-watch/stojak.py`

Projekt fanowski do użytku prywatnego, niezwiązany z Apple. Logo i nazwa są znakami towarowymi Apple Inc. Kształt logo: [Simple Icons](https://simpleicons.org) (CC0), czcionka: Inter (OFL).

## Licencja

Tylko do użytku własnego, nie na sprzedaż. Nie sprzedawaj plików ani wydruków. Szczegóły: [LICENCJA.md](../LICENCJA.md).

Teksty na MakerWorld (po angielsku): [makerworld.md](../../english/watch-stand-base/makerworld.md)
