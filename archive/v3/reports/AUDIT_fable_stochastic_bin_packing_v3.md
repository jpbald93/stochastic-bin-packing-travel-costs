# Stochastic Bin Packing v3 — second-vendor audit

**Manuscript:** `inbox/stochastic-bin-packing/v3/stochastic_bin_packing.tex` ("Stochastic Bin Packing with Travel Costs: The Exact Policy Threshold and Why Convex-Order Monotonicity Fails", v3, September 2026)
**Auditor:** independent second-vendor referee (fable), 2026-09-22
**Method:** every load-bearing numeral re-derived with my own exact-rational / mpmath code (written from scratch, not the author's driver), plus Markov-chain hand-derivations, long Monte-Carlo cross-checks with different seeds, and an independent run of the Lean gate.
**My verification script:** `/tmp/audit_sbp_v3.py` — all independent checks pass.

## Verdict

**MINOR REVISION.** The mathematical core of v3 is correct and fully reproduces under independent computation: both finite-sample counterexamples now have the right signs, and the new exact both-ways asymptotic computation (Prop 4.4 / `prop:surr`) is verified to the last rational digit. The v2 defect (mislabelled second counterexample) is genuinely repaired. However, I found **two residual defects in the prose** — one materially wrong sentence in §7 (the exponential-example condition "E>V iff ρ<ρ*" is stated with the wrong inequality direction *and* the wrong variable scale, and the displayed inequality "ρ>e^{2ρ}−1" is vacuous), and one dropped factor μ/V in the parenthetical closed form inside the proof of Proposition 3.3 (`prop:dir`). Neither affects any theorem statement, any counterexample, or the Lean development, but both are checkable falsehoods in the text and must be fixed before acceptance.

## Claim-by-claim

All checks below are my own code (exact `fractions.Fraction` unless noted); "paper" values in parentheses.

### Theorem 3.1 (`thm:thr`) — exact asymptotic threshold. **VERIFIED.**
- SLLN argument is standard and correct: N_m(X)/X → μ/(u_mV) a.s.; the −1 in 2N−1 and the ceiling both wash out at rate o(1).
- The identity η_s a_s − η_t a_t = (μ/V)(a_s/u_s − a_t/u_t) verified symbolically over 200 random exact-rational parameter sets, and φ(D*) = 0 exactly in each. Also kernel-checked in Lean (`overhead_identity`, `phi_zero`).
- Remark 3.2 (tie at φ=0, positivity domain) is correct — matches Lean `dstar_pos`.
- Remark 3.3 (overhead coefficient a_s/u_s − a_t/u_t, correcting the earlier "u_s a_s − u_t a_t") — verified: the two expressions differ generically; the divided form is the right one.

### Proposition 3.3 (`prop:dir`) — direction/antitonicity. **VERIFIED, with one typo in the proof (see New errors).**
- c/Δη antitone in Δη: trivial, and Lean-checked (`dstar_antitone`).
- The stronger claim in the proof's parenthetical — that the full D* (overheads included) decreases in 1/u_t on the positive-numerator region — I verified over 300 random exact parameter sets sweeping u_t: monotone in every case; also confirmed analytically (derivative of (A−Bx)/(x−d) has sign B d−A < 0 when the numerator A−Bx > 0, x > d, B ≥ 0).
- **But** the parenthetical closed form as printed, D* = (v/7200)((Δh+η_s(a_s−a_t))/(u_t^{-1}−u_s^{-1}) − a_t), omits a factor μ/V in the denominator. Explicit witness (μ=1/2, V=2, u_t=2/3, u_s=4/5, a_s=1/2, a_t=1/3, Δh=1, v/7200=1): true D* = 33/2, formula as printed gives 31/8; with (μ/V)(u_t^{-1}−u_s^{-1}) restored it gives 33/2 exactly. The formula is only right when μ/V = 1 (which happens to hold in the driver's normalisations, so the driver never catches it).

### Theorem 4.3 (`thm:neg`) — finite-sample convex-order counterexamples. **VERIFIED (both directions, exact).**
- (Decrease) F=δ_{3/5} vs G₁=½δ_{2/5}+½δ_{4/5}: my enumeration of all four ordered two-box sequences gives E_F[W]=4/5, E_{G₁}[W]=(1/5+4/5+4/5+2/5)/4=11/20 < 4/5. ✓
- (Increase) F=δ_{1/2} vs G₂=½δ_{3/10}+½δ_{7/10}: E_F[W]=0 (two halves tile exactly), E_{G₂}[W]=(2/5+0+0+3/5)/4=1/4 > 0. ✓ — this is the example that replaces v2's broken one, and this time the sign is genuinely an increase.
- Equal means confirmed (3/5 and 1/2); F ≤_cx G holds since F is the point mass at G's mean (Jensen); I additionally verified E|F−t| ≤ E|G−t| at all knots.

### Proposition 4.4 (`prop:surr`) — exact asymptotic both-ways example. **VERIFIED (the key new content of v3).**
I built my own Next-Fit load-state Markov chain (reachable-loads enumeration + exact Gaussian elimination for the stationary law; closings-per-box rate), independent of the author's driver, plus 2×10⁶-step simulations at a different seed.
- (i) F=δ_{3/5}: rate 1 (no two 0.6-boxes fit), u_t=3/5, Δη=(3/5)(5/3−10/9)=1/3, D*=3. G₁: hand-derivable chain — state 2/5 → 4/5 always; state 4/5 → close, restart at 2/5 or 4/5 w.p. ½ each; stationary π=(1/3, 2/3) (matches paper), closing rate = (1/3)(1/2)+(2/3)(1) = 5/6, u_t=(3/5)/(5/6)=18/25, Δη=1/6, **D* = 6**. Increase 3→6. ✓ (Simulation: rate 0.83349 vs 5/6=0.83333.)
- (ii) F=δ_{2/5}: rate 1/2, u_t=4/5, Δη=(2/5)(5/4−10/9)=1/18, D*=18. G₃=½δ_{1/10}+½δ_{7/10}: my chain gives rate **895/1774** and u_t **3548/4475** exactly as claimed, Δη=959/15966, **D* = 15966/959 ≈ 16.6486**. Decrease 18→15966/959. ✓ (Simulation: rate 0.50449 vs 895/1774=0.50451.)
- All four u_t < u_s = 9/10, so the fixed-u_s surrogate is admissible as claimed. Convex order holds in both pairs (point mass at mean).
- The surrogate is *explicitly labelled* as such in the statement and abstract — the paper does not oversell it as the full model. The accompanying Remark ("Why — tileability") and the remark distinguishing finite-sample from asymptotic direction (in (i) the two-box waste falls while D* rises — true, 4/5→11/20 vs 3→6) are both accurate and, in my view, the most instructive part of the note.

### Lemma 4.2 (`lem:noconvex`) — waste not convex; prefix characterisation false. **VERIFIED.**
- W(0.4,0.4)=1/5, W(0.9,0.4)=7/10, W(0.65,0.4)=19/20 > 9/20 — midpoint convexity violated (exact). ✓
- (0.6,0.6,0.6): Next-Fit (and OPT — no two 0.6-boxes share a bin) uses 3 bins; every prefix sum ≤ 2·V, so the prefix characterisation admits m=2. ✓ The parenthetical that the up-jump also defeats First-Fit/Best-Fit/OPT is right (waste jumps up by V−ε across a bin boundary; convex functions on a segment cannot jump up).

### §5 — ceil not convex; no reliance on it. **VERIFIED.**
⌈0.8⌉=1, ⌈1.3⌉=2, ⌈1.05⌉=2>3/2. ✓ The paper now invokes ⌈S/V⌉ only as a *non-example* ("must not be used in a convex-order argument"); nothing downstream depends on its convexity. The affine functionals it does endorse (S, S/V) are genuinely linear.

### §6 + Remark 5.2 (`rem:div`) — uniform family, tiling invariance. **VERIFIED.**
- Monte-Carlo at a different seed reproduces u_t = 0.8600/0.8472/0.8377 vs paper's 0.8603/0.8465/0.8371 (within MC error), normalised D* decreasing 6.16→5.52→5.14. ✓ The text correctly labels this numerical-evidence-only and explains the normalised convention.
- Tiling invariance for U(1/4−a,1/4+a), 0<a<1/20: analytic check — five smallest boxes sum to 5/4−5a>1 iff a<1/20 (boundary exact at a=1/20); three largest sum 3/4+3a<1 for a<1/20; four consecutive boxes sum to 1+a·Σz, which is ≤1 iff Σz≤0 independent of a. My fixed-Z experiment: identical bin counts (28914 on 10⁵ boxes) at a=0.04, 0.01, 10⁻³, 10⁻⁶, strictly above the a=0 count of 25000. Discontinuity at a=0 confirmed (fourth box then fits exactly). ✓

### §7 — exponential example. **Solution VERIFIED; the condition sentence is WRONG (see New errors).**
- E=(e^{λV}−1−λV)/λ does solve E=∫₀^V (x+E)λe^{−λx}dx (checked to 25 digits at λ=0.5, 1, 2 with mpmath). ✓
- E(2)=2.194528… > 1 and E(1)=0.71828… < 1 — the "can exceed but not always" point stands. ✓
- ρ*≈1.2564312086 is the positive root of e^x=1+2x. ✓ But the sentence wrapping these facts is garbled — see below.

### §8 bullet 4 — finite-X error decomposition. **VERIFIED.**
Rounding gap N/n − S/(n u V) ∈ [0, 1/n) always (checked on random instances); with volumes {1/5,3/5} equiprobable, u=4/5, my exact binomial computation gives sd(N/n) = 0.02512, 0.01252, 0.00625 at n = 100, 400, 1600 — halves per 4× — Θ(X^{−1/2}). ✓ The paper's careful separation (rounding O(1/X), stochastic Θ(X^{−1/2}), both o(1)) is exactly right.

## v2 defects repaired?

**Yes.** The v2 problem was that its "increase" counterexample (F=δ_{1/4} vs G=½δ₀+½δ_{1/2}) actually gave a *decrease* (1/2 → 1/4). v3:
1. Replaces it with F=δ_{1/2} vs G₂=½δ_{3/10}+½δ_{7/10}, which genuinely gives 0 → 1/4, an increase. Verified exact. ✓
2. Adds Proposition 4.4, an exact asymptotic (not just two-box) both-ways computation via the Next-Fit load-state Markov chain, under an explicitly declared fixed-u_s surrogate. All four rational values verified independently. ✓ This substantially strengthens the negative result: v2's counterexamples spoke only to a two-box functional; v3 shows the actual threshold D* moves both ways.
3. Adds an honest remark that the finite-sample and asymptotic directions can disagree (true in example (i)). ✓
4. The driver now *asserts* each sign (I confirmed the assertions are real — e.g. `check(wG2 > wF2, …)` — not mere prints), so the v2 failure mode (printing a wrong direction as prose) would now crash the driver.

## New errors

1. **§7, exponential condition sentence — WRONG (direction and scale).** The paper says: "The condition E>V is ρ>e^{2ρ}−1 with ρ=λV/2, i.e. ρ<ρ*≈1.2564."
   - The truth: E>V ⇔ e^{λV}−1−λV>λV ⇔ e^{λV}>1+2λV ⇔ **λV > ρ\*** ≈ 1.2564312 (equivalently ρ=λV/2 > ρ\*/2 ≈ 0.62822). The stated "ρ<ρ\*" is the wrong direction *and* the root belongs to the variable λV, not ρ=λV/2. Witnesses: λ=1 (ρ=0.5<ρ\*, paper predicts E>V; actual E=0.718<1); λ=3 (ρ=1.5>ρ\*, paper predicts E≤V; actual E=5.36>1).
   - Also "ρ>e^{2ρ}−1" is **never true** for ρ>0 (e^{2ρ}−1>2ρ>ρ), so as displayed the condition is vacuous. The intended inequality is e^{2ρ}−1>2·(2ρ)/2… i.e. e^{λV}>1+2λV.
   - Note the driver (Part 7) checks only the *root value* 1.2564… of exp(x)=1+2x and the E values at λ=2, 1, 0.5 — all correct in isolation — so the assertion suite does not catch the mis-worded condition. The λ=2 case (λV=2>ρ\*, E>V ✓) coincidentally matches the paper's sentence, which is presumably how the error survived.
2. **Prop 3.3 proof, parenthetical closed form — dropped factor μ/V.** As printed, D* = (v/7200)((Δh+η_s(a_s−a_t))/(u_t^{-1}−u_s^{-1}) − a_t) is false whenever μ/V ≠ 1: with (μ,V,u_t,u_s,a_s,a_t,Δh,v/7200)=(1/2,2,2/3,4/5,1/2,1/3,1,1), true D*=33/2 but the formula gives 31/8. The correct denominator is (μ/V)(u_t^{-1}−u_s^{-1}). The *conclusion* of the parenthetical (D* decreasing in u_t on the positive-numerator region) is nonetheless true — I verified it symbolically and over 300 random exact parameter sets — and the driver "checks this exactly" only in a μ=V-normalised setting, so again the assertion suite is blind to the typo.
3. Cosmetic only: (a) the manuscript labels the increase example G₂ in Theorem 4.3 but G₃ in Prop 4.4 for a *different* distribution — fine, but a one-line pointer would help; (b) `lean/gate.sh` line 2 still says "telescoping-ODE Lean development" (copy-paste from another project); (c) `lakefile.toml` package name is `expode`, ditto. None affect soundness.

No other errors found. In particular I specifically probed: the stationary-probability claim π=(1/3,2/3) for G₁ (correct); admissibility u_t<u_s for all four surrogate cases (correct); the a<1/20 window arithmetic in Remark 5.2 (boundary exact); the equal-mean and convex-order claims for all three counterexample pairs (correct); the claim that the (i)-example's finite-sample and asymptotic directions differ (correct); and the Part-8 binomial model N=n/4+⌈K/2⌉ (correct for n≡0 mod 4).

## Lean

- Read both files. `Basic.lean` proves exactly the six advertised theorems: `threshold_iff`, `phi_zero`, `phi_strictAnti`, `dstar_pos`, `dstar_antitone`, `overhead_identity`. The formal statements faithfully match the paper's abstract algebraic claims (φ(D)<0 ⇔ D>b/(kΔη) for k,Δη>0; antitonicity; positivity; the overhead identity with nonzero-denominators hypotheses). `Check.lean` runs `#print axioms` on all six.
- No `sorry`/`admit`/`axiom`/`native_decide` anywhere (grep + gate check).
- Gate run: `.lake/packages` symlinked to the shared Mathlib v4.33.1 checkout, toolchain leanprover/lean4:v4.33.1. First attempt failed because the shared checkout's build cache was incomplete (only ~500 oleans); after `lake exe cache get` (7894 cached files), `./gate.sh` → **PASS (6 theorems, standard axioms only)**, exit 0. Direct axiom report confirmed line-by-line:
  ```
  'ExpBinpacking.threshold_iff'     depends on axioms: [propext, Classical.choice, Quot.sound]
  'ExpBinpacking.phi_zero'          depends on axioms: [propext, Classical.choice, Quot.sound]
  'ExpBinpacking.phi_strictAnti'    depends on axioms: [propext, Classical.choice, Quot.sound]
  'ExpBinpacking.dstar_pos'         depends on axioms: [propext, Classical.choice, Quot.sound]
  'ExpBinpacking.dstar_antitone'    depends on axioms: [propext, Classical.choice, Quot.sound]
  'ExpBinpacking.overhead_identity' depends on axioms: [propext, Classical.choice, Quot.sound]
  ```
- Scope honesty: the paper states plainly, in the abstract and Appendix B, that the probabilistic and convex-order content is *not* formalised. Accurate.
- Nit: `threshold_iff` uses hypotheses 0<k, 0<Δη matching the model (k=7200/v>0), fine; `phi_zero` needs only k,Δη≠0 — consistent.

## What is sound

- Theorem 3.1 (threshold formula and its derivation) — correct, and its algebraic skeleton kernel-checked.
- Proposition 3.3's headline (D* antitone in Δη; falls when u_t falls) — correct, Lean-checked, and the corrected direction is the right one.
- Theorem 4.3 — both exact finite-sample counterexamples correct, including the repaired increase example.
- Proposition 4.4 — the new exact both-ways asymptotic computation is fully correct: all six rational quantities (rates 1, 5/6, 1/2, 895/1774; utilisations 3/5, 18/25, 4/5, 3548/4475; thresholds 3, 6, 18, 15966/959) verified by an independent chain implementation and simulation.
- Lemma 4.2, §5 convexity facts, §6 numerics + Remark 5.2 discontinuity, §8 error-decomposition bullet — all verified.
- The exponential *solution* formula and the numeric values 2.1945, 0.7183, 1.2564312 — correct (only the wrapping sentence is wrong, see above).
- Reproduction package: the driver's assertions are genuine (signs asserted, not printed), exact where claimed; its saved output matches a fresh reading.

## Recommended repairs

1. **(Required)** §7: replace "The condition E>V is ρ>e^{2ρ}−1 with ρ=λV/2, i.e. ρ<ρ*≈1.2564" with the correct statement, e.g.: "E>V iff e^{λV}>1+2λV, i.e. iff λV>ρ*≈1.2564, where ρ* is the positive root of e^x=1+2x." Drop the ρ=λV/2 substitution or carry it consistently (threshold ρ*/2≈0.6282 with direction ρ>ρ*/2). Add a driver assertion that tests the *iff at both λ=1 and λ=2* against the closed form (the current Part 7 only checks the root value and would not catch this).
2. **(Required)** Prop 3.3 proof parenthetical: insert the missing μ/V — D* = (v/7200)((Δh+η_s(a_s−a_t))/((μ/V)(u_t^{-1}−u_s^{-1})) − a_t) — and have the driver check the identity at parameters with μ/V≠1.
3. (Minor) Fix the stale "telescoping-ODE" comment in `gate.sh` and the `expode` package name.
4. (Minor) In Prop 4.4, add a cross-reference noting that G₃ differs from Theorem 4.3's G₂ (different mean), to prevent the natural misreading that it is the same pair.
5. (Optional) In §6's table caption, state the seed/sample size (they are in the driver, but the paper table gives 4-digit values that are seed-dependent in the third digit).

---

**Audit trail.** Independent verification script: `/tmp/audit_sbp_v3.py` (all checks PASS). Lean gate: `PASS (6 theorems, standard axioms only)`, exit 0, after `lake exe cache get`; six-line axiom report reproduced above. Author driver re-run not relied upon; its saved `verify_output.txt` matches its source, and its assertions were inspected to be genuine sign assertions (not prints).
