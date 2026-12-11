# Selected-offset no-go corollary and the first odd connector payment

2026-10-10. Independent continuation of the graph/Haar note. Shared
manuscript unchanged. All assertions concern actual physical permutations
and insertion passes.

## Arbitrary selected-offset prefixes

Let h=2^L, k>=2, D=2kh, and let x be the explicit witness in
scratch-agent-graph-haar-tree-budget-61.md. Every gap in the matching
layer [kh,kh+h) fixes x. Hence any finite selected-offset word P whose
entries belong to this interval, with arbitrary subset, arbitrary order,
and even repetitions, has

    F_P x = x,     kappa_P(x)=0.

In particular the following legal descending family is excluded for every
choice of A subset {0,...,h-1}:

    Q_A = (kh+s : s in A in decreasing order),
          h,h/2,...,1.

Its exact move cost on this one common input is

    C_A(x) = 3h*binom(k,2) + h^2/4
             + (h/2)[(3k-1)log2(h)-1].                 (N1)

The right side is independent of A, its size, and its execution order
(if arbitrary-order words are allowed). The empty prefix is included.
The history before h is actual and free in moves, and the h-pass attains
R0, so d=0. The quadratic obstruction does not require an expensive
entry into the selected history class.

For fixed k and growing dyadic h,

    lim C_A(x)/D^2 = 1/(16k^2).

Thus the actual worst move cost of every member of this selected-offset
family is Omega(D^2), uniformly over A. If |A|=O(log h), the complete
schedule has O(log D) passes; the same quadratic lower still applies.
For standard insertion key comparisons, every shift has a successful
comparison, while each pass has at most D additional comparisons.
Consequently when |A|=O(log h) the comparison cost of this witness also
has leading coefficient 1/(16k^2). This is a witness lower, not an exact
worst-input leading coefficient for the full family.

No expander existence theorem is needed. The witness obeys all literal
selected offsets before taking any subset. Any connected graph or
constant-rho graph that can be formed from an admissible subset inherits
the same witness, with no extra construction assumption. To leave this
no-go family a schedule must change a scale or introduce another gap
layer; mere offset selection, ordering, or cheap entry within this
matching layer cannot suffice.

## Additional even connectors preserve the root obstruction

Insert any extra even gaps after h and before the final root pass, and
retain the standard ending 2,1. All these passes preserve the rank set
on each parity. The gap-2 pass sorts each parity chain, giving the same
state as the original dyadic schedule before gap 1. Thus regardless of
all the extra even routing,

    kappa_1 = h^2/4 + (3k-2)h/2.                      (N2)

Even connectors alone cannot remove the quadratic root cost. The
argument permits arbitrary ordering of the intervening even passes;
for a legal descending schedule they are of course inserted by size.
It does not assert this exact final cost if the gap-2 pass is deleted.

## A first odd connector must pay explicit actual inversions

Put y=F_h x and H=h/2. Let B_- be the H lowest ranks and B_+ the H
highest ranks. Their physical position sets in y are exactly

    positions(B_-) = {1,3,...,h-1},
    positions(B_+) = {D-h,D-h+2,...,D-2}.              (N3)

Indeed the lowest rank in each odd old residue belongs to B_- and sorts
to its first physical position; the highest rank in each even residue
belongs to B_+ and sorts to its last physical position.

Along every even gap-chain, membership in B_- is a prefix and membership
in B_+ is a suffix. An inverted even-gap swap cannot cross either band
boundary, so (N3) survives every sequence of even passes after h.
This permits the entire earlier dyadic tail, and extra even connectors,
with arbitrary actual within-band or middle routing.

Suppose the first subsequent odd gap is q. For a low-band token at
physical position i=2a+1, there are floor(i/q) earlier positions in its
q-chain. Because q is odd, its earlier even positions correspond to
odd backward step numbers, and are all outside B_-. Its earlier odd
positions are all inside B_-. The number of inverted pairs with this
low token is exactly ceil(floor(i/q)/2).

For a high-band token at i=D-h+2a, its later non-high positions likewise
correspond to odd forward step numbers. Their count is
ceil(floor((D-1-i)/q)/2). The numbers D-1-i run through the same odd
integers 1,3,...,h-1 as the low-band formula. These two inversion
inventories are disjoint: a low-high pair is physically in increasing
rank order, since the bands occupy the first and last h positions.
Hence the actual cost of this first odd insertion pass obeys

    kappa_q >= 2 B(h,q),
    B(h,q) = sum_{a=0}^{H-1} ceil(floor((2a+1)/q)/2),
    kappa_q >= h^2/(4q)-h/2.                         (N4)

The last estimate uses ceil(floor(t)/2)>=(t-1)/2 and
sum_{a=0}^{H-1}(2a+1)=H^2. Independently,
B(h,q)=h^2/(8q)+O(h), with an absolute O(h) bound.

For q<=C fixed, (N4) pays Omega(h^2)=Omega(D^2) on this same input
before any later connector can act. More quantitatively, if h>=4q,
then kappa_q>=h^2/(8q). If q=o(h), the first odd connector pays a
superlinear-in-D cost for fixed k. If q grows with h, this inequality
is only Omega(h^2/q), and does not establish a quadratic lower for
the altered schedule. Nor does it prove a matching total upper.

Thus the present witness yields a precise connector gate: preserving
only even gaps leaves the root cost unchanged; a bounded first odd gap
must pay a quadratic price itself; an odd first gap whose size grows
with h is an unresolved escape route. Subsequent nondivisor passes
change old-residue rank membership and require their actual routing
updates, as in the earlier conditional merge interface.

## Independent validation

The verifier verify_agent_selected_offset_connector_61.py tests arbitrary
selected-offset words on the witness, their zero move cost and actual
comparison overhead, the exact total in (N1), unchanged root cost under
extra even connectors, both invariant extreme-band position sets, the
exact binary inversion inventories in (N4), and actual first-odd-pass
move lower bounds. It samples additional random even routing as well as
legal descending schedules. Successful audit totals appear below.

Successful audit: 280 arbitrary selected-offset words, 280 actual
even-routing endings, and 2,852 first-odd connector audits.

