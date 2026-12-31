**Verdict: minor revision** — I re-derived every numbered statement and every printed number and found no error in the main results, but several sentences claim more than is proved, the verification paragraph overstates what the script establishes, and a few proof steps and one remark need repair.

**F1 (minor) — (A)/(F) Abstract and Introduction: D\* claims stated without their hypotheses.**
- "a critical distance D\*(F), inversely proportional to the gap Δη(F)" is false as stated. By (2), D\* = (v/7200)(B/Δη − a_t); this is inversely proportional to Δη only if a_t = 0, and B itself depends on F through Δh and η_s.
- "so D\* does not depend on the distribution at all within this class" needs the hypothesis of Corollary 9 (handling volume-independent or affine). Theorem 8 only makes Δη and η_s constant; with strictly convex h_s − h_t, Δh and hence D\* vary within S_C by Proposition 4.
- "this conjecture is false in both directions (Theorem 5)": Theorem 5 is about Δη. The D\* statement is Corollary 6, under affine handling and B > 0.
- Fix: write "D\* is affine in 1/Δη for fixed B, a_t", add "for volume-independent or affine handling times" to (iii), and cite Corollary 6 for the D\* claim.

**F2 (major) — (A)/(E) Introduction, "In contrast, the handling side of the trade-off is ordered by the convex order (Proposition 4)".**
- Section 2 defines the handling side as B = Δh + η_s(a_s − a_t). Proposition 4 orders only Δh, and only when h_s − h_t is convex or concave.
- η_s is not monotone in the convex order. My own example (C = 1): δ_{1/3} has η_s = 1/3, while its spread ½δ_{1/3−ε} + ½δ_{1/3+ε} has η_s = 3/8. Conversely δ_{0.6} has η_s = 1, and ½δ_{0.4} + ½δ_{0.8} has η_s = 3/4.
- So with a_s ≠ a_t the handling side B is not ordered, and the positioning sentence is unsupported.
- Fix: restrict the sentence to "the mean handling difference Δh, when h_s − h_t is convex or concave", and say explicitly that B inherits a packing term whenever a_s ≠ a_t.

**F3 (minor) — (A) Remark 10, "so Δη = 0 and tossing is better at every distance".**
- By Theorem 2, when Δη = 0 the sign of φ is the sign of B. Tossing wins only if B > 0; if B < 0 stacking wins at every distance.
- "no smooth measure of variability can govern it" is not proved. What is shown is that Δη is discontinuous at δ_{C/2} in the weak topology.
- Fix: add "if B > 0" and soften the last clause to what is shown.

**F4 (minor) — (A) Proof of Theorem 8, optimal packing: DKW step.**
- "The A_i and the B_j are independent samples from the same uniform distribution" holds only conditionally on the random numbers of large and small boxes, which are Bin(X, ½) and complementary. This is not stated.
- The constant in m_X = ⌈2√(X log X)⌉ does not follow from the argument given. Applying DKW to the empirical distribution of the U_i with ε = c√(log X / X) needs 2c² > 1 for Borel–Cantelli. The two counts are each within 2Xε of Xt, so they differ by up to 4c√(X log X) > 2.8√(X log X).
- The feasibility of pairing A_(k) with B_(k+m_X) needs the count inequality at t ↑ A_(k) (strict version); this is omitted.
- The conclusion η_s = ½ is unaffected, since any m_X = o(X) suffices.
- Fix: apply DKW to the U_i directly, take m_X = ⌈4√(X log X)⌉ or simply "some m_X = o(X)", and write out the feasibility line.

**F5 (minor) — (A) Proof of Theorem 8, Markov-chain steps.**
- "Differentiating (3)" assumes g is differentiable. It is: (3) makes g absolutely continuous, hence C¹. Say so.
- "The mean number of boxes per truck is therefore 1 + q, and η_t = 1/(1+q)" applies the law of large numbers to the box count of truck k, which is a function of (W_k, next box) and not of W_k alone. It also needs the inversion from boxes-per-truck to trucks-per-box, and the chain starts at W_1 uniform, not stationary.
- All of this is routine (Doeblin gives the LLN from any start; Lemma 1 gives existence of the limit), but each needs one sentence.
- "cot ½" is in radians; state it.
- Checked and correct: the kernel k(w,y) and its normalisation; Doeblin's bound k ≥ ½ on y ∈ (½,1); equation (3); g′(y) = g(1−y) and its solution set; the normalising constant 2 sin ½; q = g(0) = 0.41524; η_t = 0.70659; utilisation (1+cot ½)/4 = 0.70762; the rank reduction including distribution functions with flat stretches; three boxes fitting only at the null point C/3; the boundaries of S_C.

