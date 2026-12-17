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

// Chapter 2 (survivorship). Funds: yearly excess return = skill*a + noise*luck,
// close the first year the running total drops below -floor. 10 years.
{
  const T = 10, noise = 8;
  function run(n, seed, skill, floor) {
    const pop = P.make(n, seed), L = P.luck(n, T, seed);
    const r = P.survive(pop, L, T, { skill, noise, floor });
    let k = 0, ret = 0, sk = 0;
    for (let i = 0; i < n; i++) if (r.open[i]) { k++; ret += r.total[i] / T; sk += skill * pop.a[i]; }
    return { share: k / n, survRet: ret / k, fy: r.fundYearMean, survSkill: sk / k };
  }
  console.log('Chapter 2 (survivorship), 1,000,000 simulated funds, noise 8%/yr, 10 years:');
  for (const skill of [0, 1]) for (const floor of [10, 20, 30, 50, Infinity]) {
    const x = run(1000000, 3, skill, floor);
    console.log(`  skill sd ${skill}%, close below -${floor}%: open ${(x.share*100).toFixed(1)}%, survivors avg ${x.survRet.toFixed(2)}%/yr, all fund-years ${x.fy.toFixed(2)}%/yr, survivors' true skill ${x.survSkill.toFixed(2)}%/yr`);
  }
  console.log('Page default (n=1000, seed 1, skill sd 1%, floor 20%):');
  const d = run(1000, 1, 1, 20);
  console.log(`  open ${(d.share*1000).toFixed(0)}, survivors ${d.survRet.toFixed(2)}, fund-years ${d.fy.toFixed(2)}, survivors' skill ${d.survSkill.toFixed(2)}`);
}

// Chapter 1, "either" door, exact (found in open time 2026-12-14, moved here 12-15).
// Admitted = all but the corner a<c, b<c, with Phi(c)^2 = 1 - q.
function rEither(q) {
  const F = Math.sqrt(1 - q), c = invPhi(F), f = phi(c);
  const m = f * F / q, Ea2 = (1 - F * (F - c * f)) / q, Eab = -f * f / q;
  return (Eab - m * m) / (Ea2 - m * m);
}
console.log('Chapter 1, filter on either one, exact:');
for (const q of [0.5, 0.25, 0.1, 0.05, 0.02, 0.0001]) console.log(`  keep ${q * 100}%: r = ${rEither(q).toFixed(3)}`);
console.log('  (filter on the total at 0.01%: r =', rSum(0.0001).toFixed(3) + ')');

// Chapter 3 (winner's curse / replication). Truth a, original estimate
// e = a + sigma*b, replication = a + sigma*c (fresh luck). Publish the top
// fraction q by e. Exact: among the published, mean(a)/mean(e) = 1/(1+sigma^2)
// for ANY q, because E[a | e] = e/(1+sigma^2) is linear in e.
{
  const n = 1000000, pop = P.make(n, 11), L = P.luck(n, 1, 11);
  console.log('Chapter 3 (replication), 1,000,000 simulated studies:');
  for (const sigma of [0.5, 1, 2]) for (const q of [0.5, 0.2, 0.05]) {
    const e = Float64Array.from(pop.a, (a, i) => a + sigma * pop.b[i]);
    const { keep } = P.topFraction(e, q);
    let k = 0, se = 0, sa = 0, sr = 0;
    for (let i = 0; i < n; i++) if (keep[i]) { k++; se += e[i]; sa += pop.a[i]; sr += pop.a[i] + sigma * L[i]; }
    console.log(`  noise ${sigma}, publish ${q * 100}%: original ${(se / k).toFixed(3)}, replication ${(sr / k).toFixed(3)}, truth ${(sa / k).toFixed(3)}, ratio ${(sr / se).toFixed(3)} (exact ${(1 / (1 + sigma * sigma)).toFixed(3)})`);
  }
  const p = P.make(1000, 1), l = P.luck(1000, 1, 1);
  const e = Float64Array.from(p.a, (a, i) => a + p.b[i]);
  const { keep } = P.topFraction(e, 0.2);
  let k = 0, se = 0, sr = 0;
  for (let i = 0; i < 1000; i++) if (keep[i]) { k++; se += e[i]; sr += p.a[i] + l[i]; }
  console.log(`  page default (n=1000, seed 1, noise 1, publish 20%): original ${(se / k).toFixed(2)}, replication ${(sr / k).toFixed(2)}, ratio ${(sr / se).toFixed(2)}`);
}

