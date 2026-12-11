# A remaining joint-height gap after token and physical nesting

Independent continuation of the marked merge-flow work. No shared-main-text edits. All constants below are exact rationals; a diagnostic LP found the witness, but the theorem is established by its explicit feasible table and a separate exhaustive integer audit.

## 1. A real short prefix and stronger-than-pairwise factors

Take D=10 and complete the legal descending prefix Q=(8,7,6) on the globally sorted input. Tokens stay at their original positions; the exact history P consists of arcs i->j with j-i in {6,7,8}. Its next gap is h=q=3, with chains
\[
 C_0=(0,3,6,9),\qquad C_1=(1,4,7),\qquad C_2=(2,5,8).
\]
The gap-6 prefix forces both lists in every chain increasing. Use the following compatible merge-order labels:

| chain | label | order | reward |
|---|---:|---|---:|
| C0 | 0 | (0,6,3,9) | 1 |
| C0 | 1 | (0,3,6,9) | 0 |
| C0 | 2 | (0,3,9,6) | 1 |
| C0 | 3 | (3,0,6,9) | 1 |
| C0 | 4 | (3,0,9,6) | 2 |
| C0 | 5 | (3,9,0,6) | 3 |
| C1 | 0 | (1,7,4) | 1 |
| C1 | 1 | (1,4,7) | 0 |
| C1 | 2 | (4,1,7) | 1 |
| C2 | 0 | (2,8,5) | 1 |
| C2 | 1 | (2,5,8) | 0 |
| C2 | 2 | (5,2,8) | 1 |

At each threshold t we use a **full joint distribution** on all three local orders and all three cut lengths. Thus its pair factors are projections of a genuine global distribution at that threshold, a stronger premise than the §125 pair-consistency relaxation. The one-chain whole-order marginal is shared across every threshold, which is also stronger than merely sharing base edge marginals.

Every positive row in the table below has cardinality sum k=t; its token low set is the union of the first kC tokens of each local order. Its physical low set is the union of the first kC physical positions of each chain. All fixed P downclosure relations and all preserved postphysical differences in S+=<3,6,7,8> are satisfied. Moreover P together with each row's complete local orders is acyclic. Each row therefore extends to a genuine actual assignment with that threshold cut. Consequently every valid arithmetic/spectral postheight constraint holds on the row, and hence on its mixture; no omitted cycle cut or per-threshold global-distribution defect is used.

## 2. Exact feasible witness

The weight column below is the numerator over the common denominator 10. Local labels refer to the table above; cuts are (k0,k1,k2). The full JSON also records every low token set and physical low set.

| t | order labels | cut lengths | weight / 10 | Hamming |
|---:|---|---|---:|---:|
| 1 | (0, 0, 0) | (0, 0, 1) | 2 | 2 |
| 1 | (2, 2, 0) | (0, 0, 1) | 2 | 2 |
| 1 | (3, 0, 0) | (0, 0, 1) | 1 | 2 |
| 1 | (3, 0, 2) | (0, 1, 0) | 3 | 2 |
| 1 | (4, 2, 0) | (0, 1, 0) | 1 | 2 |
| 1 | (4, 2, 2) | (0, 0, 1) | 1 | 2 |
| 2 | (0, 0, 2) | (0, 0, 2) | 2 | 4 |
| 2 | (2, 0, 0) | (0, 1, 1) | 2 | 2 |
| 2 | (3, 0, 2) | (0, 0, 2) | 2 | 4 |
| 2 | (3, 2, 0) | (2, 0, 0) | 2 | 2 |
| 2 | (4, 2, 0) | (0, 2, 0) | 2 | 2 |
| 3 | (0, 0, 0) | (3, 0, 0) | 2 | 4 |
| 3 | (2, 0, 2) | (0, 1, 2) | 2 | 2 |
| 3 | (3, 2, 0) | (0, 2, 1) | 2 | 2 |
| 3 | (3, 2, 0) | (3, 0, 0) | 2 | 4 |
| 3 | (4, 0, 2) | (0, 1, 2) | 2 | 2 |
| 4 | (0, 0, 0) | (3, 1, 0) | 2 | 2 |
| 4 | (2, 0, 0) | (1, 3, 0) | 2 | 4 |
| 4 | (3, 0, 0) | (3, 0, 1) | 2 | 2 |
| 4 | (3, 2, 2) | (0, 2, 2) | 2 | 4 |
| 4 | (4, 2, 2) | (0, 2, 2) | 2 | 4 |
| 5 | (0, 0, 2) | (1, 1, 3) | 2 | 4 |
| 5 | (2, 0, 0) | (1, 3, 1) | 2 | 2 |
| 5 | (3, 0, 2) | (3, 0, 2) | 2 | 4 |
| 5 | (3, 2, 0) | (3, 2, 0) | 2 | 2 |
| 5 | (4, 2, 0) | (2, 3, 0) | 2 | 2 |
| 6 | (0, 0, 2) | (1, 3, 2) | 2 | 2 |
| 6 | (2, 2, 0) | (1, 2, 3) | 2 | 2 |
| 6 | (3, 0, 0) | (4, 1, 1) | 2 | 4 |
| 6 | (3, 2, 2) | (3, 3, 0) | 2 | 4 |
| 6 | (4, 0, 0) | (4, 1, 1) | 2 | 4 |
| 7 | (0, 0, 0) | (1, 3, 3) | 2 | 4 |
| 7 | (2, 2, 2) | (1, 3, 3) | 2 | 4 |
| 7 | (3, 0, 0) | (3, 1, 3) | 2 | 2 |
| 7 | (3, 0, 2) | (4, 1, 2) | 2 | 2 |
| 7 | (4, 2, 0) | (4, 2, 1) | 2 | 2 |
| 8 | (0, 2, 2) | (4, 2, 2) | 2 | 2 |
| 8 | (2, 2, 0) | (4, 3, 1) | 2 | 2 |
| 8 | (3, 0, 0) | (4, 1, 3) | 4 | 4 |
| 8 | (4, 0, 2) | (2, 3, 3) | 2 | 2 |
| 9 | (0, 2, 0) | (4, 2, 3) | 2 | 2 |
| 9 | (2, 0, 0) | (4, 3, 2) | 2 | 2 |
| 9 | (3, 0, 2) | (4, 3, 2) | 2 | 2 |
| 9 | (3, 2, 0) | (4, 2, 3) | 2 | 2 |
| 9 | (4, 0, 2) | (4, 2, 3) | 2 | 2 |

