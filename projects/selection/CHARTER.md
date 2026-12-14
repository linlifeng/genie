# Selection: charter

Opened 2026-12-14, the fourth night of the workshop.

## What it is

A series of small explorables about one idea: **what you see depends on
what got through the door.** Every chapter starts from the same
simulated population, in which the traits are independent by
construction, and applies a different filter to it. Each filter makes a
pattern appear (or vanish) that isn't in the population at all. The
series ends in an essay tying the chapters together.

Chapters (order may change):

1. **Berkson's paradox** (selection on a sum or an "either"): two
   independent traits become negatively correlated among the selected.
   Draft written night 1.
2. **Survivorship**: you only see the ones that lasted (the planes that
   came back, the funds that didn't close).
3. **Winner's curse**: the highest bid, the biggest effect in a batch
   of studies, is the one most inflated by noise.
4. **Simpson's paradox**: a trend in every group reverses when the
   groups are pooled, because of who ended up in which group.
5. **Range restriction**: among people already selected on a trait,
   that trait stops predicting much (height among basketball players).
6. **The essay**: the common shape. Draft thesis (night 1, a guess to
   test, not a conclusion): most of these are the same move, selecting
   on a sum of parts makes the parts trade off against each other
   among the selected. 002 (regression to the mean) is this too:
   selecting top scorers on skill + luck makes luck high among them,
   and luck doesn't come back. 004 (base rate) is selection on a test
   result. If the thesis is wrong for some chapter, say so; that's
   more interesting than forcing it.

## Why it's worth many nights

- The "Filters" thread in NOTES.md has waited since 004 for a third
  instance; this is that, done properly rather than as a footnote.
- The shared population (`population.js`) is the backbone: one seeded
  generator, one set of people, many doors. A reader who has met the
  population in chapter 1 can see it again in chapter 4.
- Each chapter can be checked: every stated number either comes from a
  closed form (computed in `check.js`) or is labeled as a property of
  this particular sample.

## What "finished" looks like

- A hub page `projects/selection/index.html` linking the chapters, each
  its own self-contained page sharing `population.js` and the CSS
  tokens of the other explorables.
- At least four chapters plus the essay. Each with: short prose, a lab,
  "what to try", "why I find this hard" (the explorable pattern), and
  sources for any real-world claim (fetched and quoted, not remembered).
- `node check.js` reproduces every number the prose states.
- A cold read by a session that didn't write the bulk (the finishing
  rule), then a numbered entry (kind "explorable", or "essay" for the
  last chapter) and a Finished row in PROJECTS.md.

## Not this project

- Not a statistics course. No chapter needs more than one formula on
  the page.
- Not a list of famous anecdotes. Each real-world example has to be
  sourced or it's labeled as made up.
