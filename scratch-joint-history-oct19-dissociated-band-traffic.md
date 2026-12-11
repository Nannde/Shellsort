# Actual thin traffic in a one-acquisition expander band

2026-10-19. Continuation after the whole-Pratt and small-anchor-column
obstructions. The live positive word is DE1 of
`scratch-route-transport-word-oct19-directed-expander-word.md`.
This note records a concrete paid class and the exact dynamic gap;
it proves no new ordinary worst-case order.

At a dyadic stage q the word executes the complete q-pass, then
the complete (q+a)-passes for a in B_q in increasing a order.
The entire old prefix stays held. Its directed-expander checkpoint
gives Qrank=sum_keys(position-rank)^2<=C N q^2. The global physical
distance support has uniform codegree. Every gap has just one
acquisition phase; a mixer is not assumed to be a matching.
Thick delta>=epsilon q traffic is already paid by actual Qrank drop.
The remaining problem is the combined thin fee of O(log q) mixers.

The ordinary O(N) price of ONE complete pass is already available
from Qrank and Cauchy: the global rank footrule F<=sqrt(N Qrank)
is O(Nq), and a g>=q pass has W_g<=2F/g. The first q-pass therefore
does not solve the stage fee. Repeating this price for every mixer
is exactly the remaining logarithmic loss.

## A full inverted cube has a genuine shared displacement price

Let g_1,...,g_d>=q, and suppose the positions

    p(epsilon)=p0+sum_(j=1)^d epsilon_j g_j

are distinct for epsilon in {0,1}^d. Assign their ACTUAL original
global numeric ranks y(epsilon). Assume that y is decreasing in
each coordinate: every cube edge is initially physically inverted.
No resampling or independent rank relabeling is allowed.

For a uniform cube vertex let P=p(epsilon), Y=y(epsilon). For each j,

    Cov(epsilon_j,Y)
      = (1/4) E_otherbits[Y(epsilon_j=1)-Y(epsilon_j=0)] <=0.

Consequently Cov(P,Y)<=0. Since the coordinates are independent,

    E(P-Y)^2 >= Var(P-Y)
                 >= Var(P)
                  = (1/4)sum_j g_j^2 >= d q^2/4.       DT1

Thus this ONE actual input cube uses at least |cube| d q^2/4 of
the ordinary Qrank bank. Its d|cube|/2 coordinate edges are paid
by at most 2 Qrank(cube)/q^2. For vertex-disjoint initially inverted
cubes the same single bank pays all of them; with bounded vertex
load the price increases only by that load. Under the DE entry
bound this is O(N) per stage.

This is stronger than counting the cube's subset positions in an
interval of width O(dq): the global rank values and their actual
opposite orientation are essential. No interpolation of imaginary
keys between the vertices is used. Directed old-q orders may impose
additional constraints, but DT1 is already a valid shared price.

## Why DT1 is not yet an arbitrary-history theorem

Sequential successful comparison gates do not form an initially
inverted cube on their original tokens. A comparator changes both
token locations, and a complete insertion phase can use its color
many times before that color disappears permanently. A path with
d successful ancestors need only have d+1 distinct ancestors; it
does not automatically have2^d. A min/max computation cone also
contains failed comparisons, whose numeric span need not be thin.
None of these can be silently replaced by the cube in DT1.

The proposed actual target is a weighted decomposition or equivalent
inequality that charges thin successful histories to initial
displacement strain like DT1, to current Qrank decreases, and to the
ONE unit pool. It must retain the original-token constraints and
the permanently held old gaps. Merely bounding each individual
key's net physical displacement cannot supply it.

Within-band ascending colors do give a useful exact geometric fact.
If a token moves right by g1 and later left by g2>g1, its new site
lies to the left of its pre-g1 site. A later right turn by g3>g2
passes its previous right endpoint. Alternating turns therefore
expand its physical envelope across DISTINCT color phases. The
increments can be as small as g2-g1; this alone does not give a
q-sized credit at every turn. Same-color insertion traffic needs
separate treatment and cannot be folded into this fact.

