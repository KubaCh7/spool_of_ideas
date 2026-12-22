# Czołg MACIEK: brelok

![Czołg z boku, z przodu, z tyłu i od spodu](podglad.jpg)

*To rendery, nie zdjęcia wydruku.*

**Co to:** mały czołg w stylu T-34. Wieżyczka kręci się o 360°, a lufa podnosi się od 0° do ok. 20°. Napis MACIEK jest pod podwoziem, oczko na kółko na tylnej płycie. Składa się bez kleju.

**Po co:** brelok do kluczy albo plecaka, prezent, zabawka na biurko.

**Wymiary:** ok. 63 x 25 x 25 mm z lufą do przodu i oczkiem. Otwór na kółko 4,2 mm.

## Druk (Bambu Lab P2S)

Otwórz `czolg_maciek.3mf` w Bambu Studio. Ustawienia są już zapisane w pliku: otwórz, kliknij **Slice plate** i drukuj. Pięć części leży już na jednym plate, każda osobno, z odstępem na brim.

| Ustawienie | Wartość |
|---|---|
| Filament | PLA (PETG jest mocniejszy do kluczy, ale wtedy zmień filament w Bambu Studio) |
| Dysza | 0,4 mm |
| Warstwa | 0,12 mm |
| Ściany | 3 |
| Wypełnienie | 15% |
| Podpory | wyłączone |
| Brim | tylko przy lufie i klipsie (małe, mogą się odkleić) |
| Zużycie | ok. 10 g, ok. 1 h 10 min |

## Składanie (bez kleju)

![Składanie: lufa od spodu, lufa do przodu, kołek i klips](skladanie.jpg)

1. **Lufa:** odwróć wieżyczkę do góry nogami. Trzymaj lufę pionowo, płaską stroną do okrągłej dziury, i wsuń ją czopami w wycięcia.
2. **Blokada lufy:** połóż lufę do przodu. Od tej chwili nie wypadnie, bo czopy wychodzą tylko wtedy, gdy lufa jest pionowo.
3. **Wieżyczka:** postaw ją na kadłubie i wsuń kołek od góry, do końca. Jego głowa to właz.
4. **Klips:** wciśnij go w dwa otwory z prawego boku kadłuba, aż kliknie. Trzyma kołek, a wieżyczka dalej się kręci.

Rozkładanie: podważ klips i wyciągnij go z boku.

Lufa chodzi za luźno albo za ciężko: zmień `TARCIE` na górze `czolg.py`.

## Pliki

- `czolg_maciek.3mf`: wszystko do druku
- `czolg_kadlub.stl`, `czolg_wiezyczka.stl`, `czolg_lufa.stl`, `czolg_kolek.stl`, `czolg_klips.stl`: osobne części
- `czolg.py`: źródło; napis i luzy zmienisz na górze pliku
