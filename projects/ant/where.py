"""Where does the highway start? (2027-01-01, night 4)

Page 3's guess: the highway can only start where the ant is breaking new
ground, at the edge of its mess. Direct test on the ants hazard.py kept:
at the onset step, how far is the ant from the centre of the squares it
has visited, as a fraction of the farthest visited square? Compare with
the same measure at a uniformly random earlier step of the same ant
(the ant's usual position while wandering). All kept ants. Also: how many of the
ant's 8 neighbouring squares are still unvisited.

    python3 where.py     # needs hazard.json (run hazard.py first)
"""
import json, math, random
from survey import DX, DY, SEED


def snapshot(black, t):
    black = set(black); x = y = d = 0; seen = {(0, 0)}
    for _ in range(t):
        if (x, y) in black:
            d = (d - 1) % 4; black.remove((x, y))
        else:
            d = (d + 1) % 4; black.add((x, y))
        x += DX[d]; y += DY[d]; seen.add((x, y))
    cx = sum(i for i, _ in seen) / len(seen); cy = sum(j for _, j in seen) / len(seen)
    rmax = max(math.hypot(i - cx, j - cy) for i, j in seen)
    rel = math.hypot(x - cx, y - cy) / rmax if rmax else 0
    fresh = sum((x + a, y + b) not in seen for a in (-1, 0, 1) for b in (-1, 0, 1) if a or b)
    return rel, fresh


if __name__ == "__main__":
    d = json.load(open("hazard.json"))
    rows = [r for r in d["rows"] if r["onset"]]
    pick = random.Random(7)
    at_on, at_rand, fr_on, fr_rand = [], [], [], []
    for r in rows:
        b = [tuple(c) for c in r["cells"]]
        rel, fr = snapshot(b, r["onset"]); at_on.append(rel); fr_on.append(fr)
        t = pick.randrange(60, r["onset"])
        rel, fr = snapshot(b, t); at_rand.append(rel); fr_rand.append(fr)
    def q(v):
        v = sorted(v); return [round(v[int(f * (len(v) - 1))], 2) for f in (.1, .25, .5, .75, .9)]
    print(f"{len(at_on)} ants")
    print("distance from centre / farthest visited, deciles 10/25/50/75/90")
    print("  at onset     ", q(at_on))
    print("  random step  ", q(at_rand))
    print("unvisited neighbours (of 8): mean at onset %.2f, at random step %.2f" % (sum(fr_on) / len(fr_on), sum(fr_rand) / len(fr_rand)))
    print("share with >=1 unvisited neighbour: onset %.2f, random %.2f" % (sum(f > 0 for f in fr_on) / len(fr_on), sum(f > 0 for f in fr_rand) / len(fr_rand)))
    print("empty grid at onset:", snapshot([], 9976))

    # after the onset: how many steps until the highway first reaches a square never visited before?
    def tunnel(black, t0, extra=5000):
        black = set(black); x = y = d = 0; seen = {(0, 0)}
        for t in range(t0 + extra):
            if (x, y) in black:
                d = (d - 1) % 4; black.remove((x, y))
            else:
                d = (d + 1) % 4; black.add((x, y))
            x += DX[d]; y += DY[d]
            if (x, y) not in seen:
                if t + 1 > t0:
                    return t + 1 - t0
                seen.add((x, y))
        return None
    tn = sorted(tunnel([tuple(c) for c in r["cells"]], r["onset"]) or 10**9 for r in rows)
    print("steps from onset to the highway's first new square, deciles 10/25/50/75/90:",
          [tn[int(f * (len(tn) - 1))] for f in (.1, .25, .5, .75, .9)])
    print("empty grid:", tunnel([], 9976))

    # distance (squares, king's moves) from the ant to the nearest never-visited square
    def gap(black, t):
        black = set(black); x = y = d = 0; seen = {(0, 0)}
        for _ in range(t):
            if (x, y) in black:
                d = (d - 1) % 4; black.remove((x, y))
            else:
                d = (d + 1) % 4; black.add((x, y))
            x += DX[d]; y += DY[d]; seen.add((x, y))
        r = 1
        while all((x + a, y + b) in seen for a in range(-r, r + 1) for b in range(-r, r + 1) if max(abs(a), abs(b)) == r):
            r += 1
        return r
    pick = random.Random(8)
    g_on, g_rand = [], []
    for r in rows:
        b = [tuple(c) for c in r["cells"]]
        g_on.append(gap(b, r["onset"])); g_rand.append(gap(b, pick.randrange(60, r["onset"])))
    from collections import Counter
    print("distance to nearest unvisited square at onset:", sorted(Counter(g_on).items()))
    print("                          at a random step:   ", sorted(Counter(g_rand).items()))
    print("empty grid at onset:", gap([], 9976))

    # is "about three squares in" the highway's own shape? Compare the gap at onset with the gap at the
    # same point of the 104-step cycle 40 periods later, when the highway is out on open ground.
    same = 0
    for r in rows:
        b = [tuple(c) for c in r["cells"]]
        same += gap(b, r["onset"]) == gap(b, r["onset"] + 104 * 40)
    print(f"gap at onset equals gap at the same phase 40 periods later: {same} of {len(rows)} ({same/len(rows):.0%})")
    print("empty grid, same phase 40 periods later:", gap([], 9976 + 104 * 40),
          "; over one mature period:", sorted(Counter(gap([], 9976 + 104 * 40 + k) for k in range(104)).items()))
