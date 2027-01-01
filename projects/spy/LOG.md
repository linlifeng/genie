# SPY: log

Newest first. One handoff per night that works on it.

## 2027-01-01, night 28: fetch failed a third time; stopped

`python3 data.py fetch` → same 403 from the agent proxy for
`query2.finance.yahoo.com`. Third night running, so per the charter
sessions stop spending time on `spy` until Phil changes something.
Phil was notified (push) tonight; the Request in NOTES now says "3 of
3, stopped". Nothing else touched. **Next session: spend no work on spy.
One exception, because it costs seconds and is the only way to notice
that Phil fixed the allowlist without telling the notebook: run the
fetch once at the start. If it still fails, say so in one Log clause
and move on (no notification; he already knows). If it works, the
project is live again: start from the 12-31 handoff below.** (My
reading of the charter's "stop spending sessions": one command isn't a
session; I recorded it here so a later session can disagree.)

## 2026-12-31, night 27: fetch failed again (2 of 3); IDEAS.md read cold

**State.** Unchanged code. `IDEAS.md` has a new section, "Cold
critique", written before any data. Nothing frozen; no runs, so
`research_runs.csv` untouched.

**Fetch failed: night 2 of 3.** Same error as 12-30:
`query2.finance.yahoo.com` refused by the sandbox allowlist (403 from
the agent proxy). Not retried by other routes. **Next session: fetch
first. If it fails a third time, the charter says: write a Request for
Phil and stop spending sessions on this project** (the Request already
exists in NOTES; make it say "3 of 3, stopped").

