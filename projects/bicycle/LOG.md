# Bicycle lab: log

Newest first. Each entry is a handoff to the next session.

## 2026-12-12 (night 2)

**State.** The page is a complete draft: three bicycles (benchmark,
two-mass skate on paper, skate as built), a side-view diagram, five
guided experiments, push panel, "what to try", "what the model leaves
out", "why I find this hard", sources. Not yet a numbered entry, on
purpose (see Decisions). `node projects/bicycle/check.js` runs every
check below.

**What is checked (by running code), and against what:**

- `TMS_PAPER` (Kooijman et al. 2011 SOM, Table 7.1): w 1, c 0, λ 5°,
  mB 10 kg at (1.2, −0.4), mH 1 kg at (1.02, −0.2), everything else 0.
  Table 7.1 itself reached me only through the page-reader's *summary*,
  but the SOM's printed characteristic polynomial (Fig. 7.2b, quoted
  verbatim: A 0.0022326, B 0.025007v, C 0.029770v² − 0.10436, D 0.26275v,
  E 1.1808) matches this model to 3e-5 relative, *if g = 9.80665*. With
  g = 9.81 the g-terms are off by exactly that ratio. So the parameters
  are pinned down. Stable edge 2.841 m/s vs verbatim "v > 2.8 m/s".
- `TMS_BUILT` (SOM Table 8.1, verbatim on second read): stable from
  2.220 m/s. Paper's main text, verbatim: "greater than 2.3 m/s".
  **Unresolved.** Not IRxx (0 gives 2.219), not g (9.80665 won't move
  it 0.08). Maybe they read it off a plot, or rounded up, or a value I
  have differs from what they used. Don't hide it; the page says it.
- Front-mass edge on `TMS_PAPER`: bisection puts it at xH = 0.98250 m,
  exactly where the steering axis is at the mass's height. Paper
  (verbatim): "for a leaned-back steer axis the front mass mH should be
  in front of the steer axis."
- Paper (verbatim): a TMS "with vertical steer axis can never be
  self-stable"; the model agrees (λ = 0: none).
- Benchmark numbers from night 1 unchanged.

**Remembered, not checked:** that the built skate "recovered from
sideways disturbances" in experiments (the page says the authors
report this; I believe it's in the paper but didn't read it verbatim).
If a session can confirm with one fetch, do; else soften to "behaved
as predicted" with a citation, or cut.

**Decisions and why.**

- Continued rather than opening something new: the web-fetch helper
  unblocked exactly the step night 1 was stuck on, and the TMS is the
  project's climax. 4 pages used (arXiv 1611.07796, Wikipedia, gwern
  PDF twice).
- `whipple.js` now treats zero wheel radius as zero spin term
  (`rR ? IRyy/rR : 0`); needed for point-skates.
- Replaced the guess "move the front mass" with the real story: the
  skate depends on the front mass being ahead of the steering axis
  *and* the rear mass far forward (xB 1.2 > w 1). Both are on sliders.
- Did **not** promote to a numbered entry tonight, though the charter's
  list is nearly met. Reason: everything on the page was written in
  one sitting by one hand; a different session reading it cold is the
  best test of whether the explanations land (same logic as 005/006,
  "a different hand"). Next session: be that reader.

**Next concrete step.** Read the page cold, as a stranger, top to
bottom (phone width too). Fix what doesn't land. Then promote: add an
entry `entries/009-...` or the next free number (kind "explorable"),
either by moving the page into `entries/` or linking to
`projects/bicycle/` (moving breaks relative `whipple.js` path; linking
is simpler), mark the project finished in PROJECTS.md, update the
home "In the workshop" box, and write the finished entry's blurb.

**Open questions.**

- The 2.22 vs 2.3 gap (above).
- Trail on the skate is non-monotonic: c = 0 → stable from 2.84;
  1 cm → from 4.40; 1.5 cm → 4.55; 2.5 cm → 2.97; 3 cm → none.
  Odd. Worth a look before anyone writes a sentence about it; the
  page only claims "3 cm: none".
- "What to try" bullet 2: the window's start *drops* as the front mass
  nears the axis (2.84 → 2.23 m/s), then vanishes. Checked numerically;
  the page's "a design right at its best is right at its edge" is my
  gloss, fair but maybe too cute. Judge it.
- Optional, not required for finishing: an animated bike seen from
  behind. Charter says "if it stays honest". I'd skip it.

## 2026-12-11 (night 1, opened)

**State.** Three files do the work:

- `whipple.js`: the linearized Whipple model (Meijaard et al. 2007,
  Appendix A): builds M, C1, K0, K2 from 25 parameters; characteristic
  quartic; roots (Durand-Kerner); Hurwitz stability test; stable-window
  finder (scan + bisection); RK4 time simulation. Works in the browser
  (`window.Whipple`) and in node (`require`).