**F6 (minor) — (A) Proof of Theorem 5, optimal rates.**
- "fill every truck except O(√X) of them" is not an almost-sure statement. Almost surely the imbalance is O(√(X log log X)); o(X) by the strong law is all that is needed.
- "these are also lower bounds" is asserted without argument. For F_A: each ¾-box needs its own truck, and the halves need at least half their number of further trucks. For G_A: each ¾-box needs its own truck.
- The G_A upper bound uses that quarters (rate 1/8) are eventually fewer than ¾-boxes (rate 7/8). State these.
- Checked and correct: both convex-order constructions and means (11/16, 5/12); the stationary vectors for F_A, the general (a,b) chain and F_B; irreducibility of all four chains; η_s = 7/8, 7/8, 5/12, 5/12.

**F7 (informational) — (A) Lemma 1, Theorem 2, Proposition 3, Proposition 4, Remark 7.** Checked: the Next-Fit concatenation bound (1) via monotone g, the Kingman application, the threshold algebra and units, both universal bounds, the convex-order proposition, and the three waste values 0.2, 0.7, 0.95; no error. Two small points:
- The lower bound in (1) is never used.
- The D\* bound in Proposition 3 implicitly needs Δη > 0 for D\* to be defined.

**F8 (major) — (B)/(C) Reproducibility: "The exact values in Table 1, and the constant of Theorem 8, are checked".** The script establishes less than this sentence says.
- **Next-Fit column.** Confirmed exactly in rational arithmetic; the four printed values match the output. The closed form in (a,b) and the printed stationary vectors are not checked, only the final rates.
- **η_s column.** Not checked exactly. The script compares a floating-point LP value with the claimed fraction to 1e-9. That the configuration-LP value equals the almost-sure limit of OPT/X is a theorem neither stated nor cited in the paper. So the optimal-rate side rests on the prose proof alone.
- **Δη column.** `assert nf - op == gap` uses the claimed η_s, not a computed one. It is an arithmetic identity on the paper's own numbers.
- **Mean and decimal columns.** The script checks only that the means agree within each pair, not the values 11/16 and 5/12. The decimal column is not checked. I recomputed both by hand; they are correct.
- **Convex order.** Not checked; equal means are necessary, not sufficient.
- **Theorem 8 constant.** Not "checked": it is compared with one seeded simulation (n = 2·10⁶, three laws) at tolerance 2·10⁻³. That tolerance cannot separate 0.70659 from, for example, 1/√2 = 0.70711. The observed deviations (1.1·10⁻⁴, 2.7·10⁻⁴, 0.8·10⁻⁴, all positive) are much smaller than the tolerance, but no standard error is reported.
- **Not touched at all.** η_s = ½ for S_C, q, the utilisation 0.7076, Lemma 1, Theorem 2, Proposition 3.
- **Wording.** "the rank-based rate by simulation" is inaccurate: the script runs Next-Fit on raw volumes, not on ranks.
- **Fix.** Reword to "Next-Fit rates verified exactly; optimal rates corroborated numerically by the configuration LP (with a citation for LP = limit); the Theorem 8 constant corroborated by simulation to about 3·10⁻⁴". Also tighten the tolerance, report a standard error, solve the LP exactly (it is tiny), and assert the means, the ratios and the stationary vectors.

**F9 (minor) — (B)/(D) Script comment "# Theorem 5: the same Next-Fit rate for every continuous symmetric law on [1/3, 2/3]".** That statement is Theorem 8 in this revision; Theorem 5 is the convex-order theorem. This is a number surviving from an earlier layout. The docstring also still says "draft". Fix the comment.

**F10 (informational) — (D) Statement and reference inventories.**
- **Printed statements (shared counter).** Lemma 1 (trip rates), Theorem 2 (threshold), Proposition 3, Proposition 4, Theorem 5, Corollary 6, Remark 7, Theorem 8, Corollary 9, Remark 10; Table 1; equations (1), (2), (3). No duplicated number.
- **Cross-references.** Theorem 5 (intro, Table 1 caption, proof heading, limitations); Proposition 4 and Proposition 3 (intro); Theorem 8 (intro, related work, proof heading, Remark 10, limitations, reproducibility); Lemma 1 (proof of Theorem 2, proof of Theorem 5); Table 1 (Theorem 5, reproducibility); (1) in Lemma 1; (2) in Section 2, Proposition 3 and Corollary 6; (3) in the proof of Theorem 8. All resolve to a statement of the right number and kind.
- **Never referenced.** Corollaries 6 and 9 and Remarks 7 and 10.
- **Stale number.** Only the script comment in F9.
- **Kind of statement.** The paper nowhere says in one place which statements are proved and which are numerically corroborated; see F15.

