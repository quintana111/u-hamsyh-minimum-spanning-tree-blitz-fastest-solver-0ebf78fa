# Minimum Spanning Tree Blitz: Fastest Solver Wins

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/quintana111/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rank.svg?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/quintana111/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/reward.svg?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Exact MST solver in Python 3.13 (stdlib only) for the [make.fun bounty](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa).

`main.py` reads the single graph file in `/input`, writes the MST total (or `-1` when disconnected) to `/output/<id>.out`. Kruskal's algorithm: C-level parsing and weight-first sort, iterative path-halving union-find by size, exact integers throughout, early exit at `n-1` edges.

All 7 public examples pass byte-identical, including the 17,600-vertex practice test (~0.17s wall locally). A random 50,000-vertex / 100,000-edge graph solves in ~0.29s wall, inside the hidden-test caps.
