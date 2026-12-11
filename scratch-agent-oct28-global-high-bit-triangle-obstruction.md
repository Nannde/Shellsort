# Full-prefix-held heights need not have a small uniform low-bit residual

2026-10-28. This addresses a proposed approximation step for arbitrary
ordinary heights by functions of only the low M bits in each current
base-B digit. It proves an exact obstruction to uniform approximation,
and a quantitative L2 projection lower. It does NOT obstruct a residual
payer defined through actual future edge traffic: the same example's
CURRENT complete row is literally inert.

## HT1. An endpoint-zero digit triangle

Use the true rotating word with physical ratio R>=2, B=2^t,
rho=2^r-1, R<rho+1<=B, lambda=rho-B, and arbitrary current odd unit c.
Let H be dyadic, with full base-B digits and possibly a smaller top
radix. For a digit of radix b, put

    f_b(v)=min(v,b-1-v),  0<=v<b,
    T(u)=sum_j f_(b_j)(u_j),  u modulo H.        HT1

Its endpoint values agree: f_b(0)=f_b(b-1)=0. Consequently adding ONE
encoded digit unit B^j changes T by at most one. All carried trailing
maximal digits reset between equal endpoint values; only the first
stopping digit changes, by at most one. The same is true for subtraction
and cyclic top wrap. This argument includes the partial top digit.

For every k>=1, binomial expansion of lambda^k gives

    |T(u+lambda^k B^j)-T(u)| <=(rho+1)^k.        HT2

Indeed apply the one-unit bound to each signed monomial in
(rho-B)^k B^j and sum absolute coefficients. A second bound follows
from |lambda|^k<B^k: at most k lower digits can change arbitrarily,
and the higher encoded integer changes by at most one. Thus

    |T(u+lambda^k B^j)-T(u)|
       <=k(B-1)/2+1<=kB.                       HT3

Both are uniform pointwise statements, with no sampled-phase premise.

## HT2. A quantitatively large original height held by the ENTIRE prefix

Let K be the smallest positive integer with (rho+1)^K>=B and set

    delta=H R^(K-1)/(K B),
    X(i)=i+delta T(c^(-1)i modulo H).            HT4

Every true earlier offset at physical depth k has physical cost at
least R^kH and coordinate shift lambda^k B^j modulo H. For 1<=k<K,

    R^k/(rho+1)^k
       >=R^(K-1)/(rho+1)^(K-1)
       >R^(K-1)/B >=delta/H.

For k>=K, the sequence R^k/k is nondecreasing, hence

    R^k/(kB)>=R^K/(KB)>delta/H.

Together with HT2--3 this proves

    X(i+G)-X(i)>0

for EVERY genuinely older nonzero-coordinate gap G, with its true
physical price retained. Old anchors and old places B^j>=H are
H-multiples and directly held. Thus the actual entire old prefix is
inert on this ONE original source. No prefix patch or paid stochastic
refresh is being substituted.

The actual current H-anchor is held as well. Moreover delta<H, and
every current target has coordinate shift B^j. HT1's one-unit bound
therefore gives X(i+g_j)-X(i)>=g_j-delta>0. The ENTIRE current complete
descending row is literally inert too. This fact is part of the example,
not an exception concealed in its approximation claim.

## HT3. Every low-M-bit approximation has a large uniform residual

Let M be dyadic with B>=4M. Let p be the number of FULL radix-B digits;
the partial top digit can be fixed and ignored. A low-bit approximation
is ANY function L(z_0,...,z_(m-1)) of z_j=u_j modulo min(M,b_j).

Fix all low bits at zero. For each full digit compare u_j=0 with
u_j=B/2-M, both of which have the same low bits. Their triangle values
differ by B/2-M>=B/4. Choosing these alternatives simultaneously gives
an exact within-cell oscillation at least delta p B/4. Consequently

    inf_L ||delta T-L(low bits)||_infinity
       >=delta p B/8
       =H p R^(K-1)/(8K).                      HT5

