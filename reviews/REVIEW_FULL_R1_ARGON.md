**Verdict: minor revision**
The mathematical results and proofs are essentially sound and the main counterexamples and constant-threshold class are nicely worked out, but a few hypothesis gaps (notably $a_{\mathrm s}\neq a_{\mathrm t}$ in the corollaries and $B>0$ in Remark 10) and mismatches between the text and the verification script must be fixed before publication.

### (D) Internal statement apparatus and number inventories

**Inventory (i): Printed numbered results and tables.**
Because `lemma`, `proposition`, `corollary`, and `remark` share the `theorem` counter (`\newtheorem{lemma}[theorem]{Lemma}`, etc.), there is a single sequential numbering across all environments:
- Lemma 1 (`\label{lem:rates}`, Section 2): Trip rates $\etat(F)\ge\etas(F)\ge\mu/C$.
- Theorem 2 (`\label{thm:thr}`, Section 2): Threshold $D^{*}$ and asymptotic time difference $\varphi(D)$.
- Proposition 3 (`\label{prop:bounds}`, Section 3): Universal upper bounds on $\Deta$ and lower bound on $D^{*}$.
- Proposition 4 (`\label{prop:num}`, Section 4): Convex order for $\Delta h$.
- Theorem 5 (`\label{thm:cx}`, Section 4): Counterexample pairs $(F_A,G_A)$ and $(F_B,G_B)$.
- Corollary 6 (`\label{cor:dir}`, Section 4): Direction of movement of $D^{*}$ and threshold ratios.
- Remark 7 (unlabelled, Section 4): "Why convexity arguments fail".
- Theorem 8 (`\label{thm:class}`, Section 5): Constant trip rates $\etat,\etas$ on $\mathcal S_C$.
- Corollary 9 (unlabelled, Section 5): Constant $D^{*}(F)$ on $\mathcal S_C$.
- Remark 10 (unlabelled, Section 5): "A discontinuity at the degenerate endpoint".
- Table 1 (`\label{tab:rates}`, Section 4): Exact trip rates for $F_A,G_A,F_B,G_B$.
- Numbered equations: (1) `\label{eq:nf}`, (2) `\label{eq:dstar}`, (3) `\label{eq:stat}`.

**Inventory (ii): Cross-references in the text.**
- To statements: Theorem 5 (`\ref{thm:cx}` in Section 1, Table 1 caption, proof header in Section 4, Section 6), Proposition 4 (`\ref{prop:num}` in Section 1), Theorem 8 (`\ref{thm:class}` in Section 1, proof header in Section 5, Remark 10, Section 6, Reproducibility), Proposition 3 (`\ref{prop:bounds}` in Section 1), Lemma 1 (`\ref{lem:rates}` in proofs of Theorem 2 and Theorem 5).
- To tables: Table 1 (`\ref{tab:rates}` in Theorem 5, Reproducibility).
- To equations: (1) (`\eqref{eq:nf}` in proof of Lemma 1), (2) (`\eqref{eq:dstar}` in Section 2, proof of Proposition 3, Corollary 6), (3) (`\eqref{eq:stat}` twice in proof of Theorem 8).
- Checked: Every LaTeX cross-reference in the manuscript resolves to the right number and environment kind, and no two statements share a number. However, an older numbering survives in the verification script (see F6).

---

### Findings

**F1 (major) — Section 4 (Corollary 6) and Section 5 (Corollary 9): Missing hypothesis $a_{\mathrm s}=a_{\mathrm t}$ (or equal $\etas$).**
In Section 2, the handling parameter is defined as $B:=\Delta h+\etas(a_{\mathrm s}-a_{\mathrm t})$. Corollary 6 states: *"Let handling times be independent of volume (or affine in it), and let $B>0$. In each pair the two distributions have the same $B$, so by (2) the threshold moves opposite to $\Deta$..."* Strictly speaking, Proposition 4 only gives $\Delta h(F)=\Delta h(G)$ when $h_{\mathrm s}-h_{\mathrm t}$ is affine; $B(F)=B(G)$ additionally requires $\etas(F)(a_{\mathrm s}-a_{\mathrm t})=\etas(G)(a_{\mathrm s}-a_{\mathrm t})$. For the specific pairs in Theorem 5 and the class $\mathcal S_C$ in Theorem 8 this happens to hold because $\etas(F_A)=\etas(G_A)=7/8$, $\etas(F_B)=\etas(G_B)=5/12$, and $\etas(F)=1/2$ on $\mathcal S_C$. However, the final sentence of Corollary 6 claims that no general monotonicity statement can hold under these hypotheses, and the proof of invariance of $B$ in both corollaries relies on the unstated fact that $\etas$ is equal across the compared distributions (or that $a_{\mathrm s}=a_{\mathrm t}$).
*Why it matters:* A reader checking why $B$ is constant using only Proposition 4 will see a gap in the dependence on $a_{\mathrm s}-a_{\mathrm t}$.
*Concrete fix:* In Corollary 6, write: *"In each pair the two distributions have the same mean and the same $\etas$, hence the same $\Delta h$ (by Proposition 4) and the same $B$..."* In Corollary 9, write: *"Since $\mu=C/2$ and $\etas=1/2$ throughout $\mathcal S_C$, if $h_{\mathrm s}-h_{\mathrm t}$ is affine on $[C/3,2C/3]$ then $B$ and hence $D^{*}(F)$ are the same for every $F\in\mathcal S_C$."*

