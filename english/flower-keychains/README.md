# Flower Keychains

![Flower Keychains](preview.jpg)

*These are renders, not photos of a print.*

**What it is:** three keychains with a raised flower: a daisy, a cherry blossom and a sunflower. You can add a name or text under the flower.

**What it's for:** keys, a backpack or a small gift.

**Size:** approx. 37 x 44 x 5 mm, 11 mm taller with text. Key ring hole 4.4 mm.

## Printing (Bambu Lab P2S)

Open `flower_keychains.3mf` in Bambu Studio, click **Slice plate** and print. The settings are in the file: PLA, 0.4 nozzle, 0.12 mm layers, no supports. Usage: approx. 9 g, approx. 50 min.

## Your own text

```bash
cd polski/brelok-kwiat
python brelok.py my.3mf TEXT1 TEXT2 TEXT3
```

A file made this way has no print settings saved, choose them in Bambu Studio.

## Files

- `flower_keychains.3mf`: for printing
- [`brelok.py`](../../polski/brelok-kwiat/brelok.py): source, sizes can be changed at the top of the file (flowers and lettering are in [`bryly.py`](../../polski/narzedzia/bryly.py))

## License

For personal use only, not for sale. Do not sell the files or the prints. See [LICENSE.md](../LICENSE.md).

Texts for MakerWorld: [makerworld.md](makerworld.md)
