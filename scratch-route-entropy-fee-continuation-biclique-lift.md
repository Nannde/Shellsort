# A full numeric Gray biclique survives the true q,q+1 entry

2026-10-17. Exact realization lemma; no asymptotic lower is inferred from
the finite fee data. This identifies a real common-rank packing obligation
for the positive Gray fee proof, rather than an unrelated weak-entry graph.

Let k>=2, n=2k, q=4k and H=q(q-1)/2. In source coordinates take

    S={0,...,k-1},          T={k-1,...,2k-2}.

The physical sink at t is H+t. EVERY source/sink gap H+t-s is a true
first-band hole: 0<=t-s<=2k-2<n. The desired abstract numerical network
processes these complete biclique edges by reflected-Gray priority of
d=t-s in [0,n). Assign ANY distinct relative numeric order to its 2k=n
vertices. It is not assumed that all sources are larger than all sinks.

THE REALIZATION LEMMA. There exists a genuine integer q-periodic bijection
X(r+qj)=sigma_r-q a_r+qj which holds q,q+1 and whose entire first Gray
band, restricted to the selected vertices and their q-translates, is
exactly that numerical biclique network. Other keys cannot preempt a
selected interaction. Its true ordinary homogeneous fee is at least
W_biclique/q. The code's particular completion has equality in all tested
instances; the lower transfer does not require absence of outside fees.

COUNTS. Put a_r=0 for 0<=r<k and at r=q-1. For k<=r<=3k-1 use

    a_r=r-k+1-1_{r>=2k},

and set a_r=n-1 for 3k-1<=r<=q-2. The overlapping definitions agree.
Thus the ramp from S's right endpoint to the first selected sink runner
has n steps and n-1 upward count increments, separated by ONE flat step.
The selected sink runners are r=n+t in [3k-1,4k-2], and have count n-1.

For X to hold q+1, count increments are at most one. At each upward
increment a_r=a_(r-1)+1 impose sigma_(r-1)<sigma_r; other nonwrap
inequalities are strict automatically, and the wrap is strict as well.
These sigma requirements form two disjoint ramp chains, separated by
the flat step. One chain touches only the LAST selected source; the
other touches only the FIRST selected sink. No chain relates two selected
vertices. Consequently their prescribed arbitrary total numeric order,
together with these two chains, is acyclic. A topological order gives
a permutation sigma of [0,q), with the desired selected relative order.
This proves genuine q,q+1-heldness and integer bijectivity.

ISOLATION. Each selected source's actual value is sigma_s in [0,q).
Since H=(n-1)q+n, the actual value at selected sink H+t is also
sigma_(n+t), in that same interval. All band-neighbors of T on the
source side lie in [-k,2k-2]. Those outside S have actual key <0:
positive coordinates have a>=1, and negative coordinates use the previous
q-period and a>=0. Every band-neighbor of S on the sink side is H+t
with t in [0,3k-2]. Those outside T have actual key >=q: for t<k-1,
their runner count is at most n-2, and for t>2k-2 the runner wraps into
the next row while its count is zero. Thus ALL cross edges touching
one selected vertex and one unselected vertex are initially ordered.

The real long orders are held: every band gap g>=H has 2g,3g at least
the <q,q+1> conductor q(q-1). The standard fixed-role invariant says
initially ordered available edges never become inverted. Selected keys
therefore stay inside their selected initial inverse components. The
complete numerical biclique process is reproduced through the ONE true
word, with no cut-by-cut reinitialization. Its q-translated copies have
numeric ranges translated by q, so they share the same word coherently.

Ordinary finite inputs are obtained by taking long protected finite
restrictions and rank-compressing the distinct actual integer values.
Every q,q+1 order and every protected comparator decision is preserved.
The fixed boundary contributes o(N) for fixed q. Hence the periodic fee
is a legitimate lower on the all-length intrinsic ordinary price.

ACTUAL DATA, NOT AN ALL-q LOWER. The new biclique-lift.py performs the
topological completion and independently runs the true periodic matching
pass at every first-band gap. A 10000-swap local search gave, for
n=8,16,32,64, abstract fees 9,26,65,145. The actual periodic fees were
exactly W/q. In particular q=64 has density65/64 and q=128 has145/128;
the small full-graph observation Gray price=(q-1)/q does not continue.

