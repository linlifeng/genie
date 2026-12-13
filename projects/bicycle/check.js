// Check whipple.js against the published benchmark numbers (Meijaard et al. 2007, Table 2 / eq. 2).
// Run: node projects/bicycle/check.js
const W = require('./whipple.js');
const p = W.BENCHMARK, m = W.matrices(p);
const ref = {
  M: [[80.81722, 2.31941332208709], [2.31941332208709, 0.29784188199686]],
  K0: [[-80.95, -2.59951685249872], [-2.59951685249872, -0.80329488458618]],
  K2: [[0, 76.59734589573222], [0, 2.65431523794604]],
  C1: [[0, 33.86641391492494], [-0.85035641456978, 1.68540397397560]],
  vw: 4.29238253634111, vc: 6.02426201538837,
};
let worst = 0;
for (const k of ['M', 'K0', 'K2', 'C1']) for (let i = 0; i < 2; i++) for (let j = 0; j < 2; j++) {
  const err = Math.abs(m[k][i][j] - ref[k][i][j]);
  worst = Math.max(worst, err);
  if (err > 1e-9) console.log('MISMATCH', k, i, j, m[k][i][j], ref[k][i][j]);
}
console.log('largest matrix error:', worst.toExponential(2));
const edges = W.stableWindow(m, p.g);
console.log('stability edges:', edges.map(e => `${e.v.toFixed(11)} (${e.entering ? 'enters' : 'leaves'})`).join(', '));
console.log('expected: vw =', ref.vw, ' vc =', ref.vc);
for (const v of [0, 1, 2, 3, 4, 5, 6, 7, 8, 10]) {
  const ev = W.eigenvalues(m, v, p.g).map(z => z.im ? `${z.re.toFixed(4)}${z.im > 0 ? '+' : '-'}${Math.abs(z.im).toFixed(4)}i` : z.re.toFixed(4));
  console.log(`v=${v}`.padEnd(6), ev.join('  '));
}

// Time response sanity: inside the window a push decays, outside it grows.
// Expected decay/growth follows the largest real eigenvalue.
for (const v of [3, 5, 8]) {
  const s = W.simulate(m, v, p.g, [0, 0, 0.5, 0], 10);
  const amp = a => Math.max(...a.map(Math.abs));
  const n = s.lean.length, early = amp(s.lean.slice(0, n / 5)), late = amp(s.lean.slice(-n / 5));
  const top = W.eigenvalues(m, v, p.g)[0].re;
  console.log(`push at v=${v}: lean peak first 2 s ${early.toFixed(4)} rad, last 2 s ${late.toFixed(4)} rad; largest real eigenvalue ${top.toFixed(3)}`);
}

// The two-mass-skate bicycles (Kooijman et al. 2011). Published thresholds are rounded,
// and TMS_BUILT's numbers came through a summarizer (see whipple.js), so these are loose checks.
for (const [name, q, pub] of [['TMS_PAPER', W.TMS_PAPER, 'about 2.8 (Kooijman SOM); "v_cr ≃ 2.85" (Ricci & Frosali)'],
                              ['TMS_BUILT', W.TMS_BUILT, '"greater than 2.3 m/s" (Kooijman, main text)']]) {
  const mm = W.matrices(q), e = W.stableWindow(mm, q.g, 15);
  console.log(`${name}: stability edges`, e.map(x => `${x.v.toFixed(3)} (${x.entering ? 'enters' : 'leaves'})`).join(', ') || 'none', '| published:', pub);
  const nogyro = W.stableWindow(W.matrices({ ...q, IRyy: 0, IFyy: 0 }), q.g, 15);
  console.log(`  with spin inertia removed entirely:`, nogyro.map(x => x.v.toFixed(3)).join(', ') || 'none');
}

