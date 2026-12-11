# Exact adjacent-lineage span transport and a same-input complete-pass compression family

2026-10-11. Independent follow-up to the adjacent-rank regeneration ledger.
Earlier registered files and the shared manuscript are unchanged. The
new contribution is an exact outward/inward transport ledger together
with a closed actual family showing that forbidding outward transport
alone does not force episodes to survive to later smaller-gap passes.

## 1. Exact positive-span transport of persistent adjacent rank inversions

Ranks and positions are 0,...,N-1. For adjacent edge t=(t+1,t), define

    ell_t=pos(t)-pos(t+1) when the edge is inverted,
    A(x)=sum_{inverted adjacent edges t} ell_t.

Consider a successful swap of endpoint ranks a>b at i<j, gap g=j-i.
Only rank neighbors of a,b can change these edge spans. Newborn and dead
edge sets are the earlier exact AL1 sets. Newborn edges have span <g;
when a-b>1, dead edges also have span <g; when a-b=1, its endpoint
edge dies with span g.

The complete persistent inversion changes are:

    outward +g:
      edge a=(a+1,a), if a+1<N and pos(a+1)<i;
      edge b-1=(b,b-1), if b>0 and pos(b-1)>j;

    inward -g:
      edge a-1=(a,a-1), if a-b>1 and pos(a-1)>j;
      edge b=(b+1,b), if a-b>1 and pos(b+1)<i.           (OT1)

Every other surviving inverted edge keeps its span. Thus at most two
edges grow and at most two shrink per swap. The restrictions a-b>1 in
the inward list are redundant if positions are tested literally, but
make the endpoint-edge death case explicit.

Proof. If rank a is the low endpoint of edge (a+1,a) and its high neighbor
is left of i, moving a from i to j keeps the inversion and increases
its separation by g. If rank a is the high endpoint of (a,a-1) and its
low neighbor is right of j, the separation decreases by g. The two
cases for b follow by moving b from j to i. A rank neighbor inside
(i,j) changes orientation and belongs to the birth/death list. A neighbor
outside on the other side keeps a noninverted orientation. Edges involving
neither endpoint do not change. QED.

For an actual trajectory, let BirthSpan and DeathSpan be the sums of
spans at actual births and deaths. Let O and I be the total +g and -g
transport in OT1. The exact identity is

    A(final)-A(initial)=BirthSpan-DeathSpan+O-I.         (OT2)

For sorting to id,

    DeathSpan-BirthSpan=A(initial)+O-I.                 (OT3)

The analogous per-edge identity is obtained by restricting all terms
to that fixed rank edge. This tracks actual episode transport; it is
not a copy of an initial reserve or a monotonicity claim.

An edge born at span <g can subsequently grow in another inversion
swap while keeping its orientation. OT1 identifies exactly which outside
rank neighbor supplies that outward transport. Even if O=0, however,
a newborn edge can be killed indirectly by a larger-gap endpoint swap
before its own adjacent-rank endpoints are ever exchanged.

## 2. A same-input compression family with no outward transport

Take N=2k, k>=2, and the balanced half-rotation

    x=(k,k+1,...,2k-1,0,1,...,k-1).

Use the word beginning with the complete gap-k pass, followed by any
ordering of all other gaps, with 1 last. The first gap-k pass sorts x
in exactly k successful swaps, and every suffix pass is inert. Thus
this is an all-gap ordering on the same input that costs k, whereas
its full descending ordering costs k^2 by the existing half-rotation
orbit. This does not compare separately chosen witnesses.

Its closed elementary states are particularly simple. After t of the
k swaps, t=0,...,k, the values are

    x_i=i,               0<=i<t;
        k+i,             t<=i<k;
        i,               k<=i<k+t;
        i-k,             k+t<=i<2k.                   (OT4)

The t-th zero-based event exchanges ranks a=k+t and b=t at positions
i=t,j=k+t. The gap-k chains are pairs, so these events are exactly the
standard full-pass insertion events in their usual left-to-right order.
OT4 immediately proves the initial and final states and the k move cost.

The central edge t=k-1=(k,k-1) is the only initial adjacent-rank inversion.
Its initial span is 2k-1. The first swap moves rank k right by k and
shrinks this edge to span k-1; it stays at that span until the last swap
kills it indirectly by moving rank k-1 left across rank k.

For event t<k-1, rank a+1=k+t+1 lies at position t+1 inside the swap
interval and creates edge a with span k-1. For event t>=1, the previously
born edge a-1 is killed: rank a-1=k+t-1 is now at position k+t-1 inside
the interval (t,k+t). No edge b-1 is born, because rank t-1 is already
at its sorted position to the left; no other edge b is killed until
the central-edge death in the final event.

Therefore the exact full-pass totals are

    J_0=1, B=k-1, D=k, M_1=0, W=k,
    BirthSpan=(k-1)^2,
    DeathSpan=k(k-1),
    O=0, I=k.                                        (OT5)

For k=1 there is one adjacent-endpoint swap and no births, handled
separately; the formulas here concern k>=2.

OT3 checks exactly:

    k(k-1)-(k-1)^2=k-1=(2k-1)-k.

Thus all newborn episodes have strictly smaller span than their source
swap, there is **no outward growth anywhere**, yet every newborn episode
is born and dies inside the same one complete pass. Its death is
indirect, supplied by the next nonadjacent-rank endpoint swap of the
same gap. It need not survive until a later pass of its own smaller
span. The first and last events respectively establish and remove the
central residual inversion; the transient newborn edge moves up rank
space one step per event.

## 3. What the actual family rules out

The family directly invalidates these proposed shortcuts:

* assigning each newborn adjacent edge to a later smaller-gap pass,
  solely because its birth span is less than the source gap;
* assuming O=0 forces a large cross-pass birth reserve;
* treating a completed pass as if its births can only die in another
  completed pass, rather than within the same insertion trajectory;
* charging every adjacent edge episode only to the swap of its own two
  ranks, excluding the indirect deaths in AL1.

These are actual complete-pass and all-gap-word statements. They do
not rely on arbitrary transpositions, noninversion swaps, numerical
fits, or comparison overhead.

For this input, order determines whether adjacent birth episodes survive
across passes (the descending orbit) or are created and killed in a
single pass (gap k first). The local span-shrinking property alone does
not distinguish the two routings. A forced-routing theorem must control
indirect deaths and their overlap along rank space, in addition to
outward transport. The exact inverse-position and birth/death event
ledger is sufficient to expose that distinction, but no universal
large-regeneration theorem is supplied here.

This is not an upper on the worst input for the gap-k-first word. Other
inputs may be expensive. It does not show that the move-only optimum is
linear, or that every ordering can cheaply sort the half-rotation family.
It establishes an infinite actual counterexample to the specified
lineage shortcuts, on one common input and two concrete orderings.

## 4. Exact audit

Run `python verify_agent_adjacent_span_transport_61.py`.
The verifier enumerates all inverted endpoint swaps through N=6 and
checks every adjacent edge's exact birth/death span and persistent
outward/inward change. It checks OT4/OT5 for k=2,...,64 using actual
full insertion on a full-gap word. The infinite formulas above are
proved by state induction; the audit detects indexing and event errors.
