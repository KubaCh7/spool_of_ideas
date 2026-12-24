# MACIEK Tank Keychain / Brelok czołg MACIEK

![MACIEK Tank Keychain / Brelok czołg MACIEK](podglad.jpg)

*These are renders, not photos of a print. / To rendery, nie zdjęcia wydruku.*

[English](#english) | [Polski](#polski) | [MakerWorld](makerworld.md)

## English

**What it is:** a small T-34 style tank. The turret turns 360° and the barrel lifts from 0° to approx. 20°. MACIEK is written under the hull, the key ring eyelet is on the rear plate. Assembles without glue.

**What it's for:** a keychain for keys or a backpack, a gift, a desk toy.

**Size:** approx. 63 x 25 x 25 mm with the barrel forward and the eyelet. Key ring hole 4.2 mm.

### Printing (Bambu Lab P2S)

Open `tank_maciek_czolg_maciek.3mf` in Bambu Studio, click **Slice plate** and print. The settings are already in the file. All four parts are on one plate, separate from each other, with room for the brim.

| Setting | Value |
|---|---|
| Filament | PLA (PETG is tougher for keys, but then change the filament in Bambu Studio) |
| Nozzle | 0.4 mm |
| Layer | 0.12 mm |
| Walls | 3 |
| Infill | 15% |
| Supports | off |
| Brim | on the barrel and latch only (small, they could come off the plate) |
| Usage | approx. 10 g, approx. 1 h 10 min |

#### Without a computer

`tank_maciek_czolg_maciek.gcode.3mf` is already sliced for the P2S (0.4 nozzle, PLA, Textured PEI plate), so you don't need Bambu Studio. Copy it from your phone to a USB drive (FAT32 or exFAT), plug it into the printer and pick the file on its screen. It only works on the P2S.

### Assembly (no glue)

First tear the thin brim off the barrel and the latch.

1. **Barrel:** turn the turret upside down. Hold the barrel vertically, flat side towards the round hole, and slide its pivots into the slots.
2. **Locking the barrel:** lay the barrel forward. From now on it can't fall out, because the pivots only come out when the barrel is vertical.
3. **Turret:** place it on the hull and press the latch in from the top until it clicks. The latch head is the hatch.

![Barrel step by step](skladanie_1_lufa.jpg)

![Turret and latch step by step](skladanie_2_wiezyczka.jpg)

The latch is permanent, so before you press it in, check that the barrel is seated and moves.

The turret clicks every 30 degrees (12 positions) and stays where you leave it. The hull has small teeth and the springy legs of the latch jump over them. If the click is too stiff or too weak, change `ZABEK` at the top of `czolg.py` (more = stiffer).

If the barrel is too loose or too stiff, change `TARCIE` at the top of `czolg.py`.

### Turret too loose? Use a shim

![Shim pushed between the turret and the hull](podkladki.jpg)

For an assembled tank, no need to take it apart. Print `shims_podkladki.3mf` (approx. 10 min, 0.3 g): four thicknesses, from 0.3 to 0.6 mm, marked with 1 to 4 holes. Lift the turret slightly and push one in from the side, cut-out first, until it snaps over the latch shaft. Keep the thickest one that still lets the turret turn.

### Files

- `tank_maciek_czolg_maciek.3mf`: everything for printing
- `tank_maciek_czolg_maciek.gcode.3mf`: sliced, straight to the printer from a USB drive
- `shims_podkladki.3mf`, `shims_podkladki.gcode.3mf`, `podkladki.py`: shims that tighten the turret
- `tank_hull_czolg_kadlub.stl`, `tank_turret_czolg_wiezyczka.stl`, `tank_barrel_czolg_lufa.stl`, `tank_latch_czolg_zatrzask.stl`: separate parts
- `czolg.py`: source; text and clearances can be changed at the top of the file

**License:** for personal use only, not for sale. Do not sell the files or the prints. See [LICENSE.md](../../LICENSE.md).

## Polski

**Co to:** mały czołg w stylu T-34. Wieżyczka kręci się o 360°, a lufa podnosi się od 0° do ok. 20°. Napis MACIEK jest pod podwoziem, oczko na kółko na tylnej płycie. Składa się bez kleju.

**Po co:** brelok do kluczy albo plecaka, prezent, zabawka na biurko.

**Wymiary:** ok. 63 x 25 x 25 mm z lufą do przodu i oczkiem. Otwór na kółko 4,2 mm.

### Druk (Bambu Lab P2S)

Otwórz `tank_maciek_czolg_maciek.3mf` w Bambu Studio. Ustawienia są już zapisane w pliku: otwórz, kliknij **Slice plate** i drukuj. Cztery części leżą już na jednym plate, każda osobno, z odstępem na brim.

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

#### Bez komputera

`tank_maciek_czolg_maciek.gcode.3mf` jest już pocięty dla P2S (dysza 0,4, PLA, płyta Textured PEI), więc Bambu Studio nie jest potrzebne. Skopiuj go z telefonu na pendrive (FAT32 lub exFAT), włóż do drukarki i wybierz plik na jej ekranie. Plik działa tylko na P2S.

### Składanie (bez kleju)

Najpierw oderwij cienką obwódkę (brim) z lufy i zatrzasku.

1. **Lufa:** odwróć wieżyczkę do góry nogami. Trzymaj lufę pionowo, płaską stroną do okrągłej dziury, i wsuń ją czopami w wycięcia.
2. **Blokada lufy:** połóż lufę do przodu. Od tej chwili nie wypadnie, bo czopy wychodzą tylko wtedy, gdy lufa jest pionowo.
3. **Wieżyczka:** postaw ją na kadłubie i wciśnij zatrzask od góry, aż kliknie. Jego głowa to właz.

![Lufa krok po kroku](skladanie_1_lufa.jpg)

![Wieżyczka i zatrzask krok po kroku](skladanie_2_wiezyczka.jpg)

Zatrzask jest na stałe, więc zanim go wciśniesz, sprawdź, czy lufa siedzi i się rusza.

Wieżyczka klika co 30 stopni (12 pozycji) i stoi tam, gdzie ją ustawisz. W kadłubie są ząbki, a sprężynujące nogi zatrzasku po nich przeskakują. Klik jest za twardy albo za słaby: zmień `ZABEK` na górze `czolg.py` (więcej = twardszy).

Lufa chodzi za luźno albo za ciężko: zmień `TARCIE` na górze `czolg.py`.

### Wieżyczka lata luźno? Podkładka

![Podkładka wsuwana między wieżyczkę a kadłub](podkladki.jpg)

Do złożonego czołgu, bez rozbierania. Wydrukuj `shims_podkladki.3mf` (ok. 10 min, 0,3 g): cztery grubości, od 0,3 do 0,6 mm, oznaczone dziurkami od 1 do 4. Unieś lekko wieżyczkę i wsuń jedną z boku, wycięciem do środka, aż przeskoczy przez trzon zatrzasku. Zostaw najgrubszą, z którą wieżyczka jeszcze się obraca.

### Pliki
- `shims_podkladki.3mf`, `shims_podkladki.gcode.3mf`, `podkladki.py`: podkładki dociskające wieżyczkę

- `tank_maciek_czolg_maciek.gcode.3mf`: pocięty plik prosto do drukarki, z pendrive'a
- `tank_maciek_czolg_maciek.3mf`: wszystko do druku
- `tank_hull_czolg_kadlub.stl`, `tank_turret_czolg_wiezyczka.stl`, `tank_barrel_czolg_lufa.stl`, `tank_latch_czolg_zatrzask.stl`: osobne części
- `czolg.py`: źródło; napis i luzy zmienisz na górze pliku

**Licencja:** tylko do użytku własnego, nie na sprzedaż. Nie sprzedawaj plików ani wydruków. Szczegóły: [LICENSE.md](../../LICENSE.md).
