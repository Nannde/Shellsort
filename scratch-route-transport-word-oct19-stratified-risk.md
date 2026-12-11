# Cost-dependent witness entropy instead of uniform carry entropy

2026-10-19. Independent mutable selection research. This is a new target,
not a proved Shellsort fee or an all-N improvement. The underlying whole
rank graph, actual marker fee, and carry dual are the established ones.

For retained q,q+1, states are chip compositions z of q+1 into q slots.
A legal rank edge r moves one chip r -> r+1 modulo q. Slot0 edges are
carries; the other edges form a DAG. A carry-source state must have z0>0.

The exact number of STATES with support k is

    binom(q,k) binom(q,k-1).                          (SE1)

Indeed choose the k occupied sites, then a positive composition of q+1
into k parts. The number of CARRY-source states in that stratum is

    A_k=binom(q-1,k-1) binom(q,k-1).                  (SE2)

The first factor forces occupied slot0. Sum_k A_k=binom(2q-1,q-1), the
old total carry count. Both extremes have low description complexity:
A_1=1 and A_q=q. Most exponential entropy sits at middle support.
It is incorrect to call every full-support state exponentially numerous.

A generic adaptive power certificate is exact. Choose positive budgets
pi_e on all carries with sum pi_e<=1, and exponents r_e>0. Let R_w(e)
be the true word-dependent carry residual after a valid noncarry dual.
For a desired D>0 define

    Z_w=sum_e pi_e * (1+max(0,R_w(e))/q)^(r_e).

If a theorem supplies E Z_w<=B, some fixed word has Z_w<=B, hence

    max(0,R_w(e))/q <= (B/pi_e)^(1/r_e)-1             (SE3)

SIMULTANEOUSLY for every e. Thus taking r_e proportional to
log(B/pi_e) can give a constant threshold, if the corresponding TRUE
nonuniform moment estimates hold. A support-stratum allocation may use
pi_e proportional to [q A_k]^-1 for support k, with small changes to
make the total exactly one. This is only selection algebra, and the
moment estimates are still missing.

The known geometric-prefix obstruction to the old uniform exponent
r=kappa*q applies to a very low-complexity actual source. Replacing q
blindly by q in every layer can therefore overpay its witness entropy.
For k=O(1), SE2 only requires r=O(log q); the known probability
exp(-Theta(log^2 q)) of prescribing Theta(log q) early gaps can dominate
(1+Theta(log q))^O(log q). This observation does not prove that the
high residual remains confined to such a stratum, or that this one
known source is the only obstruction.

## The transport issue cannot be omitted

In chip coordinates noncarry edges move chips along the directed line
1 -> 2 -> ... -> q-1 -> 0. There is one DAG source, all q+1 chips at1,
and every state is reachable from it. For nonnegative edge weights and
baseline0, longest-path potentials can therefore propagate pressure
from that one sparse source through arbitrarily dense endpoint states.
Sparse ORIGIN of a maximizing path has no discriminatory content: the
unique source can be used for every endpoint. With a positive baseline,
paths may begin later, but no useful support conservation follows.

The right prospective statement must bound the actual carry residual or
provide a low-description high-cost cycle/witness, preserving the same
noncarry path and word. Counting the endpoint support alone is not yet
such a compression. In particular one cannot assign an easy sparse
risk estimate to every dense carry merely because its longest path
started sparse.

## Fresh finite calibration, explicitly not an asymptotic inference

The independent pure driver builds compositions and literal underload
matching updates without importing any old verifier. For each real word
it computes the exact noncarry longest-path potential and all carry
residuals. For q8, all24 first-band word permutations had a maximizing
carry of support at most3:15 had minimum maximizing support2,6 had3,
and3 had1. Therefore even in this tiny case support<=2 is false.

For the ascending q10 first-band word (45,46,47,48,49), maxR=20 occurs
at support2, but a full-support carry has R=10. For q4/6/8 the analogous
full-support maxima were1/3/6. These demonstrate real pressure transfer;
they do not establish a growing-q bound or a sparse-witness theorem.
The ordinary fee field is exact under the true2g,3g parents, which hold
through these first-band matching words.

Research continues on a transported, cost-dependent witness cover or a
different fixed schedule. No asymptotic bound or completed goal follows
from SE1--SE3 or the finite diagnostic.
