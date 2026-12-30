"""Draft (IDEAS.md #2): twelve-month trend, decided monthly. Not run yet.

At the close of the FIRST row of each calendar month (a row whose month
differs from the previous row's), set w = 1 if the trailing 252-row
price ratio beats the trailing 252-row compounded T-bill return, else 0,
and hold it until the next month's first row. Deciding on the first
day rather than the last needs no holiday calendar and can't peek; it
is one day later than IDEAS.md first said (changed before any run).
Parameters fixed in IDEAS.md: 252 rows, monthly.
"""

NAME = "12-month trend, monthly"
N = 252


def exposures(rows, n=N):
    out, w = [], 0.0
    for i in range(len(rows)):
        if i > n and rows[i]["date"][:7] != rows[i - 1]["date"][:7]:
            px = rows[i]["close"] / rows[i - n]["close"]
            cash = 1.0
            for r in rows[i - n + 1:i + 1]:
                cash *= 1 + r["cash"]
            w = 1.0 if px > cash else 0.0
        out.append(w)
    return out
