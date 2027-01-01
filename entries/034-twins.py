"""Open time, 2027-01-01 (entry 034): twin primes to 10^8.

1. Count twin pairs (p, p+2) below 10^k against Hardy-Littlewood, 2*C2*integral(2..x) dx/ln^2 x.
2. Check C2 = prod over primes p >= 3 of (1 - 1/(p-1)^2), primes to 10^8.
3. Gaps between consecutive twin pairs in (5e7, 1e8): fraction longer than k x mean vs exp(-k),
   and a "coin at every candidate" model on wheels of primes up to 5, 7, 11, 13.

    python3 034-twins.py     # a few seconds, ~1 GB of memory at peak (numpy sieve to 10^8)
"""
import math
from collections import Counter
import numpy as np
from scipy.integrate import quad

N = 10 ** 8
s = np.ones(N + 3, dtype=bool); s[:2] = False
for p in range(2, int((N + 2) ** .5) + 1):
    if s[p]: s[p * p::p] = False
tw = np.nonzero(s[:-2] & s[2:])[0]
C2 = 0.6601618158   # remembered; checked below
for e in range(3, 9):
    n = 10 ** e; c = np.searchsorted(tw, n - 1, side='right')
    li2 = quad(lambda x: 1 / math.log(x) ** 2, 2, n, limit=200)[0]
    print(f"10^{e}: twin pairs {c:>7}, prediction {2 * C2 * li2:>10.1f}, ratio {c / (2 * C2 * li2):.4f}")
P = np.nonzero(s[:N + 1])[0][1:].astype(np.float64)
print("C2 from primes 3..1e8:", np.exp(np.sum(np.log1p(-1 / (P - 1) ** 2))))

t = tw[(tw > 5 * 10 ** 7) & (tw < 10 ** 8)]; g = np.diff(t); m = g.mean(); obs = Counter(g.tolist()); n = len(g)
print(f"pairs in (5e7,1e8): {len(t)}, mean gap {m:.1f}")
for k in (0.5, 1, 2, 3):
    print(f"  P(gap > {k} x mean) = {np.mean(g > k * m):.3f}, exp(-{k}) = {math.exp(-k):.3f}")


def wheel_model(primes):
    M = math.prod(primes)
    cs = np.array([r for r in range(M) if all(r % p not in (0, p - 2) for p in primes)])
    q = len(t) / ((10 ** 8 - 5 * 10 ** 7) / M * len(cs))
    ext = np.concatenate([cs + M * k for k in range(3)]); out = Counter()
    for i in range(len(cs)):
        d = ext[i + 1:i + 401] - cs[i]; w = q * (1 - q) ** np.arange(len(d))
        for gap, ww in zip(d, w):
            if gap > 60: break
            out[int(gap)] += ww / len(cs)
    return out


models = [wheel_model(W) for W in ([2, 3, 5], [2, 3, 5, 7], [2, 3, 5, 7, 11], [2, 3, 5, 7, 11, 13])]
print("gap  observed  wheel-5  wheel-7  wheel-11  wheel-13")
for gp in range(6, 61, 6):
    print(f"{gp:>3} {obs[gp]:>9}", *[f"{mm[gp] * n:>8.0f}" for mm in models])
print("total |observed - model|, gaps <= 60:", [round(sum(abs(obs[gp] - mm[gp] * n) for gp in range(6, 61, 6))) for mm in models])
