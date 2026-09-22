# Stochastic Bin Packing v3 — adversarial audit

## Verdict

**REVISION REQUIRED (major revision as submitted, but the core negative result survives).** The repaired finite-sample counterexamples and both asymptotic fixed-stacking-utilisation counterexamples are correct. I independently reproduced their exact values and signs. The ceiling-convexity, zero-spread, and finite-X repairs are also sound. However, v3 contains **two definite mathematical errors**: the exponential crossing condition is wrong, and the overhead-dependent rewrite in the monotonicity proof drops a factor and reverses the verbal derivative sign. The driver's blanket claim to check every sign is demonstrably false: it passes despite these errors.

A separate model-label clarification is needed: the ceiling-defined trip count is a surrogate, not the actual finite-sample Next-Fit count. This does not invalidate the asymptotic algebra or the explicitly labelled fixed-u_s counterexamples.

**Independent evidence:** `Math Audit/reports/astra_v3_independent.py` and `astra_v3_independent_output.txt`. My script does not import the author's driver. It uses exact fractions, separately constructed integer-load Markov chains and Gaussian elimination, exact coupled packing decisions, NumPy-generated samples, and 60-digit mpmath quadrature/root finding. The author's driver was also rerun separately; its output matches the saved output exactly and says ALL ASSERTIONS PASS.

## Claim-by-claim (own computation)

### 1. Finite-sample both-ways counterexamples — PASS

Capacity is one; each ordered pair under each G has probability 1/4.

| Distribution | Ordered pair | Next-Fit bins | Waste |
|---|---|---:|---:|
| G1 | (2/5, 2/5) | 1 | 1/5 |
| G1 | (2/5, 4/5) | 2 | 4/5 |
| G1 | (4/5, 2/5) | 2 | 4/5 |
| G1 | (4/5, 4/5) | 2 | 2/5 |
| G2 | (3/10, 3/10) | 1 | 2/5 |
| G2 | (3/10, 7/10) | 1 | 0 |
| G2 | (7/10, 3/10) | 1 | 0 |
| G2 | (7/10, 7/10) | 2 | 3/5 |

Thus E_G1 W = 11/20 < 4/5 = E_delta(3/5) W, and E_G2 W = 1/4 > 0 = E_delta(1/2) W. Their means are respectively 3/5 and 1/2. In each case the deterministic law is the point mass at the mean, so Jensen proves F <=cx G for every convex test function. **Both signs now agree with the manuscript.**

### 2. Exact asymptotic Next-Fit rates and thresholds — PASS

I constructed the Markov chain of the current open-bin load after each item. For incoming x, transition from load l is to l+x if l+x <= 1, otherwise to x with overflow reward one. The long-run bins-per-item rate is stationary mean overflow reward; the initial/final-bin adjustment is O(1/n). All chains here have a single recurrent class; the deterministic two-state chain is periodic, but its time-average rate is still well defined.

For G1, states (2/5,4/5) have transition matrix [[0,1],[1/2,1/2]], stationary vector (1/3,2/3), and overflow rewards (1/2,1). Hence eta_t=5/6.

For G3, states are j/10, j=1,...,10. Incoming item is 1/10 or 7/10 with probability 1/2. My independently solved stationary vector is

    (32,16,8,4,2,1,416,224,120,64) / 887.

The overflow rewards are

    (0,0,0,1/2,1/2,1/2,1/2,1/2,1/2,1).

Their dot product is 895/1774. The full substitution with u_s=9/10 gives:

| Law | mu | eta_t | u_t | Delta_eta | D* |
|---|---:|---:|---:|---:|---:|
| delta(3/5) | 3/5 | 1 | 3/5 | 1/3 | 3 |
| G1 | 3/5 | 5/6 | 18/25 | 1/6 | 6 |
| delta(2/5) | 2/5 | 1/2 | 4/5 | 1/18 | 18 |
| G3 | 2/5 | 895/1774 | 3548/4475 | 959/15966 | 15966/959 = 16.6485922836 |

All four utilisations are strictly below 9/10. Thus the first threshold **increases**, 3 -> 6, and the second **decreases**, 18 -> 16.6485922836. Convex order in the second pair again follows from Jensen at mean 2/5. This is a valid negative result **under the explicitly stated fixed-u_s surrogate**, not an assertion about feasible near-optimal stacking for those atomic distributions.

### 3. Nonconvex waste and false prefix characterisation — PASS

Exact arithmetic gives W(2/5,2/5)=1/5, W(9/10,2/5)=7/10, and W(13/20,2/5)=19/20 > 9/20, the mean of the endpoint values. With two boxes these bin counts also equal the optimal counts, so the optimal-waste claim is covered. Next-Fit uses three bins for (3/5,3/5,3/5), whereas ceil(9/5)=2 satisfies the claimed total/prefix-volume bound.

