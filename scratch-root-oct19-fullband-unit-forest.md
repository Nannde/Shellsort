# A concrete extremal target for the complete all-unit history

2026-10-19 root ongoing constructive research. This is a proved graph
reduction followed by an OPEN extremal obligation. It is not a claimed
ordinary Shellsort upper, not registered, and not a stopping result.

Consider the full-support word which executes dyadic gap bands in
decreasing order, and the gaps within each band [q,2q) in increasing
order. Let p(g)=(-floor(log2 g),g) denote its priority. Every gap below
the original N occurs exactly once. Use the exact all-unit criterion
UP1--UP4 in scratch-route-transport-word-oct19-full-support-unit-priority.md.
All ranks and physical sites in the following refer to ONE original
ordinary permutation x; no rankwise independent maximizing inputs occur.

For any physical triple i<j<k write a=j-i,b=k-j,c=a+b. An all-unit
complete history is equivalent to the following restrictions on x:

* pattern321 requires p(c) strictly between p(a) and p(b);
* pattern231 requires p(c)<p(b);
* pattern312 requires p(c)<p(a).

The other three patterns need no extra restriction. Equal priorities
must be treated as ties, not arbitrarily separated comparator times.

## UF1. Each dyadic-band inversion graph is bipartite

Let G_q have the ORIGINAL physical inversion edges (i,j) for which
q<=j-i<2q. There is no directed path i->j->k in G_q: its two short
gaps lie in the same dyadic band, while c>=2q is executed before both.
Thus a321 pattern on these three sites would violate UP3. No vertex
can have both a neighbor to its left and a neighbor to its right.
Nonisolated vertices therefore partition into sources (only right
neighbors) and sinks (only left neighbors).

## UF2. The coordinate orders are strong bipartite orders

Suppose i<k<j<l, and (i,l),(k,j) are G_q edges. Their extreme lengths
imply that ALL four source-to-sink distances lie in [q,2q). Write
a=x_i,b=x_k,c=x_j,d=x_l, so a>d and b>c.

If a<b, the triple (i,k,l) is231. Its long gap l-i is LATER than
l-k in the increasing within-band priority, contrary to UP3.
Hence a>b. If c<d, the triple (i,j,l) is312, again with its long
gap later than the short source-to-sink gap, also impossible.
Consequently

    a>b>c>d.

In particular the other two rectangle edges (i,j),(k,l) are present.
Thus coordinate order on sources and on sinks is a strong ordering:
crossed edges force the entire rectangle. This proof uses the true
priority and ordinary comparisons, not an arbitrary relabeling.

Every cycle in a graph with this strong ordering contains a4-cycle.
For example take a shortest cycle of length at least6, its leftmost
source i, its two neighboring sinks j<l, and the other cycle neighbor
k of j. Then k>i and the crossed edges (i,l),(k,j) force (k,l), a
chord (or an already present4-cycle), contradicting shortestness.

## UF3. The remaining extremal question is genuinely global

It would suffice to prove that an original permutation satisfying UP3
on ALL N physical sites cannot have a G_q four-cycle. By UF2 such a
cycle would consist of positions i<k<j<l with

    j-k>=q,  l-i<2q,  x_i>x_k>x_j>x_l.                 (UF-open)

The four selected sites ALONE do not contradict UP3. The intermediate
physical sites and their actual ranks must be used. It would be wrong
to delete these sites, freely reindex them, or assume a generic sparse
set with this four-point geometry is impossible.

If UF-open is excluded, each G_q is a forest, hence the WHOLE all-unit
history has W=Inv(x)<=N ceil(log2 N). This is a conditional implication,
not a proved bound at this checkpoint. It still would not establish an
ordinary mixed-input cost bound for this word.

## UF4. Fresh discovery computations and a decisive ordinary boundary

One-time Z3 Optimize with all distinct integer ranks and all UP3 triple
constraints returned exact lower=upper maxima of initial inversions
for N4,6,8,10 equal5,10,13,19. N12 and16 timed out UNKNOWN at4 seconds;
no upper was inferred there. The N8 witness is
(3,2,6,0,7,1,5,4), and N10 witness
(4,3,7,0,5,1,9,6,8,2). Every G_q of those witnesses is a forest.
Separate SAT queries forbidding no pattern other than UP3 and demanding
a band four-cycle were UNSAT for (N,q)=(8,4),(12,4),(16,8),(24,8).
Two more specified quadruples were UNSAT: N26 sites0,1,24,25 atq16,
and N34 sites0,3,28,33 atq16. These are proof-discovery calibrations
only, not a general certificate for UF-open.

