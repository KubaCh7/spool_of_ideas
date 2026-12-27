"""Kategorie na stronie glownej repo: ../../../README.md, ../../README.md i ../../../english/README.md, z ../../../strona/dane.json.
Zdjecie ma tylko kategoria, a rzeczy sa na rozwijanych listach: 1100 obrazkow na jednej stronie zawiesiloby telefon."""
import json
import re
from pathlib import Path
from urllib.parse import quote

R = Path(__file__).resolve().parent.parent.parent.parent
D = json.loads((R / "strona/dane.json").read_text(encoding="utf-8"))
KOL = 4
STRONA = ""                                                                    # adres strony na Vercelu; pusty = bez linku
TX = {"pl": ("## Wszystko w kategoriach", "**{n} rzeczy do druku.** Kliknij kategorię, a potem rozwiń jej listę. Nazwa prowadzi do obrazków, opisu i pliku 3mf.", "Rozwiń listę", "Większości tych modeli nikt jeszcze nie drukował na próbę: obrazki to rendery.", "Wszystko ze zdjęciami i wyszukiwarką: **[strona z katalogiem]({u})**.", "Wróć do kategorii"),
      "en": ("## Everything by category", "**{n} things to print.** Click a category, then open its list. Every name leads to pictures, a description and the 3mf file.", "Open the list", "Most of these models have not been test printed yet: the pictures are renders.", "Everything with pictures and search: **[catalog site]({u})**.", "Back to categories")}


def sekcja(j, pre):
    t = TX[j]
    kot = lambda t: re.sub(r"[^\w\- ]", "", t.lower()).replace(" ", "-")
    sc = lambda q: quote(str(Path(q)) if not pre else str(Path(q).relative_to(pre)))
    W = {k["id"]: [r for r in D["rz"] if r["kat"] == k["id"]] for k in D["kat"]}
    o = ["<!-- kategorie -->", t[0], "", t[1].format(n=len(D["rz"])) + " " + t[3], ""]
    if STRONA:
        o += [t[4].format(u=STRONA), ""]
    o.append("<table>")
    for i in range(0, len(D["kat"]), KOL):
        o.append("<tr>")
        for k in D["kat"][i:i + KOL]:
            r = next(r for r in W[k["id"]] if r["id"] == k["okl"])
            o.append(f'<td align="center" valign="top" width="{100 // KOL}%"><a href="#{kot(k[j])}"><img src="{sc(r[j]["im"][0])}" width="200" alt="{k[j]}"><br><b>{k[j]}</b></a><br>{len(W[k["id"]])}</td>')
        o.append("</tr>")
    o += ["</table>", ""]
    for k in D["kat"]:
        o += [f'### {k[j]}', "", f'{k["gpl" if j == "pl" else "gen"]}.', "", f'<details><summary>{t[2]} ({len(W[k["id"]])})</summary>', ""]
        for r in W[k["id"]]:
            co = r[j]["co"].split(". ")[0].rstrip(".")
            o.append(f'- [{r[j]["n"]}]({sc(r[j]["d"])}/): {co}')
        o += ["", "</details>", "", f'[{t[5]}](#{kot(t[0][3:])})', ""]
    return "\n".join(o + ["<!-- /kategorie -->"])


for plik, cz in (("README.md", (("en", ""), ("pl", ""))), ("english/README.md", (("en", "english"),)), ("polski/README.md", (("pl", "polski"),))):
    f = R / plik
    s = re.sub(r"<!-- kategorie -->.*?<!-- /kategorie -->\n\n", "", f.read_text(encoding="utf-8"), flags=re.S)
    s = re.sub(r"<!-- setka -->.*?<!-- /setka -->\n\n?", "", s, flags=re.S)     # stara tabelka z setka modeli jest teraz w kategoriach
    for j, pre in cz:
        nag = {"en": "| Preview | Project |", "pl": "| Podgląd | Projekt |"}[j]
        nag = nag if nag in s else re.search(r"^\| [^|\n]+ \| [^|\n]+ \| [^|\n]+ \|$", s, re.M)[0]
        assert s.count(nag) == 1, (plik, j, nag, s.count(nag))
        s = s.replace(nag, sekcja(j, pre) + "\n\n" + {"en": "## Main projects", "pl": "## Główne projekty"}[j] + "\n\n" + nag) if ("## Main projects" if j == "en" else "## Główne projekty") not in s else re.sub(r"(## (?:Main projects|Główne projekty)\n\n" + re.escape(nag) + ")", lambda m: sekcja(j, pre) + "\n\n" + m[1], s, count=1)
    f.write_text(s, encoding="utf-8")
    print(plik, len(s.encode()) // 1000, "kB")
