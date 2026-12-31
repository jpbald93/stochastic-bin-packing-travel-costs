**Verdict: minor revision** — every numbered result and every printed number re-derives correctly, but there are several small proof defects (a wrong identity, a missing lower bound, a wrong constant), one undemonstrated claim, some overstated wording, and small mismatches between the reproducibility text and the script.

**(A) Mathematics**

**F1 (minor) — Proof of Theorem 5, optimal rate for $G_B$.** The only lower bound stated is "at least $L$ trucks are needed", which gives $\eta_{\mathrm s}\ge 1/3$. The proof then concludes "$\eta_{\mathrm s}=\mu=5/12$" from the upper bound $\tfrac34L+\tfrac14Q+O(1)$ alone. The matching lower bound is the volume bound $\eta_{\mathrm s}\ge\mu/C$ of Lemma 1, which is never invoked here. Fix: replace "at least $L$ trucks are needed" by the volume bound $N_{\mathrm s}\ge\sum_i V_i=\tfrac34L+\tfrac14Q$.

**F2 (minor) — Proof of Theorem 5, optimal rate for $F_B$.** "$N_{\mathrm s}\ge\mu X=\half H+\tfrac14 Q$" is a false identity. The quantity $\half H+\tfrac14Q$ is the realised total volume $\sum_iV_i$, not $\mu X$. Fix: write $N_{\mathrm s}\ge\sum_i V_i=\half H+\tfrac14Q$, with $\sum_iV_i/X\to\mu$ by the strong law.

**F3 (minor) — Proof of Theorem 8, optimal packing.** "Hence at most $2m_X$ boxes remain unpaired" is wrong. The number of pairs is $\min(N_L,N_S-m_X)$. When $N_L>N_S-m_X$ the unpaired count is $N_L-N_S+2m_X$, which can reach $3m_X$ (take $N_L=N_S+m_X$). The conclusion $X/2+O(m_X)$ is unaffected. Fix: write "at most $3m_X$".

**F4 (minor) — Proof of Theorem 8, counts.** $\#\{j:B_j\le t\}$ counts $U_j\in[\half-t,\half]$, so it equals $X(\widehat F_X(\half)-\widehat F_X((\half-t)^-))$, not the printed expression with $\widehat F_X(\half-t)$. The printed claim "for every $t$ simultaneously" is off by one at $t=\half-U_j$. The DKW bound covers left limits, so the argument survives. Fix: use the left limit.

**F5 (minor) — Proof of Theorem 8, stationary density.** Two facts are asserted without proof.
- "$g(0)=\int_0^1(1-w)g(w)\,dw=q$" is stated, not derived. It is true: integrating $g(y)=g(0)+\int_{1-y}^1g$ over $[0,1]$ gives $1=g(0)+\int_0^1 w\,g(w)\,dw$.
- Positivity of $g$ on $[0,1]$ is never checked, though it is needed for $g$ to be a density. It holds: $g(y)\propto\sin(y-\half+\pi/4)$ with argument in $(0.28,1.29)$.

Fix: add both lines.

**F6 (minor) — Introduction and the paragraph after Proposition 4.** The claims "a packing term, which the convex order does not order" and "$B$ is not ordered by the convex order in general" are not demonstrated. In both pairs of Theorem 5, and throughout $\mathcal S_C$, $\eta_{\mathrm s}$ is constant. The claim is true but needs an example. With $C=1$:
- $\delta_{0.6}\le_{\mathrm{cx}}\half\delta_{0.4}+\half\delta_{0.8}$ lowers $\eta_{\mathrm s}$ from $1$ to $3/4$.
- $\delta_{0.5}\le_{\mathrm{cx}}\tfrac34\delta_{0.4}+\tfrac14\delta_{0.8}$ raises it from $1/2$ to $5/8$.

Fix: add such an example or weaken the wording.

**F7 (minor) — Proposition 3, statement.** The "Consequently" display contains $w$ and $\max\{1,(C-w)/w\}$, but the hypothesis "$V_1\le w$" is attached only to the middle sentence. Without it only the factor $1$ is available. Fix: state the two cases separately.

**F8 (informational) — Theorem 2.** "At $D=D^*$ the limiting per-box difference is zero" presupposes $D^*\ge0$, since the theorem takes $D\ge 0$. If $B<a_{\mathrm t}\Deta$ then $D^*<0$ and stacking wins at every $D\ge0$. This is said only in the text after the theorem. Fix: add the qualification to the statement.

**F9 (informational) — Lemma 1.** The lower bound in (1) is proved but never used; only subadditivity enters Kingman's theorem. Fix: say so or drop it.

