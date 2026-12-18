# black-opium-kitchen-recipe

[![make.fun · u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)
[![rank](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/yappp4/black-opium-kitchen-recipe/rank.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)
[![reward](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/yappp4/black-opium-kitchen-recipe/reward.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)

A beginner kitchen-perfumery recipe inspired by the publicly known notes of
Black Opium — black coffee, vanilla, jasmine, orange blossom, pear, pink
pepper, patchouli and cedar — written as one short text. It is an original
inspired-by blend for a small 30.0 g batch, not the original formula.

## What it does

`main.py` writes the recipe (987 characters, under the 1000-character cap)
to `entry.txt` in the output directory named by `MAKEFUN_OUTPUT_DIR`,
falling back to `/output`. The recipe gives exact grams per ingredient for
a 15% fragrance load in perfumer's alcohol, the mixing order, a 14-day
maceration plus 7-day cure, blotter checks, and patch-test safety notes.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

No dependencies; Python 3 standard library only.

## Licence

MIT — see `LICENSE`.
