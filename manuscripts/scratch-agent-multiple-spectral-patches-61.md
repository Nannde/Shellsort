# Multiple spectral patches on an unchanged Hibbard backbone

Date: 2026-10-10. Independent scratch. No shared main-file edits.

This note separates a genuinely optimized actual upper from the distinct
localized-witness lower. It proves a logarithmic-in-logarithm necessary
patch count for near-linear cost, and a matching pass-feasible visibility
skeleton. It does not prove that every growing number of patches fails.

Let L=ceil(log_2 D), and let m,t be section 108's parameters. Put
p0=2m-1>3m/2 for sufficiently large D. Retain every legal Hibbard gap
at least p0. Choose n spectral patches at prime scales

    D/5 >= M_0 > M_1 > ... > M_(n-1) > 2p0,

each the Report 74 basis P_(M_i) subset [M_i,2M_i), with
O(log M_i) distinct gaps and uniform footrule bound <3D M_i after it
has completed. Merge all gaps, deduplicate, execute in decreasing order,
and append section 108's digit block and tail.

For the clean upper formula below assume the bands are disjoint:

    2 M_i < M_(i-1),  i>=1.                          (1)

The visibility lower does not need disjointness, primality, spectral
properties, or degree: it applies to arbitrary extra gap sets supported
in n bands [M_i,2M_i).

## 1. A composable actual upper without a complete soft flag

### Theorem 1 (multiple spectral patch upper)

Put M_(-1)=D. Uniformly over all inputs, the full moves and comparisons
are at most a constant times

    D sum_{i=0}^{n-1} (M_(i-1)/M_i) log M_i
       + D sqrt(M_(n-1))
       + D (L+sum_i log M_i).                        (2)

Thus the last term explicitly preserves pass overhead when n grows.

#### Proof

For the first band use capacity D^2/(2h), h>=M_0. Its O(log M_0)
passes cost O(D^2 log M_0/M_0). Larger Hibbard gaps have reciprocal
sum O(1/M_0), costing O(D^2/M_0), absorbed into that term.

After patch i-1 completes, preservation and footrule monotonicity give
F<3D M_(i-1). By (1), every gap of patch i occurs later and satisfies
h>=M_i. Each costs at most 6D M_(i-1)/M_i, so the patch costs

    O(D (M_(i-1)/M_i) log M_i).                      (3)

The intervening Hibbard gaps also cost at most 6D M_(i-1)/h.
Their reciprocal sum above M_i is O(1/M_i), so their bridge costs
O(D M_(i-1)/M_i), again absorbed by (3).

Below the final patch, each retained Hibbard target h has both

    kappa_h <= 6D M_(n-1)/h,
    kappa_h <= D(8h+3),

the latter from the prior generators 2h+1 and 4h+3. They are legal
since h<M_(n-1)<=D/5 and are retained since h>=p0. Splitting the
geometric sum at sqrt(M_(n-1)) costs O(D sqrt(M_(n-1))).

The final two Hibbard gaps p0 and 2p0+1 have genus p0(p0-1)<4m^2.
Thus F_entry<4Dm^2, and the digit block plus tail costs O(DL), exactly
as in section 123. Comparisons add at most D times the number of
passes, namely O(D[L+sum_i log M_i]). QED.

One can refine individual interpatch bridges using

    min{6D M_(i-1)/h, D(8h+3), D^2/(2h)}.

On a range h>=M_i, its geometric sum is
O(D min{sqrt(M_(i-1)),M_(i-1)/M_i}) up to O(D log M_(i-1)) from the
additive conductor term; (3) absorbs the bridge regardless of which
side of sqrt(M_(i-1)) the next patch lies. The simple upper (2) is
sufficient for the fixed-n optimization below and never assumes these
upper terms are actual lower bounds.

## 2. Optimal fixed-n exponents for this certificate

Take n fixed, independent of D. Choose primes within a fixed factor of

    M_i = D^((n+1-i)/(n+2)) (log D)^(2(i+1)/(n+2)),
    0<=i<n.                                         (4)

Bertrand supplies deterministic choices for sufficiently large D. The
bands then satisfy (1), M_0<=D/5, and M_(n-1)>2p0. Each log M_i is
Theta_n(log D). All n patch terms and the last square-root term in (2)
have order

    D^(1+1/(n+2)) (log D)^(n/(n+2)).                 (5)

The total pass count is O_n(L), and (2) proves that actual worst moves
and comparisons are O_n of (5).

### Lemma 2 (fixed-n minimax optimality of the scalar expression)

Ignoring slowly varying factors, let M_i=D^(alpha_i+o(1)) with
1>=alpha_0>...>alpha_(n-1)>=0. The exponents above the linear D factor
in (2) are

    1-alpha_0,
    alpha_(i-1)-alpha_i (i=1,...,n-1),
    alpha_(n-1)/2.

