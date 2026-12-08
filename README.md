[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/sarivenia84-netizen/knap-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/sarivenia84-netizen/knap-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

# 0/1 Knapsack Blitz — Fastest Exact Solver (Python 3.13)

`main.py` reads the single batch in `/input/<id>.in` and writes exact optimal
answers to `/output/<id>.out`, one integer per case, tuned for the least CPU time.

Per-case dispatch (every case of the brief meets one of these bounds):
1. all usable items fit → sum of their values;
2. n ≤ 30 → meet in the middle with weight-pruned subset generation;
3. n×W ≤ n×totV → capacity DP (C-level slice/zip list comprehension, slices limited
   to the cumulative reachable weight, top `W//w` values per weight class);
4. otherwise → value dimension: tiny → value DP (min weight per value, lightest
   `totV//v` items per value class); large → Pareto state frontier ("best pairs").

Exactness verified against exhaustive 2^n brute force (thousands of cases) and an
independently written reference solver; mismatch = 0. Public examples 4/4 (100/100).
