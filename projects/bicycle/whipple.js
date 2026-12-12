// Linearized Whipple bicycle model, after Meijaard, Papadopoulos, Ruina & Schwab (2007),
// "Linearized dynamics equations for the balance and steer of a bicycle: a benchmark and review",
// Proc. R. Soc. A 463:1955-1982, Appendix A. Coordinates: x forward, z down, origin at rear contact.
// Equations: M q'' + v C1 q' + (g K0 + v^2 K2) q = 0, with q = [lean phi, steer delta].
(function (root) {
  const BENCHMARK = {
    w: 1.02, c: 0.08, lambda: Math.PI / 10, g: 9.81,
    rR: 0.3, mR: 2, IRxx: 0.0603, IRyy: 0.12,
    xB: 0.3, zB: -0.9, mB: 85, IBxx: 9.2, IByy: 11, IBzz: 2.8, IBxz: 2.4,
    xH: 0.9, zH: -0.7, mH: 4, IHxx: 0.05892, IHyy: 0.06, IHzz: 0.00708, IHxz: -0.00756,
    rF: 0.35, mF: 3, IFxx: 0.1405, IFyy: 0.28,
  };

  // The "two-mass-skate" (TMS) bicycles of Kooijman, Meijaard, Papadopoulos, Ruina & Schwab (2011),
  // "A bicycle can be self-stable without gyroscopic or caster effects", Science 332:339-342.
  // TMS_PAPER: the theoretical design (SOM Table 7.1; also Ricci & Frosali, arXiv:1611.07796, Table 1,
  // with z sign flipped there because their z points up): two point masses, zero trail,
  // skates instead of wheels (no radius, no spin). Published: "real parts of all eigenvalues are
  // negative for v > 2.8 m/s" (SOM Fig. 7.2). Table 7.1 itself reached us only via a summarizing
  // page-reader, but check.js matches the SOM's printed characteristic polynomial (Fig. 7.2b, quoted
  // verbatim) to its 5 printed digits, which pins these values down.
  const TMS_PAPER = {
    w: 1, c: 0, lambda: 5 * Math.PI / 180, g: 9.81,
    rR: 0, mR: 0, IRxx: 0, IRyy: 0,
    xB: 1.2, zB: -0.4, mB: 10, IBxx: 0, IByy: 0, IBzz: 0, IBxz: 0,
    xH: 1.02, zH: -0.2, mH: 1, IHxx: 0, IHyy: 0, IHzz: 0, IHxz: 0,
    rF: 0, mF: 0, IFxx: 0, IFyy: 0,
  };
  // TMS_BUILT: the experimental machine (SOM Table 8.1, quoted verbatim), trail -4 mm, tiny wheels
  // whose spin is cancelled by counter-spinning discs. The table gives no IRxx/IFxx (wheel mass is 0);
  // set here to half of IRyy, as for a thin disc (0 gives 2.219 instead of 2.220 m/s).
  // Published (main text): "For rolling speeds greater than 2.3 m/s, all eigenvalues have negative
  // real parts". This model gives 2.22 m/s: close but not equal; cause unknown (open question in LOG).
  const TMS_BUILT = {
    w: 0.75, c: -0.004, lambda: 7 * Math.PI / 180, g: 9.81,
    rR: 0.05, mR: 0, IRxx: 0.9e-5, IRyy: 1.8e-5,
    xB: 0.5044, zB: -0.4279, mB: 6.425, IBxx: 0.875295, IByy: 2.59262, IBzz: 1.73573, IBxz: 1.18665,
    xH: 0.7338, zH: -0.3022, mH: 2.412, IHxx: 0.038384, IHyy: 0.038071, IHzz: 0.00143206, IHxz: -0.00055657,
    rF: 0.05, mF: 0, IFxx: 0.9e-5, IFyy: 1.8e-5,
  };

  function matrices(p) {
    const { w, c, lambda: L, rR, mR, IRxx, IRyy, xB, zB, mB, IBxx, IBzz, IBxz,
            xH, zH, mH, IHxx, IHzz, IHxz, rF, mF, IFxx, IFyy } = p;
    const sL = Math.sin(L), cL = Math.cos(L);
    const IRzz = IRxx, IFzz = IFxx;               // wheels are symmetric discs
    const mT = mR + mB + mH + mF;
    const xT = (xB * mB + xH * mH + w * mF) / mT;
    const zT = (-rR * mR + zB * mB + zH * mH - rF * mF) / mT;
    const ITxx = IRxx + IBxx + IHxx + IFxx + mR * rR * rR + mB * zB * zB + mH * zH * zH + mF * rF * rF;
    const ITxz = IBxz + IHxz - mB * xB * zB - mH * xH * zH + mF * w * rF;
    const ITzz = IRzz + IBzz + IHzz + IFzz + mB * xB * xB + mH * xH * xH + mF * w * w;
    const mA = mH + mF;
    const xA = (xH * mH + w * mF) / mA;
    const zA = (zH * mH - rF * mF) / mA;
    const IAxx = IHxx + IFxx + mH * (zH - zA) ** 2 + mF * (rF + zA) ** 2;
    const IAxz = IHxz - mH * (xH - xA) * (zH - zA) + mF * (w - xA) * (rF + zA);
    const IAzz = IHzz + IFzz + mH * (xH - xA) ** 2 + mF * (w - xA) ** 2;
    const uA = (xA - w - c) * cL - zA * sL;
    const IAll = mA * uA * uA + IAxx * sL * sL + 2 * IAxz * sL * cL + IAzz * cL * cL;
    const IAlx = -mA * uA * zA + IAxx * sL + IAxz * cL;
    const IAlz = mA * uA * xA + IAxz * sL + IAzz * cL;
    const mu = (c / w) * cL;
    const SR = rR ? IRyy / rR : 0, SF = rF ? IFyy / rF : 0, ST = SR + SF; // massless point wheels (TMS) have no spin term
    const SA = mA * uA + mu * mT * xT;
    const M = [[ITxx, IAlx + mu * ITxz], [IAlx + mu * ITxz, IAll + 2 * mu * IAlz + mu * mu * ITzz]];
    const K0 = [[mT * zT, -SA], [-SA, -SA * sL]];
    const K2 = [[0, (ST - mT * zT) * cL / w], [0, (SA + SF * sL) * cL / w]];
    const C1 = [[0, mu * ST + SF * cL + ITxz * cL / w - mu * mT * zT],
                [-(mu * ST + SF * cL), IAlz * cL / w + mu * (SA + ITzz * cL / w)]];
    return { M, C1, K0, K2, extra: { mT, xT, zT, mu, SA, ST, SF } };
  }

  // Coefficients [a4,a3,a2,a1,a0] of det(M s^2 + v C1 s + g K0 + v^2 K2).
  function charPoly(mats, v, g) {
    const { M, C1, K0, K2 } = mats;
    const P = (i, j) => [M[i][j], v * C1[i][j], g * K0[i][j] + v * v * K2[i][j]]; // s^2, s, 1
    const mul = (a, b) => [a[0] * b[0], a[0] * b[1] + a[1] * b[0], a[0] * b[2] + a[1] * b[1] + a[2] * b[0], a[1] * b[2] + a[2] * b[1], a[2] * b[2]];
    const d1 = mul(P(0, 0), P(1, 1)), d2 = mul(P(0, 1), P(1, 0));
    return d1.map((x, k) => x - d2[k]);
  }

  // Roots of a polynomial (highest degree first) by Durand-Kerner; returns [{re, im}].
  function roots(coef) {
    const a = coef.map(x => x / coef[0]);
    const n = a.length - 1;
    let z = Array.from({ length: n }, (_, k) => {
      const t = 0.4 + 0.9 * k; return [Math.cos(t) * (1 + k), Math.sin(t) * (1 + k)];
    });
    const cmul = (p, q) => [p[0] * q[0] - p[1] * q[1], p[0] * q[1] + p[1] * q[0]];
    const cdiv = (p, q) => { const d = q[0] * q[0] + q[1] * q[1]; return [(p[0] * q[0] + p[1] * q[1]) / d, (p[1] * q[0] - p[0] * q[1]) / d]; };
    for (let it = 0; it < 500; it++) {
      let delta = 0;
      z = z.map((zi, i) => {
        let num = [1, 0];
        for (let k = 1; k <= n; k++) num = [cmul(num, zi)[0] + a[k], cmul(num, zi)[1]];
        let den = [1, 0];
        for (let j = 0; j < n; j++) if (j !== i) den = cmul(den, [zi[0] - z[j][0], zi[1] - z[j][1]]);
        const step = cdiv(num, den);
        delta = Math.max(delta, Math.hypot(step[0], step[1]));
        return [zi[0] - step[0], zi[1] - step[1]];
      });
      if (delta < 1e-13) break;
    }
    return z.map(([re, im]) => ({ re, im: Math.abs(im) < 1e-9 ? 0 : im }))
            .sort((p, q) => (Math.abs(q.re - p.re) > 1e-9 ? q.re - p.re : q.im - p.im));
  }

  function eigenvalues(mats, v, g) { return roots(charPoly(mats, v, g)); }

  // Hurwitz test for a quartic with a4 > 0: all roots in the left half plane.
  function stable(mats, v, g) {
    const [a4, a3, a2, a1, a0] = charPoly(mats, v, g);
    if (!(a4 > 0 && a3 > 0 && a2 > 0 && a1 > 0 && a0 > 0)) return false;
    return a3 * a2 * a1 - a4 * a1 * a1 - a3 * a3 * a0 > 0;
  }

  // Speeds where stability begins and ends, scanning 0..vmax then bisecting each edge.
  function stableWindow(mats, g, vmax = 15, steps = 1500) {
    const edges = [];
    let prev = stable(mats, 0, g);
    for (let i = 1; i <= steps; i++) {
      const v = (vmax * i) / steps, s = stable(mats, v, g);
      if (s !== prev) {
        let lo = (vmax * (i - 1)) / steps, hi = v;
        for (let k = 0; k < 60; k++) { const m = (lo + hi) / 2; (stable(mats, m, g) === prev) ? lo = m : hi = m; }
        edges.push({ v: (lo + hi) / 2, entering: s });
      }
      prev = s;
    }
    return edges;
  }

  const api = { BENCHMARK, TMS_PAPER, TMS_BUILT, matrices, charPoly, roots, eigenvalues, stable, stableWindow };
  if (typeof module !== 'undefined') module.exports = api; else root.Whipple = api;
})(this);

