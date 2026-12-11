# mst-blitz

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/ArtoClank/mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/ArtoClank/mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Fast exact MST solver for the [make.fun](https://make.fun) bounty **Minimum Spanning Tree Blitz: Fastest Solver Wins** (`u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa`). `main.py` reads one graph from `/input/<id>.in` and writes the exact MST total weight — or `-1` when disconnected — to `/output/<id>.out`.

## How it works

Kruskal's algorithm, tuned for speed in pure Python (stdlib only):

- **Packed edge keys.** Each edge becomes one int, `(w << 34) | (u << 17) | v`, so the sort compares plain ints in C and orders by weight first. This beats sorting `(w, u, v)` tuples by ~15–20% on 100k-edge graphs.
- **Fast parsing.** The whole file is read as bytes and converted with `map(int, data.split())` — the fastest stdlib-only parse.
- **Inline union-find.** Iterative find with path halving plus union by size, inlined in the main loop (no method calls), with locals bound inside `main()`. Stops as soon as `n - 1` edges are taken.
- **Exact integers throughout.** Weights run to 2^62 − 1 and totals past 2^63, so floats are never used — no precision loss, no overflow.

## Verified locally

- Kit grader (`grade-local`) on all 7 public examples, including the practice test: all pass.
- Fresh self-generated graphs at the rules' limits (50k vertices / 100k edges) in every hidden-test shape — dense, chain, star, tiny weights, zeros + giants, loops + repeated edges, disconnected — all correct, each well under the 1.05–1.28 s hidden caps: 0.11–0.24 s per case including interpreter start under Python 3.13, versus 0.16–0.33 s for a plain Kruskal baseline on the same inputs (1.26–1.50× faster).
- Deterministic: repeated runs produce byte-identical outputs.
