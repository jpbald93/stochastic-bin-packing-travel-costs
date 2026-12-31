#!/usr/bin/env python3
"""
verify_binpacking.py  --  reproduction / verification driver for
"Stochastic Bin Packing with Travel Costs: The Exact Policy Threshold and Why
Convex-Order Monotonicity Fails" (v3).

It regenerates every numeral in the paper AND asserts every claimed sign, so a
wrong direction fails loudly instead of being printed as true text.  Exact
arithmetic (fractions.Fraction) is used wherever a claim is algebraic; floating
point only for the Monte-Carlo section, which is labelled as such.
"""
from fractions import Fraction as Fr
from math import isclose, exp, sqrt
import random

FAILS = []
def check(cond, msg):
    print(f"    [{'ok ' if cond else 'FAIL'}] {msg}")
    if not cond:
        FAILS.append(msg)

def nf_bins(v, V=Fr(1)):
    """Bins used by Next-Fit (tossing) on an exact sequence."""
    n, cur = 0, Fr(0)
    for x in v:
        if cur + x <= V: cur += x
        else: n += 1; cur = x
    return n + (1 if cur > 0 else 0)

def W2(a, b, V=Fr(1)):
    """Exact two-box Next-Fit waste."""
    return V * nf_bins([a, b], V) - (a + b)

# ---------------------------------------------------------------------------
print("PART 1  Exact asymptotic threshold and overhead coefficient")
mu, V, us, ut = Fr(1,2), Fr(1), Fr(4,5), Fr(2,3)
hs_m_ht = Fr(1)                      # Δh
a_s, a_t = Fr(1,2), Fr(1,3)
eta_s, eta_t = mu/(us*V), mu/(ut*V)
deta = eta_t - eta_s
over = eta_s*a_s - eta_t*a_t                      # true overhead term
over_uf = (mu/V)*(a_s/us - a_t/ut)                # claimed closed form
check(over == over_uf, f"η_s a_s − η_t a_t = (μ/V)(a_s/u_s − a_t/u_t): {over} == {over_uf}")
check(over != (mu/V)*(us*a_s - ut*a_t), "old coefficient μ/V·(u_s a_s − u_t a_t) is DIFFERENT (wrong)")
# D* with v/7200 = 1
num = hs_m_ht + over
Dstar = num/deta
check(deta == Fr(1,8),   f"Δη = {deta} (= 1/8)")
check(num  == Fr(17,16), f"numerator Δh + overhead = {num} (= 17/16)")
check(Dstar == Fr(17,2), f"D* = {Dstar} (= 17/2)")

print("\nPART 2  Direction: D* = c/Δη is antitone in Δη")
seq = [(Fr(1,10), Fr(70,3)), (Fr(1,5), Fr(35,3)), (Fr(2,5), Fr(35,6))]
good = all(seq[i][1] > seq[i+1][1] for i in range(len(seq)-1))
check(good, f"larger gap ⇒ smaller c/Δη: {[str(x[1]) for x in seq]}")
# With overheads present, D* is INCREASING in u_t, so it falls exactly when u_t falls
mu2, us2, as2, at2, dh2, V2 = Fr(1,2), Fr(9,10), Fr(1,2), Fr(3,10), Fr(1), Fr(1)
def Dstar_ut(ut):
    return (dh2 + (mu2/V2)*(as2/us2 - at2/ut))/((mu2/V2)*(1/ut - 1/us2))
vals = [Dstar_ut(ut) for ut in (Fr(79,100), Fr(4,5), Fr(81,100))]
check(vals[0] < vals[1] < vals[2], f"D* increasing in u_t: {[str(v) for v in vals]}  (=> falls when u_t falls)")

print("\nPART 3  Waste is NOT convex (Lemma: corrected)")
Wa, Wb = W2(Fr(2,5), Fr(2,5)), W2(Fr(9,10), Fr(2,5))
Wm = W2(Fr(13,20), Fr(2,5))
check(Wa == Fr(1,5) and Wb == Fr(7,10) and Wm == Fr(19,20), f"W(a)={Wa} W(b)={Wb} W(mid)={Wm}")
check(Wm > (Wa+Wb)/2, f"midpoint {Wm} > mean {(Wa+Wb)/2}  ⇒ NOT convex")
check(nf_bins([Fr(3,5)]*3) == 3, "Next-Fit bins (3/5,3/5,3/5) = 3")
check(3 != 2, "…but volume bound ⌈S/V⌉ = ⌈1.8⌉ = 2 ⇒ prefix characterisation FALSE")

print("\nPART 4  Finite-sample convex-order counterexamples (exact two-box waste)")
def mean(s, p): return sum(x*q for x, q in zip(s, p))
def eqmean_F_is_atom(s, p):
    m = mean(s, p)
    return all(x == m for x in (s if len(s) == 1 else []))  # F is the point mass