// Chapter 3 caveat (found 2026-12-15): the steady ratio needs bell-shaped truths.
// World where 80% of true effects are exactly 0 and 20% are N(0, 5) (variance 1 overall).
{
  const n = 400000, pop = P.make(n, 5), L = P.luck(n, 1, 5), r = P.rng(99);
  const a = new Float64Array(n);
  for (let i = 0; i < n; i++) a[i] = r() < 0.2 ? pop.a[i] * Math.sqrt(5) : 0;
  console.log('Chapter 3, mostly-zero world (400,000 studies, noise 1):');
  for (const q of [0.5, 0.2, 0.05, 0.01]) {
    const e = Float64Array.from(a, (x, i) => x + pop.b[i]);
    const { keep } = P.topFraction(e, q);
    let se = 0, sr = 0, z = 0, k = 0;
    for (let i = 0; i < n; i++) if (keep[i]) { k++; se += e[i]; sr += a[i] + L[i]; if (a[i] === 0) z++; }
    console.log(`  publish ${q * 100}%: repeat/first ${(sr / se).toFixed(2)}, published with zero true effect ${(100 * z / k).toFixed(0)}%`);
  }
}

// Essay spine (found 2026-12-15 open time): record / truth = 1 + noise^2/(T*spread^2)
// among those let through, for ANY door that sees only the record, when truths are bell-shaped.
{
  const T = 10, n = 400000;
  console.log('Chapter 2 vs formula 1 + noise^2/T (skill spread 1):');
  for (const [noise, floor] of [[8, 20], [8, 10], [8, 30], [8, 50], [4, 20], [16, 40]]) {
    const pop = P.make(n, 3), L = P.luck(n, T, 3);
    const r = P.survive(pop, L, T, { skill: 1, noise, floor });
    let ret = 0, sk = 0;
    for (let i = 0; i < n; i++) if (r.open[i]) { ret += r.total[i] / T; sk += pop.a[i]; }
    console.log(`  noise ${noise}, floor ${floor}: simulated ${(ret / sk).toFixed(2)}, formula ${(1 + noise * noise / T).toFixed(2)}`);
  }
}

// Chapter 5 (range restriction). Performance = a + b (test a, everything else b).
// Hire the top fraction q by a. Var(a | hired) = v (truncated normal), Var(b) = 1,
// so r(a, a+b | hired) = sqrt(v / (v + 1)). Everyone: 1/sqrt(2) = 0.707.
function vTop(q) { const z = invPhi(1 - q), lam = phi(z) / q; return 1 + z * lam - lam * lam; }
console.log('Chapter 5 (range restriction), exact:');
for (const q of [1, 0.5, 0.25, 0.1, 0.05, 0.02]) {
  const v = q === 1 ? 1 : vTop(q);
  console.log(`  hire ${q * 100}%: r(test, performance) = ${Math.sqrt(v / (v + 1)).toFixed(3)}, slope = 1 (always)`);
}
{
  const p = P.make(1000, 1), y = Float64Array.from(p.a, (a, i) => a + p.b[i]);
  for (const q of [0.5, 0.1]) {
    const { keep } = P.topFraction(p.a, q);
    console.log(`  page default (seed 1), hire ${q * 100}%: r = ${P.corr(p.a, y, keep).toFixed(3)}`);
  }
}

// Chapter 4 (Simpson's), added 2026-12-16. a = severity, b = other reasons.
// A takes a + b > 0; recover if -a + bonus*[A] + luck > 0.
// True effect of A (everyone at A minus everyone at B): -a + luck ~ N(0, 2),
// so Phi(bonus/sqrt 2) - 1/2 exactly.
{
  const n = 400000, pop = P.make(n, 4), L = P.luck(n, 1, 4);
  console.log('Chapter 4 (Simpson), 400,000 patients, seed 4:');
  for (const bonus of [0, 0.3, 0.6]) {
    const h = P.hospitals(pop, L, bonus);
    const parts = [];
    for (const G of [1, 2, 4, 8, 16, 64]) {
      const c = P.compareInGroups(pop, h, G);
      parts.push(`${G}: ${c.gap >= 0 ? '+' : ''}${c.gap.toFixed(3)} (sicker ${c.sickGap.toFixed(2)})`);
    }
    console.log(`  bonus ${bonus}: true effect +${(Phi(bonus / Math.SQRT2) - 0.5).toFixed(3)}; A minus B by groups: ${parts.join(', ')}`);
    const c2 = P.compareInGroups(pop, h, 2);
    console.log(`    two groups: mild A ${c2.groups[0].rA.toFixed(2)} B ${c2.groups[0].rB.toFixed(2)}; severe A ${c2.groups[1].rA.toFixed(2)} B ${c2.groups[1].rB.toFixed(2)}`);
    const c1 = P.compareInGroups(pop, h, 1).groups[0];
    console.log(`    overall: A ${c1.rA.toFixed(2)} B ${c1.rB.toFixed(2)}`);
  }
  // Page default: 20,000 patients, seed 1.
  const p = P.make(20000, 1), l = P.luck(20000, 1, 1);
  for (const bonus of [0.3, 0.6]) {
    const h = P.hospitals(p, l, bonus);
    const g = [1, 2, 4, 8, 16].map(G => P.compareInGroups(p, h, G).gap.toFixed(3));
    console.log(`  page default (20,000, seed 1) bonus ${bonus}: gaps by 1/2/4/8/16 groups ${g.join(' ')}`);
  }
}
