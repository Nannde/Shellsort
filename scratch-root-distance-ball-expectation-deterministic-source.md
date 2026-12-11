# Exact distance-ball expectations and deterministic source selection

2026-10-14. Root alone. Makes an independently sampled set-distance
source computable without enumerating all sets; no approximation to
the BEST subset or full cone is claimed. New results not Lean-verified.
Classical layer-cake identities, inclusion-exclusion, Bernoulli sampling
and conditional expectations are reused, without priority claims.

## Setup: randomness is only for finding one designed input

Use382's directed nonnegative-cost residue graph, possibly disconnected
or with zero-cost edges. For fixed N>=2d set q=floor(N/d), and independently
include each residue in A with probability p in[0,1]. Let

    H_r=min(q,dist(r,A)), F_r=H_r,

or in the opposite orientation H_r=min(q,dist(A,r)), F_r=-H_r.
All these sources satisfy the ENTIRE imposed cone. If A is empty,
take H_r=q for all r; F is constant and gives zero inversion inventory.
This harmless empty-set convention makes the Bernoulli law exact.
It does not invalidate382's nonempty-set completeness statement.

The probability p and choices of A do NOT depend on an actual sorting
input. The following expectation is over constructed source parameters,
not uniform random permutations. It proves the existence of an actual
bad input with at least this inventory and then finds one deterministically.
It gives no conclusion for the secondary average-time goal.

## Ball unions give the exact shared Gini expectation

Define directed threshold balls

    B_r(h)={v:dist(r,v)<h}, h=1,...,q,

or reverse the distance for the negative FROM-set orientation. Then
H_r>=h if and only if A avoids B_r(h). With a=1-p,

    E |H_r-H_s|
       =sum_(h=1)^q [a^|B_r(h)|+a^|B_s(h)|
                          -2a^|B_r(h) union B_s(h)|].   (1)

Summing residue pairs gives EXACT E G(F), retaining overlap of balls.
Products of independent marginal tail probabilities would be wrong:
the same sampled set A is shared across all residues. No unrelated
pair or level maximizers are added.

On a Cayley residue graph balls are translates, so their sizes coincide.
Formula(1) then reduces each pair term to
2[a^b_h-a^(b_h+k_(r,s,h))], where
k=|B_s(h) minus B_r(h)|. This explicitly identifies two possible
causes of small expected inventory: ball saturation and large overlaps.
It is not by itself a proof that no exceptional subset has large cost.

## Exact finite inversion expectation, including endpoints

For residues r<s with actual multiplicities n_r=q+1{r<N mod d},
use378's exact finite pair fee K_(r,s)(x-y) for heights x,y.
The random H_r values lie in the finite set

    L_r={q} union {dist(r,v):dist(r,v)<q},               (2)

or reverse distances. Include0, which is a possible height since
dist(r,r)=0. Each set has at most d+1 distinct values, even if N/q
is astronomically large. For x in L_r let x^+ be the next value, or
an infinite sentinel with zero tail probability after the last value.

The joint tail is

    T_(r,s)(x,y)=Pr(H_r>=x,H_s>=y)
               =a^|B_r(x) union B_s(y)|.              (3)

Here B_r(0) is empty and the sentinel tail is0. Double differences give

    Pr(H_r=x,H_s=y)=T(x,y)-T(x^+,y)-T(x,y^+)+T(x^+,y^+). (4)

Multiply(4) by K(x-y) for the TO-set source, or K(y-x) for the
negative FROM-set source, then sum x,y and r<s. This is EXACT
E Inv of the literal finite array, including orientation, missing
endpoint periods, and truncated partner counts. Formula(1)'s Gini
expectation alone is not silently substituted for this finite cost.

The new implementation uses rational p and Fraction arithmetic. It
computes at most(d+1)^2 joint height probabilities per residue pair,
rather than enumerating2^d sets or iteratingq period positions.
Building distance balls and their unions naively costs polynomially
many operations in d (a conservative O(d^5) per expectation query),
with explicit integer/rational bit costs. Floyd-Warshall distance
construction is O(d^3); sparse shortest paths may be used separately.
This is not a claim of practical speed at million-residue periods.

## Deterministic selection with the same expected inventory guarantee

Suppose some residues I are already included, some Z excluded and
the others still independently sampled at probability p. Avoidance of
a set B has exact conditional probability

    0 if B intersects I;
    a^|B minus (I union Z)| otherwise.                 (5)

Use(5) in the same joint-tail formulas. At the next undecided residue v,
the current expectation equals p times its included conditional
expectation plus(1-p) times its excluded conditional expectation.
Choose the branch with the larger value. The conditional expectation
cannot decrease. After all d choices, one deterministic set A has

    Inv(F_A)>=E_(Bernoulli p) Inv(F_A).                 (6)