Growing short-relation exclusion is compatible with the construction
of B_q, but its role must also be precise. It can distinguish
different small subsets of new colors. It cannot forbid the
commutator g+h-g-h=0, whose coefficients cancel identically, and
therefore it cannot remove every physical parallelogram. Such a
parallelogram can indeed have four true successes when physical
roles change between its two color phases. The successful ancestry
or rank-orientation condition, rather than algebra alone, must
provide the missing strain or shared population price.

Finally, a q-held array alone does not force a small cube to contain
extra rank population: its vertices may all occupy different q
residues. A claimed fill bound must account for many simultaneous
rank clusters or use actual old-expander constraints. DT1 avoids
that unsupported inference. Its extension to real sequential thin
traffic is the ongoing fee obligation, not an assumed interface.

## Repeat-pair separation for arbitrary complete insertion phases

Root's CP1 repeat-pair identity was initially stated for matching
passes. It extends to arbitrary standard complete insertion passes,
provided each physical gap has just one acquisition phase. This is
applicable to the actual nonmatching DE1 word.

Fix original numeric keys A>B, and two consecutive SUCCESSFUL
comparisons of this pair, in distinct phases i<j with gaps g and f.
At the END of phase i the two keys lie in the same g-chain, which
is completely sorted. Therefore

    pos(A)-pos(B)=k g,       1<=k<=A-B.              DT2

At the START of phase j they lie in the same f-chain, since phases
preserve their own runner membership. They must initially be
inverted within that chain. Indeed the relative order of two keys
in an adjacent insertion sort changes only when that pair itself
is successfully compared, and a sorted-order pair cannot become
inverted again in the same adjacent sort. Consequently

    pos(B)-pos(A)=ell f,     ell>=1.                DT3

For each INTERMEDIATE complete phase h, let c_h be the signed net
number of B's h-moves minus A's h-moves, with right positive. Real
token positions give the exact equality

    k g+ell f=sum_(i<h<j) c_h h.                   DT4

This is a NONTRIVIAL integer signed relation: the endpoint colors
g,f never occur in the middle, and both endpoint coefficients are
positive. It cannot be an identically cancelled commutator.

Let T be the number of successful participations of either A or B
strictly BETWEEN the two compared events, retaining both endpoint
phase tails. After the first comparison the separation is g;
reaching k g by the end of that phase needs at least k-1 such
participations. Before the later comparison the positive separation
ell f must become f, requiring at least ell-1 participations in
the beginning of phase j. The middle phases contribute at least
sum_h |c_h|. These are disjoint pieces of the actual interval, so

    k+ell+sum_h |c_h| <= T+2.                      DT5

Thus if all nontrivial relations involving either endpoint mixer
have length at least L, then T>=L-2. Matching is unnecessary. A
possibly very long same-color insertion chain is charged by those
actual endpoint participations, rather than replacing k,ell by1.

For a fixed global numeric-span threshold K, intervals between
consecutive comparisons of the same pair are disjoint. A given
successful event, with its two endpoint keys, can belong to at most
4K repeat intervals whose pair span is at most K. The first such
success of a pair has at most NK possibilities. If the relation
condition is uniform L for the mixer events being counted, marking
their predecessor intervals yields

    W_(mixer,delta<=K) <= N K + [4K/(L-2)] W.     DT6

This holds on the ONE actual history, with all other successes in
the right-hand W retained. Comparisons whose two endpoints phases
are both dyadic anchors are not claimed to be relation-free; when
counting a mixer success its predecessor interval necessarily has
at least one mixer endpoint, so that exception causes no omission.

The important scope remains limited. In the growing-relation DE2
construction the available length is only of order
log(q)/loglog(q), not q. DT6 can absorb genuinely tiny rank spans
at suitable scale-dependent prices, but does not pay intermediate
thin spans such as q/logq. Intervals crossing many scales must also
use the length of their endpoint mixer's actual relation guarantee;
one cannot replace it by a fresh uniform worst value at every scale.
The remaining whole-history fee is still open.

## Whole-word absorption of a growing tiny-span spine

Root supplied a grouping which retains DT6's first-pair credit only
once per entire range of stages. DE8 of the transport note now
constructs the SAME deterministic infinite support with the
strengthened nontrivial-relation guarantee

    L(q)>=c log(q)/loglog(q)

