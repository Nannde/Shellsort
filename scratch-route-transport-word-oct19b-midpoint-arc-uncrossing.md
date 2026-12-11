# Both held midpoint boundaries give literal numerical arc uncrossing

2026-10-19. Continuing the ordinary same-label bank route. This strengthens
DM11's one-boundary transport statement. It does not claim a new whole-word
move upper: the initial arc stock can be quadratic and foreign-depth
relinking remains payable. Registered387 supplies the full-N fixed-role
baseline; the notation below is for its literal two-row subbank.

Let L_i,R_i, 0<=i<q, be one actual ordinary bank, with distinct numeric
keys and vertical q-order. Suppose both offset orders alpha and beta are
actually held, 0<=alpha<c<beta<=q, with

    h=c-alpha=beta-c.

Offset q means the genuinely held/vacuous physical gap 2q. At a
successful offset-c comparator write A=L_i>B=R_(i+c), with all values
evaluated before this matching pass. Set

    C=L_(i+h), D=R_(i+alpha).

All these indices exist. The lower held boundary gives

    C<B<A<D.                                           (AU1)

The upper held boundary additionally gives, whenever the neighbor exists,

    L_(i-h)<B, A<R_(i+c+h).                            (AU2)

The strict forms follow because keys are distinct and the comparisons
are between different physical sites. These are assertions at a complete
pass checkpoint, not inside an uncompleted insertion chain.

## The exact row-gradient update

Represent a positive h-gradient X_j>X_(j+h) by the numerical arc
(X_(j+h),X_j), drawn above the global rank line. Source A has only its
outgoing positive h-gradient: AU2 rules out an incoming positive one.
Sink B has only its incoming positive h-gradient. After the exchange,
AU2 still rules out the other two positive gradients. The two selected
arcs change exactly by

    (C,A), (B,D)  ->  (C,B), (A,D), C<B<A<D.            (AU3)

Every endpoint in AU3 is the same original numeric key throughout.
This is an actual crossed pair resolved into two disjoint arcs. It
removes overlap (B,A] twice from the rank-span inventory. In particular
with U_h(X)=sum_j (X_j-X_(j+h))_+,

    Delta[U_h(L)+U_h(R)] = 2 sum_success (A-B).         (AU4)

Two changed source sites cannot be h apart. If i and i+h both changed,
AU1 for the former gives old L_(i+h)<old L_i, while AU2 for the latter
gives old L_i<new L_(i+h)<old L_(i+h), a contradiction. The reflected
statement holds for changed sinks. Thus the selected gradient edges
are disjoint, their other endpoints are unchanged, and AU3/AU4 compose
over the whole simultaneous matching without a fictitious serial entry.

## Strict interlacing is a genuine ordinary count stock

Two arcs (a,b),(c,d), with a<b and c<d, strictly interlace if
a<c<b<d or c<a<d<b. Arcs sharing an endpoint do not strictly interlace.
Let X_h be the number of unordered strictly interlacing pairs among ALL
positive h-gradients in both actual rows. AU3 never increases the number
of interlacings with any unchanged third arc, and the two selected arcs
lose their own single interlacing. Consequently

    X_h(before)-X_h(after) >= W_c.                     (AU5)

For distinct third-arc endpoints, partition the rank line into regions
outside-left, (C,B), (B,A), (A,D), outside-right. The membership vectors
in the selected old intervals are respectively

    00, 10, 11, 01, 00;

the new vectors are

    00, 10, 00, 01, 00.

The total intersections with a third arc are the Hamming distance between
the membership vectors of its two endpoints. Every such distance stays
the same or decreases: only a middle-region endpoint changes, and its
distance to either one-coordinate region remains one while distance to
an exterior region falls from two to zero. The third arc cannot use A
or B because AU2 leaves no other positive h-edge incident to those keys.
Endpoints C,D may be shared; direct weak-boundary substitution in the
two strict interlacing predicates gives the same nonincrease.

For simultaneous AU3 moves, apply the disjoint relinkings in any order.
The two key identities being exchanged in one move occur in no selected
arc of another move, since updated sites are h-independent and all
ordinary labels are distinct. Each step therefore remains AU3 and proves
AU5 after summation. No threshold-wise independent optimizers appear.

## Remaining actual production

In a dense metric tree with q a power of two, every exact midpoint color
c has these two genuine ancestor boundaries. A subhistory consisting
only of one original metric depth therefore has one decreasing X_h and
its ordinary cost is paid by the entry X_h. Other depths can change the
h-gradient arcs and can create interlacings. Such changes are original
numeric endpoint relinkings and must be charged to those real hooks.

The static bound X_h=O(q^2) does not supply a logarithmic bank price.
Nor can independently maximal stocks be issued at every depth or scale.
The constructive opportunity is that the own-depth update is a literal
uncrossing with actual label conservation, while every foreign update
touches only the h-gradient arcs incident to its two swapped keys. A
shared weighted hierarchy or prefix-fiber certificate must price that
foreign production; AU1--AU5 alone do not do so.

