# Actual odd-anchor fiber tails and the remaining short splices

2026-10-19 joint-history construction continuation. This pays genuine
growing subbills of the small-anchor candidate, retaining ONE ordinary
input and all helper calls. It is not a complete ordinary upper bound.

Use a DE stage q with its actual old exponential displacement moment
sum_key exp(c|position-rank|/q)<=C N. Acquire dyadic h and an admissible
odd Q in (h,2h), with q/h within a constant factor of B. Their complete
insertion calls cost O(NB), since the old footrule is O(Nq). If these
calls are recursively parent-compiled, their TOTAL cost is no greater
than the two direct calls, and their original endpoints are unchanged.

Now parent-compile the original near-q requests. Every such compiled
pass has actual gap g>=q and matching successful gates. Its entry
and endpoint are both Q-held. The old exponential displacement
moment persists through every actual inverted exchange, including
the helper calls; it is not independently bought for these entries.

## QF1. Exact Q-components are two-runner path splices

Apply the actual-gate fiber theorem FC1 with retained set S={Q}.
Its edges join successful g-gates whose sources are Q apart and
whose closed numeric intervals overlap. Consequently every component
is a finite PATH in one physical source residue modulo Q. Enumerate
one component by source positions and actual entry endpoint values:

    source p_t=p_0+tQ,     sink p_t+g,
    source value a_t>b_t=sink value,       0<=t<n.

The Q-held input and output force both sequences a_t and b_t strictly
increasing. Connectedness gives the strict proper overlaps

    b_(t+1)<a_t=b_t+delta_t,      0<=t<n-1.          (QF1)

Each component may be toggled as a WHOLE while maintaining Q-order.
Distinct components may be toggled successively in any order for this
purpose. Thus its effect can be tracked in the legal Q-runner shuffle
word and the canonical labelled chip routes; unlike an individual
nonunit micro gate, this is a genuinely Q-held-to-Q-held update.
No assertion is made that these component-by-component intermediate
states retain EVERY other old gap order.

Each component exchanges two increasing subsequences on two fixed
physical Q-runners. In the h-residue chip cycle they are consecutive
walk segments at residues p_0+tQ and p_0+g+tQ. Both original numeric
populations are retained, not replaced by an independent shuffle.

## QF2. Components with large average rank span have an actual price

Call a component average-thick when

    sum_(t<n) delta_t >= nQ/4.

All requests being considered have gap g>=q. Their TOTAL actual
numeric span, including the compiler's real exchanges, satisfies

    sum_later delta <=C Nq,

by the SAME stage-entry quadratic displacement bank: every actual
swap drops it by2g delta>=2q delta. Helper swaps only reduce that
bank further. Hence the entire number of gates in average-thick
components throughout this stage is at most

    W_average-thick <=4/Q sum_later delta=O(NB).      (QF2)

Thin individual gates inside an average-thick component are included
in this price. This is stronger than deleting thick gates and charging
a fresh long thin run to each deleted gate.

## QF3. Average-thin components have exponential length tails

Suppose sum delta_t<nQ/4 and n>=8. The entry displacement of the
sink key b_t is

    e_t=(p_0+tQ+g)-b_t.

By QF1,

    e_(n-1)-e_0
      =(n-1)Q-(b_(n-1)-b_0)
      >(n-1)Q-sum delta_t >=nQ/2.                  (QF3)

Also e_(t+1)-e_t<=Q, since b_t is increasing. Either the final
displacement is at least nQ/4, or the initial one is at most -nQ/4.
In the first case the last at least floor(n/8) displacements are
at least nQ/8; in the second case the first at least floor(n/8)
are at most -nQ/8. Thus a fixed positive fraction of this component's
ACTUAL distinct sink keys have

    |position(b_t)-b_t|>=nQ/8.

