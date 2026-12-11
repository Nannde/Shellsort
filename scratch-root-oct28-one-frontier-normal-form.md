# One-frontier normal form for the unrestricted move objective

2026-10-28. This is a precise refinement of MR1, limited to successful
moves. It does not preserve comparisons or scans and does not make the
whole word decreasing.

## NF1. Construction

Let w be any fixed word that sorts every N-key input. Delete every request
after the first occurrence of gap 1; those suffix requests are identities on
every input. Delete repeated requests before that point after their first
occurrence, since complete g-sorting preserves g-order. Let P be the ordered
prefix that remains before its first gap 1, and let A be the set of gaps in P.

At the state y reached after P, let

    M={2,...,N-1}\A.

Insert all members of M immediately before the final gap 1, in strictly
decreasing numerical order. Call the resulting word w^front.

## NF2. Pointwise move dominance

The old final gap-1 pass of w, entering at the same y, performs exactly
Inv(y) successful shifts. Every inserted pass has gap h, hence every
successful exchange is an inverted transposition in the single gap-1
runner; it lowers ordinary inversion count by at least one. The final
1-pass leaves the sorted output. Therefore the appended block has at most
Inv(y) moves. The prefix P is unchanged, so

    W(w^front,x)<=W(w,x)  for every original input x.      (NF1)

The inserted order is irrelevant to this inequality; choosing descending
order gives a strict descending completion suffix. A parent-ready compiler
may then be applied if a matching representative is desired, again using
MR1 pointwise move dominance, but its order is no longer necessarily the
same descending suffix.

Consequently the unrestricted worst-case move minimax equals the minimax
over words of the form

    P followed by (all gaps not in P in descending order) followed by 1,

where P is any fixed input-independent gap prefix with no 1. This is a
move-only normal form. It does not imply that P can be reordered or that
all gaps may be put in descending order without changing the cost.

## NF3. Connection to the remaining lower-bound problem

The descending completion can be analyzed by Zang's external polynomial
potential when its entry state is unrestricted. Here its entry state is the
actual image Fix(P), so the missing theorem is a constrained-source version:
for every prefix P, either the prefix itself has a large paid cost, or Fix(P)
contains one state on which the descending complement has a large Zang
potential gap. This is exactly where binary actual-orbits, divisor atoms,
rank-residue congestion, and paid prefix history must be combined.

The normal form therefore removes arbitrary late repetitions and arbitrary
late order without claiming a false global monotonicity. It is a structural
reduction for the move lower; comparisons/scans still belong to the original
word and must be paid separately.

No frozen verifier was changed. The algebraic NF1 proof is all-N; finite
MR1 audits already checked the underlying endpoint equality and pointwise
move dominance for ordinary words through the registered small cases.

## NF4. Small exhaustive check

A fresh literal check enumerated all prefix words of length at most four with
no gap 1 and all permutations through N=7. For every 30,000+ tested word/input
pair, the front normal form produced the identical final sorted output and
never exceeded the original successful-shift count. This finite check only
validates the implementation of NF1; the all-N inequality is the inversion
monotonicity argument above.

## NF5. Explicit tail-only obstruction

The prefix P=(2,3) illustrates why NF3 must charge the prefix. Since every
integer d>=2 is a nonnegative combination of 2 and 3, a state that is both
2-sorted and 3-sorted is d-sorted for every d>=2: a d-chain comparison is a
transitive chain of 2- and 3-steps. Hence every missing gap in the descending
completion tail is inert on Fix(P), and only its final gap1 can move. The
remaining adjacent inversions are disjoint because distance-2 order is held,
so the entire completion tail has at most floor(N/2) successful shifts.
The prefix itself may be expensive on the original input. This all-N example
rules out any proof that lower-bounds the descending tail without charging
how the prefix acquired the constrained image.
