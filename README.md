# tiny-checkers-01

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/TechCodinz/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/TechCodinz/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts) in 3,602 bytes of Python: negamax
alpha-beta with iterative deepening to a fixed 20,000-node cap (never a
clock), transposition table cleared per move, killer moves, capture
quiescence, and a piece-square evaluation. Deterministic: the same
position always gets the same move. It plays through the env at
MAKEFUN_ENV_URL (POST /game, POST /move).

Run it with: MAKEFUN_ENV_URL=<env url> python3 main.py

MIT licensed.
