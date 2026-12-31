**Verdict: minor revision**  
The principal packing results and numerical values withstand checking, but Theorem 2 contains a false boundary-case assertion, and several statements about scope, asymptotic errors and computational verification require correction.

1. **F1 (minor) — Section 2, Theorem 2.** The assertion “If \(\Delta\eta>0\) and \(B\le a_{\mathrm t}\Delta\eta\) then \(D^{*}\le0\) and stacking is asymptotically strictly faster at every \(D\ge0\)” is false at equality. If \(B=a_{\mathrm t}\Delta\eta\), then \(D^{*}=0\) and \(\varphi(0)=0\), contradicting both the definition of strictly faster and the following sentence of the theorem. For example, take \(F_A\), \(a_{\mathrm s}=a_{\mathrm t}=1\) and constant handling difference \(3/40\). Replace the claim by two cases: strict inequality gives strict superiority at every nonnegative distance; equality gives a limiting tie at zero and strict superiority at every positive distance.

2. **F2 (minor) — Abstract, introduction and Section 2.** “The handling saving exceeds the overhead” is imprecise. The actual positive-switch condition is
   \[
   \Delta h>a_{\mathrm t}\eta_{\mathrm t}-a_{\mathrm s}\eta_{\mathrm s},
   \]
   not a comparison with either overhead individually. Moreover, “The handling side enters through \(B\) and the packing side through \(\Delta\eta\)” suggests a separation that is incomplete when \(a_{\mathrm s}\ne a_{\mathrm t}\), because \(B\) itself contains \(\eta_{\mathrm s}\). State \(B>a_{\mathrm t}\Delta\eta\) explicitly and describe \(B\) as the handling difference adjusted for unequal per-load overheads. The introduction should also qualify “Stacking saves trips and tossing saves handling time” as a regime assumption, not a consequence of the general model.

