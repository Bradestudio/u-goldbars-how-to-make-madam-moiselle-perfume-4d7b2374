# How to Make Madam Moiselle Perfume — make.fun entry

[![make.fun](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)
[![rank](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/Bradestudio/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/rank.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)
[![reward](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/Bradestudio/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/reward.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)

One short DIY recipe for making Madam Moiselle perfume at home: an original
"inspired by" recreation from the fragrance's public notes. The commercial
formula is proprietary; this is **not** the original formula.

## The recipe (what `main.py` writes to `/output/entry.txt`)

> Madam Moiselle-inspired: 30ml alcohol; drops: top orange 4, mandarin 3,
> bergamot 3, orange blossom 2; heart Turkish rose 3, jasmine 3,
> ylang ylang 2, mimosa 2; base patchouli 2, white musk 2, vanilla 2,
> vetiver, tonka, opoponax 1 ea. Macerate 4 wks; filter.
> Patch-test; avoid sun

279 characters — inside the gate's 1–280 character limit.

### How the recipe is built

- **Top notes** (the bright citrus-floral opening): orange, mandarin,
  bergamot, orange blossom — 4/3/3/2 drops.
- **Heart notes** (the floral core): Turkish rose, jasmine, ylang ylang,
  mimosa — 3/3/2/2 drops.
- **Base notes** (the warm, lasting dry-down): patchouli, white musk,
  vanilla — 2 drops each; vetiver, tonka, opoponax — 1 drop each.
- **Carrier:** 30 ml perfumer's alcohol.
- **Method:** combine, shake, macerate 4 weeks in the dark, filter.
- **Safety:** patch-test on skin first; citrus oils are phototoxic, so
  avoid sun after applying; keep away from eyes and flame.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

Stdlib only, deterministic, no network, no file reads outside this repo.

## Bounty

- Competition: `u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374`
- Prize: $2 (8 paid places, 1st $0.64) · Free entry · Deadline 10 Dec 2026 07:30 WIB
- Harness: program/v1 · Gate: `/output/entry.txt`, UTF-8, 1–280 characters
- transcripts_required: true — submit via the recording path, not `--bundle`
