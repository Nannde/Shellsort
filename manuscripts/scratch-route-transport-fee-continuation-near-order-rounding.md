# Wholeword near-order rounding on the same actual ordinary keys

2026-10-17. Unregistered positive theorem. This supplies a true ordinary
wholeword comparison with an ACTUALLY obtained d-sorted reference. The
stronger registered rank-span comparison in section342, recalled below,
should be used in the actual-permutation setting. The new L1 estimate
serves only as a direct coupled-array stability check. It is
not asserted that every original entry has a small rounding defect.
Frozen registration and old verifiers are untouched.

## An exact stability estimate for complete insertion passes

For ordinary arrays x,y of the SAME length N and the SAME distinct key
set, put D(x,y)=sum_i |x_i-y_i| in actual numerical ranks. For any complete
gap pass Q_g,

    D(Q_g x,Q_g y)<=D(x,y).                                (NR1)

Each physical g-chain is sorted independently. For two equal-length real
lists, matching their order statistics minimizes sum absolute distances;
this follows from the uncrossing inequality
|a-c|+|b-d|<=|a-d|+|b-c| for a<=b,c<=d. Apply it to each chain's original
position pairing. Different chains need not have the same rank sets in
x and y; they only need the same physical length. Sum the chain bounds.
Thus NR1 is valid for arbitrary legal gaps and arbitrary repetitions.

Suppose both entry arrays hold 2g and 3g. Each g-pass is then an isolated
matching of adjacent g-chain inversions. Write I_g(x) for its inverted
edges (i,i+g); W_g(x)=|I_g(x)| exactly. If an edge has different inversion
status in x and y, at least one endpoint differs. Every position belongs
to at most two physical g-edges. Integer ranks therefore give

    |W_g(x)-W_g(y)| <= |I_g(x) symmetricdiff I_g(y)|
       <=2 #{i:x_i!=y_i} <=2D(x,y).                        (NR2)

Now execute ONE fixed word w=(g_1,...,g_P) on x and y. Assume both real histories are matching at every pass. A sufficient
condition is that each required parent is certified from common initial
held orders and earlier completed gaps, by addition closure and order
preservation; the smooth prefix below has exactly that certificate.
NR1 and NR2 consequently imply

    |W_w(x)-W_w(y)|<=2P D(x,y).                             (NR3)

This uses one shared original reference y, its actual deterministic
future, and the ONE entrance defect. It does not optimize a separate
reference at every pass or assume unchanged key marginals.

## A paid constructive reference

Take y=Q_d x, using one real complete d-insertion pass on the SAME keys.
Let W_d(x) be its actual successful shifts and S_d(x) its actual rankspan
bill, the sum of (larger rank-smaller rank) over those successful shifts.
Then

    D(x,Q_d x)<=2S_d(x).                                   (NR4)

Every actual shift is an adjacent d-chain transposition of ranks A>B;
its immediate array L1 change is2(A-B). Triangle inequality over the real
insertion execution proves NR4. The d-pass acquisition is a real cost,
not a free projection. If d itself has retained 2d,3d parents, the d-pass
is a disjoint matching, and equality holds in NR4.

## A whole smooth-prefix upper around a small held dyadic order

Let q=2^J, d=2^k divide q with k>=1, and suppose x holds q,q+1. Let w_q
be the actual numeric-descending 2^a3^b smooth prefix with q<=g<c=q(q-1),
optionally deleting only already held gaps. Each pass has its real 2g,3g
parents either from earlier prefix passes or from the q,q+1 conductor.
Let P=|w_q|=O(log²q).

The genuinely rounded y=Q_d x holds d and q+1. Since gcd(d,q+1)=1, its
held semigroup has conductor (d-1)q. Hence every g>=(d-1)q is genuinely
inert on y. Every gap divisible by d is also inert. These orders persist
through the whole actual suffix.

For an active smooth candidate g=2^a3^b one must therefore have

    0<=a<k,       q<=2^a3^b<(d-1)q.

For each a, this interval admits at most ceil(log_3(d-1)) integers b when
d>2. For d=2 it admits none. Every candidate real pass is matching, so
its successful moves are at most N/2. Consequently, with

    R(d)=(k/2) ceil(log_3(d-1))   for d>2,  R(2)=0,

one has the unconditional ordinary reference estimate

    W_(w_q)(Q_d x)<=N R(d),
    W_(w_q)(x)<=N R(d)+2P D(x,Q_d x)
                 <=N R(d)+4P S_d(x).                      (NR5)

All arrays and moves in NR5 are ordinary. Arbitrary N, unequal residue
chain lengths, vacuous gaps, and finite boundaries cause no extra error.
Deleting legal but inert gaps only improves the count. This shows exactly
which near-small-order quantity suffices, without assuming periodicity.

If one actually inserts the d-pass into the executed word, its own W_d
and scans must be paid. The prefix d,w_q on x has

    W_(d,w_q)(x)<=W_d(x)+N R(d).                            (NR6)

This is constructive but can be expensive at W_d; NR5 is a comparison
bound for the unmodified word, not permission to omit acquisition from
NR6. The two statements serve different purposes.

## What this contributes to the multiscale route

An actual state with a genuine small dyadic order pays only O(Nlog²d)
for its ENTIRE remaining smooth prefix, independently of the larger q.
NR5 extends that fact to near-order states with an explicit SAME-HISTORY
rounding error. Thus neutral low-period motifs need not be paid by a
single-pass entropy drop; their true future is a short active-gap list.

To obtain the desired O(Nlog^(3/2)q) prefix from NR5 alone, it would suffice
at the relevant checkpoint to have some genuinely usable d with
log d=O(log^(3/4)q) and D(x,Q_d x)/N=O(log^(-1/2)q), with earlier prefix
moves also paid. This small defect is NOT known uniformly. Large
rank-displacement sources need not satisfy it at entry.

The open positive task is to combine the conditional spatial-entropy
lifetime atoms with NR5: either the actual prefix dissipates shared credit,
or it reaches one near-small-order class whose entire remaining fee is
paid once. One cannot simply assume each checkpoint has a separately
small best d or sum independent best-reference errors.

New independent finite validation in rounding-check.py passed900 ordinary
entry/reference histories and3720 actual complete-pass pairs, including
unequal physical chain lengths and deleted vacuous gaps. It checks true
insertion costs, NR1--5, and the same-key reference after each checkpoint.


## Existing stronger wholeword Lipschitz bridge (section342)

The registered scratch-root-rank-span-connector-savings.md already proves
for ANY fixed suffix Q, with arbitrary order and repeats,

    |W_Q(Q_d x)-W_Q(x)|<=2S_d(x)-W_d(x).

It decomposes each actual rank-span-s d-exchange into2s-1 adjacent
numerical LABEL transpositions, each of which changes the ENTIRE suffix
fee by at most1 (section307). Therefore the useful ordinary version of
NR5 is the sharper

    W_(w_q)(x)<=N R(d)+2S_d(x)-W_d(x).                     (NR7)

There is no pass-count multiplier. This stronger estimate is imported
from the existing analytic theorem, not claimed as new here. NR3 remains
a correct but weaker direct two-array bound; it should not replace NR7
for a true permutation reference. The unresolved requirement is a shared
small rank-span rounding bill S_d, or an actual wholeword mechanism that
selects/obtains the small-order reference without purchasing that bill
independently at every checkpoint.
