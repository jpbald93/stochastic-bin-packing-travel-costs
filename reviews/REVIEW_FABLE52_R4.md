**Verdict: minor revision** — I re-derived every numbered statement, every entry of Table 1, both threshold ratios and the Theorem 8 constants and found no mathematical error; the defects are in wording, hypothesis consistency, positioning against prior art, and a few points of the verification record.

**(A) Mathematics**

**F1 (informational) — Lemma 1.** Checked: the concatenation bound (1) (with b_k ≤ c_k ≤ b_{k+1} giving K′ ∈ {K−1, K}), subadditivity of OPT, Kingman's hypotheses, constancy of the limit, and η_s ≥ μ/C; no issue. Cite the specific theorem of [Kin] used.

**F2 (informational) — Theorem 2.** Checked: the limit 7200 η_m D/v + h̄_m + a_m η_m, the identity η_s a_s − η_t a_t = η_s(a_s − a_t) − a_t Δη, formula (2), all sign cases, and the equivalence B > a_t Δη ⇔ Δh > a_t η_t − a_s η_s; no issue.

**F3 (minor) — Proposition 3.** Checked: η_t ≤ 2μ/C, η_t ≤ μ/(C−w), Δη ≤ (μ/C)·w/(C−w), and the D* bound; correct. Two presentational points: the two cases ("some w" / "no such w exists") collapse to one if w is taken as the essential supremum of V_1 with the convention max{1,(C−w)/w} = 1 at w = C. Also say that the lower bound can be negative, hence vacuous, when a_t is large.

**F4 (informational) — Proposition 4 and the two η_s examples after it.** Checked: the convex/concave/affine cases follow from the definition, and the examples (1 → 3/4 and 1/2 → 5/8, means 3/5 and 1/2) are correct. The proof should say that h_s − h_t is convex on an interval containing both supports and that integrability under F follows from that under G.

**F5 (minor) — Theorem 5, Next-Fit rates.** Checked all four chains by hand: balance equations, π(1) = 1/((1+a)² + b/a), the η_t formula, and the values 19/20, 3711/4232, 89/198, 83/177; all correct. Three small gaps:
- "so η_t is the stationary probability of that event" uses the ergodic theorem for finite irreducible chains without saying so.
- The start state (empty truck, load 0) lies outside the listed state spaces and is transient; say so.
- "All four chains below are irreducible" is asserted, not shown; one line per chain suffices.

**F6 (informational) — Theorem 5, convex order and optimal rates.** Checked: both spreads are the stated half → (quarter, three-quarter) splits; the lower bounds (L + ⌈H/2⌉, L, and the volume bound) and the constructions (Q ≤ L, H ≥ ⌈Q/2⌉, Q ≥ L eventually) give 7/8, 7/8, 5/12, 5/12; no issue.

**F7 (minor) — Corollary 6.** The argument is embedded in the statement ("therefore… so by (2)… Hence") and there is no proof block, although the reproducibility paragraph says "All numbered results are proved in the text". Separate statement from proof. Ratios checked: (3/40)/(1/529) = 1587/40 ≈ 39.7 and (13/396)/(37/708) = 767/1221 ≈ 0.63.

**F8 (minor) — Remark 7.** Waste values 0.2, 0.7, 0.95 are correct, and 0.95 > 0.45 does violate midpoint convexity. But "it replaces each half by a quarter and a large box" misdescribes the spread: each half becomes a quarter *or* a three-quarter box with probability ½ each. Reword.

**F9 (minor) — Atomless examples (Section 4).** Checked: feasibility is preserved (sums are multiples of ¼, 0.9·5/4 > 1), the scaled laws are atomless, and convex order and equal means persist. Gap: "when h_s − h_t is a positive constant the scaled laws have the same B>0" does not follow if a_s < a_t, since B = Δh + η_s(a_s − a_t). Add "and a_s ≥ a_t", or restrict to a_s = a_t = 0 and define "zero-overhead" explicitly (the text elsewhere uses only a_t = 0).

**F10 (minor) — Theorem 8, rank reduction and chain.** Checked: Φ(C−x) = 1−Φ(x), the a.s. equivalence V_i+V_j ≤ C ⇔ U_i+U_j ≤ 1, the three-box exclusion, the kernel k(w,y) = (1−w) + 1{y>1−w}, the Doeblin bound k ≥ ½ on y ∈ (½,1), equation (3), g′(y) = g(1−y), g″ = −g, α = β, normalisation 2α sin½ = 1, positivity, q = g(0) = g(1) − 1 = (cot½ − 1)/2, and η_t = 1/(1+q); all correct. Three small points:
- The a.s. equivalence is needed for all pairs simultaneously; add "by countable union".
- "[MT]" should cite the specific theorems for uniqueness and the law of large numbers under Doeblin's condition.
- State that g denotes the continuous version of the density.

