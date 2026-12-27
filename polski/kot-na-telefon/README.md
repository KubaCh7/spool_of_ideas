# Kot chlebek na telefon

![Kot chlebek z telefonem](podglad.jpg)

![Widok z tyłu: ogon podpiera telefon, kabel wychodzi szczeliną](tyl.jpg)

![Bez telefonu](bez_telefonu.jpg)

*To rendery, nie zdjęcia wydruku. Model nie był jeszcze drukowany.*

**Co to:** stojak na telefon z kablem USB-C. Telefon stoi w grzbiecie kota jak tost w tosterze, ogon podpiera go z tyłu, a głowa śpi obok ekranu i niczego nie zasłania. Z przodu ma wgłębioną łąkę z kwiatów.

**Do czego pasuje:** zaprojektowany pod iPhone'a 17 (71,5 x 149,6 x 7,95 mm). Miejsce na telefon ma 79 x 13 mm, więc wejdzie też w etui: do ok. 78 mm szerokości i 12 mm grubości. **Zmierz swoje etui przed drukiem.**

**Wtyczka:** do 13 mm szerokości, 11 mm grubości i 27 mm długości (sztywna część, bez metalowej końcówki). Kabel do 5 mm grubości.

**Wymiary:** 164 x 95 x 135 mm.

## Dwie wersje, ten sam kształt

| Plik | Filament | Czas | Co to |
|---|---|---|---|
| `kot_na_telefon.3mf` | ok. 156 g | ok. 4 h 54 min | cięższy, stoi pewniej, gładsze warstwy (0,16 mm) |
| `kot_na_telefon_lekki.3mf` | ok. 89 g | ok. 3 h 20 min | dwie ścianki, pusty w środku, za to pełny spód, żeby ciężar był nisko (0,20 mm) |
| `lapki_dodatkowe.3mf` | ok. 11 g | ok. 28 min | tylko gdyby kot się przewracał, pasują do obu wersji |

## Jakby się przewracał: łapki z tyłu

![Dwie łapki wsuwane w kieszonki z tyłu](lapki_dodatkowe.jpg)

Kot ma z tyłu dwie małe kieszonki. Jeśli chwieje się przy stukaniu w ekran, dodrukuj `lapki_dodatkowe.3mf` i wciśnij je, palcami do góry, aż oprą się o kota. Bez kleju. Kota nie trzeba drukować drugi raz.

Z obliczeń, z telefonem w etui: siła, która przewraca kota do tyłu, gdy pchasz górę ekranu.

| | Bez łapek | Z łapkami |
|---|---|---|
| cięższy | ok. 0,8 N | ok. 1,7 N |
| lekki | ok. 0,6 N | ok. 1,4 N |

## Kabel się nie łamie

![Wtyczka wchodzi z góry](kabel_wtyczka.jpg)

![Przekrój: kabel idzie łagodnym łukiem](kabel_przekroj.jpg)

Pod wtyczką jest miejsce na łuk o promieniu ok. 2 cm. Kabel dochodzi nim do stołu i wychodzi płasko z tyłu.

## Druk (Bambu Lab P2S)

Otwórz plik w Bambu Studio, kliknij **Slice plate** i drukuj. Ustawienia są w środku: PLA, dysza 0,4, bez podpór, szew z tyłu.

## Jak używać

1. Wsuń kabel od tyłu w szczelinę i opuść wtyczkę od góry do gniazda. Tyłem nie wypadnie, bo szczelina jest od niej węższa.
2. Postaw telefon na wtyczce. Jeśli trafianie jest niewygodne, wyciągnij wtyczkę do góry, wepnij ją w telefon i wstaw razem.
3. Środek przedniej krawędzi jest otwarty: gest w górę działa, a głośnik nie jest zatkany.

## Pliki

- `kot_na_telefon.3mf`: do druku, wersja cięższa
- `kot_na_telefon_lekki.3mf`: do druku, wersja do 90 g
- `lapki_dodatkowe.3mf`: dwie łapki do dodrukowania, tylko w razie potrzeby
- [`../narzedzia/kot_telefon.py`](../narzedzia/kot_telefon.py): źródło; miejsce na telefon, wtyczkę i wzór z przodu zmienisz na górze pliku

## Licencja

Tylko do użytku własnego, nie na sprzedaż. Nie sprzedawaj plików ani wydruków. Szczegóły: [LICENCJA.md](../LICENCJA.md).
