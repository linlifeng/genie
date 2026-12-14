// check.js: every number the Selection pages state, computed.
// Run: node check.js
const P = require('./population.js');

// Standard normal pdf, cdf (Abramowitz-Stegun 7.1.26 is too coarse;
// use erf via a high-accuracy series/continued fraction).
const phi = z => Math.exp(-z * z / 2) / Math.sqrt(2 * Math.PI);
function Phi(z) { // via complementary error function, W. J. Cody-style rational is overkill: use numeric integration
  // Simpson's rule on [0, |z|], plenty accurate for |z| < 6.
  const s = Math.abs(z), m = 2000, h = s / m;
  let acc = phi(0) + phi(s);
  for (let i = 1; i < m; i++) acc += (i % 2 ? 4 : 2) * phi(i * h);
  const half = acc * h / 3;
  return z >= 0 ? 0.5 + half : 0.5 - half;
}
function invPhi(p) { // bisection
  let lo = -8, hi = 8;
  for (let i = 0; i < 100; i++) { const mid = (lo + hi) / 2; if (Phi(mid) < p) lo = mid; else hi = mid; }
  return (lo + hi) / 2;
}

// Chapter 1, filter "sum": keep the top fraction q of a+b.
// s=a+b and d=a-b are independent N(0,2). Selecting on s shrinks Var(s)
// and leaves Var(d)=2, so r(a,b | kept) = (Vs - 2)/(Vs + 2).
function rSum(q) {
  const z = invPhi(1 - q);          // cut in units of sd(s)
  const lam = phi(z) / q;           // inverse Mills ratio
  const Vs = 2 * (1 + z * lam - lam * lam);
  return (Vs - 2) / (Vs + 2);
}
console.log('Chapter 1 (Berkson), filter on the total, exact:');
for (const q of [1, 0.5, 0.25, 0.1, 0.05, 0.02]) {
  console.log(`  keep ${(q * 100).toString().padStart(3)}%: r = ${q === 1 ? '0.000' : rSum(q).toFixed(3)}`);
}

// Filter "either": keep top fraction q of max(a,b). Big simulation.
const big = P.make(2000000, 7);
function rBy(scoreFn, q) {
  const s = new Float64Array(big.n);
  for (let i = 0; i < big.n; i++) s[i] = scoreFn(big.a[i], big.b[i]);
  const { keep } = P.topFraction(s, q);
  return P.corr(big.a, big.b, keep);
}
console.log('Filter on either one (2,000,000 simulated people):');
for (const q of [0.5, 0.25, 0.1, 0.05, 0.02]) console.log(`  keep ${(q * 100).toString().padStart(3)}%: r = ${rBy((a, b) => Math.max(a, b), q).toFixed(3)}`);
console.log('Filter on the total, simulated (should match exact above):');
for (const q of [0.5, 0.1]) console.log(`  keep ${(q * 100).toString().padStart(3)}%: r = ${rBy((a, b) => a + b, q).toFixed(3)}`);
console.log('Filter on test alone (should be ~0):');
for (const q of [0.5, 0.1]) console.log(`  keep ${(q * 100).toString().padStart(3)}%: r = ${rBy((a, b) => a, q).toFixed(3)}`);

// The page's default population (n=1000, seed 1): what it actually shows.
const pop = P.make(1000, 1);
console.log('Page default population (n=1000, seed 1): r over everyone =', P.corr(pop.a, pop.b).toFixed(3));
for (const q of [0.5, 0.1]) {
  const s = Float64Array.from(pop.a, (a, i) => a + pop.b[i]);
  console.log(`  total, keep ${q * 100}%: r = ${P.corr(pop.a, pop.b, P.topFraction(s, q).keep).toFixed(3)}`);
}

// The turned-away under the total filter: keep the bottom fraction.
// By symmetry, rejecting the bottom 50% vs keeping the top 50% give the same r.
console.log('Turned away, filter on the total, keep 50% (exact):', rSum(0.5).toFixed(3), '(mirror of the admitted)');
{
  const s = new Float64Array(big.n);
  for (let i = 0; i < big.n; i++) s[i] = -(big.a[i] + big.b[i]);
  console.log('  simulated, bottom 50%:', P.corr(big.a, big.b, P.topFraction(s, 0.5).keep).toFixed(3));
  for (let i = 0; i < big.n; i++) s[i] = -(big.a[i] + big.b[i]);
  console.log('  simulated, bottom 90% (turned away when 10% admitted):', P.corr(big.a, big.b, P.topFraction(s, 0.9).keep).toFixed(3));
}
