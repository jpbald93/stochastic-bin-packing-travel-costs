**Verdict: minor revision** — The mathematical results, prose proofs, and numerical claims are sound and fully verified, with only two minor analytical edge cases in the proofs of Theorem 8 and Lemma 1 requiring brief clarification.

### Findings

**F1 (minor) — Section 5, Proof of Theorem 8 (Reduction to ranks).**
In the proof of Theorem 8, the text asserts that for $F\in\mathcal S_C$, its quantile function $\Phi^{-1}(u)$ "satisfies $\Phi^{-1}(u)+\Phi^{-1}(1-u)=C$ for almost every $u$; hence almost surely $V_i+V_j\le C$ if and only if $U_i+U_j\le 1$." If $F$ is continuous and symmetric about $C/2$, the distribution function $\Phi$ can still have flat intervals (gaps in the support of $F$), where the standard left-continuous quantile function $\Phi^{-1}(u)=\inf\{x:\Phi(x)\ge u\}$ jumps. On a flat interval $[a,b]$ of $\Phi$ at height $u_0$, the symmetric interval $[C-b,C-a]$ is flat at height $1-u_0$, so $\Phi^{-1}(u_0)=a$ and $\Phi^{-1}(1-u_0)=C-b$, giving $\Phi^{-1}(u_0)+\Phi^{-1}(1-u_0)=C-(b-a)<C$. Since $\Phi$ is monotone, it has at most countably many flat intervals, so the set of $u\in(0,1)$ where $\Phi^{-1}(u)+\Phi^{-1}(1-u)\ne C$ is indeed countable (measure zero). However, to deduce that $V_i+V_j\le C \iff U_i+U_j\le 1$ almost surely, one should note that for $u+v\le 1$, picking $w=1-u\ge v$ outside the countable exceptional set of flat levels yields $\Phi^{-1}(u)+\Phi^{-1}(v)\le \Phi^{-1}(u)+\Phi^{-1}(1-u)=C$ whenever $v<1-u$ (and $\P(U_i+U_j=1)=0$), whereas if $u+v>1$ there exists $w\in(1-u,v)$ outside the countable exceptional set, and because $U_i$ almost surely does not fall on a flat level of $\Phi$, $\Phi^{-1}$ does not remain constant between $1-u$ and $v$, giving $\Phi^{-1}(u)+\Phi^{-1}(v)>C$. State explicitly that $\Phi$ has at most countably many flat levels (which $U_i$ avoids almost surely) so that strict monotonicity at the realised points $U_i, U_j$ transfers $U_i+U_j\le 1$ to $V_i+V_j\le C$ almost surely.

**F2 (minor) — Section 2, Proof of Lemma 1.**
In the proof of Lemma 1, the text states: "Both families $\NF(V_{j+1},\dots,V_k)$ and $\OPT(V_{j+1},\dots,V_k)$ are therefore stationary, subadditive and bounded by $k-j$, and Kingman's subadditive ergodic theorem [5] gives almost sure convergence of $N_m(X)/X$ to a limit...". For $X=0$ (i.e., $k=j$) the process is empty, and for $X\ge 1$ one has $0\le N_m(V_{j+1},\dots,V_k)\le k-j$ with finite expectation $\E[N_m(V_1)]\le 1$ and the standard integrability lower bound $\inf_n \E[N_m(X)/X]\ge \mu/C > -\infty$. Add a half-sentence noting that $N_m\ge 0$ guarantees Kingman's lower integrability condition $\inf_X \E[N_m(X)]/X \ge 0 > -\infty$.

**F3 (informational) — Section 6, Reproducibility vs. script header.**
Note that the prompt's summary snippet under "THE PAPER'S OWN VERIFICATION CLAIM" quotes an older 4-line summary of the Reproducibility paragraph, whereas the actual frozen LaTeX source (revision r2) contains the expanded, detailed Reproducibility paragraph matching the script's exact capabilities (rational LP dual vertex enumeration, floating-point Highs LP cross-check, simulation tolerance $2\cdot 10^{-3}$ on $2\cdot 10^6$ boxes, and explicit disclaimer of what the script does not check). No change to the LaTeX source is needed, though the date `\date{Draft, December 2026}` in the preamble should be updated to the actual submission date before publication.

---

### Detailed Audit by Category

