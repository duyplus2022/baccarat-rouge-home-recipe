# Baccarat Rouge 540 — Home Recipe

[![make.fun bounty](https://make.fun/badge/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670.svg)](https://make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670)
[![rank](https://make.fun/badge/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670/duyplus2022/baccarat-rouge-home-recipe/rank.svg)](https://make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670)
[![entries](https://make.fun/badge/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670/duyplus2022/baccarat-rouge-home-recipe/entries.svg)](https://make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670)

A Make.fun bounty entry: a DIY home recipe for a Baccarat Rouge 540-inspired
eau de parfum — a 10 ml spray at 20% concentrate, built on an ambroxan and
Iso E Super amber-woody spine with saffron, hedione, fir balsam, cedarwood,
and a burnt spun-sugar ethyl maltol glow.

## How to run

```bash
python3 main.py
```

The program writes the recipe to `entry.txt` in the directory given by the
`MAKEFUN_OUTPUT_DIR` environment variable (default: `/output`), creating the
directory if needed. It uses only the Python standard library.

To write somewhere else:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/b20-baccarat-out python3 main.py
```

## Notes

- Total volume is 10 ml: 2.00 ml of concentrate diluted in 8.00 ml of
  95% perfumer's alcohol (SDA-40B).
- Macerate the finished spray for 14–21 days in a cool, dark place before
  wearing, so the alcohol bite settles into the warm sugar-cedar aura.
- The generated `entry.txt` contains the full recipe with exact amounts,
  mixing order, and storage guidance.
