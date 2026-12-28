"""Zapisuje ustawienia druku w plikach .3mf, tak zeby Bambu Studio wczytalo je samo.

    git clone --depth 1 https://github.com/bambulab/BambuStudio
    python polski/narzedzia/ustaw_druk.py BambuStudio/resources/profiles/BBL

Bierze oficjalne profile Bambu Lab P2S 0.4 i nadpisuje tylko to, co jest w PROJEKTY.
Uruchom po kazdym przebudowaniu modelu (skrypty modeli zapisuja goly .3mf).
"""
import json
import sys
import zipfile
from pathlib import Path
from xml.sax.saxutils import quoteattr

import trimesh

from obrot import kat, macierz

REPO = Path(__file__).resolve().parent.parent                 # folder polski
DRUKARKA = "Bambu Lab P2S 0.4 nozzle"
FILAMENT = "Generic PLA @BBL P2S"
WERSJA = "02.03.01.51"                 # celowo starsza: nowsze Studio nie marudzi, ze plik jest z przyszlosci
STOL = 256
WSPOLNE = {"wall_loops": "3", "sparse_infill_density": "15%", "enable_support": "0", "brim_type": "no_brim"}
TYL = {"seam_position": "back"}         # szew (kropki w podgladzie) z tylu, a nie na wierzchu i z przodu
BRIM = {"brim_type": "outer_only", "brim_width": "4"}
PROJEKTY = {                           # plik: (profil, zmiany, ustawienia pojedynczych czesci)
    "brelok-balbo/balbo.3mf": ("0.08mm High Quality @BBL P2S", {}, {"kolek_1": BRIM, "kolek_2": BRIM}),
    "brelok-balbo/balbo_x4.3mf": ("0.08mm High Quality @BBL P2S", {}, dict.fromkeys(
        [f"kolek_{k}_nr{i}" for i in range(1, 5) for k in (1, 2)], BRIM)),
    "czolg-maciek/czolg_maciek.3mf": ("0.12mm High Quality @BBL P2S", {}, {"lufa": BRIM, "zatrzask": BRIM}),
    "czolg-maciek/podkladki.3mf": ("0.12mm High Quality @BBL P2S", {"layer_height": "0.1", "initial_layer_print_height": "0.2"}, {}),   # grubosci co 0,1
    "stojak-watch/stojak.3mf": ("0.20mm Standard @BBL P2S", {}, {"stojak": {"bottom_shell_layers": "40", "wall_loops": "4"}}),   # podstawa pelna
    "obrazek-kwiaty/obrazek.3mf": ("0.20mm Standard @BBL P2S", {}, {"stojak": {"bottom_shell_layers": "70"}}),   # stojak pelny: ma wazyc
    "miseczka-kwiat/miseczka.3mf": ("0.16mm Standard @BBL P2S", TYL, {}),
    "brelok-kwiat/breloki.3mf": ("0.12mm High Quality @BBL P2S", {}, {}),
    "podkladki-kwiaty/podkladki.3mf": ("0.20mm Standard @BBL P2S", {}, {}),
    "auto-terenowe/auto.3mf": ("0.16mm Standard @BBL P2S", {}, {"kolo_z_oska_1": BRIM, "kolo_z_oska_2": BRIM}),
    "organizer-parapet/organizer_parapet.3mf": ("0.20mm Standard @BBL P2S", TYL, {}),
    "pudelka-skadis/haki_skadis.3mf": ("0.20mm Standard @BBL P2S", {}, {}),
    "lampion-kwiaty/lampion.3mf": ("0.20mm Standard @BBL P2S", TYL, {}),
}
PROJEKTY["kot/kot_3x.3mf"] = ("0.20mm Standard @BBL P2S", {**TYL, "wall_loops": "2", "sparse_infill_density": "8%"}, {})   # dodatkowy, lekki
# setka pomyslow (../pomysly) ma ustawienia przy modelach: python -m setka [nr] <katalog z profilami>
# rzeczy z narzedzia/kolekcja: nazwa -> (warstwa, zmiany)
_W = {8: "0.08mm High Quality @BBL P2S", 12: "0.12mm High Quality @BBL P2S", 16: "0.16mm Standard @BBL P2S", 20: "0.20mm Standard @BBL P2S"}
for _n, (_w, _z) in {
    "spinner": (16, TYL), "przekladnia": (16, {}), "sruba": (20, TYL), "spirala": (20, TYL), 
    "waz": (16, TYL), "rekin": (16, TYL), "krokodyl": (16, TYL), "osmiornica": (16, TYL), "kulka": (16, TYL), "baczki": (16, {**BRIM, **TYL}), 
    "jojo": (20, TYL), 
    "kosci": (12, {}), "tangram": (20, {}), "hanoi": (20, TYL), "kolko_krzyzyk": (20, {}), "soma": (20, {}), "pentomino": (20, {}),
    "klips": (16, {}), "pudelko": (20, {}), "kubek": (20, TYL), 
    "kable": (20, {"bottom_shell_layers": "90"}), 
    "kaczka": (16, TYL), "kot": (8, TYL), "maine_coon": (16, {**BRIM, **TYL}), "gyroid": (20, TYL), "menger": (20, {}), "wazon": (20, TYL), "rakieta": (16, {**BRIM, **TYL}),
}.items():
    PROJEKTY[f"{_n.replace('_', '-')}/{_n}.3mf"] = (_W[_w], _z, {})
