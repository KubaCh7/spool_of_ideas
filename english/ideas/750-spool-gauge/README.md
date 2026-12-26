# 750. Spool gauge

![Spool gauge](preview.jpg)

*These are renders, not photos of a print. The model has not been printed yet.*

**What it is:** shows how many grams are left.

**Measure first.** The sizes in the file are typical ones, not yours.

**Size:** 74 x 26 x 9 mm.

## Printing (Bambu Lab P2S)

Open `spool_gauge.3mf` in Bambu Studio, click **Slice plate** and print. The settings are in the file: PLA, 0.4 nozzle, 0.20 mm layers, no supports. Usage: approx. 6 g, approx. 22 min.

## How to use it

For spools with a 200 mm rim and 80 mm core (`D`, `d`), 67 mm wide. Hold it to the rim: the mark at the filament shows the grams left. Calculated for PLA at 1.24 g/cm3 with 0.9 packing.

## Files

- `spool_gauge.3mf`: for printing
- [`setka/drukarka.py`](../../../polski/narzedzia/setka/drukarka.py): source, function `gramy`

For personal use only, not for sale: [LICENSE.md](../../LICENSE.md). [List of 1000 ideas](../../IDEAS_1000.md)
