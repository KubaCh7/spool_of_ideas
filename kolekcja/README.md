# Kolekcja: 28 rzeczy do wydruku

Fidgety, gry, rzeczy na biurko i ozdoby, wszystko z czarnego PLA, bez kleju i bez podpór. Razem 904 g filamentu i 41 godzin druku.

![Wszystkie 28 projektów](podglad.jpg)

Każdy plik `.3mf` ma w środku ustawienia dla P2S (dysza 0,4 mm, Textured PEI): otwórz w Bambu Studio, **Slice plate**, drukuj. Czas i waga są z Bambu Studio.

### Fidgety

| Nr | Projekt | Co to | Filament | Czas |
|---|---|---|---|---|
| 1 | [Spinner](spinner.3mf) | kręci się od razu po wydruku, środek trzymasz w palcach | 12 g | 33 min |
| 2 | [Przekładnia planetarna](przekladnia.3mf) | zębatki kręcą się w środku, bez składania | 23 g | 1 h 57 min |
| 3 | [Śruba z nakrętką](sruba.3mf) | wielki gwint do kręcenia | 20 g | 1 h 09 min |
| 4 | [Spirala](spirala.3mf) | nakrętka sama zjeżdża po skręconej kolumnie | 43 g | 1 h 50 min |
| 5 | [Wąż](waz.3mf) | 22 cm, wygina się w stawach | 20 g | 1 h 12 min |
| 6 | [Rekin](rekin.3mf) | ruchomy, macha ogonem | 21 g | 58 min |
| 7 | [Krokodyl](krokodyl.3mf) | ruchomy | 20 g | 1 h 06 min |
| 8 | [Ośmiornica](osmiornica.3mf) | 8 ruchomych macek | 35 g | 2 h 14 min |
| 9 | [Kulka w kuli](kulka.3mf) | kulka uwięziona w środku | 17 g | 54 min |
| 10 | [Bączki](baczki.3mf) | 2 sztuki | 15 g | 59 min |
| 11 | [Jojo](jojo.3mf) | 2 połówki na wcisk, sznurek własny | 21 g | 58 min |

### Gry

| Nr | Projekt | Co to | Filament | Czas |
|---|---|---|---|---|
| 12 | [Kości](kosci.3mf) | k6, k8, k12, k20 | 14 g | 1 h 26 min |
| 13 | [Tangram](tangram.3mf) | 7 klocków z tacką | 43 g | 1 h 13 min |
| 14 | [Wieże Hanoi](hanoi.3mf) | 6 krążków | 36 g | 1 h 27 min |
| 15 | [Kółko i krzyżyk](kolko_krzyzyk.3mf) | plansza i pionki | 37 g | 1 h 15 min |
| 16 | [Kostka Soma](soma.3mf) | 7 klocków, z których składa się sześcian | 52 g | 1 h 36 min |
| 17 | [Pentomino](pentomino.3mf) | 12 klocków z tacką | 40 g | 1 h 16 min |

### Przydatne

| Nr | Projekt | Co to | Filament | Czas |
|---|---|---|---|---|
| 18 | [Klips do worków](klips.3mf) | pręt wciskany w rynienkę | 10 g | 28 min |
| 19 | [Pudełko z gwintem](pudelko.3mf) | zakręcana pokrywka | 44 g | 1 h 43 min |
| 20 | [Kubek na długopisy](kubek.3mf) | łamany ośmiokąt | 74 g | 2 h 00 min |
| 21 | [Organizer kabli](kable.3mf) | 5 kabli na biurko, ciężki, żeby nie jeździł | 48 g | 1 h 19 min |

### Ozdoby

| Nr | Projekt | Co to | Filament | Czas |
|---|---|---|---|---|
| 22 | [Kaczka](kaczka.3mf) | na biurko | 20 g | 1 h 00 min |
| 23 | [Kot chlebek](kot.3mf) | śpiący, prosty i gładki | 24 g | 1 h 05 min |
| 24 | [Maine coon](maine_coon.3mf) | siedzący, z futrem, wąsami i pędzelkami na uszach | 32 g | 2 h 42 min |
| 25 | [Gyroid](gyroid.3mf) | matematyczna kostka | 50 g | 2 h 48 min |
| 26 | [Kostka Mengera](menger.3mf) | fraktal | 44 g | 1 h 48 min |
| 27 | [Wazon](wazon.3mf) | tylko na suche kwiaty, wody nie trzyma | 65 g | 2 h 26 min |
| 28 | [Rakieta](rakieta.3mf) | retro, 11 cm | 25 g | 1 h 45 min |

### Po wydruku

- Ruchome rzeczy (spinner, przekładnia, zwierzaki, kulka) wychodzą złożone. Za pierwszym razem rusz nimi delikatnie, aż puszczą.
- Składane na wcisk, bez kleju: jojo.
- Przy kościach Studio ostrzega o „floating regions" na k20. Chodzi o brzegi cyfr mniejsze niż 0,3 mm², można drukować. Tak samo przy maine coonie: to końcówki futra poniżej 0,2 mm².
- Modele są sprawdzone w slicerze, ale nie były jeszcze drukowane. Na początek najlepszy jest spinner: krótki druk i od razu widać, czy luzy pasują.

Modele robią skrypty: `python buduj.py [nazwa]`, potem `python ../narzedzia/ustaw_druk.py <profile BBL>` wpisuje ustawienia.
