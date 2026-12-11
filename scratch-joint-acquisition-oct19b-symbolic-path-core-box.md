# Symbolic original-interval paths have bounded net core coefficients

2026-10-19. Actual-history observation for the growing mixed-relation
selection route. It bounds CORE coefficients rather than helper path
length; no complete support-selection or final fee is asserted here.

Fix a hard-cap phase, so every actual I-key slot lies in the physical
window [min(I)-R,max(I)+R] throughout. Let I be an original contiguous
numeric interval of D keys. Attach symbolic singleton origins to its
actual entry slots. Transport a support at I--external successes and
take support unions at I--I successes, exactly as in PG4, but now
over an arbitrary whole series of complete coarse kernels.

A chosen symbolic origin path is always at an ACTUAL occupied I-slot:
transport follows the one I output, and a union gate permits choosing
either of its two I outputs. Hence its physical position always lies
in that same fixed window, even though it can switch actual key labels
at union gates. The hard-cap assertion is about slots, so it applies
to every such formal path without requiring its origin to be the
actual key carried by the slot.

Each coarse core g_i is executed in ONE contiguous kernel block and
all its helpers are multiples of g_i. For one path, its NET displacement
during that entire block equals C_i g_i for an integer C_i, and

    |C_i| <= (D+2R)/g_i <= (D+2R)/K.                 SB1

This follows from the start and end positions in the fixed window;
it has no factor for the number of helpers, bands, or union choices.
For two paths from one common origin to two slots, the coefficient
difference is bounded by twice the right side. A final direct gate
adds only its one current helper term; if the comparison is made
instead between complete coarse endpoints, its whole remaining
coefficient is included in the same window bound.

Consequently a symbolic origin collision that has a genuinely mixed
net coefficient vector produces a CORE relation with EVERY coefficient
bounded by O((D+R)/K), irrespective of the helper path length. This
is stronger than counting its formal helper terms individually.
Within-core zero-coefficient cycles are not excluded and remain real;
the unrestricted smooth helper graph is not a forest.

For DA, D=O(R) makes this coefficient box polynomial in L=log R.
The number of vectors on r prior cores is therefore (poly L)^r.
For r~L/log L that is exp(O(L)), comparable to the total candidate
range exp(Theta(L)); the constants and the diminishing digit-candidate
range matter. It is not legitimate to infer simultaneous whole-phase
or whole-word feasibility merely because each box coordinate is small.
An early sufficiently small fraction of cores can be selected against
its own bounded box; discarding or prepaying the remaining constant
fraction would recover the existing baseline. A final improvement
still requires actual sharing of those remaining costs.

There is a basic counting reason not to demand complete box freeness
at the full hard scale. There are K=B^t digit sums with coefficients
0,...,B-1, already filling the K residues modulo K. Allowing boxes
appreciably larger than B inevitably creates congruence collisions;
adding an integer K coefficient gives a genuine mixed physical
relation. In particular no support choice can remove ALL such
relations up to arbitrary coefficients of order d=R/K when d>>B.
The retained positive-generator conductor also requires coin sums
of order tB to cover K residue classes at this generator count,
by the elementary composition count binom(s+t,t). Thus the hard
window box d and the small independent digit box B are materially
different. A final symbolic-origin argument must exclude ACTUALLY
admissible collision paths using direction or numeric context; it
cannot simply assume that every integer mixed relation is absent.
