# Exact k-way rank-count interface and the critical completed-barrier arity

2026-10-11. Independent continuation of sections 271--274. All previous
notes and their verifiers remain frozen. This note supplies a finite exact
interface and necessary/sufficient conditional scale calculations, not a new
sorting upper bound. No Lean or high-school guide was read.

## K1. Finite threshold state and exact pass map

Let l_r be the number of sites r+k i below N, for 0<=r<k. A k-sorted
array is determined by the color of each increasing rank. At a rank cut,
let a_r be the number of smaller ranks in chain r, so 0<=a_r<=l_r.
The occupied smaller sites are exactly r+k i, 0<=i<a_r.

Define H(A,B;t) as the number of integers i in [A,B] congruent to t modulo
a specified positive modulus; empty intervals have count zero. This is an
explicit floor difference, not an oracle.

For a q-pass, write g=gcd(k,q), Q=q/g, K=k/g. For every pair (r,s) with
0<=r<k, 0<=s<q, and r==s (mod g), let i_rs in [0,Q-1] solve

    k i_rs == s-r (mod q).

Then the zero count in finite q-chain s is

    c_s = sum_(r==s mod g) H(0,a_r-1;i_rs mod Q).             (K1)

Sorting q-chain s puts its smaller ranks at s+q j for 0<=j<c_s.
For every compatible (s,t), let j_st in [0,K-1] solve

    q j_st == t-s (mod k).

The output k-chain zero counts are therefore

    T_(k,q)(a)_t = sum_(s==t mod g) H(0,c_s-1;j_st mod K).   (K2)

Both sums use only gcds, inverses, and integer division. All mod-1 inverses
are interpreted as the unique residue zero. The transition costs
O(kq/g) elementary arithmetic; q>=N may instead be removed as vacuous.
It preserves sum a_r, includes uneven finite chain lengths, and preserves
capacity bounds. It handles nondivisor q, either order, and repetition.

The output really is k-sorted. Here is a boundary-safe proof. Extend a
threshold bit z(i) (one means smaller) to all integer sites, with z=1 at
negative sites and z=0 at sites >=N. Initial k-sortedness is
z(i)>=z(i+k) for all integer i. Intrinsic q-sort replaces each q-chain by
the prefix whose signed charge relative to the negative-site step is
sum_j(z(s+qj)-1[j<0]). These sums are finite. This operation is pointwise
monotone and commutes with every integer translation: a translation
permutes residues and adjusts their cutoff indices by the same integer.
Thus it preserves z(i)>=z(i+k). On the ordered padding its nonnegative
charges are exactly the finite c_s, so it is the actual finite q-sort.
Thresholding commutes with numerical sorting. This proves invariance
Fix(k) under every q-pass and justifies reading (K2) as k-chain cutoffs.

This invariance does not imply arbitrary descending-gap normalization.
In particular, for k>2 a nonrecord smaller gap and an even gap can both
have nonzero action. The special two-sorted normalization is not reused.

## K2. Unweighted action and actual comparisons

Suppose the next increasing rank has color r; its physical site is
p=r+k a_r. For a compatible residue t, solve

    k i == p-t (mod q), i == i_t (mod Q).

Already smaller sites of color t strictly to the right of p have indices

    max(0,floor((p-t)/k)+1) <= i <= a_t-1.

Let G_r(a;q) be the sum of H over these intervals. This counts smaller
ranks physically to the right in the same q-chain, so it is precisely
that rank's contribution to entry inversions and actual insertion shifts.
There is no rank-distance weighting.

Let J_r(a;q) be one iff some compatible color has a smaller site strictly
to the left of p, equivalently an index in

    0 <= i <= min(a_t-1,floor((p-t-1)/k)).

This is precisely the failed insertion comparison indicator: a rank is a
left-to-right chain record iff it has no preceding smaller chain element.
Therefore its exact comparison contribution is G_r+J_r.

The difference T(a+e_r)-T(a) is a single unit vector e_s, identifying the
rank's output color. This follows from nested threshold sets: one new
zero enters one q-chain, one output site is added, and the k-prefix
property makes exactly one k-chain count increase.

For a fixed word w, apply these maps and colors in order to each rank
transition. This gives the exact cumulative moves/comparisons per rank
and the actual output colorword. It is a lossless finite transducer.
The original count lattice has product_r(l_r+1) states. A polynomial
transfer on this lattice has one transition per available original color,
weighted by the traced costs; it computes the complete joint partition.
Output fibers may be restricted by the emitted final color at each step.
No future maximum or per-input schedule selection is built into this
interface. For growing k this state count can be exponential in N.

On the infinite cutoff extension, translating every a_r by one translates
physical sites by k and the output count vector by one. G_r is invariant
under this common translation. J_r need not be: new preceding smaller
sites can change a record into a nonrecord. Thus a centered (k-1)-dimensional
state is available for moves, but exact comparisons retain the absolute
rank cut / count offset. No scalar triangular fold or efficient worst
formula for general k is asserted.

## K3. What arbitrary arity can and cannot mean

There is no unconditional extension of the binary no-go to all arities
based only on the completed-barrier interface. For k=N every chain is a
singleton and the suffix class Fix(k) is S_N itself. Even excluding this
vacuous barrier, k=N/2 has two-element chains; its single k-pass costs
O(N). A theorem excluding the target upper scale for every such merger
would exclude that scale for unrestricted Shellsort itself. This is a
scope reduction, not a counterexample to an unknown lower theorem.

