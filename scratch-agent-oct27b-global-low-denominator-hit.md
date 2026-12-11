# Deterministic low-denominator weight-control set for the §518 primitive energy

2026-10-27. This is a limited derandomization lemma for the low primitive
denominators in §518. It does not control high denominators and therefore
does not give a fixed worst-case Shellsort word. An earlier draft used a
lower hit bound; that direction only lower-bounds the remaining moment and
cannot prove contraction. The valid statement below is an UPPER empirical
weight bound.

Fix an odd denominator cutoff D>=3. For h>D+4 let

    O_h={g odd:h<=g<2h},   L=|O_h|.

For odd 3<=d<=D, write

    w_h(d)=|{g in O_h:d|g}|/L.

For h>=2D^2, elementary interval counting gives

    1/(2d)<=w_h(d)<=2/d.                             (LD1)

Fix an accuracy 0<epsilon<=1/4 and choose

    K0=ceil(C epsilon^(-2) D log(2D)),   K=min(L,K0).

If K=L, take all of O_h and the claimed weight upper is exact. Otherwise
choose K odd gaps uniformly without replacement from O_h, where C is
an absolute constant enlarged below as needed. For each d<=D, the number
X_d of chosen gaps divisible by d has mean K w_h(d). Hypergeometric
Chernoff and (LD1) give

    Pr[X_d>(1+epsilon)K w_h(d)]
       <=exp(-epsilon^2 K w_h(d)/3)
       <=exp(-epsilon^2 K/(6d)).                       (LD2)

Taking C sufficiently large and union-bounding over at most D odd
denominators proves existence of a K-element set

    G_h={g_1,...,g_K} subset O_h,
    |G_h cap dZ|/K <=(1+epsilon)w_h(d),
       (3<=d<=D odd).                                 (LD3)

Define G_h deterministically as the lexicographically first set satisfying
LD3. This is input-independent and computable by finite exhaustive search;
the synthesis cost is offline and does not enter Shellsort execution.

For every binary low-mask f in the §518 class, the primitive energies

    Phi_d(f)>=0

are the exact nonnegative denominator components in the post-g-sort
moment. Therefore the contribution of denominators d<=D under the
empirical average over G_h is at most (1+epsilon) times the corresponding
low-denominator weighted sum in the §518 reference average. This statement
is simultaneous for every binary f because it compares nonnegative
coefficients Phi_d term by term; no input reset, independent modulus or
mean-law substitution occurs. The abandoned lower-hit inequality is not
used: a lower weight makes the remaining moment larger, not smaller.

The obstruction is precise. For a selected odd d in [h,2h), its only
multiple in O_h is d itself. Its empirical weight is at least 1/K while
the full-band reference weight is 1/L. Thus a constant-factor UPPER
comparison for every selected high denominator would require K=Omega(L),
not K=O_D(1). §518's high-denominator estimate is a joint Fejér large-sieve
bound over all g in O_h; LD3 gives no deterministic replacement for that
joint estimate. In a dyadic denominator shell d~R, the proof's crucial
factor is 1/(4R^2), coming from the full interval's divisor multiplicity
and Farey frequency normalization. A fixed K-set replaces it at best by
1/K; inserting that into the same large-sieve bound produces an R^2/K
term (up to the restricted-density factors), so K must grow with R to
recover the old shell estimate. A fixed K-set can therefore be advertised
only as a low-denominator derandomization, never as a uniform per-row
contraction.

The set-size K is constant for fixed D and epsilon, but the known §518
choice D=2^64 makes it astronomically large. This is a proof component
and quantifier clarification, not a practical schedule or a completed
worst-case upper bound. A full derandomization still needs a deterministic
high-denominator replacement for §518's joint Fejér estimate.

## A word-support corollary with the correct quantifiers

Suppose an input-independent distribution on complete legal words has
E_word TOTAL(w,x)<=C N log N for every fixed ordinary input x. By the
existing Poonen fixed-word comparison lower, every particular support
word w has some input x_w on which TOTAL(w,x_w)>=
c N log^2 N/(loglog N)^2. Keeping only that nonnegative atom in the
expectation on its own input gives

    p_w <=(C/c)(loglog N)^2/log N.

Consequently the support has at least
Omega(log N/(loglog N)^2) atoms, and its min-entropy is at least
log_2 log N-2log_2 loglog N-O(1). This elementary corollary does not
convert the law into one worst-case word; it records why constant-size
word support cannot retain §519's uniform per-input expectation.

## Reachable-state Kendall covers retain large entropy at early temperatures

2026-10-28. This is a precise obstruction to applying §520's finite-family
moment/union certificate through a small ordinary Kendall cover of the
actual reachable outputs. The common-fixed-point retraction is existing
project material (§433/§521), reused here rather than claimed as new.
No general pessimistic-estimator impossibility is inferred.

