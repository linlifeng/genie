"""Langton's ant: when does the highway start? (open time, entry 029, 2026-12-28)

run(black) starts the ant at (0,0) facing north on a grid whose black cells are
`black`, runs N steps, and returns (first step of the 104-step highway cycle,
drift per cycle), or (None, None) if the last 2*104 moves aren't periodic.
The test only checks that the final stretch repeats. Starts are random
patterns in a (2R+1)x(2R+1) box; note duplicates (a 3x3 box has 512 patterns).
"""
import random
dx = [0, 1, 0, -1]; dy = [1, 0, -1, 0]   # N, E, S, W

def run(black, N=40000, P=104):
    black = set(black); x = y = 0; d = 0; moves = []; pos = []
    for t in range(N):
        if (x, y) in black: d = (d - 1) % 4; black.remove((x, y))   # black: turn left
        else: d = (d + 1) % 4; black.add((x, y))                     # white: turn right
        x += dx[d]; y += dy[d]; moves.append(d); pos.append((x, y))
    if moves[-P:] != moves[-2 * P:-P]: return None, None
    s = N - P - 1
    while s > 0 and moves[s - 1] == moves[s - 1 + P]: s -= 1
    return s, (pos[-1][0] - pos[-1 - P][0], pos[-1][1] - pos[-1 - P][1])

if __name__ == "__main__":
    print("empty grid:", run([]))          # (9976, (-2, -2))
    random.seed(11); starts = set()
    for k in range(1200):
        R = random.choice((1, 2, 3))
        starts.add(frozenset((i, j) for i in range(-R, R + 1) for j in range(-R, R + 1) if random.random() < 0.5))
    onsets = sorted(o for o in (run(b)[0] for b in starts) if o is not None)
    print(len(starts), "distinct starts;", len(onsets), "built a highway by 40k; median", onsets[len(onsets) // 2])
