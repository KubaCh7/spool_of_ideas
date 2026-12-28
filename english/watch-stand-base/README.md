# Apple Watch Stand Base

![Apple Watch Stand Base](preview.jpg)

![Back view](render_back_4x3.jpg)

*These are renders, not photos of a print.*

**What it is:** a base with a logo and WATCH lettering, plus a pin, for the "Modern Apple Watch Charging Stand" (by LemonArts, MakerWorld). The stand sinks into the base and the pin holds it down. The stand itself is not included, download it from its author.

**What it's for:** with a heavy watch the stand tips forward, because the centre of gravity falls in front of where it touches the table. The stand sits 13 mm deep in a seat cut to its shape and cannot come out until you remove the pin. The base reaches further to the front, and it slopes down at the back so a closed strap does not catch on it. Calculated for an Apple Watch Ultra 2 with a strap.

**Size:** 82 x 86 x 15 mm.

## Printing (Bambu Lab P2S)

Open `watch_stand_base.3mf` in Bambu Studio, click **Slice plate** and print. The settings are in the file. `watch_stand_base.gcode.3mf` is already sliced for the P2S (0.4 nozzle, PLA, Textured PEI plate), for printing from a USB drive.

| Setting | Value |
|---|---|
| Filament | PLA |
| Nozzle | 0.4 mm |
| Layer | 0.20 mm |
| Infill | base 10%, pin 40% |
| Supports | off |
| Usage | approx. 32 g, approx. 1 h 6 min |

## Assembly (no glue)

![Assembly step by step: dark base, light stand, orange pin](assembly.jpg)

The light stand in the picture is the LemonArts model, shown only so you can see where it goes.

1. Pull the charger cable through the stand and lead it out at the back, through the groove.
2. Lower the stand into the base until it reaches the bottom, with the lettering in front.
3. Slide the pin in from the right, flat side up, under the cable. It should go in loosely, without force.
4. At the end the pin drops and catches on the wall by itself. To remove it, lift the head and pull.

## Files

- `watch_stand_base.3mf`: for printing
- `watch_stand_base.gcode.3mf`: sliced, straight to the printer
- [`podstawka.py`](../../polski/podstawka-zegarek/podstawka.py): source; size and clearances can be changed at the top of the file, the logo and lettering come from [`stojak.py`](../../polski/stojak-watch/stojak.py)

A fan project for personal use, not affiliated with Apple. The logo and name are trademarks of Apple Inc. Logo shape: [Simple Icons](https://simpleicons.org) (CC0), font: Inter (OFL).

## License

For personal use only, not for sale. Do not sell the files or the prints. See [LICENSE.md](../LICENSE.md).

Texts for MakerWorld: [makerworld.md](makerworld.md)
