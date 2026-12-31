**Verdict: major revision**

The principal trip-rate calculations and counterexamples are correct, but the paper overstates the generality of its threshold conclusions, leaves gaps in the proof of Theorem 8, and describes numerical verification more strongly than the supplied record warrants.

1. **F1 (major) — Abstract and Introduction: existence of a threshold.** The assertions “stacking uses fewer trucks but takes longer per box” and “the policies then switch at a critical distance” are not consequences of the model. The model permits equal trip rates, either ordering of handling costs, and nonpositive formal thresholds. For \(v>0\) and \(D\ge0\), a genuine positive switch requires \(\Delta\eta>0\) and \(B>a_{\mathrm t}\Delta\eta\). State these conditions in the abstract and introduction; distinguish a formal root from an economically meaningful switch.

2. **F2 (major) — Abstract and Sections 2 and 4: dependence on the distribution.** “Inversely proportional to the gap” is incorrect in general:
   \[
   D^*=\frac{vB}{7200\Delta\eta}-\frac{va_{\mathrm t}}{7200}.
   \]
   Even with fixed \(B\), it is the shifted threshold that is inversely proportional to the gap unless \(a_{\mathrm t}=0\). Moreover, \(B\) itself can depend on \(F\). The abstract's conclusion that \(D^*\) “does not depend on the distribution at all within this class” omits the handling hypothesis of Corollary 9. State the fixed-parameter qualifications and restrict the distribution-free threshold claim accordingly.

3. **F3 (informational) — Lemma 1, trip rates.** Checked: inequality (1), the concatenation argument and the application of Kingman's theorem are correct. Monotonicity of \(g\) follows from positivity of the volumes; the interlacing \(b_k\le c_k\le b_{k+1}\) gives the asserted difference of at most one truck. The arrays are stationary under the i.i.d. shift, integrable, nonnegative and subadditive, and ergodicity makes the limiting rates deterministic. The optimal-packing and volume lower bounds follow as stated. For complete endpoint notation, set \(g(n)=n\), stop the recurrence on first reaching \(n\), and treat an empty initial sequence separately.

4. **F4 (minor) — Theorem 2, threshold.** Checked: the factor \(7200\), cancellation of the final one-way leg, overhead identity, strong-law limit and equation (2) are correct. However, “asymptotically strictly faster” should explicitly mean a strictly negative limiting *per-box* time difference. At \(D=D^*\) the proof gives only a zero limiting difference per box, not equality of total times or a conclusion about their eventual ordering. State \(v>0\), \(D\ge0\), and clarify this distinction.

5. **F5 (major) — Proposition 3, hypotheses and interpretation.** The two upper bounds on \(\Delta\eta\) are correct: disjoint adjacent pairs give \(\eta_{\mathrm t}\le2\mu/C\), and the nonfinal loads give \(\eta_{\mathrm t}\le\mu/(C-w)\). The displayed consequence “when \(B>0\)” nevertheless uses an undefined \(D^*\) when \(\Delta\eta=0\); it also uses \(w\) without explicitly retaining the bounded-support hypothesis. For example, a deterministic box of size \(C/2\) satisfies the support hypothesis but has zero gap. Require \(\Delta\eta>0\), specify \(0<w<C\) for the \(w\)-dependent bound, and give the universal version separately, or define a suitable extended threshold.

6. **F6 (minor) — Section 3, interpretation of the bounds.** “Tossing remains the better policy out to a distance of order \(C/w\)” does not follow. The result is a one-sided bound involving \(v,B,a_{\mathrm t},C/\mu\) as well as \(C/w\); it neither establishes a two-sided order estimate nor ensures that tossing is initially better. For fixed positive \(B\) and small \(w/C\), even the displayed lower-bound term contains \(C/\mu\ge C/w\). Replace the sentence with the precise conditional lower-bound interpretation. The adjacent-pair comparison with twice optimal packing is valid; distinguish actual optimal truck counts from the fractional volume bound if a finite-sample comparison is intended.

