# Apple Watch Stand Base

![Apple Watch Stand Base](preview.jpg)

![Back view](render_back_4x3.jpg)

*These are renders, not photos of a print.*

**What it is:** a heavy base with a logo and WATCH lettering, plus a crossbar, for the "Modern Apple Watch Charging Stand" (by LemonArts, MakerWorld). The stand itself is not included, download it from its author.

**What it's for:** with a heavy watch the stand tips forward, because the centre of gravity falls in front of where it touches the table. The base reaches 4 cm further and adds weight at the bottom. Calculated for an Apple Watch Ultra 2 with a strap.

**Size:** 82 x 82 x 23 mm.

## Printing (Bambu Lab P2S)

Open `watch_stand_base.3mf` in Bambu Studio, click **Slice plate** and print. The settings are in the file. `watch_stand_base.gcode.3mf` is already sliced for the P2S (0.4 nozzle, PLA, Textured PEI plate), for printing from a USB drive.

| Setting | Value |
|---|---|
| Filament | PLA |
| Nozzle | 0.4 mm |
| Layer | 0.20 mm |
| Infill | solid base, for weight |
| Supports | off |
| Usage | approx. 39 g, approx. 1 h 10 min |

## Assembly (no glue)

![Assembly step by step: dark base, light stand, orange crossbar](assembly.jpg)

The light stand in the picture is the LemonArts model, shown only so you can see where it goes.

1. Lower the stand in from the top: its front into the groove between the lugs, its back onto the lowered part of the base. The lettering should face forward.
2. Pull the charger cable through the stand.
3. Slide the crossbar in from the side through both lugs, under the cable, until its head reaches the lug. It keeps the stand from leaning forward.

## Files

- `watch_stand_base.3mf`: for printing
- `watch_stand_base.gcode.3mf`: sliced, straight to the printer
- [`podstawka.py`](../../polski/podstawka-zegarek/podstawka.py): source; size and clearances can be changed at the top of the file, the logo and lettering come from [`stojak.py`](../../polski/stojak-watch/stojak.py)

A fan project for personal use, not affiliated with Apple. The logo and name are trademarks of Apple Inc. Logo shape: [Simple Icons](https://simpleicons.org) (CC0), font: Inter (OFL).

## License

For personal use only, not for sale. Do not sell the files or the prints. See [LICENSE.md](../LICENSE.md).

Texts for MakerWorld: [makerworld.md](makerworld.md)
