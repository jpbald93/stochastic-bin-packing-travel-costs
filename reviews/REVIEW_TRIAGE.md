# REVIEW_TRIAGE.md — PaperBinPacking (task #65, no Lean review)

Reviewers: the four AFM review families — Astra (`gpt-6.3-astra`, effort high), Opus (`claude-opus-5-5`),
Fable (`claude-fable-5-2`), Argon (`gemini-4-argon` via the gemini proxy) — each with the same whole-paper
remit prompt (internal statement apparatus and its two inventories; statements against the evidence
including the verify script and its numbers; mathematics; numbers; claims, scope and prior art; proved
vs claimed; consistency and limits). No Lean work, no Lean file, no battery.

## Round 1 — frozen revision r1

Frozen inputs (records/frozen_revision_r1.md, records/r1/SHA256SUMS):
`stochastic_bin_packing_draft.tex` sha256 `e738b596371f4a019d1461cb69947d6136f156943d0c5cf09edd7111fef74870`,
`verify_bin_packing.py` sha256 `cdbbb77da49c98901b5fc84bfa0ec5da0817c5359dfcc2e2b139830678abccf5`,
PDF sha256 `3731bd8fda765a2cdf2e453eb9eace810e839823b8034cda6f59deb30a87a2b6` (6 pp).

