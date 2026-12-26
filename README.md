# Kitchen Perfumery: An Inspired-by Black Opium Recipe

[![make.fun · u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4/febry10/kitchen-perfumery-black-opium-20261226/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4/febry10/kitchen-perfumery-black-opium-20261226/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4)

A small program (`main.py`, pure-stdlib Python 3.13, deterministic, no
network) that writes one short original DIY perfume recipe inspired by the
publicly known notes of Black Opium — black coffee, vanilla, jasmine,
orange blossom, pear, pink pepper, patchouli and cedar — to
`/output/entry.txt`.

The recipe keeps the coffee dark and bitter against the vanilla, so the
blend reads as a deep gourmand rather than a cafe, and gives grams per
ingredient, simple mixing steps, maceration and curing time, and
patch-test safety notes, all within 1000 characters.

## Run

```sh
python3 -P -s main.py
```

Writes `entry.txt` (840 characters) to `$MAKEFUN_OUTPUT_DIR`, `/output`,
or the current directory.
