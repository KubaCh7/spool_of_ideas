"""Sklada ../../POMYSLY_1000.md i ../../../english/IDEAS_1000.md z plikow 1-4.txt,
a z podpisow w sceny.py galerie ../../DO_DOMU.md i ../../../english/HOME.md.
Linia: nazwa PL|co robi PL|nazwa EN|co robi EN|uwagi (m = zmierz, k = dokup czesc, p = lepiej z PETG)."""
import json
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
     "Pomysły 101-1100, bo pierwsze sto jest już [zaprojektowane](POMYSLY.md). Połowa to rzeczy do domu, reszta to hobby, gry, zabawki i ozdoby. [60 rzeczy do domu ma obrazki](DO_DOMU.md), jak wyglądają w użyciu. **Te z obrazkiem i wagą są już zaprojektowane** ({n} z 1000): klikasz nazwę i masz plik 3mf. Reszta dochodzi działami.",
     "**Uwagi w tabeli**\n\n- **zmierz:** musi do czegoś pasować, więc najpierw wymiary\n- **dokup część:** śruba, magnes, dioda LED albo inny drobiazg\n- **PETG:** ciepło, słońce, woda albo większe obciążenie, zwykły PLA może tam zmięknąć albo pęknąć\n\n**Zanim wydrukujesz:** wydruk nie jest naczyniem ani zabezpieczeniem. Nie trzymaj w nim jedzenia na dłużej, nie wkładaj do zmywarki i nie polegaj na nim tam, gdzie pęknięcie może zrobić komuś krzywdę. Małe części nie są dla dzieci poniżej 3 lat.",
     "## Od czego zacząć", "## Spis treści", "Do domu", "Reszta", "| Nr | Pomysł | Co robi | Uwagi | Obrazek | Waga i czas |", "Lista powstaje z plików w [`narzedzia/tysiac`](narzedzia/tysiac/)."),
    ("# 1000 more print ideas",
     "Ideas 101-1100, because the first hundred are already [designed](IDEAS.md). Half of them are for the home, the rest are hobbies, games, toys and decorations. [60 home ideas have pictures](HOME.md) that show them in use. **The ones with a picture and a weight are already designed** ({n} of 1000): click the name for the 3mf file. The rest follow section by section.",
     "**Notes in the tables**\n\n- **measure:** it has to fit something, so sizes come first\n- **extra part:** a screw, a magnet, an LED or another small thing\n- **PETG:** heat, sun, water or a bigger load, where plain PLA can soften or crack\n\n**Before you print:** a print is not tableware or safety gear. Don't store food in it, don't put it in the dishwasher and don't rely on it where a break could hurt someone. Small parts are not for children under 3.",
     "## Where to start", "## Contents", "For the home", "Everything else", "| No. | Idea | What it does | Notes | Picture | Weight and time |", "The list is built from the files in [`narzedzia/tysiac`](../polski/narzedzia/tysiac/)."))


def kotwica(t):
    return re.sub(r"[^\w\- ]", "", t.lower()).replace(" ", "-")


SCENY = {m[0]: m[1:] for m in re.findall(r'^@scena\("(.*?)", "(.*?)", "(.*?)"\)$', (TU / "sceny.py").read_text(encoding="utf-8"), re.M)}
GOT = {int(k): v for k, v in json.loads((TU / "gotowe.json").read_text()).items()} if (TU / "gotowe.json").exists() else {}   # nr: [gramy, czas], pisze to generator opisow
FOLD = [{int(f.name.split("-")[0]): f.name for f in k.iterdir() if f.is_dir()} for k in (TU.parent.parent / "pomysly", TU.parent.parent.parent / "english" / "ideas")]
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
    o = [t[0], "", t[1].replace("{n}", str(len(GOT))), "", t[2], "", t[3], ""]
    o += [f"- **{numer[k][0]}. {numer[k][1 + 2 * j]}:** {v[j]}" for k, v in TOP.items()]
    o += ["", t[4], ""]
    for a, b, nag in ((0, 20, t[5]), (20, 40, t[6])):
        o += [f"**{nag}**", ""] + [f"- [{h[j]}](#{kotwica(h[j])}) ({L[0][0]}-{L[-1][0]})" for h, L in dzialy[a:b]] + [""]
    kat = ("pomysly", "ideas")[j]

    def obr(q):
        if q[0] in GOT:
            return f"**[{q[1 + 2 * j]}]({kat}/{FOLD[j][q[0]]}/)**"
        return f"**[{q[1 + 2 * j]}]({kat}-1000/{q[0]}.jpg)**" if q[1] in SCENY else f"**{q[1 + 2 * j]}**"
    mini = lambda q: f'<img src="{kat}/{FOLD[j][q[0]]}/{("podglad", "preview")[j]}.jpg" width="150">' if q[0] in GOT else ""
    ile = lambda q: f"{GOT[q[0]][0]} g, {GOT[q[0]][1]}" if q[0] in GOT else ""
    for h, L in dzialy:
        o += [f"## {h[j]}", "", t[7], "|---|---|---|---|---|---|"]
        o += [f"| {q[0]} | {obr(q)} | {q[2 + 2 * j]} | {', '.join(UW[j][u] for u in q[5])} | {mini(q)} | {ile(q)} |" for q in L] + [""]
    plik.write_text("\n".join(o + [t[8], ""]), encoding="utf-8")

GAL = (("# 60 pomysłów do domu na obrazkach", "Czarne to wydruk, reszta pokazuje, gdzie go użyć. Po trzy rzeczy z każdego domowego działu z [listy 1000 pomysłów](POMYSLY_1000.md).",
        "**To szkice użycia, nie zdjęcia.** Model do druku może się trochę różnić. Kliknij nazwę, żeby zobaczyć model i pobrać plik 3mf.", "Gdzie", "pomysly-1000"),
       ("# 60 ideas for the home in pictures", "Black is the print, the rest shows where to use it. Three things from every home section of the [1000 ideas](IDEAS_1000.md).",
        "**These are sketches of the use, not photos.** The model for printing can look a bit different. Click a name to see the model and get the 3mf file.", "Where", "ideas-1000"))
for j, plik in enumerate((TU.parent.parent / "DO_DOMU.md", TU.parent.parent.parent / "english" / "HOME.md")):
    t = GAL[j]
    o = [t[0], "", t[1], "", t[2], ""]
    kat = ("pomysly", "ideas")[j]
    link = lambda q: f'<a href="{kat}/{FOLD[j][q[0]]}/">{q[0]}. {q[1 + 2 * j]}</a>' if q[0] in GOT else f"{q[0]}. {q[1 + 2 * j]}"
    for h, L in dzialy[:20]:
        w = [q for q in L if q[1] in SCENY]
        assert len(w) == 3, h
        o += [f"## {h[j]}", "", "<table>", "<tr>"]
        for q in w:
            f = f"{t[4]}/{q[0]}.jpg"
            assert (plik.parent / f).exists(), f
            o += [f'<td width="33%" valign="top"><a href="{f}"><img src="{f}" width="300" alt="{q[1 + 2 * j]}"></a><br><b>{link(q)}</b><br>{q[2 + 2 * j][0].upper() + q[2 + 2 * j][1:]}.<br><i>{t[3]}:</i> {SCENY[q[1]][j]}</td>']
        o += ["</tr>", "</table>", ""]
    plik.write_text("\n".join(o), encoding="utf-8")
