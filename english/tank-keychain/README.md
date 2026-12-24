# MACIEK Tank Keychain

![MACIEK Tank Keychain](preview.jpg)

![Back view](render_back_4x3.jpg)

*These are renders, not photos of a print.*

**What it is:** a small T-34 style tank. The turret turns 360° and the barrel lifts from 0° to approx. 20°. MACIEK is written under the hull, the key ring eyelet is on the rear plate. Assembles without glue.

**What it's for:** a keychain for keys or a backpack, a gift, a desk toy.

**Size:** approx. 63 x 25 x 25 mm with the barrel forward and the eyelet. Key ring hole 4.2 mm.

## Printing (Bambu Lab P2S)

Open `tank.3mf` in Bambu Studio, click **Slice plate** and print. The settings are already in the file. All four parts are on one plate, separate from each other, with room for the brim.

| Setting | Value |
|---|---|
| Filament | PLA (PETG is tougher for keys, but then change the filament in Bambu Studio) |
| Nozzle | 0.4 mm |
| Layer | 0.12 mm |
| Walls | 3 |
| Infill | 15% |
| Supports | off |
| Brim | on the barrel and latch only (small, they could come off the plate) |
| Usage | approx. 10 g, approx. 1 h 10 min |

### Without a computer

`tank.gcode.3mf` is already sliced for the P2S (0.4 nozzle, PLA, Textured PEI plate), so you don't need Bambu Studio. Copy it from your phone to a USB drive (FAT32 or exFAT), plug it into the printer and pick the file on its screen. It only works on the P2S.

## Assembly (no glue)

First tear the thin brim off the barrel and the latch.

1. **Barrel:** turn the turret upside down. Hold the barrel vertically, flat side towards the round hole, and slide its pivots into the slots.
2. **Locking the barrel:** lay the barrel forward. From now on it can't fall out, because the pivots only come out when the barrel is vertical.
3. **Turret:** place it on the hull and press the latch in from the top until it clicks. The latch head is the hatch.

![Barrel step by step](assembly_1_barrel.jpg)

![Turret and latch step by step](assembly_2_turret.jpg)

The latch is permanent, so before you press it in, check that the barrel is seated and moves.

The turret clicks every 30 degrees (12 positions) and stays where you leave it. The hull has small teeth and the springy legs of the latch jump over them. If the click is too stiff or too weak, change `ZABEK` at the top of `czolg.py` (more = stiffer).

If the barrel is too loose or too stiff, change `TARCIE` at the top of `czolg.py`.

## Turret too loose? Use a shim

![Shim pushed between the turret and the hull](shims.jpg)

For an assembled tank, no need to take it apart. Print `shims.3mf` (approx. 10 min, 0.3 g): four thicknesses, from 0.3 to 0.6 mm, marked with 1 to 4 holes. Lift the turret slightly and push one in from the side, cut-out first, until it snaps over the latch shaft. Keep the thickest one that still lets the turret turn.

## Files

- `tank.3mf`: everything for printing
- `tank.gcode.3mf`: sliced, straight to the printer from a USB drive
- `shims.3mf`, `shims.gcode.3mf`, [`podkladki.py`](../../polski/czolg-maciek/podkladki.py): shims that tighten the turret
- `tank_hull.stl`, `tank_turret.stl`, `tank_barrel.stl`, `tank_latch.stl`: separate parts
- [`czolg.py`](../../polski/czolg-maciek/czolg.py): source; text and clearances can be changed at the top of the file

## License

For personal use only, not for sale. Do not sell the files or the prints. See [LICENSE.md](../LICENSE.md).

Texts for MakerWorld: [makerworld.md](makerworld.md)
