**Verdict: minor revision.** All proofs and numbers I re-derived are correct and the script and log support what the Reproducibility paragraph says they support. The remaining defects are presentational: an unshown computation, a slightly circular regularity step, fragile hard-coded references, and incomplete positioning of Theorem 8 against prior work.

**F1 (minor) — §4, proof of Theorem 5 ($F_B$ chain).** For $F_B$ the proof gives only the result: "The balance equations give $\pi=(7/66,25/66,13/66,21/66)$". For $F_A$, $G_A$ and $G_B$ the transitions and solution steps are printed.
- This leaves part of a "proved in the text" theorem resting on the script.
- I re-derived the values. The transitions are $\tfrac14\to\tfrac12/\tfrac34$, $\tfrac12\to\tfrac34/1$, $\tfrac34\to1$ or a new $\tfrac12$, and $1\to\tfrac14/\tfrac12$. These give $\pi(\tfrac14)=\tfrac13\pi(1)$ and $\pi(\tfrac12)=\tfrac13\pi(\tfrac14)+\tfrac23(\pi(\tfrac34)+\pi(1))$, which yield the printed vector.
- Fix: print the transition list and these two balance relations, as is done for the other three laws.

**F2 (minor) — §5, proof of Theorem 8 (continuous version of $g$).** The text says "$g$ denotes the continuous version … which exists because the right side of (3) is differentiable".
- For an a priori merely integrable stationary density, the right side is only absolutely continuous.
- It is differentiable everywhere only after one has replaced $g$ by that continuous right side.
- The argument closes, but the order of the steps is circular as written.
- Fix: state that any stationary density equals a.e. the right side of (3), which is continuous. Replace $g$ by it; then the right side is $C^1$, giving $g'(y)=g(1-y)$ everywhere.

**F3 (informational) — §5, Theorem 8 algebra.** Checked:
- the rank reduction, including the null event $U_i+U_j=1$ and the countable union;
- that three boxes fit only on a null event;
- the kernel $\kappa(w,y)=(1-w)+\mathbf 1\{y>1-w\}$;
- the Doeblin minorisation $\kappa\ge\tfrac12$ on $(\tfrac12,1)$;
- the solution of $g'(y)=g(1-y)$, which forces $\alpha=\beta$;
- the normalisation $2\alpha\sin\tfrac12=1$ and positivity of $g$;
- $q=g(0)=g(1)-1=(\cot\tfrac12-1)/2\approx0.41524$;
- $\eta_{\mathrm t}=1/(1+q)=2/(1+\cot\tfrac12)\approx0.70659$;
- utilisation $(1+\cot\tfrac12)/4\approx0.70762$;
- the DKW/Borel–Cantelli step with $2X^{-2}$;
- the count bound $4X\varepsilon_X+1\le m_X$, the shifted pairing and the $3m_X$ remainder.

No issue.

**F4 (informational) — §2–3.** Checked:
- the Next-Fit concatenation bound (1), including the edge case $c_0=n$;
- the Kingman hypotheses;
- the threshold algebra and the case analysis of Theorem 2;
- the equivalence $B>a_{\mathrm t}\Delta\eta\iff\Delta h>a_{\mathrm t}\eta_{\mathrm t}-a_{\mathrm s}\eta_{\mathrm s}$;
- Proposition 3: the adjacent-pair bound, the bound $\ell_k>C-w$, and the $D^*$ bound with $\max\{1,(C-w)/w\}$;
- Proposition 4.

No issue.

**F5 (informational) — §4 numbers.** Re-derived, all match Table 1 and the text:
- the $F_A$, $G_A$ and $G_B$ stationary vectors;
- $\eta_{\mathrm t}$ values $19/20$, $3711/4232$, $89/198$, $83/177$;
- gaps $3/40$, $1/529$, $13/396$, $37/708$, and the four means;
- the mass-splitting construction of the convex order;
- dual weights giving $7/8$, $7/8$, $5/12$, $5/12$;
- the packing constructions, including the eventual inequalities $Q\le L$, $H\ge\lceil Q/2\rceil$ and $Q\ge L$;
- ratios $1587/40\approx39.7$ and $767/1221\approx0.63$;
- the $\eta_{\mathrm s}$ examples after Proposition 4 ($1\to3/4$ and $1/2\to5/8$);
- the waste numbers $0.2$, $0.7$, $0.95$;
- the atomless scaling ($0.9\cdot5/4>1$, and convex order preserved via $x\mapsto\E\phi(Zx)$);
- irreducibility within two steps.