Components in a matching pass have disjoint sink keys. For any T>=8,
the persistent exponential moment therefore gives the actual tail

    sum_(average-thin components n>=T) n
        <=C N exp(-c' TQ/q).                       (QF4)

Only original entry key positions in this pass enter the estimate;
no invented Q-held intermediate state is assumed to inherit the old
DE exponential moment.

## QF4. A whole-word removal with no per-pass ambient reset

Very long compiled parents, g>C_0 q loglog q, already have their
actual O(N)-per-stage bill from the DE7 exponential runner estimate.
The remaining parent multiplier2^a3^b is at most O(loglog q), so
there are at most polylog(q) remaining actual passes requested by
stage q. Choose

    T_q=C_1 (q/Q)[log(P_q+1)+loglog(q+2)],

where P_q is that explicit remaining pass count and C_1 is a large
absolute constant. QF4 summed across the REAL P_q entries is at
most C N/(log(q+2))^2. Summing over the actual dyadic stages is O(N).
Here log P_q=O(loglog q), so

    T_q=O(B loglog q).                              (QF5)

After paying helpers, average-thick components and the already known
long-parent bill, and removing these long average-thin components,
the ONLY remaining compiled near-q work consists of Q-held-to-Q-held
two-runner splices containing at most T_q actual gates each. The
whole paid portion is

    O(N sum_active_stages B_q)+O(N log N).

This is a true paid reduction on the same ordinary history. Its
unpaid complement is not asserted smaller merely because its pieces
are small.

## QF5. The two short chip-route segments can be disjoint

For a compiled near parent g=d g_core, d=2^a3^b<=C_0 loglog q.
The primitive g_core is one original selected mixer at scale q.
If g=jQ mod h, then

    d g_core-jQ-kh=0,
    d+|j|+|k|<=C_2[B loglog q+|j|+loglog q].

This is a real nontrivial relation involving that original mixer.
The DE8 choice, extended to the extra odd Q, forbids it through
length L(q). Thus the cyclic Q-step distance between the source
and sink route segments exceeds cL(q)-C_3 B loglog q. If

    B loglog q <=c_0 L(q)

with sufficiently small c_0, then each remaining component's two
segments of length at most T_q are disjoint even with a short
endpoint buffer. Pure dyadic core requests are independently paid
by the anchor bill and are not claimed to obey the mixer condition.

This disjointness says the two runner segments do not interact
directly in their chip queues. OTHER original-runner services between
their rank times can still touch either segment. Their shared FIFO
or parking recourse remains the necessary ordinary fee obligation;
no free entropy or independent middle-service maximum is used here.

## QF6. A real extension of the rank-tree late payment

QF1's consecutive proper overlaps imply that the numeric intervals of
all n gates of a component have a CONNECTED union

    [min_t b_t,max_t a_t].

Let the smallest aligned dyadic original-rank node containing this
whole union have width2K. Its midpoint lies strictly above the lower
endpoint and at or below the upper endpoint. Connectedness implies
that at least one ACTUAL gate interval crosses that midpoint. All
component keys lie inside the node, so this selected gate has exactly
the SAME rank LCA as the whole component.

If K>=q, that selected gate is a LATE event in RT1--RT5. Different
components select different actual events. After the QF4 removals,
each remaining component has n<=T_q, and hence

    W_(short components with K>=q)
      <=sum_stage T_q W_(late,stage).               (QF6)

This pays every gate in such a component, including gates which are
individually premature. It does not just relabel those gates late.
If T_q<=T_max, the already proved same-history RT bill gives the
whole payment O(T_max N log N). For choices of B making T_max
sublinear in log N, this covered region has a strictly smaller order
than the original Nlog^2N baseline. The helper calls remain separately
paid; RT is applied only to actual remaining calls with g>=request q.

The genuine unpaid complement is now more specific: a short actual
two-Q-runner splice whose ENTIRE connected numeric union lies in a
rank node of width2K<2q, with its two chip-route segments disjoint.
Middle services from other Q-runners remain in the same actual word.
No claim is made that these last premature splices are few or can
be charged to a future gate which need not occur.
