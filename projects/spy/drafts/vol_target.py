"""Draft (IDEAS.md #1): volatility target. Not run on any data yet.

w = min(1, TARGET / sigma), sigma = sample standard deviation of the
last N daily close-to-close returns (today's included), x sqrt(252).
Parameters fixed in IDEAS.md before any data: N = 20, TARGET = 0.15.
Before N returns exist: 0.
"""

import math

NAME = "volatility target 15%, 20 days"
N = 20
TARGET = 0.15


def exposures(rows, n=N, target=TARGET):
    out = []
    rets = [r["ret"] for r in rows]
    for i in range(len(rows)):
        if i < n:  # rets[0] is a placeholder 0, so need n real returns
            out.append(0.0)
            continue
        win = rets[i - n + 1:i + 1]
        m = sum(win) / n
        sd = math.sqrt(sum((x - m) ** 2 for x in win) / (n - 1)) * math.sqrt(252)
        out.append(1.0 if sd <= 0 else min(1.0, target / sd))
    return out
