# Ascending cores jointly pay a genuinely held small period

2026-10-19. A positive actual-history service rule for the coherent
wrap compiler. It can be imposed without changing parent deadlines
or claiming that a difference of held gaps is held.

## AP1. The literal scheduling choice

At a fixed anchor scale q, the TC compiler has cores g_i in [q,2q),
a common tube M=2^J, and actual pass blocks

    M g_i, (M/2)g_i, ..., g_i.

The true 3g_i parents come from the preceding scale, independently of
the order of cores at the current scale. Therefore sort the current
cores numerically increasingly, then execute each entire tube in its
original descending helper order. All parent certificates, exact
Q_g endpoints, matching lower passes, and FM boundary fees survive.

Suppose that the actual stage entry is additionally d-held. This
order is preserved throughout every subsequent complete gap sort.
No assumption is made on how d was acquired; its acquisition fee, if
needed, must be paid elsewhere.

## AP2. One common first request for each helper and residue

Fix a helper h=2^j and a residue r modulo d. Among all core requests
with h g_i=r mod d, the first has the smallest physical gap h g_i.
After its complete pass that gap is held, including when the pass
was already inert. Every later same-helper, same-residue request is

    h g_k=h g_i+a d,       a>=0.

It is thus genuinely held by positive addition of two already held
orders. All intermediate passes preserve those orders. Accordingly,
for each helper there are at most d passes containing any actual
successful exchange, even though all original passes are executed.
This jointly uses one actual history and all original keys; it does
not reset an input or condition on a separately chosen local image.

The total number of nonzero lower helper passes is at most

    J min(D,d).

Every lower pass is matching, so its ordinary move fee is at most
N/2. The genuinely nonmatching M g_i boundaries are paid by the
original first moment sum O(N) when M is comparable to D. Hence

    W_stage <= C N [1+J min(D,d)].                  AP1

This is independent of which keys outside a target interval moved:
there is no external-key restriction. The scans still execute all
D(J+1) passes and retain their original cost. AP1 is therefore a
service bound rather than a total comparison improvement.

## AP3. The binary priority effect is stronger

If d=2, every positive helper h=2^j with j>=1 is already held from
the start. Only direct g_i passes can move keys. All even g_i are
inert, and after the first odd g_i every larger odd g_k is held as
g_i+2a. That first odd pass has true 2g_i and 3g_i parents and is
matching. Consequently

    W_stage<=N/2

on every actual two-sorted entry. This pays the dense parity sources
that can force Theta(ND) service under descending core priority.
The difference comes from the literal legal core order, not from a
different support or a rearranged ideal matching network.

## AP4. Scope of the small-period certificate

A generic q-held input has no known smaller held d. In particular,
holding two gaps does not imply holding their gcd or their difference.
A symbolic-origin collision or a short arithmetic relation likewise
does not by itself give a true d-held current state. Applying AP1 to
such an inferred period would omit actual service.

The remaining constructive question is whether actual recurrent
contexts admit a paid small-period certificate, or whether their
failure supplies a separate source of strain or entropy. AP1 records
the common service once the certificate is genuine; it does not
assert the missing extraction.