### 4. Ceiling is not convex — PASS

The manuscript explicitly states that ceil(S/V) is not convex and must not be used for the convex-order inference. My check gives ceil(4/5)=1, ceil(13/10)=2, and ceil(21/20)=2 > 3/2. I found no later use of ceiling convexity. The affine total-volume function has equal expectations under equal-mean laws; it supplies no waste monotonicity.

### 5. Uniform tiling discontinuity — PASS

For 0<a<1/20, any three items fit since 3(1/4+a)<1, any five exceed capacity since 5(1/4-a)>1, and four fit exactly when their Z-sum is nonpositive. Induction over the sequence proves identical Next-Fit decisions for any two positive a in this interval under the same Z sequence.

I coupled 200,000 independent pseudo-uniform Z values on a 52-bit grid and used **integer arithmetic** for the packing comparisons, avoiding floating-point boundary artefacts. At a=0.049, 0.01, 0.001, and 0.00001 the entire sequence of new-bin indices was identical: **57,851 bins**. At a=0 there were **50,000 bins**. The corresponding positive-a zero-spread utilisation estimate is approximately 0.86429, not one.

The pathwise argument, rather than the simulation alone, is the decisive point. A positive density of three-item bins can also be justified directly: conditional on the first item's Z, the next three Z values all exceeding 1/3 forces the fourth item not to fit, an event of probability 1/27. Thus the positive-a limiting regime cannot secretly have all bins of size four.

For a separate common-random-number simulation with 500,000 items, I obtained:

| a | u_t | normalised D* = u_t/(1-u_t) |
|---|---:|---:|
| 0.15 | 0.859925 | 6.1390 |
| 0.20 | 0.846771 | 5.5262 |
| 0.25 | 0.837373 | 5.1490 |

These agree with the stated qualitative numerical direction. The author's seeded table reproduces exactly. Its u_s=1 and normalisation are explicitly labelled as idealised; I do not treat them as claims within the strict u_s<1 physical model.

### 6. Exponential solution — formula PASS, crossing condition FAIL

Integrating the displayed equation gives

    E exp(-lambda V) = [1-(1+lambda V)exp(-lambda V)] / lambda,

hence E=(exp(lambda V)-1-lambda V)/lambda. I checked this against numerical integration at 60-digit precision. For V=1:

| lambda | E | E > V? |
|---|---:|---|
| 0.5 | 0.297442541400256 | no |
| 1 | 0.718281828459045 | no |
| 2 | 2.194528049465325 | yes |
| 3 | 5.361845641062556 | yes |

But lines 330–332 state an incorrect inequality, direction, and scaling. Let t=lambda V>0. The correct equivalences are

    E>V iff exp(t)>1+2t iff t>t*,
    t*=1.2564312086261696769827376166092163....

With the manuscript's rho=lambda V/2 this becomes

    E>V iff exp(2rho)>1+4rho iff rho>0.62821560431308483849....

The printed condition rho>exp(2rho)-1 is impossible for positive rho, since exp(2rho)-1>2rho>rho. The subsequent rho<1.2564 condition is also false: lambda=1,V=1 satisfies it but E<V, while lambda=3,V=1 violates it but E>V. The brief's requested condition is therefore not something an audit can confirm; it is mathematically false. **The 'can exceed, not always' repair succeeds, but the new range statement does not.**

### 7. Finite-X stochastic scale — PASS

For volumes 1/5 and 3/5, equiprobable, capacity one, u=4/5, and n divisible by four, S_n=n/5+2K/5 with K~Bin(n,1/2). Consequently the ceiling surrogate satisfies

    N=n/4+ceil(K/2).

For n>=2, write ceil(K/2)=K/2+I{K odd}/2. The parity indicator has mean 1/2 and variance 1/4, and Cov(K,I{K odd})=0. Therefore, exactly,

    E N=n/2+1/4,
    Var(N)=(n+1)/16,
    sd(N/n)=sqrt(n+1)/(4n)=Theta(n^(-1/2)).

I verified the moments by independent Fraction-based binomial summation at n=4,100,400. The standard deviations at n=100,400,1600,6400 are 0.0251246891, 0.0125156152, 0.00625195282, and 0.00312524413. Their successive ratios approach two. Separately, 0<=ceil(S/(uV))/n-S/(nuV)<1/n. The manuscript correctly separates these two errors. Interpret its stochastic order as an SD/probabilistic scale, not a pathwise almost-sure O(n^(-1/2)) claim.

### 8. Main asymptotic threshold and overhead coefficient — PASS