Let P be ANY fixed actual complete-insertion prefix and let S be its
acquired gap set. Complete gap-sorts preserve every earlier held order.
Therefore

    Image(P)=Fix(S).                              RC1

The reverse inclusion is exact: every x in Fix(S) is attained by using
that SAME x as the original ordinary input, on which P is inert. In
particular every such trajectory pays W_prefix=0 and
C_prefix=scans_prefix, the common minimal actual comparison fee. The
prefix's scans are retained; cheap here does not mean zero total cost.
Thus reachability alone, or conditioning on cheap successful moves,
cannot replace the full retained-order class by a smaller one.

Suppose every actual prefix gap is at least an integer b>=2. This holds
at a §519 high-phase temperature h with b=floor(h), because all earlier
temperatures and their sampled gaps are at least h. Partition the first
kb positions into k=floor(N/b) consecutive blocks of length b. Within
each block choose an arbitrary permutation of that block's consecutive
rank interval; leave a possible final remainder ordered. These

    (b!)^k                                      RC2

distinct ordinary states hold EVERY gap at least b. They are all actual
reachable states of P by RC1, with the minimal prefix fee just stated.
They also satisfy the strong pointwise energy cap

    Q=sum_i(x_i-i)^2<=N(b-1)^2,

so §519's much looser energy invariant does not remove this subclass.
No uniform INPUT pushforward law is assumed anywhere in this count.

These block states can be DORMANT at the current temperature: their
Q<=N(b-1)^2 is already below §518/§519's much larger high-temperature
noise/invariant allowance when b is comparable to h. Their large ordinary
metric entropy therefore does NOT imply large entropy of the remaining
bad cores or rule out an estimator that ignores sufficiently low-energy
states until a later temperature. RC4--5 concern the whole-suffix
ordinary Kendall-cover interface, not a bad-core counting theorem.

For the project numeric-label Kendall metric, a ball of integer radius r
about ANY center in S_N has at most

    V_N(r)<=binom(N+r,N)                         RC3

points. Indeed writing y=t composed with x identifies that ball bijectively
with permutations t of inversion count at most r. Their inversion
vectors e_i in[0,i-1] are distinct nonnegative integer N-vectors with
sum at most r. Forgetting their upper bounds gives exactly the weak-
composition count in RC3. This argument permits arbitrary centers,
including centers outside Image(P); it is not a physical-position
footrule estimate substituted for the numeric-label metric.

Consequently EVERY true radius-r cover F of Image(P) obeys

    |F|>= (b!)^floor(N/b) / binom(N+r,N).         RC4

When N>=2b and b>=4, elementary factorial and binomial estimates give

    log|F| >= (N/4)log(b/2)
                   -N log(e(1+r/N)).            RC5

Thus if b>=N^eta for fixed eta>0 and r<=N(logN)^a for any fixed a,
then log|F|=Omega_eta(NlogN). This applies to the actual reachable
class at early polynomial temperatures, even after imposing the
pointwise energy cap and the minimal prefix-move fee.

The residual radius required by §520/§307 is explicit: the same-word
TOTAL comparison bound is max_F TOTAL+2r. To reach the main candidate
scale A_N=Nlog^2N/(loglogN)^2 through that certificate, one must use
r=O(A_N), which is within the polylogarithmic range of RC5. Then its
finite-family choice q=ceil(log2(2|F|)) is Omega(NlogN), and its bound
K_q=O(qNlogN) is far beyond the desired budget (with the large-q law
possibly already in its finite Pratt fallback). Reachability by itself
does not provide the small family needed for that route.

This does NOT rule out a weighted/multiscale estimator, direct spectral
contraction of a common potential, a different distance, or a paid
selection argument that avoids covering those states individually.
Nor does RC5 give the same obstruction after h has become small enough
that the permitted radius covers the block subclass cheaply. It
identifies the exact early-temperature limit of this particular cover
interface, retaining the original N and one fixed physical prefix.

## Exact product certificates keep the record comparisons and input entropy

2026-10-28. There IS an exact factorized certificate for a known
rank-separated block class. It is a useful positive interface, but
does not replace a worst input by its INPUT mean. The local scores must
include record comparisons at block boundaries.

Take N=kb and arbitrary ordinary block states x_a in S_b, placed in
rank-separated physical blocks starting at a=0,b,...,(k-1)b. Fix ANY
complete insertion word w before those states are chosen. No successful
shift can cross a block boundary, so the whole actual local trajectories
are precisely the length-b runs of that SAME numeric gap word, and

    W_N= sum_a W_b(w,x_a).                       PF1

