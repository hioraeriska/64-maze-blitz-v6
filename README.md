# 64-Maze Blitz v6 — half-width bipartite bitboard BFS, cold rebase

[![competition](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/hioraeriska/64-maze-blitz-v6/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/hioraeriska/64-maze-blitz-v6/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Fastest Python maze solver: odd-stride flattening makes index parity
equal cell colour, so even/odd slices of the translated grid are two
half-size bitboards and each round expands the frontier two BFS layers
in six shifts. The search starts from the higher-index endpoint so the
frontier sits at the low end of the mirrored boards (no slice reversal
during parse), the goal test is skipped until the Manhattan bound, and
a cold rebase periodically shifts the boards down past the frontier
while keeping cut free bits aside for exact merge-back — limb span
stays local in long corridors without ever truncating live cells.
Odd column counts get their pad column from one C-level `replace`.
Raw POSIX I/O and `os._exit(0)` keep startup/shutdown lean.
