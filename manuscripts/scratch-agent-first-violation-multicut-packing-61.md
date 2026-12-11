# Canonical first-violation multi-cut packing and its chronological-LCA interpretation

2026-10-10. Independent scratch; main text unchanged. This gives a concrete
certificate interface for compatible cuts. Its proof is an explicit instance
of §110 chronological rank-LCA packing, not a claimed independent asymptotic
breakthrough.

## Certificate computed from one ordered color assignment

Fix an initial ordered color word `c_0,...,c_{D-1}` with colors
`0,...,m-1`, and an arbitrary gap word `h_0,...,h_{k-1}`. Assign consecutive
rank intervals to increasing colors, with distinct within-color tie ranks.
For each boundary `1<=a<m`, its low mask is `I_a={i:c_i<a}`. These masks
are nested, hence compatible with this one rank assignment.

Let tau_a be the earliest pass j for which this **initial** binary mask is
not h_j-sorted; set tau_a=infinity if no such pass occurs. At pass j use all
active boundaries `A_j={a:tau_a=j}` and define

\[
 C_j=\#\{i<l:\ h_j\mid(l-i),\ c_i>c_l,
                 \exists a\in A_j:\ c_l<a\le c_i\}.
 \tag{M1}
\]

**Proposition.** For the one rank assignment respecting the color bands,

\[
 \boxed{\kappa_{h_j}\ge C_j\text{ for every }j,
              \qquad M_{\rm total}\ge\sum_jC_j.}
 \tag{M2}
\]

Proof: each active mask is initially sorted for every earlier pass, so its
binary projection is unchanged at the actual entry to j. All active masks
are preserved simultaneously. Their joint membership vector identifies
the interval between successive active boundaries occupied by each position.
Any position pair separated by an active boundary in the high-to-low
direction is therefore an actual rank inversion at the target entry.
Count these physical target-chain pairs **once** by their union (M1).
Complete insertion cost is the inversion count of its target chains, giving
the per-pass lower. All passes use the same input and may be summed.

Tie order inside each color is arbitrary for the proof. It is not necessary
to hold individual tokens fixed, only the active binary projections.

## Exact overlap rule and relation to the laminar theorem

For any initial inverted target pair i<l at pass j, every boundary between
its colors has tau_a<=j: that pair alone witnesses initial unsortedness at j.
Thus it is charged in (M1) if and only if

`max_{c_l<a<=c_i} tau_a=j`.

In particular each physical position pair is charged at most once across
all passes, regardless of rank span or the number of active cuts separating
its colors. Repeated words and empty masks cause no exception.

Build a binary rank-band tree by choosing, in each contiguous color range,
a boundary of largest tau, recursively. This is the Cartesian max-priority
tree on the boundary sequence. Its descendant retirement times are no later
than ancestors, and a color pair's LCA retirement is exactly the above range
maximum. A node cut is initially sorted for every earlier pass. Consequently
this tree satisfies §110's protection and retirement conditions, and its
unique-LCA charges sum to exactly the union count (M1). Equal priorities
may be tie-broken arbitrarily; infinities give uncharged nodes.

For a literal position-leaf version of §110, choose the within-color tie
ranks in increasing physical order. Refine each color leaf by a rank tree
whose internal nodes retire at pass 0. Its same-color charges at that pass
are zero, because the within-color physical order is increasing; its
retirement is no later than every intercolor ancestor. This makes the exact
score equality literal. For other within-color tie orders the proposition
(M2) remains valid, but the refinement may add charges and should not be
claimed to have exactly the same tree score. An empty pass word is the
trivial zero-score case and needs no retirement refinement.

Therefore (M2) is not a new general theorem beyond §110. It makes a usable
deterministic certificate out of an ordered color word without separately
searching over trees or assigning overlapping binary charges. The timing
of the cuts must be their first violation (or no earlier than a verified
protection interval); arbitrary independent retirement times are unsafe.

## A concrete strict same-pass gain, and an overcount counterexample

Take one final gap-1 pass on the reverse rank word `(3,2,1,0)`. All three
color boundaries activate together. Their binary inversion counts are
3,4,3, respectively. The maximum single cut gives 4; their union gives all
six actual inversions, strictly better. The raw sum 10 exceeds actual moves
6 and is invalid. Unique-LCA assignment or union counting is indispensable.

The same example is reachable after any earlier gaps >=D (which are no-ops),
or as a first target. To impose a nonempty legal protected prefix, use
`D=8, Q=(7,1)` and the input `(0,5,4,3,2,1,6,7)`. The gap-7 prefix is no-op;
the middle five ranks reverse at the final pass. Multiple cuts restricted
to that middle rank band jointly charge ten inversions, while the largest
one cut charges six. This is one input, not several separately optimized
witnesses. It is a finite demonstration of multi-cut capacity, not a cheap
arbitrary-schedule lower.

For a general prefix, an arbitrary family of individually admissible binary
ideals need not be compatible. For example on three positions with empty
history the proposed low sets `{0,1}` and `{1,2}` are both admissible masks,
but neither contains the other, so they cannot both be numeric thresholds
of any one rank assignment. Laminar rank channels avoid this by nesting
inside disjoint parent bands with one fixed global rank-band order; a density
LP must retain that simultaneous compatibility, not only local ideal tests.

## Computation and remaining gate

Given the color assignment and gap word, tau is obtained by testing each
initial cut against each earlier generator. Alternatively compute each
boundary's earliest violation while scanning target-chain position pairs.
The score can then be calculated with range-maximum queries on tau and
pair congruence. A direct finite implementation is polynomial in D, m and
the number of passes; no input enumeration is required to verify one
certificate. Optimizing the color assignment and its rank-band physical
sets remains a separate problem.

The union rule removes same-pass rank-span overcount and can improve a
single binary witness. It cannot freely overlay disjoint rank intervals on
the same physical positions at the same checkpoint: those rank bands must
occupy disjoint token/position sets, except for legitimate ancestor nesting.
It does not pay temporal rebirth after a channel retires. In particular,
the §114 half-rotation orbit may swap one adjacent rank pair many times;
this first-violation/LCA certificate still counts a static retirement and
does not become the complete orbit cost.

No lower for every short arbitrary gap word or cheap-prefix impossibility
follows. A useful multichannel result must produce compatible ordered
rank-band assignments with a large score on the actual word, or extend
the retired channels with a justified rebirth budget.
