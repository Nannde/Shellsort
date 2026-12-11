# Exact conductor of a completed interleaved CRT layer

Let q be an odd squarefree product of k primes p_i, put g_i=q/p_i,
and let h be a power of two. Once a common h layer of the interleaved
word is completed, the actual retained orders include

    S_h = <q, h g_1, ..., h g_k>.

Its Apéry profile modulo q is exact. Since h is invertible modulo q,
each residue has a unique CRT digit tuple 0<=a_i<p_i and

    w_r(S_h) = h sum_i a_i g_i,
    c(S_h) = h (k q - sum_i g_i) - q + 1.

Indeed reducing a coefficient of h g_i by p_i subtracts exactly h q,
which is a nonnegative q multiple. Conversely the congruence modulo p_i
forces that coefficient modulo p_i. Thus every representation has at
least the cost of this digit tuple. This argument also proves the
formula at h=1 without requiring the generators to be listed in any
particular order.

The original R=q+1 order and all previous completed layers remain held,
so the true conductor before the next common layer is at most

    min(q(q-1), 2h(kq-sum_i g_i)-q+1).

This gives a same-history displacement and quadratic-energy capacity
at the real common physical scale hq. It does not bound all the shifts
of the following layer by Nk.

## Why the other CRT coordinates do not lower a single pass's arity

Ignore R temporarily and consider the exact intermediate semigroup of
one common layer. Each direction j is either already updated to h g_j
or still at 2h g_j; q is retained throughout. For a direction i that
has not been updated, the old multiplier semigroup of g=h g_i is
exactly

    {n: n h g_i is held} = <2,p_i>.

For any j!=i, reduction modulo p_j forces the coefficient of its
generator to be divisible by p_j, because h and 2h are units modulo the
odd q. Its contribution is then a multiple of hq and can be absorbed
into the q term. The remaining i coefficient is even. Dividing by
h g_i leaves 2 and p_i, and these are genuinely retained. This works
regardless of which other prime directions have already been updated.

Hence the exact multiplier genus is (p_i-1)/2 at every direction of the
base CRT layer. Merely exposing all other digits does not improve the
individual semigroup price. Additional original R constraints can
improve the early layers; the displayed equality is explicitly for
the base semigroup without R. A positive all-history estimate for the
interleaved word must use the common numeric population across prime
directions, or a new acquisition schedule that changes this profile.

The current explicit word has k O(log q) passes and exact output
conductor O(kq). Its proven separate-pass shift bound remains
O(N log q sum_i p_i). No worst-case improvement is asserted here.
