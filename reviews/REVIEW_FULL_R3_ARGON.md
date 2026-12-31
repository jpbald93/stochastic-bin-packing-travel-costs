**Verdict: accept**
This is a mathematically sound, well-written paper whose proofs, numerical tables, cross-references, and accompanying verification script are completely consistent and rigorous.

### Review by Category

**(A) Mathematics.** Checked: Lemma 1 (Next-Fit subadditivity/concatenation bound $\NF(\sigma)+\NF(\sigma')-1\le\NF(\sigma\sigma')\le\NF(\sigma)+\NF(\sigma')$ via monotonicity of $g$, and application of Kingman's subadditive ergodic theorem), Theorem 2 (asymptotic per-box time difference $\varphi(D)$ and critical distance $D^*$), Proposition 3 (universal bounds $\Deta \le \mu/C$ via adjacent-pair sum $\ell_k+\ell_{k+1}>C$, bounded-size refinement $\Deta \le \frac{\mu}{C}\frac{w}{C-w}$, and resulting lower bounds on $D^*$), Proposition 4 (ordering of $\Delta h$ under $\cx$ and non-monotonicity examples for $\etas$ on $\{2/5, 3/5, 4/5\}$ and $\{2/5, 1/2, 4/5\}$), Theorem 5 and Corollary 6 (convex-order verification via split of mass at $1/2$, irreducible Markov-chain balance equations for $F_A, G_A, F_B, G_B$, constructive optimal-packing bounds matching volume/item lower bounds, and $D^*$ ratios), Remark 7 (non-convexity of waste $W(\sigma)$ at $(0.4,0.4)$, $(0.9,0.4)$, and $(0.65,0.4)$), the atomless scaling $V_i \mapsto Z_i V_i$ with $Z_i \sim \mathrm{Unif}[0.9,1]$ (preserving feasible subsets since $0.9 \times 5/4 = 1.125 > 1$), Theorem 8 and Corollary 9 (rank reduction via $\Phi^{-1}(u)+\Phi^{-1}(1-u)=C$ a.e., zero probability of three items fitting since $V_i \ge C/3$ and $F$ is atomless, Doeblin condition $k(w,y)\ge 1/2$ on $y\in(1/2,1)$, ODE $g''=-g$ with $g'(y)=g(1-y)$ yielding $g(y)=\frac{\cos(y-1/2)+\sin(y-1/2)}{2\sin(1/2)}$, martingale LLN for $\etat = 2/(1+\cot\half)$, and DKW inequality with $\varepsilon_X=\sqrt{\log X/X}$ giving $N_{\mathrm s}(X) = X/2 + O(\sqrt{X\log X})$), and Remark 10 (weak discontinuity of $\Deta$ at $\delta_{C/2}$); no issue.

**(B) Prose versus code.** Checked: Every numerical claim in Table 1, Corollary 6, and Theorem 8 against `verify_bin_packing.py` and its output; no issue.
- Specifically, the script verifies in exact rational arithmetic (`fractions.Fraction`): the means ($11/16$ and $5/12$), stationary distributions $\pi$, Next-Fit rates $\etat$ ($19/20$, $3711/4232$, $89/198$, $83/177$), configuration-LP optimal values ($7/8$, $7/8$, $5/12$, $5/12$), gaps $\Deta$ ($3/40=0.0750$, $1/529\approx 0.0019$, $13/396\approx 0.0328$, $37/708\approx 0.0523$), zero-overhead threshold ratios ($1587/40$ and $767/1221$), and the convex-order relations $F_A \cx G_A$ and $F_B \cx G_B$ (via equal means and put-option potentials $\E[(t-V)_+]$ at all support points).
- It cross-checks the exact dual vertex enumeration of the two-size configuration LP against `scipy.optimize.linprog` (`highs`) to within $10^{-9}$ (actual difference $\le 5.6\times 10^{-17}$).
- For Theorem 8, it evaluates the closed-form decimals $q = (\cot\half - 1)/2 \approx 0.41524$, $\etat = 2/(1+\cot\half) \approx 0.70659$, $\Deta \approx 0.20659$, and utilisation $(1+\cot\half)/4 \approx 0.70762$ (printed as $0.7076$ in Theorem 8), and corroborates $\etat$ via Monte Carlo simulation of Next-Fit on $2\times 10^6$ draws from three distributions in $\mathcal S_1$ (uniform, symmetric triangular, symmetric bimodal) within absolute tolerance $2\times 10^{-3}$ (actual deviations $\le 2.7\times 10^{-4}$).
- What the script explicitly does *not* check (and the Reproducibility paragraph honestly states this): it does not symbolically derive the parametric Markov-chain formulas in the proof of Theorem 5, prove that the configuration-LP value equals the asymptotic optimal rate $\etas$ (proved constructively in the text), verify the general theorems (Lemma 1, Theorem 2, Propositions 3 and 4), establish the rank reduction, the integral equation (3), the ODE solution for the stationary density $g(y)$, the utilisation identity $u_{\mathrm t} = \mu/(C\etat) = (1+\cot\half)/4$, or the optimal rate $\etas = 1/2$ in Theorem 8.

**(C) Verification record.** Checked: The Reproducibility paragraph against the script and its output log; no issue.

**(D) Numbers and the internal statement apparatus.** Checked: Full inventories of numbered environments and cross-references, and traceability of all numbers in the text; no issue.
- *Inventory of numbered statements and tables:* In the LaTeX source, `lemma`, `proposition`, `corollary`, and `remark` share the `theorem` counter (`\newtheorem{lemma}[theorem]{Lemma}`, etc.). The printed numbered items are sequentially:
  - **Lemma 1** (`\label{lem:rates}`, Section 2)
  - **Theorem 2** (`\label{thm:thr}`, Section 2)
  - **Proposition 3** (`\label{prop:bounds}`, Section 3)
  - **Proposition 4** (`\label{prop:num}`, Section 4)
  - **Theorem 5** (`\label{thm:cx}`, Section 4)
  - **Corollary 6** (`\label{cor:dir}`, Section 4)
  - **Remark 7** (unlabelled, Section 4)
  - **Theorem 8** (`\label{thm:class}`, Section 5)
  - **Corollary 9** (`\label{cor:class}`, Section 5)
  - **Remark 10** (unlabelled, Section 5)
  - **Table 1** (`\label{tab:rates}`, Section 4)
  - **Equations (1), (2), (3)** (`\label{eq:nf}` in Section 2, `\label{eq:dstar}` in Section 2, `\label{eq:stat}` in Section 5)
- *Inventory of cross-references:* Every `\ref` and `\eqref` resolves to the exact intended item and type:
  - `lem:rates` (Lemma 1): referenced in proof of Theorem 2, proof of Theorem 5, and Section 6 (Reproducibility).
  - `thm:thr` (Theorem 2): referenced in Remark 10.
  - `prop:bounds` (Proposition 3): referenced in Section 1 and Section 6 (Reproducibility).
  - `prop:num` (Proposition 4): referenced in Section 1, Section 4 prose, Corollary 6, and Section 6 (Reproducibility).
  - `thm:cx` (Theorem 5): referenced in Section 1, Table 1 caption, proof of Theorem 5 heading, Section 4 (Atomless examples), Section 6 (two bullets and Reproducibility).
  - `cor:dir` (Corollary 6): referenced in Section 1, Section 4 (Atomless examples), and Section 6 (bullet 6).
  - `thm:class` (Theorem 8): referenced in Section 1, Section 1 (Related work), Corollary 9 proof, proof of Theorem 8 heading, Remark 10, Section 6 (bullets 2 and 3, and Reproducibility twice), and the docstring/comments of `verify_bin_packing.py` ("Theorem 8").
  - `cor:class` (Corollary 9): referenced in Section 1 and Section 6 (bullet 6).
  - `tab:rates` (Table 1): referenced in Theorem 5, Section 6 (Reproducibility), and the docstring of `verify_bin_packing.py` ("Table 1").
  - `eq:nf` (1): referenced in proof of Lemma 1.
  - `eq:dstar` (2): referenced in Section 2 prose, proof of Proposition 3, Corollary 6, and proof of Corollary 9.
  - `eq:stat` (3): referenced twice in proof of Theorem 8 and once in Section 6 (Reproducibility).
  - Section references: "Section 2" in Abstract and "Section 4" in Section 6 resolve properly.

**(E) Prior art, citations and scope.** Checked: Citations [1]–[10] (`Cof13`, `CSHY`, `Hof`, `Kar`, `Kin`, `Lue`, `Mas`, `MT`, `MS`, `SS`), historical attributions, positioning claims, AI-use statement, and limitations section; no issue.

**(F) Consistency and presentation.** Checked: Alignment between abstract, introduction, main body, and conclusion, as well as notation and typography; no issue.

**(G) Limits and interpretation gap.** Checked: Distinction between exact analytical proofs, asymptotic limits, and numerical/simulation corroboration; no simulation is used as proof of any theorem; no issue.

**(H) Other defects.** Checked: Whole manuscript for any remaining logical, mathematical, or formatting defects; no issue, save for one minor informational observation below.

### Findings

**F1 (informational) — Title block (`\date`).** The manuscript source specifies `\date{Draft, December 2026}`, which is a future date and carries a "Draft" label. This has no mathematical impact, but should be updated to the actual submission or publication date for the final camera-ready version. Replace `\date{Draft, December 2026}` with the current date or `\date{\today}`.