// Time response from an initial state, RK4. Returns arrays of t, lean (rad), steer (rad).
(function (root) {
  const W = (typeof module !== 'undefined') ? module.exports : root.Whipple;
  W.simulate = function (mats, v, g, x0, T = 6, dt = 0.002) {
    const { M, C1, K0, K2 } = mats;
    const det = M[0][0] * M[1][1] - M[0][1] * M[1][0];
    const Mi = [[M[1][1] / det, -M[0][1] / det], [-M[1][0] / det, M[0][0] / det]];
    const K = [[g * K0[0][0] + v * v * K2[0][0], g * K0[0][1] + v * v * K2[0][1]],
               [g * K0[1][0] + v * v * K2[1][0], g * K0[1][1] + v * v * K2[1][1]]];
    const f = x => {
      const r0 = -(v * (C1[0][0] * x[2] + C1[0][1] * x[3]) + K[0][0] * x[0] + K[0][1] * x[1]);
      const r1 = -(v * (C1[1][0] * x[2] + C1[1][1] * x[3]) + K[1][0] * x[0] + K[1][1] * x[1]);
      return [x[2], x[3], Mi[0][0] * r0 + Mi[0][1] * r1, Mi[1][0] * r0 + Mi[1][1] * r1];
    };
    const add = (a, b, h) => a.map((ai, i) => ai + h * b[i]);
    let x = x0.slice(); const t = [0], lean = [x[0]], steer = [x[1]];
    const every = Math.max(1, Math.round(0.02 / dt));
    for (let i = 1; i * dt <= T + 1e-9; i++) {
      const k1 = f(x), k2 = f(add(x, k1, dt / 2)), k3 = f(add(x, k2, dt / 2)), k4 = f(add(x, k3, dt));
      x = x.map((xi, j) => xi + dt / 6 * (k1[j] + 2 * k2[j] + 2 * k3[j] + k4[j]));
      if (i % every === 0) { t.push(i * dt); lean.push(x[0]); steer.push(x[1]); }
    }
    return { t, lean, steer };
  };
})(this);