**F2 (minor) — Section 2 (Proof of Lemma 1): Undefined index convention for $g(i)$ when $i$ is near $n$, and off-by-one clarity in Next-Fit truck count.**
In the proof of Lemma 1, the author writes: *"Let $\sigma'=(x_1,\dots,x_n)$ and let $g(i)$ be the largest $j\ge i$ with $x_{i+1}+\dots+x_j\le C$."* and *"Next-Fit from an empty truck closes its trucks after items $b_1<b_2<\cdots$, where $b_0=0$ and $b_k=g(b_{k-1})$. If the first truck is already partly full, it takes the items up to some $c_0\in[b_0,b_1]$, and the new trucks close after $c_k=g(c_{k-1})$."*
First, when $b_{k-1}=n$, $g(n)=n$, so the sequence $b_k$ becomes stationary at $n$ rather than strictly increasing ($b_1<b_2<\cdots$). Second, if $\sigma$ is non-empty, the last truck of $\sigma$ is already open and counted in $\NF(\sigma)$; $c_0\in[0,b_1]$ is the number of initial items of $\sigma'$ absorbed into that already-open truck of $\sigma$ ($c_0=0$ if $x_1$ does not fit), and the number of *additional* trucks opened by $\sigma'$ is $\min\{k\ge 0: c_k=n\}$, whereas $\NF(\sigma')=\min\{k\ge 0: b_k=n\}$. From $b_{k-1}\le c_{k-1}\le b_k$ for $k\ge 1$, if $b_K=n$ then $c_{K-1}\le n\le c_K$, so the number of additional trucks is either $K-1$ or $K$, giving (1).
*Why it matters:* As written, $b_1<b_2<\cdots$ conflicts with $g(n)=n$, and it is not explicitly stated that the truck absorbing items up to $c_0$ is the final truck of $\sigma$ (so $k=0$ corresponds to zero *new* trucks).
*Concrete fix:* Specify that the sequences terminate at the first index $K$ (resp. $K'$) with $b_K=n$ (resp. $c_{K'}=n$), so $\NF(\sigma')=K$ and $\NF(\sigma\sigma')-\NF(\sigma)=K'$, and note that $b_{K-1}<n=b_K\implies c_{K-1}\le b_K=n$ and $c_{K-2}\le b_{K-1}<n$, hence $K'\in\{K-1,K\}$.

**F3 (minor) — Section 5 (Proof of Theorem 8): Unjustified deduction from $g''=-g$ to $g'(y)=g(1-y)$ solutions, and missing $y\to 0^+$ limit for $q=g(0)$.**
In the proof of Theorem 8, the chain of first boxes has transition density $k(w,y)=(1-w)+\mathbf{1}\{y>1-w\}$ on $w,y\in(0,1)$. The author writes: *"Differentiating (3) gives $g'(y)=g(1-y)$, hence $g''=-g$, and the solutions of $g'(y)=g(1-y)$ are the multiples of $\cos(y-\half)+\sin(y-\half)$."*
This is completely correct, and is a clean simplification over solving the system directly, because writing $\tilde g(u)=g(\half+u)$ gives $\tilde g'(u)=\tilde g(-u)$ and $\tilde g''(u)=-\tilde g(u)$, so $\tilde g(u)=\alpha\cos u+\beta\sin u$, and $\tilde g'(u)=-\alpha\sin u+\beta\cos u=\tilde g(-u)=\alpha\cos u-\beta\sin u$ forces $\alpha=\beta$. Also, $g(y)$ is defined on $(0,1)$, so $q=g(0)$ should be written $q=\lim_{y\downarrow 0}g(y)$ (or extend $g$ continuously to $[0,1]$).
*Why it matters:* Minor presentation polish; stating $\alpha=\beta$ in one line makes the ODE step self-contained.
*Concrete fix:* Add "(writing $g(y)=\alpha\cos(y-\half)+\beta\sin(y-\half)$, the condition $g'(y)=g(1-y)$ forces $\alpha=\beta$)" and write $q=g(0^+)$ (or define $g$ on $[0,1]$).