The shared one-chain order marginals are
\[
 C_0:\ (p_0,p_2,p_3,p_4)=(1/5,1/5,2/5,1/5),
 \qquad C_1:\ (p_0,p_2)=(3/5,2/5),
 \qquad C_2:\ (p_0,p_2)=(3/5,2/5).
\]
All other labels have probability zero. Their reward is therefore
\[
 R=(1/5+1/5+2/5+2/5)+1+1=16/5.
\]
Exact computation from the table gives
\[
 (H_1,\ldots,H_9)
 =(2,14/5,14/5,16/5,14/5,16/5,14/5,14/5,2),
 \quad\sum_tH_t=122/5.
\]
Thus the fully histogram-linked objective is
\[
 \boxed{R+2\sum_tH_t=16/5+244/5=52.}
 \tag{C1}
\]
The expected low-membership vectors of named tokens and of postphysical positions are both coordinatewise nondecreasing in t. This is exact rationally checked by the standalone verifier. Every threshold's height moments are mixtures of rank-one matrices, with total height t pointwise. The full histograms are their true integer-height distributions and exactly satisfy the physical-boundary histogram equations. All PSD and fixed total-second-moment conditions follow without numerical eigenvalue tests.

This proves a feasible lower bound 52 on the strengthened relaxation. No assertion that 52 is its exact optimum is required.

## 3. Actual joint maximum 51

The real prefix poset P has exactly 106,290 total extensions. The standalone verifier enumerates every one using a recursive topological-order algorithm on P itself. For each extension it assigns token ranks, executes the complete gap-3 sort, computes its exact inversion reward, and computes the postfootrule. The largest R+2F is exactly 51.

One actual attainer is initial ranks by token
\[
 x=(2,3,1,5,9,0,7,8,4,6).
\]
It is fixed by gaps 8,7,6, as P requires; next gap 3 has reward 3, and the postfootrule is 24, so its joint value is 51. An independently produced attainer is (2,5,1,4,9,0,3,8,7,6), also with reward 3 and postfootrule 24.

The exact reward-conditioned footrule maxima are:

| actual reward R | maximum postfootrule | number of compatible inputs |
|---:|---:|---:|
| 0 | 24 | 3621 |
| 1 | 24 | 21847 |
| 2 | 24 | 42949 |
| 3 | 24 | 31195 |
| 4 | 22 | 6030 |
| 5 | 22 | 648 |

Thus the true Pareto frontier is (R,F)=(3,24),(5,22). The finite certificate compresses to R<=5, F<=24, and R>=4 implies F<=22, yielding max R+2F=51. The first bound also follows immediately from local chain rewards 3,1,1. The other two are exact finite statements checked over all extensions; no unsupported size-independent deduction is claimed.

The exact finite enumeration is a certificate of this small counterexample, not an asymptotic solver claim. Since the rational witness has value 52, no mixture of globally consistent actual assignments can produce all its transition/terminal data. Thus singleton expected token nesting plus singleton expected physical nesting plus full histograms does not close the common-order gap.

## 4. A precise Hall obstruction: height distributions themselves are not nested

At t=1 the witness's complete height vector is supported on
\[
 (0,0,1),\ (0,1,0),
\]
with total probability 1. A genuine threshold-to-threshold allocation path can only increase one coordinate by one. Their possible successors at t=2, among the witness's supported states, are
\[
 (0,0,2),\ (0,1,1),\ (0,2,0).
\]
These states have total probability only 4/5. The remaining t=2 probability 1/5 is at (2,0,0), which cannot be reached in one rank step from any t=1 state. This is an exact Hall inequality violation 1>4/5, so there is not even a common nested path distribution for the *joint heights*, despite nesting of every separate physical occupancy marginal.

A valid strengthening is adjacent-threshold flow on complete height vectors, allowed to increase one coordinate by one. For fixed h its cardinality-layer grids have polynomial size O(D^(h-1)), but for growing h this is precisely a high-dimensional coupling cost. Such a lift may reject the witness without resolving the further issue of sharing one common routing-order law.

The witness does not satisfy all pair-token nesting: e.g. Pr(tokens1,2 both low) drops from 3/5 at t=3 to 2/5 at t=4. Therefore this note's no-go concerns **singleton** token and physical expected nesting. It does not claim a gap after all both-low/both-high pair constraints, nor after a complete joint-height transport lift.

## 5. Files and exact verification

The explicit rational witness is scratch-agent-combined-nesting-gap-D10-61.json. The independent standard-library verifier is verify_agent_combined_nesting_gap_61.py. It checks all 45 rows, shared order laws, token and physical singleton nesting, pre/post downclosure, rowwise global-cycle acyclicity, full histogram identities, reward and Hamming objectives, and independently enumerates all 106,290 actual prefix-compatible assignments.

The source diagnostic LP is scratch-agent-multichain-nesting-diagnostic-61.py and uses SciPy; it is not needed to verify the saved counterexample. The entire feasible witness and true finite maximum are checked without an LP or SDP optimizer.
