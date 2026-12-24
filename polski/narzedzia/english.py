"""Robi angielskie pliki: ../../english/<folder>/<plik> z gotowych polskich (te same bryly i ustawienia, angielskie nazwy czesci).

python english.py [folder ...]     Kot z angielskim napisem to osobny model, robi go kolekcja/buduj.py."""
import re
import shutil
import sys
import zipfile
from pathlib import Path

PL = Path(__file__).resolve().parent.parent
EN = PL.parent / "english"
PLIKI = {                              # folder PL: (folder EN, {plik PL: plik EN})
    "auto-terenowe": ("off-road-car", {"auto.3mf": "off_road_car.3mf"}),
    "baczki": ("spinning-tops", {"baczki.3mf": "spinning_tops.3mf"}),
    "brelok-balbo": ("balbo-cat-keychain", {"balbo.3mf": "balbo_keychain.3mf", "balbo_x4.3mf": "balbo_keychain_x4.3mf"}),
    "brelok-kwiat": ("flower-keychains", {"breloki.3mf": "flower_keychains.3mf"}),
    "czolg-maciek": ("tank-keychain", {"czolg_maciek.3mf": "tank.3mf", "podkladki.3mf": "shims.3mf", "czolg_kadlub.stl": "tank_hull.stl", "czolg_wiezyczka.stl": "tank_turret.stl", "czolg_lufa.stl": "tank_barrel.stl", "czolg_zatrzask.stl": "tank_latch.stl"}),
    "gyroid": ("gyroid-cube", {"gyroid.3mf": "gyroid_cube.3mf"}),
    "hanoi": ("tower-of-hanoi", {"hanoi.3mf": "tower_of_hanoi.3mf"}),
    "jojo": ("yo-yo", {"jojo.3mf": "yo_yo.3mf"}),
    "kable": ("cable-organizer", {"kable.3mf": "cable_organizer.3mf"}),
    "kaczka": ("duck", {"kaczka.3mf": "duck.3mf"}),
    "klips": ("bag-clip", {"klips.3mf": "bag_clip.3mf"}),
    "kolko-krzyzyk": ("tic-tac-toe", {"kolko_krzyzyk.3mf": "tic_tac_toe.3mf"}),
    "kosci": ("dice", {"kosci.3mf": "dice.3mf"}),
    "krokodyl": ("crocodile", {"krokodyl.3mf": "crocodile.3mf"}),
    "kubek": ("pen-cup", {"kubek.3mf": "pen_cup.3mf"}),
    "kulka": ("ball-in-a-ball", {"kulka.3mf": "ball_in_a_ball.3mf"}),
    "lampion-kwiaty": ("night-meadow-lantern", {"lampion.3mf": "lantern.3mf"}),
    "maine-coon": ("maine-coon-cat", {"maine_coon.3mf": "maine_coon_cat.3mf"}),
    "menger": ("menger-sponge", {"menger.3mf": "menger_sponge.3mf"}),
    "miseczka-kwiat": ("flower-bowl", {"miseczka.3mf": "flower_bowl.3mf"}),
    "obrazek-kwiaty": ("wildflower-picture", {"obrazek.3mf": "wildflower_picture.3mf"}),
    "osmiornica": ("octopus", {"osmiornica.3mf": "octopus.3mf"}),
    "pentomino": ("pentomino-puzzle", {"pentomino.3mf": "pentomino_puzzle.3mf"}),
    "podkladki-kwiaty": ("flower-coasters", {"podkladki.3mf": "flower_coasters.3mf"}),
    "podstawka-zegarek": ("watch-stand-base", {"podstawka.3mf": "watch_stand_base.3mf"}),
    "przekladnia": ("planetary-gear", {"przekladnia.3mf": "planetary_gear.3mf"}),
    "organizer-parapet": ("windowsill-organizer", {"organizer_parapet.3mf": "windowsill_organizer.3mf"}),
    "pudelka-skadis": ("skadis-box-hooks", {"haki_skadis.3mf": "skadis_box_hooks.3mf"}),
    "pudelko": ("screw-top-box", {"pudelko.3mf": "screw_top_box.3mf"}),
    "rakieta": ("rocket", {"rakieta.3mf": "rocket.3mf"}),
    "rekin": ("shark", {"rekin.3mf": "shark.3mf"}),
    "soma": ("soma-cube", {"soma.3mf": "soma_cube.3mf"}),
    "spinner": ("fidget-spinner", {"spinner.3mf": "fidget_spinner.3mf"}),
    "spirala": ("spiral", {"spirala.3mf": "spiral.3mf"}),
    "sruba": ("bolt-and-nut", {"sruba.3mf": "bolt_and_nut.3mf"}),
    "stojak-watch": ("watch-stand", {"stojak.3mf": "watch_stand.3mf"}),
    "tangram": ("tangram-puzzle", {"tangram.3mf": "tangram_puzzle.3mf"}),
    "waz": ("snake", {"waz.3mf": "snake.3mf"}),
    "wazon": ("vase", {"wazon.3mf": "vase.3mf"}),
}
SLOWA = {
    "kolo": "wheel", "bez": "without", "oski": "axle", "z": "with", "oska": "axle", "nadwozie": "body", "baczek": "top", "klin": "wedge", "kolek": "pin",
    "polowka": "half", "polowa": "half", "dziura": "hole", "brelok": "keychain", "slonecznik": "sunflower", "stokrotka": "daisy", "wisnia": "cherry", "roza": "rose",
    "kadlub": "hull", "lufa": "barrel", "wiezyczka": "turret", "zatrzask": "latch", "krazek": "disc", "podstawa": "base", "podstawka": "base", "poprzeczka": "crossbar",
    "kaczka": "duck", "pret": "rod", "rura": "channel", "kolko": "nought", "krzyzyk": "cross", "plansza": "board", "k6": "d6", "k8": "d8", "k12": "d12", "k20": "d20",
    "krokodyl": "crocodile", "kubek": "cup", "kulka": "ball", "klosz": "shade", "miseczka": "bowl", "obrazek": "picture", "stojak": "stand", "osmiornica": "octopus",
    "klocek": "piece", "tacka": "tray", "podkladka": "coaster", "przekladnia": "planetary_gear", "ramie": "bracket", "lewe": "left", "prawe": "right", "hak": "hook",
    "haczyk": "hook", "na": "for", "karte": "card", "pudelko": "box", "pokrywka": "lid", "rakieta": "rocket", "rekin": "shark", "pierscien": "ring", "precik": "column",
    "nakretka": "nut", "sruba": "bolt", "waz": "snake", "wazon": "vase", "nr1": "set1", "nr2": "set2", "nr3": "set3", "nr4": "set4",
}
BEZ_ZMIAN = {"gyroid", "menger", "spinner", "organizer", "maine", "coon", "iphone", "watch", "airpods"}


