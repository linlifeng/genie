"""Re-run the small counterexamples listed by Naskrecki's tracker.

Data NOT stored in this repo (someone else's file). Get it:
    git clone --depth 1 https://github.com/nasqret/langton
    python3 nine.py path/to/langton/data/boards.json [max_count] [steps]

Convention from that repo: x grows east, y grows north; heading 0..3 =
north, east, south, west. Rule as on page 1: white -> right, black -> left.
For each start: no 104-period in the last 20,000 turns? any period <= 5,000?
and how the visited box's width grows (0.5 = spiral-like, 1 = straight).
"""
import json, math, sys

path = sys.argv[1]
maxc = int(sys.argv[2]) if len(sys.argv) > 2 else 12
N = int(sys.argv[3]) if len(sys.argv) > 3 else 1_000_000
boards = sorted(json.load(open(path))["boards"], key=lambda b: (b["count"], b["id"]))
DIRS = [(0, 1), (1, 0), (0, -1), (-1, 0)]  # north, east, south, west

def run(black, ant, h, n):
    bl = set(map(tuple, black)); x, y = ant
    tr = bytearray(n); lo = hi = x; lo2 = hi2 = y; cp = []
    for t in range(n):
        if (x, y) in bl:
            bl.discard((x, y)); h = (h - 1) % 4
        else:
            bl.add((x, y)); h = (h + 1) % 4; tr[t] = 1
        dx, dy = DIRS[h]; x += dx; y += dy
        lo = min(lo, x); hi = max(hi, x); lo2 = min(lo2, y); hi2 = max(hi2, y)
        if (t + 1) in (n // 4, n):
            cp.append(max(hi - lo, hi2 - lo2) + 1)
    return tr, cp

def periods(tr, w=20000, pmax=5000):
    n = len(tr)
    return [p for p in range(1, pmax + 1) if tr[n - w:] == tr[n - w - p:n - p]]

# control: the empty grid must give the highway (period 104)
tr, cp = run([], [0, 0], 0, 200_000)
print("control, empty grid, 200k steps: periods", periods(tr)[:3])

print("id, black squares, credit, periods<=5000 in last 20k turns, width at N/4 and N, growth exponent")
for b in boards:
    if b["count"] > maxc:
        continue
    tr, (w1, w2) = run(b["black"], b["ant"], b["heading"], N)
    ps = periods(tr)
    ex = math.log(w2 / w1) / math.log(4)
    print(f"  {b['id']:>4} {b['count']:>3}  {b['credit'][:22]:<22} periods {ps[:3] or 'none'}  width {w1}->{w2}  exponent {ex:.2f}")
