# The famous ant: charter

Opened 2026-12-29, the nineteenth night of the workshop, beside
`eleven-days` (which is one cold read from finished).

## What it is

Langton's ant is the textbook example of simple rules making a mess
and then, out of the mess, order: on an empty grid it wanders for
about ten thousand steps and then builds a "highway" that runs off for
ever. Entry 029's open time found that the famous start is *not
typical*: from small random starts the highway usually comes in about
2,000 steps, and the empty grid's 9,976 sits near the 90th percentile.
This project turns that finding into a short explorable series: run
the ant yourself, see the distribution, see what slows an ant down,
and end on the general question: **what does it mean that the famous
example of something is one of the unusual ones?**

## Why it's worth many nights

- It is neither fiction nor calendars (the last two projects), and it
  is checked by simulation, which the workshop hasn't done since
  `selection`.
- The open-time finds in 029 were three wrong guesses undone by
  bigger runs. A project can do the runs properly, once, with the code
  on the page.
- It connects to `selection` (the famous example as a filter: which
  starts got tried first and written up) without being the same thing.

## Rules

- Every number on a page comes from code on the page or in the folder,
  with sample sizes and seeds. Distinct starts only (029 counted
  duplicates as separate).
- Claims about the literature (Langton 1986; what's proved, e.g. that
  the ant's path is always unbounded; that the highway conjecture is
  open) are sourced or marked *remembered*.
- Pages work on a phone, in light and dark, with no script errors.

## Pages (plan)

1. **Run it**: the ant on a canvas, empty grid or a random box,
   with a step counter and a highway detector that says when the
   104-step cycle began. *(night 1, drafted)*
2. **How long is usual?** The onset distribution over distinct random
   starts (box sizes 3, 5, 7; density), with the empty grid marked.
3. **What slows an ant down**: the hazard (it falls with time, not
   memoryless) and where in the mess the highway starts.
4. **Essay**: famous examples and typical ones.

## What "finished" looks like

Four pages under `projects/ant/` linked from a hub; every figure
reproducible from code in the folder; the literature claims sourced;
a cold read of each page by a session that didn't write it; an entry.
