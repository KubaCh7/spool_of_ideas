"""Spis wszystkich modeli z podzialem na kategorie. Czyta opisy z ../../ i ../../../english, zapisuje ../../../strona/dane.json.
Po dodaniu modelu: python katalog.py, potem python glowna.py i push. Strona https://spool-of-ideas.vercel.app buduje sie sama z folderu ../../../strona."""
import hashlib
import json
import re
import sys
from pathlib import Path

TU = Path(__file__).resolve().parent
R = TU.parent.parent.parent
sys.path.insert(0, str(TU.parent))

# kategoria: (id, nazwa PL, nazwa EN, gdzie PL, gdzie EN, dzialy z listy 1000, dzialy z listy 100, rzeczy z glownej (folder PL), numery dopisane recznie, okladka)
KAT = [
    ("tablica", "Na tablicę (pegboard SKÅDIS)", "Pegboard (SKÅDIS)", "Na tablicy IKEA SKÅDIS nad biurkiem albo w warsztacie", "On an IKEA SKÅDIS pegboard over a desk or in a workshop", [27], ["Na tablicę SKÅDIS"], ["pudelka-skadis"], [], 27),
    ("kuchnia", "Kuchnia", "Kitchen", "W kuchni: w szafkach, na blacie i przy zlewie", "In the kitchen: in cupboards, on the worktop and by the sink", [1, 2, 3], [], ["klips"], [85], 104),
    ("lazienka", "Łazienka i pranie", "Bathroom and laundry", "W łazience i przy pralce", "In the bathroom and by the washing machine", [4, 5], [], [], [84, 86], 177),
    ("sprzatanie", "Sprzątanie", "Cleaning", "W schowku, pod zlewem albo przy odkurzaczu", "In the utility cupboard, under the sink or by the vacuum", [6], [], [], [], 226),
    ("szafa", "Szafa i przedpokój", "Wardrobe and hallway", "W szafie, przy wieszakach i przy drzwiach wejściowych", "In the wardrobe, by the coat hooks and at the front door", [7, 8], [], ["organizer-szafka"], [87], 278),
    ("pokoj", "Salon, sypialnia i okna", "Living room, bedroom and windows", "W salonie, przy łóżku i na parapecie", "In the living room, by the bed and on the windowsill", [9, 10, 12], [], ["organizer-parapet"], [83, 89], 310),
    ("meble", "Meble i naprawy", "Furniture and repairs", "Przy meblach i tam, gdzie coś się urwało", "On furniture and wherever something broke", [13, 14], [], [], [], 404),
    ("kable", "Kable i prąd", "Cables and power", "Przy biurku, listwie i gniazdkach", "By the desk, power strip and sockets", [11], [], ["kable"], [88], 354),
    ("warsztat", "Warsztat i garaż", "Workshop and garage", "W warsztacie, garażu i piwnicy", "In the workshop, garage and basement", [15, 16, 18], [], ["pudelko"], [], 452),
    ("rosliny", "Rośliny i ogród", "Plants and garden", "Na parapecie, balkonie i w ogrodzie", "On the windowsill, balcony and in the garden", [17], [], [], [81, 82], 503),
    ("biurko", "Biurko, biuro i szkoła", "Desk, office and school", "Na biurku i w plecaku szkolnym", "On the desk and in a school bag", [19, 24], ["Na biurko"], ["kubek"], [], 19),
    ("telefon", "Telefon, zegarek i słuchawki", "Phone, watch and earbuds", "Na biurku albo szafce nocnej, przy ładowarce", "On a desk or bedside table, next to the charger", [28], ["Do telefonu, zegarka i słuchawek"], ["kot-na-telefon", "kot-lezy-telefon", "stojak-kotek", "stojak-watch", "podstawka-zegarek"], [], "kot-na-telefon"),
    ("zwierzaki", "Dla zwierzaków", "For pets", "Przy misce, kuwecie, akwarium i na spacerze", "By the bowl, litter box, aquarium and on walks", [20], [], [], [], 578),
    ("auto", "Auto, rower i podróż", "Car, bike and travel", "W samochodzie, na rowerze i w walizce", "In the car, on the bike and in a suitcase", [21, 22, 23], [], [], [90], 604),
    ("sport", "Sport i kemping", "Sport and camping", "Na treningu, pod namiotem i na wycieczce", "At training, in a tent and on a trip", [29, 30], [], [], [], 830),
    ("drukarka", "Do drukarki", "For the printer", "Przy drukarce i szpulach", "By the printer and the spools", [26], ["Do drukarki"], [], [], 2),
    ("gry", "Gry i łamigłówki", "Games and puzzles", "Na stole ze znajomymi i przy konsoli", "On the table with friends and by the console", [25, 31, 32], ["Gry i łamigłówki"], ["kosci", "tangram", "hanoi", "kolko-krzyzyk", "soma", "pentomino"], [], 77),
    ("fidgety", "Fidgety i mechanizmy", "Fidgets and mechanisms", "W ręce, w kieszeni i na biurku", "In your hand, in a pocket and on the desk", [33], ["Fidgety"], ["spinner", "przekladnia", "sruba", "spirala", "kulka", "baczki", "jojo", "gyroid", "menger"], [], "przekladnia"),
    ("koty", "Koty i inne zwierzaki", "Cats and other animals", "Na półce i na biurku, jako ozdoba albo prezent", "On a shelf or a desk, as a decoration or a gift", [36], ["Koty"], ["kot", "maine-coon", "waz", "rekin", "krokodyl", "osmiornica", "kaczka"], [], "kot"),
    ("pojazdy", "Zabawki i pojazdy", "Toys and vehicles", "W pokoju dziecka i na półce z modelami", "In a child's room and on a model shelf", [34, 35], ["Czołgi, auta i maszyny"], ["auto-terenowe", "rakieta"], [], "auto-terenowe"),
    ("dekoracje", "Dekoracje i święta", "Decorations and holidays", "Na półce, stole i choince", "On a shelf, a table and the Christmas tree", [37, 38], ["Ozdoby i prezenty"], ["lampion-kwiaty", "obrazek-kwiaty", "miseczka-kwiat", "podkladki-kwiaty", "wazon"], [], "lampion-kwiaty"),
    ("breloki", "Breloki i prezenty", "Keychains and gifts", "Przy kluczach, plecaku albo w paczce z prezentem", "On your keys, a backpack or in a gift box", [39], [], ["brelok-balbo", "czolg-maciek", "brelok-kwiat"], [], "brelok-kwiat"),
    ("nauka", "Nauka i eksperymenty", "Science and experiments", "Na lekcji i przy domowych doświadczeniach", "In class and in home experiments", [40], [], [], [], 1088),
]


