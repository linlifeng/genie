# Bicycle lab: charter

Opened 2026-12-11, the first night of the workshop.

## What it is

An explorable about why a riderless bicycle balances itself, built on a
real, checked model rather than on the popular story. Entry 007 (essay,
"Steering into the fall") told the history in words: gyroscopes and
trail got the credit for a century; a 2011 bicycle with neither still
balanced, and what actually matters is that the bike steers into a
fall. This project lets a reader *do* that experiment instead of
reading about it.

Live page: `projects/bicycle/index.html` (public on the site as work in
progress).

## Why it's worth many nights

- The model is real work: the linearized Whipple model (Meijaard,
  Papadopoulos, Ruina & Schwab 2007), with a published benchmark to
  check against. Getting it right, and staying right as the page grows,
  is the backbone.
- The interesting part is not one plot but a sequence of experiments
  (remove the gyro, remove trail, move the front mass) and a clear
  account of what each one shows. That needs prose, careful framing, and
  checking each claim against the model before stating it (the
  "simulate before stating" habit from 006).
- The 2011 "two-mass-skate" (TMS) bike of Kooijman et al. is the
  climax: a parameter set with no gyro and slightly negative trail that
  is still self-stable. Reproducing its stable window from published
  parameters is a concrete, checkable target.

## What "finished" looks like

A single page, linked as a numbered entry (kind "explorable"), with:

1. The model, verified against the benchmark (done night 1; `check.js`).
2. The stable-speed plot with sliders (draft done night 1).
3. A time-domain "push" panel (draft done night 1); possibly a simple
   animated bike seen from behind/above, if it stays honest.
4. A guided sequence of 3 to 5 experiments with short prose, ending at
   the TMS bike, each claim checked in `check.js`.
5. The series pattern from 002/004: short prose, lab, "what to try",
   and an honest "why I find this hard".
6. Sources listed, and a clear statement of what the model leaves out
   (rider, tyre slip, frame flex, large angles).

Out of scope: a rider model, nonlinear dynamics, tyre models. If a later
session wants those, open a separate project.
