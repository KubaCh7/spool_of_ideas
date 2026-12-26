"""Sklada ../../POMYSLY_1000.md i ../../../english/IDEAS_1000.md z plikow 1-4.txt,
a z podpisow w sceny.py galerie ../../DO_DOMU.md i ../../../english/HOME.md.
Linia: nazwa PL|co robi PL|nazwa EN|co robi EN|uwagi (m = zmierz, k = dokup czesc, p = lepiej z PETG)."""
import re
from pathlib import Path

TU = Path(__file__).resolve().parent
OD = 101                                                                  # 1-100 to gotowe modele
UW = ({"m": "zmierz", "k": "dokup część", "p": "PETG"}, {"m": "measure", "k": "extra part", "p": "PETG"})
TOP = {"Przegródki do szuflady na wcisk": ("w każdej szufladzie w domu się przyda", "useful in every drawer you have"),
       "Klips na pary skarpet": ("koniec z szukaniem drugiej skarpety", "no more hunting for the other sock"),
       "Szablon do wieszania obrazków": ("mały, tani i ratuje ściany", "small, cheap and saves your walls"),
       "Wciągacz do sznurka w bluzie": ("parę gramów i naprawia bluzę w minutę", "a few grams and fixes a hoodie in a minute"),
       "Metki na kable": ("wiesz, co wyciągasz z listwy", "you know what you are unplugging"),
       "Kołki do półek": ("klasyk: zawsze jednego brakuje", "a classic: one is always missing"),
       "Doniczka z podwójnym dnem": ("roślina przeżyje wyjazd", "the plant survives your holiday"),
       "Kot sushi": ("do kompletu z chlebkiem", "goes with the loaf cat"),
       "Ruchomy axolotl": ("dobry kandydat na MakerWorld", "a good candidate for MakerWorld"),
       "Kryptex": ("prezent, który trzeba rozszyfrować", "a gift you have to decode"),
       "Kaczka na sznurku": ("kłania się i każdy się uśmiecha", "it bows and everyone smiles")}
TXT = (
    ("# 1000 kolejnych pomysłów na wydruki",
     "Pomysły 101-1100, bo pierwsze sto jest już [zaprojektowane](POMYSLY.md). Połowa to rzeczy do domu, reszta to hobby, gry, zabawki i ozdoby. [60 rzeczy do domu ma obrazki](DO_DOMU.md), jak wyglądają w użyciu. To jeszcze nie są modele: wybierz numery i projektujemy.",
     "**Uwagi w tabeli**\n\n- **zmierz:** musi do czegoś pasować, więc najpierw wymiary\n- **dokup część:** śruba, magnes, dioda LED albo inny drobiazg\n- **PETG:** ciepło, słońce, woda albo większe obciążenie, zwykły PLA może tam zmięknąć albo pęknąć\n\n**Zanim wydrukujesz:** wydruk nie jest naczyniem ani zabezpieczeniem. Nie trzymaj w nim jedzenia na dłużej, nie wkładaj do zmywarki i nie polegaj na nim tam, gdzie pęknięcie może zrobić komuś krzywdę. Małe części nie są dla dzieci poniżej 3 lat.",
     "## Od czego zacząć", "## Spis treści", "Do domu", "Reszta", "| Nr | Pomysł | Co robi | Uwagi |", "Lista powstaje z plików w [`narzedzia/tysiac`](narzedzia/tysiac/)."),
    ("# 1000 more print ideas",
     "Ideas 101-1100, because the first hundred are already [designed](IDEAS.md). Half of them are for the home, the rest are hobbies, games, toys and decorations. [60 home ideas have pictures](HOME.md) that show them in use. These are not models yet: pick a few numbers and they can be designed.",
     "**Notes in the tables**\n\n- **measure:** it has to fit something, so sizes come first\n- **extra part:** a screw, a magnet, an LED or another small thing\n- **PETG:** heat, sun, water or a bigger load, where plain PLA can soften or crack\n\n**Before you print:** a print is not tableware or safety gear. Don't store food in it, don't put it in the dishwasher and don't rely on it where a break could hurt someone. Small parts are not for children under 3.",
     "## Where to start", "## Contents", "For the home", "Everything else", "| No. | Idea | What it does | Notes |", "The list is built from the files in [`narzedzia/tysiac`](../polski/narzedzia/tysiac/)."))


