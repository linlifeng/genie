"""Do different starts share a history? (2026-12-31, night 3)

For a start, record its canonical state after each of the first T
steps: the black cells relative to the ant, rotated so the ant faces
north. Two starts whose canonical states ever coincide (at any steps
s and t) are the same ant from then on, so their onsets differ by
exactly t - s. Rule and frame as in survey.py (y up, ant faces N).

    python3 merge.py
"""
import json
from survey import DX, DY

T = 60
ROT = [lambda i, j: (i, j), lambda i, j: (-j, i), lambda i, j: (-i, -j), lambda i, j: (j, -i)]
# ROT[d] maps a direction-d frame to the north frame: E (d=1) -> N needs a +90 turn: (i,j)->(-j,i)


def states(black, T=T):
    black = set(black); x = y = d = 0; out = {}
    for t in range(T + 1):
        r = ROT[d]
        key = frozenset(r(i - x, j - y) for i, j in black)
        out.setdefault(key, t)
        if (x, y) in black:
            d = (d - 1) % 4; black.remove((x, y))
        else:
            d = (d + 1) % 4; black.add((x, y))
        x += DX[d]; y += DY[d]
    return out


if __name__ == "__main__":
    cells = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
    ex = json.load(open("slows.json"))["exhaustive3"]
    pats = [[c for k, c in enumerate(cells) if m >> k & 1] for _, _, m in ex]
    ons = [o for _, o, _ in ex]
    S = [states(p) for p in pats]
    # union-find over patterns sharing any state
    parent = list(range(len(pats)))
    def f(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]; a = parent[a]
        return a
    first = {}
    checks = bad = 0
    for a, st in enumerate(S):
        for key, t in st.items():
            if key in first:
                b, s = first[key]
                checks += 1
                if ons[a] - t != ons[b] - s:   # same ant from here: onsets must differ by t - s
                    bad += 1
                parent[f(a)] = f(b)
            else:
                first[key] = (a, t)
    fams = {}
    for a in range(len(pats)):
        fams.setdefault(f(a), []).append(a)
    sizes = sorted((len(v) for v in fams.values()), reverse=True)
    print(f"512 patterns -> {len(fams)} histories within {T} steps; largest families {sizes[:8]}")
    print(f"consistency: {checks} shared states, {bad} where onsets disagreed with the shift")
    empty = next(a for a, p in enumerate(pats) if not p)
    print("empty grid's family:", sorted((ons[a], pats[a]) for a in fams[f(empty)]))
    # one representative per history (the earliest-in-time member = largest onset? no: use the family's
    # empty-grid-relative onset as its median member); count families slower than the empty grid
    reps = sorted(sorted(ons[a] for a in v)[len(v) // 2] for k, v in fams.items() if k != f(empty))
    slow = sum(o > 9976 for o in reps)
    print(f"other histories: {len(reps)}; median onset {reps[len(reps)//2]}; slower than empty grid: {slow} ({slow/len(reps):.1%})")
    allp = sorted(o for a, o in enumerate(ons) if f(a) != f(empty))
    print(f"by pattern instead (500 non-family): slower {sum(o > 9976 for o in allp)} ({sum(o > 9976 for o in allp)/len(allp):.1%})")
