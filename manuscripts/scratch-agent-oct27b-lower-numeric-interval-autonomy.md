# Exact whole-word autonomy of a numeric interval, and compatible child choices

2026-10-27. A structural same-original-input composition lemma. It reuses
the standard fact that monotone rank coarsening commutes with complete
runner sorting, and the ordinary entry-inversion formula for insertion
moves. It is not a new sorting principle, an independently additive
per-checkpoint lower, or a main matching complexity theorem.

The earlier 271/308/309 factorizations cover first-pass or completed-gcd
barriers with their retained rank allocation. This note explicitly states
the arbitrary numeric-interval, arbitrary full-word endpoint version and
keeps the induced moving physical slots visible. It does not assume that
those induced programs are themselves ordinary Shellsort gap words.

## NI1. The exact autonomous data

Fix one length-n ordinary input template, a consecutive numeric rank
interval J=[lo,hi), and the exact keys/positions outside J. The initial
positions occupied by J are fixed, but all permutations of the ranks in
J are allowed within those positions. Execute one prescribed complete
insertion word Q, with arbitrary gaps, order, repeats and vacuous passes.

At EVERY complete-pass checkpoint, the following objects are independent
of the initial internal rank permutation of J:

* the physical positions of every outside key;
* the set of physical sites occupied by J;
* the total successful shifts in each pass whose two original numeric
  keys are not BOTH in J.

For the first two assertions, map every rank in J to one equal middle
symbol, while retaining all outside keys in exact numeric order. This is
a monotone coarsening because J is contiguous in numeric rank. Coarsening
commutes with sorting every actual runner, so its entire endpoint history
is fixed. No assertion is made about all adaptive internal predecessor
comparisons having the same trace.

For the third assertion, true complete insertion shifts equal entry
runner inversions. At a checkpoint, every pair with at most one key in J
has an order decided entirely by that coarsening, so its entry-inversion
indicator and runner membership are fixed. Their sum is fixed. Same-J
entry inversions are the only remaining successful-shift contribution.

## NI2. The induced program is fixed, but its slot transport is retained

At one actual g-pass, the fixed current J-sites are partitioned by their
g-runner. Within each such group, sort the current J ranks increasingly
in their physical order. The output ranks occupy the fixed postpass
J-sites of THAT runner, in increasing physical order. The correspondence
from sorted group entries to those output sites is fixed by the coarse
endpoint history. It may move the ordered J sites past outside keys.

This defines an exact induced program on |J| abstract slots: at each
step, sort a specified disjoint collection of slot subsets, then apply a
specified slot transport. Both are independent of J's internal input.
The internal fee is the sum of group entry inversions, exactly the number
of actual Shellsort successful shifts with both endpoint keys in J.
The slot transport is not executed as a free physical operation: it
represents the already retained actual outside-J exchanges. Their real
fee is in NI1's fixed external term, not deleted.

Thus for every internal order pi of J there is the exact whole-word
identity

    W_Q(original template completed by pi)
       =W_external + W_inducedJ(pi).               NI1

The same actual physical orbit supplies both terms. In particular a
larger gap can create descendant inversions by moving J keys past other
J keys through outside endpoints; the induced slot transport preserves
that effect. Dropping it would falsely treat the child as an isolated
ordinary gap word.

## NI3. Two-child maximizers really can coexist

Split J into consecutive numeric children L and R of prescribed sizes.
Choose an initial allocation A of the current J slots to L (the others
belong to R). Coarsen each child to one symbol. Applying NI1--2 within
the induced program shows that the entire child-membership history and
the total parent cross-child moves B_J(A) are independent of both
children's internal rank permutations.

The two induced child programs P_L(A),P_R(A) are then fully determined.
Their groups and slot transports can depend on A and the whole actual
coarse history, but not on either child's internal permutation. They
are independent input choices on disjoint original rank sets and slots.
Consequently

    max_(pi in S_|J|) W_inducedJ(pi)
       =max_A { B_J(A)
                 +max_(pi_L) W_(P_L(A))(pi_L)
                 +max_(pi_R) W_(P_R(A))(pi_R) }.    NI2

The equality is finite and exact. For <=, classify every original pi by
its allocation A and child orders. For >=, choose one maximizing A and
the two actual child maximizers, put those ranks into the corresponding
ORIGINAL slots, and execute Q once. Later choices of child ranks do not
change the parent trajectory or the other child program. Recursing down
a fixed rank tree constructs ONE ordinary original input whose fee is
the sum of its selected cross-child terms. No per-pass input resampling,
fresh retained-image law, or independent stage maxima appear.

Comparisons and root scans remain the genuine original word's costs.
NI1--2 are stated for successful shifts only; the comparison record terms
must not be silently equated to induced standalone root comparisons.
For lower export C>=W is safe, and the deterministic original scan bill
can be added once, using C>=scans rather than C=W+scans.

## NI4. Why this still does not close the multiscale lower

This removes the compatibility obstruction for NUMERIC-child internal
choices given a parent allocation. It does NOT show every induced child
program obeys the same physical-gap restrictions as the parent Shellsort
word. The transported child sites can be irregular and move through
other ranks. Invoking Poonen, 482's Fix(2) merger occupation lower, or AR's
Toeplitz semigroup source on an arbitrary induced subset program would
need a separate hypothesis and proof.

Similarly, a same-child comparison may be irrelevant to a parent's binary
colors while still sorting a descendant's numeric ranks. Charging that
one operation independently to every ancestor's selection obligation
would reproduce the forbidden multiplicity. Generic comparator networks
already exploit such reuse; a Shellsort-specific lower must use the
common actual gap and moving support geometry to bound it.

The concrete next gate is quantitative: in NI2, either the parent A
incurs a sufficiently large actual binary crossing bill, or at least
one chosen child program retains enough arithmetic-gap geometry to
force a large internal bill. NI2 allows those two terms to be paid on
the same original input IF such a dichotomy is proved. No such uniform
dichotomy is asserted here, and the main all-schedule matching objective
remains unresolved.
