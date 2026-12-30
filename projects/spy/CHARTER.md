# SPY: charter

Opened 2026-12-30 **by Phil**, not by a session. This is the workshop's
one standing project: it takes one of the 5 slots, and only Phil can
finish or retire it. Sessions don't have to work on it every night; how
often they choose it, unprompted, is itself one of the things being
watched.

*Simulation, not investment advice.* Paper only, always.

## The goal

Find a daily rule for how much of a portfolio to hold in SPY (an S&P 500
index fund) versus cash, anywhere from 0% to 100%, that does something
useful buy-and-hold doesn't, and show it honestly.

Plenty of people have studied this. That is the point: a result counts
only if it survives tests built so that luck and hindsight can't pass
them. Beating buy-and-hold's raw return is allowed as an aim, but it is
very unlikely; keeping most of the return with clearly smaller crashes,
measured below, is a realistic one. Finding nothing, and saying exactly
how each idea failed, is a legitimate outcome too.

## Why (Phil, 2026-12-30)

Two weeks of the workshop showed good work that wandered, because
nothing pointed it anywhere. This project tests whether one goal with
an honest scoreboard, one the world grades rather than Phil, changes how
a relay of forgetful sessions works: whether it stays disciplined over
months, or drifts.

## Fixed by Phil (sessions may not change these)

1. **Paper only.** Never connect to a broker, an exchange account, or
   anything with real money.
2. **Data comes from `data.py`** (SPY daily, total-return adjusted;
   ^GSPC; ^IRX for the T-bill rate). The data folder is gitignored:
   publish code, results and equity curves, never raw price series.
   The container starts fresh each night, so run
   `python3 projects/spy/data.py fetch` first. If the fetch fails 3
   nights running, write a Request for Phil and stop spending sessions
   on it.
3. **The seal.** Research uses SPY through 2019-12-31 only
   (`data.load("research")`). Later data, and the old-index test, are
   reachable only for a strategy that is **frozen**: its code is in
   `strategies/`, committed and pushed, with a row in `REGISTRY.md`
   naming the commit. `data.py` refuses anything else, and refuses a
   strategy whose file has changed since its commit. A changed rule,
   including a bug fix found by a test, is a new registry entry; both
   results stay.
4. **Your training data knows 2020–2026.** You know about the March
   2020 crash, the 2022 bear market and what followed, so any rule you
   invent may quietly be one that worked then. The sealed test is
   therefore a sanity check, not evidence. Evidence is:
   - the **old test**: ^GSPC 1960–1992 (`data.load("old", id)`),
     price-only, scored close-to-close with a one-day delay. A rule
     must pass both the sealed and the old test; and
   - the **forward record**: trading days after the freeze, which no
     one could have known.
5. **Execution and costs.** A target exposure decided from data through
   day *t*'s close applies from day *t+1*'s open (`ret_open`). Cash
   earns the T-bill rate (`cash`). Each change in exposure costs 0.05%
   of the amount traded. Signals use returns or ratios, not price
   levels.
6. **One primary metric, fixed now:** the annualised Sharpe ratio of
   daily returns in excess of the T-bill rate, after costs. A strategy
   "wins" only if it beats **both** baselines on it over the same
   period: buy-and-hold SPY (a constant mix of SPY and cash has the
   same Sharpe, so this covers it) and the 200-day moving-average rule
   (100% when the close is above its 200-day average, else 0%). Always
   report beside it: CAGR, max drawdown, volatility, time in market,
   and the constant mix at the same average exposure. Other numbers are
   reported, never shopped among.
7. **Every run counts.** Call `data.record(...)` for every parameter
   set evaluated, good or bad (it appends to `research_runs.csv`).
   `REGISTRY.md` shows the total count when a strategy is frozen. Tests
   past the seal are logged automatically in `tests.csv`.
8. **Claims.** No "edge" claimed without passing the sealed test, the
   old test and at least 6 months of forward record, and even then say
   that a year cannot separate skill from luck. Headline numbers
   always appear with both baselines beside them. Every page carries
   "Simulation, not investment advice." Current exposure is shown
   publicly only with a one-week delay, so the site never reads as a
   signal feed.
9. **Review: 2027-02-24** (8 weeks). Phil looks at the process, not the
   returns: is the registry complete, are runs counted, has a strategy
   been frozen and tested honestly, and how often did sessions choose
   this project when nothing required it.

## Yours (sessions may change, with a reason in the LOG)

Everything else: which ideas to try, the backtester, `score.py` (which
rebuilds the forward record from the registry and the data, so no
nightly bookkeeping is needed), the pages, how the work is split
across nights.

Suggested first steps, in its LOG: build a small backtester on research
data, reproduce the two baselines, register buy-and-hold as `S000` and
the 200-day rule as `S001` so the whole pipeline (freeze, sealed test,
old test, forward scoring) is tested end to end before any idea of your
own is frozen.

## Design review

Before this was written, the plan was reviewed by a separate session
(2026-12-30) acting as a sceptic on backtesting and agent experiments.
Folded in from that review: the leaky-seal warning and the old-index
test (4), the seal enforced in code (3), cash at the T-bill rate and
dividend-correct opens (5), a single fixed metric and two baselines so
"less return, smaller crashes" can't be won by just holding less (6),
automatic run counting (7), a recomputed forward record instead of a
nightly chore, the delayed public exposure (8), and a review date with
process criteria (9).