If their maximum is e, then summing the n first differences and the
last alpha gives

    1 <= n e+2e,
    e>=1/(n+2).

Equality requires alpha_i=(n+1-i)/(n+2), precisely (4)'s power scales.
For logarithmic balancing, writing M_i=D^alpha_i (log D)^beta_i yields
beta_0=2/(n+2), beta_i=2(i+1)/(n+2), and common cost log exponent
n/(n+2).

This is the optimum of the **certified expression**, not an actual
cost lower for arbitrary schedules or arbitrary scale choices.

### Theorem 2.1 (the balanced fixed-n families have matching actual lower)

For the concrete choices (4), the full worst moves and comparisons
actually equal Theta_n of (5).

Proof: choose the largest Hibbard p<=sqrt(M_(n-1)/2). The final patch
minimum exceeds B=p^2, hence so do all prior patches. The section 97
length-B witness is fixed by all earlier Hibbard gaps. Copy it into
increasing contiguous rank-band blocks of length B. Every patch gap
has no internal edge and all cross-block pairs are sorted. Thus this
one actual input survives all earlier passes unchanged and pays

    floor(D/p^2) p^3/4096 >= Dp/8192
                           =Omega(D sqrt(M_(n-1))).

For fixed n, M_(n-1)/p0^2 tends to infinity, so p>p0 and the target
is retained. The expression equals (5), matching the upper. QED.

For example n=1 recovers D^(4/3) log^(1/3) D, n=2 gives
D^(5/4) log^(1/2) D, and n=3 gives D^(6/5) log^(3/5) D.
These are applications of the existing spectral/conductor toolkit, not
claims of new best Shellsort complexity bounds.

## 3. Exact band visibility of a localized Hibbard witness

### Lemma 3 (a necessary covering condition)

Consider any retained Hibbard target p with p>=p0 and p^2<=D,
p sufficiently large. Suppose every added band [M_i,2M_i) satisfies
at least one of

    M_i>=p^2,   or   2M_i<=p.                        (6)

Then there is one actual input fixed by every pass before target p,
for which

    kappa_p >= Dp/8192.                             (7)

Proof: bands with 2M_i<=p consist entirely of later gaps and have not
yet executed. Earlier added gaps from bands with M_i>=p^2 cannot
connect two positions inside a block of length B=p^2. The section 97
witness, copied using increasing rank bands, is fixed by them and by
all earlier Hibbard passes. The within-block Green lower gives (7).
Notice that a gap exactly B also has no internal edge, so >= in (6)
is correct. QED.

Consequently a patch can possibly invalidate this particular witness
only if

    M_i<p^2  and  2M_i>p.                            (8)

This is a necessary condition, not a sufficient mixing theorem. In
logarithmic coordinates x=log p,y=log M_i it is the interval condition

    y/2 < x < y+log 2.                               (9)

It does not assert that the actual basis contains the needed gap, nor
that one such gap repairs the witness. It only gives a robust lower
outside the union of these visibility windows.

## 4. Near-linear actual budget needs Omega(loglog D) patches

### Theorem 4 (discrete visibility-cover lower)

Fix K>=1. If the patched unchanged-Hibbard family has total worst moves
at most KDL, then it requires

    n >= log_2(L/log(L+2))-O_K(1).                    (10)

In particular n=o(loglog D) is impossible. This theorem does **not**
exclude all n=o(log D/loglog D); that broader range includes the
pass-feasible square-root skeleton below.

#### Proof with constants

Let k_0 be the least integer with

    2^(k_0)-1 > max{p0,8192 K L,64}.

Let k_1 be the largest integer with (2^(k_1)-1)^2<=D. For sufficiently
large D, k_0=log_2 L+O_K(1), and k_1=L/2+O(1).
Every integer target exponent k in [k_0,k_1] must satisfy (8) for
some band, or (7) alone exceeds the entire KDL budget.

Write y_i=log_2 M_i. Since p=2^k-1 and k>=2,

    M_i<p^2 => y_i<2k,
    2M_i>p>2^(k-1) => y_i>k-2.

Thus band i can cover target exponents only in the relaxed interval

    y_i/2 < k < y_i+2.                              (11)

To cover all integers from k_0 upward, start with frontier F_0=k_0-1.
Whenever a new interval covers the next uncovered integer F+1,
(11) requires y_i<2(F+1). Its largest covered integer is then less
than y_i+2<2F+4. The integer frontier after adding it is at most
2F+4 (a deliberately safe non-strict bound).

A chain of intervals that covers [k_0,k_1] can be greedily ordered
this way; disconnected intervals not touching the next uncovered
integer cannot improve the covered frontier. With at most n intervals,

    F_n <= 2^n(k_0+3)-4.

