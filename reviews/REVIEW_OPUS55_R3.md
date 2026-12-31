**Verdict: minor revision.** I re-derived every printed proof and every number and found them correct; the defects are wording, logical linking and the description of the verification record, not the mathematics.

**F1 (minor) — Corollary 6, logical linking.** The text reads "the same $\etas$, hence the same $\Delta h$ (by Proposition 4) and the same $B$". $\Delta h$ does not follow from $\etas$. It follows from equal means together with affine $h_{\mathrm s}-h_{\mathrm t}$, which is the affine case of Proposition 4. Equal $\etas$ is then needed separately to make $B$ equal. Fix: "the same mean, hence the same $\Delta h$ (Proposition 4, affine case); together with the same $\etas$ (Table 1), the same $B$."

**F2 (minor) — Reproducibility paragraph against the script.** The paragraph says the script does not check "the Markov-chain algebra". It also says it checks "the stationary vectors in Table 1".
- The script does build and solve each of the four load chains exactly (`nf_rate`). It therefore independently confirms the four stationary vectors and Next-Fit rates. What it does not check is the general-$a$ formulas for $\pi$ and $\etat$ in the proof of Theorem 5.
- Table 1 contains no stationary vectors.
- The $G_A$ and $G_B$ vectors that the script asserts ($8/529,1/529,456/529,64/529$ and $12/59,8/59,21/59,18/59$) are never printed in the paper. I checked that they agree with the printed formulas.
- The output log does not print any stationary vector.

Fix: write "the stationary vectors of the four load chains in the proof of Theorem 5", and "does not check the general-$a$ algebra"; optionally print the vectors.

**F3 (minor) — Script docstring.** The docstring says the script checks "the closed forms and decimals of Theorem 8". It only evaluates decimal values of the closed forms to $5\cdot10^{-6}$ (the utilisation to $5\cdot10^{-5}$). It does not check the identity $2/(1+\cot\frac12)=2\sin\frac12/(\sin\frac12+\cos\frac12)$, $g$, (3), $q=g(0)$, or $\etas=\frac12$. The paper's own paragraph states this correctly. Fix: the docstring should say "decimals of the closed forms".

**F4 (minor) — Simulation record.** The tolerance $2\cdot10^{-3}$ is not justified by a standard-error estimate. It is roughly ten times the observed deviations ($7\cdot10^{-5}$ to $2.7\cdot10^{-4}$), so the test would not distinguish nearby constants. "About three significant digits" overstates what a $\pm0.002$ tolerance certifies. The simulation also does not test $\etas=\frac12$ or capacity $C\ne1$, and it uses a single fixed seed. It is correctly presented as corroboration only. Fix: state an estimated standard error (batch means), tighten the tolerance accordingly, or say "agreement to about $2\cdot10^{-3}$".

**F5 (minor) — What the script does not check (unstated items).** Beyond what the paper already lists, the script does not check:
- the $\etas$ values in Section 4 ($1\to3/4$, $1/2\to5/8$);
- the waste arithmetic of Remark 7;
- the atomless scaling argument;
- Corollary 9;
- the convex order of the uniform family.

I re-derived all of these by hand: $\etas(\frac12\delta_{2/5}+\frac12\delta_{4/5})=\frac12+\frac14$; $\etas(\frac34\delta_{2/5}+\frac14\delta_{4/5})=\frac14+\frac38$; wastes $0.2$, $0.7$, $0.95$; $0.9\cdot\frac54>1$. They are correct. The script does check the convex order of the atomic pairs; its check at support points suffices for piecewise-linear put functions. Fix: add these items to the list of unchecked claims, or add asserts for them.

**F6 (minor) — Proposition 4, hypotheses.** Integrability is assumed only under $F$ ($\bar h_m=\E h_m(V_1)<\infty$). The comparison also needs $\E|h_{\mathrm s}-h_{\mathrm t}|(V_G)<\infty$. Fix: assume integrability under both laws.

**F7 (minor) — Proof of Theorem 5, $G_B$ paragraph.** "Lemma 1 gives the volume bound" is imprecise. The bound is the one-line inequality $C N_{\mathrm s}\ge\sum V_i$, which appears inside the proof of Lemma 1 (and the $F_B$ paragraph uses it without citation). Fix: cite it uniformly, or state it in Section 2 as a displayed inequality.

