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