For k=7200/v, subtraction cancels the common last-return correction exactly:

    (T_s-T_t)/X = kD(N_s-N_t)/X + Delta_h + (a_s N_s-a_t N_t)/X.

With N_m/X -> eta_m, the limit is phi(D)=-kD Delta_eta+b, where

    b=Delta_h+eta_s a_s-eta_t a_t
     =Delta_h+(mu/V)(a_s/u_s-a_t/u_t).

Thus D*=b/(k Delta_eta), and phi(D)<0 iff D>D*. The displayed theorem and overhead identity are correct. The tie remark correctly distinguishes equality of limiting rates from strict asymptotic preference. If b<0, stacking strictly wins at every D>=0; if b=0, there is a tie at D=0 and stacking strictly wins for D>0. The remark's 'dominates' is correct as weak dominance; spelling out the zero-distance tie would improve precision.

### 9. Monotonicity with overheads — conclusion salvageable, printed proof FAIL

For fixed positive c, c/Delta_eta is antitone, as stated and formalised. For varying u_t with nonzero a_t, c is not constant. Put q=mu/V, d=Delta_eta=q(1/u_t-1/u_s), and C=Delta_h+eta_s(a_s-a_t). The **correct** rewrite is

    D*=(v/7200)[C/d-a_t]
      =(v/7200)[C/{q(1/u_t-1/u_s)}-a_t].

Line 163 omits q from the denominator. This is not a harmless rearrangement. At the driver's own Part 1 parameters mu=1/2, V=1, u_s=4/5, u_t=2/3, Delta_h=1, a_s=1/2, a_t=1/3, v/7200=1:

    original/correct D* = 17/2,
    line-163 rewrite   = 49/12.

Line 164 also says the expression 'decreases in u_t'. It instead **increases** in u_t on the positive-numerator region. Indeed b=C-a_t d>0 with a_t>=0 implies C>0, and

    dD*/du_t = (v/7200) C q / (u_t^2 d^2) > 0.

Therefore the proposition's intended conclusion remains correct: lowering u_t lowers D*. My exact checks with the same other parameters give D*=47/18,149/30,17/2 at u_t=1/2,3/5,2/3, respectively, all with positive b. The proof must be corrected; the theorem's intended direction need not be abandoned.

## Are the v2 defects repaired?

| v2 defect | v3 status |
|---|---|
| Mislabelled second finite-sample example | **Repaired.** Replacement G2 gives a genuine increase, 0 -> 1/4. |
| Missing/incorrect asymptotic both-ways support | **Repaired under the stated fixed-u_s surrogate.** Independently confirmed both chains and thresholds. |
| Claim that ceil(S/V) is convex | **Repaired.** Explicit correct counterexample and prohibition. |
| D* diverges as uniform spread tends to zero | **Repaired.** Positive-spread decision invariance and discontinuous endpoint are correct. |
| Unqualified exponential E>V | **Partly repaired.** Correct 'can exceed' wording and examples, but a false crossing condition was introduced/retained. |
| Stochastic finite-X error called O(1/X) | **Repaired.** Rounding and stochastic fluctuations are separated correctly. |

## Any NEW errors

### Definite mathematical errors

1. **Exponential crossing: lines 330–332.** Correct the inequality, direction, and factor of two as derived above.
2. **Overhead-dependent monotonicity proof: lines 163–165.** Restore mu/V in the denominator and replace 'decreases in u_t' with 'increases in u_t' (or 'decreases when u_t decreases').

### Demonstrable verification/claim mismatch

Appendix A, lines 370–371, says the program 'asserts every claimed sign', and line 164 says the overhead rewrite is checked exactly. Neither is true. Part 2 merely checks a hard-coded decreasing list of c/d values; it does not evaluate the overhead-dependent rewrite or variation in u_t. Part 7 finds the root of exp(x)=1+2x but labels it rho without relating x to the paper's rho=lambda V/2, and it never tests the stated E>V equivalence. Hence both mathematical errors coexist with ALL ASSERTIONS PASS. The saved output itself is reproducible; the **coverage claim**, not successful execution, is defective.

### Model-label clarification (not a disproof of the asymptotic result)

Lines 100–105 define N_m(X)=ceil(S_X/(u_m V)) and then say tossing corresponds to Next-Fit. These are not identical finite-sample models. A one-box G1 realisation of size 4/5, with its exact asymptotic Next-Fit utilisation 18/25, has actual Next-Fit count one but ceiling count ceil((4/5)/(18/25))=ceil(10/9)=two. I checked this exactly.

