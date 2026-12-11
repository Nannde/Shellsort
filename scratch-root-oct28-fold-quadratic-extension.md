# Exact optimization over every single prepended gap

2026-10-28. Analytic one-step construction rule for the actual two-sorted
fold model. It handles arbitrarily large integer budgets without scanning
all possible gaps. It does NOT prove greedy global optimality or solve
the unrestricted Shellsort objective.

## QE1. Keep the whole suffix's periodic geometry

Fix a decreasing odd suffix u ending1, with leading gap p. For 0<=s<p,
write

    a_s=A_u(s), P_s=max_(0<=t<=s)a_t,
    Z_s=max{t<=s:a_t=P_s}, V=P_(p-1), Z=Z_(p-1).

The exact affine-period identity is A_u(ap+s)=a+a_s for a>=0.
Consider a new odd gap q=2r+1>p, and write r=ap+s,0<=s<p.
For a>=1, the largest value in the previous complete periods is a-1+V;
in the current partial period it is a+P_s. Thus the central maximum H
and its LAST location z are jointly given by

    c_s=max(P_s,V-1), H=a+c_s,
    z=ap+z_s,
    z_s=Z_s if P_s>=V-1, otherwise Z-p.                (QE1)

In the tie case the current period wins because its locations are later.
The possibility z_s<0 is real and is retained; it denotes a peak in the
previous complete period, not an invalid negative physical location.
For a=0, simply H=P_s,z=Z_s, with q>p requiring2s+1>p.

## QE2. Every improving infinite-family candidate reduces to a quadratic

Use the proved first-hit identity FH2. Candidates with H>K leave the
suffix's first bad start unchanged, so they cannot improve upon omitting
the prepend. For H<=K and a>=1, put ell=2s+1,k=K-c_s+1. Then

    b_K((q,u))=(K-H+1)q-z
       =-2p a²+(2pk-ell-p)a+k ell-z_s,
    1<=a<=K-c_s.                                    (QE2)

This is a concave quadratic in the integer a. Its exact maximum occurs
at one of the two integers adjacent to

    a_star=(2pk-ell-p)/(4p),

clamped to the displayed legal interval. At a=0 evaluate the finite
candidate directly if it is legal and P_s<=K. Compare these values to
the original b_K(u). This searches EVERY possible prepended odd gap,
including those larger than the ultimately achieved radius, and retains
the same fixed suffix throughout.

After computing the p-point suffix profile, at most3p candidates need
evaluation, independent of K's numerical magnitude. Arithmetic still
uses O(log K+log p) bit integers; it is not a unit-bit complexity claim.
The action profile itself can be computed in O(p*|u|) integer steps.
Ties prefer no prepend, then the smallest gap; this makes the rule fully
deterministic. It is a constructive exact LOCAL optimizer, not merely a
necessary condition or a numerical fit.

For u=(1), p=1,c=z=0, QE2 becomes

    b_K((2a+1,1))=-2a²+2Ka+K+1, 1<=a<=K.

The same formula selects the best gap even when K has hundreds of digits.
The implementation audit includes K=10^100 without allocating O(K)
storage or iterating through that many gap choices.

## QE3. Repeated exact local optimization is not the global solution

Starting at(1), repeatedly maximize b_K after one prepend, stopping when
no strict improvement remains. Exact results are:

|K|Locally optimized complete word|Feasible prefix radius|
|---:|---|---:|
|1|1|1|
|2|3,1|4|
|3|9,3,1|13|
|4|19,13,5,1|28|
|5|49,43,15,5,1|73|
|6|151,143,103,41,33,7,1|78|

At K4 the global radius is40 and at K5 it is121, by the prior completed
finite capacity certificates. Thus even this exact one-step optimization
does not select a globally optimal suffix. Early choice of gap5 rather
than the eventual ternary suffix creates a different lower-cost spatial
profile that no single new leading gap repairs to the global optimum.
The table does not claim no MULTI-gap extension could improve these
local optima; it only certifies absence of a strictly improving SINGLE
prepend. Nor does it establish any asymptotic performance of this greedy
construction.

These outcomes must also be distinguished from worst actual merge moves:
b_K controls a prefix maximum of edge action, while actual worst moves
use FP1's sum-plus-occupation functional. QE2 is not an exact optimizer
of that different objective.

## QE4. Verification and next obligation

`scratch_root_oct28_fold_best_prepend.py` implements QE1/2 with exact
integer arithmetic. `verify_root_oct28_fold_best_prepend.py` independently
uses absolute centered remainders to evaluate actual actions, checking
1152 word/budget combinations against16105 explicitly enumerated legal
prepends. The independent enumeration is complete because any gap>=2b+1
fixes the old first bad point b and cannot improve it. All checks pass.
The audit records the full greedy traces and the large-budget case.

The all-size formula follows from affine periodicity, the SAME suffix's
joint peak/location calculation, and the first-hit theorem. Finite tests
do not establish a uniform bound over all suffixes. The remaining issue
is now precisely which(p,P_s,Z_s) arrays are jointly realizable with
small earlier budget, and how to choose that entire suffix. Treating
their coordinates as independent optimizable values would lose actual
history compatibility. Main deterministic Shellsort optimality remains
active and unresolved.
