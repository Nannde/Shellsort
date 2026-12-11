# Actual adjacent-rank lineage regeneration pays successful moves

2026-10-11. Independent specialization of the existing inversion/tree
flux ideas (manuscript Sections 111 and 114), with a new purpose: retain
actual rank-neighbor birth identities that distinguish cheap reversal
from expensive half-rotation despite initial Fourier-profile domination.
Shared manuscript and earlier registered files remain unchanged.

The ledger holds for every actual successful inversion-swap trajectory,
so in particular for complete Shellsort passes in arbitrary order. It
supplies a dynamic lower interface, not a universal super-N-log-N theorem.

## 1. The moving inverse-position adjacency state

Use ranks 0,...,N-1. Let pos_x(t) be the current position of rank t, and
let edge t mean the adjacent-rank pair (t+1,t). Its inversion indicator is

    e_t(x)=1_{pos_x(t+1)<pos_x(t)}, 0<=t<N-1,
    J(x)=sum_t e_t(x).

A birth is a transition e_t:0->1 at one actual successful swap. A death
is a transition e_t:1->0. Both refer to the same fixed rank edge across
time, not merely counts or separately chosen assignments. Once an edge
dies it may later be born again, creating a new actual lineage episode.

This state is nonlinear in the position-value permutation and is not a
fixed position-linear Fourier potential. Its occupation and span may
move without any frozen child-band condition.

## 2. Exact local birth/death formula

Consider a successful swap at positions i<j with ranks a>b, and d=a-b.
For a third rank c, write 'inside(c)' for i<pos_x(c)<j before the swap.
Missing boundary neighbors are ignored.

**Theorem AL1 (exact adjacent-rank flux).** The complete edge sets are:

    births={b-1: b>0 and inside(b-1)}
                  union {a: a+1<N and inside(a+1)};     (AL1a)

    if d=1: deaths={b};                               (AL1b)

    if d>1: deaths={b: inside(b+1)}
                  union {a-1: inside(a-1)}.            (AL1c)

Every other edge keeps its orientation. Hence every swap creates at
most two adjacent-rank inversion episodes, and destroys at most two.
An adjacent-endpoint swap destroys exactly one.

Proof. Only pairs involving a or b can change relative position. If
rank c is outside the physical open interval, its relative order with
both endpoints is unchanged. If c is inside, each endpoint moves past
it. For the smaller endpoint b, neighbor b-1 creates the inversion
(b,b-1), and neighbor b+1 loses the inversion (b+1,b). For the larger
endpoint a, neighbor a+1 creates (a+1,a), while a-1 loses (a,a-1).
When d=1, the endpoints themselves are neighbors and their mutual edge
is the single death; the two inside-neighbor death cases do not occur.
For d=2 the same interior rank can cause two deaths, but these are
separate rank edges. No cancellation is hidden between identical edges:
the listed birth and death sets are disjoint. QED.

Thus only the current positions of the endpoints' at most four rank
neighbors are needed to update this flux. The total initial Fourier
magnitudes do not identify these actual local events.

## 3. Regeneration is a paid reserve on any ordering

Let W be the total swaps until the identity. Let B be total births,
D total deaths, and M_1 the number of swaps with endpoint rank span one.
Telescope the actual edge indicators:

    D-B=J(initial).                                   (AL2)

AL1 bounds D<=2W-M_1. Therefore

    W>=(J(initial)+B+M_1)/2.                           (AL3)

More generally, on any actual trajectory interval with states x,y,

    W_interval >=[J(x)-J(y)+B_interval+M_1,interval]/2. (AL4)

The numerator is nonnegative because it equals D+M_1. Disjoint temporal
intervals can be summed. An edge episode may be charged again after
its death only if a new birth actually occurs. Repeating the same
window or copying its initial reserve is not permitted.

If all swaps in a sorting interval have rank span one, D=W exactly,
so

    W=J(initial)+B.                                  (AL5)

This gives a stage-dependent exact nonlinear ledger in that case,
and a universal factor-two lower for mixed spans. No physical-gap
factor, pass count, or failed comparisons appears.

The factor two is sharp: for N=2k+1 reverse under full descending gaps,
all k successful swaps have rank span at least two, B=0 and
J(initial)=2k. AL3 gives exactly k. For even N=2k it also gives exact k
because J(initial)=2k-1 and M_1=1.

## 4. The profile-domination pair becomes dynamically distinguishable

Use N=2k and the full descending word. The already established
half-rotation actual orbit has every swap rank span one. Its initial
rank-neighbor inversion count is only one, the edge (k,k-1).

The closed states from manuscript Proposition 114.1 give directly

    J(pre gap h)=min(h,N-h)=:m_h.

At stage h there are m_h adjacent-endpoint swaps and therefore m_h
deaths. The next state's adjacency count is m_(h-1), with m_0=0.
All the initial adjacent-rank inversion edges of that pass die once:
their number J(pre)=m_h equals the number of adjacent-endpoint swaps,
and the chosen endpoint-rank pairs are disjoint. No newly born edge
can die again in the same pass, because every death belongs to one of
those initially inverted endpoint pairs. Thus the pass transmits a
literal birth wave from m_h occupied episodes to m_(h-1), rather than
only a signed net count. In particular W=sum_h J(pre gap h).
AL1/AL2 give the per-stage birth total

    B_h=m_(h-1).                                      (AL6)

