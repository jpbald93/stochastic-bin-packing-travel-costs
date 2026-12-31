**Verdict: minor revision.** Every number in Table 1, the threshold ratios and the Theorem 8 constants recomputes correctly, and every proof I checked is sound; the defects are presentational, and two places in the verification record attribute or omit more than they should.

**Inventory (i), printed statements** (one shared counter): Lemma 1 (Trip rates), Theorem 2 (Threshold), Proposition 3, Proposition 4, Theorem 5, Table 1, Corollary 6, Remark 7 (Why convexity arguments fail), Theorem 8, Corollary 9, Remark 10 (degenerate endpoint).

**Inventory (ii), cross-references:** equations (1) eq:nf, (2) eq:dstar, (3) eq:stat. All `\ref`s resolve to a statement of the right kind and number. The hard-coded "Remark~7" in Reproducibility resolves to Remark 7, and the script's "Theorem 8" matches. There are no duplicate numbers and no stale numbering.

1. **F1 (minor) — Reproducibility / proof of Theorem 5.**
   - The text says "the identification of that value with $\eta_s$ is supplied by the constructive argument of the proof of Theorem 5 (dual weights $(1/2,1)$, $(0,1)$, $(1/4,1/2)$, $(1/4,3/4)$ …)". The proof contains no dual weights.
   - Dual weights certify lower bounds, whereas the "constructive argument" supplies upper bounds.
   - The script neither prints nor asserts these weights; it only enumerates dual vertices and takes the maximum.
   - I checked the weights by hand: they give $7/8,7/8,5/12,5/12$ and are dual-feasible.
   - Why it matters: the record attributes to the proof, and implicitly to the script, something neither contains.
   - Fix: either add one line per law to the proof stating the weights as the lower-bound certificate, or reword the sentence. Optionally, assert the weights in the script.

2. **F2 (minor) — Corollary 6 placement and status.**
   - Corollary 6 is printed between the statement of Theorem 5 and its proof. It uses Table 1 before Table 1 is proved, and its argument is inline prose with no proof environment.
   - "the threshold … rises … falls" is a statement about formal roots of (2). Positivity is only stated afterwards, as a side condition ("The formal roots are positive when …").
   - Fix: move Corollary 6 after the proof of Theorem 5. Put its argument in a proof environment. Either state the condition $B>a_t\max\Delta\eta$ as a hypothesis or say explicitly that the formal $D^*$ is meant.

3. **F3 (minor) — Proof of Theorem 5, $F_A$.**
   - "$\eta_t=1-\pi(1)$" is used without comment, although the method just announced is "the stationary probability of [opening]".
   - The two agree because a box joins a truck only on the move $\tfrac12\to1$, so the joining frequency is $\pi(1)$. Direct check: $\tfrac15\cdot\tfrac34+\tfrac34+\tfrac1{20}=\tfrac{19}{20}$.
   - Fix: add that sentence.

4. **F4 (minor) — Proof of Theorem 5.**
   - "All four chains below are irreducible" is asserted without argument.
   - The script's elimination yields a unique solution but never checks irreducibility, and Reproducibility correctly says so.
   - Fix: add one line exhibiting the communicating cycle for each chain.

5. **F5 (minor) — Proposition 4.**
   - Only $\mathbb E|h_s-h_t|(V_G)<\infty$ is assumed. Integrability under $F$ is needed for $\Delta h(F)$ to be finite. It holds by the model assumption $\bar h_m<\infty$, or for convex $\phi$ via the convex order, but neither route is stated.
   - The proof says "the claim is the definition"; the concave case needs $-\phi$.
   - The functions $h_m$ live on $(0,C]$, while the convex order is defined on $\mathbb R$; no extension or interval convention is given.
   - Fix: state the integrability source and the interval convention, and handle the concave case explicitly.

6. **F6 (informational) — Proof of Theorem 8, stationary density.**
   - "Equation (3) makes $g$ absolutely continuous, so it can be differentiated" is loose. A density is defined only a.e.; (3) shows $g$ has a continuous, indeed $C^1$, version.
   - Rigour in fact comes from the later verification that the explicit $g$ satisfies (3), combined with Doeblin uniqueness. That step is correct, as are $g'=g(1-\cdot)$, $\alpha=\beta$, $2\alpha\sin\tfrac12=1$, $q=g(0)=g(1)-1=(\cot\tfrac12-1)/2$ and $\eta_t=1/(1+q)$.
   - Fix: say "has a continuous version", and say that uniqueness under Doeblin makes the verification sufficient.

