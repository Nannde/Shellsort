# Whole-prefix unit histories retain the same physical pair orders

2026-10-19, unregistered live continuation. This is an exact reduction of
one actual two-bank prefix, not a general mixed-history fee theorem or a
sub-Pratt complexity result. The remaining research is the shared mixed
fee / fixed-word worst-case construction.

Let q=2^J, R=bq+1, and execute the genuine two-bank word P_q(R), from
an ordinary entry holding q and R. Suppose every actual successful
exchange throughout this entire prefix has adjacent numerical ranks.

Keep physical-site tokens fixed and list them by current numerical rank.
Every successful exchange is an adjacent transposition in this list.
Therefore the relative numerical order of a particular pair of physical
sites changes if and only if those two sites themselves successfully
exchange. It cannot change because another adjacent transposition occurs.

Consequently, if a distance h is held at the final checkpoint and no
successful h-exchange occurred, it was held already at entry. This is a
statement about the same physical sites and the same entire numerical
history. It does not assert monotonicity of an arbitrarily deleted
subhistory in a mixed run.

## All unit actions lie in three actual banks

The exact final retained set contains every odd h>=R and every even
h>=2R. The only odd supported gaps of P_q(R) lie in the top primary
window [R,R+q), because every scaled child and auxiliary gap is even.
Since R+q<=2R, no odd h>=2R is executed. The preceding physical-pair
observation proves that every odd h>=2R was held already at entry.

Every even h>=4R+2 is the sum of two odd distances >=2R+1. Thus all
distances h>=4R+1 were held at entry: odd ones directly, even ones by
transitivity. Their orders persist under the true complete passes.

At physical stride s>=4, the smallest genuinely acquired primary gap
is s(R+2)>4R+1; the auxiliary gaps are larger still. These banks are
therefore actually inert on this same numerical input. The stride-two
auxiliary bank has smallest genuinely missing gap at least4R+4 and is
also inert. Only the following banks can have unit successes:

1. the final primary bank of the child, at physical stride two;
2. the top auxiliary bank;
3. the top primary bank.

For q=2 the prefix is empty, and missing banks are simply omitted. The
reduction includes arbitrary ordinary length N; vacuous gaps cause no
problem. Actual scans and comparisons in all inert banks remain paid.

## Why this does not yet pay the surviving banks

The three-bank success set equals the initial physical inversion set
restricted to the physical pairs whose relative order really changes.
Within an isolated complete source/sink block, initial and final
inversion graphs are Ferrers in common within-role numerical orders.
Their difference is skew Ferrers, rather than a new independently chosen
Ferrers graph at each bank. For an unrestricted ordinary entry the real
physical-distance windows still truncate that graph.

The complete-biclique GU harmonic theorem cannot simply be summed over
independently chosen window rectangles: a straightforward dyadic cover
can add a second logarithm. A useful extension needs one packing bill
for the shared physical ambient and the genuine boundary interactions.
No O(N log q) estimate for this ordinary three-bank union is proved here.

Moreover even such an estimate would cover only all-unit histories.
The mixed run allows nonunit exchanges to change the numerical order of
other physical pairs. The root route separately studies that real repair
budget; this note does not declare it paid.

## A graph simplification that is already false for actual Gray inputs

One cannot replace the numerical conservation problem by assuming that
the general mixed success graph is chordal bipartite. At m=4, use actual
source values (0,5,3,6) and sink values (7,1,4,2), with the true ordinary
Gray difference priority. Its successful row-neighborhood masks are
(0,6,10,12). Rows1,2,3 and columns1,2,3 induce a six-cycle.

The six actual swaps, recorded as (source,sink,high,low), are

    (1,2,5,4), (2,3,3,2), (2,1,2,1),
    (3,2,6,5), (1,1,4,2), (3,3,5,3).

The fresh literal script
scratch-route-transport-word-oct19-actual-chordal.py finds this ordinary
history without frozen imports or old verifier outputs. This witness
only removes an invalid graph shortcut; it does not prove an asymptotic
lower bound for Gray or any conclusion about the final optimum.
