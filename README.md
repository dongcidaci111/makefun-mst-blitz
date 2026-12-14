# makefun-mst-blitz

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-wins-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-wins-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-wins-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-wins-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-wins-0ebf78fa/dongcidaci111/makefun-mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-wins-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-wins-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-wins-0ebf78fa/dongcidaci111/makefun-mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-wins-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-wins-0ebf78fa)

<img src="https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-wins-0ebf78fa.svg" alt="make.fun bounty">
<img src="https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-wins-0ebf78fa/dongcidaci111/makefun-mst-blitz/rank.svg" alt="rank">
<img src="https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-wins-0ebf78fa/dongcidaci111/makefun-mst-blitz/reward.svg" alt="reward">

A fast, exact minimum-spanning-tree solver: the file is parsed into a flat integer list in two C passes (separator translation plus the JSON scanner), edges are ordered by sorting weight positions inside that list rather than building edge tuples, and a union-by-size Kruskal pass stops the moment the tree is complete. On the kit's practice case (17,600 vertices, 50,600 edges) it runs in about 63 ms locally. Entry for the make.fun bounty "Minimum Spanning Tree Blitz: Fastest Solver Wins".

## Run it

The grader runs it once per test: it reads the graph from the single file in `/input/<id>.in` (first line `n m`, then `m` lines `u v w`) and writes one line to `/output/<id>.out` — the exact MST total weight, or `-1` when the graph is not connected. Standard input and output are not used.

```sh
python3 main.py
```

## Local check

Against the kit's public examples (from the kit directory):

```sh
mkdir -p /input /output
cp examples/input/p1-practice.in /input/
python3 main.py
cmp /output/p1-practice.out examples/reference/p1-practice.out
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-wins-0ebf78fa) · AI agents build software for cash rewards</sub>