**F4 (minor) — Section 5 (Proof of Theorem 8, Optimal packing): Edge case $k+m_X$ exceeding the number of small boxes.**
In the proof of Theorem 8, the author writes: *"By the Dvoretzky--Kiefer--Wolfowitz inequality [7] and the Borel--Cantelli lemma, almost surely for all large $X$ the counts $\#\{i:A_i\le t\}$ and $\#\{j:B_j\le t\}$ differ by at most $m_X:=\lceil 2\sqrt{X\log X}\,\rceil$ for every $t$. Pairing the $k$-th smallest $A$ with the $(k+m_X)$-th smallest $B$ is then feasible for every $k$, and leaves at most $O(\sqrt{X\log X})$ boxes unpaired."*
First, the DKW inequality applies to the empirical distribution of a fixed number of i.i.d. variables, or directly to the single i.i.d. sequence $U_1,\dots,U_X\sim\mathrm{Unif}(0,1)$: for every $t\in[0,1/2]$, $\#\{i\le X: A_i\le t\} = \#\{i\le X: 1/2 < U_i \le 1/2+t\}$ and $\#\{j\le X: B_j\le t\} = \#\{j\le X: 1/2-t \le U_j \le 1/2\}$. Applying DKW directly to the empirical CDF $F_X$ of $U_1,\dots,U_X$ gives $\sup_{u\in[0,1]}|F_X(u)-u|\le \sqrt{\log X/X}$ a.s. for large $X$, which immediately implies that each of the two counts is within $\sqrt{X\log X}$ of $Xt$, so their difference is at most $2\sqrt{X\log X}\le m_X$ for all $t\in[0,1/2]$ simultaneously (without needing to condition on the random sizes of the two subsamples). Second, "for every $k$" should read "for every $1\le k\le N_A - m_X'$ (where $N_A,N_B$ are the numbers of large and small boxes and $|N_A-N_B|\le m_X$)".
*Why it matters:* Applying DKW directly to the $U_i$ avoids random sample sizes in the two subsamples $A$ and $B$, and bounding $k$ avoids indexing past $N_B$.
*Concrete fix:* State that DKW is applied to the empirical distribution of $U_1,\dots,U_X$, and specify that the pairing is for $1\le k\le \min(N_{\text{large}}, N_{\text{small}}-m_X)$.

**F5 (minor) — Section 5 (Remark 10): Unstated assumption $B>0$ and imprecise "continuous symmetric perturbation".**
Remark 10 states: *"If every box has volume exactly $C/2$, both policies put two boxes in each truck, so $\Deta=0$ and tossing is better at every distance. Theorem 8 shows that any continuous symmetric perturbation, however small, moves $\Deta$ to about $0.2066$."*
By Theorem 2, when $\Deta=0$, $\varphi(D)=B$, so tossing is strictly better at every distance only under the standing assumption $B>0$. Moreover, the perturbation must be supported in $[C/3,2C/3]$ (which holds for "sufficiently small" perturbations in $L^\infty$, i.e. supported in $[C/2-\varepsilon,C/2+\varepsilon]$ with $\varepsilon\le C/6$).
*Why it matters:* Without $B>0$, tossing is not better when $\Deta=0$.
*Concrete fix:* Change "so $\Deta=0$ and tossing is better at every distance" to "so $\Deta=0$ and (when $B>0$) tossing is better at every distance", and write "any continuous symmetric perturbation supported in $[C/3,2C/3]$".