Relative to the natural low-bit row range scale H p M, the obstruction
factor is R^(K-1)/(8KM). In P86, with logR about t/logt and
log(rho+1) about sqrt(t logR), K about sqrt(logt), this factor grows
without bound when M<=R/64. Thus a uniform O(HmM) entry-residual claim
cannot follow merely from the genuine full-prefix orders.

This remains meaningful for ordinary rank heights. On a bi-infinite
slope-one H-periodic array, the sorted rank of a key of raw value x
differs from x-minus-one-common-constant by at most H: sum the H phase
families' floor-counts and resolve original-index ties. Therefore its
ordinary rank displacement differs from delta T minus a common constant
by at most H. A once-ranked finite restriction in the common bulk has
the same count formula. HT5 then loses at most H on its right side.
Taking N sufficiently larger than the height range and H supplies
such a finite bulk while preserving every strict old order.

## HT4. A quantitative L2 obstruction too

Assume B>=8M, so B/8 is an M-multiple. Conditional on ANY low-bit vector,
each full digit is independent and uniform over its congruence class.
It lies in [0,B/8) with probability 1/8 and in [3B/8,5B/8) with
probability 1/4. The triangle values in those two regions differ by at
least B/8 (B>=8). The independent-copy variance identity gives

    Var(f_B(u_j) | u_j modM)>=B^2/2048.

Hence every low-bit approximation has genuine uniform-phase MSE at least

    E[(delta T-L)^2]>=delta^2 p B^2/2048.        HT6

Its optimal residual standard deviation is therefore at least
H sqrt(p) R^(K-1)/(sqrt(2048)K). This can exceed the natural low-bit
standard-deviation scale HM sqrt(p) by the same growing factor.
It does NOT exceed the proposed total row range HmM in all production
regimes; the missing sqrt(m) must not be silently removed.

## HT5. What this does and does not decide

The old physical semigroup does not force an arbitrary ordinary height
close to the low-bit class in uniform norm or in its corresponding
natural L2 scale. A proof that first deletes all higher subdigits using
one of those small-residual assertions fails on HT4.

But this height costs ZERO moves in the current row. It therefore does
not refute a residual charge that uses actual current or future edges,
or a larger globally affordable residual allowance. Paying its mere
amplitude would be unnecessary. A successful whole-history mechanism
must keep that distinction, retain the same original trajectory, and
prove a quantitative edge or transport charge. No such general charge
is established here.

## HT6. A large actual Kendall distance from EVERY low-bit reference

There is a stronger obstruction to the existing whole-word adjacent-
numeric-rank transport bank. It uses genuinely ordinary permutations
and physical-pair discordances, so needs no raw-to-rank error estimate.

For this section take full H=B^m, B>=8M and arbitrary odd current c.
Assume

    delta mB/4>H, equivalently mR^(K-1)>4K.      HT7

For a phase a which is a multiple of M B^(m-1), use the ONE original

    X_a(i)=i+delta T(c^(-1)i-a modulo H).         HT8

All preceding held-order and current-row-inert proofs remain valid,
because their bounds are uniform in the coordinate. Translating the
top digit by a multiple of M preserves every low-bit cell exactly.

In each full digit choose u_j in [B/2,5B/8), and v_j in [7B/8,B), with
u_j==v_j modulo M. Both intervals have exactly B/(8M) choices in every
residue class. Across all m digits there are therefore exactly

    P=M^m [B/(8M)]^(2m)
     =H [B/(64M)]^m                            HT9

ordered pairs (u,v) of this kind. Every such pair lies within a single
low-bit cell and has

    T(u)-T(v)=sum_j(v_j-u_j)>=mB/4.

Include also the digitwise reflected pair

    u*=H-1-u, v*=H-1-v.

Triangle symmetry gives the SAME height drop, and u*,v* lie together in
another single low-bit cell. Their lower-half coordinates are disjoint
from the upper-half originals, so these are distinct physical pairs.

The original pair's physical residues after phase a are

    i_u(a)=c(u+a) modH, i_v(a)=c(v+a) modH.