#### (A) Mathematics — Item-by-Item Verification
* **Lemma 1 (Trip rates):** Checked; valid (subject to minor note F2). Concatenation bounds $\OPT(\sigma\sigma')\le\OPT(\sigma)+\OPT(\sigma')$ and $\NF(\sigma)+\NF(\sigma')-1\le\NF(\sigma\sigma')\le\NF(\sigma)+\NF(\sigma')$ (equation (1)) are proved cleanly via the monotonicity of the greedy step map $g(i)=\max\{j\ge i:\sum_{m=i+1}^j x_m\le C\}$: induction gives $b_k\le c_k\le b_{k+1}$, so $c_{K-1}\le b_K=n$ and $c_K\ge b_K=n$, yielding $K'\in\{K-1,K\}$. Since $(V_i)$ is i.i.d., the tail/shift $\sigma$-field is trivial, so the Kingman limit is almost surely constant. The bounds $\etas\le\etat$ and $\etas\ge\mu/C$ follow from $\OPT\le\NF$, $C\,N_{\mathrm s}(X)\ge \sum_{i=1}^X V_i$, and the strong law of large numbers.
* **Theorem 2 (Threshold):** Checked; no issue. By Lemma 1 and the SLLN (since $\bar h_m=\E h_m(V_1)<\infty$), $\frac{1}{X}T_m(X,D) \to \frac{7200 D}{v}\eta_m + \bar h_m + a_m\eta_m$ a.s. (the $-3600D/(vX)$ term vanishes as $X\to\infty$). Subtracting $m=\mathrm t$ from $m=\mathrm s$ and substituting $\etas a_{\mathrm s}-\etat a_{\mathrm t}=\etas(a_{\mathrm s}-a_{\mathrm t})-a_{\mathrm t}\Deta = B - \Delta h - a_{\mathrm t}\Deta$ yields $\varphi(D) = -\frac{7200 D}{v}\Deta + B - a_{\mathrm t}\Deta$. Setting $\varphi(D)<0$ for $\Deta>0$ gives $D>D^*$ in equation (2).
* **Proposition 3 (Universal bounds):** Checked; no issue. Every adjacent pair of Next-Fit trucks satisfies $\ell_k+\ell_{k+1}>C$ for $1\le k\le N_{\mathrm t}(X)-1$, so $\sum_{i=1}^X V_i > C\lfloor N_{\mathrm t}(X)/2\rfloor$; dividing by $X$ and letting $X\to\infty$ gives $\mu \ge C\etat/2$, so $\etat\le 2\mu/C$ and $\Deta=\etat-\etas\le 2\mu/C - \mu/C = \mu/C$. When $V_1\le w<C$ a.s., every closed truck $k\le N_{\mathrm t}(X)-1$ has $\ell_k > C-w$, so $\sum_{i=1}^X V_i > (C-w)(N_{\mathrm t}(X)-1)$, giving $\etat\le\mu/(C-w)$ and $\Deta\le \frac{\mu}{C-w}-\frac{\mu}{C}=\frac{\mu}{C}\frac{w}{C-w}$. Substituting $\Deta\le \frac{\mu}{C}\min\{1,\frac{w}{C-w}\}$ into (2) when $\Deta>0$ and $B>0$ yields the stated lower bound on $D^*$.
* **Proposition 4 (Convex order on handling):** Checked; no issue. Immediate from the definition of $F\cx G$.
* **Theorem 5 and Corollary 6 (Mean-preserving spreads):** Checked; no issue.
  * *Convex order:* $G_A-F_A = \frac18(\delta_{1/4}-2\delta_{1/2}+\delta_{3/4})$ and $G_B-F_B = \frac13(\delta_{1/4}-2\delta_{1/2}+\delta_{3/4})$, both positive multiples of elementary mean-preserving spreads.
  * *Next-Fit Markov chains:*
    * $F_A$ ($\frac14\delta_{1/2}+\frac34\delta_{3/4}$): states $\{\frac12,\frac34,1\}$. Transitions: size $\frac34$ w.p. $\frac34$ always opens a new truck and lands in state $\frac34$, so $\pi(\frac34)=\frac34$. Size $\frac12$ w.p. $\frac14$ moves $\frac12\to 1$ (no new truck) and $\{\frac34,1\}\to\frac12$ (new truck). Thus $\pi(1)=\frac14\pi(\frac12)$ and $\pi(\frac12)=\frac14(\pi(\frac34)+\pi(1))$, giving $\frac{15}{16}\pi(\frac12)=\frac{3}{16}\implies \pi(\frac12)=\frac15$, $\pi(1)=\frac1{20}$, and $\etat=1-\pi(1)=\frac{19}{20}$.
    * $G_A, G_B$ ($a\delta_{1/4}+b\delta_{3/4}$): states $\{\frac14,\frac12,\frac34,1\}$. Balance equations: $\pi(\frac14)=a\pi(1)$ (since $\frac14$ is only reached when a new truck opens with size $\frac14$, which happens only from state $1$), $\pi(\frac12)=a\pi(\frac14)=a^2\pi(1)$, $\pi(\frac34)=a\pi(\frac12)+b(\pi(\frac12)+\pi(\frac34)+\pi(1)) \implies a\pi(\frac34)=a^3\pi(1)+b(a^2+1)\pi(1) \implies \pi(\frac34)=(a+\frac{b}{a})\pi(1)$ using $a^2+b=a^2+1-a=(a-1)a+1$. Summing gives $\pi(1)[1+a+a^2+a+b/a]=1 \implies \pi(1)=[(1+a)^2+b/a]^{-1}$. A new truck opens from $1$ w.p. $1$, and from $\frac12,\frac34$ w.p. $b$, giving $\etat=\pi(1)[1+b(a^2+a+b/a)]$. For $a=\frac18, b=\frac78$: $(1+a)^2+b/a = \frac{81}{64}+7=\frac{529}{64}$, $\pi(1)=\frac{64}{529}$, $1+\frac78(\frac1{64}+\frac18+7)=\frac{3711}{512}$, $\etat=\frac{64}{529}\cdot\frac{3711}{512}=\frac{3711}{4232}$. For $a=\frac23, b=\frac13$: $(1+a)^2+b/a = \frac{25}{9}+\frac12=\frac{59}{18}$, $\pi(1)=\frac{18}{59}$, $1+\frac13(\frac49+\frac23+\frac12)=\frac{83}{54}$, $\etat=\frac{18}{59}\cdot\frac{83}{54}=\frac{83}{177}$.
    * $F_B$ ($\frac13\delta_{1/4}+\frac23\delta_{1/2}$): states $\{\frac14,\frac12,\frac34,1\}$. Transitions: $\pi(\frac14)=\frac13\pi(1)$; $\pi(\frac12)=\frac13\pi(\frac14)+\frac23(\pi(\frac34)+\pi(1))$; $\pi(\frac34)=\frac13\pi(\frac12)+\frac23\pi(\frac14)$; $\pi(1)=\frac13\pi(\frac34)+\frac23\pi(\frac12)$. Substituting $\pi=(7,25,13,21)/66$: $\frac13(21)=7$; $\frac13(7)+\frac23(34)=25$; $\frac13(25)+\frac23(7)=13$; $\frac13(13)+\frac23(25)=21$; sum $=66/66=1$. Truck opens from $1$ w.p. $1$ and from $\frac34$ w.p. $\frac23$, giving $\etat=\frac{21}{66}+\frac23\cdot\frac{13}{66}=\frac{89}{198}$.
  * *Optimal rates:* Every packing lower bound and asymptotic pairing construction for $F_A, G_A, F_B, G_B$ is exact: $\etas(F_A)=7/8$, $\etas(G_A)=7/8$, $\etas(F_B)=5/12$, $\etas(G_B)=5/12$.
  * *Corollary 6:* With equal means and equal $\etas$ within each pair, affine handling implies $\Delta h(F)=\Delta h(G)$ and $B(F)=B(G)$. With $a_{\mathrm t}=0$, $D^*(G_A)/D^*(F_A)=\Deta(F_A)/\Deta(G_A)=\frac{3/40}{1/529}=\frac{1587}{40}=39.675$ and $D^*(G_B)/D^*(F_B)=\Deta(F_B)/\Deta(G_B)=\frac{13/396}{37/708}=\frac{767}{1221}\approx 0.62817$.
* **Remark 7 (Why convexity arguments fail):** Checked; no issue. For $\sigma_1=(0.4,0.4)$, $\NF=1$, $W=1-0.8=0.2$. For $\sigma_2=(0.9,0.4)$, $\NF=2$, $W=2-1.3=0.7$. For $\frac12(\sigma_1+\sigma_2)=(0.65,0.4)$, $\NF=2$, $W=2-1.05=0.95 > \frac12(0.2+0.7)=0.45$.
* **Theorem 8, Corollary 9, and Remark 10 (Distribution-free class $\mathcal S_C$):** Checked; valid (subject to minor note F1).
  * *Three boxes in a truck:* Since $\operatorname{supp}(F)\subseteq [C/3,2C/3]$ and $F$ is atomless, $\P(V_1+V_2+V_3\le C)=\P(V_1=V_2=V_3=C/3)=0$.
  * *Markov chain $(W_k)$:* Transition kernel $k(w,y)=(1-w)+\mathbf 1\{y>1-w\}$ integrates to $\int_0^1 k(w,y)\,dy = (1-w)+w=1$. For $y\in(1/2,1)$ and all $w\in(0,1)$, if $w\le 1/2$ then $1-w\ge 1/2$; if $w>1/2$ then $y>1/2>1-w$ so $\mathbf 1\{y>1-w\}=1$. Thus $k(w,y)\ge 1/2$ for all $w\in(0,1)$ and $y\in(1/2,1)$, establishing Doeblin's condition on the minorising set $(1/2,1)$ with measure $\ge \frac12\operatorname{Leb}|_{(1/2,1)}$.
  * *Stationary density:* $g(y)=\frac{\cos(y-1/2)+\sin(y-1/2)}{2\sin(1/2)}$ is strictly positive on $[0,1]$, integrates to $1$, satisfies $g'(y)=\frac{-\sin(y-1/2)+\cos(y-1/2)}{2\sin(1/2)}=g(1-y)$, and $q=\int_0^1(1-w)g(w)\,dw = \int_0^1 u g'(u)\,du = [u g(u)]_0^1 - \int_0^1 g(u)\,du = g(1)-1 = \frac{\cos(1/2)+\sin(1/2)}{2\sin(1/2)}-1 = \frac{\cot(1/2)-1}{2} = g(0)$. Thus $\int_{1-y}^1 g(w)\,dw = g(y)-g(0) = g(y)-q$, verifying (3).
  * *Inversion to $\etat$:* By the martingale SLLN and Harris/Doeblin LLN, the number of boxes in the first $n$ completed trucks is $S_n = \sum_{k=1}^n(1+I_k) = n(1+q)+o(n)$ a.s., so $N_{\mathrm t}(X)/X \to 1/(1+q) = \frac{2}{1+\cot(1/2)} = \frac{2\sin(1/2)}{\sin(1/2)+\cos(1/2)}$.
  * *Utilisation:* Since $\mu=C/2$ by symmetry, $u_{\mathrm t} = \frac{\mu}{C\etat} = \frac{1}{2\etat} = \frac{1+\cot(1/2)}{4}$.
  * *Optimal rate:* The Dvoretzky–Kiefer–Wolfowitz bound $\P(\sup_u|\widehat F_X(u)-u|>\varepsilon_X)\le 2e^{-2X\varepsilon_X^2}=2X^{-2}$ for $\varepsilon_X=\sqrt{\log X/X}$ is exact by Massart's tight constant [7]. The greedy shift-pairing of sorted $A_{(k)}$ with $B_{(k+m_X)}$ leaves at most $2m_X = O(\sqrt{X\log X})$ boxes unpaired, proving $N_{\mathrm s}(X)/X \to 1/2$.

#### (B) Prose vs. Code and (C) Verification Record
* Checked: the Reproducibility paragraph in Section 6, the script `verify_bin_packing.py`, and the script output log agree completely; no issue.
* Specifically:
  * The script computes the exact Next-Fit stationary distributions $\pi$ and trip rates $\etat$ in `fractions.Fraction` via Gaussian elimination (`nf_rate`), matching all four distributions in Table 1 and the prose proof of Theorem 5.
  * The script computes the exact asymptotic optimal rates $\etas$ in `fractions.Fraction` by enumerating all vertices of the dual of the 2-item configuration LP (`opt_rate_exact`), and cross-checks them against `scipy.optimize.linprog(..., method="highs")` (`opt_rate`) to within $10^{-9}$ (actual residuals $0.0$ and $5.6\cdot 10^{-17}$).
  * The script checks the means, exact gaps $\Deta$, 4-decimal-place rounded gaps, convex-order relations $F_A\cx G_A$ and $F_B\cx G_B$ (via equal means and call-function dominance $\E[(t-V)_+]$ at all support points, which is necessary and sufficient for discrete distributions on finite support), and the exact threshold ratios $1587/40$ and $767/1221$.
  * The script checks the numerical approximations in Theorem 8 ($q\approx 0.41524$, $\etat\approx 0.70659$, $\Deta\approx 0.20659$, $u_{\mathrm t}\approx 0.7076$) and corroborates $\etat$ on $\mathcal S_1$ by simulating Next-Fit on $2\cdot 10^6$ i.i.d. draws from three continuous symmetric laws on $[1/3,2/3]$ (uniform, triangular, bimodal) with tolerance $2\cdot 10^{-3}$ (actual deviations $1.1\cdot 10^{-4}$, $2.7\cdot 10^{-4}$, $7.3\cdot 10^{-5}$).
  * As explicitly and honestly stated in the Reproducibility paragraph, the script does *not* verify the optimal-rate side ($\etas=1/2$) of Theorem 8 on $\mathcal S_C$, the utilisation formula derivation, or the integral equation (3) / Markov-chain algebra, which rest on the analytical proofs in the text.

#### (D) Numbers and Internal Statement Apparatus
* **Inventory (i) — Printed numbered statements, equations, and tables:**
  * Statements (single shared counter `theorem`):
    * **Lemma 1** (`\label{lem:rates}`, Section 2): Trip rates.
    * **Theorem 2** (`\label{thm:thr}`, Section 2): Threshold.
    * **Proposition 3** (`\label{prop:bounds}`, Section 3): Universal bounds.
    * **Proposition 4** (`\label{prop:num}`, Section 4): Convex order for handling difference.
    * **Theorem 5** (`\label{thm:cx}`, Section 4): Mean-preserving spreads $F_A, G_A, F_B, G_B$.
    * **Corollary 6** (`\label{cor:dir}`, Section 4): Threshold direction under spreads.
    * **Remark 7** (unlabelled, Section 4): Why convexity arguments fail.
    * **Theorem 8** (`\label{thm:class}`, Section 5): Constant rates on $\mathcal S_C$.
    * **Corollary 9** (`\label{cor:class}`, Section 5): Constant threshold on $\mathcal S_C$.
    * **Remark 10** (unlabelled, Section 5): A discontinuity at the degenerate endpoint.
  * Equations:
    * **(1)** (`\label{eq:nf}`, Section 2): Next-Fit subadditivity bounds.
    * **(2)** (`\label{eq:dstar}`, Section 2): Formula for $D^*$.
    * **(3)** (`\label{eq:stat}`, Section 5): Stationary density integral equation.
  * Tables:
    * **Table 1** (`\label{tab:rates}`, Section 4): Exact trip rates for $F_A, G_A, F_B, G_B$.
* **Inventory (ii) — Cross-references in the text:**
  * `Lemma~\ref{lem:rates}` $\to$ Lemma 1 (used in Proof of Theorem 2, Proof of Theorem 5).
  * `Theorem~\ref{thm:thr}` $\to$ Theorem 2 (used in Remark 10).
  * `Proposition~\ref{prop:bounds}` $\to$ Proposition 3 (used in Section 1).
  * `Proposition~\ref{prop:num}` $\to$ Proposition 4 (used in Section 1, Section 4, Corollary 6).
  * `Theorem~\ref{thm:cx}` $\to$ Theorem 5 (used in Section 1, Table 1 caption, Proof of Theorem 5, Section 6 twice).
  * `Corollary~\ref{cor:dir}` $\to$ Corollary 6 (used in Section 1, Section 6).
  * `Theorem~\ref{thm:class}` $\to$ Theorem 8 (used in Section 1 twice, Proof of Corollary 9, Proof of Theorem 8, Remark 10, Section 6 three times).
  * `Corollary~\ref{cor:class}` $\to$ Corollary 9 (used in Section 1, Section 6).
  * `Table~\ref{tab:rates}` $\to$ Table 1 (used in Theorem 5, Section 6).
  * `\eqref{eq:nf}` $\to$ (1) (used in Proof of Lemma 1).
  * `\eqref{eq:dstar}` / `Formula~\eqref{eq:dstar}` $\to$ (2) (used in Section 2, Proof of Proposition 3, Corollary 6, Proof of Corollary 9).
  * `\eqref{eq:stat}` / `Equation~\eqref{eq:stat}` $\to$ (3) (used in Proof of Theorem 8 twice, Section 6).
  * `Section~5` $\to$ Section 5 (used in Section 6).
* **Checks on apparatus and numbers:** Checked; every cross-reference resolves to the exact printed number and statement kind, no two statements share a number, no stale numbering survives, and every fraction and decimal in the abstract, body, and Table 1 matches exact re-computation and the script output.

#### (E) Prior Art, Citations, and Scope
* Checked: all ten bibliography items `[1]`–`[10]` (`Cof13`, `CSHY`, `Hof`, `Kar`, `Kin`, `Lue`, `Mas`, `MT`, `MS`, `SS`) are cited in the text, accurately attributed, and have no unused entries; the scope and positioning claims are balanced and accurate; no issue.

#### (F) Consistency and Presentation
* Checked: abstract, introduction, main body, and limitations are fully consistent in notation, hypotheses, and claims; no issue.

#### (G) Limits and Interpretation Gap
* Checked: Section 6 ("Limitations and open questions") and the Reproducibility paragraph clearly distinguish between the mathematical proofs (which establish all numbered results asymptotically) and the supporting script (which checks exact rational arithmetic for Table 1 and simulates Next-Fit on $\mathcal S_C$ solely as a numerical corroboration, not as proof); no issue.