No issue.

**F6 (minor) — §4, Corollary 6 scope.** The statement concludes that no inequality "$F\le_{\mathrm{cx}}G\Rightarrow D^*(F)\le D^*(G)$" can hold, under the bare hypothesis $B>0$.
- The roots are genuine (positive) switch points only when $B>a_{\mathrm t}\max\Delta\eta$, which is stated only inside the proof.
- Fix: either add $B>a_{\mathrm t}\max\{\Delta\eta(F),\Delta\eta(G)\}$ to the statement, or say "formal threshold" in the "Hence" sentence as well.

**F7 (minor) — Reproducibility paragraph, hard-coded references.** "Remark~7" and "Remark~10" are typed by hand rather than produced by `\ref`, as is "Theorem 8" in the script.
- They currently resolve correctly, since Remark 7 is "Why convexity arguments fail" and Remark 10 is the degenerate endpoint.
- They will break under renumbering.
- Fix: label both remarks and use `\ref`.

**F8 (informational) — (B)/(C) script against prose.** Each described check is implemented:
- Next-Fit rates and stationary vectors are computed exactly.
- The configuration-LP value is found exactly by dual vertex enumeration. The dual polytope is bounded because the single-item patterns are included.
- A float LP cross-check is run; the logged differences are $\le5.6\cdot10^{-17}<10^{-9}$.
- The put-function test at the union of support points is sufficient, given equal means and piecewise linearity.
- Means, gaps, decimals and quotients are checked.
- The Theorem 8 decimals are checked at the stated tolerances.
- The simulation of three members of $\mathcal S_1$ is valid: the supports are $\subset[1/3,2/3]$, symmetric and atomless. The logged deviations of $1.1$, $2.7$ and $0.73\cdot10^{-4}$ match "below $2.8\cdot10^{-4}$".

The paragraph correctly says what the script does not check:
- the optimal side $\eta_{\mathrm s}=\tfrac12$ of Theorem 8;
- the identification of the LP value with $\eta_{\mathrm s}$;
- the Markov-chain closed forms;
- the convex ordering of the uniform family;
- the $39.7$/$0.63$ decimals;
- that the simulation tolerance does not certify the observed accuracy.

No overclaim found. One small point: the printed log does not record the software versions asserted in the paragraph. Fix: print them.

**F9 (informational) — (D) inventories.**
- (i) Statements: Lemma 1, Theorem 2, Proposition 3, Proposition 4, Theorem 5, Corollary 6, Remark 7, Theorem 8, Corollary 9, Remark 10 (shared counter); Table 1; equations (1) nf, (2) dstar, (3) stat.
- (ii) References: every `\ref` and `\eqref` resolves to a statement of the stated kind; "Section 2" and "Section 4" are correct.
- No number is duplicated and no earlier layout survives.

The descriptions of each statement agree across the abstract, introduction, body, Reproducibility and Limitations.

**F10 (minor) — (E) positioning of Theorem 8.** The paper claims a distribution-free Next-Fit rate on $\mathcal S_C$ but does not say whether this rate is known.
- It does not say whether the rank-reduction observation is new relative to existing analyses of Next-Fit under non-uniform laws, for example the general-distribution analysis in [Hof] or work in the [Cof13] survey.
- Fix: add one sentence positioning Theorem 8 against those analyses, or state novelty modestly.

Citation metadata for [1]–[10] matches the standard references. On the $O(\sqrt n)$ attribution to [Lue]: the result is usually also credited to earlier work. Consider citing that work too.

**F11 (informational) — (F) consistency.** Checked: abstract against body, including (iii) $\approx0.7066$, the gap values and the affine-in-$1/\Delta\eta$ claim. Every reference is cited and every citation appears in the bibliography. Checked notation and typos.

No issue beyond F6.

**F12 (informational) — (G) proved versus computed.** The paper states plainly that all numbered results are proved in the text and that the script and simulation only corroborate. The simulation is not used as evidence for any theorem.

Apart from F1, where the $F_B$ derivation is not shown and so relies implicitly on the script, there is no issue.