7. **F7 (major) — Proposition 4 and Introduction, handling versus packing.** Proposition 4 itself is correct by the definition of convex order, subject to the stated integrability assumptions. The introduction's “In contrast, the handling side of the trade-off is ordered by the convex order” is not what it proves. Section 2 calls \(B\) the handling side, whereas Proposition 4 orders only \(\Delta h\), and only under shape assumptions. The term \(\eta_{\mathrm s}(a_{\mathrm s}-a_{\mathrm t})\) need not remain constant. For example, with \(C=1\),
   \[
   \delta_{1/2}\le_{\mathrm{cx}}\tfrac14\delta_{1/5}+\tfrac34\delta_{3/5},
   \]
   but the optimal rate changes from \(1/2\) to \(3/4\). Replace “handling side” here by “mean per-box handling-time difference” and state the convexity/concavity qualification. Do not assert an ordering of \(B\) without additional assumptions.

8. **F8 (informational) — Theorem 5, convex order and finite Markov chains.** Checked: both transformations replace the mass at \(1/2\) by its equal split between \(1/4\) and \(3/4\), so Jensen's inequality proves both convex-order claims. All four reachable load chains are irreducible. The balance calculations give:
   - \(F_A\): \(\pi=(1/5,3/4,1/20)\) in the printed state order, and opening rate \(19/20\).
   - \(G_A,G_B\): writing \(p=\pi(1)\), the stationary vector is \(p(a,a^2,a+b/a,1)\), with \(p=((1+a)^2+b/a)^{-1}\). The opening probability is \(p[1+b(a^2+a+b/a)]\). The printed intermediate factors \(64/529,\ 3711/512,\ 18/59,\ 83/54\) and resulting rates \(3711/4232,\ 83/177\) are correct.
   - \(F_B\): \((7,25,13,21)/66\) satisfies the balance equations and gives \(21/66+(2/3)(13/66)=89/198\).

   The stationary opening probabilities give the almost-sure rates by the finite-chain ergodic theorem, including the negligible initial truck. No numerical or algebraic error found.

9. **F9 (minor) — Theorem 5, optimal rates.** “Fill every truck except \(O(\sqrt X)\) of them” is asserted without proof or a probabilistic qualification. The claimed rates are correct, and a stronger elementary argument avoids any fluctuation estimate. Write \(Q,H,L\) for the relevant quarter, half and three-quarter counts. In \(F_A\) the optimum is \(L+\lceil H/2\rceil\), a matching lower and upper bound. In \(G_A\), eventually \(Q\le L\) almost surely, so \(L\) trucks are necessary and sufficient. In \(F_B\), eventually \(H\ge\lfloor Q/2\rfloor\); use that many half-plus-two-quarter loads, then pair remaining halves, with only bounded leftovers. In \(G_B\), eventually \(Q\ge L\); pair every large box with a quarter and group remaining quarters by fours. These eventual inequalities follow from the strong law. In the latter two cases the volume lower bound is attained up to \(O(1)\) trucks. Include this argument rather than the unsupported square-root estimate.

10. **F10 (informational) — Table 1 and Corollary 6, complete numerical check.** Checked: every entry agrees with independent arithmetic from the printed distributions and rates, and every rate and gap agrees with the supplied output.

   | Law | Mean | \(\eta_{\mathrm t}\) | \(\eta_{\mathrm s}\) | \(\Delta\eta\) | Four-decimal gap |
   |---|---:|---:|---:|---:|---:|
   | \(F_A\) | \(11/16\) | \(19/20\) | \(7/8\) | \(3/40\) | 0.0750 |
   | \(G_A\) | \(11/16\) | \(3711/4232\) | \(7/8\) | \(1/529\) | 0.0019 |
   | \(F_B\) | \(5/12\) | \(89/198\) | \(5/12\) | \(13/396\) | 0.0328 |
   | \(G_B\) | \(5/12\) | \(83/177\) | \(5/12\) | \(37/708\) | 0.0523 |

   Within each pair the means and optimal rates agree, so the common affine-handling hypothesis indeed makes \(B\) equal. For common \(v\), fixed overheads and \(B>0\), equation (2) gives the claimed opposite directions. At \(a_{\mathrm t}=0\) the ratios are exactly
   \[
   \frac{3/40}{1/529}=\frac{1587}{40}=39.675,\qquad
   \frac{13/396}{37/708}=\frac{767}{1221}\approx0.6282.
   \]
   Both printed approximations and both logged fractions are correct. Positive physical switch distances in the general-overhead interpretation still require the additional condition in F1.

