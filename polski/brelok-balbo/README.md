# Brelok z kotem Balbo

![Brelok z kotem Balbo](podglad.jpg)

*To rendery, nie zdjęcia wydruku.*

**Co to:** brelok z twarzą Balbo, maine coona, z obu stron. Napis BALBO jest na obu bokach. Oczy są wycięte na wylot, a pyszczek jest wypukły, więc twarz widać nawet w jednym czarnym kolorze.

**Po co:** do kluczy, plecaka albo na prezent.

**Wymiary:** ok. 47 x 59 x 18 mm. Otwór na kółko 4,5 mm.

## Druk (Bambu Lab P2S)

Otwórz `balbo.3mf` w Bambu Studio. Ustawienia są już zapisane w pliku: otwórz, kliknij **Slice plate** i drukuj. Na plate są dwie połówki, dwa kołki i klin. Wszystkie części są potrzebne.

| Ustawienie | Wartość |
|---|---|
| Filament | PLA, czarny, najlepiej matowy |
| Dysza | 0,4 mm |
| Warstwa | 0,08 mm (0,12 szybciej, ale z widocznymi schodkami) |
| Ściany | 3 |
| Wypełnienie | 15% |
| Podpory | wyłączone |
| Brim | tylko przy kołkach |
| Zużycie | ok. 14 g, ok. 2 h 10 min |

Symulacja warstw: po lewej 0,12 mm, po prawej 0,08 mm.

![Symulacja warstw 0,12 i 0,08 mm](warstwy.jpg)

### Cztery naraz

`balbo_x4.3mf` to cztery takie same breloki na jednym plate: 8 połówek, 4 kliny i 8 kołków. Zużycie ok. 57 g, ok. 8 h 20 min. Najpierw wydrukuj jeden z `balbo.3mf` i sprawdź, czy klin dobrze siedzi.

![Plate z czterema kompletami](plate_x4.jpg)

## Składanie (bez kleju)

![Składanie: kołki, klin, kółko](skladanie.jpg)

Klin na jaskółczy ogon spina połówki i ma na końcu własne oczko. Kółko od kluczy przechodzi przez trzy oczka naraz: dwa z połówek i jedno z klina. Dopóki kółko jest założone, nic się nie rozłoży.

1. Włóż dwa kołki w otwory jednej połówki i nałóż na nią drugą.
2. Wsuń klin od góry między oczka, ściętym końcem do przodu.
3. Dociśnij do oporu, aż trzy otwory będą w jednej linii.
4. Przełóż kółko przez wszystkie trzy.

Pod koniec klin stawia lekki opór: ma cienkie żeberka, które zgniatają się na wymiar. Jeśli i tak chodzi za luźno albo za ciężko, zmień `ZEBRO` na górze `balbo.py`.

Rozkładanie: zdejmij kółko i wyciągnij klin za wystający czubek oczka. Jak nie chce wyjść, wypchnij go od dołu czymś cienkim (do 2 mm), przez dziurkę w brodzie.

## Pliki

- `balbo.3mf`: do druku, jeden brelok
- `balbo_x4.3mf`: do druku, cztery breloki
- `balbo.py`: źródło; napis, wymiary i otwór zmienisz na górze pliku

## Licencja

Tylko do użytku własnego, nie na sprzedaż. Nie sprzedawaj plików ani wydruków. Szczegóły: [LICENCJA.md](../LICENCJA.md).

Teksty na MakerWorld (po angielsku): [makerworld.md](../../english/balbo-cat-keychain/makerworld.md)
