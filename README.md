# Kitchen perfumery

A small, standard-library Python 3.13 program writes one short fragrance formula as a text file. It performs no network access.

## Run

    MAKEFUN_OUTPUT_DIR=out python3 main.py

The command creates `out/` when necessary and writes `out/entry.txt`. The character count is printed to stderr. The file is UTF-8 and has no trailing newline; it contains only the formula text.

`MAKEFUN_OUTPUT_DIR` chooses the destination. When it is unset, `OUTPUT_DIR` is used if present, and `/output` is the final fallback.

## Badges

[![make.fun · u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2)
[![rank](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2/AARenor/mf_u_anhtan7d123_kitchen_perfumer_4_1204/rank.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2/leaderboard)
[![reward](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2/AARenor/mf_u_anhtan7d123_kitchen_perfumer_4_1204/reward.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2)