for _p, _e in {"gladki": "plain", "kwiaty": "flowers", "kocie": "kitten", "tacka": "tray", "klebek": "yarn", "miau": "meow", "bochenek": "bread", "wszystko": "everything"}.items():   # kot na telefon: ciezszy i lekki
    PROJEKTY[f"kot-na-telefon/kot_{_p}.3mf"] = PROJEKTY[f"../english/loaf-cat-phone-stand/cat_{_e}.3mf"] = (_W[16], {**TYL, "sparse_infill_density": "8%"}, {})
    PROJEKTY[f"kot-na-telefon/lekkie/kot_{_p}_lekki.3mf"] = PROJEKTY[f"../english/loaf-cat-phone-stand/light/cat_{_e}_light.3mf"] = (_W[20], {**TYL, "wall_loops": "2", "sparse_infill_density": "7%", "sparse_infill_pattern": "lightning", "bottom_shell_layers": "3", "bottom_shell_thickness": "0", "top_shell_layers": "4", "top_shell_thickness": "0.6"}, {})
PROJEKTY["kot-lezy-telefon/kot_lezy_telefon.3mf"] = PROJEKTY["../english/loaf-cat-phone-bed/loaf_cat_phone_bed.3mf"] = (_W[20], {**TYL, "wall_loops": "2", "sparse_infill_pattern": "gyroid", "sparse_infill_density": "6%", "bottom_shell_layers": "3", "bottom_shell_thickness": "0", "top_shell_layers": "4", "top_shell_thickness": "0.8"}, {})
_K = {"wall_loops": "4", "sparse_infill_density": "20%"}                 # gwinty mocniejsze
for _p, _s in (("stojak-kotek/stojak_kotek", ("pokretlo", "kolek")), ("../english/kitten-phone-stand/kitten_phone_stand", ("knob", "pin"))):
    PROJEKTY[f"{_p}.3mf"] = (_W[20], {**TYL, "wall_loops": "2", "sparse_infill_pattern": "gyroid", "sparse_infill_density": "12%"}, dict.fromkeys(_s, _K))
_K = {"wall_loops": "4", "sparse_infill_density": "25%"}                 # przekladnia i gwinty mocniejsze
for _p, _s in (("stojak-kotek/stojak_kotek_pokretlo", ("ramie", "kolo", "pokretlo", "kolek", "widelki")), ("../english/kitten-phone-stand/kitten_phone_stand_knob", ("arm", "wheel", "knob", "pin", "clip")),
               ("stojak-kotek/stojak_gladki_pokretlo", ("ramie", "kolo", "pokretlo", "kolek", "widelki")), ("../english/kitten-phone-stand/plain_phone_stand_knob", ("arm", "wheel", "knob", "pin", "clip"))):
    PROJEKTY[f"{_p}.3mf"] = (_W[20], {**TYL, "wall_loops": "2", "sparse_infill_pattern": "gyroid", "sparse_infill_density": "12%"}, dict.fromkeys(_s, _K))
