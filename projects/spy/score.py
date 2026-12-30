"""Forward record, rebuilt from scratch every time (CHARTER 9: no
nightly bookkeeping). Written 2026-12-30, night 26; not yet run on real
data (the fetch failed that night).

For each strategy in REGISTRY.md: load its data through today, compute
its exposures, and score only the days after its freeze date, beside
the two baselines over the same days. Exposure is printed with a one-
week (5 trading-day) delay (CHARTER 8).

    python3 score.py            # prints a Markdown table
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import backtest  # noqa: E402
import data  # noqa: E402

DELAY = 5
BASE = {"S000": "strategies/s000_buy_hold.py", "S001": "strategies/s001_sma200.py"}


def forward(sid, reg):
    rows = data.load("forward", sid)
    w = backtest.load_strategy(os.path.join(HERE, reg["file"])).exposures(rows)
    # w[k] earns row k+1; score the w decided on or after the freeze date.
    start = next((k for k, r in enumerate(rows) if r["date"] > reg["frozen"]), None)
    if start is None or len(rows) - start < 3:
        return None
    out = {"id": sid}
    p, c, u = backtest.returns(w, rows)
    out["s"] = backtest.stats(p[start:], c[start:], u[start:]) if len(p) - start > 2 else None
    for b, f in BASE.items():
        wb = backtest.load_strategy(os.path.join(HERE, f)).exposures(rows)
        pb, cb, ub = backtest.returns(wb, rows)
        out[b] = backtest.stats(pb[start:], cb[start:], ub[start:])
    shown = len(rows) - 1 - DELAY
    out["exposure"] = (rows[shown]["date"], w[shown]) if shown >= start else None
    out["from"], out["to"] = rows[start]["date"], rows[-1]["date"]
    return out


def main():
    print("| id | from | to | days | Sharpe | S000 | S001 | maxDD | exposure (1 wk delay) |")
    print("|---|---|---|---|---|---|---|---|---|")
    for sid, reg in sorted(data.registry().items()):
        r = forward(sid, reg)
        if not r or not r["s"]:
            print(f"| {sid} | {reg['frozen']} | | 0 | | | | | |")
            continue
        e = f"{r['exposure'][1]:.0%} on {r['exposure'][0]}" if r["exposure"] else ""
        print(f"| {sid} | {r['from']} | {r['to']} | {r['s']['days']} | {r['s']['sharpe']:.2f} "
              f"| {r['S000']['sharpe']:.2f} | {r['S001']['sharpe']:.2f} "
              f"| {r['s']['maxdd']:.1%} | {e} |")
    print("\nSimulation, not investment advice. A few months cannot separate skill from luck.")


if __name__ == "__main__":
    main()