Since F_n>=k_1,

    n >= log_2((k_1+4)/(k_0+3)).                      (12)

The stated asymptotic follows. No sum of incompatible move witnesses
is used: any uncovered target supplies one input exceeding the budget.
QED.

## 5. A matching visibility skeleton fits the pass budget

The covering obstruction in Theorem 4 is sharp as a **necessary
visibility count**, including disjoint prime-scale bands. It does not
by itself prove a spectral or actual-cost construction.

Let k_0,k_1 be as above. Starting K_0=k_1, repeatedly take

    K_(i+1)=ceil(K_i/2),

and choose a prime M_i with

    2^(K_i-1)<M_i<2^(K_i)

using Bertrand. Stop as soon as ceil(K_i/2)+1<=k_0.
For each such patch, all target exponents

    ceil(K_i/2)+1 <= k <= K_i

satisfy (8): M_i<2^(K_i)<(2^k-1)^2 and 2M_i>2^(K_i)>2^k-1.
The next patch's upper exponent K_(i+1)=ceil(K_i/2) fills the next
lower integer. Hence these bands cover every k in [k_0,k_1].

There are

    Theta(log_2(k_1/k_0))=Theta(loglog D)

patches, with M_i roughly D^(1/2^(i+1)). Their scale logs sum to

    sum_i log M_i <= (log 2) sum_i K_i = O(L).

For sufficiently large D, these prime bands are disjoint, all satisfy
M_i<=D/5 and M_i>2p0, and their spectral-degree sum is O(L).
Thus the Hibbard-plus-patch word has O(L) passes and only O(DL)
mandatory comparison overhead. It avoids the section 112 complete
soft-flag premise: the anchor log scales halve, rather than filling
all middle dyadic scales with softness certificates.

This square-root ladder nevertheless has a very loose actual upper
from (2): the first patch near sqrt D already contributes
O(D^(3/2) log D) by capacity, and the later ratios are large. Coverage
only says that the old protected-block witness cannot automatically
be used; it does not show those connectors are cheap, does not imply
good residue mixing at every relevant intermediate scale, and does
not certify O(DL) moves.

## 6. The growing-n danger in the optimized fixed-n exponents

One cannot substitute n tending to infinity into (4), observe the
formal power exponent tends to one, and declare near-linear cost.
For its approximately evenly spaced log scales,

    sum_i log M_i = Theta(n L)

when n grows slowly enough that the bands remain disjoint and their
scales stay sufficiently large. Each Report 74 patch has Theta(log M_i) gaps
in a disjoint band. Every gap is at most 2M_0<D/2, so standard
comparisons alone are Omega(D n L), irrespective of moves.

For example if n=o(L/log L), the (4) log correction is smaller than
the interpatch log separation, so the bands are disjoint for large D;
M_0/D tends to zero and the argument applies. If n tends to infinity
in this range, the full family cannot have O(DL) comparisons even if
every successful move were somehow removed. The constants in fixed-n
Theorem 2.1 were not claimed uniform in growing n.

The square-root skeleton escapes this overhead: its sum of log scales
is O(L), rather than Theta(nL). Therefore the distinction between
an optimized fixed-n cost formula and a pass-feasible growing-n scale
architecture is essential.

## 7. Precise remaining scope

Proved actual no-go: any unchanged-Hibbard backbone with
n=o(loglog D) extra factor-two bands has super-DL worst moves, by
one uncovered localized witness. Proved fixed-n concrete order:
Theta_n(D^(1+1/(n+2)) (log D)^(n/(n+2))). Proved comparison no-go:
the evenly spaced fixed-n optimizer continued to growing n incurs
Omega(D n log D) mandatory overhead while its bands are disjoint.

Not proved: all n=o(L/log L) spectral-patch architectures fail.
The square-root log-scale ladder is a counterexample to that proposed
**counting inference**, because it covers the visibility windows and
fits O(L) passes. Its actual move cost remains the open issue, not an
established positive construction.

A surviving next step would need a certificate paying patch costs from
prior rank-allocation constraints more sharply than the repeated
F/h bound, while each patch blocks the local Green witness in the
window it is meant to cover. This note gives the necessary windows
and separates them from sufficient actual mixing.

## 8. Finite arithmetic diagnostics

Exact rational checks for n=1,...,40 verify every power/log balance
identity in (4)--(5). A further 9,252 discrete square-root cover cases
(low exponent 4,...,39; high exponent through 299) verify contiguous
integer coverage and sum_i K_i<=2K_0+number_of_patches. These checks
support the algebra and indexing; they do not test spectral construction,
actual near-linear patch cost, or any unproved schedule.
