# Sparse digital seed acquisition with paid nonmatching interior passes

2026-10-27. Constructive continuation. This is a complete finite-N legal
module with explicit actual costs. Its currently optimized full-word bound
does not improve the known Pratt order. It changes matching-only kernels
by allowing honestly paid interior complete insertion.

## DS1. A held pair bounds the entire insertion pass

Suppose the actual entry holds B g and L g, with gcd(B,L)=1. Every g-chain
inversion has lag k not in the positive semigroup<B,L>: otherwise retained
gap order k g would forbid it. The number of positive holes is
(B-1)(L-1)/2. For each left endpoint there is at most one later physical
site at each chain lag k. Therefore the ACTUAL complete g-insertion pass
has

    W_g <= N (B-1)(L-1)/2,
    C_g <= W_g+(N-g)_+,
    scans_g=(N-g)_+.                                      (DS1)

The successful insertion swaps are exactly the initially inverted pairs
in each g-chain, even when the actual pass is not matching. No per-key
participation premise is assumed. This elementary two-generator-hole
bound is classical; the new use below is the shared digital seed layout.

## DS2. A sparse fixed seed set supplies both true parents

Fix B>=2, K=B^t, and g_j=K+B^j, j=0,...,t-1. Acquire K for real. Choose
integer r>=1. Acquire all indices divisible by r, and index t-1, as seed
gaps by exact complete kernels. Process EVERY remaining index j in
DESCENDING order, executing its single complete g_j-pass. Let a<j<b be
the endpoints of its seed cell, put u=b-j, v=j-a, u+v=b-a<=r. Both endpoint
seeds were actually acquired before processing the interior.

The exact identity

    (B^(u+v)-1) g_j
       = (B^v-1) g_b + B^v(B^u-1) g_a                      (DS2)

is a genuine positive identity. Its K coefficient on the right is
(B^v-1)+B^v(B^u-1)=B^(u+v)-1, while after dividing the power-of-B terms
byB^j the right coefficient is(B^v-1)B^u+(B^u-1)=B^(u+v)-1.
Its multiplierL=B^(u+v)-1 is coprime toB. Also descending order gives

    B g_j=g_(j+1)+(B-1)K.                                (DS3)

Hence the actual entry holds both Bg_j and Lg_j. DS1 applies with
L<=B^r-1, yielding W_g<=N(B-1)(B^r-2)/2 for each interior pass.

Every identity is an equality of POSITIVE integer combinations of already
held gaps. The upper seedb is actually held before all interiors; the
neighborj+1 is held by descending completion; both facts persist under
all actual mixed background operations. A last short seed cell uses its
own endpoints. For t=1 there is just one seed and no interior. All choices
depend only onB,t,r,N. No unheld symmetric j+s parent is used.

## DS3. Complete actual acquisition and scans

Assume a known HARD displacement capR at module entry, supplied by an
actual earlier conductor (initiallyR=N). Every requested seed/coreg>=K
can be acquired by the hard finite Pratt exact-output kernel with
m>=6R/K. Its top h>=m/3 boundary has zero moves because hg>=2R; all
remaining passes are genuinely parent-ready matching. Each seed kernel
has O(log^2(2+R/K)) passes, O(N log^2(2+R/K)) moves/comparisons/scans.
Acquire K by the same method. All later interior passes retain the hard
cap and previously held orders; DS1 pays their actual long insertions.

The seed count is at most2+ceil(t/r). Let z=log(2+R/K). The complete
module, including K, seeds, every zero boundary scan, and every interior
actual comparison therefore costs

    TOTAL <= C N [(1+t/r) z^2 + t B^(r+1)],
    scans <= C N [(1+t/r) z^2+t].                         (DS4)

It ends holding K and every g_j, exactly the same retained-order
postcondition as the full digital dictionary. Its actual array endpoint
may depend on the new order; no equality with the old ascending digital
phase is claimed or needed for the semigroup conductor.
The conductor is at most(B-1)tK by AB2, supplying a true next hard cap.

## DS4. Honest whole-word parameter consequences

This module can replace a digital dictionary whenever only its retained
semigroup/conductor postcondition is used; it cannot automatically retain
the ascending-history PE/PG interval-entropy statements. Repeating fixed
shrinking radii and finally acquiring1 yields a legal complete all-input
word. DS4 is a full actual upper bound for that word's component modules.

For constantB and z~logR=L, choose r~log_B(z^2/log z) so that B^(r+1)~z^2/log z. This
would give roughly Nt z^2/log z, a genuine local growing improvement over
paying a full z^2 kernel for every digit. But in DA one chooses R/K
polynomial in L, hence z~log L. Then r~log log L only for constantB and
t~L, whereas a shrinking phase still needs R/K larger than Bt~L. Its
phase cost is O(N L (log L)^2/loglog L), and there are Theta(L/log L)
logarithmic scale drops. This does NOT improve the established whole
O(NL^2) upper. When B~L as in the usual DA choice, log_B z is bounded
below1 and no growing seed saving is obtained.

Thus DS4 is a rigorously paid sparse-seed/nonmatching tradeoff, useful
for a future shared-word architecture; it is not a claim of sub-Pratt
ordinary all-input complexity. The relevant new feature is true parent
reuse from BOTH endpoint seeds through DS2, with complete scan payment.

## DS5. Identity verification and sharper binary-chain fee

Direct exact integer checks cover B=2,...,7, t=2,...,11, all cell endpoint
pairs and all interiorj; every DS2 identity held. For B=2 the odd multiplier
L=2^cellwidth-1 permits the sharper W_g<=N(L-1)/4:2g-order forbids a
directed path of two inversion edges, so every chain inversion vertex is
a pure source or pure sink. Only odd lags<L can invert, giving degree
at most(L-1)/2. Summing degrees gives2W<=N(L-1)/2. This optional constant
improvement does not alter DS4's growth conclusions.