An explicit diagnostic family with no search, S_i=2i+1 and T_j=2 bitreverse(j),
gives W=10,26,67,162,397,949,2319,5538 for n=16,32,...,2048 in the
same actual replay. No growing asymptotic law is proved here. These
numbers cannot by themselves rule out a sufficiently large absolute
linear constant, nor the full-prefix N log^b(q), b<2 target.

## Exact growing hard family, with a different rank order

The independent firstband-hard.py now provides an all-size logarithmic
lower, with pure hard_source(q) API. This is stronger than those diagnostics.
For n=2m a power of two define two abstract geometries:

    A_n: S=0..m-1, T=m-1..2m-2;
    B_n: S=0..m-1, T=m..2m-1.

Their full cross differences are within [0,n). Let r=log2(m), and assign
the source at coordinate i the rank

    2(m-1-bitreverse_r(i))+1,

and the sink at coordinate t the rank

    2(m-1-bitreverse_r(t mod m)).

Both lists together form exactly the ranks [0,n). At every binary parity
split ALL even-coordinate ranks are larger than ALL odd-coordinate ranks.
Within each parity, relative ranks reproduce this very same rule at the
smaller coordinates. Source/sink roles break the final residue tie.

Reflected Gray first processes all EVEN differences, in forward Gray
order after division by two. The two parity subproblems are independent.
For A_n they have geometries A_(n/2) and B_(n/2); for B_n both have
geometry B_(n/2). This includes their actual numeric rank order, rather
than assigning new maximizing inputs independently. At their completion
every source is smaller than every sink of the SAME parity: every cross
edge has been compared, and source values only decrease, sink values
only increase.

ALL remaining odd inverse edges therefore run from an even-coordinate
source to an odd-coordinate sink. Both groups have n/4 vertices, every
first group key is larger than every second group key, and ALL their
cross edges occur in the remaining odd phase. Its reverse order is
irrelevant: each successful swap retires both endpoints; a maximal
matching of this balanced complete biclique is perfect. The odd phase
thus makes EXACTLY n/4 swaps. The other orientation is permanently
ordered, since its sources have lower child ranks than its sinks.

Writing F_A,F_B for these SAME initialized networks gives

    F_A(n)=F_A(n/2)+F_B(n/2)+n/4,
    F_B(n)=2F_B(n/2)+n/4,
    F_A(2)=F_B(2)=1.

Consequently both exact fees are

    F_A(n)=F_B(n)= n(log2(n)+1)/4.                         (BL1)

Lift A_n by the realization lemma above, with q=2n. The genuine periodic
ordinary first-band density is at least

    rho_first(q) >= (log2(q/2)+1)/8.                       (BL2)

All input orders, real 2g/3g parents and outside numeric-key isolation are
part of the construction. Thus a uniform constant ordinary fee per Gray
first band is FALSE even at the true q,q+1 entry. This is a lower for that
specific word, not for every legal word or for the global optimum.

The new independent literal script checks q=8,16,...,1024. At every pass
it verifies the real matching parents, disjoint successful endpoints and
that a selected key NEVER exchanges with an outside key. Total selected
fees are3,8,20,48,112,256,576,1280, exactly BL1. Its first draft mistakenly
used A's sink rank list also for B; the assertion exposed this immediately.
The corrected B ranks use B's actual sink coordinates. No failed check
is counted as passed and no frozen file or verifier was run.

The positive direction must now share this logarithmic work ACROSS bands,
or use the new global one-residue sweep which changes the paid word. In
particular BL2 does not contradict the proposed CN+sqrt(N log(q) DeltaBank)
whole-block budget: this source may carry and dissipate logarithmic stock.

For a forward proof the important obligation is now concrete: the odd
packed numerical biclique can be a real dense common-rank state at the
strong entry. It cannot be discarded as an abstract graph or charged
only by a single named-key maximum. Its total recursive work must be
shared with the two parity children, or the newer global single-residue
Gray sweep must use a genuinely different joint refund mechanism.