For even k, however, Fix(2) is contained in Fix(k): all distance-k orders
follow by transitivity along parity chains. Consequently every common
word sorting Fix(k) obeys the already proved uniform bound

    b_(k,C)(n) >= c n log n / log log n.                    (K3)

This statement does not automatically extend to odd k.

At a completed k-barrier, the prior cost maximum is compatible with every
output, by the section 271 relabeling argument. Hence a recursive family
has exact same-input addition of the maxima of its chosen mergers. For
equal chain lengths, one layer's k identical local recursions contribute
k times their local maximum. No choice of word may depend on rank sets.

Let N=2^H and take all arities to be powers of two; this supplies a precise
even-arity model with no floor issue. Along a branch let size be 2^h and
arity 2^d. Thus the next h is h-d. If every local even arity satisfies

    log k(n) = o(log log n),

uniformly as n grows (e.g. an envelope k(n)<=exp(epsilon(n)log log n)
with epsilon(n)->0), then the top half of exponent range needs
omega(H/log H) layers. Each layer has total size N and, by (K3), cost
at least c' N H/log H. Exact maximum addition therefore gives

    worst C = omega(N H^2/(log H)^2).                      (K4)

Such subpolynomial-in-log arities still cannot attain the Poonen target
scale. Constant bounded even arity gives the stronger
Omega(N H^2/log H), recovering binary's obstruction.

If d is instead Theta(log h), i.e. k(n) is a fixed positive power of
log n up to constants, the same summed lower is only
Omega(N H^2/(log H)^2). This is a compatible window, not a proved upper.

Here is an explicit sufficient target to make the window actionable:
for every relevant n=2^h choose k=2^floor(a log_2 h), with a>0 fixed,
and one fixed universal Fix(k)-merger word satisfying

    max_(x in Fix(k)) C_w(x) <= A n h/log h.               (K5)

Use ordinary fixed sorting for finitely many small h. Recursive completed
barriers would then give O(N H^2/(log H)^2). Indeed successive exponent
decrements are Theta(log h), so sum h/log h over the branch is bounded
by a constant times the integral of h/(log h)^2. On top scales it is
Theta(H^2/(log H)^2). This conditional construction obeys the common-word
requirement and its same-input maxima add exactly.

No words satisfying (K5) are constructed here. Since these k are even,
any such word also sorts Fix(2) within O(n log n/log log n), closing the
current loglog gap for the two-sorted comparison merger. Thus (K5) is a
substantial new target, not a consequence of increasing arity alone.

## K4. Sharp retained-semigroup calibration

The traditional small-generator condition pays a real factor in growing
arity. Let k=2r+1 be odd, N=2m, and m>=2r. The two-sorted rankword

    B^r (AB)^(m-r) A^r

has heights in [-r,0], so it is also k-sorted by the exact odd-gap fixed
band. Its gap-1 shifts are exactly

    r(r+1)/2+(m-r)r = Theta(Nk).                           (K6)

Thus a q-chain known only to be 2-sorted and k-sorted can cost Theta(k)
per element in its gap-1 sort. The Frobenius lag factor cannot be replaced
by a constant uniformly in k. Fixed k=3 is fully consistent with a
linear-cost pass; that constant does not persist as k grows.

A second explicit family shows that near-equal descending gaps alone do
not repair this. For k>=8 and N>=2k^2 define distinct numerical keys

    X_i=(N+1)[i-(k+1)(i mod k)]+i, 0<=i<N.

Standardize them to ranks. The base increases by k at distance k, and
by zero or k(k+1) at distance k+1; the final +i resolves ties increasingly.
Hence the array is both k-sorted and (k+1)-sorted. For q=k-1, base keys
increase by 2k at each nonwrap step, but drop by k(k-1) at each step from
residue zero to k-1. Put t=floor(k/8). At every sufficiently interior
wrap i==0 mod k, pair the t sites at offsets -a q (0<=a<t) with the t
sites at offsets b q (1<=b<=t). Every such pair is inverted: the drop
exceeds 2k(a+b-1). Pairs for distinct wraps are distinct. At least N/(2k)
wraps are interior when N>=2k^2, and t>=k/16. Therefore

    W_(k-1)(X) >= Nk/512.                                 (K7)

This is an actual pass after retained k and k+1 ordering, with
(k+1)/(k-1) close to one. It does not rule out a word with stronger
retained constraints or a different nondivisor intertwining mechanism.

## K5. Audit and unresolved construction

The independent standard-library verifier runs actual insertion, direct
per-rank inversion/record counts, all rank-cut transitions, whole-word
joint partition transfers, common-translation tests, and both calibration
families. It imports no existing implementation. Finite checks certify
the stated interface, not an asymptotic upper. K3--K5 follow analytically
from set inclusion and the completed-barrier theorem; no enumeration of
optimal schedules is used for them.

The concrete open task is to find fixed words in the polylog-arity window
with the K5 comparison bound, or a multi-color quotient/coding obstruction
that disproves it. The current count map does not supply those words.
Nondivisor intertwining before an incomplete barrier may carry a
nonuniform entry density; the interface must then retain it rather than
reset to uniform. No new generic risk oracle is introduced.