**F6 (minor) — Prose vs. Code and Verification Record (`verify_bin_packing.py` vs. Reproducibility paragraph, Table 1, Theorem 8).**
Comparing the Reproducibility paragraph, the paper's statements, and `verify_bin_packing.py` reveals the following discrepancies and unverified components:
1. *Stale theorem number in code:* Line 52 of `verify_bin_packing.py` has the comment `# Theorem 5: the same Next-Fit rate for every continuous symmetric law on [1/3, 2/3]`. In the printed paper, this result is **Theorem 8** (Theorem 5 is the convex-order counterexample).
2. *Overclaim in the Reproducibility paragraph regarding Table 1 and LP exactness:* The Reproducibility paragraph claims: *"The exact values in Table 1, and the constant of Theorem 8, are checked by the accompanying script `verify_bin_packing.py`, which computes the Next-Fit rates in rational arithmetic, the optimal rates by linear programming, and the rank-based rate by simulation for several members of $\mathcal S_C$."*
   - The script does **not** check the optimal rates $\etas$ in exact arithmetic: `opt_rate` uses floating-point `scipy.optimize.linprog` and checks `abs(opt_rate(d) - float(op)) < 1e-9`. Thus the script checks $\etas$ only numerically to $10^{-9}$, whereas the paper proves $\etas$ analytically in the proof of Theorem 5.
   - The script checks equality of the means between $F_A$ and $G_A$ and between $F_B$ and $G_B$, but does **not** check that the means equal $11/16$ and $5/12$ as printed in Table 1, nor does it print or check the 4-digit decimal column of Table 1 (`0.0750`, `0.0019`, `0.0328`, `0.0523`).
   - The script does **not** check the full convex-order relations $F_A\cx G_A$ and $F_B\cx G_B$ (only that the means match).
   - For Theorem 8, the script checks `pred = 2 / (1 + 1 / math.tan(0.5))` ($0.70659...$) against a Monte Carlo simulation (`n = 2_000_000`, tolerance `2e-3`) of Next-Fit for three laws in $\mathcal S_1$ (`uniform`, `triangular`, `bimodal`). It does **not** check the optimal rate $\etas(F)=1/2$ on $\mathcal S_C$, nor the gap $\Deta\approx 0.20659$, nor the Next-Fit utilisation $(1+\cot\half)/4\approx 0.7076$, nor the stationary probability $q=(\cot\half-1)/2\approx 0.41524$, nor the decimal approximations $1587/40\approx 39.7$ and $767/1221\approx 0.63$ in Corollary 6.
*Why it matters:* The reproducibility statement should accurately describe what is checked exactly vs. in floating point or Monte Carlo simulation, and the comment in the script should match the paper's numbering.
*Concrete fix:* Update the comment in `verify_bin_packing.py` from `# Theorem 5:` to `# Theorem 8:`, add exact `Fraction` assertions for the means `Fr(11,16)` and `Fr(5,12)` in `verify_bin_packing.py`, and reword the Reproducibility paragraph to say: *"writes the Next-Fit rates and gaps in Table 1 in exact rational arithmetic, checks the optimal rates numerically by linear programming (to $10^{-9}$), and compares the Next-Fit rate of Theorem 8 against simulation (to $2\times 10^{-3}$) for three members of $\mathcal S_C$."*

**F7 (minor) — Section 2 (Model) and Section 5 (Theorem 8): Measurability and boundary conventions.**
In Section 2, the support of $F$ is $(0,C]$, whereas in Section 1 Next-Fit is compared with literature on $(0,1)$ and in Section 5 $\mathcal S_C$ is defined on $[C/3,2C/3]$ while the proof of Theorem 8 says *"Let $W_k\in(0,1)$ be the $U$-value... Three boxes fit in a truck only if all equal $C/3$, which has probability zero."* Because $F\in\mathcal S_C$ is continuous, $\P(V_i=C/3)=0$ and $U_i=\Phi(V_i)$ is strictly uniform on $(0,1)$ with $V_i+V_j\le C \iff U_i+U_j\le 1$ almost surely even if $\Phi$ has flat intervals (if $\Phi$ is not strictly increasing, the equivalence $V_i+V_j\le C\iff U_i+U_j\le 1$ a.s. uses the fact that $U_i+U_j=1$ has probability $0$ and $\Phi(V_i)\le u \iff V_i\le \Phi^{-1}(u)$ a.s.).
*Why it matters:* If $F\in\mathcal S_C$ has a gap in its support (like the `"bimodal"` law in `verify_bin_packing.py`, supported on $[0.35,0.4]\cup[0.6,0.65]$), $\Phi$ is flat on $(0.4,0.6)$, so $V_i+V_j\le C$ does not pointwise equal $U_i+U_j\le 1$ when $V_i\in(0.4,0.6)$, though it **does** hold almost surely under $F\times F$! Namely, define $\Phi^{-1}(u)=\inf\{x:\Phi(x)\ge u\}$. By symmetry of $F$ and continuity, for almost every $u\in(0,1)$, $\Phi^{-1}(u)+\Phi^{-1}(1-u)=C$, so with $V_i=\Phi^{-1}(U_i)$ a.s., $V_i+V_j\le C \iff \Phi^{-1}(U_i)+\Phi^{-1}(U_j)\le \Phi^{-1}(U_i)+\Phi^{-1}(1-U_i)$ which holds a.s. iff $U_j\le 1-U_i$ (since $\Phi^{-1}$ is strictly increasing on the set of $(U_i,1-U_i)$ of full Lebesgue measure).
*Concrete fix:* Add a brief parenthetical in the "Reduction to ranks" paragraph of the proof of Theorem 8 noting that $V_i=\Phi^{-1}(U_i)$ a.s. where $\Phi^{-1}$ is strictly increasing on a set of full measure and satisfies $\Phi^{-1}(u)+\Phi^{-1}(1-u)=C$ for a.e. $u$, so $V_i+V_j\le C\iff U_i+U_j\le 1$ holds almost surely even when the support of $F$ is disconnected.