**F8 (minor) — Remark 7, last sentence.** "In pair B it replaces halves … by large boxes" omits that each half is replaced by a quarter and a large box. Fix: "by quarters and large boxes; the large boxes are often sent off alone".

**F9 (informational) — Proof of Theorem 8, optimal packing.**
- The "+1" in the count bound ("left limit differs … by at most one atom") is unnecessary. The uniform DKW bound already controls left limits, so the bound is $4X\varepsilon_X$. It is harmless.
- Massart's constant needs $e^{-2X\varepsilon^2}\le\frac12$, which holds here for $X\ge2$; a one-line note would help.
- The derivation of $g$ from $g''=-g$ is redundant given the direct verification plus Doeblin uniqueness. Either keep it as motivation or say so.

**F10 (informational) — Prior art.**
- The citation data for [1]–[10] are correct as far as I can check, and every reference is cited.
- Kingman's theorem is originally from J. R. Statist. Soc. B 30 (1968); [Kin] (1973) is the survey. Consider citing the 1968 paper.
- The paper does not say whether the constant $2/(1+\cot\frac12)$, or Next-Fit on sizes in $(C/3,2C/3)$, appears in the earlier Next-Fit literature ([CSHY], [Hof], [Kar]). The paper makes no explicit novelty claim, but a sentence on what is new would be appropriate.
- "Follows the Markov-chain method of [CSHY]" is fair.

**F11 (informational) — Abstract and Section 5, terminology.** "Continuous distribution" is defined as atomless in Section 5 but not in the abstract. The proof uses only atomlessness, so this is correct. Fix: say "atomless" in the abstract.

**Remaining checks.**

- **(A) Mathematics.** All arguments check out; I found no issue beyond F1, F6, F7 and F9.
  - *Lemma 1:* $b_k\le c_k\le b_{k+1}$ holds by induction and monotonicity of $g$; the Kingman hypotheses are met.
  - *Theorem 2:* algebra re-derived; correct.
  - *Proposition 3:* the adjacent-pair bound, the $w$-bound, and the $\max\{1,(C-w)/w\}$ form are correct.
  - *Theorem 5 chains:* all four stationary vectors and rates recomputed: $19/20$, $3711/4232$, $89/198$, $83/177$.
  - *Theorem 5 optimal rates:* $7/8$, $7/8$, $5/12$, $5/12$.
  - *Theorem 8:* rank reduction (including the null tie events and that three boxes fit only at $C/3$), kernel $k$, Doeblin minorisation, $g'(y)=g(1-y)$ forcing $\alpha=\beta$, normalisation, positivity, $q=g(1)-1=g(0)$, martingale LLN, and the pairing count (at most $3m_X$ unpaired boxes) all verified.
  - *Remark 10:* correct.
- **(B), (C) Prose against code and verification record.** Only F2–F5. The LP value is exact by dual vertex enumeration and matches the floating-point LP to $5.6\cdot10^{-17}$. The log agrees with every asserted number.
- **(D) Numbers and statement apparatus.**
  - Statements: Lemma 1, Theorem 2, Proposition 3, Proposition 4, Theorem 5, Corollary 6, Remark 7, Theorem 8, Corollary 9, Remark 10.
  - Table 1; equations (1) nf, (2) dstar, (3) stat.
  - All cross-references (`\ref` to statements, table and equations) resolve to items of the right kind. There are no duplicate numbers and no stale numbering. The script's references to "Theorem 8" and "Table 1" match.
  - Every number in Table 1 checks: gaps $3/40$, $1/529$, $13/396$, $37/708$ and their decimals.
  - Threshold ratios: $1587/40\approx39.7$ and $767/1221\approx0.63$.
  - Theorem 8 numbers: $\etat\approx0.70659$, $q\approx0.41524$, $\Deta\approx0.20659$, utilisation $\approx0.7076$; these are consistent with the abstract's $0.7066$.
- **(E) Prior art, citations and scope.** Only F10.
  - The "in contrast" sentence (handling is ordered, packing is not) is accurate.
  - The limitations section matches what is unproved.
  - The AI-use statement is present.
- **(F) Consistency and presentation.** Abstract and body agree. Apart from F8 and F11, no issue.
- **(G) Limits and interpretation gap.** All numbered results are proved in prose, and the simulation is used only as corroboration. No issue beyond F4.
- **(H) Other defects.** Checked; no further defect found.