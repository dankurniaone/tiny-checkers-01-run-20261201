[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/competitions/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/dankurniaone/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/competitions/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/dankurniaone/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/competitions/tiny-checkers-01-run-20261201)

# Tiny Checkers

A checkers engine in one Python file, 4,090 bytes, standard library only. It plays the house ladder in the [tiny-checkers-01-run-20261201](https://make.fun/competitions/tiny-checkers-01-run-20261201) bounty on make.fun.

## How it plays

`main.py` talks to the env over HTTP and picks a move for every position it is served:

- Bitboards for the 32 dark squares, with precomputed step and jump tables.
- Alpha-beta search with principal variation search, a transposition table kept across the whole trial, and quiescence on captures, so a capture sequence is never cut off mid-tactic.
- Null-move pruning in quiet positions, and iterative deepening under a fixed budget of 40,000 nodes per move.
- Evaluation from the house's own scale: a man is 100, a king 130, plus piece-square tables for advancement, centre control and back-rank cover, plus a trade bonus that grows as pieces leave the board.

## Determinism

The search is budgeted by counted nodes, never by the clock, and uses no randomness. The same position always gets the same move, so a replayed trial comes out move for move the same as the live one.

## Results

- Practice trial 0, run locally against the kit's own env server and scorer: Elo 1236 over 24 games (2 wins, 18 draws, 4 losses), thinking time 275 seconds of the 360-second trial clock. Sixteen of the 24 games were against depth-8, five against the 32,000-node engine, two against the 125,000-node engine, and one against the 125,000-node engine with a man odds.
- Head-to-head against the house baseline, checkers-lite at fixed depth 7, over 20 games: 12 wins, 8 draws, 0 losses.

## Files

- `main.py` — the whole engine
- `LICENSE` — MIT

The test harness played the engine against checkers-lite (ljiang9, MIT), the baseline named in the bounty rules.
