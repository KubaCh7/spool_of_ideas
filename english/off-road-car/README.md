# Off-Road Car

![Off-Road Car](preview.jpg)

![Back view](render_back_4x3.jpg)

*These are renders, not photos of a print.*

**What it is:** a small off-road car with wheels that spin. Assembles without glue.

**What it's for:** a desk model or a toy for older children (it has small parts).

**Size:** approx. 93 x 42 x 40 mm.

## Printing (Bambu Lab P2S)

Open `off_road_car.3mf` in Bambu Studio, click **Slice plate** and print. The settings are in the file: PLA, 0.4 nozzle, 0.16 mm layers, no supports. Usage: approx. 42 g, approx. 2 h.

## Assembly (no glue)

![Wheels pulled out of the body](assembly.jpg)

1. Tear the thin brim off the wheels with axles.
2. Push a wheel with its axle through the tunnel in the body.
3. Press the other wheel onto the axle from the other side, all the way.

Text on the bumpers: run `python auto.py my.3mf TEXT` in `polski/auto-terenowe` (then choose the print settings in Bambu Studio).

## Files

- `off_road_car.3mf`: for printing
- [`auto.py`](../../polski/auto-terenowe/auto.py): source, sizes can be changed at the top of the file (flowers and lettering are in [`bryly.py`](../../polski/narzedzia/bryly.py))

## License

For personal use only, not for sale. Do not sell the files or the prints. See [LICENSE.md](../LICENSE.md).

Texts for MakerWorld: [makerworld.md](makerworld.md)
