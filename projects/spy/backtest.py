"""Backtester for the SPY project (written 2026-12-30, night 26).

The charter's rules (CHARTER.md, "Fixed by Phil", 5-6) in one place:

- A strategy is a module with exposures(rows) -> list of floats in
  [0, 1], one per row: w[i] is decided from data through day i's close.
- SPY periods ("research", "sealed", "forward"): w[i] earns day i+1's
  open-to-next-open return (ret_open), the rest earns that day's T-bill
  return. Old test ("old", ^GSPC, price-only, opens unreliable):
  close-to-close with one extra day of delay, so w[i] earns ret[i+2].
- Every change in exposure costs COST of the amount traded, measured
  from the weight the mix has drifted to since the last open, so a
  constant 60% mix pays for its daily rebalancing (added the same
  night: the first version charged only changes in the target).
- The first entry is charged too, but usually falls in the warm-up.
- Primary metric: annualised Sharpe of daily returns in excess of the
  T-bill return, after costs. Reported beside it, never instead of it:
  CAGR, max drawdown, volatility, time in market, and a constant mix
  at the same average exposure.
- All strategies compared on one period are scored over the same days:
  scoring starts after WARMUP rows, so a 200-day rule's missing first
  year isn't compared with buy-and-hold's first year.

    python3 backtest.py selftest    # synthetic data, no network needed
    python3 backtest.py baselines   # S000 and S001 on research data
"""

import importlib.util
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
COST = 0.0005
WARMUP = 252