For a particular pass g, partition each local entry state into its
g-runners, with first local site r<min(g,b). Let Rec_(g,r)(x) count
strict left-to-right new minima in that runner's ENTRY sequence,
INCLUDING its first key. If a+r>=g, that runner has a predecessor
outside its block in the full array. Each of its new-minimum insertions
then makes exactly one additional failed comparison against a smaller
outside value; the isolated child instead exits at its left boundary.
For a+r<g there is no such predecessor and no extra comparison.

Write R_(a,w)(x) for the sum of these eligible-runner records over the
ACTUAL local trajectory under w. Then the exact actual formula is

    C_N=sum_a [C_b(w,x_a)+R_(a,w)(x_a)],
    TOTAL_N=B_N(w)+sum_a A_(a,w)(x_a),
    A_(a,w)=W_b+C_b+R_(a,w).                     PF2

The records include initial runner keys, which account for extra global
scan roots absent from the child; later records account for keys that
shift all the way to the first local runner position. Scans B_N are
the real deterministic global bill. This formula covers g>=b as well:
the local runners are singletons, and each eligible global root makes
one failed comparison. Vacuous g>=N contribute nothing.

An initial draft inference C_N=sum C_b+B_N-kB_b was FALSE and was caught
by root before writing this result: N=4,b=2,g=1 on(1,0)oplus(1,0) has
global C=4, whereas local C totals2 and the scan difference is1. PF2's
additional later-record comparison gives the missing unit. The exact
factorization here uses the corrected actual comparison functional.

For any beta>0 define the finite local partition

    Z_a=E_(x uniform S_b) exp(beta A_(a,w)(x)).

Independent uniform block states are ONLY a device to evaluate a finite
sum. PF2 gives the exact identity and deterministic maximum certificate

    E exp(beta TOTAL_N)=exp(beta B_N) product_a Z_a,

    max_(x_a) TOTAL_N
       =B_N+sum_a max_x A_(a,w)(x)
       <=B_N+(1/beta)sum_a[log Z_a+log(b!)].     PF3

The equality of maxima follows from an actual direct product of
independently choosable ORIGINAL block inputs. PF3 is a worst-input
bound with an explicit entropy payment, not an INPUT-expectation claim.
It reduces the partition calculation to b!-state local scores, with
location-dependent eligible runners, rather than enumerating(b!)^k
states. It does not prove that arbitrary prefix outputs are separated
blocks, and does not pay any prefix establishing that property.

## The per-block log(b!) correction is sharp for an actual legal word

The entropy term in PF3 cannot generally be dropped or replaced by
o(k log(b!)) while keeping a uniform product reference. Already use the
real suffix w=(1). If I(x)=Inv(x), then W_b=I. Let R(x) be its number
of strict left-to-right new minima including the first. Actual insertion
compares

    C_b(x)=I(x)+b-R(x).

Every block after the first has all its runner records eligible, so its
augmented score is EXACTLY

    A_bulk(x)=2I(x)+b.                            PF4

For the first block A_first=2I+b-R, differing from that by only b.
The exact Mahonian generating identity gives, with D=b(b-1)/2,

    E exp(beta I)
       =exp(beta D)/b!
         product_(i=1)^b [(1-exp(-beta i))/(1-exp(-beta))].

The product lies between1 and(1-exp(-beta))^(-b). Consequently

    max I-(1/beta)log E exp(beta I)
       >=(1/beta)log(b!)
                        -(b/beta)log(1/(1-exp(-beta))).

Applying this with2beta to PF4 shows that each bulk block's maximum
exceeds its normalized log partition by log(b!)/beta-O_beta(b).
Across k blocks this is k log(b!)/beta-O_beta(N), up to the first
block's bounded record correction. Thus the factorized certificate's
entropy is genuinely per key of order log b, not a spurious enumeration
artifact. It is still smaller than order log N when b is much smaller
than N, but no uniform-WORD worst upper follows by omitting it.

This sharp example does not refute a specially chosen weighted reference,
another estimator, or stronger distribution-specific control of local
scores. It supplies an exact actual-W/C/scans factorization and its
uniform-product limitation, preserving the same original word and
each local original throughout.

Fresh exact audits: `scratch-agent-oct28-global-reachable-cover-audit.py`
checks516 fixed-point original histories,808 original block states and
75 arbitrary-center numeric Kendall balls, all zero failures. The
separate `scratch-agent-oct28-global-product-record-partition-audit.py`
checks872 actual whole-word block originals, including repeated,
nonmonotone and locally vacuous gaps. It verifies PF1--2, exact integer
product partitions and maxima, plus16 Mahonian partition identities
through b=8. The record formula is also checked for every permutation
through b=8. Both corresponding JSON audits complete with exit zero.