def goly(t):
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t)
    return re.sub(r"[*`]", "", t).strip()


def czytaj(d, en):
    t = (d / "README.md").read_text(encoding="utf-8")
    im = [(a, b) for a, b in re.findall(r"!\[([^\]]*)\]\(([^)]+)\)", t)]
    # skrot pliku w adresie: po podmianie obrazka przegladarka bierze nowy, a nie ten z pamieci
    rel = lambda p: str((d / p).resolve().relative_to(R)) + "?v=" + hashlib.md5((d / p).read_bytes()).hexdigest()[:6]
    naz = re.sub(r"^\d+\. ", "", re.match(r"# (.+)", t)[1])
    co = re.search(r"\*\*(?:What it is|Co to):\*\* (.+)", t)
    po = re.search(r"\*\*(?:What it's for|Po co):\*\* (.+)", t)
    wy = re.search(r"\*\*(?:Size|Wymiary):\*\* (.+)", t)
    jak = re.search(r"\n## (?:How to use it|Jak używać|How to use|Składanie[^\n]*|Assembly[^\n]*)\n(.+?)(?=\n## |\Z)", t, re.S)
    uw = [goly(u) for u in re.findall(r"^(\*\*(?:Zanim wydrukujesz|Measure first|Dokup|Extra part|Materiał|Material)[^\n]*)$", t, re.M)]
    g = re.search(r"(?:Zużycie|Usage|Zużycie:|Uses)[^\d]{0,24}(\d+) g[^\d]{0,14}((?:\d+ h ?)?(?:\d+ min)?)", t)
    pl = [str(f.relative_to(d)) for k in ("lekkie/*.3mf", "light/*.3mf", "*.3mf") for f in sorted(d.glob(k)) if ".gcode" not in f.name]
    gc = [f.name for f in sorted(d.glob("*.gcode.3mf"))]                              # pociete pliki, do druku z telefonu
    wagi = {a: [int(b), c.strip()] for a, b, c in re.findall(r"\]\(([^)]+\.3mf)\), (\d+) g, ([^|]+?) \|", t)}
    uz = next((rel(b) for a, b in im if "1000/" in b), None)
    ob = [rel(b) for a, b in im if "1000/" not in b]
    return {"n": naz, "co": goly(co[1]) if co else "", "po": goly(po[1]) if po else "", "wym": goly(wy[1]) if wy else "", "jak": [goly(re.sub(r"^(\d+\.|-) ", "", x)) for x in jak[1].strip().split("\n") if x.strip() and not x.startswith(("|", "<", "!"))] if jak else [],
            "uw": uw, "g": int(g[1]) if g else None, "czas": g[2].strip() if g else "", "pliki": pl, **({"wagi": wagi} if wagi else {}), **({"gc": gc} if gc else {}), "d": str(d.relative_to(R)), "im": ob, "uz": uz}