If its positive circular physical difference is d in (0,H), the reflected
pair's positive circular difference is H-d. As a ranges over the B/M
allowed top-digit multiples, the physical translation ca modH runs
uniformly over an equally spaced grid of B/M points. For any fixed
pair, the fraction of grid translations which put its high-height
endpoint physically BEFORE its low-height endpoint differs from
1-d/H by at most M/B. For its reflected pair the corresponding fraction
differs from d/H by at most M/B. The sum is at least

    1-2M/B>=3/4.

Summing over the P original pairs and averaging proves that ONE allowed
phase a has at least 3P/4 physically forward high-to-low pairs. By HT7
their raw height drop exceeds H, whereas their physical separation is
less than H. Hence each is a STRICT ordinary inversion of X_a inside
one H-period. Each such pair is still within a single ORIGINAL low-bit
cell, because the allowed phase translation preserves those cells.

Now let the analytical reference be ANY low-bit raw height

    Y(i)=i+L(z_0(i),...,z_(m-1)(i)),
    z_j(i)=(c^(-1)i modulo H)_j modulo M.        HT10

For two physical positions in the same low-bit cell, Y is strictly
increasing in physical position, regardless of L's size or signs. Thus
all selected pairs are ordered in Y and inverted in X_a. Restrict both
original arrays to N consecutive sites, refine ties by original index,
and rank each ONCE. Rank-standardization preserves every selected
strict orientation. For N an H-multiple, their actual relative numeric-
label Kendall distance therefore obeys

    K_numeric(rank(X_a),rank(Y))
       >=(3/4) N [B/(64M)]^m.                  HT11

For arbitrary N>=2H, use complete periods to retain the same bound with
constant 3/8. Neither a bound on L nor a common finite bulk assumption
is needed: this is a direct count of strict physical-pair discordances.
The actual once-ranked X_a still holds the ENTIRE true old prefix and
the current row, so both execute with ZERO successful shifts.

In P86, log M/log B tends to zero. The factor in HT11 is

    [B/(64M)]^m=H^[1-log_B(64M)]=H^(1-o(1)).

At interior full-digit checkpoints H=N^eta, eta>0 fixed, this is an
N^(1+eta-o(1)) lower on the once-bank distance to EVERY low-bit model,
far above an N polylog(N) residual allowance. This rules out obtaining
the proposed whole-history upper by approximating arbitrary full-prefix
images with one low-bit model and paying only the existing §307 Kendall
bank. It does NOT lower the actual current cost, which is exactly zero,
or rule out a more selective paid residual based on actual future edges.

The same obstruction persists in P87's polynomial-R example. With
B=h0^(1/4+o(1)), R=h0^(1/100+o(1)) and M=R/64, its distance factor is
H^(0.96-o(1)); K tends to five and HT7 holds for all sufficiently large
full-digit checkpoints. As above, this is a conditional statement at
full-digit checkpoints, not an assertion that every N's physical scale
progression contains one at every prescribed interior fraction.

Fresh exact HT6 audit: four full-digit cases with arbitrary odd units
1,137,515,531441 and H up to2^20 enumerate the exact P pairs and every
allowed top-phase translation. They verify same-original-low-bit-cell
membership, complement averaging and 131326 strict actual physical
discordance margins. All checks exit zero. These are in the same
`scratch-agent-oct28-global-high-bit-triangle-obstruction.py` and JSON
as HT1--4; the proof of HT11 is independent of fitting those finite cases.

An additional literal ordinary audit uses N=262144,B=64,H=4096,c=137
and the same single chosen phase. It ranks X_a once and separately
ranks one nonconstant low-bit raw reference once, then computes the
ACTUAL relative numeric-label permutation's Kendall distance by an
independent Fenwick inversion count. The measured distance is
1799594815, above the selected-pair lower 71680. The actual X_a executes
all eleven real prefix-and-current requests from a vacuous top boundary
with ZERO shifts and1628448 comparisons/scans. This confirms the
essential distinction on ordinary keys: very large distance to the
low-bit reference, while the physical current work remains exactly zero.
