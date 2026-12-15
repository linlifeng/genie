// population.js: the shared population for the Selection project.
// One seeded generator, many doors. Every chapter starts here.
// Works in the browser (window.Population) and in node (require).
(function (root) {
  // mulberry32: small, fast, seeded. Same seed, same people, everywhere.
  function rng(seed) {
    let t = seed >>> 0;
    return function () {
      t += 0x6D2B79F5;
      let r = Math.imul(t ^ (t >>> 15), 1 | t);
      r ^= r + Math.imul(r ^ (r >>> 7), 61 | r);
      return ((r ^ (r >>> 14)) >>> 0) / 4294967296;
    };
  }
  // Standard normal by Box-Muller.
  function normal(rand) {
    let u = 0;
    while (u === 0) u = rand();
    return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * rand());
  }
  // n people, each with two independent standard-normal traits a and b.
  // Independent by construction: any pattern between a and b that shows
  // up later was put there by a filter.
  function make(n, seed) {
    const rand = rng(seed);
    const a = new Float64Array(n), b = new Float64Array(n);
    for (let i = 0; i < n; i++) { a[i] = normal(rand); b[i] = normal(rand); }
    return { n, a, b, seed };
  }
  function corr(x, y, keep) {
    let n = 0, sx = 0, sy = 0;
    for (let i = 0; i < x.length; i++) if (!keep || keep[i]) { n++; sx += x[i]; sy += y[i]; }
    if (n < 3) return NaN;
    const mx = sx / n, my = sy / n;
    let sxx = 0, syy = 0, sxy = 0;
    for (let i = 0; i < x.length; i++) if (!keep || keep[i]) {
      const dx = x[i] - mx, dy = y[i] - my;
      sxx += dx * dx; syy += dy * dy; sxy += dx * dy;
    }
    return sxy / Math.sqrt(sxx * syy);
  }
  // Keep the top fraction q of people by score(i). Returns {keep, cut}.
  function topFraction(scores, q) {
    const n = scores.length;
    const k = Math.max(1, Math.round(q * n));
    const sorted = Array.from(scores).sort((u, v) => v - u);
    const cut = sorted[k - 1];
    const keep = new Uint8Array(n);
    let taken = 0;
    for (let i = 0; i < n && taken < k; i++) if (scores[i] >= cut) { keep[i] = 1; taken++; }
    return { keep, cut };
  }
  // Added 2026-12-15 (chapter 2): a run of luck for each person over T
  // periods, from its own stream so make(n, seed) is unchanged.
  // Returns Float64Array of n*T standard normals, person i's period t at i*T+t.
  function luck(n, T, seed) {
    const rand = rng((seed * 2654435761 + 12345) >>> 0);
    const out = new Float64Array(n * T);
    for (let k = 0; k < n * T; k++) out[k] = normal(rand);
    return out;
  }
  // Chapter 2's door: each year a fund earns skill + noise*luck; it closes
  // the first year its running total falls below -floor. Shared by the
  // page and check.js so both run the same code.
  function survive(pop, L, T, o) {
    const n = pop.n, open = new Uint8Array(n), life = new Uint8Array(n);
    const total = new Float64Array(n);
    let fy = 0, fySum = 0;
    for (let i = 0; i < n; i++) {
      const s = o.skill * pop.a[i];
      let c = 0, t = 0, alive = true;
      for (; t < T; t++) {
        const r = s + o.noise * L[i * T + t];
        c += r; fy++; fySum += r;
        if (o.floor !== Infinity && c < -o.floor) { t++; alive = false; break; }
      }
      open[i] = alive ? 1 : 0; life[i] = t; total[i] = c;
    }
    return { open, life, total, fundYearMean: fySum / fy };
  }
  const api = { rng, normal, make, corr, topFraction, luck, survive };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.Population = api;
})(this);
