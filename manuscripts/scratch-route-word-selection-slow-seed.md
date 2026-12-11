# Slowly expanding seed archives make the all-size compiler subpolynomial

2026-10-17. Unregistered addendum to the finite-window factor-two theorem.
This addresses synthesis only. It does not give a new bound for the unresolved
optimum branch or transfer a uniform-INPUT mean into an ALL-input bound.

Fix rational nonnegative weights alpha,beta,gamma, not all zero. Exact finite
optimization at size n needs only repeat-free ordered subsets of gaps
2,...,n-1, appended by 1. All other gaps and repeated passes are inert or
can be deleted pointwise; the first 1 sorts, so later passes are also deleted.
There are at most e(n-2)! such words. Enumerate all n! original inputs and
run literal insertion for every word. Each run takes polynomial time in n,
and fixed rational weights need only O(log n) cost bits. Thus an exact source
archive through size m costs

    exp(O(m log m))

bit operations. No unproved local oracle is assumed.

At target N choose any computable increasing cutoff m(N) tending to infinity,
and enumerate this archive. For every admissible source n<=m(N), take
q=floor(sqrt(n)/ceil(log_2 n)), ignoring finitely many seeds with q<2 or
2q²>=n. Use the canonical U and the actual complete target grid word from
the finite-window theorem. Its rational certified price is

    D_n /(n-2q²) * N * #{q^a(q+1)^b<N}.

Count these actual grid nodes exactly and choose the smallest certified price;
there is no numerical comparison of logarithmic approximations. A Pratt
fallback handles the finite initial target range. It can also be included in
the same finite selection. The archive, output word and price depend only on
N and the fixed objective, never on the original input.

Every fixed source eventually remains available. Therefore the chosen family
inherits the infimum of the leading coefficients

    D_n /[(n-2q²) 2 ln q ln(q+1)]

over the admissible archive. In particular the factor-two regularity conclusion
is unchanged for every unbounded cutoff, however slowly it grows. The proof
is the fixed-source target limit followed by the source infimum, not an
unjustified uniform asymptotic estimate in a growing source parameter.

Take, for instance,

    m(N)=floor(sqrt(ln N)).

Then the synthesis archive costs

    exp(O(sqrt(ln N) loglog N))=N^{o(1)}.

The target grid enumeration, canonical restrictions, gap multiplication,
deduplication and exact-price comparison require only polynomially many
operations in ln N. All target gaps have O(ln N) bits. In the moves-only case
there are at most m(N) retained source gaps; the crude output size is
polylogarithmic in N, already sufficient for the claimed synthesis bound.
When beta+gamma>0, a Pratt source fallback bounds the optimal source cost
by O(n log²n), while the finite-window theorem bounds the chosen canonical
length by O(log²n). Consequently the actual emitted full word has
O(log²N) passes (or fewer); its paid scans are already included in its price.

More generally any desired fixed epsilon>0 permits cutoff
m(N)=floor(epsilon ln N/[C loglog N]) with a sufficiently large fixed C,
giving N^epsilon synthesis for large N. The sqrt-log cutoff gives the
stronger single-family subpolynomial statement without selecting epsilon.

This compiler therefore has a subpolynomial-in-N offline synthesis algorithm
and a completely explicit finite word for every N. This is logically separate
from finding a source sequence with sub-Pratt certificates. It cannot be used
to declare the all-word matching problem or either regularity branch solved.
