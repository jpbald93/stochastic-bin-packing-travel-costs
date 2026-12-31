"""Checks the numerical claims in 'Stochastic bin packing with travel costs':
Table 1 (Next-Fit rates and stationary vectors exactly; configuration-LP values
exactly, cross-checked in floating point), the convex-order relations, the means,
the gaps, the threshold ratios, and the decimals of the closed forms of Theorem 8.
Run: python3 verify_bin_packing.py   (needs numpy and scipy; assertions must stay enabled)"""
from fractions import Fraction as Fr
import itertools
import math
import sys
import numpy as np
import scipy
from scipy.optimize import linprog
print(f"Python {sys.version.split()[0]}, NumPy {np.__version__}, SciPy {scipy.__version__}, __debug__ {__debug__}")


def nf_rate(dist, C=Fr(1)):
    """Exact Next-Fit trucks per box and the exact stationary vector of the load chain."""
    sizes = list(dist); states = set(); todo = list(sizes)
    while todo:
        l = todo.pop()
        if l in states: continue
        states.add(l)
        todo += [l + s if l + s <= C else s for s in sizes]
    states = sorted(states); idx = {s: i for i, s in enumerate(states)}; n = len(states)
    P = [[Fr(0)] * n for _ in range(n)]; opens = [Fr(0)] * n
    for l in states:
        for s, p in dist.items():
            if l + s <= C: P[idx[l]][idx[l + s]] += p
            else: P[idx[l]][idx[s]] += p; opens[idx[l]] += p
    A = [[P[j][i] - (1 if i == j else 0) for j in range(n)] for i in range(n)]
    A[-1] = [Fr(1)] * n; b = [Fr(0)] * n; b[-1] = Fr(1)
    for c in range(n):
        piv = next(r for r in range(c, n) if A[r][c] != 0)
        A[c], A[piv] = A[piv], A[c]; b[c], b[piv] = b[piv], b[c]
        for r in range(n):
            if r != c and A[r][c] != 0:
                f = A[r][c] / A[c][c]
                A[r] = [x - f * y for x, y in zip(A[r], A[c])]; b[r] -= f * b[c]
    pi = [b[i] / A[i][i] for i in range(n)]
    return sum(pi[i] * opens[i] for i in range(n)), {states[i]: pi[i] for i in range(n)}


