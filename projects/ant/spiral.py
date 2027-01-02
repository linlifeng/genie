"""Independent re-run of Gundersen's 741-square counterexample (Dec 2026).

Not a proof (that is his Lean 4 formalization); a simulation with this
project's own rule code, to check by hand what the paper says the ant does.

The board is NOT stored in this repo (it is someone else's file). Get it:
    git clone https://github.com/404RubberDuck/langton-ant
    python3 spiral.py path/to/langton-ant/board.txt [steps]

Rule as on page 1: white -> turn right, black -> turn left; flip; step.
Start (README): facing up on row 7, column 31, counted from 1 at top left.
Rows grow downward here, so "up" is dy = -1.
"""
import sys

path = sys.argv[1]
N = int(sys.argv[2]) if len(sys.argv) > 2 else 2_000_000
rows = [l.rstrip("\n") for l in open(path)]
black = {(c, r) for r, line in enumerate(rows) for c, ch in enumerate(line) if ch == "X"}
print("black squares at start:", len(black))

x, y = 30, 6          # column 31, row 7, zero-based
dx, dy = 0, -1        # facing up
turns = bytearray(N)  # 1 = right, 0 = left
xs = []; ys = []
minx = maxx = x; miny = maxy = y
for t in range(N):
    if (x, y) in black:
        black.discard((x, y)); dx, dy = dy, -dx; turns[t] = 0   # left
    else:
        black.add((x, y)); dx, dy = -dy, dx; turns[t] = 1       # right
    x += dx; y += dy
    if x < minx: minx = x
    if x > maxx: maxx = x
    if y < miny: miny = y
    if y > maxy: maxy = y
    if t % 20000 == 19999:
        xs.append((t + 1, maxx - minx + 1, maxy - miny + 1, len(black)))

# Highway test: does the turn sequence ever become periodic with period 104
# over a long window? Check the last 20,000 turns at several periods.
def periodic_tail(p, window=20000):
    a = turns[N - window - p:N]
    return a[:window] == a[p:p + window]

for p in (104, 208):
    print(f"last 20,000 turns periodic with period {p}:", periodic_tail(p))
# any period up to 5,000 on the last 20,000 turns?
found = [p for p in range(1, 5001) if periodic_tail(p)]
print("periods <= 5000 fitting the last 20,000 turns:", found[:5] or "none")

print("steps, box width, box height, black squares:")
for row in xs[:: max(1, len(xs) // 10)]:
    print(" ", row)
print("final:", xs[-1])
# Square spiral: box side should grow like sqrt(steps) (laps grow linearly,
# so steps after k laps ~ k^2 and side ~ k). A highway grows the box linearly.
import math
(t1, w1, h1, _), (t2, w2, h2, _) = xs[len(xs) // 4], xs[-1]
print("growth exponent of box width vs steps:",
      round(math.log(w2 / w1) / math.log(t2 / t1), 3), "(0.5 = spiral, 1 = highway)")

# Fragility: remove one black square, or add one white square next to the
# pattern, and see whether the highway comes back within 300,000 steps.
def run(bl, n=300_000):
    bl = set(bl); x, y, dx, dy = 30, 6, 0, -1
    tr = bytearray(n)
    for t in range(n):
        if (x, y) in bl:
            bl.discard((x, y)); dx, dy = dy, -dx
        else:
            bl.add((x, y)); dx, dy = -dy, dx; tr[t] = 1
        x += dx; y += dy
    w = 20000
    a = tr[n - w - 104:]
    return a[:w] == a[104:104 + w]

import random
start = {(c, r) for r, line in enumerate(rows) for c, ch in enumerate(line) if ch == "X"}
print("unchanged board reaches a highway by 300k:", run(start))
rng = random.Random(20270102)
sq = sorted(start)
rem = [run(start - {s}) for s in rng.sample(sq, 60)]
print(f"remove one black square (60 tried): highway returns {sum(rem)} times")

# For page 4's chart: box width against steps, the spiral vs the empty grid
# (whose highway leaves in a straight line after 9,976 steps).
import json
def widths(bl, n, every):
    bl = set(bl); x, y, dx, dy = 30, 6, 0, -1
    lo = hi = x; out = []
    for t in range(1, n + 1):
        if (x, y) in bl:
            bl.discard((x, y)); dx, dy = dy, -dx
        else:
            bl.add((x, y)); dx, dy = -dy, dx
        x += dx; y += dy
        lo = min(lo, x); hi = max(hi, x)
        if t in every:
            out.append([t, hi - lo + 1])
    return out
marks = sorted({int(round(10 ** (k / 8))) for k in range(16, 8 * 6 + 3)})  # 100 .. ~2e6
marks = {m for m in marks if m <= N}
sp = widths(start, N, marks)
eg = widths(set(), N, marks)
json.dump({"spiral": sp, "empty": eg}, open("spiral.json", "w"))
print("spiral.json: width at", len(sp), "checkpoints; at step", sp[-1][0], "spiral", sp[-1][1], "empty grid", eg[-1][1])