11. **F11 (minor) — Remark 7, waste.** The three waste values \(0.2,0.7,0.95\) are correct, and \(0.95>(0.2+0.7)/2\) establishes nonconvexity. But “waste jumps upward whenever a load crosses a truck boundary” is too strong: a changed intermediate boundary need not increase the final truck count. For example, changing the first size in \((0.59,0.4,0.4)\) to \(0.61\) moves the first boundary but both sequences use two trucks. Also, “unusable halves” is misleading because halves pair in \(F_A\). Define waste as \(C\NF(\sigma)-\sum_i x_i\), say it *can* jump when the final truck count changes, and specify that those halves cannot accompany the large boxes.

12. **F12 (informational) — Section 5, class definition and rank reduction.** Checked: interpreting “continuous distributions” as atomless laws, the proof works without strict monotonicity of the CDF or the existence of a density for \(F\). The probability integral transform gives independent uniform ranks; symmetry gives \(\Phi(C-x)=1-\Phi(x)\). Flat portions of the CDF do not invalidate the almost-sure equivalence, since a discrepancy in the reverse implication would require the rank sum to equal one, a null event for distinct boxes. All triples have total at least \(C\), with equality only at three copies of \(C/3\), an almost-sure impossibility even over the countably many triples. The endpoint \(a=C/6\) is valid; \(a=0\) is excluded. The centered uniform family is increasing in convex order by convexity and symmetry under dilation, with distinct variances for distinct positive widths. No issue with these conclusions.

