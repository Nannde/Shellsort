# A monotone kinetic activation account through every rough history

2026-10-27. All finite lengths, all fixed gap orders and repetitions.
This is a new whole-history reduction of the CB service problem; it
does not yet bound its kinetic payer by actual moves/comparisons.
No fixed comparator network is charged to actual insertion.

## KA1. The genuine one-parameter interpolation

Fix one ORIGINAL CB pair (j,ell,E,F). Keep all other original integer
parameters fixed and vary E_j=s on [a,b], with b-a=Delta=2^ell. Original
raw keys are affine functions of s with slopes +q or -q. Keys of the
same slope never coincide. At a critical s=u, each tied value has
exactly two original keys, one of each slope; several distinct tied
values may occur at the same u, but these pairs are disjoint.

For every s, execute the SAME actual complete-pass prefix, using raw
values. Away from the finitely many critical parameters this is an
ordinary distinct-key execution. The endpoints are EXACTLY the two
original ordinary samples used by CB. Min/max is continuous and
preserves coordinate q-Lipschitzness, so every CURRENT physical-site
function x_i(s) is continuous, piecewise affine, and q-Lipschitz.
Its derivative is one original key's slope, almost everywhere.

At one particular critical pair (v,w,u), compare its source identities
just to the left and just to the right of u. Every other nontied key
has the same output position on both sides. For this pair there are
two possibilities: the source identities occupy the same two slots in
the same assignment, or they occupy them with exchanged assignments.
Call the second possibility ACTIVATED. This is a property of the
current actual endpoint map, not a new random input law.

## KA2. Activation is monotone, with an exact real-pass creation rule

Once activated, the pair remains activated through EVERY later complete
pass, with arbitrary gaps and repeated/nonmonotone order. Before first
activation the two source routes agree across u. During a complete
g-pass, the pair becomes activated if and only if those two current
physical slots lie in the SAME g-runner.

Proof: other values are separated from their tied value near u. Sorting
each runner therefore moves every other key identically on both sides.
If the pair lies in different runners, neither runner has a tie and no
source-assignment switch occurs. If the pair lies in one runner, its
two raw values are adjacent in that runner's value order; sorting gives
the same two physical output slots to its min and max on both sides.
An unactivated crossing becomes a min/max kink, whereas an already
activated min/max kink remains one. Already activated pairs can be
transported between runners, but cannot become unactivated. Simultaneous
ties at distinct values obey the same argument independently.

This endpoint proof uses the real complete-runner sort. Alternatively
one may use a common min/max network solely to prove continuity. Its
redundant comparators supply no insertion cost credit.

## KA3. A whole-pass contraction is paid only by NEW activations

Let x(s) be current entry and y(s) its actual g-sorted endpoint. Let A_g
be the set of previously unactivated critical original-key pairs which
activate in this pass, each at its parameter u. Then

    ||x(a)-x(b)||_1 - ||y(a)-y(b)||_1
        <= 4q sum_((v,w,u) in A_g) min(u-a,b-u).      (KA1)

The left side is nonnegative by CB. The right side charges an original
critical pair at most ONCE in the entire chronological history.

To prove KA1, away from critical parameters write y(s)=P(s)x(s), where
P(s) is the sorting permutation of CURRENT physical input coordinates.
At an old activated tie the values already have a min/max kink, so the
runner sorting permutation has the same one-sided limits. It changes
only at new activations. At such u, its jump is one transposition of
current input coordinates p,r satisfying x_p(u)=x_r(u). Consequently

    2|x_p(a)-x_r(a)| <= 4q(u-a),
    2|x_p(b)-x_r(b)| <= 4q(b-u).

Choose c=(a+b)/2, with a one-sided convention if it is critical. Change
P(a)x(a) into P(c)x(a) through the permutation jumps with u<=c; their
total L1 cost is at most the sum of 4q(u-a). Change P(b)x(b) into
P(c)x(b) through jumps with u>=c; their cost is at most the sum of
4q(b-u). Products and conjugations of the other permutation jumps do
not change L1. The middle distance is exactly ||x(a)-x(b)||_1.
Triangle inequality proves KA1, including simultaneous disjoint ties.

## KA4. One carried activation inventory, not fresh per-pass maxima

For the full original CB family define the nonnegative inventory

    T_t = (4/n) sum_(original bit matchings d)
              E_(original pair in d)
              sum_(critical pairs active by t) min(u-a,b-u)/Delta.

