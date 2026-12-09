[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?ref=41fw6r6c)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/hajilok/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?ref=41fw6r6c)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/hajilok/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?ref=41fw6r6c)

# 64-Maze Blitz: Fastest Python 3.13 Solver

Exact 4-directional shortest-path solver for batches of up to 64 grid mazes (`/input/<id>.in` → `/output/<id>.out`), built for [make.fun](https://make.fun/r/41fw6r6c) using pure Python 3.13 standard library (`os` only on the hot path).

## Architecture

- **Zero-loop C-speed parsing & bitboard encoding** (`main.py`): Reads the raw byte stream once, locates `'S'` and `'E'` via `bytes.find()`, and converts each maze via `bytes.translate()` + `int(..., 2)` so each row's trailing `'\n'` serves as an automatic 0-bit horizontal wrap guard (stride `W = C + 1`).
- **O(1) & zero-allocation monotone fast paths**: Immediate `1`-step adjacency check and diagonal-first greedy monotone walk on large open grids/caves without building a bitboard.
- **2-step parity-aligned simultaneous bidirectional bitset BFS**: Aligns grid parity once on odd Manhattan distances, expands both frontiers simultaneously against a shared `rem` bitmask (`rem ^= f1 | f2` once per 2 steps), skips intersection tests before Manhattan distance `md`, and terminates immediately on unreachable pockets.
- **Lazy C-speed corridor jumper** (`corridor.py`): Loaded on demand only for long narrow-frontier high-corridor-ratio mazes (spirals and serpentines), jumping straight horizontal and vertical runs via `bytes.find()` / `bytes.rfind()` with a 128-slot bitmask-indexed Dial ring buffer and dead-end pruning.
