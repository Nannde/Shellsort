# Color-once recurrence of an actual numeric key pair

2026-10-19 ongoing root research. This is a proved history restriction,
not an ordinary asymptotic upper and not a reason to end the goal.
It isolates an actual use of once-only matching colors that does not
confuse balanced parallelograms with forbidden additive relations.

Consider an interval of complete insertion passes, all genuinely
matching on their actual entries, with each gap used at most once.
Every key therefore moves at most once in any one pass. All statements
below use the same fixed numeric key identities, not physical-site
labels or separately optimized inputs.

Suppose a>b exchange successfully in color g, and later the SAME pair
successfully exchanges in color h. Write d=pos(b)-pos(a). Immediately
after the first event d=-g, immediately before the second d=h.
Consequently their intervening movements satisfy the exact identity

    g+h = sum_f c_f f,             c_f in {-2,-1,0,1,2}.       (CP1)

Here f ranges strictly between the two endpoint phases. Each nonzero
coefficient comes from movements of a and/or b; its absolute value is
at most their number of participations in that phase. In particular
g,h do not occur on the right. After cancelling identical opposite
terms, (CP1) is a NONTRIVIAL signed additive relation. A commutator
g+f-g-f, whose terms cancel completely, cannot realize this recurrence.
If every such relation containing the endpoint color has total length
greater than L, the two keys have more than L-2 intervening successful
participations. This conclusion does not assert that a long path is a
large branching cone.

There is a useful precise conditional consequence. Suppose the ENTIRE
interval support has no nontrivial signed relation of total length at
most L, and put m=L-2>0. Let W be all its successes and W_K its successes
whose ORIGINAL GLOBAL numeric span is at most integer K. Each distinct
unordered pair contributes one first event, so at most NK first events
occur. For every later event, mark the movements of its two keys between
its previous and current occurrences. There are more than m marks.
For a fixed pair its marked open intervals are disjoint. A single real
exchange moves two keys; each key has at most 2K possible other numeric
partners at distance at most K. It can therefore receive at most 4K
marks over ALL those pair recurrences. Hence

    W_K <= NK + (4K/m) W.                                  (CP2)

No successive-gap order, rank displacement, or static inversion
capacity was used. The result is for a prefix as well as a full sort.
It does require genuine matching passes: in a long ordinary insertion
pass the same key can move repeatedly in one color, and CP1's coefficient
bound would fail.

Current applicability is deliberately limited. Dyadic anchors have
short additive relations. The parent-compiled expander word has them
inside every smooth tube as well. Thus CP2 cannot be applied globally
to either current candidate by calling its support dissociated. The
original DE selection excludes only relations involving a new mixer,
and only through length four; its nonmatching passes also prevent a
literal application. A useful extension must bound exceptional anchor
and same-tube recurrences on the actual history, or use a different
paid matching acquisition. Even a relation-free length
L~log(q)/loglog(q) would cover only K<<L directly, whereas the unpaid
thin region reaches K~q/log(q). CP1 supplies a correct temporal
restriction, not that missing multiscale estimate.

The companion pure script checks CP1 and the 4K load bound on fresh
ordinary parent-ready histories, including genuine repeated key pairs.
Those supports have short relations, so the script does not pretend
to verify CP2's dissociation hypothesis on Pratt words.