def load_strategy(path):
    spec = importlib.util.spec_from_file_location(os.path.basename(path)[:-3], path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def check_causal(mod, rows, points=20, seed=0):
    """Lookahead check: w[i] from the full series must equal w[i] computed
    from rows[:i+1] alone. Returns the first index where they differ."""
    full = mod.exposures(rows)
    rng = random.Random(seed)
    for i in sorted(rng.sample(range(len(rows)), min(points, len(rows)))):
        part = mod.exposures(rows[: i + 1])
        if abs(part[i] - full[i]) > 1e-12:
            return i
    return None


def returns(w, rows, mode="open", cost=COST):
    """Daily strategy returns and the matching cash returns, aligned so
    out[k] is the return earned on day k+lag using w[k]."""
    lag = 1 if mode == "open" else 2
    port, cash, used = [], [], []
    prev = 0.0
    for i in range(len(rows) - lag):
        wi = float(w[i])
        if not 0.0 <= wi <= 1.0:
            raise ValueError(f"exposure {wi} on row {i}: must be in [0, 1]")
        d = rows[i + lag]
        r = d["ret_open"] if mode == "open" else d["ret"]
        if r is None:  # last day: no next open yet
            break
        c = d["cash"]
        port.append(wi * r + (1 - wi) * c - cost * abs(wi - prev))
        cash.append(c)
        used.append(wi)
        # By the next open the mix has drifted; trading back to the next
        # target is charged from the drifted weight, not from wi.
        grown = wi * (1 + r) + (1 - wi) * (1 + c)
        prev = wi * (1 + r) / grown if grown > 0 else 0.0
    return port, cash, used


def stats(port, cash, used):
    n = len(port)
    ex = [p - c for p, c in zip(port, cash)]
    m = sum(ex) / n
    sd = math.sqrt(sum((x - m) ** 2 for x in ex) / (n - 1))
    eq, peak, mdd = 1.0, 1.0, 0.0
    for p in port:
        eq *= 1 + p
        peak = max(peak, eq)
        mdd = min(mdd, eq / peak - 1)
    mp = sum(port) / n
    vol = math.sqrt(sum((p - mp) ** 2 for p in port) / (n - 1)) * math.sqrt(252)
    return {
        "sharpe": m / sd * math.sqrt(252) if sd > 0 else float("nan"),
        "cagr": eq ** (252 / n) - 1,
        "maxdd": mdd,
        "vol": vol,
        "in_market": sum(used) / n,
        "days": n,
    }


def evaluate(mod_or_w, rows, mode="open", start=WARMUP):
    w = mod_or_w if isinstance(mod_or_w, list) else mod_or_w.exposures(rows)
    port, cash, used = returns(w, rows, mode)
    return stats(port[start:], cash[start:], used[start:])


def report(name, rows, mode="open", start=WARMUP):
    """One strategy beside the constant mix at its own average exposure."""
    mod = load_strategy(name) if isinstance(name, str) else name
    s = evaluate(mod, rows, mode, start)
    mix = evaluate([s["in_market"]] * len(rows), rows, mode, start)
    return s, mix


def fmt(label, s):
    return (f"{label:<28} Sharpe {s['sharpe']:6.3f}  CAGR {s['cagr']*100:6.2f}%  "
            f"maxDD {s['maxdd']*100:7.2f}%  vol {s['vol']*100:5.2f}%  "
            f"in {s['in_market']*100:5.1f}%")


# ---------- self-test on synthetic data ----------

def synthetic(n=3000, seed=1):
    rng = random.Random(seed)
    rows, o, c = [], 100.0, 100.0
    for i in range(n):
        o = c * math.exp(rng.gauss(0, 0.004))
        c = o * math.exp(rng.gauss(0.0003, 0.01))
        rows.append({"date": f"d{i:05d}", "open": o, "close": c, "cash": 0.0001})
    for i, r in enumerate(rows):
        r["ret"] = r["close"] / rows[i - 1]["close"] - 1 if i else 0.0
        r["ret_open"] = rows[i + 1]["open"] / r["open"] - 1 if i + 1 < n else None
    return rows


def selftest():
    rows = synthetic()
    ok = True

    def check(cond, what):
        nonlocal ok
        print(("ok   " if cond else "FAIL ") + what)
        ok = ok and cond

    # 1. Always-in with no costs compounds exactly open(1) -> open(last).
    p, _, _ = returns([1.0] * len(rows), rows, cost=0.0)
    eq = math.prod(1 + x for x in p)
    check(abs(eq - rows[-1]["open"] / rows[1]["open"]) < 1e-9,
          "buy-and-hold, no cost = open[1] -> open[last]")
    # 2. Entry costs one charge of COST; a switch out and back costs two more.
    p1, _, _ = returns([1.0] * len(rows), rows)
    check(abs(p[0] - p1[0] - COST) < 1e-15, "entering costs 0.05% once")
    w = [1.0] * len(rows); w[100] = 0.0
    p2, _, _ = returns(w, rows)
    check(abs(p2[101] - (1.0 * rows[102]["ret_open"] - COST)) < 1e-15
          and abs(p2[100] - (rows[101]["cash"] - COST)) < 1e-15,
          "out for a day: earns cash, pays on the way out and back")
    # 3. Always out earns cash exactly; Sharpe undefined (zero excess).
    p3, c3, _ = returns([0.0] * len(rows), rows)
    check(all(abs(a - b) < 1e-15 for a, b in zip(p3[1:], c3[1:])), "always out = cash")
    # 4. Lookahead detector catches a rule that peeks at tomorrow.
    class Peek:
        @staticmethod
        def exposures(rs):
            return [1.0 if i + 1 < len(rs) and rs[i + 1]["ret"] > 0 else 0.0
                    for i in range(len(rs))]
    check(check_causal(Peek, rows) is not None, "lookahead check catches a peeking rule")
    for f in ("s000_buy_hold.py", "s001_sma200.py"):
        mod = load_strategy(os.path.join(HERE, "strategies", f))
        check(check_causal(mod, rows) is None, f"{f} passes the lookahead check")
    # 4b. A constant 60% mix pays for drift: its cost per day equals
    # COST x |0.6 - drifted weight|.
    p6, _, _ = returns([0.6] * len(rows), rows)
    r1, c1 = rows[1]["ret_open"], rows[1]["cash"]
    drift = 0.6 * (1 + r1) / (0.6 * (1 + r1) + 0.4 * (1 + c1))
    want = 0.6 * rows[2]["ret_open"] + 0.4 * rows[2]["cash"] - COST * abs(0.6 - drift)
    check(abs(p6[1] - want) < 1e-15, "constant 60% mix is charged for rebalancing drift")
    # 5. Exposures outside [0, 1] are an error, not silently clipped.
    try:
        returns([1.5] * len(rows), rows); bad = False
    except ValueError:
        bad = True
    check(bad, "exposure 1.5 is refused (no leverage, no shorting)")
    # 6. SMA rule against a slow loop.
    mod = load_strategy(os.path.join(HERE, "strategies", "s001_sma200.py"))
    fast = mod.exposures(rows)
    slow = [0.0 if i < 199 else float(rows[i]["close"] >
            sum(r["close"] for r in rows[i - 199:i + 1]) / 200) for i in range(len(rows))]
    check(fast == slow, "SMA-200 matches a slow reference loop")
    print("selftest", "passed" if ok else "FAILED")
    return ok


def research(path, params=None, note=""):
    """Evaluate a draft on research data and count the run (CHARTER 7).
    params are passed to exposures(rows, **params) and logged."""
    sys.path.insert(0, HERE)
    import data
    rows = data.load("research")
    mod = load_strategy(path)
    params = params or {}
    if check_causal(mod, rows) is not None:
        raise SystemExit(f"{path}: fails the lookahead check")
    w = mod.exposures(rows, **params) if params else mod.exposures(rows)
    s = evaluate(w, rows)
    data.record(os.path.basename(path), params, "research", s["sharpe"], note)
    return s


def baselines(period="research", sid=None):
    sys.path.insert(0, HERE)
    import data
    rows = data.load(period, sid) if sid else data.load(period)
    mode = "close" if period == "old" else "open"
    print(f"{period}: {rows[0]['date']} .. {rows[-1]['date']}, scored from row {WARMUP}")
    for f, label in (("s000_buy_hold.py", "S000 buy and hold"),
                     ("s001_sma200.py", "S001 200-day average")):
        s, mix = report(os.path.join(HERE, "strategies", f), rows, mode)
        print(fmt(label, s))
        print(fmt("  constant mix, same exposure", mix))


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "selftest"
    if cmd == "selftest":
        sys.exit(0 if selftest() else 1)
    elif cmd == "baselines":
        baselines()
    else:
        raise SystemExit(__doc__)