def kotwica(t):
    return re.sub(r"[^\w\- ]", "", t.lower()).replace(" ", "-")


SCENY = {m[0]: m[1:] for m in re.findall(r'^@scena\("(.*?)", "(.*?)", "(.*?)"\)$', (TU / "sceny.py").read_text(encoding="utf-8"), re.M)}
dzialy, n = [], OD
for p in "1234":
    for w in (TU / f"{p}.txt").read_text(encoding="utf-8").splitlines():
        if w.startswith("# "):
            dzialy.append((w[2:].split("|"), []))
        elif w:
            dzialy[-1][1].append((n, *w.split("|")))
            n += 1
assert n - OD == 1000 and all(len(d[1]) == 25 for d in dzialy)
for j, plik in enumerate((TU.parent.parent / "POMYSLY_1000.md", TU.parent.parent.parent / "english" / "IDEAS_1000.md")):
    t = TXT[j]
    numer = {q[1]: q for _, L in dzialy for q in L}
    o = [t[0], "", t[1], "", t[2], "", t[3], ""]
    o += [f"- **{numer[k][0]}. {numer[k][1 + 2 * j]}:** {v[j]}" for k, v in TOP.items()]
    o += ["", t[4], ""]
    for a, b, nag in ((0, 20, t[5]), (20, 40, t[6])):
        o += [f"**{nag}**", ""] + [f"- [{h[j]}](#{kotwica(h[j])}) ({L[0][0]}-{L[-1][0]})" for h, L in dzialy[a:b]] + [""]
    obr = lambda q: f"**[{q[1 + 2 * j]}]({('pomysly-1000', 'ideas-1000')[j]}/{q[0]}.jpg)**" if q[1] in SCENY else f"**{q[1 + 2 * j]}**"
    for h, L in dzialy:
        o += [f"## {h[j]}", "", t[7], "|---|---|---|---|"]
        o += [f"| {q[0]} | {obr(q)} | {q[2 + 2 * j]} | {', '.join(UW[j][u] for u in q[5])} |" for q in L] + [""]
    plik.write_text("\n".join(o + [t[8], ""]), encoding="utf-8")

GAL = (("# 60 pomysłów do domu na obrazkach", "Czarne to wydruk, reszta pokazuje, gdzie go użyć. Po trzy rzeczy z każdego domowego działu z [listy 1000 pomysłów](POMYSLY_1000.md).",
        "**To szkice, nie zdjęcia i nie gotowe modele.** Prawdziwy element może się trochę różnić, bo wymiary dobiera się pod Twój dom. Napisz numer, a powstanie plik do druku.", "Gdzie", "pomysly-1000"),
       ("# 60 ideas for the home in pictures", "Black is the print, the rest shows where to use it. Three things from every home section of the [1000 ideas](IDEAS_1000.md).",
        "**These are sketches, not photos and not finished models.** The real part may look a bit different, because sizes depend on your home. Pick a number and it can be turned into a print file.", "Where", "ideas-1000"))
for j, plik in enumerate((TU.parent.parent / "DO_DOMU.md", TU.parent.parent.parent / "english" / "HOME.md")):
    t = GAL[j]
    o = [t[0], "", t[1], "", t[2], ""]
    for h, L in dzialy[:20]:
        w = [q for q in L if q[1] in SCENY]
        assert len(w) == 3, h
        o += [f"## {h[j]}", "", "<table>", "<tr>"]
        for q in w:
            f = f"{t[4]}/{q[0]}.jpg"
            assert (plik.parent / f).exists(), f
            o += [f'<td width="33%" valign="top"><a href="{f}"><img src="{f}" width="300" alt="{q[1 + 2 * j]}"></a><br><b>{q[0]}. {q[1 + 2 * j]}</b><br>{q[2 + 2 * j][0].upper() + q[2 + 2 * j][1:]}.<br><i>{t[3]}:</i> {SCENY[q[1]][j]}</td>']
        o += ["</tr>", "</table>", ""]
    plik.write_text("\n".join(o), encoding="utf-8")
