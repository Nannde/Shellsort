# Truncated set distances approximate every finite common-cone source

2026-10-14. Root alone. Strengthens381's set-distance comparison to
short arrays and disconnected cones. Analytic same-source finite
capacity statement, not Lean-verified and not an algorithm cost upper.
Classical median and directed distance tools reused, no priority claim.

## Construction works for every constraint cone

Fix N>=2d, d>=2, and ANY imposed positive full-period gap set E.
The common cone is F_r-F_(r+s_g)<=c_g, with s_g=g mod d and
c_g=floor((g-1)/d)>=0. Costs0 and disconnected components are allowed.
Let dist(r,s) be directed shortest-path cost, or infinity when there
is no path. Put q=floor(N/d)>=2 and m=ceil(N/d).

For EVERY nonempty residue set A define

    P_(A,q)(r)=min(q,dist(r,A)),
    Q_(A,q)(r)=-min(q,dist(A,r)),                         (1)

with min(q,infinity)=q. Both are finite integer vectors, of height<=q,
and satisfy ALL imposed constraints. If a directed edge r->s has
cost c, distance-to-set gives dist(r,A)<=c+dist(s,A) in extended
values. Capping both sides at q preserves this inequality since c>=0.
The negative FROM-set orientation follows from dist(A,s)<=dist(A,r)+c.
There is no assumption of symmetric distance, strong connectivity,
finite diameter, or arbitrary cap on the original source F.

## Truncated pair inventory, with the actual physical endpoints

For ANY feasible F define the capped Gini quantity

    G_q(F)=sum_(r<s) min(|F_r-F_s|,q).                   (2)

At N=qd, every residue pair has at most q min(|Delta|,q) finite
inversions, so I(F)<=qG_q(F), even if heights exceed q. For a source
whose pair height difference a satisfies0<=a<=q, BOTH physical
orientations have at least

    qa-a(a+1)/2 >=(q-1)a/2                              (3)

inversion pairs. The other orientation actually has an additional a.
This pays the finite boundary directly, without subtracting a crude
q per pair or assuming the height is small relative to q.

For arbitrary N=qd+b, each residue appears m or m-1 times. Thus

    I_N(F)<=m G_m(F)<=(m^2/q)G_q(F),                    (4)

since min(a,m)<=(m/q)min(a,q). A candidate's inversion inventory in
the full array is at least its inventory in the first qd positions.
Rank compression of that prefix is not substituted for a new sorted
trajectory; here we are counting genuine inverse pairs in a subset
of ONE original array, so monotonicity is immediate.

## One median gives two simultaneous feasible candidate inputs

Take any integer median mu of F, A={r:F_r<=mu}, B={r:F_r>=mu}.
Each set has size>=d/2. Feasibility along every finite path yields

    P_(A,q)(r)>=min((F_r-mu)_+,q),
    -Q_(B,q)(r)>=min((mu-F_r)_+,q).                     (5)

If there is no path the capped distance q still satisfies the bound.
P is zero on A and Q is zero on B. Use ONLY inverse pairs between
each zero set and its complement, then use(3) and the fact that the
better of the two capped one-sided deviations is at least half their
sum. The ONE better candidate has

    max(I_(qd)(P_(A,q)), I_(qd)(Q_(B,q)))
       >=[(q-1)d/8] sum_r min(|F_r-mu|,q)
       >=[(q-1)/8] G_q(F).                             (6)

For the last inequality, the truncated triangle inequality gives
G_q(F)<=d sum_r min(|F_r-mu|,q). All candidates are full feasible
vectors; no independent maxima of cuts or residue pairs are added.

Combining(4) and(6) gives for ONE source in the finite family(1)

    I_N(candidate)>= [q(q-1)/(8m^2)] I_N(F).             (7)

The coefficient is at least1/36 for every q>=2. At exact whole
periods m=q it is(q-1)/(8q)>=1/16. Hence, over ALL common-cone
sources with their exact finite inventory optimum J*, the best of
at most2(2^d-1) truncated set-distance sources satisfies

    J*/36 <= J_set <= J*,                              (8)

with36 replaced by16 for N divisible by d. Unlike381's stronger
constant8 under its long-array condition, (8) needs no diameter bound
and includes disconnected cones with unbounded original heights.
It also includes small zero-allowance gap constraints; they are not
removed or replaced by the large-gap premise of379.

## What this means for actual move certificates

If E is the ENTIRE support above actual success threshold M, every
source in(1) is initially fixed by ALL E, classical preservation keeps
them held at EVERY complete checkpoint, and the word pays all small
successful shifts. The same Inv/(2M-1) certificate therefore retains
the factor36 in(8), with the SAME M and all later connectors retained.
This statement itself does not require M>=d-1; its premise is simply
that E's common-cone constraints were all imposed.

When M>=d-1 and N>=2d,379 additionally compares arbitrary residue-map
STATIC affine source certificates to common sources. It gives

    best generic affine source certificate
       <=72 best truncated-set certificate +5N.        (9)

For d<=N<2d and M>=d-1, EVERY certificate Inv/(2M-1)<=N directly
from Inv<=N(N-1)/2, so the additive linear term already covers it.
Thus the structured subset family controls asymptotic superlinear
strength of ALL such static affine source certificates for N>=d.

This is not an all-input Shellsort upper, not an efficient polynomial
algorithm, and not a permission to reset sources each stage. There
are still exponentially many subsets, and sampling a few does NOT
inherit the complete-family guarantee. An actual word can have very
large cost even when every certificate of this particular initially
held-large-order form is small. Actual rank traffic, non-inert prefixes
and finite history coupling remain independent obligations.

## Algorithmic implication and next application

The number of source levels in every candidate is at most q+1;
construction requires directed distances, truncation and the exact
finite pair counts of378. One can enumerate subsets without solving
the full label-grid source optimization. The original median proof
shows constant-factor completeness of this search over source
INVERSION inventory, including genuine finite truncation, rather than
only an infinite spectral or single-center surrogate.

On large periods exhaustive subsets remain impossible. Any useful
polynomial selection theorem must identify enough sets or exploit
special structure of the ACTUAL support. No such theorem is asserted
here.381's exact optimizer is still useful as a bounded oracle against
which heuristic subset selection can be compared.

For the secondary average TOTAL O(NlogN) question this constructs
exceptional input certificates, with no uniform input masses. It gives
no average lower/upper or conditional randomness of later states.

## Independent verification scope

The verifier exhausts complete finite-cap cones at small periods,
including disconnected and zero-cost examples, and every candidate
subset/source. It uses literal raw finite arrays and inversion counts,
checks the q-dependent bound(7), the whole-period refinement and both
directed orientations, then executes actual nonmonotone histories.
It imports no prior optimizer, laboratory, kernel or frozen verifier.

Completed independent audit:63 complete finite-cone parameter cases,
5706 feasible normalized sources exhausted and2754 subset candidates.
There are23886 candidate-order checks,5706 exact median/truncated
inequalities and5706 all-length ratio checks. Three genuine finite
histories from disconnected-graph candidates pay574 moves and1825
comparisons over30 passes, with12 inert large passes and90 held-order
checks. Full exact source capacities use380's proved finite cap or
the smaller proven connected diameter; no unknown component offsets
are discarded and no solver bounds are imported.