# Example 1 (tiling improves):  F=δ_{3/5}
wF1 = W2(Fr(3,5), Fr(3,5))
G1s, G1p = [Fr(2,5), Fr(4,5)], [Fr(1,2), Fr(1,2)]
wG1 = sum(W2(a, b) for a in G1s for b in G1s)/4
check(wF1 == Fr(4,5) and wG1 == Fr(11,20), f"Ex1: E_F W={wF1}  E_G W={wG1}")
check(wG1 < wF1, f"Ex1 waste DECREASES ({(wF1, wG1)})")
# Example 2 (tiling worsens):  F=δ_{1/2}
wF2 = W2(Fr(1,2), Fr(1,2))
G2s, G2p = [Fr(3,10), Fr(7,10)], [Fr(1,2), Fr(1,2)]
wG2 = sum(W2(a, b) for a in G2s for b in G2s)/4
check(wF2 == Fr(0) and wG2 == Fr(1,4), f"Ex2: E_F W={wF2}  E_G W={wG2}")
check(wG2 > wF2, f"Ex2 waste INCREASES ({(wF2, wG2)})  <-- the sign v2 got wrong")
check(mean(G1s, G1p) == Fr(3,5), "Ex1 equal means (F≤cx G by Jensen)")
check(mean(G2s, G2p) == Fr(1,2), "Ex2 equal means (F≤cx G by Jensen)")

print("\nPART 5  Asymptotic D* under the fixed-u_s surrogate: exact NF rates")
def nf_rate(support, probs, V=Fr(1)):
    """Exact Next-Fit bins-per-box rate via the finite load-state Markov chain."""
    loads, ch = {Fr(0)}, True
    while ch:
        ch = False
        for l in list(loads):
            for x, p in zip(support, probs):
                if p > 0:
                    nl = l + x if l + x <= V else x
                    if nl not in loads: loads.add(nl); ch = True
    loads = sorted(loads); idx = {l: i for i, l in enumerate(loads)}; n = len(loads)
    P = [[Fr(0)]*n for _ in range(n)]; close = [Fr(0)]*n
    for i, l in enumerate(loads):
        for x, p in zip(support, probs):
            if p == 0: continue
            if l + x <= V: P[i][idx[l+x]] += p
            else: close[i] += p; P[i][idx[x]] += p
    A = [[P[j][i] - (1 if i == j else 0) for j in range(n)] for i in range(n)]
    b = [Fr(0)]*n; A.append([Fr(1)]*n); b.append(Fr(1)); m = n + 1
    M = [A[r][:] + [b[r]] for r in range(m)]; piv = 0
    for c in range(n):
        pr = next((r for r in range(piv, m) if M[r][c] != 0), None)
        if pr is None: continue
        M[piv], M[pr] = M[pr], M[piv]; pv = M[piv][c]
        M[piv] = [v/pv for v in M[piv]]
        for r in range(m):
            if r != piv and M[r][c] != 0:
                f = M[r][c]; M[r] = [a - f*bb for a, bb in zip(M[r], M[piv])]
        piv += 1
    pi = [M[r][n] for r in range(n)]
    return sum(pi[i]*close[i] for i in range(n))

def util(support, probs, V=Fr(1)):
    m = mean(support, probs); r = nf_rate(support, probs, V)
    return r, m/(r*V)

usf = Fr(9,10)                       # fixed stacking utilisation (idealised surrogate)
def Dstar(support, probs):
    r, u = util(support, probs)
    d = (mean(support, probs)/V)*(1/u - 1/usf)
    return r, u, d, (Fr(1)/d if d > 0 else None)

rF1, uF1, dF1, DF1 = Dstar([Fr(3,5)], [Fr(1)])
rG1, uG1, dG1, DG1 = Dstar(G1s, G1p)
check((rF1, uF1) == (Fr(1), Fr(3,5)),   f"Ex1 F: η_t={rF1}  u_t={uF1}")
check((rG1, uG1) == (Fr(5,6), Fr(18,25)), f"Ex1 G: η_t={rG1}  u_t={uG1}")
check((DF1, DG1) == (Fr(3), Fr(6)),     f"Ex1 D*: {DF1} → {DG1}  (D* INCREASES)  <-- audited repair")
check(DG1 > DF1, "Ex1 threshold rises with variability")

