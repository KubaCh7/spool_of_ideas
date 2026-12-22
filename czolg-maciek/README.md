# Czołg MACIEK: brelok

![Czołg z boku, z przodu, z tyłu i od spodu](podglad.jpg)

*To rendery, nie zdjęcia wydruku.*

**Co to:** mały czołg w stylu T-34. Wieżyczka kręci się o 360°, a lufa podnosi się od 0° do ok. 20°. Napis MACIEK jest pod podwoziem, oczko na kółko na tylnej płycie.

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
| Brim | tylko przy lufie i kołku (małe, mogą się odkleić) |
| Zużycie | ok. 10 g, ok. 1 h 10 min |

## Składanie

Potrzebujesz kropelki (klej CA) i filamentu 1,75 mm: jeden kawałek ok. 12 mm i dwa po ok. 17 mm.

1. **Lufa:** włóż ją w szczelinę wieżyczki, płaską stroną w dół. Wsuń krótki kawałek filamentu w dziurkę z boku wieżyczki, przez lufę, aż do oporu.
2. **Kołek:** wklej go cienkim, ściętym końcem w gniazdo pod wieżyczką, do samego oporu. Poczekaj, aż klej wyschnie.
3. **Próba:** włóż wieżyczkę z kołkiem w kadłub i wsuń dwa dłuższe kawałki filamentu w dziurki z boku kadłuba. Blokują kołek i wieżyczka już nie wypadnie. Sprawdź, czy się kręci.
4. **Koniec:** daj odrobinę kleju tylko na same końcówki filamentów i utnij je równo ze ścianką. Nie lej kleju do środka, bo zablokujesz obrót.

Lufa opada: wygnij jej filament delikatnie w łuk, będzie trzymał mocniej.

## Pliki

- `czolg_maciek.3mf`: wszystko do druku
- `czolg_kadlub.stl`, `czolg_wiezyczka.stl`, `czolg_lufa.stl`, `czolg_kolek.stl`: osobne części
- `czolg.py`: źródło; napis i luzy zmienisz na górze pliku
