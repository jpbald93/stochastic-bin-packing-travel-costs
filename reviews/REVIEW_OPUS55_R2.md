**Verdict: minor revision.** The mathematics is essentially correct and the script reproduces every printed number, but several statements need small repairs, and the two descriptions of the verification record are mismatched and partly overstated.

**F1 (major) — Verification record / Reproducibility.** The verification claim supplied with the paper does not match the LaTeX Reproducibility paragraph or the script.
- It says "the constant of Theorem 8 [is] checked … the rank-based rate by simulation for several members of S_C".
- The script simulates Next-Fit on *raw volumes*, not ranks, for exactly three laws. The LaTeX paragraph correctly says "on raw volumes for three members".
- The script does not "check" the constant of Theorem 8. It evaluates the closed forms `q`, `2/(1+cot½)`, the gap and `(1+cot½)/4` against their own printed decimals (a tautological check). Its only independent evidence is a Monte Carlo estimate within 2·10⁻³.

Two inconsistent descriptions of the same record undermine its credibility. Fix: keep only the LaTeX wording. State that the Theorem 8 constant is corroborated by simulation to within 2·10⁻³ and is not checked, and drop "rank-based" and "several".

**F2 (minor) — Script versus paper (LP).** The Reproducibility paragraph says the script "computes the configuration-LP optimal rates in exact rational arithmetic". `opt_rate_exact` computes the configuration-LP value, by dual vertex enumeration, restricted by assertion to two sizes. The identification "LP value = asymptotic η_s" is a separate known result. The script does not establish it and the paper does not cite it. The paper's own combinatorial proof of the optimal rates is what proves η_s; the script confirms only that the LP value agrees. Fix: say so explicitly, or cite the LP/asymptotic-OPT equivalence for finitely many sizes.

**F3 (minor) — Script scope (what is NOT checked).** The paper partly lists this already. The script does not check:
- the optimal-rate side of Theorem 8, its utilisation, or (3);
- the general-a formulas for G_A and G_B. Only the two specialised stationary vectors are checked; this check is exact.
- irreducibility of the four chains;
- the combinatorial optimal-packing arguments of Theorem 5;
- Proposition 3 or Lemma 1.

On precision and tolerance: the float-LP tolerance is 10⁻⁹, and the simulation tolerance 2·10⁻³ is about 4 standard errors at n = 2·10⁶. The simulation therefore cannot distinguish constants closer than about 10⁻³. The convex-order check is exact: it evaluates call functions at the union of support points with equal means, which suffices for discrete laws.

The dead `try/except AttributeError` around the support assertion is harmless but misleading.

Fix: add "the Markov-chain algebra, irreducibility and the optimal-packing arguments of Theorem 5" to the list of unchecked items.

**F4 (minor) — Theorem 8 proof, optimal packing.** "Hence at most 2m_X boxes remain unpaired" is wrong.
- The number of pairs is P = min(N_L, N_S − m_X).
- If N_L > N_S − m_X, the unpaired count is N_L − N_S + 2m_X ≤ 3m_X.

The O(√(X log X)) conclusion is unaffected. Fix: replace 2m_X by 3m_X.

**F5 (minor) — Theorem 8 proof, counts.** #{j : B_j ≤ t} = X(F̂(½) − F̂((½−t)⁻)), a left limit, not F̂(½−t). The discrepancy is a.s. at most one atom of F̂ and is covered by the DKW supremum. Fix: note the left limit, or use strict inequalities a.s.

**F6 (minor) — Theorem 8 proof, stationarity.** The identity g(0) = ∫(1−w)g(w)dw = q is asserted without computation. It is true: writing (1−w) = ∫_w^1 dt and using ∫_t^1 g = g(1−t) − g(0) gives exactly g(0). Fix: add this one-line derivation.

**F7 (minor) — Theorem 2.** The statement assumes D ≥ 0 but then says "this holds exactly when D > D*" and "At D = D* the limiting per-box difference is zero". If B ≤ a_t·Δη, then D* ≤ 0 and the second sentence refers to a distance outside the domain. Fix: state that for D* < 0 stacking is faster at every D ≥ 0.

**F8 (minor) — Proposition 3.** The displayed D* bound uses w, but the first clause ("For every F") has no w. Fix: say the bound holds with max{1,(C−w)/w} replaced by 1 when no such w exists.

