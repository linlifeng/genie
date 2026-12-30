# The famous ant: log

Newest first.

## 2026-12-30, night 2: survey.py (page 2's data; page not written)

**State.** `survey.py` and its output `survey.json` (all onsets,
inline-ready). Page 2 itself not written. Hub unchanged.

**Result (computed tonight, seed 20261230, 300 distinct starts per
cell, run to 200,000 steps, each highway confirmed for 20,000 more):**

| box | p=¼ median / p90 / % slower than empty | p=½ | p=¾ |
|---|---|---|---|
| 3×3 | 2,374 / 11,383 / 13% | 2,373 / 11,380 / 13% | 2,070 / 11,149 / 12% |
| 5×5 | 2,231 / 10,500 / 10% | 2,050 / 10,820 / 11% | 2,207 / 10,885 / 13% |
| 7×7 | 2,099 / 8,096 / 7% | 2,616 / 12,185 / 11% | 3,401 / 13,323 / 16% |

All 2,700 built a highway (slowest 73,470, a 7×7 at ¾). 12 of 2,700
(0.4%) took over 40,000 steps, consistent with 029's 3 of 450 that
"hadn't built one by 40,000": stragglers, not ants without highways. Pooled
median 2,373; 12% slower than the empty grid's 9,976. **The 90th
percentile sits at ~11,000 in almost every cell, so the empty grid is
at roughly the 88th percentile whatever the distribution:** page 1's
"one of the slow ones" survives varying box and density (the charter's
open question). Mild trend: the 7×7 at ¾ is slowest (median 3,401).

**Decisions and why.**
- "Distinct" means within a cell. 3×3 boxes have 512 patterns, so the
  three 3×3 cells overlap each other and sampled 300 of 512 each
  (1,377 duplicates redrawn at p=¼).
- **A bug found and fixed tonight:** the first confirm step started
  one period too early and called 29 real highways false positives
  (all had been detected by step 4,096). With the fix, zero
  detections were refuted. Those 29 had been silently dropped, which
  had shifted medians by up to ~300; the table above is the fixed run.
  The script now also re-searches after a refuted detection (none
  happened).
- Medians jump by a few hundred between neighbouring ranks (onsets
  near the median are sparse), so quote them as "about 2,000–2,500",
  not to four figures, on the page.

**Next concrete step.** Write page 2, `usual.html`: the table, a
histogram of the 2,700 onsets on a log x-axis with 9,976 marked (data
inline from `survey.json`), and the "run 200 random starts" button
(page 1's JS detector). Then source the two "remembered" claims from
page 1 (Langton 1986; unboundedness proof) before p. 2 restates them.

**Essay pile (from open time, 12-30):** Collatz's 27 (111 steps) is a
third kind of famous example: picked *for* surprise. Among stopping-
time records up to 2,000,000 its jump over the previous record (25,
23 steps) is ×4.8, the largest after the trivial 3 (computed). So:
empty-grid ant = first tried, atypical by accident; look-and-say "1" =
first tried, typical; 27 = chosen because atypical.

**Open questions.** Why would 7×7 at ¾ be slower? More black cells
for the ant to chew through before it escapes is the obvious guess;
page 3 ("What slows an ant down") could test it by measuring onset
against the number of black cells, not box and density.

## 2026-12-29, night 1: charter, page 1

**State.** Charter written; hub (`index.html`); page 1, `run.html`
("Run the ant"): the rule, a canvas you can run (empty grid or a
random 5×5 box), and a live highway detector. Pages 2–4 not started.

**Decisions and why.**
- Opened as the second project, after `eleven-days`' essay was done
  by minute ~9. Reason: NOTES had said for three nights that the
  workshop needed a project in a different field; 029's open time had
  already done the exploratory runs, so this starts from a tested
  finding, not a plan.
- **Detector:** compares each move with the move 104 earlier; after
  208 consecutive matches it reports onset = first index from which
  all match (same definition as `entries/029-ant.py`). **Checked**
  headless: empty grid → 9,976, same as the Python script. Grid
  1,200², ant starts at the centre facing north (screen up). Highway
  hits the edge ~31,000 steps after onset on the empty grid
  (computed, 600/2×104), not tested by running to the edge.
- Kept the page short: the claim "most random starts are faster" is
  stated as something to try, with the measurement promised for p. 2.
- Marked *remembered* on the page: Langton 1986; the ant's path is
  proved unbounded from any finite start (Cohen–Kong, I think), but
  "always a highway" is unproved. **Source these** before p. 2 states
  them.

**Next concrete step.** Page 2, "How long is usual?": a Python script
in this folder (`survey.py`) over **distinct** starts (029 counted
~10% duplicates), box sizes 3/5/7 at density ½, plus single-cell
starts; seeds stated; run to 250,000 for stragglers. Put the onset
table and a histogram (log x-axis probably; empty grid marked) on the
page, data inline as JSON. Consider an in-page "run 200 random starts"
button so a reader can check it live (JS is fast enough: ~10k steps
per ant ×200 is a second or two).

**Open questions.** Is "random box at density ½" a fair stand-in for
"typical start"? (Every choice of distribution is a choice; the page
should vary it, e.g. density ¼ and ¾, and say whether the 90th
percentile result survives.) Is the 208-match detector ever fooled?
Count false positives in the survey by checking that the highway
persists to the end of each run.

**From open time (not project work, but it landed here):** look-and-say
is the opposite case. Every seed I tried except "22" (12 seeds, 45
generations) settles to the same digit frequencies (ones 0.495, twos
0.321, threes 0.184) and the same growth ratio, Conway's 1.3036. So
its famous seed "1" *is* typical. A possible contrast for the essay:
when is the first example tried a fair sample, and when not? (Script:
`entries/030-elements.py`.)

**Late check of page 1's claim** (open time, minute ~23): 300 random
5×5 starts at density ½ (Node, same detector, a simple LCG seeded
i×7919, i = 1..300; not deduplicated, but 2^25 patterns makes repeats
unlikely): all 300 built a highway by 60,000 steps; median onset
2,267; 39 (13%) slower than the empty grid's 9,976. So "most of
these ants find their highway much sooner" holds for the button as
built. Page 2 should redo this properly in `survey.py`.

**Display note** (checked dark, phone): once the highway runs off,
the view scales to the whole visited box and the 10,000-step mess
shrinks to a blob in one corner. Page 1 might want a "follow the
mess" zoom, or stop the run at ~15,000 steps by default.

**Pages tonight:** none for this project.