Fresh literal companion scratch_route_transport_oct19b_midpoint_arc.py
generated 3,626 ordinary vertically held banks at q=2,...,49, actually
executed both boundary passes, and then executed the midpoint. All 4,586
successes satisfied AU1/AU2; every whole pass satisfied the exact AU4
identity and AU5 count bound, terminal0. These are implementation checks;
the endpoint argument above is the all-size proof.

## Exact concave endpoint energy and its thin limitation

For any increasing function f on positive integer lengths, AU3 drops the
sum of f-lengths by

    f(A-C)-f(B-C)+f(D-B)-f(D-A) >= 0.                 (AU6)

Concavity is unnecessary for the sign, since each term is a shrinkage.
At f(t)=log t this is the exact nonnegative cross-ratio logarithm

    log[(A-C)(D-B)/((B-C)(D-A))].

It may be arbitrarily small when A-B is thin compared with both outer
margins. Thus AU6 cannot replace the ordinary count loss in AU5 by an
unproved constant lower bound. Conversely AU5 can lose one crossing
even at a global-unit success. This is why actual endpoint interlacing
retains information not present in numerical span coarea alone.

## A whole depth block has frozen neighboring endpoint keys

For BFS metric depth blocks there is a stronger actual population fact.
At entry to a block with halfwidth h, every even-h offset
0,2h,4h,...,q is held. Execute any fixed order of its odd-h offsets.
Let S* be the source sites incident to ANY initially inverted edge
among those colors. If source i has such an edge to sink j, the two
even-h boundary comparisons give, whenever the neighbor exists,

    L_(i-h) < R_j < L_i,  L_(i+h) < R_j < L_i.       (AU7)

Thus every member of S* is a strict local maximum in its ENTRY h-row.
In particular S* is h-independent. The fixed-role dynamics only removes
inversions; a site outside S* never changes. Every h-neighbor of a site
in S* is consequently frozen for the ENTIRE actual depth block. Dually,
all potentially changing sinks form an h-independent subset of strict
entry local minima, and every one of their h-neighbors is frozen.

It follows that the C,D outer endpoints in AU3 are their exact depth-
ENTRY original key identities at every later success in that block.
This is stronger than proving no simultaneous adjacent updates: there
are no adjacent updated sites anywhere in the whole depth history.
Every changed site retains its one incoming/outgoing arc to the same
unchanged neighboring keys. A source repeatedly lowers its top arc
endpoint; a sink repeatedly raises its bottom arc endpoint. There is
no within-block endpoint production or relabeling of those outer keys.

The old DM11 qualification about foreign-depth hooks remains essential
between depth blocks. AU7 proves that such hooks disappear INSIDE a BFS
block; it does not pay their next-block entry stocks. An arbitrary
ancestor linear extension can mix depths and need not have AU7's frozen
entry witness identities through its whole h-subsequence.

Throughout that whole block, a changing source remains strictly above
BOTH frozen h-neighbors after each update, by AU1/AU2. A changing sink
remains strictly below both frozen h-neighbors. Hence every within-row
physical h-comparison indicator is exactly invariant across the block.
The graph of positive h-gradient physical edges is fixed once at entry;
only their numerical interval lengths and interlacings decrease. Each
source maximum has up to two incident arcs which shrink from their top,
and each sink minimum has up to two arcs which shrink from their bottom.
This does not assert invariance of other physical lags or comparison
indicators between nonneighboring active extrema.

## Each outer original-key pair witnesses at most one event in the whole band

There is a genuine cross-depth consequence in a BFS full dyadic band.
Take q=2^J and, after its q anchor, process original metric depth blocks
in increasing depth; the priority inside each block is arbitrary and
fixed. At halfwidth h=2^k, all previously executed gaps in this BAND
have v2 at least k+1. The q anchor has that property as well. Therefore
every original key retains its BAND-ENTRY physical residue modulo2h
until this block begins.

For a successful event with outer keys C,D, their physical sites are

    u=i+h,  v=q+i+c-h.

The odd-h color c gives

    v-u=q+c-2h = h modulo2h.                         (AU8)

By AU7 both outer sites stay frozen throughout the depth block. Hence
if p_0(C),p_0(D) are the SAME original keys' band-entry sites,

    v2(|p_0(D)-p_0(C)|)=k.                           (AU9)

Those original sites are different, so the valuation is defined. This
assigns the outer unordered key pair to its UNIQUE possible depth h.
Within that depth its two keys have fixed physical sites u,v; those
sites determine i=u-h and c=v-u-q+2h uniquely. A physical comparator
is executed just once, so that original outer pair witnesses at most
one actual successful exchange in the ENTIRE BFS band. Ordered pairs
also retain C<D as original numerical values.

This is an injection from actual successes to distinct original-key
pairs, with the exact 2-adic original-site stratum retained. It does
not follow for an arbitrary metric ancestor linear extension: earlier
finer depths can destroy the residue assertion used in AU9.

AU9 alone only yields a quadratic pair count. It does not turn all these
different ordered outer pairs into a logarithmic per-key bank, and a
fresh pair bank cannot be issued at each later dyadic band. The useful
new point is a cross-depth identity of the actual original endpoints,
not a completed complexity estimate.
