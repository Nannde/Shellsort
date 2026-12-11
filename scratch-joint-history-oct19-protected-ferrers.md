# A protected numerical projection inside one mixed Gray history

2026-10-19. Unregistered continuation of GU, not a general mixed-span
bound or a global Shellsort complexity improvement. The old rank-sweep
representation is used only as a diagnostic; it is not a new result here.
No frozen registration or old verifier was run.

Fix one complete Gray K_(m,m), m a power of two, on one ordinary set of
2m distinct keys. Physical source values decrease and sink values
increase. Let H be its actual successful-comparator graph. Let P be the
physical cross-inversion edges deleted PASSIVELY by other successful
comparators, as opposed to being the successful center itself.

The same initial cross-inversion graph I_0 partitions exactly as

    I_0 = H disjoint-union P.                              (PF1)

This follows from physical inversion monotonicity and completion. In a
success A=L_i>B=R_j, each intermediate numerical key deletes precisely
one other cross-inversion edge incident to i or j. Therefore P retains
actual common-history transport, with no independently chosen rank mask.

For ANY fixed set C of physical sites such that P has no edge with both
ends in C, the induced success graph is exactly

    H[C] = I_0[C].                                        (PF2)

Consequently H[C] is Ferrers in the INITIAL numerical source/sink token
orders of C. This is a completed real projection; it is not a claim that
an arbitrary prefix of unit successes is Ferrers. External mixed actions
are present and need no separate boundary bill in PF2.

If a=|C intersect L|, b=|C intersect R|, sort its source degrees decreasingly
as d_r. The already proved general Gray complete-rectangle capacity applies
to H[C], and gives r*d_r<=m. Hence the true mixed-history fee inside C obeys

    |H[C]| <= sum_(r=1)^a min(b,floor(m/r)) <= m H_m.       (PF3)

The ambient m is retained. In particular the sparse unit K-by-K example
with K^2 comparable to m is consistent with this result. There is no
replacement by O((a+b) log m).

## Two directly usable sufficient protection conditions

First, let D be the union of physical endpoints of every actual nonunit
success, and take C=V minus D. Every passive-deletion edge has an endpoint
in D, so PF2--3 pay all actual successes avoiding D, even though arbitrary
mixed successes occur elsewhere in the SAME execution.

Second, make an interference graph J: in each actual success, join each
endpoint to each physical-site token whose current numerical rank lies
strictly between its two endpoint ranks. Every fixed J-independent set C
is protected. Deleting all non-C tokens from the evolving inverse-rank
list shows why: a swap with no C endpoint changes nothing; with one C
endpoint it passes no other C token; with two C endpoints they are adjacent
in the induced list. Thus the clean projection performs only adjacent
opposite-type token swaps, and its two same-type token orders stay fixed.

The J condition is stronger than necessary; PF2 needs only the absence
of PASSIVE CROSS edges inside C, not all same-type interference edges.
The passive graph P is bipartite and is a single actual shared object.

## Exact mixed reduction, with its unpaid part explicit

For any vertex cover D of P,

    W <= m H_m + sum_(v in D) deg_H(v).                   (PF4)

Each success outside D is paid once by PF3; a success meeting D is
counted at least once in the second term. Minimizing that term gives a
weighted bipartite vertex-cover problem on P with vertex capacities
deg_H(v), equivalently its ordinary integral max-flow dual. The actual
H and P are fixed from the SAME complete numeric history.

PF4 is not a new general upper: choosing all sources makes its second
term W, and neither a small weighted cover nor payment of its cost has
been proved. Its useful extension beyond GU is that a whole protected
projection is paid despite all external mixed actions. The remaining
positive question is whether Gray priority forces a cheap shared cover,
or a more refined family of protected projections, using the actual
passive hook deletions and real endpoint depths. Paying a fresh m H_m
after each nonunit swap is not justified by this lemma.

## Independent check

The fresh pure scratch-joint-history-oct19-protected-ferrers.py checked
6,026 real histories, including 1,033 mixed histories with nonempty clean
success fee. It checked both the all-nonunit-endpoints deletion and a
greedy independent protected set in J, the exact initial-inversion /
induced-success equality, nested neighborhoods and every r*d_r<=m bound.
These are diagnostics; PF1--3 are proved by the shared physical deletion
identity and inherited Gray rectangle capacity.

## The static cover reduction is not the next fee theorem

The fresh diagnostic scratch-joint-history-oct19-cover-hard.py computes
the exact integer min-cut on the previously saved genuine numeric hard
sources (it reads source permutations, not old certificates). At
m=8,16,32,64,128 it gives respectively

    W               26, 72, 179, 407, 913
    minimum cover   22, 71, 178, 407, 913.

Thus even actual Gray inputs can have cover cost exactly W. No uniform
factor theta<1 can be absorbed from PF4. The protection theorem survives,
but a positive payment must retain death times and the actual priority
evolution, rather than continue to optimize this one static cover.