// Claim for the guided experiments: on TMS_PAPER, self-stability (any speed up to 15 m/s) is lost
// when the front mass moves back past the steering axis. Find the edge by bisection on xH.
{
  const q = W.TMS_PAPER, any = xH => W.stableWindow(W.matrices({ ...q, xH }), q.g, 15).length > 0;
  let lo = 0.9, hi = 1.02; // lo: none, hi: some
  for (let i = 0; i < 40; i++) { const mid = (lo + hi) / 2; any(mid) ? hi = mid : lo = mid; }
  const axis = q.w + q.c + q.zH * Math.tan(q.lambda); // steer axis x at the front mass's height (z down)
  console.log(`TMS_PAPER: stability lost when front mass x < ${hi.toFixed(5)} m; steering axis at that height x = ${axis.toFixed(5)} m`);
}

// TMS_PAPER against the SOM's printed characteristic polynomial (Kooijman et al. 2011 SOM, Fig. 7.2b):
// A s^4 + B s^3 + C s^2 + D s + E with A = 0.0022326, B = 0.025007 v, C = 0.029770 v^2 - 0.10436,
// D = 0.26275 v, E = 1.1808. These match if g = 9.80665 (standard gravity) rather than 9.81.
{
  const mm = W.matrices(W.TMS_PAPER), g = 9.80665;
  const pub = v => [0.0022326, 0.025007 * v, 0.029770 * v * v - 0.10436, 0.26275 * v, 1.1808];
  let worst = 0;
  for (const v of [0.5, 1, 2, 3, 5]) {
    const a = W.charPoly(mm, v, g), b = pub(v);
    for (let i = 0; i < 5; i++) if (b[i]) worst = Math.max(worst, Math.abs(a[i] - b[i]) / Math.abs(b[i]));
  }
  console.log(`TMS_PAPER characteristic polynomial vs SOM Fig. 7.2b (g = 9.80665): largest relative difference ${worst.toExponential(2)} (printed values have 5 significant figures)`);
}

// Every number quoted in the page's experiments and "what to try" (rerun 2026-12-13 by a cold reader),
// plus the sensitivity checks behind the TMS_BUILT 2.22 vs 2.3 note.
{
  const win = (name, mod) => {
    const p = Object.assign({}, W[name]); mod(p, W[name]); const m = W.matrices(p);
    let s = W.stable(m, 0, p.g) ? 0 : null; const out = [];
    for (const e of W.stableWindow(m, p.g, 10, 2000)) { if (e.entering) s = e.v; else { out.push(`${s.toFixed(2)}-${e.v.toFixed(2)}`); s = null; } }
    if (s !== null) out.push(`${s.toFixed(2)}-10+`);
    return out.join(', ') || 'none';
  };
  const rows = [
    ['exp1 benchmark, no spin', 'BENCHMARK', p => { p.IRyy = 0; p.IFyy = 0; }, 'none'],
    ['exp2 benchmark, trail 0', 'BENCHMARK', p => { p.c = 0; }, '~2.9-3.1'],
    ['exp2 benchmark, trail -1 cm', 'BENCHMARK', p => { p.c = -0.01; }, 'none'],
    ['exp3 skate on paper', 'TMS_PAPER', () => {}, '2.84-10+'],
    ['exp4 skate, front mass -4 cm', 'TMS_PAPER', (p, B) => { p.xH = B.xH - 0.04; }, 'none'],
    ['exp5 skate, trail 3 cm', 'TMS_PAPER', p => { p.c = 0.03; }, 'none'],
    ['exp5 skate, trail 3 cm, mass carried', 'TMS_PAPER', (p, B) => { p.c = 0.03; p.xH = B.xH + 0.03; }, 'none'],
    ['exp5 skate, trail 2.5 cm', 'TMS_PAPER', p => { p.c = 0.025; }, 'survives'],
    ['exp5 skate, rear mass -20 cm', 'TMS_PAPER', (p, B) => { p.xB = B.xB - 0.2; }, 'none'],
    ['exp5 skate, vertical axis', 'TMS_PAPER', p => { p.lambda = 0; }, 'none'],
    ['try1 benchmark, spin x3', 'BENCHMARK', (p, B) => { p.IRyy = 3 * B.IRyy; p.IFyy = 3 * B.IFyy; }, '~2.7-3.5'],
    ['try2 skate, front mass -2 cm', 'TMS_PAPER', (p, B) => { p.xH = B.xH - 0.02; }, '2.54-10+'],
    ['try2 skate, front mass -3.5 cm', 'TMS_PAPER', (p, B) => { p.xH = B.xH - 0.035; }, '2.27-10+'],
    ['try3 skate, trail -0.3 cm', 'TMS_PAPER', p => { p.c = -0.003; }, '1.75'],
    ['try3 skate, trail -0.5 cm', 'TMS_PAPER', p => { p.c = -0.005; }, 'none'],
    ['try3 skate, trail 1.5 cm', 'TMS_PAPER', p => { p.c = 0.015; }, '4.55'],
    ['try3 skate, trail 2.7 cm', 'TMS_PAPER', p => { p.c = 0.027; }, '~1.75'],
    ['try3 skate, trail 2.75 cm', 'TMS_PAPER', p => { p.c = 0.0275; }, 'none'],
    ['built, lambda 7.5 deg', 'TMS_BUILT', p => { p.lambda = 7.5 * Math.PI / 180; }, '2.30-10+'],
    ['built, front mass +1.5 cm', 'TMS_BUILT', (p, B) => { p.xH = B.xH + 0.015; }, '2.30-10+'],
    ['built, IHxz sign flipped', 'TMS_BUILT', p => { p.IHxz = -p.IHxz; }, '2.34-10+'],
  ];
  console.log('Page claims (model | page says):');
  for (const [label, name, mod, says] of rows) console.log(`  ${label.padEnd(38)} ${win(name, mod).padEnd(14)} | ${says}`);
}

