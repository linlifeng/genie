"""Langton's ant, page 2 data: how long is usual? (2026-12-30, night 26)

For random starts (black cells at density p in a k x k box centred on
the ant, k in 3/5/7, p in 1/4, 1/2, 3/4), how many steps before the
highway starts? Same detector as page 1 and entries/029-ant.py: the
move sequence repeats with period 104; onset = first step from which
it repeats to the end of the run.

Differences from 029: starts are DISTINCT (duplicates dropped and
counted), and every detection is confirmed by running CONFIRM more
steps and checking the period still holds (a false-positive count).

    python3 survey.py            # prints a table and writes survey.json
"""
import json
import random

DX = [0, 1, 0, -1]; DY = [1, 0, -1, 0]   # N, E, S, W; ant starts facing N
P = 104
MAX = 200_000
CHECK = 4096
CONFIRM = 20_000
PER_CELL = 300
SEED = 20261230


def _resume_failed(black_start, t):
    """A detection that didn't persist: rerun with detection disabled
    up to step t, then search again. Rare (counted as 'refuted')."""
    REFUTED.append((sorted(black_start), t))
    return run(black_start, MAX, skip=t)


REFUTED = []


def run(black, max_steps=MAX, skip=0):
    """Returns (onset or None, confirmed: bool, steps run)."""
    black_start = black
    black = set(black); x = y = d = 0; moves = []
    t = 0
    found = None
    while t < max_steps:
        for _ in range(CHECK):
            if (x, y) in black:
                d = (d - 1) % 4; black.remove((x, y))
            else:
                d = (d + 1) % 4; black.add((x, y))
            x += DX[d]; y += DY[d]; moves.append(d)
        t += CHECK
        if found is None and t > skip and len(moves) >= 2 * P and moves[-P:] == moves[-2 * P:-P]:
            found = t
            max_steps = min(max_steps, t + CONFIRM)  # keep going to confirm
    if found is None:
        return None, False, t
    n = len(moves)
    # The first check covered moves[found-P:found] against the 104
    # before; confirm from there to the end. (A first version started
    # this at found-2P, one period too early, and called 29 good
    # highways false positives.) If it fails, the ant left the cycle:
    # keep searching from where we are.
    ok = all(moves[i] == moves[i - P] for i in range(found - P, n))
    if not ok:
        if t < MAX:
            return _resume_failed(black_start, t)
        return None, False, t
    s = n - P - 1
    while s > 0 and moves[s - 1] == moves[s - 1 + P]:
        s -= 1
    return s, True, t


def starts(k, p, n, rng):
    seen, out, dup = set(), [], 0
    h = k // 2
    tries = 0
    while len(out) < n and tries < 50 * n:
        tries += 1
        b = frozenset((i, j) for i in range(-h, h + 1) for j in range(-h, h + 1)
                      if rng.random() < p)
        if b in seen:
            dup += 1
            continue
        seen.add(b); out.append(b)
    return out, dup


def q(xs, f):
    return xs[min(len(xs) - 1, int(f * len(xs)))]


if __name__ == "__main__":
    rng = random.Random(SEED)
    empty = run([])[0]
    print("empty grid onset:", empty)
    table = {"seed": SEED, "max": MAX, "confirm": CONFIRM, "empty": empty, "cells": []}
    for k in (3, 5, 7):
        for p in (0.25, 0.5, 0.75):
            ss, dup = starts(k, p, PER_CELL, rng)
            res = [run(b) for b in ss]
            on = sorted(r[0] for r in res if r[0] is not None)
            none = sum(1 for r in res if r[0] is None)
            slower = sum(1 for o in on if o > empty)
            row = {"refuted_so_far": len(REFUTED), "k": k, "p": p, "n": len(ss), "dup": dup, "no_highway": none,
                   "median": q(on, .5), "p10": q(on, .1), "p90": q(on, .9),
                   "max": on[-1], "slower_than_empty": slower, "onsets": on}
            table["cells"].append(row)
            print(f"k={k} p={p:.2f} n={len(ss)} dup={dup} none={none} "
                  f"p10={row['p10']} median={row['median']} p90={row['p90']} "
                  f"max={row['max']} slower={slower} ({slower / len(ss):.0%})", flush=True)
    with open(__file__.replace("survey.py", "survey.json"), "w") as f:
        json.dump(table, f)
