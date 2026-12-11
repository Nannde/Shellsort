# Fixed linear closure credits do not certify the finite optimum

2026-10-28. Exact finite proof-class separation for the fundamental
acquisition model FS/TH. This does not refute an asymptotic linear
potential bound, the cumulative-count conjecture, or any Shellsort
schedule. It rules out repairing the N=12 exact-optimality proof merely
by assigning other fixed weights, even signed ones, to rough distances.

## LC1. Class of potentials

At N=12 let S be any closure reachable from {0} by true fundamental
acquisitions: g missing, 2g and3g held or >=12.
Consider ANY fixed real weights c_1,...,c_11 and

    Phi(S)=sum_(i notin S, 1<=i<=11)c_i.

A constant offset cancels and is immaterial. Allowing signed c_i includes
potential credits for nonsmooth distances; coefficients need not be
nonnegative. For each reachable transition S->T at gap g require

    Phi(S)-Phi(T)=sum_(i in T\S)c_i <= b_g.       (LC1)

For b_g=12-g this is a per-step scan lower certificate. It telescopes
from Phi({0})=sum c_i to Phi(complete)=0. For b_g=1 it is a per-step
pass-count certificate. No unreachable semigroup is needed here.

## LC2. An exact scan upper for EVERY such certificate

All rows in the following table are legal reachable transitions.
Let D=T\S. The multiplier is one in the first row, one half otherwise.

| Actually executed prefix | Next g | D | Scan price |
|---|---:|---|---:|
| 6,7,8,4,2,3 | 1 | {1} | 11 |
| 6,8,4,9,3 | 2 | {2,5} | 10 |
| 6,8,4,2,9 | 3 | {3,5,7} | 9 |
| empty | 8 | {8} | 4 |
| 6,9,10,5 | 3 | {3,8} | 9 |
| 6,7,8,4 | 2 | {2,9} | 10 |
| 8,4 | 6 | {6,10} | 6 |
| 6,8,9,3 | 4 | {4,7,10} | 8 |
| 10,5 | 6 | {6,11} | 6 |
| 7,8,10,5 | 4 | {4,9,11} | 8 |

Every distance 1,...,11 appears with total multiplier exactly one.
Multiplying LC1 by these nonnegative multipliers and adding therefore gives

    sum_i c_i <= 11+(10+9+4+9+10+6+8+6+8)/2=46.  (LC2)

Equality of the coordinate coverage matters: the argument works even
when the unknown weights c_i are negative.

The bound is attained. One feasible weight vector is

    c=(11,8,5,6,2,6,2,4,2,0,0),

whose sum is46. Its feasibility is verified on EVERY transition of
the complete 131-state reachable semigroup graph, using exact integers.
Thus the optimum for this fixed-linear-potential class is exactly46.

The actual minimum scan bill in this same fundamental model is51,
as independently computed by the acyclic Bellman and set-closure
Dijkstra routines. Consequently a fixed linear closure potential cannot
certify that exact minimum, even after arbitrary rough-distance
coefficients are added.

## LC3. Pass-count version and interpretation

For b_g=1 the corresponding exact linear-potential optimum is16/3,
while the actual minimum number of acquisitions is7. A feasible vector is

    (1,2/3,1/3,2/3,1/3,1,1/3,2/3,1/3,0,0).

A nonnegative dual combination with exact unit coverage is stored in
the audit. All fractions are checked without an optimization solver.

The dual combines transitions from DIFFERENT histories. This is
legitimate only because LC1 must hold at every reachable state for the
same coefficients. It is NOT one actual word of fractional cost46,
and does not construct a sorting schedule cheaper than51.

Nor does a finite gap46<51 prove an asymptotic separation. A fixed
linear potential could still certify a constant-factor or asymptotic
order bound. What fails is the proposed route to exact Pratt optimality
using only independent fixed credits attached to individual held
distances. State-dependent nonlinear credits or a chronological
matching argument are not excluded.

## LC4. Reproducibility

Run python verify_root_oct28_linear_closure_credit.py.
It enumerates all131 reachable states, reconstructs the listed actual
prefixes by independent set closure, checks944 total rational transition
inequalities across the two objectives, verifies both dual coordinate
equalities and primal-dual equality, and recomputes the actual minima7,51.
No floating-point optimizer is imported by the verifier.

Separate exploratory prefix-count searches found no cumulative-count
counter at N=12,18,24,30. Those are finite observations, not proof of
the all-size Hall injection or pass-count conjecture. They are not
needed for the exact LC2/LC3 proof-class conclusion.

