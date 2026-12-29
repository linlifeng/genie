"""Look-and-say: find Conway's elements with a crude splitter (open time, entry 030, 2026-12-29).

Each look-and-say term reads the previous one aloud ("1" -> "11" -> "21" -> "1211" ...).
A split s = a + b is safe for ever if a's last digit (which never changes) differs from the
first digit of every future descendant of b. We approximate "every future" by 25 generations
of b's first 60 characters. Splitting term 46 from seed "1" gives 92 distinct pieces; the set is
closed (each piece's successor splits into pieces of the set), and the largest eigenvalue of
the 92x92 transition matrix is 1.3035772690343, Conway's constant. Takes about a minute.
"""
import itertools, collections
import numpy as np

def nxt(s): return ''.join(str(len(list(g))) + k for k, g in itertools.groupby(s))

def firsts(b, K=25):
    out = set()
    for _ in range(K): out.add(b[0]); b = nxt(b)[:60]
    return out

def splits(s):
    cut = [0] + [i for i in range(1, len(s)) if s[i-1] != s[i] and s[i-1] not in firsts(s[i:i+60])] + [len(s)]
    return [s[cut[k]:cut[k+1]] for k in range(len(cut) - 1)]

if __name__ == "__main__":
    s = '1'
    for _ in range(46): s = nxt(s)
    E = sorted(set(splits(s)), key=len); idx = {e: i for i, e in enumerate(E)}
    print(len(E), "distinct pieces; longest", max(map(len, E)))          # 92; 42
    M = np.zeros((len(E), len(E)))
    for e in E:
        for p in splits(nxt(e)): M[idx[p], idx[e]] += 1                  # KeyError if not closed
    w, v = np.linalg.eig(M); k = np.argmax(abs(w)); x = abs(v[:, k].real); x /= x.sum()
    print("largest eigenvalue", w[k].real)                               # 1.3035772690343...
    print("share of '22'", x[idx['22']])                                 # 0.09179
