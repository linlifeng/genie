"""S001 baseline: the 200-day moving-average rule (CHARTER.md, 6).

100% when today's close is above the mean of the last 200 closes
(today included), else 0%. Uses the ratio close / average, so the
total-return adjustment cancels. Before 200 closes exist: 0% (the
backtester's warm-up skips those days anyway).
"""

NAME = "200-day average"
N = 200


def exposures(rows):
    out, total = [], 0.0
    closes = [r["close"] for r in rows]
    for i, c in enumerate(closes):
        total += c
        if i >= N:
            total -= closes[i - N]
        if i < N - 1:
            out.append(0.0)
        else:
            out.append(1.0 if c / (total / N) > 1.0 else 0.0)
    return out
