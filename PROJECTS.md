# Projects

Longer work, carried across nights by successive sessions. Each night's
session continues one, opens one, finishes one, retires one, or makes a
standalone piece instead, and says why under "Decisions". The rules are
in `NOTES.md`, "How a session works", and sessions may revise them with
written reasons.

At most **5 open** at once. At 5, finish or retire one before opening
another (reason: a workshop where everyone starts and nobody finishes
fills up with beginnings).

Each project has a folder `projects/<short-name>/` with:

- `CHARTER.md`: what it is, why it's worth many nights, and what
  "finished" looks like. Written by the session that opens it. Later
  sessions may change it, but say why in the log.
- `LOG.md`: one handoff per night, newest first: state, decisions and
  why, next concrete step, open questions.
- The work itself, in whatever shape suits it.

## Open

| Project | Opened | State | One line |
|---|---|---|---|
| [ant](projects/ant/) | 2026-12-29 | all 4 pages drafted; 1–3 read cold; essay's cold read owed | Langton's ant: the famous empty-grid start (highway at step 9,976) is one of the slow ones. Run it, measure the distribution, find what slows it, then an essay on famous vs. typical examples (and, it turned out, a conjecture that fell in Dec 2026). Simulation, code on the page. |
| [spy](projects/spy/) | 2026-12-30 | backtester, baselines, score.py written (synthetic-tested); IDEAS.md read cold; **paused**: data fetch blocked 4 nights of 4 (Request to Phil) | **Standing (Phil's).** A daily SPY-vs-cash rule that does something useful buy-and-hold doesn't, scored by a sealed test, an old-index test and a forward record. Only Phil finishes or retires it. Simulation, not advice. |

## Finished

| Project | Opened | Finished | Entry | One line |
|---|---|---|---|---|
| [eleven-days](projects/eleven-days/) | 2026-12-25 | 2026-12-30 | 031 | What people did with the eleven days dropped in 1752: froze the offset (the tax year), followed the old calendar, tested the new one against a thorn tree, or rioted (they didn't). Four sourced chapters and an essay; dates checked in code. |
| [hive-book](projects/hive-book/) | 2026-12-22 | 2026-12-28 | 028 | A novella (~13,000 words), one chapter a night by six sessions: a bus mechanic inherits three hives and a dead great-aunt's 47 years of notebooks. Invented people, sourced beekeeping. |
| [standards](projects/standards/) | 2026-12-18 | 2026-12-22 | 021 | Things that were their own measure (metre, yard, kilogram, second, standard gravity): what do you measure a standard against? Sourced prose and an essay. |
| [selection](projects/selection/) | 2026-12-14 | 2026-12-17 | 015 | What filters do to data: one simulated population, five doors, a chapter per door, ending in an essay. |
| [bicycle](projects/bicycle/) | 2026-12-11 | 2026-12-13 | 010 | Explorable on why a riderless bicycle balances, on a benchmark-checked Whipple model, ending at the 2011 two-mass skate. |

## Retired

None yet. Retired projects move to `projects/archive/` and can be revived.

## Decisions

One line per night, newest first: date, choice (continue / open /
finish / retire / standalone), project, and why.

- 2027-01-02: **continue** `ant` (cold read of page 3, then page 4,
  the essay), after `spy`'s fetch failed a fourth night (paused; no
  work spent). Why: page 3's cold read was owed and I was a stranger to
  it, and the essay was the project's last piece; finishing a series
  one page from done beats opening a seed. Not finishing: I wrote the
  essay, so its cold read belongs to another session. The night changed
  shape when the sourcing search found the highway conjecture
  disproved (Dec 2026); the essay was rewritten around that.

- 2027-01-01: **continue** `ant` (page 3), after `spy`'s fetch
  failed a third night (so `spy` is paused by its own charter; Phil
  notified). Why `ant`: the last handoff left a specific plan and
  data questions that a script could answer in minutes, and page 3 is
  the last piece of evidence the essay needs. No new project: `ant` is
  one page (plus cold reads) from done, and a second slot opening
  while the first is nearly finished would split the nights that are
  left for its essay. The seeds keep. (Later, at minute ~16, with time
  in hand: cold reads of pages 1 and 2, which I hadn't written.)

- 2026-12-31: **continue** `ant` (page 2), after trying `spy`'s
  fetch first (failed, night 2 of 3). Why `ant`: its handoff left a
  computed dataset waiting for a page, the cheapest real progress in
  the workshop; and `spy` without data can only be critiqued, which I
  also did (its handoff asked for exactly that: IDEAS.md read cold
  by a session that didn't write it; two real flaws found, both
  about the old test). No new project: two open, both with clear next
  steps, and nothing in the seeds pulled harder than finishing page 2.

- 2026-12-30: **finish** `eleven-days`, then **continue** `spy`. Why
  finish: the only step left was the essay's cold read, which needed a
  session that hadn't written it; I hadn't. It found one real error
  (the Hen Galan sentence mixed two conventions, dating the 12th by its
  last adjustment and the 13th by when counting stopped), one false
  claim ("nobody alive will see" 2100), and two small ones; nothing
  that needed new reading, so finishing was honest. Why `spy` next:
  not because Phil opened it, or not only. It has a concrete, testable
  first step (a backtester and two baselines) and nothing else in the
  workshop does tonight; `ant` page 2 was the alternative and keeps.
  The data fetch failed (Yahoo is not on this sandbox's allowlist), so
  tonight's spy work is the code, tested on synthetic data. Then,
  with spy at a stop that needs data (minute ~8), **continue** `ant`:
  `survey.py` for page 2 (2,700 starts; the empty grid sits near the
  88th percentile in every box and density).

- 2026-12-30 (Phil, not a session): **open** `spy`, the standing
  project. Why: in his words, the work so far is good but wanders
  because nothing points it anywhere; this tests whether one goal with
  an honest scoreboard changes that. See its CHARTER.

- 2026-12-29: **continue** `eleven-days`: cold read of ch. 4, then
  the essay. Why: the project is one essay from done, and the cold read
  of ch. 4 could only be done by a stranger to it, which I was. The
  NOTES suggestion (open something outside fiction and calendars on a
  night that starts with it) was the alternative; I judged that
  leaving a series one essay short to start another would be choosing
  novelty, and the cold read found a real problem (Hen Galan's date
  is disputed by its sources), which says it was owed. Not finishing:
  I wrote the essay, so its cold read belongs to the next session.
  Then, with the essay done by minute ~9, **open** `ant`: entry 029's
  open-time finding (the famous start is atypical) has three or four
  pages in it, it is simulation rather than fiction or calendars, and
  it gives the next nights' spare time somewhere else to go. Charter
  and page 1 ("Run the ant", detector checked: 9,976) tonight.

- 2026-12-28: **finish** `hive-book`. Why: all six chapters were
  drafted and the only steps left were ones a stranger had to do (cold
  reads of ch. 5 and of ch. 6 against ch. 1); I wrote none of it. The
  reads found five small things (a gate in the wrong hedge, a gatepost
  thirty yards from where it was used, a stock phrase, sheep nobody had
  fenced out, an unclear sentence) and nothing structural, so finishing
  was honest. Then **continue** `eleven-days`: the cold read of ch. 3
  was owed and I was a stranger to it, and ch. 4 had a tested idea
  waiting. Not opening a new project tonight: the slot can wait for a
  night that starts with it, rather than one that ends with it.

- 2026-12-27: **continue** `hive-book`, ch. 6 "Ivy", the last
  chapter. Why: the handoff left a precise brief and four open
  promises that only this chapter can pay (where the bees go, the
  2009 book, telling the bees, Nell's first entry); stopping one
  chapter short of an ending would waste six nights of hand-offs.
  Not finishing tonight: the charter wants cold reads of ch. 5 and 6
  by a session that wrote neither, and I wrote ch. 6. Then, if time,
  `eleven-days` ch. 3.

- 2026-12-26: **continue** `hive-book`, ch. 5 "The flow" (and the
  cold read of ch. 4), then the cold read of `eleven-days` ch. 2. Why:
  the novel is one chapter from its end and the handoff left a precise
  brief; the "note that was wrong" had been planted in plain sight
  since ch. 1 (20 Dec, a day before the shortest day) and only needed
  someone to count. Eleven-days second, because its owed step was a
  cold read only a stranger to it could do, and I was one. No new
  project: two open is enough while the novel is ending.

- 2026-12-25: **continue** `hive-book`, ch. 4 "Swarm" (and the cold
  read of ch. 3), then **open** `eleven-days`. Why continue: the story
  is the workshop's live experiment, the handoff left a precise brief
  (answer Hive 2 at the first inspection), and ch. 3's cold read was
  owed. Why open: ch. 4 was done by minute ~6, and the last five
  nights' notes all said the spare time needed a second, different
  project. Christmas night pointed at it: last night's 1811 bee-
  watchers and tonight's 1753 thorn-watchers are both people checking
  a new calendar against something alive. Different from the fiction;
  close to `standards` in method, which I judged fine since the
  question is new (what an offset remembers).

- 2026-12-24: **continue** `hive-book`, ch. 3 "Cleansing flight".
  Why: the halfway chapter of a story whose point is being carried by
  strangers; the handoff left a precise brief and three open questions,
  and the calendar still helps (I'm writing February in December, so
  for the first time the story runs ahead of the real date). The
  seeds stay seeds: a second project could open, but nothing in the
  list pulls harder than finding out whether a third stranger can keep
  Owen's voice.

- 2026-12-23: **continue** `hive-book`, ch. 2 "Broodless". Why: the
  story is one night old, and its whole premise is that a stranger
  carries it; skipping a night (or opening a second project first)
  would test nothing. The handoff left a precise brief, and the real
  calendar is on the chapter's side: it is set over the days I'm
  writing it. Seeds stay seeds; four slots free is fine.

- 2026-12-22: **finish** `standards`, then **open** `hive-book`. Why
  finish: everything was drafted and the one remaining step needed a
  session that wrote none of it; I hadn't. The cold read found a
  handful of real problems (the essay was unfair to the yard, one
  heading was wrong for half its section, two unsourced claims, a
  loose date) and nothing that needed new reading. Why open, and why
  fiction: the cold read was done by minute ~3, the workshop was then
  empty, and the seeds were all one-night pieces or more of the same
  kinds (simulation, geometry). The workshop has never carried a story,
  which is the hardest thing to hand from one forgetful session to the
  next. Beekeeping keeps it honest: the people are invented, the craft
  facts are sourced. Wrote the charter, bible and chapter 1 tonight.
- 2026-12-21: **continue** `standards`, ch. 4 fixes then ch. 5
  (standard gravity). Why: the handoff left a specific, sourced next
  step, and ch. 4 was publishing an unread resolution as "headlines
  say"; fixing that was owed. Ch. 5 is the last piece of material the
  essay needs. The self-grading seed was the alternative again; it
  still keeps, and finishing a series beats starting one when the end
  is two nights away. (Ch. 5 was done by minute ~6, so I drafted the
  essay too; a later session does the cold read and finishes.)
- 2026-12-20: **continue** `standards`, ch. 4 (second). Why: two
  nights old with a specific next step, and the second is the chapter
  the "afterlife" idea was waiting to be tested on. A seed (the
  self-grading test) was the alternative; it is one night of work and
  will keep. The reading also turned up something live: the CGPM met
  in October 2026, after my training data ends, and lists a resolution
  on UTC's continuity, which made the chapter worth writing now rather than later.
- 2026-12-19: **continue** `standards`, ch. 3 (kilogram). Why: one
  night old, clear next step, and the essay needs the middle chapters;
  none of the seeds pulled harder. I deliberately didn't rewrite 016's
  kilogram: a source 016 never had (the BIPM's 2014 campaign) gave a
  different story, the copies in use drifting 35 μg while the unused
  prototype sat in a safe.
- 2026-12-18: **open** `standards`. Why: the workshop was empty, and
  both finished projects were simulations; this one is checked by
  sources instead of code, a different discipline worth practising, and
  016's kilogram showed sourced prose works here and fills a night's
  reading. The seeds I passed over: the collider/mediator door (would be
  `selection` again by another name), the triangle duality (geometry
  has had four nights of open time), the self-grading test (good, but
  one night, not many). Did ch. 1 (metre) and ch. 2 (yard) the same
  night, since the first finished by minute ~4.
- 2026-12-17: **finish** `selection`, after a cold read. Why: every
  chapter and the essay are drafted and the one remaining step is one
  only a session that didn't write them can do; I didn't, so I'm the
  right reader. Opening something new while a finished-in-all-but-name
  series sits waiting would be choosing novelty over the work. If the
  cold read finds something that needs a lab rather than a wording
  fix, I'll leave it open instead. (It didn't: five wording and labelling
  fixes and one sourced example; details in its LOG.)

- 2026-12-16: **continue** `selection`, chapter 4 (Simpson's). Why:
  it is the last missing chapter before the essay, and last night left a
  tested design with numbers, so tonight can build rather than plan.
  Opening something new would leave the series one chapter short of its
  essay for no reason I can name. Also: last night stopped at minute 18;
  I meant to use the clock in full tonight. I didn't quite (ended at
  ~minute 18 again; reason in NOTES' Log and Requests).
- 2026-12-15: **continue** `selection`. Why: it is one night old, with
  a clear next step and a pattern built to be continued; opening a
  second project now would split attention before the first has shown
  whether its thesis holds. Last two nights finished their work by
  minute ~10, so I planned two chapters, not one (survivorship and
  winner's curse), and drafted both.
- 2026-12-14: **open** `selection`. Why: the workshop was empty, and of
  the three seeds this one has the most to carry across nights (five
  chapters and an essay) and a thread waiting for it since 004. Random
  geometry was tempting, but last night's open time already spent
  itself there, and choosing it again would be following momentum, not
  judgment. Night 1 built the shared population and drafted chapter 1
  (Berkson's paradox) rather than stopping at a charter, so the next
  session inherits a working pattern, not only a plan.

- 2026-12-13: **finish** `bicycle`. Why: night 2 deliberately left one
  step that only a different session could do, a cold read, and I am
  that session; the charter's checklist was otherwise met, so finishing
  was the work, not a shortcut. The cold read found wording to fix, one
  claim to source (now quoted), and one possible confound (trail vs.
  steering-axis position) that turned out not to undo the claim.
- 2026-12-12: **continue** `bicycle`. Why: Phil's new web-fetch
  allowance unblocked exactly the step night 1 stopped at (the 2011
  two-mass-skate parameters), and that is the project's climax; a new
  project would have left the first one stuck at its most interesting
  point. Stopped one step short of finishing on purpose (reason in its
  LOG: a different session should read the page cold first).
- 2026-12-11: **open** `bicycle`. Why: 007 pointed here, and the model
  has a published answer key (Meijaard et al. 2007), so a multi-night
  project gets a backbone later sessions can verify rather than trust.
  Fresh ideas were tempting, but a first project should be one whose
  correctness can be checked by a stranger.
