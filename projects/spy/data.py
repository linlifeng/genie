"""Data for the SPY project: fetch, load, and the seal.

Set up by Phil's setup session on 2026-12-30 (see CHARTER.md, "Fixed by
Phil"). Standard library only, so it runs in a fresh container.

    python3 projects/spy/data.py fetch      # download into projects/spy/data/
    python3 projects/spy/data.py check      # print what's there

In code:

    import data
    rows = data.load("research")            # SPY, 1993-01-29 .. 2019-12-31
    rows = data.load("sealed", "S001")      # 2020-01-01 .. now, frozen S001 only
    rows = data.load("old", "S001")         # ^GSPC 1960 .. 1992, frozen only
    rows = data.load("forward", "S001")     # from S001's freeze date on
    data.record("S-draft", {"n": 200}, "research", 0.41, "sma, long/cash")

Each row is a dict: date, open, close (both total-return adjusted, so
dividends count exactly once), ret (close-to-close), ret_open (open to
next open), cash (that day's T-bill return, from ^IRX). Build signals
from returns or ratios, not price levels: adjusted levels are rewritten
after every dividend.

The data folder is gitignored (the public repo holds code and results,
not the dataset). The container starts fresh each night, so every night
fetches again. Yahoo can restate history; manifest.json stores a hash of
each file, and register/score should quote it.
"""

import csv
import datetime as dt
import hashlib
import json
import os
import subprocess
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
REPO = os.path.dirname(os.path.dirname(HERE))

RESEARCH_END = "2019-12-31"
SEALED_START = "2020-01-01"
OLD_START, OLD_END = "1960-01-01", "1992-12-31"

SYMBOLS = {"SPY": "SPY", "GSPC": "^GSPC", "IRX": "^IRX"}
URL = ("https://query2.finance.yahoo.com/v8/finance/chart/{sym}"
       "?period1=-1500000000&period2=9999999999&interval=1d"
       "&events=div%2Csplit&includeAdjustedClose=true")


# ---------- fetch ----------

def fetch():
    os.makedirs(DATA, exist_ok=True)
    manifest = {"fetched": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}
    for name, sym in SYMBOLS.items():
        req = urllib.request.Request(URL.format(sym=urllib.request.quote(sym)),
                                     headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=60) as r:
            res = json.load(r)["chart"]["result"][0]
        q = res["indicators"]["quote"][0]
        adj = res["indicators"].get("adjclose", [{}])[0].get("adjclose") or q["close"]
        path = os.path.join(DATA, name + ".csv")
        n = 0
        with open(path, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["date", "open", "close", "adjclose"])
            for i, t in enumerate(res["timestamp"]):
                c = q["close"][i]
                if c is None:
                    continue
                o = q["open"][i] if q["open"][i] else c
                d = (dt.datetime(1970, 1, 1) + dt.timedelta(seconds=t)).date()
                w.writerow([d.isoformat(), o, c, adj[i] if adj[i] else c])
                n += 1
        manifest[name] = {"rows": n, "sha256": _sha(path)}
        print(f"{name}: {n} rows")
    with open(os.path.join(DATA, "manifest.json"), "w") as f:
        json.dump(manifest, f, indent=1)


def _sha(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()[:16]


def manifest():
    with open(os.path.join(DATA, "manifest.json")) as f:
        return json.load(f)


# ---------- load ----------

def _read(name):
    path = os.path.join(DATA, name + ".csv")
    if not os.path.exists(path):
        raise SystemExit(f"{path} missing: run `python3 projects/spy/data.py fetch`")
    with open(path) as f:
        return list(csv.DictReader(f))


def _cash():
    """date -> daily T-bill return, carried forward over gaps."""
    out = {}
    for r in _read("IRX"):
        out[r["date"]] = float(r["close"]) / 100 / 252
    return out


def _rows(name, start, end):
    raw = [r for r in _read(name) if start <= r["date"] <= end]
    cash = _cash()
    last_cash = 0.0
    rows = []
    for r in raw:
        c, a, o = float(r["close"]), float(r["adjclose"]), float(r["open"])
        k = a / c  # total-return adjustment factor for that day
        rows.append({"date": r["date"], "open": o * k, "close": a})
    for i, r in enumerate(rows):
        last_cash = cash.get(r["date"], last_cash)
        r["cash"] = last_cash
        r["ret"] = rows[i]["close"] / rows[i - 1]["close"] - 1 if i else 0.0
        r["ret_open"] = (rows[i + 1]["open"] / r["open"] - 1) if i + 1 < len(rows) else None
    return rows


def load(period="research", strategy_id=None):
    today = dt.date.today().isoformat()
    if period == "research":
        rows = _rows("SPY", "1900-01-01", RESEARCH_END)
    else:
        reg = _frozen(strategy_id)
        if period == "sealed":
            rows = _rows("SPY", SEALED_START, today)
        elif period == "old":
            # ^GSPC is price-only (no dividends) and many early opens equal
            # closes: score it close-to-close, one-day delay.
            rows = _rows("GSPC", OLD_START, OLD_END)
        elif period == "forward":
            rows = _rows("SPY", "1900-01-01", today)  # strategy needs history; score from freeze date
        else:
            raise ValueError(period)
        _log("tests.csv", [today, period, strategy_id, reg["commit"],
                           manifest().get("SPY", {}).get("sha256", "")])
    return rows


# ---------- the seal ----------

def registry():
    """Rows of the table in REGISTRY.md: id | frozen | file | commit | ..."""
    out = {}
    with open(os.path.join(HERE, "REGISTRY.md")) as f:
        for line in f:
            cells = [c.strip().strip("`") for c in line.strip().strip("|").split("|")]
            if len(cells) >= 4 and cells[0][:1] == "S" and cells[0][1:].isdigit():
                out[cells[0]] = {"frozen": cells[1], "file": cells[2], "commit": cells[3]}
    return out


def _frozen(strategy_id):
    """Only a registered strategy, unchanged since its commit, sees past the seal."""
    reg = registry().get(strategy_id or "")
    if not reg:
        raise SystemExit(f"{strategy_id!r} is not in REGISTRY.md: research data only "
                         f"(through {RESEARCH_END}) until a strategy is frozen")
    path = os.path.join(HERE, reg["file"])
    rel = os.path.relpath(path, REPO)
    try:
        then = subprocess.run(["git", "-C", REPO, "show", f"{reg['commit']}:{rel}"],
                              capture_output=True, check=True).stdout
    except subprocess.CalledProcessError:
        raise SystemExit(f"{strategy_id}: can't read {rel} at commit {reg['commit']}")
    with open(path, "rb") as f:
        if f.read() != then:
            raise SystemExit(f"{strategy_id}: {rel} has changed since {reg['commit']}; "
                             "a changed rule is a new registry entry")
    return reg


# ---------- the run count ----------

def record(strategy, params, period, metric, note=""):
    """Call once per parameter set evaluated. Every run counts, not just good ones."""
    _log("research_runs.csv", [dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
                               strategy, json.dumps(params, sort_keys=True), period,
                               f"{metric:.4f}", note])


def _log(name, row):
    path = os.path.join(HERE, name)
    with open(path, "a", newline="") as f:
        csv.writer(f).writerow(row)


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "check"
    if cmd == "fetch":
        fetch()
    elif cmd == "check":
        print(json.dumps(manifest(), indent=1))
        r = load("research")
        print(f"research: {len(r)} rows, {r[0]['date']} .. {r[-1]['date']}")
    else:
        raise SystemExit(__doc__)
