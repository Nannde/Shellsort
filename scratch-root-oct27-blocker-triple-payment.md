# Blocking paths consume actual triple cancellations; sparse events have an injective successor

2026-10-27. Solo continuation of OP and DA6. Unregistered; not Lean verified.
This is a forward same-input charging theorem, not a final complexity bound.
It distinguishes a complete-pass entry rectangle from the rectangle at the
literal successful microexchange, which is essential for the claim.

## BT1. Every blocked edge forces its entire D-chain of source exchanges

Use OP's premises: x is genuinely D-sorted, the complete g-pass is a
matching, the following complete h-pass is also a matching, and

    s=g-h=mD, m>=1.

Suppose a blocked overlap edge joins g-successes starting at u and
u+mD. Denote their high and low keys by A_0,B_0 and A_m,B_m.
OP gives B_0<B_m<A_0<A_m. For every k=0,...,m, D-order implies

    A_k:=x_(u+kD) >= A_0 > B_m >= x_(u+kD+g)=:B_k.

Thus EVERY intermediate g-edge at u+kD is inverted at complete-pass
entry and is a real g-success. Under the matching premise, inverted
entry g-edges are disjoint and each is executed once. Since standard
insertion scans increasing right endpoints, these intermediate events
occur in increasing k, regardless of other disjoint comparisons.

The k<m events send A_k to site u+kD+g before event m occurs. All these
sites lie strictly INSIDE event m's physical interval:

    u+mD < u+kD+g < u+mD+g,

because g>mD. Their keys also lie strictly inside its numerical interval:

    B_m < A_k < A_m.

No such site is touched again in this g-pass, by matching. Hence event m
has at least m actual interior permutation points when it is executed.
The earlier entry rectangle may have been empty; this does not contradict
the result, since the earlier g-successes have physically imported them.

## BT2. Unique triple-token payment across the complete history

For a successful microexchange e=(A>B at i<j), write

    t(e)=#{i<k<j:B<x_k<A}

using the array IMMEDIATELY before e. Each pair(e,interior key) is one
actual triple-cancellation token. The ordinary inversion drop is
1+2t(e), with no matching assumption needed for that standard identity.

Assign to every blocked overlap edge its m tokens at the RIGHT source
event, supplied by BT1's m earlier high keys. Within one transition,
each right source has only one possible left predecessor at distance mD.
Thus its assigned tokens are distinct. In the compiled Gray record
history each source pass has at most one designated next quotient record.
Tokens cannot be reused in another transition because their source event
identity is different. Therefore on the ONE complete history

    sum_(record transitions) m_t b_t
       <= sum_(assigned right source events e) t(e)
       <= T_actual.                                      BT2

All prefixes, helpers, different residues and other bands remain present
in T_actual. Nothing is restarted at a band boundary. For a complete sorter

    T_actual=(Inv(original input)-W_total)/2.

This pays the overlap population with actual cancellation tokens rather
than a separately normalized copy of full entry quadratic energy. It is
not by itself a subquadratic upper: T_actual may be quadratic. For every
fixed M>=1 the class of blocking edges with m_t>=M has count at most
T_actual/M, without resetting this budget per transition.

OP's terminal run bound now has the legitimate shared form

    sum_blocks sum_transitions rho_t
      <= sum_blocks W_terminal + sum_transitions b_t,
    sum_transitions m_t b_t <= T_actual.

No bound on sum_blocks W_terminal or the complete scan bill is supplied
by these inequalities alone. Weighting every edge by the smallest m
without tracking the actual classes can destroy the intended gain.

## BT3. Sparse ACTUAL rectangles have a one-to-one successor charge

For any source event e in a designated transition, suppose t(e)<m.
BT1 shows it cannot have a blocked lower-key port: such a blocker would
make it the right event of an overlap edge and force t(e)>=m.
Therefore the next complete h-pass performs the actual success

    (i,i+h), with high key B and a new low key C<B.

Charge e to this successor. This assignment is INJECTIVE, not merely
load at most two. Different source starts i have different target
left sites. Equivalently the source's low key becomes the successor's
high key, and a successor has only one high endpoint. The same bound
holds over all designated transitions, since each next pass has one
designated predecessor.

Consequently the graph of these sparse-source links on actual events is
a union of directed paths: in-degree and out-degree are each at most1,
and time strictly increases. Along each linked path the numeric intervals
are adjacent and strictly descend:

    e_0:(A_0>A_1), e_1:(A_1>A_2), ...,
    A_0>A_1>A_2>... .                                  BT3

Thus there is no branching loss in this part of the mixed-rank history.
Along one path, the sum of source numeric spans telescopes to the first
high key minus the terminal high key. This is a per-path identity, not
a global packing bound for different paths, whose intervals may overlap.

Unlike the earlier MX hypothesis delta<m, t(e)<m allows a large global
numeric span, provided its actual exchange rectangle is sparse. In
particular ALL zero-rebate coarse events from DA6 are admitted whenever
their actual source pass is one of these matching record transitions.
If the DA6 rebate r(e)<m then t(e)<=r(e)<m also suffices. Higher rebate
events, non-designated passes and path terminals are still charged in
the underlying original cost; they are not omitted.

## BT4. Precise limitation of the earlier empty-rectangle diagnostics

OP's audit reported empty rectangles at COMPLETE g-PASS ENTRY. DA6's
per-event rebate and t(e) refer to the LITERAL microexchange state.
They cannot be substituted for each other. OP's examples with an empty
entry rectangle and a blocked port are consistent with BT1: earlier
same-pass sibling events import the missing keys before the right event.

The new verifier records each interior key at the actual event, confirms
all m predecessor identities and their execution times, and explicitly
checks the token injection. The old OP audit is retained without changing
the meaning of its snapshot counts.

## Reproducibility and boundary

`scratch_root_oct27_blocker_triple_payment.py` is a fresh literal runner;
it does not reuse the old source events' snapshot occupancy.1498 arbitrary
small D-sorted matching transitions through N7 pass, plus128 full compiled
Gray histories through N512. Those full histories have90217 actual moves,
740359 actual triple tokens,734 overlap edges charged to757 DISTINCT
tokens, and582 sparse source links,237 with nonunit numerical span.
All links form disjoint directed paths; maximum observed length is3,
which is finite calibration and not a general upper bound.

The entire histories satisfy90217+2*740359=1570935 initial inversions.
Comparisons1405620 and scans1333483 were executed and retained. These are
totals across the checked histories, not worst-case estimates.

The general proofs are BT1--3. Still missing are a useful packing bound
for all sparse paths, their terminal population, and the original paid
prefix/scan architecture. Neither a log-size path limit nor a new optimal
Shellsort asymptotic order is claimed. The long-term goal remains active.