The program records all branch values and rechecks the final literal
finite inventory. When the initial expectation is positive, the final
chosen source cannot be the empty-set constant. If it is zero, no
positive certificate is claimed. One may try finitely many probabilities
and both orientations, then keep the largest EXACT verified certificate.
Their different original inputs can only be compared by MAX.

This yields polynomial-time computation of this particular ensemble's
expected inventory and a deterministic source attaining it, in exact
arithmetic. It DOES NOT prove that independent Bernoulli sets are a
constant-factor approximation to the BEST subset in382. A universal
loss bound or a support-specific ball-overlap theorem is still required
to upgrade ensemble selection into complete source approximation.
The exponential subset family retains382's guarantee; the present
selector has only(6). Finitely many p choices do not close that gap.

## Exact calibration on the dense binary cone

For E={d+1,...,2d-1}, q>=2, all nonzero distances are1. A TO-set
source is F_r=1{r not in A}. At N=qd each pair has a high/low
orientation with probability p(1-p). Thus

    E Inv(F_A)=(2q-1)binom(d,2)p(1-p).                 (7)

At p=1/2 this has the same order as381's exact optimum
q floor(d²/4), unlike one-center sources q(d-1). Formula(7) is an
all-parameter theorem for this cone, not a general approximation
result. Deterministic selection(6) realizes at least(7).

There is a concrete limitation for a fixed sampling density. Let
d=2k and impose the zero-cost shift2 constraint (e.g. full-period gap2).
The graph has two residue components, each of size k; every feasible
height is constant within each component. For a capped source, a
component has height q exactly when none of its residues was selected.
Write b=(1-p)^k. Let I_+ and I_- be the finite inventories of the
two sources with height q on just one component. They are positive
at N=qd,q>=2. The ensemble has

    E Inv=b(1-b)(I_++I_-),
    max_subset Inv=max(I_+,I_-).                        (7a)

At p=1/2 the ratio is at most2^(1-k); hence NO uniform constant-factor
guarantee for this fixed-density Bernoulli expectation follows from382.
This is an analytic infinite family, not only a finite search failure.
It applies to the expectation guarantee, not necessarily to the final
conditional-expectation selector, which may outperform it. It does
not exclude trying other densities or other set selection algorithms.
For example p=1/k at k>=2 yields1/4<=b<1/2, so(7a) is at least
3/16 of the best subset inventory in this family. Sampling scale
The lower bound follows from monotonicity of (1-1/x)^x for x>=2:
its logarithmic derivative is ln(1-1/x)+1/(x-1)>0, by
-ln(1-y)<y/(1-y). The upper follows from (1-1/k)^k<exp(-1)<1/2.
Sampling scale
must pay component size rather than silently assume density1/2.
Zero-cost shift2 is a general-cone example; in a source intended for
372 payment it must really be one of the imposed held gaps, so M<2.
It is not asserted as a large-gap-only counterexample to379's premise.

## Actual whole-word payment and research scope

When constraints describe ALL support gaps above M, every selected
source is initially held at ALL those gaps.372 preserves their orders
through the actual complete word and all successful shifts have gap<=M.
The final constructed ordinary finite input proves

    max_x W_Q(x)>=Inv(F_A)/(2M-1)
               >=E_(Bernoulli p)Inv(F_A)/(2M-1).        (8)

All early small fees, repetitions and later large connectors remain
accounted for; comparisons are paid separately. Low expected inventory
in this ensemble is NOT an all-input or all-source upper. The word
could have large costs on inputs outside this static source mechanism.

This supplies an executable next test for phase-diverse supports:
compute actual distance-ball overlap, select ONE finite source and
measure its certificate. To finish the main objective we still need
a universal lower or a constructive all-input history budget. Neither
the randomness in A nor polynomial ensemble expectations address
uniform random input cost; the average TOTAL NlogN secondary remains open.

## Independent verification scope

The separate verifier enumerates ALL seed sets on small graphs, runs
literal raw-array inversion counts and computes Bernoulli weights,
then compares exact unconditional and conditional expectations with
the new ball formula implementation. It independently checks the
selected source, all cone constraints, dense-cone calibration and
huge-N finite arithmetic without materializing giant arrays. Real
finite insertion histories start once from selected sources and retain
actual costs. No old optimizer, laboratory, kernel or verifier is imported.

Completed independent audit:126 full-subset unconditional and126
conditional finite expectations,54 complete small ternary conditioning
patterns,126 deterministic selections and1134 selected-source order
checks. Eighteen dense-cone calibrations include N up to8*10^12 without
materializing giant arrays. Eight fixed-density degeneration checks
and eight component-scale repairs confirm(7a). Three actual finite
whole histories pay346 moves and1959 comparisons over40 passes, with
22 inert large passes and366 held-order checks. The verifier imports
ONLY the new selector under test; all reference expectations instead
use complete set enumeration and literal raw-array inverse pairs.
