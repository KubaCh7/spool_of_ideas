# Apple Watch Stand Base

![Apple Watch Stand Base](preview.jpg)

![Back view](render_back_4x3.jpg)

*These are renders, not photos of a print.*

**What it is:** a base with a logo and WATCH lettering for the "Modern Apple Watch Charging Stand" (by LemonArts, MakerWorld). One part: you lower the stand into its seat from above and that's it. The stand itself is not included, download it from its author.

**What it's for:** with a heavy watch the stand tips forward, because the centre of gravity falls in front of where it touches the table. The seat is cut exactly for the places where the stand touches the table and slopes back by 10°, so the watch itself presses the stand down. Two springy tabs grip the back feet, and the base reaches 4 cm further to the front. Calculated for an Apple Watch Ultra 2 with a strap.

**Size:** 82 x 91 x 15 mm.

## Printing (Bambu Lab P2S)

Open `watch_stand_base.3mf` in Bambu Studio, click **Slice plate** and print. The settings are in the file. `watch_stand_base.gcode.3mf` is already sliced for the P2S (0.4 nozzle, PLA, Textured PEI plate), for printing from a USB drive.

| Setting | Value |
|---|---|
| Filament | PLA |
| Nozzle | 0.4 mm |
| Layer | 0.20 mm |
| Infill | 15%, 3 walls |
| Supports | off |
| Usage | approx. 26 g, approx. 56 min |

## Assembly (no glue)

![Assembly step by step: dark base, light stand](assembly.jpg)

The light stand in the picture is the LemonArts model, shown only so you can see where it goes.

1. Pull the charger cable through the stand and lead it out at the back.
2. Lower the stand in from above, with the lettering in front. The rounded front sits in the saddle, the back feet go between the wall and the tabs.
3. Press the back down until the feet reach the bottom. Put the cable in the groove at the back.

If the back is too tight or too loose, change `DOCISK` at the top of `podstawka.py`.

## Files

- `watch_stand_base.3mf`: for printing
- `watch_stand_base.gcode.3mf`: sliced, straight to the printer
- [`podstawka.py`](../../polski/podstawka-zegarek/podstawka.py): source; size, slope and grip can be changed at the top of the file, the logo and lettering come from [`stojak.py`](../../polski/stojak-watch/stojak.py)

A fan project for personal use, not affiliated with Apple. The logo and name are trademarks of Apple Inc. Logo shape: [Simple Icons](https://simpleicons.org) (CC0), font: Inter (OFL).

## License

For personal use only, not for sale. Do not sell the files or the prints. See [LICENSE.md](../LICENSE.md).

Texts for MakerWorld: [makerworld.md](makerworld.md)
