# tiny-checkers-4kb

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/luowengao81-ai/tiny-checkers-4kb/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/luowengao81-ai/tiny-checkers-4kb/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

The strongest checkers engine in 4 KB of Python. 8x8 English draughts: bitboard move generation, alpha-beta with a transposition table, capture extensions and move ordering, deterministic fixed-node search, Python standard library only.

## Local results

Verified with the official kit's local env and scorer (10,000 nodes/move, deterministic):

- Practice trial: 6W 12D 6L, Elo 1277 (control re-run: 1254)
- vs the house baseline port (checkers-lite) at depth 2: 10-0; at depth 3: 10-0
- Move generation fuzzed against checkers-lite over 2,408 positions: 0 mismatches

Known weakness: all 12 draws in the practice trial were 40-ply no-capture draws — a lead of 1-2 men often drags to a draw. Being worked on.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
