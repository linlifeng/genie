"""Page 3 data (2027-01-01, night 4): what slows an ant down?

Random starts in a 5x5 or 7x7 box at densities 0.1 ... 0.9, deduplicated
by HISTORY, not pattern (merge.py's idea: two starts that share a
canonical state in their first T steps are the same ant from then on;
keep one per family, the empty grid's family dropped). For each kept
ant: onset (survey.run), initial black count, and the mess at onset
(black cells, cells ever visited, how far the ant is from where it
began). Then the hazard: of the ants still wandering at step t, what
fraction start their highway per 1,000 steps, in log-spaced bins.

    python3 hazard.py       # prints tables, writes hazard.json
    python3 hazard.py 3     # a fresh sample (seed offset 3), writes hazard-3.json
"""
import json, random, math, sys
from survey import run, DX, DY, SEED
from merge import states

PER = 200
DENS = (0.1, 0.3, 0.5, 0.7, 0.9)


def mess_at(black, t):
    """Run t steps; return (black cells, cells visited, ant's distance from start)."""
    black = set(black); x = y = d = 0; seen = {(0, 0)}
    for _ in range(t):
        if (x, y) in black:
            d = (d - 1) % 4; black.remove((x, y))
        else:
            d = (d + 1) % 4; black.add((x, y))
        x += DX[d]; y += DY[d]; seen.add((x, y))
    return len(black), len(seen), math.hypot(x, y)


