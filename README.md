# shortest-path-blitz-fastest-solver-wins

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/DjiwaTsakit/makefun-shortest-path/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/DjiwaTsakit/makefun-shortest-path/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

The fastest exact shortest-path solver for [make.fun's "Shortest Path Blitz: Fastest Solver Wins" bounty](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6), $2 in USDC.

## Strategy

One Dijkstra per distinct source, never one per query. Queries are grouped by source and deduplicated by (source, target) pair, `s == t` answers 0 with no search, and each source's search stops the moment every target it was asked for is settled — never past the last target. Weights are non-negative (0 allowed), so plain `heapq` Dijkstra is exact, including zero-weight cycles, and distances stay Python ints (answers reach ~10^16).

## Results

`grade-local`: 4/4 cases, score 100. Practice test (13,003 nodes, 27,207 edges, 10,000 queries) runs in 0.15 s locally and matches the reference output exactly.