def patterns(dist, C=Fr(1)):
    sizes = sorted(dist); confs = []
    def rec(i, rem, cur):
        if i == len(sizes):
            if any(cur): confs.append(tuple(cur))
            return
        for c in range(int(rem // sizes[i]) + 1):
            rec(i + 1, rem - c * sizes[i], cur + [c])
    rec(0, C, [])
    return sizes, confs


def opt_rate_exact(dist, C=Fr(1)):
    """Exact value of the configuration LP by vertex enumeration of its dual (two sizes)."""
    sizes, confs = patterns(dist, C)
    assert len(sizes) == 2, sizes
    p = [dist[s] for s in sizes]
    rows = [(Fr(c[0]), Fr(c[1]), Fr(1)) for c in confs]        # c0*y0 + c1*y1 <= 1
    rows += [(Fr(-1), Fr(0), Fr(0)), (Fr(0), Fr(-1), Fr(0))]   # y0, y1 >= 0
    best = None
    for (a1, b1, r1), (a2, b2, r2) in itertools.combinations(rows, 2):
        det = a1 * b2 - a2 * b1
        if det == 0: continue
        y1 = (r1 * b2 - r2 * b1) / det
        y2 = (a1 * r2 - a2 * r1) / det
        val = p[0] * y1 + p[1] * y2
        if best is not None and val <= best: continue
        if all(a * y1 + b * y2 <= c for a, b, c in rows):
            best = val
    return best


def opt_rate(dist, C=Fr(1)):
    """Floating-point configuration LP (cross-check of opt_rate_exact)."""
    sizes, confs = patterns(dist, C)
    r = linprog(np.ones(len(confs)), A_ub=-np.array(confs, float).T,
                b_ub=-np.array([float(dist[s]) for s in sizes]), bounds=(0, None), method="highs")
    assert r.success and r.status == 0, r.message
    return r.fun


def put(dist, t):
    """E[(t - X)_+] for the finite law dist."""
    return sum(p * max(Fr(0), t - s) for s, p in dist.items())


def assert_cx(F, G):
    """F <=_cx G: equal means and E[(t-X)_+] <= E[(t-Y)_+] at every support point
    (equivalent to E[(X-t)_+] <= E[(Y-t)_+] when the means are equal)."""
    assert sum(s * p for s, p in F.items()) == sum(s * p for s, p in G.items())
    for t in sorted(set(F) | set(G)):
        assert put(F, t) <= put(G, t), ("convex order fails", t)


claims = {
 # dist, NF rate, opt rate, gap, mean, decimal gap, stationary vector of the load chain
 "F_A": ({Fr(1,2): Fr(1,4), Fr(3,4): Fr(3,4)}, Fr(19,20), Fr(7,8), Fr(3,40), Fr(11,16), "0.0750",
         {Fr(1,2): Fr(1,5), Fr(3,4): Fr(3,4), Fr(1): Fr(1,20)}),
 "G_A": ({Fr(1,4): Fr(1,8), Fr(3,4): Fr(7,8)}, Fr(3711,4232), Fr(7,8), Fr(1,529), Fr(11,16), "0.0019",
         {Fr(1,4): Fr(8,529), Fr(1,2): Fr(1,529), Fr(3,4): Fr(456,529), Fr(1): Fr(64,529)}),
 "F_B": ({Fr(1,4): Fr(1,3), Fr(1,2): Fr(2,3)}, Fr(89,198), Fr(5,12), Fr(13,396), Fr(5,12), "0.0328",
         {Fr(1,4): Fr(7,66), Fr(1,2): Fr(25,66), Fr(3,4): Fr(13,66), Fr(1): Fr(21,66)}),
 "G_B": ({Fr(1,4): Fr(2,3), Fr(3,4): Fr(1,3)}, Fr(83,177), Fr(5,12), Fr(37,708), Fr(5,12), "0.0523",
         {Fr(1,4): Fr(12,59), Fr(1,2): Fr(8,59), Fr(3,4): Fr(21,59), Fr(1): Fr(18,59)}),
}
for name, (d, nf, op, gap, mu, dec, pi) in claims.items():
    got, pi_got = nf_rate(d)
    assert got == nf, (name, "Next-Fit", got)
    assert pi_got == pi, (name, "stationary vector", pi_got)
    ex = opt_rate_exact(d)
    assert ex == op, (name, "exact LP", ex)
    fl = opt_rate(d)
    diff = abs(fl - float(op))
    assert diff < 1e-9, (name, "float LP objective difference", diff)
    assert nf - ex == gap, (name, "gap", nf - ex)
    assert sum(s * p for s, p in d.items()) == mu, (name, "mean")
    assert f"{float(gap):.4f}" == dec, (name, "decimal", f"{float(gap):.4f}")
    print(f"{name}: Next-Fit {got}, optimal {ex} (float LP objective difference {diff:.1e}), "
          f"gap {gap} = {dec}, mean {mu}  OK")
assert_cx(claims["F_A"][0], claims["G_A"][0])
assert_cx(claims["F_B"][0], claims["G_B"][0])
print("convex order F_A <=cx G_A, F_B <=cx G_B: OK")
r1 = claims["F_A"][3] / claims["G_A"][3]
r2 = claims["F_B"][3] / claims["G_B"][3]
assert r1 == Fr(1587, 40) and r2 == Fr(767, 1221), (r1, r2)
print("gap quotients (threshold ratios when a_t=0 and B is positive):", r1, "and", r2, "  OK")

# Theorem 8: the constant and constants around it
q = (1 / math.tan(0.5) - 1) / 2
pred = 2 / (1 + 1 / math.tan(0.5))
assert abs(q - 0.41524) < 5e-6
assert abs(pred - 0.70659) < 5e-6
assert abs(pred - 0.5 - 0.20659) < 5e-6
assert abs((1 + 1 / math.tan(0.5)) / 4 - 0.7076) < 5e-5
print(f"Theorem 8: q = {q:.5f}, Next-Fit rate = {pred:.5f}, gap = {pred - 0.5:.5f}, "
      f"utilisation = {(1 + 1 / math.tan(0.5)) / 4:.5f}  OK")

# Theorem 8: simulation of Next-Fit on raw volumes for three laws in S_1
rng = np.random.default_rng(3); n = 2_000_000
def nf_count(v):
    trucks, load = 1, 0.0
    for x in v:
        if load + x <= 1: load += x
        else: trucks += 1; load = x
    return trucks
laws = {
 "uniform":    0.5 + rng.uniform(-1, 1, n) / 6,
 "triangular": 0.5 + (rng.uniform(-1, 1, n) + rng.uniform(-1, 1, n)) / 12,
 "bimodal":    0.5 + np.sign(rng.uniform(-1, 1, n)) * (0.1 + 0.05 * rng.uniform(0, 1, n)),
}
for name, v in laws.items():
    assert v.min() >= 1 / 3 and v.max() <= 2 / 3, (name, v.min(), v.max())
    vals = v.tolist()
    sim = nf_count(vals) / n
    nbatch = 20; bs = n // nbatch
    rates = [nf_count(vals[i * bs:(i + 1) * bs]) / bs for i in range(nbatch)]
    mean = sum(rates) / nbatch
    var = sum((x - mean) ** 2 for x in rates) / (nbatch - 1)
    se = math.sqrt(var / nbatch)
    dev = abs(sim - pred)
    assert dev < 1e-3 and dev < 5 * se, (name, sim, pred, se)
    print(f"class S: {name:10s} simulated {sim:.5f}, predicted {pred:.5f}, deviation {dev:.1e}, "
          f"batch SE {se:.1e}  OK")
print("ALL CHECKS PASSED")
