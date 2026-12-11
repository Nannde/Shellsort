# Whole-word rank-block covers and the exact truncated selection certificate

2026-10-19. Mutable independent continuation; no registered theorem or old
verifier is changed. This makes one possible deterministic-selection route
quantitative. It does not prove a new Shellsort asymptotic bound.

Let E(S,N) be the ordinary N-key permutations retaining the same old gap
orders S. Fix b>=1 and partition numerical ranks into consecutive blocks
of size b, with a final shorter block. Define R_b x by assigning, within
each numerical block, its ranks increasingly in physical-site order.
The coarse rank-block code is unchanged. Therefore R_b x is a genuine
permutation, uniquely determined by that code.

## Exact retained-order and whole-word approximation

If i<j and j-i is old-held, then x_i<x_j. Their coarse block indices
are weakly ordered. Distinct blocks remain ordered after R_b; within
one block the physical stable ordering gives (R_b x)_i<(R_b x)_j.
Thus R_b maps E(S,N) INTO E(S,N), preserving every actual old order.
It is a simultaneous ordinary reference, not independently rounded
binary thresholds or a new source after each pass.

The numerical relabeling x_i -> (R_b x)_i has inversions only within
one rank block. If its actual block sizes are s_1,...,s_t, then

    K(x,R_b x) <= sum_j s_j(s_j-1)/2 <= N(b-1)/2.       (CV1)

The previously established whole-word adjacent-label Lipschitz theorem
therefore gives, for EVERY fixed complete gap word w,

    |W_w(x)-W_w(R_b x)| <= N(b-1)/2.                  (CV2)

The same holds for actual comparison cost C. This sharper CV1 avoids
replacing Kendall distance by twice its scale. There is no word-length
multiplier, no restriction on future gap order, and no periodic-source
replacement.

If all old-held distances >=C are genuinely retained, every key has
|position(A)-A|<=C-1. At a physical site i, at most

    L = 2 ceil((C-1)/b)+2

coarse numerical block labels are possible. Consequently the number M
of distinct rounded references satisfies M<=L^N. This safe product
upper permits non-bijection codes, so it needs no independence claim.
One can use the actual finite set of codes for a sharper M.

## A sufficient risk certificate that can exclude bad support atoms

Let Y be this ONE rounded reference set and R any input-independent
finite distribution on true ordinary words. For a target T and lambda>0
use the CAPPED quantity

    Z(w)=sum_(y in Y) exp(lambda min(W_w(y),T)).

If

    E_R Z(w) < exp(lambda T),                         (CV3)

then at least one supported fixed word satisfies max_Y W_w<T; hence
CV2 gives max_E W_w<T+N(b-1)/2. Indeed a word with even one reference
of cost >=T has Z(w)>=exp(lambda T). Finite conditional expectation or
exact finite minimization gives a computable selector when CV3 is proved.
A strict inequality is essential. The zero/empty rounded set is harmless.
For all-input comparison bounds use C in the same certificate and include
the entire actual word scan cost.

Capping matters logically: unlike an uncapped uniform exponential moment,
CV3 does not force a rare word with an extremely expensive input to have
that expense directly visible as exp(lambda W). It contributes at most
M exp(lambda T). This is only a valid selection interface; no estimate
establishing CV3 for a useful Shellsort law is proved here.

The identity

    E exp(lambda min(V,T))
      = 1 + integral_(0)^T lambda exp(lambda t) P(V>t) dt

holds for any nonnegative V, with the endpoint of the tail immaterial.
Thus an honest attempt at CV3 must control the SAME reference/word tails
through the entire range 0<t<T, rather than extrapolate the first moment.

## Quantitative limitation and productive next state choice

For C=Theta(q^2) and an allowed rounding error N polylog(q), choose
b=polylog(q). The product entropy remains log M=O(N log q), not O(N loglog q).
The elementary cover alone has therefore not lowered the sharp-risk
threshold. No asymptotic order improvement follows from CV1--CV3.

There is a concrete reason raw permutation entropy can be irrelevant:
partition the physical input into consecutive q-blocks, put each block's
own q consecutive numerical ranks there in ANY order, and order the
blocks numerically. Every such input holds q and q+1, indeed every lag
>=q. There are (q!)^(N/q) such sources when q divides N, but every future
word whose gaps are >=q is identically inert on ALL of them. They all
have exactly the same zero move field on that candidate prefix.
A useful reduced reference set must quotient this actual cost equivalence,
not merely count displaced input coordinates. Its equivalence must be
proved for the WHOLE proposed future word/family; raw cofinite capacity
and small sampled fees do not provide it.

Research continues with this cost-sensitive quotient/transport issue.
No deterministic matching upper, all-N order gain, or completed goal is
claimed by this note.
