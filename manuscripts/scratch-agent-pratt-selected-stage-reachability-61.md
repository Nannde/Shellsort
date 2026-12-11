# Exact attainable protected cost at any selected Pratt pass

2026-10-10. Independent analytic scratch; shared manuscript unchanged.

## Result and limits

Let K=A_h intersect [1,B) be a truncated full-Pratt birth band. Fix a
Pratt gap q with h<q<B, and let L_r be its chain lengths on K. Put

\[
 e_h(q;B)=\sum_r(L_r-1)_+,
 \qquad T_h(q;B)=\sum_r\lfloor L_r/2\rfloor.          \tag{1}
\]

There is a single internal rank assignment on K such that **every
larger-gap restricted pass is a no-op**, while the selected q-pass has
exactly T_h(q;B) swaps. Consequently

\[
 \boxed{\max_{\pi}W_h(\pi)\ge T_h(q;B)
                 \ge\tfrac12e_h(q;B).}             \tag{2}
\]

More strongly, T_h(q;B) is the exact largest cost achievable at q
among inputs whose larger-gap prefix is a no-op. It is also the
chain-matching ceiling for the q-pass on any Pratt-compatible state.
The selected pass can be any eligible pass, not only first touch.

The construction can be applied independently to every birth band,
with a possibly different selected gap q_h. The protected packing
interface therefore realizes all chosen stage optima on one global
birth-compatible input and gives

\[
 \boxed{M\ge\sum_j\Gamma_j+\sum_h T_h(q_h;B).}       \tag{3}
\]

This is a deterministic reachability result. It does not establish
uniform-random expected cost >= c E_B, or simultaneous realization of
a constant fraction of all gaps' static edges. Different selected
passes in the same band need different compatible initial assignments.
The matching static E_B=Theta(B log B loglog B) theorem alone cannot
be substituted into (3).

## Earlier-gap orders and a reversed matching are compatible

Choose a maximum matching in each q-chain, pairing consecutive
vertices alternately. Every matched edge has physical difference q.
Construct a directed graph on K with:

* each larger-gap chain's consecutive positions directed forward;
* each chosen matched edge directed backward, from u+q to u.

Every forward arc has physical increment strictly greater than q,
even when missing physical positions are omitted from a chain.
Each backward arc has decrement exactly q. Because the backward
arcs form a matching, two backward arcs cannot be consecutive in
a directed walk. Any directed cycle must contain at least as many
forward arcs as backward arcs. Its total physical increment is
therefore strictly positive, contradicting return to its start.
Thus this graph is acyclic.

Assign distinct ranks in any topological order. All earlier-gap
chains are increasing, so every earlier restricted pass is a no-op.
Every chosen matching edge is inverted at the selected q-pass input.
This proves the compatible-prefix construction without assuming
that previous sorting leaves the internal input distribution uniform.

## Why the selected pass has exactly the matching cost

For a birth band and an earlier gap q>h, its intersection with each
q-chain is a contiguous interval. Indeed, if v and v+kq are in A_h,
then closure of S_{>=h} includes every intermediate v+tq; if any
intermediate were already in S_{>h}, closure by the earlier coin q
would put v+kq there too. Truncation preserves the interval property.

The completed parent gaps 2q and 3q order every pair at distance kq,
k>=2, because k is a nonnegative combination of 2 and 3, and the
intermediate q-chain vertices all belong to the band. A parent gap
is legal whenever such a pair exists below B; otherwise its constraint
is vacuous. In the constructed input these parent orders hold already
before the prefix, which is a no-op.

Therefore q-chain inversions can occur only between consecutive
vertices. Two consecutive inverted edges would violate the 2q order.
The actual inversion set is a matching, so its size on a length-L
chain is at most floor(L/2). The chosen maximum matching already
has that size. The selected pass thus pays exactly T_h(q;B).

For a chain of length L>=2,

\[
 \tfrac12(L-1)\le\lfloor L/2\rfloor\le L-1,
\]

which proves the factor-one-half relation in (2). All inversions are
disjoint adjacent-chain swaps, so sorting the chain does not create
additional inversions or extra insertion moves.

## Uniform input is not uniform after the earlier prefix

There is a small exact diagnostic at h=8. Its complete band is

\[
 A_8=\{8,17,20,26,29,35,38,47\}.
\]

The eligible passes are q=27,18,12,9, with respective static counts
2,4,4,6. Enumerating all 8! initial internal assignments gives total
protected mean 611/105, whereas E_h=16. For the final q=9 pass the
six individual swap probabilities, in physical lower-endpoint order,
are

\[
 \frac14,\quad\frac27,\quad\frac{29}{140},\quad
 \frac{29}{140},\quad\frac27,\quad\frac14.          \tag{4}
\]

Their sum is 52/35. In contrast, the selected-pass construction
attains T_h(9)=4 with the entire earlier prefix a no-op. Thus a
history-compatible stage extremizer exists, but uniform averaging
does not assign inversion probability one-half to the later edges.
This finite example is a diagnostic, not an asymptotic counterexample
to a universal positive constant fraction.

## Verification and open question

The independent verifier builds the acyclic graph, takes a topological
rank assignment, simulates the entire earlier restricted prefix, and
checks exact selected-pass equality for every tested eligible stage.
It also enumerates the h=8 distribution in (4). The proof of (2)--(3)
is analytic and independent of these finite checks.

The remaining question is temporal compatibility within a band:
can many selected stage matchings be paid by one initial assignment,
or does earlier rank mixing make the uniform mean asymptotically
smaller than the matching static inventory? Neither direction is
established here. The new result isolates that temporal issue from
single-stage feasibility: every eligible stage separately can pay
at least half its own edge inventory while its entire prefix is fixed.

Verification passed 241 selected-stage DAG constructions with 3,407 exact
target swaps and all 40,320 internal assignments at h=8. Display-math
delimiters are balanced. The matching upper is included only to certify
the construction's exact target cost; the new claim is prefix-compatible
attainability, not another static upper.