// Why the skate's band starts lowest next to its edges (found 2026-12-13, open time). On the skate the
// characteristic polynomial is A s^4 + b v s^3 + (C0 + C2 v^2) s^2 + d v s + E, with E independent of v.
// Hurwitz (BCD - AD^2 - B^2 E > 0) gives the weave onset v^2 = (A d^2 + b^2 E - b d C0) / (b d C2):
// smaller E, lower onset; E = 0 is the edge where stability is lost at every speed.
{
  console.log('Skate onset speed from the Hurwitz formula vs. bisection:');
  for (const [label, mod] of [['as published', () => {}], ['front mass -3.5 cm', (p, B) => { p.xH = B.xH - 0.035; }],
    ['trail -0.3 cm', p => { p.c = -0.003; }], ['trail 1.5 cm', p => { p.c = 0.015; }], ['trail 2.7 cm', p => { p.c = 0.027; }]]) {
    const p = Object.assign({}, W.TMS_PAPER); mod(p, W.TMS_PAPER); const m = W.matrices(p);
    const k0 = W.charPoly(m, 0, p.g), k1 = W.charPoly(m, 1, p.g);
    const A = k0[0], b = k1[1], d = k1[3], C0 = k0[2], C2 = k1[2] - k0[2], E = k0[4], E2 = k1[4] - k0[4];
    const vw = Math.sqrt((A * d * d + b * b * E - b * d * C0) / (b * d * C2));
    const e = W.stableWindow(m, p.g, 15, 3000).find(x => x.entering);
    console.log(`  ${label.padEnd(20)} E ${E.toFixed(4)} (v^2 part ${E2.toExponential(0)})  formula ${vw.toFixed(3)}  bisection ${e ? e.v.toFixed(3) : 'none'}`);
  }
}
// E is exactly zero where the front mass reaches the steering axis (x = 0.98250 m at its height):
{
  const E = x => { const p = Object.assign({}, W.TMS_PAPER); p.xH = x; return W.charPoly(W.matrices(p), 0, p.g)[4]; };
  let a = 0.97, b = 1.0; for (let i = 0; i < 50; i++) { const m = (a + b) / 2; (E(m) > 0) === (E(a) > 0) ? a = m : b = m; }
  console.log(`  skate: constant term E crosses zero at front mass x = ${a.toFixed(5)} m (steering axis there: 0.98250 m)`);
}
