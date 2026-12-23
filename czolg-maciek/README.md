# Czołg MACIEK: brelok

![Czołg z boku, z przodu, z tyłu i od spodu](podglad.jpg)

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

## Naprawa pierwszej wersji

Masz wydrukowany starszy czołg, z okrągłymi dziurkami z boku, i wypada z niego lufa albo wieżyczka? Nie drukuj go od nowa. Wydrukuj `naprawa.3mf` (2 g, ok. 25 min) i wciśnij części w stary wydruk, bez kleju i bez filamentu.

![Naprawa: oś lufy, kołek, spinka](naprawa.jpg)

1. Włóż lufę w wieżyczkę, płaską stroną w dół, i wciśnij oś w dziurkę z boku wieżyczki.
2. Wciśnij kołek żeberkami w dziurę pod wieżyczką, do oporu. Ścięty bok kołka pasuje do ściętego boku dziury.
3. Włóż wieżyczkę w kadłub i wciśnij spinkę w dwie dziurki z boku.

Spinka przechodzi po obu stronach szyjki bolca, tuż nad jego grubą stopą, więc bolec się kręci, ale nie wyjdzie:

![Przekrój: spinka blokuje bolec w kadłubie](naprawa_przekroj.jpg)

Na plate są zapasowe rozmiary. Kołek: 1 nacięcie na stopie to najluźniejszy, 3 to najciaśniejszy, zacznij od 2. Spinka i oś: ciaśniejsza jest ta bardziej wygięta.

## Pliki

- `czolg_maciek.gcode.3mf`: pocięty plik prosto do drukarki, z pendrive'a
- `czolg_maciek.3mf`: wszystko do druku
- `czolg_kadlub.stl`, `czolg_wiezyczka.stl`, `czolg_lufa.stl`, `czolg_zatrzask.stl`: osobne części
- `naprawa.3mf`, `naprawa.py`: części do naprawy pierwszej wersji
- `czolg.py`: źródło; napis i luzy zmienisz na górze pliku