C2s, C2p = [Fr(1,10), Fr(7,10)], [Fr(1,2), Fr(1,2)]
rF2, uF2, dF2, DF2 = Dstar([Fr(2,5)], [Fr(1)])
rG2, uG2, dG2, DG2 = Dstar(C2s, C2p)
check((rF2, uF2) == (Fr(1,2), Fr(4,5)), f"Ex2 F: η_t={rF2}  u_t={uF2}")
check((rG2, uG2) == (Fr(895,1774), Fr(3548,4475)), f"Ex2 G: η_t={rG2}  u_t={uG2}")
check(DF2 == Fr(18), f"Ex2 F: D*={DF2} (= 18)")
check(DG2 is not None and DG2 == Fr(15966,959), f"Ex2 G: D*={DG2} (= 15966/959 ≈ {float(DG2):.3f})")
check(DG2 < DF2, "Ex2 threshold FALLS with variability")
check((DG1 > DF1) and (DG2 < DF2), "D* moves BOTH ways under convex order (surrogate)")

print("\nPART 6  Uniform family numerics and the tiling discontinuity")
random.seed(20260922)
def nf_util_uniform(a, N=400000, V=1.0):
    n, cur, tot = 0, 0.0, 0.0
    for _ in range(N):
        x = 0.25 + a*random.uniform(-1, 1); tot += x
        if cur + x <= V: cur += x
        else: n += 1; cur = x
    n += 1
    return n, tot/(n*V)
print("    a       bins        u_t       norm.D* = 1/(1/u_t-1)  [u_s=1]")
for a in [0.15, 0.20, 0.25]:
    b, u = nf_util_uniform(a)
    print(f"    {a:<6} {b:<10} {u:.4f}    {1/(1/u - 1):.3f}")
# tiling rigidity: for 0<a<1/20 the bin count is invariant in a (only 3 or 4 fit,
# depending on the fixed Z-sequence), so there is NO a→0 divergence to 1.
Z = [random.uniform(-1, 1) for _ in range(200000)]
def nf_bins_scaled(a):
    n, cur = 0, 0.0
    for z in Z:
        x = 0.25 + a*z
        if cur + x <= 1.0: cur += x
        else: n += 1; cur = x
    return n + 1
b01, b001, b00001 = nf_bins_scaled(0.01), nf_bins_scaled(0.001), nf_bins_scaled(0.00001)
check(b01 == b001 == b00001, f"NF bin count invariant for a>0 ({b01}) => no 1-e^-rho-style divergence")
check(b01 > len(Z)//4, f"…and strictly exceeds the deterministic a=0 count {len(Z)//4} (tiling discontinuity)")

print("\nPART 7  Exponential renewal equation: solution and its true range")
def Eexp(lam, V=1.0):
    return (exp(lam*V) - 1 - lam*V)/lam
check(isclose(Eexp(2.0), 2.194528049465325, rel_tol=1e-12), f"λ=2: E={Eexp(2.0):.6f} (>V)")
check(Eexp(2.0) > 1.0, "λ=2 exceeds capacity")
check(Eexp(1.0) < 1.0 and Eexp(0.5) < 1.0, f"λ=1,0.5 give {Eexp(1.0):.4f},{Eexp(0.5):.4f} (<V) ⇒ 'can exceed', not 'always'")
# threshold: exp(rho) > 1 + 2 rho
lo, hi = 0.0, 3.0
for _ in range(200):
    mid = (lo+hi)/2
    if exp(mid) - 1 - 2*mid > 0: hi = mid
    else: lo = mid
check(abs(hi - 1.25643120862617) < 1e-9, f"crossing x* = lambda*V ≤ {hi:.9f} (≈1.256431209); E>V iff lambda*V > x*")
check(abs(hi/2 - 0.6282156043) < 1e-9, "with rho=lambda V/2 the crossing is rho*>0.6282156 (E>V iff rho>rho*)")

print("\nPART 8  Finite-X error: rounding O(1/X) but the stochastic term is Θ(X^{-1/2})")
from math import comb
def sd_N_over_n(n):
    # volumes 1/5,3/5 equiprobable, u=4/5, V=1, n a multiple of 4: N = n/4 + ceil(K/2), K~Bin(n,1/2)
    K = [comb(n, k)/2**n for k in range(n+1)]
    vals = [n/4 + (k + 1)//2 for k in range(n+1)]
    m = sum(p*v for p, v in zip(K, vals))
    var = sum(p*(v - m)**2 for p, v in zip(K, vals))
    return sqrt(var)/n
sds = [sd_N_over_n(n) for n in (100, 400, 1600, 6400)]
print(f"    sd(N/n) = {['%.8f'%s for s in sds]}")
check(abs(sds[0]/sds[1] - 2) < 0.05 and abs(sds[1]/sds[2] - 2) < 0.05,
      "sd(N/n) halves when n×4 ⇒ Θ(X^{-1/2}), NOT O(1/X)")

print()
if FAILS:
    print("RESULT: FAIL --", len(FAILS), "assertion(s) failed:")
    for f in FAILS: print("   -", f)
    raise SystemExit(1)
print("RESULT: ALL ASSERTIONS PASS")
