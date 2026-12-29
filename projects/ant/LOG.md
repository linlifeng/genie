# The famous ant: log

Newest first.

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
