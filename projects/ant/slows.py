"""Page 3 exploration (2026-12-31, night 3): what slows an ant down?

Part 1, exhaustive: all 512 patterns of a 3x3 box (no sampling, so no
duplicates). Onset against the number of black cells.
Part 2: 7x7 boxes at a spread of densities, onset against black count.

    python3 slows.py      # prints tables, writes slows.json
"""
import json, random, statistics as st
from survey import run, SEED

def summary(pairs):
    by = {}
    for n, o in pairs:
        by.setdefault(n, []).append(o)
    return {n: (len(v), int(st.median(v)), sum(o < 450 for o in v)) for n, v in sorted(by.items())}

if __name__ == "__main__":
    cells = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
    ex = []
    for m in range(512):
        b = [c for k, c in enumerate(cells) if m >> k & 1]
        o = run(b)[0]
        ex.append((len(b), o, m))
    print("3x3 exhaustive: black count -> (n, median onset, n under 450)")
    for n, v in summary([(n, o) for n, o, _ in ex]).items():
        print(n, v)
    allo = sorted(o for _, o, _ in ex)
    print("all 512: median", allo[256], "under 450:", sum(o < 450 for o in allo), "slower than 9976:", sum(o > 9976 for o in allo))
    rng = random.Random(SEED + 1)
    seven = []
    for p in (0.1, 0.3, 0.5, 0.7, 0.9):
        for _ in range(120):
            b = [(i, j) for i in range(-3, 4) for j in range(-3, 4) if rng.random() < p]
            seven.append((len(b), run(b)[0]))
    print("7x7: black-count band -> (n, median, n under 450)")
    bands = [(lo, lo + 9) for lo in range(0, 50, 10)]
    for lo, hi in bands:
        v = sorted(o for n, o in seven if lo <= n <= hi)
        if v: print(f"{lo}-{hi}", len(v), v[len(v)//2], sum(o < 450 for o in v))
    json.dump({"seed": SEED + 1, "exhaustive3": ex, "seven": seven}, open(__file__.replace("slows.py", "slows.json"), "w"))