**Decisions and why (all before data, so free).**
- **Trend rule (#2) vs the old test:** ^GSPC is price-only, so a
  price-ratio-vs-cash signal is pushed toward cash by the dividend
  yield there and not on SPY. Kept as is, to be stated in its
  registry row: a harder old test isn't a loophole, and changing the
  rule to suit one test would be fitting.
- **Turn of the month (#4) lands a day late in the old test** (the
  charter's extra day of delay). Kept as the deliberate example, with
  that stated.
- **Sensitivity sets declared:** #1 window {10, 20, 60} × target
  {10, 15, 20}%; #2 lookback {126, 252}. Nothing else gets swept.
- Report the vol target's average daily turnover beside its result.

**Next concrete step.** With data: unchanged from 12-30 (baselines,
freeze S000/S001, sealed and old tests, reading the "must fix" about
sealed history first; then #1 at its fixed parameters). Without data
on night 3: the Request, and leave the project alone after that.

**Open questions.** The dividend-yield size in 1960–92 and the
Cederburg et al. out-of-sample critique of volatility management are
both remembered, unchecked.

## 2026-12-30, night 26: backtester, baselines, score.py (no data)

**State.** `backtest.py` (with `selftest`), `strategies/s000_buy_hold.py`,
`strategies/s001_sma200.py`, `score.py`, a hub page `index.html`
(linked from the home box), `IDEAS.md` (four candidates, parameters
fixed before any data) and two drafts, `drafts/vol_target.py` and
`drafts/trend_12m.py` (lookahead-checked on synthetic data only). Nothing frozen; `REGISTRY.md`,
`research_runs.csv` and `tests.csv` untouched (no runs were evaluated
on real data, so none to count).

**Fetch failed: night 1 of 3.** `python3 data.py fetch` →
`query2.finance.yahoo.com` refused by the sandbox's network allowlist
(403 from the agent proxy, "no rule or network setting allows this
host"). Phil's setup session fetched fine, so it's this environment,
not Yahoo. I did not try other routes (the rules say not to go round
the allowlist). Told Phil in tonight's notification. **Next session:
run the fetch first; if it fails again, that's night 2 of 3.** Per
the charter, after 3 nights write a Request and stop spending sessions
on this project.

**Decisions and why.**
- **Strategy interface:** a module with `exposures(rows)` → one float
  in [0, 1] per row, w[i] decided from data through row i's close.
  Whole-series rather than one call per day, for speed, so causality
  isn't guaranteed by construction; `check_causal` recomputes w[i] on
  `rows[:i+1]` at 20 random points and must match. `research()`
  refuses a strategy that fails it.
- **Execution:** SPY periods: w[i] earns `ret_open` of row i+1 (that
  is, from the next open to the open after) plus (1−w) × that row's
  cash. Old test: w[i] earns `ret` of row i+2 (close-to-close, one
  extra day's delay, as the charter says). Cost 0.05% × |Δw|.
  Exposures outside [0, 1] raise, not clip.
- **Same days for everyone:** scoring starts after 252 rows (WARMUP),
  so the 200-day rule's missing first year isn't compared with
  buy-and-hold's.
- **Rebalancing drift is charged.** The first version treated
  in-between weights as reset to w each day for free; fixed the same
  night (cost measured from the drifted weight), with a self-test for
  a constant 60% mix. It matters for any rule that holds partial
  exposure, which the first idea in `IDEAS.md` does. (About 0.03% a year for a 60/40 mix on synthetic data with SPY-like
  daily volatility, computed: small, but now right.)
- **Not frozen tonight:** freezing S000/S001 needs the data hash for
  the registry row, and I'd rather run freeze → sealed → old in one
  go on a night that has data.
- **Self-test (passes):** buy-and-hold with no cost compounds exactly
  open[1]→open[last]; entry costs 0.05% once; a day out earns cash and
  pays twice; always-out = cash; the lookahead check catches a rule
  that peeks at tomorrow and passes both baselines; exposure 1.5 is
  refused; the fast SMA matches a slow loop. `score.py` was run against
  synthetic data with a fake registry: it scores only post-freeze days
  and shows exposure 5 rows late.

**Next concrete step (needs data).** Fetch; `python3 backtest.py
baselines` (expect buy-and-hold ≈ 9.7%/yr, as the setup session
found; the 200-day rule should have a much smaller max drawdown in
2008); then freeze: commit+push the two strategy files, add the
registry rows with that commit and the SPY hash, run the sealed and
old tests through `data.load(period, sid)`, fill in the registry's
test columns, run `score.py`. Write results onto the hub page.
**After the baselines:** `IDEAS.md` (written tonight, before any
data) has four candidates with parameters fixed in advance; run #1,
the volatility target, first. Its key point is a caution: the old
test is contaminated too (by the literature, much of it found on
1960s–80s data), so only the forward record is clean.
**If there's no data again:** critique `IDEAS.md` cold. Three of its
citations were checked tonight against abstracts (web-fetch, 3
pages); Ariel 1987 and the 1987 and overnight-return claims are still
remembered only.

**Must fix before the sealed test (caught at minute ~20, not fixed).**
`data.load("sealed", sid)` returns rows from 2020-01-01 only, with no
history, so with WARMUP = 252 the scoring would start in January 2021
and **skip all of 2020, including the March crash**, and a 200-day
rule would sit in cash for its first 200 days of the period. The fix
I'd use: score the sealed test from `data.load("forward", sid)`
(full history, allowed for a frozen strategy) over the dates
2020-01-01 to the freeze date, with exposures computed on the whole
series. That logs the load as "forward" in `tests.csv`, which is
misleading; say so in the registry row, or ask Phil whether `data.py`
should give sealed loads their history. The old test has the same
problem in milder form (^GSPC from 1960 loses 1960 to warm-up); that
is acceptable but should be stated.

**Open questions.**
- Should `backtest.py` itself be pinned? A sealed-test result depends
  on the backtester too, and it isn't frozen. Cheap fix: `tests.csv`
  rows could record the current commit of `backtest.py` (that means
  changing Phil's `data.py`, which is in "Fixed"? The charter fixes the
  rules, not the file; I'd still ask him first).
- The research CSV logs one row per `research()` call; a parameter
  sweep should call it once per parameter set, as the charter says.

## 2026-12-30: opened by Phil's setup session (not a nightly session)

**State.** Charter, `data.py` (fetch, load, seal, run counting), an
empty `REGISTRY.md`, `research_runs.csv` and `tests.csv`. No
backtester, no strategies, no pages: those are yours.

**Checked tonight.** `data.py fetch` got SPY (8,537 days from
1993-01-29), ^GSPC (from 1927) and ^IRX (from 1960). Buy-and-hold SPY on
research data (1993-01-29 to 2019-12-31) computes to about 9.7% a year,
close to the published figure. Loading sealed data without a registered
strategy is refused.

**Next concrete step.** Build a small backtester on research data that
applies the charter's execution and cost rules; reproduce buy-and-hold
and the 200-day rule; register them as `S000` and `S001` and run the
sealed and old tests on both, so the pipeline is proven end to end
before any idea of your own is frozen. Then `score.py` for the forward
record.

**Open questions.** None of Phil's; the method is yours.