Every critical pair occurrence is indexed by its ORIGINAL bit matching,
original other parameters and original source identities. KA2 gives
T_(t+1)>=T_t. Summing KA1 with CB's original normalizations gives

    Phi_0-Phi_t <= T_t,                             (KA2)
    Phi_t-Phi_(t+1) <= T_(t+1)-T_t.                 (KA3)

These are valid through the whole original finite rough history. At a
true finite sorting endpoint CB therefore forces

    T_final >= K(K-1)/2 - 1/(8K).                  (KA4)

No coupon is assumed to survive a cutoff. A prefix consuming coupons
has ALREADY purchased the corresponding new kinetic inventory.

For each FIXED unordered pair of original source keys, its total
contribution to T over ALL original bit matchings is less than 6/n.
Indeed for a fixed original pair and one parameter segment its isolated
two-site compare-exchange contraction is exactly
4q min(u-a,b-u); aggregate the all-K AK1 estimate in
scratch-agent-oct27b-lower-affine-kink.md. Thus if U_t denotes the union
of unordered source pairs activated for at least one original segment,

    T_t < 6 |U_t|/n,
    |U_final| > (n/6)[K(K-1)/2-1/(8K)].             (KA5)

This is an unconditional quadratic-logarithmic demand for DISTINCT
kinetically activated source pairs on the SAME finite original law.
It is not yet that demand in ACTUAL comparisons on one sample.

## KA5. The exact remaining global payment

To finish an unrestricted comparison lower via this route, one must
bound T_final, or its increments, by actual insertion comparisons/moves
and genuine scans under the ORIGINAL endpoint law, with a useful small
factor. KA1--5 do not assert that a kinetic comparison at a fractional
parameter is an actual comparison at either integer endpoint. Routing
can confine the first comparison of a critical pair to a narrow
parameter cell, while its min-distance weight spans a much longer
original bit segment. This is the carried localization problem in an
explicit monotone form.

In particular KA5 counts a union over original inputs and intermediate
fractional parameters; it must not be replaced by average or maximum
actual comparison count without a further theorem. The positive
progress is that old kink transport can no longer be charged repeatedly:
new bank loss has one chronological activation owner, and AK bounds its
aggregate arithmetic weight per original source pair independently of K.

The continuous gradients remain a permutation of the original Walsh
rows at EVERY parameter, including after final sorting. KA uses their
changes of source assignment across parameter space, rather than
pretending the terminal gradients vanish.

## KA6. Posterior widths need an explicit correlation account

There is a precise obstruction to paying the remaining localization
solely by ordinary revealed information. For any immutable original
parameter vector E and actual transcript Z, put

    S(Z)=sum_j H(E_j | E_-j,Z),
    DTC(Z)=H(E | Z)-S(Z).

These are ordinary conditional entropies, averaged over Z. The standard
dual-total-correlation chain-rule identity, reused here, gives for the
independent original CB law

    S(empty)-S(Z)=I(E;Z)+DTC(Z).                    (KA6)

The term DTC is nonnegative. It is not bounded by a constant multiple
of the revealed information. In fact fix ANY original residue r and
let Z be the exact integer B_r=sum_j chi_j(r)E_j. Given the other
coordinates and Z, each E_j is determined, so S(Z)=0. Also |B_r|<q,
hence H(Z)<K+1. Since H(E)=K(K-1)/2,

    DTC(Z)=K(K-1)/2-H(Z) > K(K-1)/2-K-1.

Binary search of B_r uses at most K+1 binary threshold answers. Thus
one narrow correlated slab can collapse all the coordinate-slice
widths while revealing only O(K) actual bits. This is an all-K
identity/example; it is not an actual legal fixed-gap Shellsort
construction. Its purpose is to expose exactly which missing payer
must exploit the common physical gap and source-residue allocation.
Simply summing conditional-width decreases would spend this posterior
correlation credit for free.

## Fresh verification and scope

The independent companion checker keeps source identities, exact
rational critical parameters and real complete insertion execution.
Across K=2,3 with finite lengths 13 and 25 and an additional K=4
long bit segment at length 33 it tested 14 original parameter segments,
664 critical original-source pairs, 5,584 one-sided activation states
and 100 rough-pass contraction bounds.
All words are nonmonotone and contain a repeated gap, followed by
true final gap one. All monotonicity, exact same-runner creation rules,
KA1 bounds and final activation completeness checks passed. The actual
integer endpoint executions pay 776 moves, 4,068 comparisons and
3,500 root scans. Fractional executions certify the kinetic identities;
their costs are NOT credited to the original endpoint law. The short
lengths test all-length identities and do not replace CB's declared
large finite length in its small-terminal-error lower demand.