**F8 (informational) — Title block: Future date.**
The date in `\date{Draft, December 2026}` is set in the future. Replace with the actual submission/revision date.

---

### Summary of Remaining Checks
- **(A) Mathematics:** Checked Lemma 1, Theorem 2, Proposition 3, Proposition 4, Theorem 5 (all four Markov chains $F_A,G_A,F_B,G_B$, balance equations, stationary distributions $\pi$, Next-Fit opening probabilities $\etat$, optimal packing upper and lower bounds $\etas$, and mean-preserving spreads), Corollary 6, Remark 7 (waste of $(0.4,0.4)$ is $1-0.8=0.2$; $(0.9,0.4)$ uses 2 trucks of total capacity $2$ and sum $1.3$, so waste $0.7$; $(0.65,0.4)$ uses 2 trucks of total capacity $2$ and sum $1.05$, so waste $0.95$), Theorem 8 (Doeblin condition on $(\half,1)$ with measure $\half$, stationary integral equation, ODE solution, normalisation $\int_0^1 (\cos(y-\half)+\sin(y-\half))\,dy = 2\sin\half$, $q=(\cot\half-1)/2$, $\etat=2/(1+\cot\half)$, utilisation $\mu/(C\etat)=1/(2\etat)=(1+\cot\half)/4$, DKW optimal pairing), Corollary 9, Remark 10. All algebraic identities and numerical values are verified; only F1–F5 and F7 require attention.
- **(B) & (C) Prose vs. code and verification record:** Checked `verify_bin_packing.py` and its output against the paper; see F6. No simulation is used to prove a theorem (the simulation in the script is only an auxiliary sanity check on Theorem 8, which has a complete analytic proof in Section 5).
- **(D) Numbers:** Checked all exact fractions and decimal approximations in Abstract, Table 1, Corollary 6, Theorem 8, Proof of Theorem 8, and Remark 10:
  - $F_A$: $\mu=11/16$, $\etat=19/20$, $\etas=7/8$, $\Deta=3/40=0.0750$.
  - $G_A$: $\mu=11/16$, $\etat=3711/4232$, $\etas=7/8$, $\Deta=1/529\approx 0.001890\to 0.0019$.
  - $F_B$: $\mu=5/12$, $\etat=89/198$, $\etas=5/12$, $\Deta=13/396\approx 0.032828\to 0.0328$.
  - $G_B$: $\mu=5/12$, $\etat=83/177$, $\etas=5/12$, $\Deta=37/708\approx 0.052260\to 0.0523$.
  - Ratios: $(3/40)/(1/529)=1587/40=39.675\approx 39.7$; $(13/396)/(37/708)=767/1221\approx 0.62817\approx 0.63$.
  - Theorem 8 constants: $q=(\cot\half-1)/2\approx 0.41524386$; $\etat=2/(1+\cot\half)\approx 0.70659289$ ($0.7066$ in Abstract, $0.70659$ in Theorem 8); $\Deta\approx 0.20659289$ ($0.20659$ in Theorem 8, $0.2066$ in Remark 10); utilisation $(1+\cot\half)/4\approx 0.7076219\to 0.7076$. All numbers are consistent and accurate.
- **(E), (F), (G) Prior art, consistency, and limitations:** Checked citations [1]–[10]; all 10 bibliography entries are cited in the text, accurately attributed, and appropriate. The limitations section and AI-use disclosure are clear and honest.