7. **F7 (informational) — Proof of Theorem 8, optimal packing.**
   - The "+1" for left limits is unnecessary: the DKW event controls $\sup|\widehat F_X-u|$, and this also bounds left limits. It is harmless.
   - The pairing argument and the bound of at most $3m_X$ unpaired boxes are correct.

8. **F8 (minor) — Reproducibility completeness (B, C).**
   - The script supports every number it claims. I recomputed all eight rates, the gaps, the means, $1587/40$, $767/1221$, $q\approx0.41524$, $\eta_t\approx0.70659$, the gap $0.20659$ and the utilisation $0.70762$; the printed $0.7076$ is consistent.
   - The output log matches the claimed maximum deviation ($2.7\cdot10^{-4}<2.8\cdot10^{-4}$).
   - The convex-order test is valid for finite laws: equal means, plus put functions at the union of the supports.
   - The script does **not** check:
     - the optimal-rate side of Theorem 8 ($\eta_s=\tfrac12$);
     - the identification of the LP value with $\eta_s$;
     - the general-$a$ Markov algebra;
     - irreducibility;
     - Corollary 9;
     - the convex monotonicity of the uniform family in $\mathcal S_C$;
     - Remark 10;
     - the decimals $39.7$ and $0.63$.
   - The LP agreement check ($10^{-9}$) is only a floating-point cross-check.
   - The simulation tolerance $2\cdot10^{-3}$ is roughly 7–10 standard errors, so it would not detect a third-decimal error; the paper acknowledges this.
   - Remark 10, the uniform-family claim and the two decimals are missing from the paper's "does not check" list.
   - Fix: add them to that list.

9. **F9 (informational) — Remark 7.**
   - The waste numbers are correct ($0.2$, $0.7$, $0.95>0.45$).
   - The remark concerns non-convexity of a functional on lists. The convex order compares $\mathbb E\phi(V)$ for a single size, so the remark is heuristic, not an obstruction proof.
   - Fix: label it as such.

10. **F10 (informational) — Prior art (E).**
    - All ten bibliographic entries are accurate in authors, venue, year and pages, and the attributions match the cited works: CSHY and Hofri on Next-Fit with uniform sizes, Lueker on $O(\sqrt n)$ optimal waste, Massart on the DKW constant, Kingman, Meyn–Tweedie on Doeblin.
    - The paper does not say whether the constant $2/(1+\cot\tfrac12)$, or Next-Fit rates for laws on $(C/3,2C/3)$, have appeared before. Next-Fit with uniform sizes on general intervals has been studied in the literature following CSHY and Hofri.
    - Fix: add a sentence on novelty after a literature check, or soften "We also identify".

11. **F11 (informational) — Presentation.**
    - "Draft, December 2026" and "this note" are inappropriate for a frozen submission.
    - Fix: give a proper date and use consistent self-description.

**Checked, no issue:**
- Lemma 1: the concatenation bound (1) via $b_k\le c_k\le b_{k+1}$, and the Kingman hypotheses.
- Theorem 2: the algebra and the boundary cases.
- Proposition 3: the adjacent-pair argument, the bound $\ell_k>C-w$, and the bound on $D^*$.
- Theorem 5:
  - both convex-order spreads;
  - all four stationary vectors and Next-Fit rates;
  - all four optimal-rate arguments;
  - the $\eta_s$ examples after Proposition 4 ($1\to3/4$, $1/2\to5/8$).
- The atomless scaling: the least infeasible total is $5/4$, $0.9\cdot5/4>1$, and the convex order and equal means are preserved.
- Theorem 8:
  - the rank reduction (symmetry and a null tie event);
  - three boxes fit only at $C/3$;
  - the transition density and Doeblin bound $k\ge\tfrac12$ on $(\tfrac12,1)$;
  - the martingale law of large numbers.
- Corollary 9 and Remark 10.
- Abstract and introduction against body: all numbers and claims agree.
- AI-use statement: present and adequate.
- (G) The text plainly separates proved results from computational corroboration. The simulation is used only as corroboration, never as evidence for a theorem.