# Balbo Cat Keychain

![Balbo Cat Keychain](preview.jpg)

*These are renders, not photos of a print.*

**What it is:** a keychain with the face of Balbo, a maine coon, on both sides. BALBO is written on both edges. The eyes are cut right through and the muzzle is raised, so the face reads well even in a single black colour.

**What it's for:** keys, a backpack or a gift.

**Size:** approx. 47 x 59 x 18 mm. Key ring hole 4.5 mm.

## Printing (Bambu Lab P2S)

Open `balbo_keychain.3mf` in Bambu Studio, click **Slice plate** and print. The settings are already in the file. The plate holds two halves, two pins and a wedge. You need all of them.

| Setting | Value |
|---|---|
| Filament | PLA, black, ideally matte |
| Nozzle | 0.4 mm |
| Layer | 0.08 mm (0.12 is faster but shows steps) |
| Walls | 3 |
| Infill | 15% |
| Supports | off |
| Brim | on the pins only |
| Usage | approx. 14 g, approx. 2 h 10 min |

Layer simulation: 0.12 mm on the left, 0.08 mm on the right.

![Simulation of 0.12 and 0.08 mm layers](layers.jpg)

### Four at once

`balbo_keychain_x4.3mf` is four of the same keychain on one plate: 8 halves, 4 wedges and 8 pins. Approx. 57 g, approx. 8 h 20 min. Print a single one first and check that the wedge sits well.

![Plate with four sets](plate_x4.jpg)

## Assembly (no glue)

![Assembly: pins, wedge, ring](assembly.jpg)

A dovetail wedge locks the halves and has its own eyelet at the end. The key ring goes through three eyelets at once: two from the halves and one from the wedge. As long as the ring is on, nothing comes apart.

1. Put the two pins into the holes of one half and place the other half on top.
2. Slide the wedge in from the top between the eyelets, chamfered end first.
3. Push it all the way until the three holes line up.
4. Thread the ring through all three.

The wedge gets slightly stiff near the end: it has thin ribs that crush to size. If it is still too loose or too tight, change `ZEBRO` at the top of `balbo.py`.

To take it apart, remove the ring and pull the wedge out by the tip of its eyelet. If it won't come out, push it from below with something thin (up to 2 mm) through the small hole in the chin.

## Files

- `balbo_keychain.3mf`: for printing, one keychain
- `balbo_keychain_x4.3mf`: for printing, four keychains
- [`balbo.py`](../../polski/brelok-balbo/balbo.py): source; text, size and hole can be changed at the top of the file

## License

For personal use only, not for sale. Do not sell the files or the prints. See [LICENSE.md](../LICENSE.md).

Texts for MakerWorld: [makerworld.md](makerworld.md)