**F11 (informational) — Theorem 8, optimal packing.** Checked: the DKW step with ε_X = √(log X/X), the count bound 4Xε_X + 1 ≤ m_X, feasibility of pairing A_(k) with B_(k+m_X), and "at most 3m_X boxes remain unpaired" (the unpaired count is N_L + N_S − 2 min(N_L, N_S − m_X) ≤ 3m_X); no issue.

**F12 (informational) — Corollary 9, Remark 10, endpoints.** Checked: μ = C/2 and B = Δh + ½(a_s − a_t) are constant on S_C; δ_{C/2} gives ⌈X/2⌉ trucks for both policies; the boundary points C/3 and 2C/3 carry no mass; no issue.

**(B) Prose versus code**

**F13 (minor) — Script versus proof of Theorem 5.** The script asserts full stationary vectors for G_A, (8, 1, 456, 64)/529, and G_B, (12, 8, 21, 18)/59. The paper prints only π(1) and the general-a formulas for these two. The reproducibility paragraph's "checks… the stationary vectors of the four load chains in the proof" therefore refers to vectors not all printed. They agree with the formulas (I checked). Print them or reword.

**F14 (minor) — Threshold ratios.** The script asserts gap quotients and prints them as "threshold ratios". The paper's wording (quotients "equal the threshold ratios… when a_t=0 and B is equal within a pair") is accurate; the script label is not. The rounded values 39.7 and 0.63, and the abstract's 0.7066 and Remark 10's 0.2066, are not asserted by the script (they are correct).

**F15 (informational) — What the script does and does not establish.** Table 1 is fully reproduced: exact Next-Fit rates, exact two-size LP values, means, gaps and 4-decimal gaps. The Theorem 8 decimals check out (q = 0.41524, η_t = 0.70659, Δη = 0.20659, utilisation 0.70762). The script does not check:
- that the LP value equals η_s (the paper correctly says the proof supplies this; I confirmed the four dual weight vectors are feasible and give 7/8, 7/8, 5/12, 5/12);
- the optimal rate ½ of Theorem 8 (never computed or simulated);
- convex order for the scaled atomless laws (the put-function test, valid for finite laws, is run on the atomic ones only);
- the general-a algebra, irreducibility, or the continuous chain.

The paper's own list of unchecked items is accurate and nearly complete; add the η_s = ½ simulation gap in so many words.

**(C) Verification record**

**F16 (minor) — Reproducibility paragraph.** Every stated figure matches the script and log: 2·10⁶ boxes, seed 3, tolerances 2·10⁻³, 5·10⁻⁶, 5·10⁻⁵, LP agreement 10⁻⁹, deviations below 2.8·10⁻⁴ (observed 1.1e-4, 2.7e-4, 7.3e-5). Remaining weaknesses:
- The 2·10⁻³ tolerance would pass any constant in roughly [0.7046, 0.7086]. The paper concedes this; report a standard error or a multi-seed spread rather than one seed.
- No library versions are given.
- All checks are `assert` statements and disappear under `-O`; this is noted only in the script docstring.

The simulation is presented as corroboration, not proof; that is appropriate.

**(D) Numbers and statement apparatus**

**F17 (informational) — Inventory (i).** Lemma 1, Theorem 2, Proposition 3, Proposition 4, Theorem 5, Corollary 6, Remark 7, Theorem 8, Corollary 9, Remark 10; Table 1; equations (1)–(3); Sections 1–6. No duplicate numbers and no stale numbering.

**F18 (minor) — Inventory (ii).** All \ref targets resolve to the right number and kind. Hard-coded references are currently correct but fragile: "Remark 7" (the remark has no label), "Section 2" (abstract, introduction), "Section 4" (Limitations), and the script's "Theorem 8" and "Table 1". Label Remark 7 and use \ref. Remark 10 is never referenced. Theorems 5 and 8 lack titles, unlike Lemma 1 and Theorem 2.

**F19 (informational) — Numbers.** Checked: every entry of Table 1, the abstract's gaps (3/40 → 1/529, 13/396 → 37/708), 64/529·3711/512, 18/59·83/54, the F_B vector (7, 25, 13, 21)/66, 0.41524, 0.70659, 0.20659, 0.7076, 0.7066, 0.2066; no inconsistency anywhere.

**(E) Prior art, citations and scope**