Prompt: `reviews/prompt_full_r1.txt` (text + verify script + the paper's verification claim + verify log).
Four reports, all returned (dispatched concurrently 2026-12-31T14:31:26Z, last back 14:35:12Z):

| Family | Report | Chars | Verdict | Raw findings |
|---|---|---|---|---|
| Astra gpt-6.3-astra | `reviews/REVIEW_ASTRA63_R1.md` | 27087 | major revision | 30 (F1–F30) |
| Opus claude-opus-5-5 | `reviews/REVIEW_OPUS55_R1.md` | 8871 | minor revision | 15 (F1–F15) |
| Fable claude-fable-5-2 | `reviews/REVIEW_FABLE52_R1.md` | 13689 | minor revision | 17 (F1–F17) |
| Argon gemini-4-argon | `reviews/REVIEW_FULL_R1_ARGON.md` | 17894 | minor revision | 8 (F1–F8) |

70 raw findings → 24 merged triage items (T1–T24). Nothing was accepted on a reviewer's word: each item
has its own check (re-run of the verify script, independent exact re-computation, or direct computation).

Independent checks run for the triage (beyond the paper's script):
- `work/indep_check.py` and the inline re-derivations: the four load chains solved from scratch in exact
  rational arithmetic (stationary vectors F_A (1/5, 3/4, 1/20), G_A (8/529, 1/529, 456/529, 64/529),
  F_B (7/66, 25/66, 13/66, 21/66), G_B (12/59, 8/59, 21/59, 18/59)); the four configuration-LP optima
  re-solved exactly (7/8, 7/8, 5/12, 5/12); ratios 1587/40, 767/1221; Theorem 8 constants; the
  stationarity integral equation and g′ = g(1−·) checked numerically (residual ≤ 5.2e-9); the trig
  identities and q = ∫(1−w)g(w)dw (2.5e-12, numeric integral of the closed form).
- Waste example for Remark 7 re-run by a direct Next-Fit count: (0.4,0.4)→0.2, (0.9,0.4)→0.7,
  (0.65,0.4)→0.95; the reviewers' counterexample (0.59,0.4,0.4) and (0.61,0.4,0.4) both use 2 trucks.
- Convex-order non-monotonicity of η_s (Fable F2) re-derived with the exact LP: δ_{1/3} has η_s = 1/3,
  its equal split at 1/3 ± 1/100 has η_s = 3/8; δ_{0.6} has η_s = 0.6, its split ½δ_{0.4}+½δ_{0.8} has η_s = 3/4.
- Statement/reference inventory confirmed independently by all four reviewers and by a grep of the built r1
  PDF: Lemma 1, Theorem 2, Proposition 3, Proposition 4, Theorem 5, Table 1, Corollary 6, Remark 7,
  Theorem 8, Corollary 9, Remark 10; equations (1)–(3); every \ref resolves to the right number and kind;
  no duplicate number. The only stale numbering is the script comment "Theorem 5" (see T8).

### Dispositions

T1. **Abstract / Introduction: hypotheses on the threshold claims** — Astra F1, F2, F29; Opus F1, F2;
Fable F1; Fable F11 (abstract wording); Argon F1 (part).
ACCEPT. Confirmed against (2): D* = (v/7200)(B/Δη − a_t) is affine in 1/Δη and proportional to it only
when a_t = 0; B depends on F through Δh and η_s; a positive switch needs Δη > 0 and B > a_t Δη; the
distribution-free D* statement needs Corollary 9's handling hypothesis; "all four trip rates" is
ambiguous (four distributions × two rates). r2: abstract rewritten (conditions named, "affine in
1/Δη(F) for fixed handling parameters", "under affine or volume-independent handling", "both trip rates
for each of four distributions"; (iii) adds η_s = ½ and the handling hypothesis); introduction rewritten
("neither direction holds"; threshold move cited to Corollary 6; class statement qualified).

T2. **"Handling side ordered by convex order" overclaim** — Astra F7; Fable F2; Opus F12 (part).
ACCEPT. Proposition 4 orders only Δh and only for convex/concave h_s − h_t; B also contains
η_s(a_s − a_t), and η_s is not monotone in the convex order (checked exactly: examples above). r2:
introduction and the paragraph after Proposition 4 now say this explicitly; "handling side" in the
definition of B is kept only as a label, and the Proposition 4 lead sentence says "mean handling
difference".

T3. **Proposition 3 hypotheses and consequence** — Astra F5; Opus F6; Fable F7 (second point).
ACCEPT. Confirmed: the D* consequence divides by Δη (needs Δη > 0) and uses w without keeping 0 < w < C.
r2: statement now says "0 < w < C"; consequence says "when Δη > 0 and B > 0"; proof ends "When Δη > 0".

T4. **Theorem 2 wording** — Astra F4.
ACCEPT (minor). r2: "Let v > 0 and D ≥ 0", "We say that stacking is asymptotically strictly faster when
φ(D) < 0", "At D = D* the limiting per-box difference is zero".

T5. **Interpretation of the bounds ("tossing remains better out to order C/w")** — Astra F6.
ACCEPT. The sentence claimed more than a one-sided lower bound with v, B, a_t, C/μ factors. r2: replaced
by the precise conditional one-sided reading.

T6. **Remark 10 (degenerate endpoint)** — Astra F18; Opus F1 (Remark 10); Fable F3; Argon F5.
ACCEPT. Confirmed by Theorem 2: with Δη = 0 the sign is the sign of B, so "tossing is better" needs B > 0;
and D* is undefined at Δη = 0, so "the threshold is discontinuous" must be phrased as Δη discontinuous
(weak topology) at δ_{C/2}, with the perturbation supported in [C/3, 2C/3]. r2: remark rewritten.

T7. **Reproducibility paragraph and script overclaim** — Astra F21, F22, F23; Opus F8; Fable F8; Argon F6.
ACCEPT. Confirmed by reading the r1 script: optimal rates were only floating-point LP (tolerance 1e-9,
solver status unchecked); the gap assertion used the claimed η_s; means were only compared within pairs;
decimals, ratios, convex order, stationary vectors were not checked; "rank-based rate" was wrong (raw
volumes); the Theorem 8 constant was only a 2e-6-box simulation at tolerance 2e-3 and did not check η_s = ½,
the utilisation or (3). r2: script rewritten —
- exact rational configuration-LP optimum by vertex enumeration of the dual, asserted equal to the
  four claimed fractions, with the floating LP kept as a cross-check (status checked, residual printed: 0,
  0, 5.6e-17, 5.6e-17);
- exact stationary vector asserted for all four chains;
- exact convex-order check by the stop-loss criterion; exact means; decimal gaps; ratio assertions;
- Theorem 8 constants (q, η_t, Δη, utilisation) asserted; simulation kept as a consistency check with
  deviations printed (1.1e-4, 2.7e-4, 7.3e-5), and the support in [1/3,2/3] asserted;
- docstring says assertions must stay enabled; output ends "ALL CHECKS PASSED".
r2 paragraph rewritten to say exactly what is exact, what is floating-point, what is simulation, and that
the optimal-rate side of Theorem 8, the utilisation and (3) are proved, not checked by the script.

T8. **Stale numbering in the script** — Astra F24; Opus F9; Fable F9; Argon F6.1.
ACCEPT. The comment said "# Theorem 5" for the Theorem 8 rate and the docstring said "draft". r2:
comment is "Theorem 8"; docstring names the paper without "draft".

T9. **Theorem 8, optimal-packing DKW step** — Astra F15, F16; Opus F4; Fable F4; Argon F4.
ACCEPT. Confirmed: the r1 sentence treated A_i and B_j as two independent samples, which is only
conditional on the random counts; the constant 2√(X log X) did not follow; "for every k" indexed past N_S.
r2: DKW applied to the single empirical CDF of U_1,...,U_X with ε_X = √(log X/X) (failure ≤ 2X^{-2},
summable), counts expressed as differences of F̂_X, m_X = ⌈4√(X log X)⌉, pairing restricted to
1 ≤ k ≤ N_L, k + m_X ≤ N_S, feasibility proved by contradiction, at most 2m_X unpaired.

T10. **Theorem 8, stationary density and the converse** — Astra F13; Opus F3; Fable F5; Argon F3.
ACCEPT. Confirmed: (3) itself makes g = q + ∫_{1-y}^1 g differentiable with g′ = g(1−·) (regularity
needed); integrating g′ = g(1−·) gives ∫_{1-y}^1 g = g(y) − g(0); the r1 parenthetical identity was
vacuous for the converse. r2: differentiability from (3) stated; α = β shown from g′ = g(1−·);
∫_0^1 g = 2α sin ½; converse (3) verified via ∫_{1-y}^1 g = g(y) − g(0) and g(0) = ∫(1−w)g = q
(checked numerically: 0.41524386086 both ways); "cot ½ in radians" in the statement.

T11. **Theorem 8, from stationarity to η_t = 1/(1+q)** — Astra F14; Fable F5.
ACCEPT. Confirmed: the two-box indicator is not a function of W_k alone and the inversion was skipped.
r2: martingale-difference argument added (E[I_k | F_k] = 1 − W_k, bounded differences average to 0,
chain LLN gives average of 1 − W_k → q, invert, one terminal partial truck; LLN from any starting law).

T12. **Rank reduction with flat CDF stretches; "continuous"; Doeblin/stopping-time wording** —
Astra F12 (no issue); Argon F7; Fable F5 (part), F16 (part).
ACCEPT (precision). r2: "continuous (that is, atomless)"; the Φ^{-1} a.e. equivalence (strictly increasing
on a full-measure set, Φ^{-1}(u) + Φ^{-1}(1−u) = C a.e.) stated; the first-box index is a stopping time.

T13. **Theorem 5 optimal rates: O(√X) claim and missing lower-bound arguments** — Astra F9; Opus F5;
Fable F6.
ACCEPT. Confirmed: "except O(√X)" was neither proved nor almost-sure (counts fluctuate like
√(X log log X)); the lower bounds need the structure of each law; G_A needs Q ≤ L eventually.
r2: optimal-rate paragraph rewritten with the elementary exact bounds (F_A: L + ⌈H/2⌉; G_A: L, Q ≤ L
a.s. eventually; F_B: volume bound H/2 + Q/4, using ⌈Q/2⌉ loads {½,¼,¼} then pairing halves; G_B:
L, pairs plus quarters by fours, (3L+Q)/4 + O(1)); `O(√X)` gone.

T14. **Limitations: unsupported X^{-1/2} fluctuation claim** — Astra F19; Opus F7 (part); Fable F14.
ACCEPT. Not proved anywhere and not correct without assumptions. r2: replaced by "the rate of
convergence of N_m(X)/X to η_m is not addressed here".

T15. **Limitations: unsupported C/4 simulation claim** — Astra F20; Opus F7 (part); Fable F14.
ACCEPT. No such simulation exists in the script or log (checked: only three laws centred at 1/2).
r2: replaced by "the behaviour of Δη is not settled here"; the plateau remark on C/4 is not asserted.

T16. **Remark 7 waste wording** — Astra F11.
ACCEPT. Confirmed: "jumps upward whenever a load crosses a truck boundary" is too strong — a boundary
change need not change the truck count ((0.59,0.4,0.4) and (0.61,0.4,0.4) both use 2 trucks); "unusable
halves" is wrong in F_A (halves pair with halves). r2: waste defined as C·NF − Σ x_i, "can jump when the
number of trucks changes", "halves, which cannot share a truck with a large box".

T17. **Lemma 1 index conventions** — Astra F3; Argon F2.
ACCEPT (precision). r2: g(n) = n fixed by the definition, sequences stopped at the first index reaching n,
empty-σ case noted, K′ ∈ {K−1, K} stated.

T18. **"false in both directions" wording** — Opus F12 (part).
ACCEPT. r2: "neither direction holds: a mean-preserving spread can decrease the gap (pair A …) and can
increase it (pair B) …".

T19. **Corollary 9 proof and the equal-B reasoning in Corollaries 6 and 9** — Argon F1; Opus F14;
Fable F17.
ACCEPT. Confirmed: B is equal in each pair because both η_s and the mean are equal (and for S_C because
μ = C/2 and η_s = ½); the paper left this implicit, and Corollary 9 had no proof. r2: Corollary 6 says
"same mean and the same η_s, hence the same Δh … and the same B; both gaps are nonzero"; Corollary 9 has
a short proof and a label (`cor:class`).

T20. **Counterexamples are atomic — scope limitation** — Fable F12.
ACCEPT. r2: new limitation bullet (atomic on {1/4,1/2,3/4}, exact fits; persistence for continuous laws open)
and a bullet naming the affine-handling hypothesis behind the D* corollaries.

T21. **Attribution of the classical Next-Fit bounds; survey citation** — Fable F13 (part); Astra F27 (part).
ACCEPT in part. r2: the adjacent-pair argument in Proposition 3 is attributed as classical
(Next-Fit 2-approximation, [Cof13]). The rest of the citation inventory was confirmed correct by all
four reviewers (10 entries, all cited, keys resolve). Pinpoint page references for [2],[6] and a
description of [3],[4] were NOT added: no source copy is available here and an invented pinpoint would
be worse than none — DECLINED with that reason.

T22. **Missing citations: configuration-LP asymptotic optimality; matching bounds** — Opus F13.
DECLINE. The paper proves every η_s analytically (Theorem 5 proof and Theorem 8), and the revised
reproducibility paragraph no longer presents the LP as establishing the asymptotic limit — it is only a
consistency check of the proved fractions (exact, plus float cross-check). Adding an unverified reference
for a theorem the paper does not use would dilute, not strengthen, the record.

T23. **Novelty statement for the constant 2/(1+cot ½)** — Fable F13 (part).
DECLINE (no change). The paper makes no priority claim for the constant and calls the derivation its
own; no novelty gate was requested for this no-Lean review. Recorded as an open suggestion for Josh.

T24. **Notation collisions across sections; document status; AI-use detail** — Fable F16; Argon F8;
Astra F29 (AI sentence).
DECLINE except one word. All listed collisions are local to different proofs (B vs B_j, A vs A_i, a vs
a_m, w vs w, g vs g, k vs k(w,y), m vs m_X) and do not create ambiguity within any statement or proof;
renaming would churn the text without a defect to fix. "Draft, December 2026" stays: the date is the
current month (31 December 2026), so Argon F8's "future date" is a misreading, and the draft status is
Josh's call. The AI-use sentence already says "drafting and checking" and author responsibility; no
change. One word changed: "this note" → "this paper" in the introduction (Fable F16).

Informational checks recorded, no change needed: Astra F3, F8, F10, F12, F17, F25, F26, F27 (citation
inventory), F28 (no priority claim made), F29 (AI statement); Opus F10, F11, F15; Fable F7, F10, F11,
F17; Argon summary. All confirm the numbers, the inventories, Lemma 1, Theorem 2, Propositions 3–4,
Theorem 5's chains, Remark 7's three waste values, Theorem 8's constants, and the citation mapping.
Fable F11's "all four trip rates" wording was accepted under T1.

### Edits applied (r1 → r2)

`records/r2/stochastic_bin_packing_draft.tex` (sha256 a8e9669c67b63fa5c23f14bf68f1be1a53af8cd521e22aa5097c576d3a94c0ed):
abstract, introduction, Theorem 2 + following paragraph, Proposition 3 + proof + interpretation,
Proposition 4 lead + paragraph after it, Corollary 6, Theorem 5 optimal-rate paragraph, Remark 7,
Section 5 class definition, Theorem 8 statement, Corollary 9 (label + proof), Theorem 8 proof (rank
reduction, chain, stationarity/ODE/converse, reward argument, DKW paragraph), Remark 10, Limitations,
Reproducibility, bibliography label width {10}.

`records/r2/verify_bin_packing.py` (sha256 ec1ad7ac24e7b8805674cda19c458f27a0900768b60e92beec93904338a84ecc):
rewritten as described in T7/T8.

Rebuild: `work/build_r2/` (pdflatex, 2 passes, no warnings, 7 pp) → `stochastic_bin_packing_draft_r2.pdf`
(sha256 887c2bf69c0508d3164742d374556253364c760b63acfe4d169d61834bc06e0d).
Verify script re-run on r2: `work/verify_r2.log` — ALL CHECKS PASSED (numbers unchanged).

No host or machine names appear in any report or message.

## Round 2 — frozen revision r2 (re-review of the revised text)
(recorded below once the r2 reports are triaged)

## Round 2 — frozen revision r2

Frozen inputs: `records/r2/stochastic_bin_packing_draft.tex` sha256 a8e9669c67b63fa5c23f14bf68f1be1a53af8cd521e22aa5097c576d3a94c0ed,
`records/r2/verify_bin_packing.py` sha256 ec1ad7ac24e7b8805674cda19c458f27a0900768b60e92beec93904338a84ecc,
PDF `stochastic_bin_packing_draft_r2.pdf` sha256 887c2bf69c0508d3164742d374556253364c760b63acfe4d169d61834bc06e0d (7 pp).
Prompt: `reviews/prompt_full_r2.txt` (text r2 + script r2 + r2 output log + the r1 wording of the verification
claim as a separate quote — see U13/note below).

Dispatched concurrently 2026-12-31T14:39:39Z, all four back by 14:43:37Z:

| Family | Report | Chars | Verdict | Raw findings |
|---|---|---|---|---|
| Astra gpt-6.3-astra | `reviews/REVIEW_ASTRA63_R2.md` | 25476 | major revision | 29 (F1–F29) |
| Opus claude-opus-5-5 | `reviews/REVIEW_OPUS55_R2.md` | 7994 | minor revision | 14 (F1–F14) |
| Fable claude-fable-5-2 | `reviews/REVIEW_FABLE52_R2.md` | 12935 | minor revision | 26 (F1–F26) |
| Argon gemini-4-argon | `reviews/REVIEW_FULL_R2_ARGON.md` | 17914 | minor revision | 3 (F1–F3) |

72 raw findings → merged into 24 items (U1–U24). Checks done for the triage: exact re-computation of the
two convex-order examples and of Astra's triple chain (put-dominance at the union of supports, exact LP):
δ_{0.6} ≤cx ½δ_{0.4}+½δ_{0.8} with η_s 1 → 3/4; δ_{0.5} ≤cx ¾δ_{0.4}+¼δ_{0.8} with η_s 1/2 → 5/8;
δ_{1/2} ≤cx ⅓δ_{3/10}+⅔δ_{3/5} ≤cx ½δ_{1/4}+½δ_{3/4} with η_s 1/2, 2/3, 1/2; the p-family
{1/2:(p), 3/4:(1−p)} has η_s = 1−p/2 and gap p(1−p)/(2(1+p)), so p=1/4 and p=3/5 give kernel 3/40 with
η_s = 7/8 and 7/10 (confirms that B is not fixed by "fixed handling parameters"). Unmatched-count
algebra re-done (pairs P = min(N_L, N_S − m_X); unpaired ≤ 3m_X). Left-limit count incidence re-checked.

### Dispositions (r2 → r3)

U1. **Abstract: "for fixed handling parameters is affine in 1/Δη" overstates** — Astra F1; Fable F18.
ACCEPT. B(F) = Δh(F) + η_s(F)(a_s − a_t) varies with F even when the handling functions and overheads are
fixed (checked on the p-family above: same gap 3/40, η_s 7/8 vs 7/10). r3: abstract says "affine in
1/Δη(F) for fixed B, a_t and v" (with B, a_t, v as in Section 2); the Section 2 paragraph already says
"for fixed B>0 and a_t".

U2. **Abstract (ii) omits B > 0** — Opus F10; Fable F19.
ACCEPT. With B = 0 the four roots coincide (D* = −v a_t/7200 does not move). r3: "Under affine or
volume-independent handling and B>0, ...".

U3. **Categorical model wording; "The packing side does not."; heuristic as explanation** — Astra F28;
Fable F23, F21.
ACCEPT in part. r3: abstract "uses no more truckloads but, in the regime we study, takes longer per box";
"The packing side does not." becomes "The gap Δη, however, is not monotone under the convex order.";
introduction reason sentence marked "In the atomic examples below, ...". The model interpretation
("truckloads", "sequential legs") is already in the definitions; no further change.

U4. **Theorem 2: D* ≤ 0 case and the "At D = D*" sentence** — Astra F3; Opus F7; Fable F8.
ACCEPT. r3: added "If $\Deta>0$ and $B\le a_{\mathrm t}\Deta$ then $D^{*}\le0$ and stacking is
asymptotically strictly faster at every $D\ge0$." before the D = D* sentence.

U5. **Lemma 1 endpoint and integrability polish; unused lower bound** — Astra F2; Argon F2; Fable F9.
ACCEPT (precision). r3: $\NF(\emptyset)=\OPT(\emptyset)=0$; $\sigma'\ne\emptyset$; $b_k$ continued at
$n$ after $K$; "$N_m\ge0$ gives Kingman's lower integrability condition"; (1) noted as stated for
completeness, only subadditivity used.

U6. **Proposition 3: case split for w; delete "fixes the order"** — Astra F4; Opus F8; Fable F7.
ACCEPT. r3: the consequence is given in two cases (with $V_1\le w<C$ a.s. using the maximum; without
such $w$ only the factor 1); the last sentence now says the bound is one-sided and "does not by itself
determine the order of the threshold"; "the bounds are not claimed to be attained".

U7. **"B is not ordered by convex order" needs an example** — Astra F5; Fable F6.
ACCEPT. r3: the paragraph after Proposition 4 now carries the two verified examples (η_s falls
1 → 3/4 and rises 1/2 → 5/8 under explicit convex-order pairs at C = 1).

U8. **Theorem 5 optimal rates: F_B identity and odd Q; G_B missing lower bound** — Astra F7, F8;
Fable F1, F2.
ACCEPT. The identity N_s ≥ μX = H/2 + Q/4 was false: H/2 + Q/4 is the realised total volume, not μX,
and ⌈Q/2⌉ loads need a quarter when Q is odd; for G_B the stated lower bound L only gives 1/3.
r3: F_B: volume bound N_s ≥ H/2 + Q/4 = μX + o(X), ⌊Q/2⌋ loads {1/2,1/4,1/4}, one extra load for the
odd quarter, then pair remaining halves (H/2 + Q/4 + O(1) trucks); G_B: volume bound of Lemma 1 gives
N_s ≥ Q/4 + 3L/4 (so η_s ≥ μ = 5/12) alongside the L-truck lower bound and the (3L+Q)/4 + O(1) packing.

U9. **Corollary 6: positive roots need B > a_t max{Δη(F), Δη(G)}** — Astra F9.
ACCEPT. r3: sentence added ("the formal roots are positive when $B>a_{\mathrm t}\max\{\Deta(F),\Deta(G)\}$").

U10. **DKW: left limit in the B-count; supremum only over u ∈ [0,1]** — Astra F14; Opus F5; Fable F4.
ACCEPT. r3: #{B_j≤t} = X(F̂_X(½) − F̂_X((½−t)^−)); the at-most-one atom difference is absorbed by
m_X := ⌈4√(X log X)⌉ + 1; sup_{u∈[0,1]}.

U11. **Unpaired boxes: 2m_X → 3m_X** — Astra F15; Opus F4; Fable F3.
ACCEPT (verified above: unpaired = N_L − N_S + 2m_X ≤ 3m_X). r3: 3m_X, unmatched packed singly.

U12. **Theorem 8 stationary density: positivity of g; derivation of g(0) = ∫(1−w)g = q** — Opus F6;
Fable F5.
ACCEPT. r3: g > 0 on [0,1] (√2 sin(y + π/4 − ½) > 0 there); g(0) = q shown by u = 1−w and integration
by parts: ∫_0^1 u g′(u)du = g(1) − 1 = (cot½ − 1)/2.

U13. **Reproducibility paragraph vs script (utilisation, LP identification, unchecked list, tolerance);
script cleanup** — Astra F20, F21, F22, F23; Opus F1, F2, F3, F13; Fable F10–F16.
ACCEPT. Verified the contradictions: the r2 script asserts the utilisation decimal while the r2 paragraph
said it does not check it; "optimal rates" from the LP is not the asymptotic theorem; `call` computes
E[(t−X)_+] (a put) not E[(X−t)_+]; the try/except is dead. r3 paragraph rewritten: the script evaluates
the closed-form decimals (q, η_t, Δη, utilisation) but does not independently establish the utilisation
identity, the stationary density, (3), the optimal rate ½, or the identification of the configuration-LP
value with η_s (supplied by the constructive proof of Theorem 5); it does not check Lemma 1,
Propositions 3–4, the Markov-chain algebra or the optimal-packing arguments; the simulation tolerates
absolute deviations below 2e-3 (about three significant digits of η_t). r3 script: `put` docstring fixed,
dead try/except removed, print label "objective difference", same assertions and output.
NOTE on the "separately supplied verification claim": the review packet quoted the r1 (requester's)
wording of the Reproducibility sentence, not the r2 LaTeX paragraph — Opus F1 and Fable F14 rightly
flag that mismatch. It is an artefact of the prompt, not of the paper; the r2 LaTeX paragraph is the
correct one and r3 keeps it (with the corrections above).

U14. **Corollary 9 proof: μ = C/2 from symmetry** — Opus F9; Fable F17.
ACCEPT. r3: "By symmetry $\mu=C/2$ throughout $\mathcal S_C$, and by Theorem~\ref{thm:class} $\etas=\half$."

U15. **Remark 10: delete the "no smooth measure" inference; odd final truck; asymptotic per-box** —
Astra F16; Opus F11; Fable F20.
ACCEPT. r3: "both policies use $\lceil X/2\rceil$ trucks"; the remark ends with the precise statement
that Δη is discontinuous at δ_{C/2} in the weak topology (D* undefined at Δη = 0); the unproved
inference is deleted.

U16. **Limitations: asymptotic scope wording** — Astra F18; Opus F12.
ACCEPT. r3: "The comparison of policies concerns limiting per-box times; no general finite-sample
accuracy guarantee or convergence-rate analysis is supplied here."

U17. **False "open" claim for continuous distributions; atomless examples exist** — Astra F17.
ACCEPT and strengthen. Checked: with C = 1 the least infeasible subset volume in all four laws is 5/4;
scaling each box independently by Z_i uniform on [0.9, 1] (same law for all four) keeps every feasible
subset feasible and every infeasible one > 1 (≥ 0.9·5/4 = 1.125); NF partitions and optimal packings
are unchanged; the scaled laws are atomless; x ↦ E φ(Zx) convex preserves convex order; means stay
equal within pairs. r3: new paragraph "Atomless examples" after Remark 7 (no new numbered environment,
numbering unchanged); the limitations bullet is rewritten to state that the atomic examples admit this
atomless scaling; the false "open" sentence is removed.

U18. **Introduction positioning (convex-order direction only; heuristic)** — Astra F27; Fable F21.
ACCEPT in part. r3: introduction now says the convex-order comparison does not determine the direction
of the gap (not an impossibility statement for all variability statistics) and marks the exact-fit
explanation as specific to the atomic examples.

U19. **Simulation tolerance/three significant digits** — Astra F23; Fable F15.
ACCEPT. Covered in the U13 paragraph ("about three significant digits of η_t", tolerance 2e-3).

U20. **Notation overloading; x_i undefined in Remark 7** — Fable F24.
ACCEPT only the x_i fix ("$\sigma=(x_1,\dots,x_n)$"); the listed overloading across different proofs is
left as is (no ambiguity within a statement or proof).

U21. **Prior-art additions (configuration-LP citation, symmetric perfect-packing literature, novelty
status of the constant)** — Astra F26; Opus F13; Fable F22.
DECLINE (reason as in T22/T23). The LP identification is now explicitly attributed to the paper's own
constructive proof; no unverified reference is added and no priority claim is made. Pinpoint historical
references are not available in this record.

U22. **Front matter date / AI-use detail** — Opus F14; Fable F25.
DECLINE. "Draft, December 2026" is the current month (31 December 2026); draft status is the author's.

U23. **Limitations: missing B > 0 / Proposition 3 not attained** — Fable F26.
ACCEPT. r3: limitation bullet mentions $B>0$ with the affine-handling hypothesis; Proposition 3 text
says the bounds are one-sided and not claimed attained.

U24. **Informational confirmations (no change)** — Astra F6, F10, F11, F12, F13, F16, F19, F24, F25, F29;
Opus F10–F12 checked part, F14; Fable F8, F9, F17 checked part, checked-list; Argon audit. All confirm
the rates, vectors, inventories (now 11 numbered results, 3 equations, Table 1; all cross-references
resolve) and numbers.

### Edits applied (r2 → r3)
`records/r3/stochastic_bin_packing_draft.tex` (sha256 0d542a2c3c52d023bd12eacb10c7c83d5c1a7d020343166b4363fc63684216b8):
abstract (no more truckloads; affine for fixed B, a_t, v; B>0 in (ii)); introduction (scope of the
direction claim; atomic-examples heuristic); Lemma 1 (empty-sequence convention, non-empty sigma',
b_k=n continuation, integrability sentence); Theorem 2 (D* <= 0 case); Proposition 3 (two-case
consequence, one-sided interpretation); paragraph after Proposition 4 (two verified convex-order examples
for eta_s); Corollary 6 (positive-root condition); Theorem 5 proof (F_B volume bound and odd-quarter
handling; G_B volume lower bound); new unnumbered paragraph "Atomless examples" after Remark 7;
Theorem 8 proof (quantile/flat-level sentence; left-limit count, m_X = ceil(4 sqrt(X log X)) + 1, 3m_X;
positivity of g and the one-line derivation of g(0) = q); Corollary 9 proof (mu = C/2 by symmetry);
Remark 10 (ceil(X/2) trucks; precise discontinuity statement); Limitations (asymptotic scope, atomless
scaling, B>0); Reproducibility paragraph (accurate scope). Numbering unchanged (Lemma 1 ... Remark 10).

`records/r3/verify_bin_packing.py` (sha256 6f0316a1f235b41224773a891b8d8386f1a4735244eddd5f5c61404cdc16a004):
`put` name/docstring fixed, dead try/except removed, "objective difference" label; same assertions, same
output (ALL CHECKS PASSED, work/verify_r3.log).

Rebuild: work/build_r3 (pdflatex x3, no warnings, 8 pp) -> stochastic_bin_packing_draft_r3.pdf (sha256
7b22e86ead3d41d9545ac27ee394a20f3b46151013e5ed4a2b2e0e7fc8e86e5b).

## Round 3 — frozen revision r3 (second re-review of the revised text)
(recorded below once the r3 reports are triaged)

## Round 3 — frozen revision r3 (second re-review of the revised text)

Frozen inputs: `records/r3/stochastic_bin_packing_draft.tex` sha256 0d542a2c3c52d023bd12eacb10c7c83d5c1a7d020343166b4363fc63684216b8,
`records/r3/verify_bin_packing.py` sha256 6f0316a1f235b41224773a891b8d8386f1a4735244eddd5f5c61404cdc16a004,
PDF `stochastic_bin_packing_draft_r3.pdf` sha256 7b22e86ead3d41d9545ac27ee394a20f3b46151013e5ed4a2b2e0e7fc8e86e5b (8 pp).
Prompt: `reviews/prompt_full_r3.txt` (text + script + output log + the r3 Reproducibility paragraph quoted from the source).

Dispatched concurrently 2026-12-31T14:46:5xZ (start `reviews/disp_start_r3_time.txt`), all four back 14:51:01Z:

| Family | Report | Chars | Verdict | Raw findings |
|---|---|---|---|---|
| Astra gpt-6.3-astra | `reviews/REVIEW_ASTRA63_R3.md` | 22078 | minor revision | 29 (F1–F29) |
| Opus claude-opus-5-5 | `reviews/REVIEW_OPUS55_R3.md` | 8120 | minor revision | 11 (F1–F11) |
| Fable claude-fable-5-2 | `reviews/REVIEW_FABLE52_R3.md` | 11659 | minor revision | 14 (F1–F14) |
| Argon gemini-4-argon | `reviews/REVIEW_FULL_R3_ARGON.md` | 17914 | accept | 1 informational (F1, date) |

55 raw findings → 14 merged items (V1–V14). The one real mathematical defect is the boundary case of the
sentence added in r3 (V1): at B = a_t Δη, D* = 0 and φ(0) = 0, so "strictly faster at every D ≥ 0" is
false at D = 0 (checked directly: with F_A, a_s = a_t = 1 and Δh = 3/40, B = a_t Δη, D* = 0, φ(0) = 0).

Dispositions:
V1 (Astra F1; Fable F1) ACCEPT. Theorem 2: "B < a_t Δη gives D* < 0 and strict superiority at every
D ≥ 0; B = a_t Δη gives D* = 0 and strict superiority exactly for D > 0; at D = D* the limiting
difference is zero."
V2 (Astra F2; Fable F11) ACCEPT. Abstract/introduction no longer say "the handling saving exceeds the
overhead": the abstract states the switch "asymptotically as the number of boxes grows" and names
B > a_t Δη (notation in Section 2); the introduction says "In the regime B > a_t Δη of Section 2"; the
Section 2 paragraph states the condition B > a_t Δη ⇔ Δh > a_t η_t − a_s η_s explicitly and calls B the
mean handling difference adjusted for unequal per-load overheads.
V3 (Astra F11) ACCEPT. Atomless paragraph: "both trip rates for all four laws"; the threshold-ratio
claim now requires a positive constant handling difference (scaling multiplies the mean by E Z = 19/20,
so affine handling can change or annihilate B); the limitations bullet is qualified the same way.
V4 (Astra F17; Fable F11) ACCEPT. Limitations: the almost-sure error is O(√(X log X)) for N_s(X), i.e.
O(√(log X / X)) for the rate N_s(X)/X.
V5 (Astra F18, F19, F22, F23; Opus F2, F3, F5; Fable F8, F9) ACCEPT. Reproducibility paragraph
rewritten: stationary vectors are those "of the four load chains in the proof of Theorem 5", not in
Table 1; the configuration LP is defined (min{1^T x : Ax ≥ p, x ≥ 0}; dual weights (1/2,1), (0,1),
(1/4,1/2), (1/4,3/4) give the four printed η_s); quotients are asserted as gap quotients (they equal
the threshold ratios only when a_t = 0 and B equal within a pair); tolerance wording says observed
deviations below 2.8e-4, the tolerance itself does not certify three digits; the unchecked-items list
is completed; Python 3/NumPy/SciPy, seed 3 recorded. Script docstring says "decimals of the closed
forms of Theorem 8".
V6 (Opus F1) ACCEPT. Corollary 6: "same mean, hence the same Δh (Proposition 4, affine case), and the
same η_s (Table 1); therefore the same B".
V7 (Opus F6) ACCEPT. Proposition 4 assumes E|h_s − h_t|(V_G) < ∞.
V8 (Opus F7; Fable F12) ACCEPT. Both F_B and G_B now cite the volume inequality C N_s(X) ≥ Σ V_i used in
the proof of Lemma 1.
V9 (Opus F8; Fable F6) ACCEPT. Remark 7: "the Next-Fit waste is not convex"; pair B replaces each half
by a quarter and a large box.
V10 (Fable F2) ACCEPT. Rank reduction replaced by the direct two-line argument (V_i+V_j ≤ C ⇒ U_j ≤ 1−U_i;
converse forces the null event U_i+U_j = 1).
V11 (Opus F11; Fable F11) ACCEPT. Abstract: "continuous (atomless)" and "asymptotically as the number
of boxes grows".
V12 (Fable F6 numbered proposition; Fable F10; Opus F10; Astra F27) DECLINE. The atomless scaling stays
an unnumbered paragraph (a new numbered environment would renumber Theorem 8 / Corollary 9 / Remark 10
and the script references for no mathematical gain). Prior-art additions (general Next-Fit literature,
perfect-packing literature, title change, novelty sentence) are not made: no unverified reference is
added and no priority claim is made; the review record is the place for them.
V13 (Fable F12 notation; undefined terms) DECLINE except what V5/V8 already fix (configuration LP is now
defined, volume sentence unified). Remaining collisions are across separate proofs and unambiguous.
V14 (Argon F1; Fable F13 date/AI) DECLINE: 31 December 2026 is the current month; the AI sentence is
the author's disclosure.
Informational confirmations: Astra F3–F10, F12–F16, F20, F21, F24–F26, F28, F29; Opus F9, F10; Fable
F3–F7, F14; Argon whole audit (verdict accept). All confirm the numbers, inventories, Lemma 1,
Theorem 2, Propositions 3–4, Theorem 5 chains and optimal rates, Theorem 8, Remark 10, and the script.

### Edits applied (r3 → r4)
`records/r4/stochastic_bin_packing_draft.tex` (sha256 d40cf7b8520e21ea2634825fbafa9a1ca1cdbd556c7d0378c20015b25a51f1c3),
`records/r4/verify_bin_packing.py` (sha256 f706f14aacb08980008efea76ffc7dcfc4b042afdc46c1e8eec96dfda5ef3a1a),
PDF `stochastic_bin_packing_draft_r4.pdf` (sha256 ab0fb01626c81ce6626d0d9478d2516396484301b8bb14689e0d0efb00750f3d,
8 pp, no LaTeX warnings), verify run `work/verify_r4.log` ALL CHECKS PASSED. Numbering unchanged
(Lemma 1 ... Remark 10).

## Round 4 — frozen revision r4 (final re-review)
(recorded below once the r4 reports are triaged)

Round 4 reports (on frozen r4, sha tex d40cf7b8…): Astra `REVIEW_ASTRA63_R4.md` 30 findings (verdict minor),
Opus `REVIEW_OPUS55_R4.md` 11 (minor), Fable `REVIEW_FABLE52_R4.md` 30 (minor), Argon
`REVIEW_FULL_R4_ARGON.md` 1 informational (verdict accept). Reports in `reviews/`. 72 raw → 19 merged
items (W1–W19); all mathematical checks agreed again (no numerical or proof error found; Argon accept).

Dispositions:
W1 (Astra F1, F2, F24) ACCEPT. Positive-switch statements now carry both Δη>0 and B>a_t Δη (abstract,
introduction, Section 2 incl. the "equivalently" clause); "takes longer per box"/"tossing saves handling
time" replaced by "higher non-travel cost per box (handling plus truckload overhead)" so Δh<0 with
overhead is covered.
W2 (Astra F3; Fable F9) ACCEPT. Atomless paragraph: constant handling difference plus a_s = a_t = 0 for
the B>0/threshold-ratio statement; "both trip rates for all four laws".
W3 (Astra F4) ACCEPT. Theorem 2: all root classifications put under Δη>0 (B<a_tΔη: D*<0; B=a_tΔη:
D*=0 strict for D>0; B>a_tΔη: D*>0 genuine switch, zero limiting difference at D=D*).
W4 (Astra F12; Fable F8; Opus F9) ACCEPT. Remark 7 wording ("the mass at 1/2 is split equally ... each
half becomes a quarter or a three-quarter box, equally likely"; "illustrates the failure of the
convexity argument; not an obstruction proof").
W5 (Opus F1; Astra F25; Fable F13, F14, F15, F16; Astra F22) ACCEPT. Dual weights now stated and proved
in the proof of Theorem 5 (feasible duals give lower bounds; constructions give upper bounds); G_A, G_B
stationary vectors printed in the proof; reproducibility paragraph: versions (Python 3.12, NumPy 2.4.3,
SciPy 1.17.1), "run without -O", "common B is positive", unchecked list completed (Remark 10, uniform
family convex ordering, decimals 39.7/0.63, no optimal-packing simulation), script print label
"gap quotients (threshold ratios when a_t=0 and B is positive)".
W6 (Opus F2; Fable F7) ACCEPT. Corollary 6 moved after the proof of Theorem 5, statement separated from
its proof environment; "formal threshold" wording.
W7 (Opus F3, F4; Fable F5) ACCEPT. Proof of Theorem 5: transient start state noted, ergodic theorem for
finite irreducible chains named, irreducibility sentence with the communicating argument, F_A
joining-frequency sentence.
W8 (Opus F5; Fable F4) ACCEPT. Proposition 4: integrability under both laws, convexity on an interval
containing both supports, concave case via −(h_s−h_t), affine case explicit; Section 4 convex-order
recall restricted to functions on an interval containing the supports.
W9 (Fable F10) ACCEPT. Rank reduction: countable union over pairs, distinct i,j; stationary density "g
denotes the continuous version ... since the right side of (3) is differentiable"; uniqueness under
Doeblin identifies g. Pinpoint [MT] chapter: DECLINED (no verified pinpoint).
W10 (Fable F3; Astra F1) ACCEPT. Section 3: negative lower bound is vacuous; abstract/intro regime fixed
in W1.
W11 (Fable F25) ACCEPT. Affine hypothesis unified as "$h_{\mathrm s}-h_{\mathrm t}$ affine" (abstract,
Corollaries 6 and 9, limitations), with the volume-independent/affine-in-volume case as an example.
W12 (Fable F27) ACCEPT. Limitations "rely on a lattice feasibility structure"; intro heuristic already
marked "In the atomic examples below".
W13 (Fable F28) ACCEPT. Limitations: i.i.d. volumes, offline optimal stacking (idealised lower
envelope), h_s independent of the packing chosen, Proposition 3 one-sided under Δη>0 and B>0.
W14 (Fable F20, F21; Astra F26) DECLINE new references/priority sentences: no unverified citation is
added; the paper makes no priority claim. (A sentence "presented here without a priority claim" was not
added either; the record notes this for Josh.)
W15 (Fable F26) ACCEPT in part. Renamed in Theorem 8 proof: B_j → β_j, A_i → α_i, F̂_X → Φ̂_X, kernel
k(w,y) → κ(w,y). Other cross-proof names left.
W16 (Fable F18) ACCEPT in part. Remark 7 label / \ref not added (owner's numbering; hard-coded Remark 7
still resolves); no title added to Theorems 5, 8.
W17 (Fable F29, F16; Opus F11) — "this note" → "this paper" in the AI paragraph; date/versions adopted
in W5; "Draft, December 2026" stands (current month; author's call).
W18 (Astra F25, Fable F16) ACCEPT as part of W5/W17.
W19 Informational confirmations: Astra F5–F11, F13–F23, F27–F30; Opus F6–F10; Fable F1, F2, F4–F6, F11,
F12, F17, F19, F22, F23, F30; Argon whole audit (accept). No change.

### Edits applied (r4 → r5)
`records/r5/stochastic_bin_packing_draft.tex` sha256 2d21e073719085046a15af64a29a837d5f9e5873705dfd04b68f834fd95a8feb,
`records/r5/verify_bin_packing.py` sha256 46e8f5d50fa72dacc2ac1e5400ee2b637249c9c9a87c61ad856f6b1a3053a9f7,
PDF `stochastic_bin_packing_draft_r5.pdf` sha256 eadbe4eccc691bcb1a8b9a0b5c5b94cf0c9d442e8390bbeccc12acded05d3145
(9 pp, no LaTeX warnings), verify `work/verify_r5.log` ALL CHECKS PASSED. Numbering unchanged
(Lemma 1 … Remark 10; Corollary 6 now after the proof of Theorem 5).

## Round 5 — frozen revision r5 (confirmation round on the final text)
(recorded below once the r5 reports are triaged)

Round 5 reports (on frozen r5, sha tex 2d21e073…): Astra `REVIEW_ASTRA63_R5.md` 34 findings (verdict minor),
Opus `REVIEW_OPUS55_R5.md` 12 (minor), Fable `REVIEW_FABLE52_R5.md` 24 (minor), Argon
`REVIEW_FULL_R5_ARGON.md` 1 informational (verdict accept). 71 raw → 11 merged items (X1–X11). No
mathematical error was found by any family (all numbers and proofs re-derived).

Dispositions:
X1 (Astra F1) ACCEPT. Abstract and introduction: "in the limiting per-box comparison" added to the
"fewer truckloads / higher non-travel cost" sentences.
X2 (Astra F2; Fable F3) ACCEPT. Proof of Theorem 5: ergodic theorem applied to the pair chain
$(L_n,V_{n+1})$; "every state is reachable from state 1 by adding boxes of the supported sizes" and
"reaches 1 with positive probability in at most two steps".
X3 (Astra F3; Opus F2; Fable F5) ACCEPT. Theorem 8 stationary density: bootstrap wording (right side of
(3) is continuous → any stationary density equals it a.e. → continuous version → right side C^1 →
g′(y)=g(1−y) everywhere).
X4 (Astra F4, F34; Opus F6; Fable F4) ACCEPT. "Formal threshold" defined in Theorem 2 as the algebraic
root when Δη>0, possibly nonpositive; Corollary 6 starts "Within each of the two pairs of Theorem 5 ...
B>0 for each pair"; "about the formal threshold" in the Hence sentence.
X5 (Astra F5; Opus F10; Fable F17) ACCEPT in part. Related work adds: no priority claim for the constant
or the rank reduction, no full comparison with [CSHY,Hof,Kar] attempted, η_s=1/2 for symmetric laws
standard (self-contained matching argument here).
X6 (Astra F6; Fable F16) ACCEPT. Limitations: only the Next-Fit half of Theorem 8 needs the middle
third; the matching argument for η_s=1/2 needs only symmetry and atomlessness.
X7 (Astra F7; Fable F8) ACCEPT. Remark 7 rewritten: both pairs split the mass at 1/2 equally; pair A
quarters fit beside large boxes, pair B large boxes sent off alone; "disproves convexity of the
finite-list waste function; does not by itself disprove monotonicity for limiting expected waste";
"is not available" instead of "cannot work". (Also Fable F22 "not an obstruction proof" item.)
X8 (Astra F8) ACCEPT. Section 3: a negative lower bound gives no positive guaranteed distance below
which tossing is preferable; proof ends "When Δη>0 and B>0 ... the inversion uses both hypotheses."
X9 (Fable F7) ACCEPT. Uniform family: "(dilations about the common mean; see [MS,SS])".
X10 (Fable F10, F11, F12; Opus F8) ACCEPT. Script: prints interpreter/library versions and __debug__;
batch-means standard error (20 batches) reported; tolerance tightened to 1e-3 and 5×SE (observed
deviations 1.1e-4, 2.7e-4, 7.3e-5; batch SE 2.6e-4, 2.7e-4, 2.6e-4); paragraph updated (two-size LP
only, script never packs boxes, observed LP difference ≤5.6e-17, put-function test defined).
X11 (Fable F14; Opus F7; Argon F1) ACCEPT. \label{rem:waste} and \label{rem:endpoint} added; the
reproducibility paragraph uses \ref for Remark 7 and Remark 10.
X12 (Fable F16 attribution of η_s=1/2 with a citation; Fable F19 wholesale renaming; Fable F23 AI
detail; Astra F5 full literature comparison) DECLINE. No unverified citation added; remaining
cross-proof notation clashes are unambiguous; the AI sentence is the author's disclosure.
X13 Informational confirmations (no change): Astra F9–F33; Opus F3–F5, F8, F9, F11, F12; Fable F1, F2,
F6, F9, F13, F15, F18, F21, F22, F24; Argon audit (accept).

### Edits applied (r5 → r6) — final candidate
`records/r6/stochastic_bin_packing_draft.tex` sha256 20ee11677e80b4a2d75a0eea67e41c186ca1e3d34477c9cde8696ea4d046bbad,
`records/r6/verify_bin_packing.py` sha256 ba83c24220a0e7c4eb92d6cb62fdb855c2bd3c1aeb61d97f7c218f6bcc1c5966,
PDF `stochastic_bin_packing_draft_r6.pdf` sha256 32544c570362e26129dd863397bb006fa5010e5486b7e8e6c94d8d90f8030b9b
(9 pp, no LaTeX warnings), verify `work/verify_r6.log` ALL CHECKS PASSED (with versions line and batch SEs).
Numbering unchanged (Lemma 1 … Remark 10).

Stopping note: the brief asked for one re-review round; five full four-family rounds were run (r1–r5),
each triaged with checks, converging from major/minor to minor-only findings plus one accept (r5 Argon);
the r6 edits are the r5 presentational/minor corrections only, re-verified by the script and rebuild, and
no sixth review round was run.

## Post-review revision r7 — Joshua's Zenodo-readiness edits (2026-12-31 11:17 EST)

Requested by Josh Bald (task #65 follow-up, comet_message_id 1000018504929): "add the same AI usage
as the AFM pipeline one and take out draft in title as I want to publish on Zenodo". Two editorial
edits only; no new review round (the mathematics, the numbers and the statement apparatus are
untouched, and no proof or claim changed):

1. `\date{Draft, December 2026}` → `\date{December 2026}` in the title block (page 1 reads
   "December 2026"; "draft" no longer appears on the title page or in the file name).
2. `\paragraph{Use of AI.}` replaced by the AFM house paragraph (`AFM/AI_USAGE_STATEMENT.md`,
   standard text, 2026-12-03) in the no-Lean wording used by the published no-Lean AFM paper
   PaperCubicCensus: the standard paragraph, the sentence that the Lean proofs belong to the wider
   project and that no numbered result of this paper has a Lean formalisation, and the closing
   sentence saying what each result rests on (prose proof, the accompanying script, or both; the
   Reproducibility paragraph in Section 6 says which). No model, product or vendor name.

Record: `records/frozen_revision_r7.md`; frozen inputs `records/r7/stochastic_bin_packing.tex`
sha256 `8363015e5459fe2554b86b5773635ed27b89ab47ca87407d42e85528f3a1ed8a` (from r6 tex
`20ee11677e80b4a2d75a0eea67e41c186ca1e3d34477c9cde8696ea4d046bbad`; the file is renamed
`stochastic_bin_packing.tex` without "draft" for Zenodo) and the unchanged
`records/r7/verify_bin_packing.py` sha256 `ba83c24220a0e7c4eb92d6cb62fdb855c2bd3c1aeb61d97f7c218f6bcc1c5966`.
Rebuild `work/build_r7` (pdflatex ×3, no warnings, 9 pp) → `stochastic_bin_packing_r7.pdf` sha256
`96ed6222ece1c1949a286ca0f57c2f6aec938029971901d5ecbb6094ec285b76`; `work/verify_r7.log`:
ALL CHECKS PASSED (same output as r6, script unchanged). Numbering unchanged (Lemma 1 … Remark 10).
