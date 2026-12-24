# Brelok czołg MACIEK

![Brelok czołg MACIEK](podglad.jpg)

![Widok z tyłu](tyl.jpg)

*To rendery, nie zdjęcia wydruku.*

**Co to:** mały czołg w stylu T-34. Wieżyczka kręci się o 360°, a lufa podnosi się od 0° do ok. 20°. Napis MACIEK jest pod podwoziem, oczko na kółko na tylnej płycie. Składa się bez kleju.

**Po co:** brelok do kluczy albo plecaka, prezent, zabawka na biurko.

**Wymiary:** ok. 63 x 25 x 25 mm z lufą do przodu i oczkiem. Otwór na kółko 4,2 mm.

## Druk (Bambu Lab P2S)

Otwórz `czolg_maciek.3mf` w Bambu Studio. Ustawienia są już zapisane w pliku: otwórz, kliknij **Slice plate** i drukuj. Cztery części leżą już na jednym plate, każda osobno, z odstępem na brim.

| Ustawienie | Wartość |
|---|---|
| Filament | PLA (PETG jest mocniejszy do kluczy, ale wtedy zmień filament w Bambu Studio) |
| Dysza | 0,4 mm |
| Warstwa | 0,12 mm |
| Ściany | 3 |
| Wypełnienie | 15% |
| Podpory | wyłączone |
| Brim | tylko przy lufie i zatrzasku (małe, mogą się odkleić) |
| Zużycie | ok. 10 g, ok. 1 h 10 min |

### Bez komputera

`czolg_maciek.gcode.3mf` jest już pocięty dla P2S (dysza 0,4, PLA, płyta Textured PEI), więc Bambu Studio nie jest potrzebne. Skopiuj go z telefonu na pendrive (FAT32 lub exFAT), włóż do drukarki i wybierz plik na jej ekranie. Plik działa tylko na P2S.

## Składanie (bez kleju)

Najpierw oderwij cienką obwódkę (brim) z lufy i zatrzasku.

1. **Lufa:** odwróć wieżyczkę do góry nogami. Trzymaj lufę pionowo, płaską stroną do okrągłej dziury, i wsuń ją czopami w wycięcia.
2. **Blokada lufy:** połóż lufę do przodu. Od tej chwili nie wypadnie, bo czopy wychodzą tylko wtedy, gdy lufa jest pionowo.
3. **Wieżyczka:** postaw ją na kadłubie i wciśnij zatrzask od góry, aż kliknie. Jego głowa to właz.

![Lufa krok po kroku](skladanie_1_lufa.jpg)

![Wieżyczka i zatrzask krok po kroku](skladanie_2_wiezyczka.jpg)

Zatrzask jest na stałe, więc zanim go wciśniesz, sprawdź, czy lufa siedzi i się rusza.

Wieżyczka klika co 30 stopni (12 pozycji) i stoi tam, gdzie ją ustawisz. W kadłubie są ząbki, a sprężynujące nogi zatrzasku po nich przeskakują. Klik jest za twardy albo za słaby: zmień `ZABEK` na górze `czolg.py` (więcej = twardszy).

Lufa chodzi za luźno albo za ciężko: zmień `TARCIE` na górze `czolg.py`.

## Wieżyczka lata luźno? Podkładka

![Podkładka wsuwana między wieżyczkę a kadłub](podkladki.jpg)

Do złożonego czołgu, bez rozbierania. Wydrukuj `podkladki.3mf` (ok. 10 min, 0,3 g): cztery grubości, od 0,3 do 0,6 mm, oznaczone dziurkami od 1 do 4. Unieś lekko wieżyczkę i wsuń jedną z boku, wycięciem do środka, aż przeskoczy przez trzon zatrzasku. Zostaw najgrubszą, z którą wieżyczka jeszcze się obraca.

## Pliki
- `podkladki.3mf`, `podkladki.gcode.3mf`, `podkladki.py`: podkładki dociskające wieżyczkę

- `czolg_maciek.gcode.3mf`: pocięty plik prosto do drukarki, z pendrive'a
- `czolg_maciek.3mf`: wszystko do druku
- `czolg_kadlub.stl`, `czolg_wiezyczka.stl`, `czolg_lufa.stl`, `czolg_zatrzask.stl`: osobne części
- `czolg.py`: źródło; napis i luzy zmienisz na górze pliku

## Licencja

Tylko do użytku własnego, nie na sprzedaż. Nie sprzedawaj plików ani wydruków. Szczegóły: [LICENCJA.md](../LICENCJA.md).

Teksty na MakerWorld (po angielsku): [makerworld.md](../../english/tank-keychain/makerworld.md)
