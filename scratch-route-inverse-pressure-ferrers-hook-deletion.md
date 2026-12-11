# A single decreasing physical Ferrers graph for the mixed history

2026-10-18. Exact positive state representation for the genuine complete
fixed-role numeric crossbar. This does not assert a bound on the number
of Gray-selected centers; that remains the full positive obligation.

At any real time let

    I_t = {(i,j): source value L_i > sink value R_j}.

All source values only decrease and all sink values only increase.
Consequently I_(t+1) is a SUBSET of I_t on the SAME physical vertices.
The graph is Ferrers at every time when rows and columns are ordered by
their CURRENT numerical values. The changing numerical orders do not
create any new physical inversion edge.

When the active gate (i,j) exchanges A=L_i>B=R_j, its removed edges are
exactly

    {(i,j'): B <= R_j' < A}
      union {(i',j): B < L_i' <= A}.

The center (i,j) belongs to both sets. Every other intermediate numerical
rank belongs to exactly one physical side and contributes exactly one
removed edge. Thus the number of edges deleted is EXACTLY

    delta = A-B,

and the initial and final cross-inversion counts satisfy the true
ordinary identity

    sum_(actual successes) delta = |I_initial|.

The endpoint is empty because all source/sink pairs were compared once;
its monotonicity is enough for the usual final-separation argument.
This count is a cross-inversion identity; it is not the original
positional Kendall inversion count and is not charged multiple times
over a Shellsort word.

In current numerical row/column order, the deleted edges are one genuine
row segment and one genuine column segment meeting at the chosen center.
The active history is therefore a monotone physical Ferrers-hook deletion
process, with the NEXT AVAILABLE center chosen by the one prescribed
Gray diagonal priority. No independent intermediate Ferrers graph is
inserted and no past deleted physical edge can regenerate.

The unit case deletes only its center and keeps both within-type token
orders fixed. The mixed case deletes a larger hook and changes those
orders by two endpoint delete/inserts, as in unit-grid.md. Thus apparent
unit-factor regeneration can be viewed instead as reordering ONE common
decreasing physical edge set. This keeps the actual deleted capacity
visible, although its total gross mass can be quadratic.

There is a simple monotone finite potential

    Phi(I) = sum_(all physical vertices v) log(1+degree_I(v)),
    Phi(initial) <= 2m log(m+1), Phi(final)=0.

Every actual hook deletion decreases Phi. It does NOT decrease it by a
fixed positive constant: an isolated unit deletion at large endpoint
degrees has decrease about 1/deg(i)+1/deg(j). Ordinary row-major schedules
can keep selecting such cheap centers and have quadratic success count.
Therefore monotonicity alone is no proof. The concrete access-lemma
target is to charge the complete Gray center sequence to this single
decreasing graph capacity (or a refined weighted version), using the
true extra hook deletions rather than paying a new Ferrers epoch after
each nonunit center.

The equal-valuation active-rectangle prohibition remains valid throughout
this mixed process, by the persistent early-diagonal numeric orders.
The all-unit harmonic argument supplies one completed limiting case.
A successful general argument must combine the prescribed Gray temporal
geometry with these monotone physical deletions, rather than use only
the static rectangle-free active graph or only the initial edge count.

## The next center is a genuine minimum-priority inversion edge

Because I_t only decreases, every previously scanned physical gate is
permanently absent from I_t: its own comparison ordered that pair, even
if it made no exchange. Thus the next successful comparator is exactly
the MINIMUM prescribed Gray-priority edge in the CURRENT graph I_t.
Edges on one diagonal commute and can use the actual scan tie order.

Conversely repeatedly selecting that true minimum edge and performing
its exact numerical hook deletion reproduces the entire original
numeric successful transcript. The no-success gates need not be
independently guessed, and no unvisited inverted edge can have an
earlier priority than the chosen center.

This is a greedy Ferrers-hook deletion process with one fixed physical
edge-priority trie. It preserves more information than just the final
rectangle-free active graph: the current hook center is certified by
the absence of ALL earlier-priority inversion edges in the same current
numerical state. Any productive Gray entropy/access argument can use
that minimum condition at every step, without introducing a free reset
or changing the original comparator schedule.

## Exact Young-diagram form and reciprocal-hook accounting

Write one letter R or L at each numerical rank according to the current
physical side of that key. A pair R at B before L at A is exactly one
cross inversion cell. These cells form the Ferrers diagram bounded by
the binary word. The cell corresponding to (A,B) has hook length

    1 + #{source ranks strictly between B and A}
      + #{sink ranks strictly between B and A} = A-B.

Exchanging those boundary letters removes a rim hook of this same
length from the Young shape. The row/column PHYSICAL labels undergo
their two actual stable endpoint insertions. Thus this is a labeled
rim-hook deletion with fixed Gray priorities, rather than an arbitrary
unlabeled sequence of partitions. The binary-boundary/rim-hook
correspondence is also the standard formulation in [Miller, Lemma1](https://www.armiller.org/Congruences.pdf).

The constructive route suggested the corresponding finite harmonic
quantity

    Psi(t)=sum_(e in I_t) 1/(current numerical span of e).

Initially, and indeed at any time, Psi<=2m H_(2m-1), since at most2m
pairs of ordinary ranks have any one positive difference. At a center
of span delta, each of its delta deleted hook edges has current span
at most delta, so the weight REMOVED is at least one. Retained edges
can increase in weight. For center values A>B their increments are

    retained row key C<B: 1/(B-C)-1/(A-C),
    retained col key D>A: 1/(D-A)-1/(D-B).

These exact increments are the remainder; ignoring them would falsely
prove a small count for ordinary row-major quadratic unit histories.
Each physical edge's span only decreases until its unique death. Its
total accumulated weight increase before death therefore telescopes to

    1/(span immediately before its death)
       - 1/(its initial span).

Consequently an honest all-history form is

    W <= sum_(initial physical edges e) 1/(span_e at death)
       = Psi(0) + total actual retained-edge weight increases.

This locates the shared Gray task in a concrete death-span measure.
The gross edge set may contain m^2 cells, so an O(m logm) bound on this
sum cannot be asserted from the initial Psi bound alone. All of its
changes refer to one actual common execution, with no independent
threshold or output selection.

## One actual mixed-hook subclass is already paid by degree entropy

At a real center let r be the number of row edges removed, ell the
number of column edges removed, and c,d the two endpoint degrees AFTER
the whole swap. Thus r+ell-1=delta. The endpoint contributions alone give

    Phi(before)-Phi(after)
       >= log(1+r/(c+1)) + log(1+ell/(d+1))
       >= log(1+(delta+1)/(c+d+2)).

All other physical vertex degrees also decrease, which proves the first
inequality. For the second, at least one of r/(c+1),ell/(d+1) is at least
their weighted mean (r+ell)/(c+d+2).

Therefore for any FIXED epsilon>0, the number of actual centers obeying

    delta+1 >= epsilon*(c+d+2)

is at most

    2m log(m+1) / log(1+epsilon).

This is a genuine ordinary all-input payment for that entire mixed-span
subclass, using ONE physical graph throughout. It holds for any gate
order and counts all interleaved outside hook deletions in the same Phi
drop; it never restarts at a run of selected centers. The continuing
Gray fee is now concentrated on hooks thin relative to their remaining
endpoint degrees. Unit events at two large degrees are the basic thin
case. The all-unit harmonic theorem pays those when the token orders
stay fixed, but its extension to interleaved mixed thin hooks remains
unproved. No bound on the number of thin hooks is implied by this
entropy inequality alone.