Checked, no issue:
- Lemma 1: the concatenation argument ($b_k\le c_k\le b_{k+1}$, hence $K'\in\{K-1,K\}$) and the application of Kingman's theorem.
- Theorem 2: the algebra, including the factor $7200$ and the decomposition of $\eta_{\mathrm s}a_{\mathrm s}-\eta_{\mathrm t}a_{\mathrm t}$.
- Proposition 3: both bounds on $\Deta$. Proposition 4.
- Theorem 5: the convex-order step; all four chains (state spaces, balance equations, the general-$a$ formulas with $1-ab=a^2+b$, irreducibility); the optimal rates for $F_A$ and $G_A$.
- Corollary 6, given $B>0$.
- Remark 7: wastes $0.2$, $0.7$, $0.95$.
- Theorem 8: rank reduction; three boxes fit only at $C/3$; the transition density; Doeblin's condition ($k\ge\half$ on $y\in(\half,1)$ for all $w$); $g'(y)=g(1-y)$, $g''=-g$, $\alpha=\beta$, normalisation $2\alpha\sin\half$; $\eta_{\mathrm t}=1/(1+q)$; the DKW/Borel–Cantelli step; feasibility of pairing $A_{(k)}$ with $B_{(k+m_X)}$.
- Remark 10: $\Deta=0$ at $\delta_{C/2}$.

**(B) Prose versus code**

**F10 (minor) — Reproducibility paragraph.** "The script does not check … its utilisation" is inaccurate. The script asserts `abs((1 + 1/tan(0.5))/4 - 0.7076) < 5e-5` and prints the utilisation; it also asserts the decimals of $q$, $\eta_{\mathrm t}$ and $\Deta$. These are evaluations of the closed forms, not independent checks. Fix: say "the script evaluates the closed-form decimals (including the utilisation) but does not independently verify the optimal rate, the utilisation or (3)".

**F11 (minor) — Script, `assert_cx`.** The docstring says it tests $\E[(X-t)_+]$, but `call` computes $\max(0,t-s)$, a put, and is misnamed. With equal means the two are equivalent, and testing at the union of support points suffices for these atomic laws, so the check is valid. Fix: correct the docstring and the name.

**F12 (informational) — Script.** The `try/except AttributeError` around the support assertion serves no purpose. Fix: remove it.

**F13 (informational) — Script versus Table 1.** The script's "optimal rate" is the configuration-LP value. The paper never states that this equals $\eta_{\mathrm s}$; that identification rests on the prose proof of Theorem 5 (with F1 and F2 repaired). Fix: add one sentence. `opt_rate_exact` is restricted to two sizes, which suffices for the four laws.

Checked, no issue: the script asserts exactly the Table 1 entries (rates, gaps, means, four-decimal roundings), the stationary vectors, both ratios, and the simulation on raw volumes as described.

**(C) Verification record**

**F14 (minor) — Separately quoted verification claim versus the frozen source.** The quoted summary says the Theorem 8 constant is "checked" via "the rank-based rate by simulation". The script simulates raw volumes, not ranks, and the frozen source says the constant is "corroborated … on raw volumes". The summary appears to be stale. Fix: keep only the source's wording everywhere.

**F15 (minor) — Simulation tolerance.** The tolerance $2\cdot10^{-3}$ is loose against observed deviations of $0.7$–$2.7\cdot10^{-4}$. It would not reject a nearby wrong constant such as $12/17\approx0.7059$. The simulation supports about three digits of $\eta_{\mathrm t}$ only. Fix: state this, or tighten the tolerance to a few standard errors and report the standard error.

**F16 (informational) — What the script does not check.** A complete list should be in the paragraph:
- the optimal-rate side of Theorem 8;
- the stationarity equation (3), the density $g$, and $q$ as an integral;
- the general-$a$ chain formulas (only the instances $a=\tfrac18,\tfrac23$);
- Lemma 1 and Propositions 3 and 4;
- that the LP value equals $\eta_{\mathrm s}$.

The float LP is a cross-check at $10^{-9}$ (residuals at most $5.6\cdot10^{-17}$); the exact dual enumeration is the real check. Library versions and the seed are not recorded in the paper. Fix: add both.

Checked: the output log matches the script and the paper's numbers; no issue.

**(D) Numbers and statement apparatus**

Inventory (i), shared counter:
- Lemma 1, Theorem 2, Proposition 3, Proposition 4, Theorem 5, Corollary 6, Remark 7, Theorem 8, Corollary 9, Remark 10.
- Table 1. Equations (1), (2), (3). Sections 1–6.

Inventory (ii):
- All cross-references are label-based and resolve to the right number and kind (Lemma 1; Theorems 2, 5, 8; Propositions 3, 4; Corollaries 6, 9; Table 1; equations (1)–(3)).
- Hard-coded "Section 5" is correct. The script's "Table 1" and "Theorem 8" are correct.
- No duplicate numbers; no surviving old numbering. Remarks 7 and 10 are unlabelled and unreferenced.

Numbers recomputed and agreeing:
- Means $11/16$ and $5/12$.
- Rates $19/20$, $3711/4232$, $89/198$, $83/177$.
- Gaps $3/40$, $1/529$, $13/396$, $37/708$, and their decimals.
- Stationary vectors $(\tfrac15,\tfrac34,\tfrac1{20})$ and $(7,25,13,21)/66$; $\pi(1)=64/529$ and $18/59$.
- Ratios $1587/40\approx39.7$ and $767/1221\approx0.63$.
- $q\approx0.41524$, $\eta_{\mathrm t}\approx0.70659$, $\Deta\approx0.20659$, utilisation $\approx0.7076$; abstract $0.7066$; Remark 10 $0.2066$.

**F17 (minor) — Proof of Corollary 9.** "By Theorem 8, $\mu=C/2$" is misattributed. $\mu=C/2$ follows from symmetry; Theorem 8 supplies $\eta_{\mathrm s}$ and $\Deta$. Fix: reword.

**(E) Prior art, citations, scope**

**F18 (minor) — Abstract.** "for fixed handling parameters is affine in $1/\Deta(F)$" overstates. $B=\Delta h(F)+\eta_{\mathrm s}(F)(a_{\mathrm s}-a_{\mathrm t})$ depends on $F$ even with fixed handling parameters. Section 2 says it correctly: "for fixed $B>0$ and $a_{\mathrm t}$". Fix: use the Section 2 wording.

**F19 (minor) — Abstract (ii).** The hypothesis $B>0$ of Corollary 6 is omitted. If $B=0$ then $D^*=-va_{\mathrm t}/7200$ in all four cases and does not move. Fix: add the hypothesis (or $B\neq0$).

**F20 (minor) — Remark 10.** "a second reason why no smooth measure of variability can govern the threshold" claims more than is shown. "Smooth measure" and "govern" are undefined, and no theorem to that effect is proved. What is shown is weak discontinuity of $\Deta$ at $\delta_{C/2}$. Fix: state only that.

**F21 (informational) — Introduction.** "The reason is that … packing waste depends on which combinations of sizes fill a truck exactly" is a heuristic stated as an explanation. Theorem 8 and Remark 10 show strong non-monotone and discontinuous behaviour with no exact fits. Fix: mark it as a heuristic for the atomic examples.

**F22 (informational) — Related work.** $\eta_{\mathrm s}=\half$ for laws symmetric about $C/2$ is a classical perfect-packing fact; my recollection is that it is in the Lueker / Coffman–Lueker / Rhee–Talagrand line of work. The paper proves it without attribution, and it does not say whether the Next-Fit constant $2/(1+\cot\half)$ is new. Fix: cite the symmetric-distribution literature and state the novelty status of the constant explicitly.

Checked: the bibliographic details of [1]–[10] (titles, venues, years, pages) and the attributions (Next-Fit on $U(0,1)$ via a Markov chain to [2]; $O(\sqrt n)$ optimal waste to [6]; Kingman [5]; DKW constant [7]; Doeblin and LLN [8]; convex order [9, 10]; adjacent-pair bound via [1]) are consistent with those works as far as I can confirm; no issue. The "in contrast" sentence about $\Delta h$ is accurate.

**(F) Consistency and presentation**

**F23 (minor) — Section 4.** "The packing side does not." has lost its antecedent ("behaves as one would hope"), because a paragraph was inserted between them. Fix: rewrite as a full sentence.

**F24 (minor) — Notation.** Several symbols are overloaded:
- $\varphi(D)$ (Theorem 2) against the convex test function $\phi$ and the distribution function $\Phi$.
- $B$ (handling constant), "pair $B$", and $B_j$.
- $w$ (largest box in Proposition 3, chain state in Theorem 8).
- $k$ (truck index and kernel $k(w,y)$).
- $g$ (Lemma 1 and the density).
- $a$ (overheads $a_m$, atom probability, half-width).
- $L$ (load $L_n$ and count of large boxes).

In Remark 7, $x_i$ is used without $\sigma=(x_i)$ being introduced. Fix: rename.

**F25 (informational) — Front matter.** "Draft, December 2026" should be checked. The AI-use statement does not say which tools were used or for what (drafting, proofs, code).

Checked: every bibliography item is cited and every citation resolves; abstract items (i)–(iii) match Proposition 3, Theorem 5 with Corollary 6, and Theorem 8 with Corollary 9, apart from F18 and F19.

**(G) Limits and interpretation**

**F26 (minor) — Limitations.** Three points are missing:
- Corollary 6 needs $B>0$.
- The bounds of Proposition 3 are not shown to be attained.
- The "not ordered" claim about $B$ is undemonstrated (F6).

Fix: add them.

Checked, no issue otherwise:
- The paper says all numbered results are proved in the text and the script is "a corroboration of the numbers only", which is accurate.
- The simulation is not used as evidence for any theorem.
- All rate statements are correctly flagged as asymptotic and almost sure.
- The atomic and lattice nature of the counterexamples and the affine-handling hypothesis are disclosed.

**(H) Other**

Checked: nothing further beyond the above.