PROJEKTY["stojak-kotek/dodatek_drobna_regulacja.3mf"] = PROJEKTY["../english/kitten-phone-stand/fine_adjustment_add_on.3mf"] = (_W[20], {**TYL, "sparse_infill_pattern": "gyroid", **_K}, {})
for _p, _s in (("podstawka-zegarek/podstawka", "widelki"), ("../english/watch-stand-base/watch_stand_base", "clip")):
    PROJEKTY[f"{_p}.3mf"] = (_W[20], {**TYL, "wall_loops": "3", "sparse_infill_pattern": "gyroid", "sparse_infill_density": "10%"}, {_s: {"wall_loops": "6", "sparse_infill_density": "100%"}})
for _p, _s in (("stojak-kotek/widelki", "widelki"), ("../english/kitten-phone-stand/clip", "clip")):
    PROJEKTY[f"{_p}.3mf"] = (_W[20], {**TYL, "wall_loops": "4"}, {_s: {"brim_type": "outer_only", "brim_width": "4"}})
for _p in ("organizer-szafka/stojak_na_zeszyty", "organizer-szafka/dwa_pojemniki", "organizer-szafka/pojemnik_z_tylu", "../english/cabinet-organizer/notebook_rack", "../english/cabinet-organizer/two_bins", "../english/cabinet-organizer/back_bin"):
    PROJEKTY[f"{_p}.3mf"] = (_W[20], TYL, {})
PROJEKTY["../english/loaf-cat/loaf_cat.3mf"], PROJEKTY["../english/loaf-cat/loaf_cat_3x.3mf"] = PROJEKTY["kot/kot.3mf"], PROJEKTY["kot/kot_3x.3mf"]   # napis po angielsku
OPIS = {"type", "name", "inherits", "from", "setting_id", "instantiation", "description", "include", "filament_id",
        "compatible_printers", "compatible_prints", "compatible_printers_condition", "compatible_prints_condition"}


def profil(katalog, nazwa):
    """Profil razem ze wszystkim, co dziedziczy."""
    d = json.loads((katalog / f"{nazwa}.json").read_text(encoding="utf-8"))
    out = profil(katalog, d["inherits"]) if d.get("inherits") else {}
    for inny in d.get("include", []):
        out.update({k: v for k, v in profil(katalog, inny).items() if k != "filament_id"})
    out.update(d)
    return out


def konfiguracja(bbl, proces, zmiany):
    p, f, m = profil(bbl / "process", proces), profil(bbl / "filament", FILAMENT), profil(bbl / "machine", DRUKARKA)
    zmiany = {k: v for k, v in {**WSPOLNE, **zmiany}.items() if p.get(k) != v}
    cfg = {k: v for d in (m, f, p) for k, v in d.items() if k not in OPIS}
    cfg.update(zmiany)
    cfg.update({
        "name": "project_settings", "from": "project", "version": WERSJA,
        "printer_settings_id": DRUKARKA, "print_settings_id": proces, "filament_settings_id": [FILAMENT],
        "filament_ids": [f.get("filament_id", "GFL99")], "filament_colour": ["#161616"],
        "filament_self_index": ["1"] * len(f.get("filament_extruder_variant", ["1"])),
        "curr_bed_type": "Textured PEI Plate",
        "different_settings_to_system": [";".join(sorted(zmiany)), "", ""], "inherits_group": ["", "", ""],
    })
    return cfg


