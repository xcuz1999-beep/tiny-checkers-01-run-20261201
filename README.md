# Tiny Checkers Engine — make.fun entry

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/xcuz1999-beep/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/xcuz1999-beep/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

Entry for make.fun `tiny-checkers-01-run-20261201`: "The strongest checkers
engine in 4 KB of Python, 1 December 2026".

A from-scratch English draughts engine in a single `main.py` (4,087 bytes,
Python 3.13 standard library only). It plays the house ladder through the
env at `MAKEFUN_ENV_URL` (`POST /game`, `POST /move`), one game after
another, until the trial is done.

## How it works

- 32-square bitboards (`B`, `W`, `K`) with precomputed step/jump tables.
- Negamax alpha-beta with a transposition table, iterative deepening to a
  fixed node budget per move (never a clock, so replays match), and
  quiescence that extends while captures are forced.
- Move ordering: transposition-table move first, then captures by most
  pieces taken.
- Evaluation: material (man 100, king 200) + piece-square tables
  (advancement, centre, back-rank guard, king centralisation) + a trade
  bonus when ahead — the same family as the house engines, with the
  king valued higher than the house's 130.
- Deterministic: fixed node budgets only, no randomness, no wall clock,
  no model calls, no network beyond the env.

## Local verification (practice trial 0, kit env + scorer)

- Move generation checked against the env referee on 100+ positions:
  0 mismatches.
- Trial 0 (24 games vs the house ladder): **Elo 1163–1167**, 5–7 won,
  13–15 drawn, 4 lost; thinking ~220 s of the 360 s trial clock.
- Entry is a work in progress: the king value, node budget and mobility
  term are being tuned by self-play before the final submission.

## Files

- `main.py` — the whole engine (4,087 bytes).
- `LICENSE` — MIT.