The actual ordinary word itself is QUADRATIC on a simple input:
for N=2q take

    x=(2q-2,2q-4,...,0 | 2q-1,2q-3,...,1).

The q-pass is inert, and then every q+a pass in increasing a performs
all q-a exchanges, each of GLOBAL numeric span1. The top band alone
costs q(q-1)/2. The subsequent smaller-gap part contains nonunit
exchanges, so this does not contradict a whole-history all-unit theorem.
It DOES exclude any ordinary O(NlogN) bound, or logarithmic arbitrary-
label-transposition stability, for this particular priority. There is
no refund for moves already spent at the top band.

The purpose of UF1--UF3 is to isolate real cross-scale constraints on
unit traffic and then find a priority whose mixed history is also paid.
No final goal, comparisons, ordinary upper, or proof completion follows
from the graph reduction. Research continues.

## UF5. The complete all-unit bound is now proved without the forest conjecture

There is a simpler all-size argument which closes the desired all-unit
price. It does NOT close UF-open's stronger forest claim, and does not
need that claim.

First, every CONTIGUOUS subarray of an UP3-admissible original input
inherits UP3: physical translation preserves every gap and every
priority, and rank standardization preserves all comparison patterns.
In every such subarray its minimum is among its first SIX positions.
To prove this, suppose its minimum is at relative position p>=6.
Consider positions p-6,p-5,p-4. Both pairs followed by the minimum
have long/right-short gaps6,5 or5,4, respectively. These two gaps
belong to the SAME dyadic band [4,8), with the longer one LATER.
If the first two keys of either triple were increasing, the triple
would be231, which UP3 forbids. Hence

    x_(p-6)>x_(p-5)>x_(p-4).

These are three CONSECUTIVE physical sites, giving321 with equal
short gaps1. Its long gap2 cannot be strictly between two equal
priorities. UP3 again forbids it. This proves the minimum assertion
on every actual contiguous subarray. The numerical ranks need not
be consecutive in that subarray.

## UF6. Only six distances per dyadic band can be initial inversions

Take ANY initial inversion (i,j), put g=j-i, and let q be its dyadic
band: q<=g<2q. For every k with i+q<=k<j, suppose x_k<x_j.
Then (x_i,x_k,x_j) has pattern312. Its long gap g and left gap
k-i belong to the same band [q,2q), so p(g)>p(k-i), contrary to
UP3's required p(g)<p(k-i). Thus x_k>x_j for every such k.

Consequently x_j is the strict minimum of the CONTIGUOUS original
subarray [i+q,j]. By UF5 this minimum is at relative position at
most5, proving

    (i,j) initially inverted => q<=j-i<=min(q+5,2q-1).  (UF6)

No intermediate state, independent rank optimizer, projected rank
law, or assumed forest is used. This is a restriction on the ONE
original ordinary input compatible with the ENTIRE all-unit word.

There are at most six possible inversion distances in every dyadic
band and at most N pairs at each distance. UP3 therefore yields the
fully proved complete-history result

    W=Inv(x)<=6N ceil(log_2 N)                         (UF7)

whenever ALL actual successful exchanges of this complete word have
GLOBAL numeric span1. N1 is vacuous, and the same inequality covers
all other finite lengths directly. The word includes all gap requests
below the original N; no array padding or free acquisition appears.

## UF7. Why this is a cross-scale theorem and what still needs payment

The upper uses tiny-gap priorities4,5,6 and1,2 to constrain initial
inverse edges at EVERY large dyadic scale. It cannot be recovered by
applying a separate all-unit lemma to each band: the descending-paired
input in UF4 really has a quadratic unit-only top-band bill. That
input's later nonunit exchanges are exactly why its original pattern
need not satisfy UP3 for the COMPLETE history.

The same counterexample excludes ordinary complexity improvement for
this priority. A proposed mixed extension must price the actual
changes in physical comparison indicators caused by nonunit exchanges;
it cannot apply UF7 just to the selected unit subhistory after deleting
those exchanges. In particular a uniform O(log span) label-stability
claim for this word is false, since it would contradict UF4's ordinary
quadratic fee. The six-distance restriction is therefore a positive
whole-history compatibility theorem and a calibration for future
priority/recourse designs, not the final unrestricted upper.

No additional sample or frozen verifier was needed for UF5--UF7: the
proof is the explicit UP3 argument above. The research continues on
mixed actual traffic and different priorities; this local-class closure
does not permit ending the long-term goal turn.