Explicitly label the ceiling count as a utilisation surrogate. Alternatively state the threshold theorem for any actual counts with N_m(X)/X -> eta_m and show that the ceiling model is one example. The exact Next-Fit chains supply the required limiting tossing rates in the counterexamples. Keep the finite-X rounding statement attached to the ceiling model; it is not a universal pathwise error bound for actual Next-Fit.

The fixed-u_s counterexamples are already honestly labelled as surrogates. In particular, delta(3/5) cannot physically achieve u_s=9/10 in unit bins, but that is **not** a new counterexample to the proposition because the proposition explicitly idealises stacking. Preserve that qualification wherever summarising the result.

## Lean gate + label honesty

Read `lean/ExpBinpacking/Basic.lean` and `Check.lean` in full. Installed the requested local packages symlink and ran the specified gate. It returned:

    PASS (6 theorems, standard axioms only)

Also directly ran `lake env lean ExpBinpacking/Check.lean`; each of the following six reports exactly `[propext, Classical.choice, Quot.sound]`:

- `threshold_iff`: phi(D)<0 iff b/(k Delta_eta)<D, assuming k>0 and Delta_eta>0.
- `phi_zero`: substitution of b/(k Delta_eta) gives zero, assuming nonzero denominator factors.
- `phi_strictAnti`: phi strictly decreases in D for positive k and Delta_eta.
- `dstar_pos`: c/Delta_eta>0 for positive c and Delta_eta.
- `dstar_antitone`: c/deG<=c/deF for positive fixed c and 0<deF<=deG.
- `overhead_identity`: the displayed division-by-utilisation identity, with V,u_s,u_t nonzero.

These statements match the abstract/appendix's **algebra-only formalisation scope**. No sorry/admit/custom axiom/native_decide was found. The Lean development does not formalise the strong law, load-state stationary distributions, convex-order assertions, exponential discussion, or the erroneous overhead-dependent rewrite. Thus the gate does not certify those passages, and the abstract does not claim that it does.

A second, additional run after `lake clean` did **not** complete: the command was run with a 180-second tool limit and ultimately reported SIGKILL without a gate verdict or diagnostic output. I therefore certify the successful requested gate run and direct six-theorem axiom reports above, **not** a successful fresh post-clean rebuild. The gate script itself invokes `lake build`, not a cleaning command, so 'requires a clean build' should not be read as an implemented automatic clean step. The failed additional run is an environmental/reproduction limitation, not evidence that a Lean statement is false. Because the additional `lake clean` may remove generated build products, the next local gate invocation can require rebuilding them; manuscript and Lean source files were not edited.

## What is sound

- The limiting cost subtraction, main threshold formula, division-by-utilisation overhead coefficient, and tie interpretation.
- Fixed-c antitonicity and the intended physical direction of change, once its overhead proof is repaired.
- The exact finite-sample both-ways convex-order counterexamples.
- The independently confirmed exact asymptotic both-ways counterexamples under the fixed-stacking-utilisation surrogate.
- Waste nonconvexity, ceiling nonconvexity, and rejection of the false prefix characterisation.
- The positive-spread tiling invariance and failure of the claimed zero-spread divergence.
- The exponential algebraic solution and the distinction between 'can' and 'always' exceeding capacity.
- The corrected separation of O(1/n) rounding from Theta(n^(-1/2)) stochastic SD.
- All six Lean algebra statements and the scope limitation distinguishing formalised algebra from unformalised probability.

## Recommended repairs (if any)

1. Replace the exponential range statement by `t=lambda V`, `E>V iff t>1.256431208626...`; or retain rho=lambda V/2 and use `rho>0.628215604313...`.
2. Replace the overhead rewrite by `(v/7200)[(Delta_h+eta_s(a_s-a_t))/Delta_eta-a_t]`; correct its u_t derivative direction and give the short positive-C argument above.
3. Add executable checks of **these actual identities and equivalences**. Test the overhead rewrite with mu/V != 1 and at least two positive-numerator u_t values; test the exponential condition on both sides of the correctly scaled root, including lambda=1 and 3 at V=1.
4. Replace 'asserts every claimed sign' with a precise coverage statement unless coverage is actually expanded. Do not describe hard-coded example ordering as an exact check of the overhead formula.
5. Clarify the distinction between ceiling-surrogate trip counts and actual Next-Fit counts; retain the fixed-u_s qualifier in summaries of the asymptotic negative result.
6. Optional precision: say explicitly that b=0 gives a zero-distance tie, and describe stochastic order as SD/CLT-scale rather than an almost-sure rate.

**Bottom line:** v3 successfully fixes the central v2 counterexample/sign failure. Its principal negative result is now supported by exact independent computations. It is not yet mathematically clean, because the exponential range and the overhead proof still contain concrete, reproducible errors that the supplied driver fails to detect.
