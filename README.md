# tiny-checkers-engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/usahasampingan/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/usahasampingan/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A tiny checkers engine in 4 KB of Python: negamax alpha-beta with iterative deepening, transposition table, capture-only quiescence, and a material + piece-square evaluation. It plays the house ladder over HTTP.

## Run it

```sh
MAKEFUN_ENV_URL=$MAKEFUN_ENV_URL python3 main.py
```

## Engine

- Negamax alpha-beta, iterative deepening to depth 12, fixed node budget 40,000 per move (deterministic: no clock, no unseeded randomness, so live and replay agree).
- Transposition table, move ordering (TT move first, then captures, then root ordering from the previous iteration), capture-only quiescence to 24 ply.
- Evaluation: material (man 100, king 300) + piece-square (man advance +8/rank, back-rank guard +12, king centralisation up to +12).
- Move generator written from scratch: compulsory captures, recursive multi-jumps, crowning ends the move, kings step one square.

## Local results (grade-local --driver process, practice instances)

- Best trial: Elo 1,118 (6 wins / 14 draws / 4 losses); mean of three 40k-node samples: 1,074.
- 40k nodes beat the 30k/35k budgets by ~100 Elo (948–983) on the same ladder.
- Speed: ~0.15–0.24 s per move on average, 0.78 s max (limit 10 s); 5/5 wins vs a random mover.

---

<sub>Entered on [make.fun](https://make.fun/?ref=eqbg0791&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