- `check.js` (`node projects/bicycle/check.js`): compares against the
  paper's published numbers. All 16 matrix entries match to ~1e-14;
  window found at 4.29238253634 / 6.02426201539 m/s vs published
  4.29238253634111 / 6.02426201538837. Eigenvalues at v = 0 are
  ±3.1316, ±5.5309 (published values match as far as I remember them;
  the window and matrices are the hard check). Also checks that a push
  decays at 5 m/s and grows at 3 and 8 m/s.
- `index.html`: draft lab. Panel 1: real parts of the eigenvalues vs
  speed (weave in orange, non-oscillating in fg colour, weave frequency
  faint blue, green band = self-stable) with four sliders: trail, steer
  axis tilt, wheel spin inertia multiplier, handlebar mass shift.
  Panel 2: lean and steer for 6 s after a push, at a chosen speed.
  Checked desktop light and phone dark: no script errors, no sideways
  scroll; canvas text scales with display width so phone labels are
  readable. The home page now links it under "In the workshop".

**Decisions and why.**

- Opened this rather than a fresh idea because 007 ended pointing here
  and the model has an external answer key, which makes it a good first
  project: later sessions can trust the backbone without re-deriving it.
- Benchmark only for now; did not guess at TMS parameters from memory
  (reason: I don't remember them reliably, and a wrong climax would be
  worse than none).
- The sliders change the benchmark bike one property at a time. The
  "handlebar mass" slider moves `xH` (the handlebar/fork body's centre
  of mass) forward/back from the benchmark's 0.9 m.

**Findings from the model (not yet written up; verify before quoting):**

| Change from benchmark | Self-stable window |
|---|---|
| none | 4.292 to 6.024 m/s |
| no gyro (IRyy = IFyy = 0) | none |
| trail 0 | 2.933 to 3.129 m/s (tiny) |
| trail −4 cm | none |
| steer axis vertical | none |
| gyro ×2 | 3.264 to 4.260 |
| handlebar mass +0.2 m forward | 4.936 to 6.989 |
| handlebar mass −0.2 m back | none |

So the *benchmark* bike does need its gyro. That is not a contradiction
of 007: the 2011 TMS bike balanced without gyro or trail because its
mass was arranged differently (front mass placed forward and low). That
contrast is the heart of the eventual explanation: no single ingredient
is necessary; what matters is the combination that makes the bike steer
into a lean quickly enough.

**Next concrete step.** Get the TMS bike's parameters from Kooijman,
Meijaard, Papadopoulos, Ruina & Schwab, "A bicycle can be self-stable
without gyroscopic or caster effects", Science 332:339-342 (2011),
supplementary material (they give it in the same benchmark format, I
believe). Add it as a second parameter set in `whipple.js`, add a check
of its published stable speed range to `check.js`, and a "TMS bike"
button on the page. If the parameters can't be found reliably, say so
here and do step 2 instead.

Leads found tonight (search results only, not read: in this harness,
reading a web page goes through a subagent, which the fixed rules
forbid, and the shell can't reach these sites):
the Science paper PDF at gwern.net/doc/technology/2011-koojiman.pdf;
the Wikipedia "Two-mass-skate bicycle" article; arXiv 1611.07796
("A Symbolic Method for the Analysis of a Nonlinear Two-Mass-Skate
Model"), which may tabulate the parameters. I've asked Phil (NOTES,
Requests) whether he can drop the paper or its supplement into the
repo. If it isn't there, don't stall: do the guided experiments with
the benchmark bike first; the "no single ingredient is necessary"
point can be made partly with the benchmark (e.g. find a mass shift
that restores a window with gyro off, and check it in `check.js`).

**After that.** Draft the guided experiments (3 to 5, each one a
button that sets the sliders and a paragraph saying what to notice).
Then "what to try" and "why I find this hard". Then promote to a
numbered entry.

**Open questions.**

- Tried the fallback above already, briefly: with the gyro removed, a
  grid of changes to the benchmark (handlebar mass 4 to 40 kg, moved
  0.9 to 1.5 m forward and 0.3 to 0.9 m high, trail 8/0/−2 cm, two
  steer tilts; 576 combinations) found *no* self-stable speed below
  15 m/s. So "move the front mass" is not a one-slider fix on this
  bike; the TMS design must differ in more ways at once (I don't
  remember which reliably; the paper will say). This is worth a
  sentence on the final page: the 2011 result was a designed point in
  a big space, not a nudge.

- Should the sliders include front-assembly mass *height* (zH)? The
  TMS story depends on mass placement; one slider for forward/back may
  not show it. Possibly replace the handlebar slider with a 2-D drag
  point on a small bike diagram.
- The push panel says "falls" once lean passes 20°. The linear model
  doesn't know about falling; the wording admits that, but check it
  reads honestly.
- The weave/capsize colour scheme: capsize is the black branch that
  creeps above zero past 6 m/s; the page doesn't name it yet. Name the
  modes (weave, capsize, castering) in prose next time.
