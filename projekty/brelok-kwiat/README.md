# Flower Keychains / Breloki kwiaty

![Flower Keychains / Breloki kwiaty](podglad.jpg)

*These are renders, not photos of a print. / To rendery, nie zdjęcia wydruku.*

[English](#english) | [Polski](#polski) | [MakerWorld](makerworld.md)

## English

**What it is:** three keychains with a raised flower: a daisy, a cherry blossom and a sunflower. You can add a name or text under the flower.

**What it's for:** keys, a backpack or a small gift.

**Size:** approx. 37 x 44 x 5 mm, 11 mm taller with text. Key ring hole 4.4 mm.

### Printing (Bambu Lab P2S)

Open `flower_keychains_breloki.3mf` in Bambu Studio, click **Slice plate** and print. The settings are in the file: PLA, 0.4 nozzle, 0.12 mm layers, no supports. Usage: approx. 9 g, approx. 50 min.

### Your own text

```bash
python brelok.py my.3mf TEXT1 TEXT2 TEXT3
```

A file made this way has no print settings saved, choose them in Bambu Studio.

### Files

- `flower_keychains_breloki.3mf`: for printing
- `brelok.py`: source, sizes can be changed at the top of the file (flowers and lettering are in `../../narzedzia/bryly.py`)

**License:** for personal use only, not for sale. Do not sell the files or the prints. See [LICENSE.md](../../LICENSE.md).

## Polski

**Co to:** trzy breloki z wypukłym kwiatem: stokrotka, kwiat wiśni i słonecznik. Można dodać pod kwiatem imię albo napis.

**Po co:** do kluczy, plecaka albo jako mały prezent.

**Wymiary:** ok. 37 x 44 x 5 mm, z napisem wyższe o 11 mm. Otwór na kółko 4,4 mm.

### Druk (Bambu Lab P2S)

Otwórz `flower_keychains_breloki.3mf` w Bambu Studio, kliknij **Slice plate** i drukuj. Ustawienia są w pliku: PLA, dysza 0,4, warstwa 0,12 mm, bez podpór. Zużycie: ok. 9 g, ok. 50 min.

### Własny napis

```bash
python brelok.py moje.3mf NAPIS1 NAPIS2 NAPIS3
```

Tak zrobiony plik nie ma zapisanych ustawień druku, wybierz je w Bambu Studio.

### Pliki

- `flower_keychains_breloki.3mf`: do druku
- `brelok.py`: źródło, wymiary zmienisz na górze pliku (kwiaty i napisy są w `../../narzedzia/bryly.py`)

**Licencja:** tylko do użytku własnego, nie na sprzedaż. Nie sprzedawaj plików ani wydruków. Szczegóły: [LICENSE.md](../../LICENSE.md).
