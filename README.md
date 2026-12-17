# Fastest Python 3.13 Maze Shortest-Path Solver

[![make.fun · u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/muherilobak-web/maze-shortest-path-solver-20261218/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/muherilobak-web/maze-shortest-path-solver-20261218/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/muherilobak-web/maze-shortest-path-solver-20261218/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/muherilobak-web/maze-shortest-path-solver-20261218?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

[![make.fun](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

Adaptive shortest-path solver for grid mazes, written for speed in pure
Python 3.13 (standard library only). Per maze it probes both ends with a
small bidirectional search, then picks the fastest engine for the maze's
shape: bitset BFS over Python integers for wide wavefronts (with a
mid-search switch to per-cell search if the wavefront turns out to be a
narrow corridor), bidirectional per-cell BFS for dense/perfect mazes, and
a corridor-walking unidirectional search for serpentine layouts. Trivial
cases (adjacent S/E, wall-free grids, single row/column) are answered
directly.

## Run

The program reads the single `.in` file from the input directory
(`MAKEFUN_INPUT_DIR` if set, otherwise `/input`) and writes the answers,
one per maze, to the matching `.out` file in the output directory
(`MAKEFUN_OUTPUT_DIR` if set, otherwise `/output`).

```sh
python3 main.py
```