**F9 (minor) — Corollary 9 proof.** "By Theorem 8, μ = C/2" is misattributed: μ = C/2 follows from symmetry, not from Theorem 8. Fix: attribute it to symmetry.

**F10 (minor) — Abstract (ii).** The claim that D* moves in either direction needs B > 0 as well as affine handling. Corollary 6 assumes B > 0; the abstract omits it. Fix: add "and B > 0".

**F11 (minor) — Remark 10.** "This is a second reason why no smooth measure of variability can govern the threshold near this endpoint." "Smooth measure of variability" is undefined, so this asserts more than is shown. What is shown is that Δη is not weakly continuous at δ_{C/2}. Fix: restrict the sentence to that statement.

**F12 (minor) — Limitations.** "All statements are asymptotic in the number of boxes" is inaccurate. Proposition 4, the convex-order relations, (1) and Remark 7 are not asymptotic. Fix: write "All statements about trip rates and D* are asymptotic".

**F13 (informational) — Prior art.** Two citations are missing:
- No citation is given for the configuration-LP characterisation used in the script.
- Prior Next-Fit analyses for sizes on subintervals (e.g. Karmarkar's U(0,a) results, which are cited only generically) are not compared with Theorem 8. The constant 2/(1+cot½) should be checked against that literature before it is presented as new.

The attributions to [CSHY] (Next-Fit, U(0,1)), [Kar], [Hof], [Lue] (OPT = n/2 + O(√n)), [Kin], [Mas], [MT], [MS] and [SS] are accurate as stated, and all ten references are cited in the text. Fix: add the LP reference and a sentence of positioning for Theorem 8.

**F14 (informational) — Presentation.** "Draft, December 2026" carries a future date; correct it. The AI-use statement is acceptable.

Checked: inventories.
- Statements: Lemma 1, Theorem 2, Proposition 3, Proposition 4, Theorem 5, Corollary 6, Remark 7, Theorem 8, Corollary 9, Remark 10 (shared counter), Table 1.
- Equations: (1) eq:nf, (2) eq:dstar, (3) eq:stat.
- Cross-references: thm:cx, cor:dir, prop:num, thm:class, cor:class, prop:bounds, lem:rates, thm:thr, tab:rates, (1)–(3), "Section 5". All resolve to items of the right kind; there are no duplicate numbers and no surviving earlier numbering.

Checked: Lemma 1. The b_k ≤ c_k ≤ b_{k+1} argument gives K′ ∈ {K−1, K}, and the Kingman hypotheses hold; no issue.

Checked: Theorem 2 algebra; Proposition 3 adjacent-pair and C−w bounds; Proposition 4; Remark 7 waste values (0.2, 0.7, 0.95); no issue.

Checked: Theorem 5.
- Convex-order splittings, the F_A chain (π = 1/5, 3/4, 1/20), and the G-formula at a = 1/8 (64/529 · 3711/512) and a = 2/3 (18/59 · 83/54).
- F_B η = 89/198, and the four optimal-rate constructions (7/8, 7/8, 5/12, 5/12).
- All of this matches the script output exactly; no issue.

Checked: Table 1 means, gaps and decimals, and the ratios 1587/40 ≈ 39.7 and 767/1221 ≈ 0.63. These equal Δη(F)/Δη(G), which is valid for a_t = 0 with equal B, as stated; no issue.

Checked: Theorem 8, apart from F4–F6.
- Rank reduction. Φ⁻¹ is strictly increasing for atomless Φ, which covers laws with gaps such as the bimodal test law. Three boxes fit only if all equal C/3.
- Kernel k(w,y) and the Doeblin bound k ≥ ½ on y ∈ (½,1).
- Stationary density: g′ = g(1−y) forces α = β, with normalisation 2α sin½ = 1.
- Numerical values: q ≈ 0.41524, η_t ≈ 0.70659, gap ≈ 0.20659, utilisation ≈ 0.7076.
- DKW/Borel–Cantelli step.

No further issue.

Checked: simulated laws lie in S_1 (symmetric, atomless, support within [1/3, 2/3]); no issue.

Checked: no simulation is used as evidence for a theorem in the LaTeX text, which states "All numbered results are proved in the text"; no issue beyond F1.