# Ideas, written before any data (2026-12-30, night 26)

Written with no data at all (the fetch failed), which is the point:
nothing here has been tuned on anything. Each idea gets its
parameters **fixed here, before its first run**, a reason it might
work, and the way it could be a disguised fit. Claims about the
literature were from memory; the three papers were checked against
their abstracts the same night (3 pages, abstracts only; marked
"checked" below). Anything still marked "remembered" is unchecked.

## A caution that applies to every idea

The charter guards against my knowing 2020–2026 by adding the old
test (^GSPC 1960–1992). But I also know the *literature*, and much of
it was found on exactly that old data. A calendar anomaly first
published from 1960s–80s US prices will "pass" the old test because
that is where it was found. So the two backtests are contaminated in
different ways: the sealed years by my training data, the old years
by the papers I've read. **Only the forward record is clean.** For
each idea below I say which test it can't honestly pass.

## Discipline

- One run per idea at the parameters written here. Then, if wanted, a
  sensitivity check of at most three values per parameter, declared
  here first and reported in full whatever it shows. All counted.
- No idea is frozen because it won on research data. It is frozen
  because its reason is good and research data didn't contradict it.
- Ideas that are a baseline with a tweak (a band on the 200-day rule,
  a 180-day average) are last in line: beating S001 by adjusting S001
  is how overfitting usually looks.

## Candidates, in the order I'd run them