This does not count fictitious new inputs: these are births on the same
closed-state actual orbit. Summation yields

    B=sum_(h=1)^(N-1)m_(h-1)=k^2-1,
    W=1+B=k^2.                                       (AL7)

In reverse, the remaining reversed middle interval has adjacency count
its length minus one. Each outer swap kills its endpoint-neighbor edges;
all birth-source neighbors lie outside the interval. Thus B=0 throughout,
M_1=1, and AL3 gives W=k exactly.

This recovers the large dynamic difference:

    same odd-character source profile,
    reverse:       (J_0,B,M_1)=(2k-1,0,1), W=k;
    half-rotation: (J_0,B,M_1)=(1,k^2-1,k^2), W=k^2.

The initial adjacency scalar alone still does not predict the cost.
The actual neighbor-episode regeneration is the new retained data.
The half-rotation lower and state formulas are existing results; the
new use is this exact inverse-position lineage certificate distinguishing
them from the cheap source-profile dominator.

## 5. Weighted neighbor episodes

Assign fixed nonnegative weights lambda_t to rank edges. Define
J_lambda=sum_t lambda_t e_t and let B_lambda,D_lambda count weighted
actual births and deaths. The exact identity is

    D_lambda-B_lambda=J_lambda(initial)-J_lambda(final).

For a swap, AL1 gives its exact weighted death price:

    d=1: lambda_b;
    d>1: lambda_b*inside(b+1)+lambda_(a-1)*inside(a-1).

Any proved upper on that price can therefore pay the weighted reserve
on arbitrary word orderings. Taking all lambda=1 yields AL3. This
weighted statement needs actual endpoint rank/neighbor geometry if it
uses a price smaller than the universal two; no independent neighbor
witness can be added to another input's births.

Birth spans have a strict local geometry: a newborn edge at b-1 has
span pos(b-1)-i<j-i; a newborn edge at a has span j-pos(a+1)<j-i.
Thus every new episode begins at a smaller physical span than its source
swap. This alone does not bound episode counts on arbitrary word order:
an already inverted rank-neighbor pair can be transported outward by a
later inversion swap while keeping its orientation. A global lineage
argument must account for that transport, rather than assuming every
future span decreases.

## 6. Edge orientations alone do not determine the next actual birth

The inverse-position information is essential, even if all adjacent-rank
orientations are retained. Take the two five-rank inputs

    x=(1,3,2,0,4),     y=(1,3,4,0,2).

Both have exactly the same initial inverted adjacent-rank edge set
{0,2}. In a full gap-2 insertion pass, each first compares its already
ordered positions 0,2, then makes the same first successful swap at
positions 1,3 with endpoint ranks (3,0). The event's physical gap,
positions, endpoint ranks, and full adjacent-edge orientation vector
are therefore identical.

For x, rank 4 is at position 4 outside the open interval (1,3), so
no adjacent edge is born. For y, rank 4 is at position 2 inside, so
edge (4,3) is born. Direct AL1 gives birth sets empty versus {3}.
This is an actual elementary event inside a complete pass, before any
other successful event changes the state; it is not an arbitrary-swap
counterexample.

Thus even the full vector e_t is insufficient to predict regeneration
from the next comparator. Local rank-neighbor positions, or an equivalent
interval-incidence datum, must also be supplied. The inverse-position
array is one exact representation; no claim is made that it is the only
minimal global encoding. The distinction concerns actual next-event
compatibility, which the initial Fourier magnitudes and orientation-only
reserve omit.

## 7. Scope and the missing universal implication

AL3 holds for all successful inversion-swap sorting trajectories, stronger
than just complete-pass Shellsort applicability. It gives a genuinely
dynamic same-input reserve that can pay actual moves and demonstrate the
benchmark gap. It does not prove large B for every full-gap ordering;
a cheap ordering may avoid many neighbor births on a particular input.

The unresolved step is to construct, for every ordering, one actual input
with J_0+B (or a weighted version) above the proposed budget. Another
possible route is to bound actual outward transport and force sufficiently
many regeneration episodes across temporal scales. Neither claim is
established here. The ledger should be used as a target for a forced
routing theorem, not as a restatement that a measured expensive orbit is
expensive.

## 8. Exact verifier

Run `python verify_agent_adjacent_rank_regeneration_61.py`.
It enumerates all inverted endpoint swaps through N=6 and verifies the
entire before/after adjacent edge sets against AL1. It then verifies
AL2--AL4 on actual arbitrary-order complete-pass histories, and checks
AL6/AL7 and reverse sharpness analytically parameterized at small sizes.
The proofs supply the infinite statements; the finite checks detect
orientation, endpoint and temporal-count errors.


Successful audit: 872 permutation assignments, 6,082 exact inverted-swap
vectors, 3,086 actual complete-pass trajectories, 63 reverse sizes and
32 even half-rotation sizes. All checks pass. The orientation-only
five-rank counterexample is additionally checked as the first successful
event of both actual gap-2 passes.
