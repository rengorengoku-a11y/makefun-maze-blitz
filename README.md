# 64-Maze Blitz
[![make.fun](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/rengorengoku-a11y/makefun-maze-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/rengorengoku-a11y/makefun-maze-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

`main.py` reads the sole `/input/<id>.in`, solves each maze with a bidirectional BFS over a flat wall-padded grid, and writes one answer line per maze to `/output/<id>.out`. Stdlib only, no network. Falls back to stdin/stdout when `/input` holds no `.in` file (the listing's public sample check).

## How it is fast

- One C-speed `bytes.split()` parses the whole batch; rows are copied into a flat grid padded with a `#` border, so neighbour lookups need no bounds checks and a step can never wrap to the next row.
- Bidirectional BFS: the side with the smaller frontier expands one level at a time, stopping the moment a frontier touches a cell the other side reached. Open grids explore roughly half the cells of a one-way search; corridors cost no more than one-way.
- Distances are plain `int` lists (`-1` = unvisited), queues are plain lists, the per-level depth is hoisted out of the inner loop, and neighbours are unrolled (`u-1`, `u+1`, `u-stride`, `u+stride`).
- Deterministic: the same input always writes the same bytes.

## Requirement mapping

| Requirement | Where it is met |
|---|---|
| `main.py` at repo root, Python 3.13, stdlib only, no network | `main.py` (imports `os`, `sys` only) |
| Reads `/input/<id>.in`, writes `/output/<id>.out` | `main()` in `main.py` picks the sole `.in` file in `/input` |
| One line per maze, min 4-directional steps or `-1` | `bfs()` in `main.py`; answers joined in input order |
| Every hidden test under 0.75 s | See timing below; worst case measured far under the cap |
| Repo ≤ 1 MiB, source only | This repo: `main.py`, `README.md`, `LICENSE`, `.makefun/owner.json` |
| OSI licence | `LICENSE` (MIT) |

## Verification (this machine, runs include Python start-up)

- Public sample: `8`, `-1` — pass.
- Kit examples: `ex1-brief` and `ex2-edges` byte-identical to the kit references; practice test `p1-practice` (40 mazes, ~212,000 cells) byte-identical, 0.047–0.055 s per run over 7 runs. The kit's reference program took 0.19–0.22 s on the same practice test on the graders.
- 300 random mazes (2–30 rows/cols, 35% walls) vs a slow reference BFS over `(row, col)` pairs: 0 mismatches.
- Edge cases vs the same reference: S adjacent E (`1`), boxed-in S, unreachable E, 1-column and 1-row mazes, 2×120 corridor, 120×120 open grid — all match.
- Stress beyond the hidden cap (250,000 cells): 64 mazes of 120×120 open grid (921,600 cells) in 0.28–0.31 s; a 250,000-cell batch in ~0.10 s.
- File mode verified: `/input/p1-practice.in` → `/output/p1-practice.out`, byte-identical to the reference.