if __name__ == "__main__":
    OFF = int(sys.argv[1]) if len(sys.argv) > 1 else 2
    OUT = "hazard.json" if OFF == 2 else f"hazard-{OFF}.json"
    rng = random.Random(SEED + OFF)
    starts = []
    for k in (5, 7):
        h = k // 2
        for p in DENS:
            for _ in range(PER):
                b = frozenset((i, j) for i in range(-h, h + 1) for j in range(-h, h + 1) if rng.random() < p)
                starts.append((k, p, b))
    # families: union-find on shared canonical states (first 60 steps); index 0 = empty grid
    allb = [frozenset()] + [b for _, _, b in starts]
    parent = list(range(len(allb)))
    def f(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]; a = parent[a]
        return a
    first = {}
    for a, b in enumerate(allb):
        for key in states(b):
            if key in first:
                parent[f(a)] = f(first[key])
            else:
                first[key] = a
    reps, seenfam, in_empty = [], set(), 0
    for a in range(1, len(allb)):
        r = f(a)
        if r == f(0):
            in_empty += 1; continue
        if r in seenfam:
            continue
        seenfam.add(r); reps.append(a)
    print(f"{len(starts)} starts -> {len(reps)} distinct histories kept; {in_empty} were the empty grid's family")
    rows = []
    for a in reps:
        k, p, b = starts[a - 1]
        on, ok, _ = run(b)
        if on is None:
            rows.append({"k": k, "p": p, "b0": len(b), "onset": None}); continue
        nb, vis, dist = mess_at(b, on)
        rows.append({"k": k, "p": p, "b0": len(b), "onset": on, "black": nb, "visited": vis, "dist": round(dist, 1),
                     "cells": sorted(b)})
    ons = sorted(r["onset"] for r in rows if r["onset"] is not None)
    none = sum(r["onset"] is None for r in rows)
    print(f"no highway by 200k: {none}; median onset {ons[len(ons)//2]}")
    # hazard in log bins
    edges = [int(round(10 ** (2 + 0.25 * i))) for i in range(14)]  # 100 ... ~178k
    haz = []
    for lo, hi in zip(edges, edges[1:]):
        at_risk = sum(o >= lo for o in ons) + none
        ev = sum(lo <= o < hi for o in ons)
        expo = sum(min(o, hi) - lo for o in ons if o >= lo) + none * (hi - lo)  # steps wandered in the bin
        if at_risk:
            haz.append({"lo": lo, "hi": hi, "at_risk": at_risk, "events": ev,
                        "per1000": round(1000 * ev / expo, 4)})
            print(f"[{lo:>6},{hi:>6}) at risk {at_risk:4d} events {ev:4d}  per 1000 steps {haz[-1]['per1000']:.4f}")
    # black count bands
    print("initial black count band -> n, median onset")
    for lo in range(0, 50, 10):
        v = sorted(r["onset"] for r in rows if r["onset"] and lo <= r["b0"] < lo + 10)
        if v: print(f"  {lo}-{lo+9}: {len(v)}, {v[len(v)//2]}")
    # mess at onset vs onset
    print("onset band -> n, median black at onset, median visited, black/visited")
    for lo, hi in [(0, 450), (450, 1000), (1000, 2000), (2000, 5000), (5000, 10000), (10000, 10**6)]:
        v = [r for r in rows if r["onset"] and lo <= r["onset"] < hi]
        if v:
            mb = sorted(r["black"] for r in v)[len(v) // 2]; mv = sorted(r["visited"] for r in v)[len(v) // 2]
            print(f"  [{lo},{hi}): {len(v)}, {mb}, {mv}, {mb/mv:.2f}")
    # hazard per new cell visited (exposure counted exactly), and a one-parameter model:
    # after the fewest cells any ant needed, a constant chance per new cell
    V = [r["visited"] for r in rows if r["onset"]]
    vhaz = []
    vedges = [int(round(10 ** (1.75 + 0.25 * i))) for i in range(8)]  # 56 ... 3162
    for lo, hi in zip(vedges, vedges[1:]):
        expo = sum(min(v, hi) - lo for v in V if v >= lo); ev = sum(lo <= v < hi for v in V)
        if expo:
            vhaz.append({"lo": lo, "hi": hi, "at_risk": sum(v >= lo for v in V), "events": ev,
                         "per100": round(100 * ev / expo, 4)})
            print(f"visited [{lo:>5},{hi:>5}) at risk {vhaz[-1]['at_risk']:4d} events {ev:4d} per 100 new cells {vhaz[-1]['per100']:.4f}")
    m = min(V); lam = len(V) / sum(v - m for v in V)
    eb, ev_, ed = mess_at([], 9976)
    print(f"model: nothing before {m} cells, then 1 in {1/lam:.0f} per new cell")
    for x in (463, ev_, 3000):
        print(f"  P(visited > {x}): model {math.exp(-lam*(x-m)):.3f}, actual {sum(v > x for v in V)/len(V):.3f}")
    print(f"empty grid at 9,976: {eb} black, {ev_} visited; slower in visited cells than "
          f"{sum(v < ev_ for v in V)/len(V):.1%} of the kept histories")
    # extras quoted on page 3: spread per band, growth of visited squares, empty grid's rank in steps,
    # and the hazard split by starting black count (is the fall a mix of fast and slow kinds?)
    R = [r for r in rows if r["onset"]]
    for lo in range(0, 50, 10):
        v = sorted(r["onset"] for r in R if lo <= r["b0"] < lo + 10)
        if v: print(f"  band {lo}-{lo+9}: fastest {v[0]}, slowest {v[-1]}")
    xs = [math.log(r["onset"]) for r in R]; ys = [math.log(r["visited"]) for r in R]
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    slope = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    print(f"visited squares grow as onset^{slope:.2f} (least squares on logs)")
    print(f"empty grid slower in steps than {sum(r['onset'] < 9976 for r in R)/len(R):.1%} of kept histories")
    def hz(vals, edges, unit):
        out = []
        for lo, hi in zip(edges, edges[1:]):
            expo = sum(min(v, hi) - lo for v in vals if v >= lo); ev = sum(lo <= v < hi for v in vals)
            out.append(round(unit * ev / expo, 2) if expo and sum(v >= lo for v in vals) >= 20 else None)
        return out
    split = {}
    for name, lo, hi in (("0-9", 0, 10), ("10-24", 10, 25), ("25+", 25, 999)):
        S = [r for r in R if lo <= r["b0"] < hi]
        split[name] = {"n": len(S), "steps": hz([r["onset"] for r in S], [316, 1000, 3162, 10000, 31623], 1000),
                       "squares": hz([r["visited"] for r in S], [100, 316, 1000, 3162], 100)}
        print(f"  start black {name} ({len(S)}): per 1000 steps {split[name]['steps']}; per 100 squares {split[name]['squares']}")
    json.dump({"split": split, "vhazard": vhaz, "model_min": m, "model_rate": lam, "empty_mess": [eb, ev_, round(ed, 1)],
               "seed": SEED + OFF, "per": PER, "dens": DENS, "n_starts": len(starts), "n_histories": len(reps),
               "in_empty_family": in_empty, "hazard": haz, "rows": rows}, open(OUT, "w"))
