# SPY: log

Newest first. One handoff per night that works on it.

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
