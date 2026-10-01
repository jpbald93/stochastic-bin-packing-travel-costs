# Stochastic Bin Packing with Travel Costs — reproduction package

Source and verification package for the note

> **Stochastic Bin Packing with Travel Costs: The Exact Policy Threshold and Why Convex-Order Monotonicity Fails** — Josh Bald, v3, September 2026.

The note gives the exact asymptotic distance threshold `D* = c / Δη` at which a mover should switch from *tossing* (fast handling, poor packing) to *stacking* (slow handling, good packing), and then shows that the natural **convex-order** conjecture — that `D*` is monotone in box-size variability — is **false**, with exact counterexamples in both directions. The obstruction is that convex order controls a distribution's *spread* but not its *tileability*.

## Layout

```
paper/stochastic_bin_packing.tex        manuscript (LaTeX)
paper/stochastic_bin_packing.pdf        compiled manuscript
code/verify_binpacking.py               verification driver (exact rational arithmetic)
code/verify_output.txt                  saved driver output
lean/ExpBinpacking.lean                 Lean 4 project root
lean/ExpBinpacking/Basic.lean           the six kernel-checked theorems
lean/ExpBinpacking/Check.lean           #print axioms audit
lean/gate.sh                            verification gate
lean/lakefile.toml, lake-manifest.json, lean-toolchain
reports/AUDIT_astra_stochastic_bin_packing_v3.md   independent audit (vendor A)
reports/AUDIT_fable_stochastic_bin_packing_v3.md   independent audit (vendor B)
```

## What the driver proves (and asserts)

`code/verify_binpacking.py` regenerates every numeral in the paper and **asserts every claimed sign**, so a reversed direction fails loudly rather than printing as true text. It covers:

1. the exact threshold algebra and the overhead coefficient `a_s/u_s − a_t/u_t`;
2. the direction `D* = c/Δη` (and that `D*` *increases* in `u_t`, hence falls when utilisation falls);
3. the non-convexity of Next-Fit/optimal waste, and the false prefix characterisation;
4. two **exact finite-sample** convex-order counterexamples (waste `4/5 → 11/20` down; `0 → 1/4` up);
5. the **exact both-ways asymptotic** computation under a declared fixed-`u_s` surrogate, via the exact Next-Fit load-state Markov chain (`D*`: `3 → 6` up; `18 → 15966/959` down);
6. the uniform-family numerics and the **tiling discontinuity** (bin count invariant for every `a>0`; only `a=0` differs);
7. the exponential solution and its true range (`E > V ⟺ λV > x*`, `x* ≈ 1.2564312`, root of `eˣ = 1+2x`);
8. the finite-`X` error decomposition (rounding `O(1/X)` vs stochastic `Θ(X^{-1/2})`).

## Evidence tiers

- **Kernel-checked (Lean 4):** the threshold algebra and the overhead identity — six theorems (`threshold_iff`, `phi_zero`, `phi_strictAnti`, `dstar_pos`, `dstar_antitone`, `overhead_identity`), standard axioms only (`propext`, `Classical.choice`, `Quot.sound`).
- **Exact rational computation:** the counterexamples, the Next-Fit rates, and the surrogate thresholds.
- **Monte Carlo (labelled in the paper):** the uniform-family table only.
- The probabilistic/convex-order content is **not** formalised; the paper says so explicitly.

## Reproduce

```bash
# driver (exact; asserts every sign)
cd code && python3 verify_binpacking.py        # -> RESULT: ALL ASSERTIONS PASS

# manuscript
cd paper && pdflatex stochastic_bin_packing.tex   # run 3×

# Lean gate (source-only repo: fetch the shared Mathlib cache first)
cd lean
mkdir -p .lake && ln -sfn /path/to/mathlib-checkout/.lake/packages .lake/packages  # or: lake exe cache get
export PATH="$HOME/.elan/bin:$PATH"
./gate.sh                                       # -> PASS (6 theorems, standard axioms only)
```

`scratch/Satisfiable.lean` gives, for every theorem with hypotheses, a Lean-checked example showing the hypotheses can all be met (compile with `lake env lean scratch/Satisfiable.lean`).

## Audit history

The note was refined through independent adversarial audits (different vendors, separate implementations, verification by code rather than recall):

- v1 → **MAJOR REVISION** (headline monotonicity stated backwards; central convexity lemma false).
- v2 → **MAJOR / MINOR REVISION** (two vendors; a mislabelled counterexample).
- v3 → **MINOR REVISION** (two vendors converging on the same two prose defects, since repaired): the exponential-example condition and a dropped `μ/V` factor in a proof parenthetical. Both auditors confirmed the repaired counterexamples and the exact `D*` computation independently.

Reports are in `reports/`.