**F11 (informational) — (D) Numbers.** All recomputed and consistent across abstract, table, corollary and script output:
- η_t = 19/20, 3711/4232, 89/198, 83/177.
- Gaps 3/40, 1/529, 13/396, 37/708, and decimals 0.0750, 0.0019, 0.0328, 0.0523.
- π(1) = 64/529 and 18/59; bracket factors 3711/512 and 83/54.
- Ratios 1587/40 ≈ 39.7 and 767/1221 ≈ 0.63.
- 0.70659 (abstract 0.7066), 0.20659 (Remark 10 0.2066), 0.41524, 0.7076.
- One wording slip: the abstract's "all four trip rates computed exactly" should be "all eight" (four Next-Fit, four optimal) or "the four Next-Fit rates".

**F12 (minor) — (E)/(G) Scope of the counterexamples.**
- All four distributions in Theorem 5 are atomic on the lattice {¼, ½, ¾}. The effect is driven by exact fits, as the Introduction itself says.
- The only continuous result in the paper (Theorem 8) gives a constant Δη. So non-monotonicity for continuous or non-lattice distributions is not established.
- The title and the sentence "no statement of the form 'F ≤cx G implies D\*(F) ≤ D\*(G)' … can hold in general" are correct as stated, but the limitations section should say that the examples depend on atoms, and that persistence under continuous perturbation is open (or prove it).

**F13 (minor) — (E) Prior art and citations.**
- Proposition 3 is presented as result (i), but η_t ≤ 2μ/C and η_t ≤ μ/(C−w) are the classical Next-Fit bounds. Attribute them.
- η_s = ½ for symmetric laws (Theorem 8) and η_s = μ/C for the B-pair are instances of the known theory of perfectly packable and symmetric distributions (matching arguments; the Coffman–Lueker monograph; Courcoubetis–Weber; Rhee–Talagrand). None is cited.
- Erratic, non-monotone behaviour of waste for discrete distributions is likewise documented in that literature.
- The paper does not say whether the constant 2/(1+cot ½) is new. State the novelty claim explicitly after a literature check; Karmarkar and Hofri treat related Next-Fit laws.
- [1] is primarily a worst-case approximation survey. Check that it supports "the probabilistic analysis of Next-Fit", or cite a probabilistic-analysis source.
- Bibliographic data for [1]–[10] (journals, volumes, pages, years) match the works as I know them; I could not check them against the originals here. All ten are cited in the text and no citation is missing an entry. `thebibliography{9}` should be `{10}`.

**F14 (minor) — (G) Limitations section: assertions without support.**
- "Fluctuations of N_m(X)/X about η_m are of order X^{-1/2}" is stated as fact with no proof or citation. It is plausible for Next-Fit via a Markov-chain central limit theorem, but it is not shown for OPT in general. Delete it, cite a source, or mark it as heuristic.
- "simulation suggests that Δη increases with spread" (uniform about C/4): no such simulation is in the script or log, so the claim is not reproducible from the record. Add the experiment or remove the sentence.
- The section omits two real limits: the affine-handling hypothesis behind every D\* conclusion (F1), and the atomic nature of the counterexamples (F12).

**F15 (minor) — (G) Proved versus computed.**
- The paper never states the status of its claims in one place. On my reading, Lemma 1 through Corollary 9 are proved in prose, subject to F4–F6; all are asymptotic and almost sure; the script is corroboration only.
- No simulation is used as evidence for a stated theorem. The only simulation-based claim is the labelled conjecture in the limitations (F14).
- Add a short status paragraph and replace "checked" as in F8.

**F16 (informational) — (F) Presentation.**
- **Notation collisions.** B (constant) and B_j; pair label A and A_i; a (probability in the G-chain), a (half-width of the uniform family) and a_m (overhead); w (size bound in Proposition 3) and w (chain state); g (Lemma 1) and g (density); k (index) and k(w,y) (kernel); m (policy) and m_X.
- **"continuous distribution".** Say "atomless (continuous distribution function)", which is what the proof uses.
- **Document status.** "Draft, December 2026" and "this note" sit oddly with a submitted paper.
- **AI-use statement.** It does not say which parts (proofs, script, checking) were assisted. Consider specifying.
- **Parenthetical after the formula for q.** It is a valid consistency check: it shows the ODE solution satisfies (3) with the correct constant. It should be phrased as that step of the proof, not as a "confirmation".

**F17 (informational) — (H) Other.** Checked: Corollary 6's "same B in each pair" (η_s and the mean agree within each pair, so B agrees under affine handling); Corollary 9 (mean C/2 and η_s = ½ throughout S_C); the uniform family's convex ordering; the degenerate endpoint's Δη = 0. No further defect beyond F1–F6.