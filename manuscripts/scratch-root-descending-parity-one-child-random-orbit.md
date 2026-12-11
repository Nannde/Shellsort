# Descending odd/even quadratic witness has an exact one-child random orbit

2026-10-14. Root alone. All-size actual numerical recursion, not
Lean-verified. This is a closed calibration family, not an upper for
all macroband inputs or for the full Shellsort objective.

## First-color decomposition of the same numerical input

Let

    D_H=(2H−1,2H−3,...,1 | 2H−2,2H−4,...,0),

and execute gaps H+d,0<=d<H in a uniformly random permutation.
All H colors initially succeed on every one of their H−d gates.
If first color d is exposed, it costs H−d. Its resulting values are

    L_i=2H−2−2i−2d,  i<H−d;
    L_i=2H−1−2i,     i>=H−d;
    R_j=2H−2−2j,     j<d;
    R_j=2H−1−2j+2d,  j>=d.

Directly compare these four cases on the AVAILABLE edges i<=j.
The mixed cases L-prefix/R-prefix and L-tail/R-suffix are all ordered.
The prefix/suffix case is inverted iff j−i>=2d+1; the tail/prefix
case is inverted for every available pair, but is present only if
2d>H. Consequently there is at most ONE surviving child:

1. If 2d+1<H, put K=H−2d−1. The active left coordinates are0,...,K−1,
   and active right coordinates2d+1,...,H−1. Subtract2d+1 from their
   numeric ranks: their values are exactly D_K. Local color c maps to
   original color2d+1+c,0<=c<K.
2. If 2d>H, put K=2d−H. Both active coordinate intervals are
   H−d,...,d−1. Subtract2(H−d) from their numeric ranks: the values are
   exactly D_K. Local color c is original color c,0<=c<K.
3. Otherwise K=0 and no available inversion survives.

Thus in all cases

    K_H(d)=max(H−2d−1,2d−H,0),  0<=K_H(d)<H.

Every currently ordered edge stays ordered forever, since left values
only decrease and right values only increase. Hence keys outside the
child participate in no later successful numerical exchange. Within
the child all coordinates and gate differences have exactly the stated
affine embedding, so complete later insertion passes reproduce the
same ordinary D_K process. This is a literal finite-array simulation,
not a fresh source selected at an intermediate stage.

All child colors lie strictly above the first d in case1 and strictly
below d in case2. None has been processed. Conditional on the first
color, their relative order remains uniform; all intervening inert
colors may be restricted out without freezing any active background.
The argument repeats on the same physical/numeric child history.

## Exact distribution recursion, linear mean and a joint budget

Let P_H(z)=E_WORD z^W, with P_0(z)=1. The actual-history decomposition
gives the exact all-size polynomial identity

    P_H(z)=(1/H) sum_(d=0)^(H−1) z^(H−d) P_(K_H(d))(z).

There is no assertion that the child is independent of the first color:
it is conditioned on that color, and the remaining relative law is
uniform. As d ranges0,...,H−1, K_H(d) takes EVERY value0,...,H−1
exactly once. For H even the two branches give the odd and even child
sizes respectively; for H odd their roles are reversed. Therefore,
inducting on H,

    E_WORD W(D_H)=H,

because the average first fee is(H+1)/2 and the average remaining
child mean is(H−1)/2. More strongly, at an effective-history state
whose only surviving component is D_K, its conditional expected
remaining fee is K. The accumulated paid fee plus current child width
is a martingale at effective color events, and that width reaches0.

This is a genuine geometry-aware joint budget for this closed family.
It does not follow by summing separately worst ranks or thresholds.
Unlike398's deficient matching-capacity harmonic correction, the paid
state variable is the entire surviving numerical component width.

## Deterministic range and the boundary of word derandomization

The exact deterministic maximum is H(H+1)/2: every first fee<=H,
every child<=H−1, and d=0 realizes the maximal child H−1 recursively.
The ascending word0,1,...,H−1 realizes this trajectory, consistent with
the older193/195 quadratic witness. The exact minimum is ceil(H/2).
Indeed H−d+ceil(K_H(d)/2)>=ceil(H/2) in both branches; a central d
with K=0 attains it and makes all later colors inert.

The new statement is the exact RANDOM law and width budget; the old
quadratic word is a reused calibration, not claimed as a new lower.
For each fixed lambda>0, the ascending word event has probability1/H!,
so log E exp(lambda W)>=lambda H(H+1)/2−log(H!), which is quadratic
in H. Thus this linear-mean family still does not justify a free
fixed-lambda exponential-risk derandomization. This is consistent
with386's earlier full-word risk boundary, not a solution of it.

The generating recursion also gives exact higher moments when needed,
but no concentration theorem or asymptotic variance is asserted here.
All full macro words still pay H(H+1)/2 key comparisons. The linear
successful-shift mean is neither uniform-INPUT average total time nor
a deterministic all-input word bound.

## Verification and next use

The independent verifier directly executes complete standard insertion
passes on distinct ranks, checks all four first-pass value formulas,
the precise remaining inversion graph, and the numerical/color child
embedding. Small full word distributions are compared to a separately
implemented probability-polynomial recursion, not just their means.
Larger same-word embedding histories and rational moments are bounded
checks; the all-size proof is the first-color decomposition above.

This family provides a new calibration for the desired general joint
potential: both193's bad ordered trajectory and the true random linear
budget must be accounted for on the same state space. Multiple or
overlapping surviving components for arbitrary inputs, their shared
colors and cross-rank compatibility remain unproved. Main matching
and secondary uniform-INPUT expected TOTAL NlogN remain OPEN/ACTIVE.

Completed audit:1830 first-color numerical inversion-graph checks,
147620 exact first-pass slot values,330 same-word numerical child
histories,80 exact rational distribution sizes,46233 complete ordinary
color words,124755 effective child-prefix checks and15 complete
conditional first-color laws. All checks passed; all-size identities
follow from the explicit first-color decomposition.
