# Stochastic Bin Packing with Travel Costs — reproduction package

Source and verification package for the paper

> **Stochastic bin packing with travel costs: a distance threshold that spread does not determine** — Josh Bald, December 2026 (revision r7, 9 pp).

A mover loads boxes of random volume into trucks and drives each load a distance `D`. Tossing (Next-Fit) and stacking (optimal packing) have trip rates determined by the box-size distribution `F`. Whenever `Δη > 0` and `B > a_t Δη`, the policies switch at a critical distance `D*(F)`, affine in `1/Δη(F)`. The paper gives:

1. bounds on `Δη` that hold for every distribution, in terms of the mean and the largest box, and hence one-sided bounds on `D*`;
2. mean-preserving spreads in both directions under which `D*` moves — convex-order spread does not determine its direction — with both trip rates for each of four distributions computed exactly (gap `3/40 → 1/529` down, `13/396 → 37/708` up);
3. a class of atomless distributions symmetric about half the truck capacity and supported on the middle third on which the Next-Fit trip rate is the constant `2/(1+cot(1/2)) ≈ 0.7066`, the optimal rate is `1/2`, and `D*` is distribution-free.

## Layout

```
paper/stochastic_bin_packing.tex    manuscript (LaTeX source, revision r7)
paper/stochastic_bin_packing.pdf    compiled manuscript
code/verify_bin_packing.py          verification script
code/verify_output.txt              saved output of the script (ALL CHECKS PASSED)
reviews/                            four-family referee reports, rounds r1-r5, and REVIEW_TRIAGE.md
archive/v3/                         superseded September 2026 v3 note: text, driver, Lean 4 development, both v3 audits
LICENSE                             MIT licence (code)
LICENSE-CC-BY-4.0.txt               CC BY 4.0 licence (paper and text)
```

## Reproduce

```bash
cd code && python3 verify_bin_packing.py     # -> ALL CHECKS PASSED
cd paper && pdflatex stochastic_bin_packing.tex   # run 3x
```

The script prints the interpreter and library versions (Python 3.12, NumPy 2.4.3, SciPy 1.17.1 in the run reported in the paper) and whether assertions are enabled; run it without `-O`.

## What the script checks

`code/verify_bin_packing.py` checks, in exact rational arithmetic: the Next-Fit rates of the four distributions of Table 1 and the stationary vectors of their load chains; the configuration-LP optima (exact dual vertex enumeration for two-size laws, cross-checked by a floating-point LP to about `1e-17`); the two convex-order relations by the put-function test; the gap quotients; the closed-form decimals of Theorem 8 to the stated tolerances. The Next-Fit constant of Theorem 8 is corroborated by a simulation on raw volumes for three members of the class (2·10⁶ boxes each, seed 3, tolerance `1e-3` and five times the batch-means standard error). The paper's Reproducibility paragraph lists exactly what the script does not check: the optimal-rate identity of Theorem 8 (it never packs boxes), the closed forms and the stationary density, and the remaining numbered results. All numbered results are proved in the text; the script is a corroboration of the numbers only. There is no Lean formalisation of any result of this paper.

## Revision history

- **December 2026, revision r7** — current text. Rewritten paper, new verification script. Five concurrent full-remit review rounds by four independent review families (reports and dispositions in `reviews/`); no mathematical error was found after the corrections of rounds 1–4, and every number was re-derived independently. Editorial r7: title date "December 2026", AI-use statement in the house wording.
- **September 2026, v3** — superseded note and its materials are kept under `archive/v3/`: the v3 text and driver, a six-theorem Lean 4 development of the threshold algebra, and two independent audits. They document the earlier note only and are not part of the current paper.