3. **F3 (informational) — Section 2, Lemma 1.** Checked: the monotonicity of \(g\), the interlacing \(b_k\le c_k\le b_{k+1}\), and \(K'\in\{K-1,K\}\) prove both concatenation inequalities, including the possibility that the existing truck accepts the entire suffix. Empty suffixes are immediate. Both interval processes are measurable, stationary under the i.i.d. shift, integrable, nonnegative and subadditive; ergodicity makes the Kingman limits deterministic. The volume and policy comparisons give the stated ordering. No issue.

4. **F4 (informational) — Section 2, Theorem 2, remaining assertions.** Checked: division by \(X\) removes the final single-leg correction, the strong law applies under the stated handling integrability assumption, and
   \[
   a_{\mathrm s}\eta_{\mathrm s}-a_{\mathrm t}\eta_{\mathrm t}
   =\eta_{\mathrm s}(a_{\mathrm s}-a_{\mathrm t})-a_{\mathrm t}\Delta\eta.
   \]
   The factor \(7200\), root, strict comparison, zero-gap case and reciprocal-affine dependence are correct, subject to F1. No other issue.

5. **F5 (informational) — Section 3, Proposition 3.** Checked: disjoint adjacent pairs give \(\eta_{\mathrm t}\le2\mu/C\); the nonterminal load bound gives \(\eta_{\mathrm t}\le\mu/(C-w)\). Subtracting the volume lower bound and taking the stronger estimate yields the displayed maximum after inversion. The assumptions \(B>0\), \(\Delta\eta>0\) are the correct ones for that inversion. The distinction between a one-sided bound and an order estimate is appropriate. No issue.

6. **F6 (informational) — Section 4, Proposition 4 and discussion.** Checked: convex order gives precisely the three assertions about \(\Delta h\), with integrability supplied by the model for the laws compared. The auxiliary mean-preserving spreads have means \(3/5\) and \(1/2\), respectively. Since the \(4/5\)-boxes must travel singly and the \(2/5\)-boxes can be paired, the two optimal-rate changes \(1\to3/4\) and \(1/2\to5/8\) are correct. The “In contrast” distinction between the handling expectation and the packing term is justified. No issue.

7. **F7 (informational) — Section 4, Theorem 5, convex order and Next-Fit.** Checked: splitting the mass at \(1/2\) equally between \(1/4\) and \(3/4\) gives exactly the two printed target laws and proves the convex-order comparisons. All four reachable load chains are finite and irreducible. Solving their balance equations independently gives, in increasing load order,
   \[
   \begin{array}{c|c}
   F_A&(4,15,1)/20\\
   G_A&(8,1,456,64)/529\\
   F_B&(7,25,13,21)/66\\
   G_B&(12,8,21,18)/59
   \end{array}
   \]
   with the three-state support for \(F_A\) and four-state supports otherwise. The general \(a,b\) solution, opening probabilities, and intermediate factors \(64/529,\ 3711/512,\ 18/59,\ 83/54\) are correct. The Markov-chain ergodic theorem for empirical transition frequencies justifies the opening-rate calculation; an explicit sentence invoking it would improve the proof.

8. **F8 (informational) — Section 4, Theorem 5, optimal rates.** Checked: \(L+\lceil H/2\rceil\) is necessary and sufficient for \(F_A\); \(L\) is necessary and eventually sufficient for \(G_A\). For \(F_B\) and \(G_B\), the volume bounds are attained up to bounded rounding errors by the stated constructions. All three eventual count inequalities follow from strict inequalities between the limiting frequencies. The argument proves the optimal rates without any LP assumption. In “Lemma 1 gives the volume bound \(N_{\mathrm s}(X)\ge\sum_iV_i\)”, more precisely it is the *proof* of Lemma 1 that contains this finite-sample inequality; the lemma's statement gives its limiting consequence.

9. **F9 (informational) — Table 1 and Corollary 6.** Checked: every printed table entry agrees with independent calculation, the script's exact assertions and the supplied output:
   \[
   \begin{array}{c|ccccc}
   &\mu&\eta_{\mathrm t}&\eta_{\mathrm s}&\Delta\eta&\text{decimal}\\\hline
   F_A&11/16&19/20&7/8&3/40&0.0750\\
   G_A&11/16&3711/4232&7/8&1/529&0.0019\\
   F_B&5/12&89/198&5/12&13/396&0.0328\\
   G_B&5/12&83/177&5/12&37/708&0.0523
   \end{array}
   \]
   Within each pair the mean and optimal rate agree, so \(B\) is indeed unchanged under the handling hypothesis. At \(a_{\mathrm t}=0\) the ratios are
   \[
   \frac{3/40}{1/529}=\frac{1587}{40}=39.675,\qquad
   \frac{13/396}{37/708}=\frac{767}{1221}\approx0.6282.
   \]
   Both printed approximations and directions are correct. Corollary 6 contains its own deduction; no separate proof is necessary. Its distinction between formal roots and positive roots is essential and correct.

10. **F10 (informational) — Section 4, Remark 7.** Checked: the three wastes are \(0.2,0.7,0.95\); the midpoint waste exceeds the average \(0.45\). This disproves convexity even with one coordinate fixed. It rules out the proposed convexity argument, not every conceivable argument about expected waste. The remark is appropriately scoped. No issue.

11. **F11 (minor) — Section 4, Atomless examples; Section 6.** “The zero-overhead threshold ratios of Corollary 6 are unchanged” needs the qualification that the scaled roots still admit those ratios. Scaling preserves feasibility exactly, since \(0.9(5/4)=9/8>1\), and preserves convex order by independent positive multiplication. It multiplies both means in a pair by \(19/20\), however, and can change or annihilate \(B\) under affine handling. For example, with \(a_{\mathrm s}=a_{\mathrm t}=0\), \(h_{\mathrm s}(x)=x\), \(h_{\mathrm t}(x)=19/48\), pair \(B\) has original \(B=1/48>0\) but scaled \(B=0\), making the ratio \(0/0\). Require \(B>0\) also for the scaled pair when claiming positive threshold ratios, or explicitly use positive constant handling difference for the atomless counterexamples. Apply the qualification also to “same … threshold ratios” in Section 6. Replace “all four trip rates” by “both trip rates for all four laws.”

12. **F12 (informational) — Section 5, Theorem 8, rank reduction and endpoints.** Checked: the probability integral transform holds for atomless, not necessarily absolutely continuous, laws. Symmetry gives the reflected distribution function, and exceptional quantile levels arising from flat intervals form a countable set. The pair-feasibility equivalence therefore holds simultaneously almost surely for the countably many input pairs. A feasible triple must consist entirely of \(C/3\)-boxes, a null event, including when the support reaches both endpoints. No positive-density or connected-support assumption is missing. The uniform family has the stated admissible range and is strictly ordered in convex order by dilation about its mean. No issue.

13. **F13 (informational) — Section 5, Theorem 8, first-box chain.** Checked: the first-box indices are stopping times; independence of the remaining input gives the fresh-uniform and failed-fit branches. The transition density
   \[
   k(w,y)=1-w+\mathbf1_{\{y>1-w\}}
   \]
   integrates to one. For \(y>1/2\) it is at least \(1/2\), giving minorisation by \(1/4\) times the uniform probability measure on \((1/2,1)\). Thus the stated Doeblin conclusion is justified. The conditional truck-size indicators give bounded martingale differences with respect to successive first-box histories; their strong law, the chain ergodic theorem and inversion of cumulative box counts give the asserted rate. No issue.

14. **F14 (informational) — Section 5, Theorem 8, stationary density.** Checked: equation (3) supplies an absolutely continuous representative, differentiation gives \(g'(y)=g(1-y)\), and then \(g''=-g\). The equality of the two centred trigonometric coefficients, normalisation, positivity, integrated identity and integration-by-parts check of \(q=g(0)=g(1)-1\) are correct. The resulting numerical values are
   \[
   q=0.41524386\ldots,\quad
   \eta_{\mathrm t}=0.70659201\ldots,\quad
   \Delta\eta=0.20659201\ldots,\quad
   u_{\mathrm t}=0.70762193\ldots.
   \]
   In particular \(u_{\mathrm t}=(1/2)/\eta_{\mathrm t}=(1+\cot(1/2))/4\). The theorem's \(0.7076\) and log's \(0.70762\) are consistent roundings, as are the abstract's \(0.7066\), theorem's \(0.70659\) and Remark 10's \(0.2066\). No issue.

15. **F15 (informational) — Section 5, Theorem 8, optimal packing.** Checked: the two-box restriction gives the lower bound. The DKW substitution gives \(2X^{-2}\), and Borel–Cantelli yields simultaneous eventual control of the empirical counts. The \(4X\varepsilon_X+1\) discrepancy accounts for the left limit; ties have probability zero. The shifted matching is feasible by the stated counting contradiction. For large \(X\), it matches \(N_S-m_X\) pairs, since \(|N_L-N_S|\le m_X\), leaving at most \(N_L-N_S+2m_X\le3m_X\) boxes. The resulting almost-sure bound proves \(\eta_{\mathrm s}=1/2\). No issue.

16. **F16 (informational) — Section 5, Corollary 9 and Remark 10.** Checked: symmetry fixes the mean, affine handling fixes \(\Delta h\), and Theorem 8 fixes both rates; thus the formal root is constant for fixed policy parameters and speed, whether or not positive. At \(\delta_{C/2}\) both counts are \(\lceil X/2\rceil\), so the gap vanishes, the root is undefined and \(B>0\) favours tossing. Shrinking symmetric uniform laws establish the asserted weak-topology discontinuity. No issue.

17. **F17 (minor) — Section 6, Limitations.** “An almost-sure \(O(\sqrt{\log X/X})\) error for the optimal count” has the wrong normalisation. The proof gives
   \[
   N_{\mathrm s}(X)-X/2=O(\sqrt{X\log X}),\qquad
   N_{\mathrm s}(X)/X-1/2=O(\sqrt{\log X/X})
   \]
   almost surely. The printed error for the unnormalised count cannot even tend to zero along odd \(X\). Replace “optimal count” by “normalised optimal count \(N_{\mathrm s}(X)/X\)”.

18. **F18 (minor) — Section 6, Reproducibility, and script description.** “The stationary vectors in Table 1” is incorrect: Table 1 contains no stationary vectors. The proof prints some vectors directly and gives formulas for the others; the script computes and asserts all four vectors exactly, but the output log does not print them. Replace the phrase by “the Next-Fit rates in Table 1 and the corresponding stationary vectors given or implied by the proof of Theorem 5”. Make the analogous clarification in the script description. The supplied repetition of the reproducibility paragraph has the same defect.

19. **F19 (minor) — Section 6, configuration LP.** The paragraph says identification of the LP value with \(\eta_{\mathrm s}\) “is supplied by the constructive argument” but never defines the configuration LP or explicitly connects that argument with its fractional constraints. The identification is valid here, not an additional general theorem established in the paper. Define the covering LP \(\min\{\mathbf1^\top x:Ax\ge p,\ x\ge0\}\), with feasible patterns as columns, and note that the limiting constructions supply primal certificates, while the respective dual weights on increasingly ordered sizes are
   \[
   (1/2,1),\quad(0,1),\quad(1/4,1/2),\quad(1/4,3/4).
   \]
   Their objectives give precisely the four printed optimal rates. This makes the claimed connection explicit without relying on numerical LP output.

20. **F20 (informational) — Verification script, exact arithmetic and LP precision.** Checked: reachable-state enumeration, rational construction of the transition matrices and opening probabilities, elimination with the normalisation equation, and exact comparisons implement the stated four chain checks. Pattern enumeration and rational intersection of dual constraint pairs correctly solve the bounded two-variable duals. The floating-point LP independently solves the covering formulation and tests **objective differences** below \(10^{-9}\), not exact floating-point feasibility or certified solver precision. The log reports \(0,0,5.6\times10^{-17},5.6\times10^{-17}\), consistently. Exactness comes from rational enumeration, not those differences. The script does not prove the asymptotic LP identification, symbolic balance formulas, irreducibility, ergodic arguments or optimal constructions.

21. **F21 (informational) — Verification script, convex order and ratios.** Checked: `assert_cx` verifies equal rational means and put-function inequalities at the union of support points. This is sufficient here because the put-function differences are piecewise linear between those points and agree outside the combined support. The script therefore does verify the two finite convex-order comparisons, not merely their means. It does not verify the general convex-order characterisation, Proposition 4, the auxiliary optimal-rate examples or the atomless extension. The two threshold ratios are asserted as exact gap ratios, not obtained by independently implementing the time model or proving Theorem 2. No numerical discrepancy.

22. **F22 (minor) — Section 6, Theorem 8 numerical verification and simulation.** “About three significant digits” should distinguish observed agreement from guaranteed accuracy. The script checks the closed-form \(q,\eta_{\mathrm t},\Delta\eta\) against printed decimals with absolute tolerance \(5\times10^{-6}\), and utilisation with \(5\times10^{-5}\). It does not independently establish the closed forms, derive utilisation, solve the stationary equation, check the continuous-chain algebra or compute the optimal rate \(1/2\); that rate is inserted into the gap calculation. The raw-volume simulation uses seed 3 and \(2{,}000{,}000\) boxes per law, with the following logged results:
   \[
   \begin{array}{c|cc}
   &\text{simulated rate}&\text{absolute deviation}\\\hline
   \text{uniform}&0.70670&1.1\times10^{-4}\\
   \text{triangular}&0.70686&2.7\times10^{-4}\\
   \text{bimodal}&0.70667&7.3\times10^{-5}
   \end{array}
   \]
   All satisfy the strict \(0.002\) tolerance. That tolerance does not guarantee three-significant-digit agreement, although the three observed values do round to \(0.707\). State the observed agreement separately; no confidence interval, simulation-error guarantee or verification over the entire class is provided.

23. **F23 (informational) — Verification record.** Checked by comparing the supplied source and log, not by independently executing the simulation: the reported output is consistent with the print statements, assertion thresholds, precision and computations. The script specifies its dependencies, seed and requirement that assertions remain enabled. It checks all four table decimals and the exact ratios; successful assertions for quantities not printed separately are implicit in the completed run. Recording interpreter and dependency versions would improve reproduction of the stochastic and floating-point outputs. Nothing in the log constitutes an independent proof of the analytical results.

24. **F24 (informational) — Internal apparatus, inventory of printed results and tables.** Checked: the shared statement counter gives exactly the following inventory.
   - Lemma 1 — Trip rates.
   - Theorem 2 — Threshold.
   - Proposition 3 — universal bounds.
   - Proposition 4 — convex order and handling.
   - Theorem 5 — the two spreads and exact rates.
   - Corollary 6 — threshold directions and ratios.
   - Remark 7 — Why convexity arguments fail.
   - Theorem 8 — the distribution-free class and rates.
   - Corollary 9 — constancy of the threshold.
   - Remark 10 — A discontinuity at the degenerate endpoint.
   - Table 1 — Exact trip rates for the two mean-preserving spreads of Theorem 5.

   The separate equation counter gives (1) concatenation, (2) the threshold and (3) stationarity. There are six numbered sections. No duplicate statement numbers, omitted counter values, incorrectly typed numbered environments or residual numbering from another layout were found.

25. **F25 (informational) — Internal apparatus, inventory of numbered cross-references.** Checked: the complete source-order inventory below uses L, T, P, C and Tab for lemma, theorem, proposition, corollary and table, respectively; parentheses denote equation references. Repetitions are retained.
   - Abstract: §2.
   - Introduction: T5, C6, P4, T8, C9, P3.
   - Related work: T8.
   - Section 2: (1), L1, (2).
   - Section 3: (2).
   - Section 4, following Proposition 4: P4.
   - Theorem 5 statement and Table 1 caption: Tab1, T5.
   - Corollary 6: P4, (2).
   - Theorem 5 proof heading and proof: T5, L1.
   - Atomless examples: T5, C6.
   - Corollary 9 proof: T8, (2).
   - Theorem 8 proof heading and proof: T8, (3), (3).
   - Remark 10: T2, T8.
   - Limitations: T8, T8, T5, §4, T5, C6, C9, C6.
   - Reproducibility: Tab1, (3), T8, T5, L1, P3, P4, T8.

   Every reference resolves to the printed number and kind indicated. Neither remark is referenced by number. The script's references to Table 1 and Theorem 8 likewise resolve. The defect concerning the *contents* of Table 1 is F18, not a numbering failure.

26. **F26 (informational) — Related work and bibliography.** All ten bibliography entries are cited, and every citation key resolves. In bibliography order: [1] is used for the bin-packing survey and adjacent-pair argument; [2] for the uniform-input stochastic Next-Fit analysis and Markov-chain methodology; [3] and [4] for related probabilistic packing analyses; [5] for subadditive ergodic theory; [6] for uniform-input expected optimal waste; [7] for the sharp DKW inequality; [8] for Markov-chain ergodicity; [9] and [10] for stochastic orders. The mathematical uses of Kingman's theorem, the DKW bound with constant 2, Doeblin minorisation and convex order agree with their standard formulations. The asserted \(O(\sqrt n)\) expected optimal waste for uniform unit sizes is consistent with the classical result. The supplied materials do not include the cited works, so the original publication details, priority claims and precise coverage of [1]–[4] and [6] could not all be independently authenticated against their full texts; this is not a finding that those citations are incorrect.

27. **F27 (minor) — Introduction, related work and positioning of Theorem 8.** “The proof of Theorem 8 follows the Markov-chain method of [2]” identifies a methodological antecedent but does not explain which aspects of the constant or distribution-free class are already covered by earlier Next-Fit analyses. The paper proves its stated class result internally, but the short related-work paragraph does not establish priority for it. Add a precise comparison of the input classes and conclusions of [2]–[4] with \(\mathcal S_C\), distinguishing any previously known special-case constant from the rank-based extension. Do not imply novelty beyond what that comparison establishes.

28. **F28 (informational) — Abstract, introduction, limitations and interpretation.** Checked: “spread does not determine the direction” is supported by opposite changes under two convex-order comparisons, with unchanged \(B\) within each pair. It is not a claim that the full distribution fails to determine the threshold. The class result establishes constancy on \(\mathcal S_C\), not on arbitrary symmetric laws or arbitrary distributions of fixed mean. The limitations correctly leave other centres, other variability orders and general finite-sample accuracy unresolved, subject to F11 and F17. The handling restrictions are sufficient, although the proofs need only an affine *difference* of handling functions. No simulation is used as a premise of a theorem.

29. **F29 (minor) — Reproducibility, conclusions and AI-use statement.** “All numbered results are proved in the text” is not literally correct until the false endpoint assertion in Theorem 2 is repaired. After that correction the numbered mathematical results are analytical, including the asymptotic rates; finite-law rational calculations and continuous-law simulation are corroborative only. The AI-use paragraph discloses drafting and checking assistance and assigns responsibility to the author; its historical accuracy cannot be independently established from the supplied materials. No further inconsistency in the disclosure, notation, statement kinds or presentation was identified.