13. **F13 (minor) — Theorem 8, first-box chain and stationary density.** The kernel and Doeblin claim are correct. For \(w\le1/2\) the constant component is at least \(1/2\); for \(w>1/2\) and \(y>1/2\) the indicator is one. Thus the minorization is \(K(w,\cdot)\ge(1/4)\nu(\cdot)\) with \(\nu\) uniform on \((1/2,1)\). Equation (3) admits a continuous version extending to the endpoints, then \(g'(y)=g(1-y)\), \(g''=-g\); the reflection identity selects the printed combination and its integral is \(2\sin(1/2)\) before normalization. The formula for \(q=g(0)\) is correct. Add that first-box indices are stopping times for the revealed input sequence, justifying conditional freshness, and that the integral equation supplies the regularity needed for differentiation and endpoint evaluation.

14. **F14 (major) — Theorem 8, passage from stationarity to trip rate.** “The mean number of boxes per truck is therefore \(1+q\), and \(\eta_{\mathrm t}=1/(1+q)\)” skips the almost-sure reward and inversion argument. The two-box indicator is not simply a function of \(W_k\); the stated chain law of large numbers alone does not establish its empirical average. Let \(I_k\) indicate a two-box truck. Conditional on the history through its first box, \(\mathbb E[I_k\mid\mathcal F_k]=1-W_k\). The bounded martingale differences \(I_k-(1-W_k)\) average to zero almost surely, and the chain law gives the average of \(1-W_k\) as \(q\). Hence the first \(n\) completed trucks contain \(n(1+q)+o(n)\) boxes almost surely; invert this relation, allowing one terminal partial truck. Supply this argument or an equivalent ergodic reward theorem.

15. **F15 (major) — Theorem 8, optimal-packing empirical bound.** “By the Dvoretzky–Kiefer–Wolfowitz inequality ... the counts ... differ by at most \(m_X\)” is not justified as written. The samples have random, generally unequal sizes; treating them merely as two samples from the same uniform law does not establish the stated deterministic constant. A direct repair is to define, for every original observation,
   \[
   Y_i=\begin{cases}U_i-1/2&U_i>1/2,\\1&\text{otherwise},\end{cases}
   \quad
   Z_i=\begin{cases}1/2-U_i&U_i\le1/2,\\1&\text{otherwise}.\end{cases}
   \]
   Each sequence is i.i.d., with common CDF \(t\) on \(0\le t\le1/2\). Their empirical counts there are precisely the two counts in the proof. Apply DKW separately with \(\epsilon_X=\sqrt{\log X/X}\) and take a union bound: the failure probability is at most \(4X^{-2}\), which is summable. This proves the printed \(m_X\) almost surely eventually, without assuming independence between the two empirical processes.

16. **F16 (minor) — Theorem 8, matching endpoints.** “Pairing the \(k\)-th smallest \(A\) with the \((k+m_X)\)-th smallest \(B\) is then feasible for every \(k\)” is literally false when that \(B\) index does not exist. For counts \(L,S\), restrict to \(1\le k\le\min(L,(S-m_X)_+)\). At \(t=B_{(k+m_X)}\) the count bound guarantees at least \(k\) values of \(A\) no greater than \(t\). At \(t=1/2\) it gives \(|L-S|\le m_X\), so at most \(3m_X\) boxes remain unmatched. The asserted upper bound and lower bound \(N_{\mathrm s}(X)\ge X/2\) then establish \(\eta_{\mathrm s}=1/2\).

17. **F17 (informational) — Theorem 8 and Corollary 9, numerical and logical check.** Checked:
   \[
   \cot(1/2)\approx1.830487722,\quad q\approx0.415243861,\quad
   \eta_{\mathrm t}\approx0.706592007,\quad
   \Delta\eta\approx0.206592007,\quad
   u_{\mathrm t}\approx0.707621930.
   \]
   The trigonometric identity, normalization, \(0.41524\), \(0.70659\), \(0.20659\), \(0.7076\), and the abstract's \(0.7066\) are correct, with angles in radians. The script's prediction is the same Next-Fit constant. Symmetry fixes \(\mu=C/2\), and Theorem 8 fixes \(\eta_{\mathrm s}=1/2\), so Corollary 9 follows for common affine or constant handling functions and fixed other parameters. It concerns the formal threshold; its positivity is not automatic.

18. **F18 (major) — Remark 10, degenerate endpoint.** “Tossing is better at every distance” is false without a cost hypothesis. At \(V=C/2\) both counts are \(\lceil X/2\rceil\), the gap is zero, and the limiting sign is that of \(B\), exactly as Theorem 2 says. Stacking can be better, or there can be a limiting tie. Moreover, “The threshold is therefore discontinuous in the distribution” does not follow as written: equation (2) leaves \(D^*\) undefined at this endpoint. What is proved is discontinuity of \(\Delta\eta\) under weak convergence, for example along the shrinking centered uniforms. Restrict “any continuous symmetric perturbation” to the prescribed support class. If desired, define \(D^*=+\infty\) in the zero-gap, positive-\(B\) case and demonstrate threshold discontinuity with fixed positive \(B\) and fixed overheads. Specify the topology and remove the unsupported general inference about “no smooth measure of variability.”

19. **F19 (major) — Limitations, fluctuation rates.** “Fluctuations of \(N_m(X)/X\) about \(\eta_m\) are of order \(X^{-1/2}\)” is neither proved nor correctly qualified. Deterministic inputs can have only rounding errors of order \(X^{-1}\); almost-sure deviations need not be \(O(X^{-1/2})\) even for the elementary \(F_A\) count, where binomial fluctuations exhibit iterated-logarithm behavior. A concentration estimate about an expectation would also require control of the bias relative to the limiting rate. Delete the assertion or provide a theorem with explicit distributional assumptions, centering and mode of convergence. Replace “All statements are asymptotic” by a distinction between finite deterministic inequalities, distributional comparisons and asymptotic trip/time results.

20. **F20 (major) — Limitations, unsupported simulation claim.** “For ... uniform sizes about \(C/4\), simulation suggests that \(\Delta\eta\) increases with spread” has no supporting experiment in the accompanying script or log. All three simulated laws are centered at \(C/2\), and no simulation computes an optimal rate. Moreover, strict increase is impossible throughout the suggested family: for \(V_i=C/4+aZ_i\), \(Z_i\) uniform on \((-1,1)\), \(0<a\le C/20\), every triple fits, five boxes almost surely do not fit, and four fit exactly when their \(Z_i\) sum is nonpositive. All packing feasibility decisions, including optimal ones, are therefore invariant under \(a\) on that interval under the common coupling. Remove the claim or supply a separate reproducible experiment, distinguish nondecreasing from strictly increasing, and acknowledge this plateau.

21. **F21 (major) — Reproducibility, exact versus floating-point verification.** “The exact values in Table 1 ... are checked” conflates several different checks. The script constructs the discrete load chains and solves their stationary systems by exact rational elimination. Those four Next-Fit comparisons are exact. The optimal rates, however, are checked by a floating-point configuration-covering LP, with
   `abs(opt_rate(d) - float(op)) < 1e-9`.
   The configuration enumeration is rational, but the solver data and objective are floating point. The log prints the *supplied expected fraction* `op`, not the computed LP objective. There is no exact LP certificate, independent precision validation, reported residual, or explicit solver-success check. The tolerance is an acceptance criterion, not a certified error bound or proof of asymptotic LP equivalence. Describe this as numerical corroboration of the analytic optimal-packing arguments. Check solver success and publish objective values and residuals if retaining the numerical verification claim.

22. **F22 (minor) — Reproducibility, scope of the rational checks.** The gap assertion is `nf - op == gap`, using the hard-coded target fractions, not an independently exact optimal-rate computation. The mean assertions check equality within each pair, not the printed mean values \(11/16\) and \(5/12\). The four decimal gaps are not checked, and the ratios are printed from literal fractions rather than asserted against the claimed answers. The script checks neither convex order nor the handwritten balance-equation derivations, stationary vectors, optimal lower bounds, or the threshold algebra. Its independent finite-chain solution corroborates the final Next-Fit rates, not every intermediate identity. Add explicit mean, rounding and ratio assertions or narrow the stated scope of the checks. The independent arithmetic in F8–F10 resolves these points for this revision.

23. **F23 (major) — Reproducibility, Theorem 8 simulation.** “The constant of Theorem 8 ... [is] checked” and “the rank-based rate by simulation” need qualification. The script evaluates the proposed formula numerically and runs ordinary Next-Fit directly on generated volumes, not on transformed ranks or the first-box chain. It uses seed \(3\), \(2{,}000{,}000\) boxes per law, and absolute acceptance tolerance \(2\times10^{-3}\). The uniform, triangular and symmetric two-interval laws all belong to \(\mathcal S_1\). The logged estimates \(0.70670,0.70686,0.70667\) differ from the logged \(0.70659\) by approximately \(0.00011,0.00027,0.00008\); all pass. The script does **not** check the optimal-rate side of Theorem 8, its utilization, the stationary integral equation, the Markov-chain algebra, or the universal quantifier over the class. It supplies no confidence calculation or statistical justification of the tolerance. Describe these as three finite-sample consistency checks, not verification of the theorem or exact constant. No simulation is needed as proof of the theorem once F14–F16 are addressed.

24. **F24 (minor) — Verification record and surviving numbering.** The script comment “Theorem 5: the same Next-Fit rate for every continuous symmetric law” is stale: this is **Theorem 8**; Theorem 5 concerns the discrete spreads. Correct the comment. The supplied output otherwise matches the script's expected print structure, rational targets, ratio computation and numerical acceptance tests. The log alone is not an independent rerun or evidence of exact LP precision. State the required dependencies and versions, random seed, sample sizes and both tolerances in the reproducibility record; require assertions to be enabled, since the checks are implemented using `assert`. The separately quoted verification paragraph agrees verbatim in substance with the paper, including its overstatement.

25. **F25 (informational) — Internal apparatus, inventory of printed statements and tables.** Checked the shared theorem counter in source order. The complete inventory is:

   | Printed designation | Printed title or identifying subject |
   |---|---|
   | Lemma 1 | Trip rates |
   | Theorem 2 | Threshold |
   | Proposition 3 | Universal gap and threshold bounds |
   | Proposition 4 | Convex order and handling-time difference |
   | Theorem 5 | Two discrete convex-order counterexamples |
   | Table 1 | Exact trip rates for the two mean-preserving spreads |
   | Corollary 6 | Threshold directions and ratios |
   | Remark 7 | Why convexity arguments fail |
   | Theorem 8 | Distribution-free rates on \(\mathcal S_C\) |
   | Corollary 9 | Distribution-free threshold under affine handling |
   | Remark 10 | A discontinuity at the degenerate endpoint |

   The numbered equations, on a separate counter, are (1) Next-Fit concatenation, (2) threshold formula, and (3) stationary-density equation. There are ten numbered statement environments, one table and three numbered equations. No two statements share a number; no printed result is missing from the sequence. Untitled statements in this inventory are identified by subject, not assigned invented printed titles.

26. **F26 (informational) — Internal apparatus, complete numbered cross-reference inventory.** Checked all 22 numbered statement, table and equation reference occurrences in the LaTeX, in reading order:

   | Location | References in order |
   |---|---|
   | Introduction, conjecture paragraph | Theorem 5; Proposition 4; Theorem 8; Proposition 3 |
   | Introduction, Related work | Theorem 8 |
   | Lemma 1 proof | (1) |
   | Theorem 2 proof | Lemma 1 |
   | Paragraph following Theorem 2 | (2) |
   | Proposition 3 proof | (2) |
   | Theorem 5 statement | Table 1 |
   | Table 1 caption | Theorem 5 |
   | Corollary 6 | (2) |
   | Theorem 5 proof heading | Theorem 5 |
   | Theorem 5 proof, optimal rates | Lemma 1 |
   | Theorem 8 proof heading | Theorem 8 |
   | Theorem 8 proof, differentiation | (3) |
   | Theorem 8 proof, integration | (3) |
   | Remark 10 | Theorem 8 |
   | Limitations, third item | Theorem 8 |
   | Limitations, fourth item | Theorem 5 |
   | Reproducibility | Table 1; Theorem 8 |

   Every LaTeX reference resolves to a printed object of the stated number and kind; there is no stale numbered reference in the paper itself. The separate verification claim repeats Table 1 and Theorem 8 correctly. The only surviving earlier numbering identified is the script comment in F24. Correct numerical resolution does not cure the substantive mischaracterizations of Proposition 4 and Theorem 8 identified above.

27. **F27 (minor) — Related work, citations [1]–[10] and attribution.** The complete citation-use inventory is: Introduction [9,10]; Related work [2], [4], [3], [1], [6], [2], [9,10]; Lemma 1 [5]; Theorem 8 [8] and [7]. All ten bibliography entries are cited and each citation key resolves. The uses of [5] for the subadditive theorem, [7] for DKW, [8] for Markov-chain ergodicity, and [9,10] for convex order are mathematically appropriate. The uniform Next-Fit attribution to [2] and expected \(O(\sqrt n)\) uniform optimal-waste attribution to [6] are consistent with the standard results; [1] is cited as a survey, [3,4] merely as related analyses. The external works themselves are not included in the supplied record, so their exact bibliographic details, precise hypotheses, and coverage of this particular symmetric class have not been independently source-verified here. Do not treat this inventory as an external literature certification. Give pinpoint references for [2] and [6], and state what [3] and [4] establish that bears on the present result, rather than relying on “see also.” Use a two-digit bibliography label width for ten entries.

28. **F28 (minor) — Introduction and Related work, scope and positioning.** “We give three results” is a statement of content, not an established priority claim. The rank reduction shows that the symmetric-class calculation reduces to a single uniform-rank problem; the paper should distinguish that observation, the particular stationary calculation, and the existing Markov-chain methodology explicitly. Establish whether earlier analyses [2–4] already imply the constant or its special cases before implying novelty. The counterexamples establish failure of both universal monotonicity directions under convex order, even with common affine handling and zero tossing overhead. They do not establish that every possible variability statistic is incapable of determining a threshold. Replace the broader “does not determine” and “no smooth measure” formulations where necessary with this precise nonmonotonicity statement. The open question about a different order is not answered by Theorem 5.

29. **F29 (minor) — Abstract, notation and presentation.** “With all four trip rates computed exactly” is ambiguous: there are four distributions, each with two trip rates, hence eight rate entries and four gaps. Say “both trip rates for each of four distributions.” Define \(V_F,V_G\) as variables having the indicated laws when introducing convex order, and distinguish the assumption of a common handling function across distributions from independence of box volume. The proof headings for Theorems 5 and 8 correctly refer back past their intervening corollaries; the latter are immediate consequences, but an explicit sentence deriving Corollary 9 from the common mean and common optimal rate would make its additional hypothesis harder to overlook. The AI-use disclosure states drafting/checking assistance and author responsibility; there is no internal contradiction or mathematical reliance on that disclosure. Its completeness cannot be audited from the supplied materials.

30. **F30 (major) — Limitations and evidentiary status of the results.** The paper does not adequately distinguish exact analytic results, almost-sure limits, finite numerical checks and exploratory assertions. Lemma 1 and Theorem 2 concern asymptotic rates and per-box time; Proposition 3 uses finite inequalities to bound limiting rates; Proposition 4 and the convex-order comparisons are exact distributional facts; Theorem 5's fractions are analytically derivable; Theorem 8 is intended as an analytic theorem, not a simulation inference. Corollaries 6 and 9 concern the resulting limiting thresholds under additional handling assumptions. The supplied simulations corroborate only the Next-Fit side of the symmetric-class result for three laws, while the separate \(C/4\) simulation claim is unsupported. Revise the limitations and reproducibility paragraphs to make these distinctions explicit, supply the missing analytic arguments, and avoid implying that the numerical record establishes any unproved universal or asymptotic assertion.