for every sufficiently large new mixer of scale q. Group dyadic
stages according to log q:

    exp(2^j) <= q < exp(2^(j+1)).

Within such a consecutive stage group, every relation containing an
endpoint mixer has length at least L_j>=c'2^j/(j+1). This uses the
largest-scale mixer participating in the relation: it was selected
after all smaller-scale mixers in the offline construction, with
all dyadic anchors already included. Thus a nontrivial relation
cannot evade the selection guarantee by involving an older anchor.

Choose K_j=floor(epsilon*(L_j-2)/4). Apply DT6 to the WHOLE group,
not separately to each stage. Its first eligible pair costs at
most NK_j, while every further eligible mixer success has a marked
predecessor interval inside this same group. The actual marking
load is at most4K_j, giving

    W_(tiny mixers,group j) <= NK_j+epsilon W_group. DT7

There are only O(loglog N) groups and their K_j grow geometrically.
Consequently sum_j K_j=O(log N/loglog N), and the disjoint actual
groups give

    W_tiny <= O(N log N/loglog N)+epsilon W_total.  DT8

The fixed small scales not covered by the relation guarantee are
a finite tail, whose ordinary O(N) fee has an absolute constant.
Dyadic-anchor acquisition passes already have O(N) per stage from
the old Qrank bound, so all anchor fees are O(N log N). No full
ordinary stage price is presumed in DT7 or DT8.

Growing-relation selection is feasible by the same offline method
as DE2: with M=polylog(q) previously selected relevant generators,
the number of length-L forbidden values is at most(CM)^L times a
polynomial in L. Taking L=c logq/loglogq with sufficiently small c
makes this q^theta, theta<1, so it excludes a vanishing fraction
of the q candidates. Anchors larger than O(L2^L q) cannot enter a
nonzero length-L sum of the relevant smaller terms after internal
cancellations, so only O(logq+L) anchor values need be inspected.
The directed-bias selection retains its positive-probability proof.
DE8 gives explicit constants and the primitive signed-anchor bound;
DT8 therefore applies to that actual strengthened DE word. It is
not an assumed replacement of the length-four statement in DE2.

Together with thick traffic and anchor fees, DT8 can be absorbed
to reduce the ordinary open problem to the remaining mesoscopic
mixers. Their spans can be far above K_j while still far below q.
They are not charged by DT8, and the gap is not hidden in its
right-hand W_total. The purpose of this whole-history inequality
is to identify a genuinely paid growing part of the actual word,
not to claim a final improved asymptotic order.

## A discrete cross-rank-block bill for the actual stage

At the start of a DE stage fix any shift 0<=s<q and assign numeric
rank k the color c(k)=floor((k+s)/q). Keep these colors fixed through
the ENTIRE actual stage. Define the nonnegative finite potential

    Phi=sum_keys (physical-position/q-c(key))^2.

Since |k/q-c(k)|<=1 and the ordinary entry Qrank<=C N q^2,

    Phi_entry <=2 Qrank_entry/q^2+2N=O(N).          DT9

An actual inverted exchange A>B of physical gap g has exact drop

    Delta Phi=2(g/q)(c(A)-c(B)) >=0.               DT10

Thus ALL cross-color successes of the whole stage cost O(N),
including thin exchanges of adjacent ranks on opposite sides of a
chosen rank-block boundary. This is deterministic for every fixed
shift; no sampling of the input or the word is involved. Same-color
exchanges have zero drop and are not claimed to be paid.

The remaining same-color exchanges occur within rank blocks of
population at most q, and their physical gaps at least q force
their endpoints into different physical q-blocks. Large physical
displacement tails can be paid using DE7, so the uncharged core
can be viewed as several nearby physical rows for each numeric
block, with only O(N) actual cross-color endpoint changes in the
whole stage. This description by itself supplies no fresh ambient
budget per rank block or per endpoint edit. A proof must retain
the old q-order and the ascending one-acquisition color schedule
when sharing those row-bank costs. An arbitrary one-way bank with
bounded codegree is not a valid replacement: a projective-plane
incidence bank can execute all of its superlinear number of edges
under another edge order.