def model_xml(czesci, st=0):
    x = ['<?xml version="1.0" encoding="UTF-8"?>\n<model unit="millimeter" xml:lang="en-US" '
         'xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" '
         'xmlns:BambuStudio="http://schemas.bambulab.com/package/2021">\n'
         f' <metadata name="Application">BambuStudio-{WERSJA}</metadata>\n'
         ' <metadata name="BambuStudio:3mfVersion">1</metadata>\n <resources>\n']
    for i, (n, t, _) in enumerate(czesci, 1):
        x.append(f'  <object id="{i}" name={quoteattr(n)} type="model">\n   <mesh>\n    <vertices>\n')
        x += [f'     <vertex x="{a:.4f}" y="{b:.4f}" z="{c:.4f}"/>\n' for a, b, c in t.vertices]
        x.append("    </vertices>\n    <triangles>\n")
        x += [f'     <triangle v1="{a}" v2="{b}" v3="{c}"/>\n' for a, b, c in t.faces]
        x.append("    </triangles>\n   </mesh>\n  </object>\n")
    x.append(" </resources>\n <build>\n")
    x += [f'  <item objectid="{i}" transform="{macierz(st, *p)}" printable="1"/>\n'
          for i, (_, _, p) in enumerate(czesci, 1)]
    return "".join(x) + " </build>\n</model>\n"


def ustawienia_czesci(czesci, osobne):
    x = ['<?xml version="1.0" encoding="UTF-8"?>\n<config>\n']
    for i, (n, _, _) in enumerate(czesci, 1):
        x.append(f'  <object id="{i}">\n')
        x += [f'    <metadata key="{k}" value={quoteattr(v)}/>\n' for k, v in {"name": n, "extruder": "1", **osobne.get(n, {})}.items()]
        x.append("  </object>\n")
    x.append('  <plate>\n    <metadata key="plater_id" value="1"/>\n    <metadata key="plater_name" value=""/>\n'
             '    <metadata key="locked" value="false"/>\n')
    for i in range(1, len(czesci) + 1):
        x.append(f'    <model_instance>\n      <metadata key="object_id" value="{i}"/>\n'
                 '      <metadata key="instance_id" value="0"/>\n    </model_instance>\n')
    return "".join(x) + "  </plate>\n</config>\n"


TYPY = ('<?xml version="1.0" encoding="UTF-8"?>\n<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">\n'
        ' <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>\n'
        ' <Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/>\n</Types>\n')
RELACJE = ('<?xml version="1.0" encoding="UTF-8"?>\n<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">\n'
           ' <Relationship Target="/3D/3dmodel.model" Id="rel-1" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>\n'
           "</Relationships>\n")


def main(bbl):
    for plik, (proces, zmiany, osobne) in PROJEKTY.items():
        scena = trimesh.load(REPO / plik)
        (x0, y0, z0), (x1, y1, _) = scena.bounds
        assert x1 - x0 < STOL - 6 and y1 - y0 < STOL - 6, f"{plik}: nie miesci sie na stole"
        srodek = (STOL / 2 - (x0 + x1) / 2, STOL / 2 - (y0 + y1) / 2)
        czesci = []
        for wezel in scena.graph.nodes_geometry:
            macierz, nazwa = scena.graph[wezel]
            t = scena.geometry[nazwa].copy().apply_transform(macierz)
            c = t.bounds.mean(axis=0)
            t.apply_translation(-c)
            czesci.append((nazwa, t, (c[0] + srodek[0], c[1] + srodek[1], t.extents[2] / 2)))
        brak = set(osobne) - {n for n, _, _ in czesci}
        assert not brak, f"{plik}: nie ma czesci {brak}"
        with zipfile.ZipFile(REPO / plik, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
            z.writestr("[Content_Types].xml", TYPY)
            z.writestr("_rels/.rels", RELACJE)
            z.writestr("3D/3dmodel.model", model_xml(czesci, kat(plik)))
            z.writestr("Metadata/model_settings.config", ustawienia_czesci(czesci, osobne))
            z.writestr("Metadata/project_settings.config", json.dumps(konfiguracja(bbl, proces, zmiany), indent=4, ensure_ascii=False))
        print(plik, proces, [n for n, _, _ in czesci])


if __name__ == "__main__":
    main(Path(sys.argv[1]))
