# A constant total dyadic kink charge for two original affine keys

2026-10-27. Independent continuation of the unrestricted lower route.
This is an all-K positive calibration, not an all-history capacity theorem.
Original CB, CI, RE and FS remain authoritative. No frozen registry or
old audit is changed.

## AK1. Statement on the one original law

Use CB's q=2^K and independent integer E_j uniform on
{0,...,L_j-1}, L_j=2^(K-j-1). Fix ANY two original physical positions
a,b, including positions in different actual q-periods. Write their
raw keys as f(E),h(E). They have the original affine forms

    f(E)=a+q sum_j chi_j(a mod q) E_j,
    h(E)=b+q sum_j chi_j(b mod q) E_j.

For each original bit matching d=(j,ell), let E,F be its paired samples,
Delta=2^ell. Sort JUST these two scalar keys in both samples and let
kappa_d(E,F) be the resulting two-site L1 contraction, divided by qDelta.
Then, simultaneously for every K and every a,b,

    sum_d E_pair kappa_d < 6.                         (AK1)

The bound is zero if a mod q=b mod q. A single comparator acting on
these two original affine key functions therefore spends less than
6/n units of CB's normalized finite-array bank. The common finite n
can be CB's declared n; nothing here replaces its boundary convention.
Every original parameter pairing is retained exactly once.

## AK2. Proof with discrete boundaries retained

Only coordinates j for which chi_j(a)=-chi_j(b) can contribute. In an
active coordinate, f(F)-f(E) and h(F)-h(E) are opposite numbers of
magnitude qDelta. Put d(E)=f(E)-h(E). The two-site contraction is zero
unless d(E) and d(F) have opposite strict signs. When they do,

    kappa_d=2 min(|d(E)|,|d(F)|)/(qDelta) <= 2.      (AK2)

Let j_* be the smallest active coordinate and L_*=L_(j_*). This is the
largest independent parameter interval actually present in d. Conditional
on all other parameters, d is an affine arithmetic progression in E_(j_*)
with step 2q in absolute value. Changing E_j by Delta changes d by
2qDelta. A sign crossing therefore confines E_(j_*) to an OPEN interval
of length Delta. Such an interval contains at most Delta integers.
The openness deals with possible ties without an extra endpoint error:
a zero endpoint gives zero contraction in AK2.

If j differs from j_*, E_(j_*) remains uniform on all L_* integers in
the j,ell pair law, so crossing probability <=Delta/L_*. If j=j_*,
the lower-bit endpoint is uniform on L_*/2 integers, and the same count
gives probability <=2Delta/L_*. Hence

    sum_d E_pair kappa_d
      <= (2/L_*) [2 sum_(ell<log2 L_*) 2^ell
                   +sum_(j>j_*, active) sum_(ell<log2 L_j) 2^ell]
      <= (2/L_*) [2(L_*-1)+sum_(j>j_*) (L_j-1)]
      < 6.

This includes L_*=1: then there are no nontrivial active bits and the
left side is zero. No continuous approximation, anti-concentration
assumption about a later state, or omitted small-interval term is used.

## AK3. A rare successful comparison cannot spend constant mass for free

Let p=P(f(E)>h(E)) under the ORIGINAL full law, for the chosen physical
orientation. For any bit matching, a sign-crossing pair has one endpoint
in this event. Since the two endpoint marginals average to the original
law, its crossing probability is also at most 2p. Combining this with
AK2 and the largest-width estimate yields

    sum_d E_pair kappa_d
      <= 2 sum_(active j,ell)
                min(2p, 2^(ell+1)/L_*).             (AK3)

In particular this is O(p[1+log_2^2(1/p)]) uniformly in K, with the
convention p log^2(1/p)=0 at p=0. To see the uniformity, group bits by
u=log2 L_*-ell. At most u active coordinates contain that resolution,
so the last sum is bounded by

    2 sum_(u>=1) u min(2p, 2^(1-u)).

Split at ceil(log2(1/p)); the low-u contribution is a quadratic finite
sum and the remaining geometric tail has order p[1+log(1/p)]. This
estimate concerns actual successful-versus-unsuccessful outcomes of
THIS comparator, not a redundant whole sorting network.

## AK4. Precisely what survives and what still has to be proved

The geometrically decreasing parameter widths remove a factor K even
though a pair of original residues can differ in K sign coordinates.
Thus naive counting of active parameters or all original bit coupons
misses a true constant aggregate anti-concentration mechanism.

The statement can be used at any chronological event ONLY if the two
current scalar functions are still these two fixed original key
functions on the FULL original law. After rough passes the original
keys occupying physical sites depend on E. Conditioning on their
identities changes the parameter law, so AK1 cannot be applied once per
resulting routing cell with the same constant for free. The number and
geometry of those cells must be paid jointly across the actual history.
This is the remaining routing-reuse obligation, now separated from the
single original-pair arithmetic charge. No K-squared universal lower
is inferred from AK1--3.

For the continuous-parameter version, each current key's gradient is one
original Walsh row; on a complete periodic state, current rows are a
permutation of all original rows. Their exact joint gradient law and
orthogonality survive every rough prefix AND final sorting. They may
constrain routing reuse, but gradients do not disappear at the terminal
state. A future argument must measure their parameter-frequency transfer
or another paid quantity, rather than claiming gradient decay.

## Fresh independent finite verification

The companion scratch-agent-oct27b-lower-affine-kink.py enumerates the
full original laws for K=2,...,5, different original residue pairs and
finite physical offsets. It explicitly sorts both two-site samples,
computes exact Fraction contractions, counts the strict sign-crossing
events separately, and checks AK1, AK2, AK3, and the sharper displayed
largest-width sum. These are new calibration checks, not an old audit
rerun or an asymptotic proof by experiment.