def main():
    nr1000, n = {}, 101
    for p in "1234":
        for w in (TU.parent / "tysiac" / f"{p}.txt").read_text(encoding="utf-8").splitlines():
            if w.startswith("# "):
                nr1000[len(nr1000) + 1] = []
            elif w:
                nr1000[len(nr1000)].append(n)
                n += 1
    nr100, dz = {}, None
    for w in (R / "polski/POMYSLY.md").read_text(encoding="utf-8").splitlines():
        if w.startswith("## "):
            dz = w[3:]
        m = re.search(r"\]\(pomysly/(\d{3})-[^)]*\) \|", w)
        if m and dz != "Od czego zacząć":
            nr100.setdefault(dz, []).append(int(m[1]))
    pl = {int(f.name[:4].split("-")[0]): f for f in (R / "polski/pomysly").iterdir() if f.is_dir()}
    en = {int(f.name[:4].split("-")[0]): f for f in (R / "english/ideas").iterdir() if f.is_dir()}
    # pary folderow z glownej: kolejnosc tabel w obu README jest ta sama
    tab = lambda p: re.findall(r"\| \[[^\]]+\]\(([^/)]+)/\) \| (.+) \|", (R / p / "README.md").read_text(encoding="utf-8"))
    tp, te = tab("polski"), tab("english")
    assert len(tp) == len(te), (len(tp), len(te))
    para = {a[0]: (b[0], a[1], b[1]) for a, b in zip(tp, te)}
    # gdzie uzyc: podpisy pod szkicami uzycia
    sc = {m[0]: m[1:] for m in re.findall(r'^@scena\("(.*?)", "(.*?)", "(.*?)"\)$', (TU.parent / "tysiac/sceny.py").read_text(encoding="utf-8"), re.M)}
    out, uzyte = [], set()
    for k in KAT:
        kid, reczne = k[0], k[8]
        nry = [x for s in k[6] for x in nr100[s]] + reczne + [x for s in k[5] for x in nr1000[s]]
        for f in k[7]:
            a, b = czytaj(R / "polski" / f, 0), czytaj(R / "english" / para[f][0], 1)
            for q, op in ((a, para[f][1]), (b, para[f][2])):
                q["co"] = goly(re.sub(r" \(\d+ g, [^)]*\)", "", op)) + ". " + q["co"] if len(q["co"]) < 20 else q["co"]
            out.append({"id": f, "kat": kid, "pl": a, "en": b})
            uzyte.add(f)
        if "kot-na-telefon" in k[7]:                                               # wiele plikow: do katalogu idzie lekki kot z kwiatami
            for q in ("pl", "en"):
                next(r for r in out if r["id"] == "kot-na-telefon")[q].update(g=85, czas="3 h 19 min")
        for x in nry:
            assert x not in uzyte, x
            uzyte.add(x)
            r = {"id": x, "kat": kid, "pl": czytaj(pl[x], 0), "en": czytaj(en[x], 1)}
            for j, q in enumerate(("pl", "en")):
                if r["pl"]["n"] in sc or r[q]["uz"]:
                    r[q]["gdzie"] = sc[r["pl"]["n"]][j]
            out.append(r)
    brak = [x for x in list(pl) + list(para) if x not in uzyte]
    assert not brak, brak
    (R / "strona").mkdir(exist_ok=True)
    json.dump({"kat": [dict(zip(("id", "pl", "en", "gpl", "gen"), k[:5])) | {"okl": k[9]} for k in KAT], "rz": out}, open(R / "strona/dane.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    from collections import Counter
    c = Counter(r["kat"] for r in out)
    print(len(out), dict(c))
    for r in out:
        for j in ("pl", "en"):
            q = r[j]
            z = [w for w in ("n", "co", "g", "czas", "pliki", "im", "jak") if not q[w]]
            if z and not (z == ["jak"] and q["po"]):
                print(r["id"], j, "brak", z)


if __name__ == "__main__":
    main()
