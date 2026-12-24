# Flower Keychains / Breloki kwiaty

![Trzy breloki: stokrotka, kwiat wiśni, słonecznik](podglad.jpg)

*To render, nie zdjęcie wydruku.*

**Co to:** trzy breloki z wypukłym kwiatem: stokrotka, kwiat wiśni i słonecznik. Można dodać pod kwiatem imię albo napis.

**Po co:** do kluczy, plecaka albo jako mały prezent.

**Wymiary:** ok. 37 x 44 x 5 mm, z napisem wyższe o 11 mm. Otwór na kółko 4,4 mm.

## Druk (Bambu Lab P2S)

Otwórz `breloki.3mf` w Bambu Studio, kliknij **Slice plate** i drukuj. Ustawienia są w pliku: PLA, dysza 0,4, warstwa 0,12 mm, bez podpór. Zużycie: ok. 9 g, ok. 50 min.

## Własny napis

```bash
python brelok.py moje.3mf NAPIS1 NAPIS2 NAPIS3
```

Tak zrobiony plik nie ma zapisanych ustawień druku, wybierz je w Bambu Studio.

## Pliki

- `breloki.3mf`: do druku
- `brelok.py`: źródło, wymiary zmienisz na górze pliku (kwiaty i napisy są w `../narzedzia/bryly.py`)