def nazwa(n, plik=""):
    if plik == "shims.3mf":
        return n.replace("podkladka", "shim")
    w = []
    for s in n.split("_"):
        assert s in SLOWA or s in BEZ_ZMIAN or len(s) == 1, f"brak tlumaczenia: {n}"
        w.append(SLOWA.get(s, s))
    return "_".join(w)


def przerob(skad, dokad):
    dokad.parent.mkdir(parents=True, exist_ok=True)
    if skad.suffix != ".3mf":
        shutil.copyfile(skad, dokad)
        return
    with zipfile.ZipFile(skad) as a, zipfile.ZipFile(dokad, "w", zipfile.ZIP_DEFLATED) as b:
        for n in a.namelist():
            t = a.read(n).decode("utf-8")
            if n == "3D/3dmodel.model":
                t = re.sub(r'(<object [^>]*name=")([^"]+)', lambda m: m[1] + nazwa(m[2], dokad.name), t)
            elif n == "Metadata/model_settings.config":
                t = re.sub(r'(key="name" value=")([^"]+)', lambda m: m[1] + nazwa(m[2], dokad.name), t)
            b.writestr(n, t)


if __name__ == "__main__":
    for f in sys.argv[1:] or PLIKI:
        en, pliki = PLIKI[f]
        for a, b in pliki.items():
            przerob(PL / f / a, EN / en / b)
            print(f"{f}/{a} -> english/{en}/{b}")
