# Sparse square-arity entry and the cost of two naive prefix constructions

2026-10-11. Root independent continuation after the user stopped subagent
work. These are uniform routing and scoped prefix statements. They do not
construct an optimal Shellsort word and are not Lean-verified.

## 1. Only two retained gaps suffice for a square-arity router

Let r>=2, K=r^2, and d>=1 be integers. Suppose an actual N-key array is
sorted at both dK and d(r+1). Then the fixed word (dr,d) completes every
d-chain and satisfies

    W_(dr,d) <= 2 floor[N(r^2-1)/6],
    C_(dr,d) <= W_(dr,d)+(N-dr)_+ +(N-d)_+.                (SQ1)

There is no divisibility condition on N. In particular for d=1 the whole
array is sorted for O(NK) comparisons. This supplies a sparse alternative
to the full interval entry of section295, using one smaller anchor.

To prove SQ1, the input is also d*r*(r+1)-sorted, because that distance is
a positive multiple of its retained gap d(r+1). Restrict to any dr-chain.
The retained distances d*r^2 and d*r*(r+1) become r and r+1. The uniform
consecutive cubic theorem287 gives its exact finite insertion bound.
Summing chain floors gives the first floor in SQ1. A complete dr pass
preserves d(r+1)-sortedness, so its actual output, restricted to a d-chain,
is now both r-sorted and (r+1)-sorted. Applying the same theorem again
gives the second floor. This is an upper bound on successive states of
every input, not a claim that two separate worst inputs coincide.

For r=2 this is the previously studied local word(2,1) on Fix4 intersect
Fix3. The point here is the uniform square-arity statement and its input
requirements, rather than a new claim about that special case.

## 2. The sparse router can consume much less than the initial reserve

The entry pair in SQ1 can have ordinary inversion density of order r^3,
although the router costs only order r^2 per key. Apply theorem290 with
k=r+1 and t=r-1, since tk+1=r^2. The exact entry bound is

    Inv(x) <= floor[N r(r-1)(r+2)/6].                      (SQ2)

Its sharp affine source is the theorem290 source with these substituted
parameters. For N=(r+1)M and M>=r(r-1), it has

    Inv(x)=N r(r-1)(r+2)/6
          -(r+1)r(r-1)(r+2)(r^2-3)/24.                 (SQ3)

The explicit keys are

    x_((r+1)a+s)=(r+1)a-(r^2-2)s.

The boundary term divided by the leading term is
(r+1)(r^2-3)/(4N), which is at most1/2 for the stated lower bound on M.
Thus the common router's move cost on this sharp family divided by its
initial reserve is at most

    4(r+1)/(r(r+2)),                                    (SQ4)

and tends to zero. The source is fixed by every prefix whose gaps are
multiples of r+1, so simply using that column and then gap1 pays SQ3.
The extra gap r in the router is a real change of the allowed mechanism.
This argument neither requires nor asserts sharpness of the two-pass
upper SQ1.

## 3. The small anchor cannot be supplied by one cheap insertion pass

It is essential to charge the cost of establishing d(r+1)-sortedness.
Already for d=1, a single q=r+1 pass from a K=r^2-sorted input can be
quadratic in N. More generally, let K,q>=2 be coprime, N=KqT, T>=2,
and let L=N/K=qT. Define the K-sorted permutation

    x_(Ka+s)=sL+a,  0<=a<L, 0<=s<K.                     (SQ5)

In each physical q-chain, each consecutive block of K entries visits
every residue modulo K once. The chain has exactly T complete blocks.
For two such blocks in temporal order, every pair of residues s>t is
an inversion, independently of their order within either block: the
rank intervals [sL,(s+1)L) and [tL,(t+1)L) are disjoint and ordered.
There are K(K-1)/2 such pairs per pair of blocks. Therefore its actual
q-pass insertion moves, which equal the initial q-chain inversions, obey

    W_q >= q * choose(T,2) * K(K-1)/2
         = (K-1)N^2/(4Kq)-(K-1)N/4
         >= N^2/(16q).                                  (SQ6)

The final inequality uses T>=2 and K>=2. For K=r^2, q=r+1, coprimality
is automatic. Thus a direct small-anchor insertion pass is not a uniform
O(NK) prefix. SQ5 is an explicit input for the first anchor pass; it is
not asserted to remain unchanged after an arbitrary preparatory history.

## 4. Literal closure of a growing interval of bases also costs too much

Another tempting interval-entry construction would copy a Pratt-style
product closure with the growing generator set A={K,...,K+r}. Even a
fixed shallow part of that literal closure is already too large in the
critical parameter range. Suppose c sqrt(K)<=r<K for fixed c>0, and a
word contains every distinct product of exactly five members of A.
For all sufficiently large K the number of required distinct gaps is

    |A^5| >= c' K^(9/4),                                 (SQ7)

where c'>0 depends only on c.

Here is a uniform proof, independent of prime distribution in short
intervals. There are (r+1)^5 ordered factor tuples. For a fixed product P,
each of the first four factors is a divisor of P and determines the last
factor; at most tau(P)^4 ordered tuples give P. The elementary divisor
bound tau(P)<=C_epsilon P^epsilon holds for any fixed epsilon>0. For
epsilon=1/80 and P<=(2K)^5, the multiplicity is at most a constant times
K^(1/4), proving SQ7.

For completeness, the divisor bound follows by writing P=product p^a.
For all sufficiently large primes p, a+1<=2^a<=p^(epsilon*a).
For each of the finitely many remaining primes the ratio
(a+1)/p^(epsilon*a) has a finite supremum over a>=0. Multiplying those
finitely many suprema proves the claimed constant, including P=1.

Now take K=Theta(log N/loglog N). Every product in SQ7 is at most
(2K)^5=o(N), hence at most N/2 eventually. Any standard insertion pass
at such a gap makes at least N/2 actual key comparisons, on every input,
because every nonroot chain position requires its first comparison.
The word therefore costs at least

    Omega(N K^(9/4)) = omega(N(log N/loglog N)^2).          (SQ8)

This rules out that literal growing-base product closure as a matching
construction, even before accounting for moves. Arbitrary gap order,
deletion of duplicate products, and input-specific low move counts do
not change this scan lower bound. It does not exclude a selected sparse
subset of products, nonproduct gaps, or compressed histories. It does
not assert that such a closure is necessary for interval entry.

More generally, for a growing interval with |A|>=K^beta and any fixed
ell, the same proof with arbitrarily small epsilon gives
|A^ell|>=K^(beta*ell-o(1)). If K=(log N)^(a+o(1)), any fixed
ell>2/(a*beta) excludes the full ell-fold product layer by comparisons.
This general statement requires a,beta>0 fixed.

## 5. Consequence for the next construction problem

The sparse gate is more flexible than insisting on every K,...,K+r gap:
on Fix(r^2), it suffices to create r+1-sortedness cheaply and then apply
(r,1). The natural critical scale K~log n/loglog n makes the two-pass
cost O(n log n/loglog n), consistent with the earlier merger target.
But neither a single anchor pass nor the literal many-base product
closure proves a prefix of that cost. Both have explicit cost barriers
above. The remaining task is a sparse, genuinely multiscale history that
creates this smaller anchor, or a lower bound excluding such histories.
No such history or unrestricted matching bound is supplied here.

The companion verifier checks SQ1 on independent linear extensions of
the actual two-gap poset, including unequal scaled chains; SQ3 on exact
affine sources followed through both passes; and SQ6 using direct
q-chain inversion counts. The product-count proof is analytic; a finite
tuple-count check only audits its multiplicity argument.