**F20 (minor) — Positioning of η_s = ½.** That optimal packing of sizes symmetric about C/2 wastes o(n), by a matching argument, is classical in the average-case literature and, as far as I recall, with a sharper O(√n) expected rate. The paper cites [Lue] only for uniform (0,1) and presents η_s = ½ on S_C without attribution. Cite the symmetric-distribution matching results, and say whether the O(√(X log X)) a.s. bound is offered only for self-containedness. Likewise, η_s = μ/C for F_B and G_B is an instance of "perfect packing" for discrete distributions; a pointer to that literature is missing.

**F21 (minor) — Novelty of the Next-Fit constant.** The paper never says whether 2/(1+cot½) or the rank-invariance on S_C is believed new. "The proof… follows the Markov-chain method of [CSHY]" is a fair attribution of method, but a clear novelty statement, hedged if necessary, is needed. "A natural conjecture" is unattributed; say it is the author's framing.

**F22 (informational) — Citations [1]–[10].** Bibliographic data look correct from memory for all ten; all are cited and no citation is missing from the list. Two caveats:
- [Cof13] is cited as "the survey" for the probabilistic analysis of Next-Fit, but it is primarily a survey and classification of approximation algorithms; confirm it covers this or cite a dedicated average-case reference.
- [Lue] gives Θ(√n); "O(√n)" is correct but weaker than the source.

**F23 (informational) — "In contrast" and "does not determine".** Both are supported: Proposition 4 orders Δh only, the examples after it show B is not ordered when a_s ≠ a_t, and Corollary 6 gives both directions under its hypotheses. The class result is correctly scoped to affine handling.

**(F) Consistency and presentation**

**F24 (minor) — Regime wording in abstract and introduction.** "in the regime we study, takes longer per box" and "In the regime B>a_tΔη… stacking saves trips and tossing saves handling time" assert more than the regime gives. B > a_t Δη does not imply Δh > 0 (it can hold with Δh < 0 and a_s − a_t large), and "saves trips" needs Δη > 0, which the introduction omits. Reword to "Δη > 0 and B > a_t Δη, i.e. tossing has the smaller per-box handling-plus-overhead cost".

**F25 (minor) — Affine hypothesis stated inconsistently.** Corollaries 6 and 9 and the abstract say "handling times independent of volume or affine in it". Proposition 4 and the proof of Corollary 9 need only h_s − h_t affine. Limitations says "affine-handling hypothesis". Use one formulation throughout, preferably "h_s − h_t affine".

**F26 (minor) — Notation collisions.**
- B is both the handling constant and B_j = ½ − U_j in the proof of Theorem 8, and also a pair label.
- A is a pair label, A_i, and the LP matrix.
- a is the overhead a_m, the probability in the G-chains, and the half-width of the uniform family.
- k is both the truck index and the kernel k(w,y).
- w is the size bound in Proposition 3 and the chain state in Theorem 8.
- W is both the waste W(σ) and the chain W_k.
- L is both the count of ¾-boxes and the load L_n.
- F̂_X is the empirical distribution function of the U's, not of F.
- φ is both the convex test function and φ(D).

Rename at least B_j, F̂_X and the kernel.

**F27 (informational) — Layout and heuristics.** Corollary 6 and Table 1 precede the proof of Theorem 5. The introduction's explanation ("the reason is… which combinations of sizes fill a truck exactly") is heuristic and should be marked as such. It also sits awkwardly with the atomless examples, where no exact fits remain but the rates are unchanged; Limitations repeats "rely on exact fits". Rephrase as "rely on a lattice feasibility structure".

**(G) Limits and interpretation gap**

**F28 (minor) — Proved versus computed.** The paper is clear that Lemma 1 through Corollary 9 are proved in the text, that all policy comparisons are asymptotic (a.s. limits per box), and that the script and simulation only corroborate; no simulation is used as evidence for a theorem. Limitations does not mention:
- the i.i.d. assumption;
- that "stacking" is offline optimal packing with full knowledge of all X boxes, an NP-hard problem, so η_s is an idealised lower envelope;
- that h_s does not depend on the packing chosen;
- that the Proposition 3 bounds are one-sided and need B > 0 (said in Section 3, not in Limitations).

Add these.

**F29 (informational) — AI-use statement.** "used in drafting and checking" does not say whether proofs or the script were machine-generated or how they were independently verified; a sentence of specifics would help. The front matter says "Draft"; the AI statement says "this note".

**(H) Other**

**F30 (informational).** No further mathematical, logical or referencing defect found. In particular the Remark 10 discontinuity claim (weak limit of uniforms on (C/2−a, C/2+a), Δη fixed at ≈0.2066 against 0 at δ_{C/2}) is correct, and "D* is undefined when Δη=0" is consistent with Theorem 2.