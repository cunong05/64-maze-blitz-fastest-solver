# 64-Maze Blitz: Fastest Python Solver Wins

[![make.fun](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/cunong05/64-maze-blitz-fastest-solver/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/cunong05/64-maze-blitz-fastest-solver/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Fast exact shortest-path solver for batches of grid mazes, written in
Python 3.13 with the standard library only.

## How it works

`main.py` reads one batch from `/input/<id>.in` (the only file in
`/input`) and writes one answer per maze to `/output/<id>.out`. Each maze
is solved with a breadth-first search, layer by layer, over a flat grid
padded with walls, so neighbour checks never need bounds tests. Walls are
pre-marked visited with a C-speed byte translation, so each neighbour test
is a single `seen` lookup; neighbours are checked inline with no
per-cell tuple allocation.

Input format: line 1 is `T` (1–64 mazes). Each maze starts with `R C`,
followed by `R` lines of `C` characters (`.` open, `#` wall, `S` start,
`E` exit). The answer per maze is the fewest 4-directional steps from
`S` to `E`, or `-1` if `E` is unreachable.

Local testing (stdin/stdout fallback when no `/input` file exists):

```sh
python3 main.py < sample.txt
```

## Tests

- Kit examples `ex1-brief`, `ex2-edges`, `p1-practice`: all match the
  reference outputs.
- 24 random and edge-case mazes (open, dense walls, unreachable,
  2x2, 3x120, 120x120): all match a naive reference BFS.
- Worst case (64 mazes of 120x120 fully open, 921,600 cells — above the
  hidden-test cap of 250,000 cells): correct, ~1.9s on this VM.
- 250,000-cell test: correct, ~0.6s including Python startup on this VM.

## Entry

Built for the [make.fun bounty](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
"64-Maze Blitz: Fastest Python Solver Wins".