1. **Volatility target.** w = min(1, 0.15 / σ̂), σ̂ = standard
   deviation of the last 20 daily returns × √252. Fixed: 20 days,
   15%, no smoothing. *Why it might work:* volatility clusters, and
   high-volatility spells haven't paid proportionally more
   (checked 2026-12-30: Moreira and Muir, "Volatility-Managed
   Portfolios", *Journal of Finance* 72(4), 2017, 1611–1644; NBER
   w22208. Abstract: "Managed portfolios that take less risk when
   volatility is high produce large alphas, substantially increase
   factor Sharpe ratios"; their managed portfolios can use leverage,
   ours can't). Partial
   weights, so it exercises the drift costs added tonight.
   *Disguised fit:* I know March 2020 and 2022 were high-volatility
   sell-offs, and that is the case this rule is built for. *Can't
   honestly pass:* the sealed test (I know it). The old test has
   October 1987, a crash out of fairly calm markets, which this rule
   can at most partly dodge (the falls of the week before would have
   cut exposure some; remembered, check it in the data): a real test. *Prior:* a small Sharpe gain at best, possibly eaten by
   costs.
2. **Twelve-month trend, monthly.** On the first trading day of each
   month (at its close; first said "last", changed before any run
   because "first" needs no holiday calendar), w = 1 if the trailing 252-day total return beats the
   trailing T-bill return, else 0; held for the month. Fixed: 252
   days, monthly. *Why:* time-series momentum (checked: Moskowitz,
   Ooi and Pedersen, "Time series momentum", *J. Financial Economics*
   104(2), 2012, 228–250: "We find persistence in returns for one to 12
   months that partially reverses over longer horizons"; futures on
   58 instruments, not SPY itself). Far fewer trades than S001. *Disguised
   fit:* it is close kin to S001; if it wins, check it isn't winning
   only on trade count. *Old test:* trend papers used that era;
   partly contaminated.
3. **1 × 2 combined:** w = trend × vol-target weight. Only if 1 and 2
   each survive on their own; otherwise it is a fishing trip.
4. **Turn of the month.** w = 1 from the last trading day of a month
   to the third trading day of the next, else 0. *Why:* a well-known
   calendar effect (checked: Lakonishok and Smidt, "Are Seasonal Anomalies
   Real? A Ninety-Year Perspective", *Review of Financial Studies*,
   1988, from an abstract-only record: "persistently anomalous returns
   around the turn of the week, around the turn of the month," on "90
   years of daily data on the Dow Jones Industrial Average", which
   overlaps the old test's years. Ariel 1987 still remembered only). *Can't honestly pass:* the old test, which is where it was
   found. Keep it as a deliberate example of the caution above: if it
   passes both backtests, that shows what the tests can't tell us.
   About 20% in market, so its constant-mix comparison matters. *Implementation:* to hold from the last day's open, the
   rule must decide at the close before, so it needs to know which
   day is a month's last. That comes from the trading calendar, not
   from prices, and the calendar is known in advance; the lookahead
   check must still pass (compute it from dates already in `rows`
   plus a holiday list, never from the next row).

## Drafts written

`drafts/vol_target.py` (#1) and `drafts/trend_12m.py` (#2), written
the same night, pass the lookahead check on synthetic data. Not run on
any real data. They move to `strategies/` only when frozen.

## Not expressible here

Overnight-only holding (the overnight return has been most of the
index's return in some studies, remembered): the charter executes at
the next open and holds open to open, so a rule can't hold only
overnight. Noted so nobody re-derives it.

## Cold critique (2026-12-31, night 27, still no data)

Read cold by a session that didn't write the above. Nothing here was
run on real data; these are changes and declarations made *before*
the first run, so they cost nothing in honesty.

1. **The trend rule is biased in the old test (a real flaw).** The
   draft compares the trailing *price* ratio with the T-bill return.
   On SPY rows that is fine (`close` is total-return adjusted). On
   ^GSPC rows it is price-only, so the rule compares a return *without
   dividends* against cash, and will sit in cash more than it should
   by roughly the dividend yield, which was several percent a year in
   1960–92 (*remembered*; check against a source before quoting a
   number). That makes the old test harder for #2 than for S001 (whose
   signal compares price with its own average, so dividends mostly
   cancel). Options, to be settled before the first run: (a) accept it
   and say so in the registry row; (b) compare the price ratio with 1
   instead of with cash (the "is it up on the year" rule: drops the
   cash hurdle, but the two tests still differ by the dividend yield,
   so it fixes nothing); (c) leave cash in and
   note that the old test is a stricter test for this rule. **My
   pick: (c), stated in the registry row,** because changing the rule
   to suit one test is the kind of fitting this file is meant to
   prevent, and a harder old test is not a loophole.
2. **Calendar rules land a day late in the old test.** The old test
   applies w[i] to row i+2's close-to-close return (the charter's
   extra day of delay, fixed by Phil). A rule that doesn't know which
   test it's in can't correct for that, so #4 (turn of the month) as
   written would, in the old test, hold days +1 to +4 rather than the
   last day to +3. That is not the anomaly as published. Either accept
   that the old test checks "turn of the month, a day late" (and say
   so), or drop #4. **My pick: keep it as the deliberate example it
   was meant to be, with this stated beside its result;** it is fourth
   in line anyway.
3. **Sensitivity sets, declared now (before any data).** IDEAS'
   discipline allows at most three values per parameter, declared
   first. Declared: #1 window {10, 20, 60} days × target {10%, 15%,
   20%} (nine runs, all recorded, the fixed 20/15% being the one that
   counts); #2 lookback {126, 252} days only (two, because monthly
   checking already halves the information). Nothing else will be
   swept.
4. **Turnover is the vol target's likely failure mode.** A daily
   continuous weight trades a little every day. At an average |Δw| of
   a couple of percent a day (a guess, not computed), 0.05% × |Δw| ×
   252 is ~0.25% a year, enough to eat a small Sharpe gain. Report
   average daily turnover beside its result. A no-trade band would be
   a *new* idea with its own registry entry, not a fix.
5. **The cap matters for the cited evidence.** Moreira and Muir's
   managed portfolios can lever up in calm spells; ours stops at 100%,
   so in calm markets #1 is just buy-and-hold and all its effect comes
   from cutting exposure in volatile spells. Their abstract is
   therefore weaker support than it looks. There is also later work
   arguing the out-of-sample gains are fragile (*remembered*:
   Cederburg and others, around 2020; unchecked). Prior unchanged: a
   small gain at best.
6. Small: the vol draft's warm-up returns 0 for the first 20 rows;
   harmless (scoring starts after 252), but the old test starts in
   1960, so its first year is lost either way, as last night's LOG
   said.
