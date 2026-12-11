# Guarded inverse recursion gives one whole-word hard input for the fast rotating candidate

2026-10-28. This is a whole-word lower for the specific P86/P87/P88
rotating sparse-row architecture. It uses lower's exact endpoint-fixed
inverse family RF5, then adds a finite, globally rank-separated block
export and a recursively defined SINGLE ordinary input. It does not
sum independently attaining row maxima. It is NOT a lower for all
possible fixed schedules and does not solve the main optimality goal.

## GI1. Fix the ORIGINAL N-word and all its parameters

Let h0=ceil(log2 N), B=2^t, R=2^q and M=R/256. For sufficiently large
N in P87, R>=1024, M>=4 and M divides B. All B,R,M, row indices, gaps
and odd units below are taken from this ONE N-dependent word. They
are never recomputed using a recursive block's smaller size.

The word has anchors H_s=2^(h0-sq) as long as their exponents are
positive, with the previously specified small final anchor/table and
real final1. Row s executes H_s and then

    g_(s,j)=H_s+(c_s B^j mod H_s), B^j<H_s,

in descending j. At depth k before row s its older anchor is R^kH_s.
Assume the genuine unit recurrence gives

    c_(s-k)==alpha_k c_s (mod H_s),
    alpha_k=product of k odd factors lambda_l,
    |lambda_l|<B.                                (GI1)

P87 uses lambda_l=rho-B; P88 permits different preselected
lambda_l=rho_l-B with the same bound. The proof does not require a
constant rho, a common low-bit congruence, or the positive-binomial
identity. The initial formal table at H_0>=N is vacuous on the real
ordinary input. All actually requested prefixes and final passes remain
in the same sorting word.

## GI2. Exact costly inverse of any rank-separated H-block endpoint

Fix a current row H=H_s, m=ceil(log_B H), and any ordinary permutation
y of length H. Define its rank-separated repetition on the integer line:

    Y(aH+r)=aH+y_r, 0<=r<H, a in Z.              (GI2)

It holds every physical gap at least H. In the current coordinate
u=c_s^(-1)i mod H, choose all FULL radix-B digits (discard a partial
top digit if necessary), a set J with |J|>=m-1. On each low-M subdigit
use the fixed permutation

    p(0)=0, p(M-1)=M-1,
    p(z)=M-1-z for 1<=z<=M-2.

Its inversion count is I_p=(M-2)(M-3)/2, with I_p/M>=M/16.
Put

    Pi(i)=i+sum_(j in J)g_j[p(z_j(i))-z_j(i)],
    X(i)=Y(Pi(i)).                               (GI3)

RF's backwards ascending-digit proof applies to this permutation, just
as to the complete reversal. Every inverse acts within actual M-key
runner blocks. Already undone lower digits commute with translation by
each higher gap, so that higher order remains held. The inverse maps
commute with one another, and the REAL current descending row sends
X exactly to Y, paying per H-period

    H w_s,  w_s=|J| I_p/M >=(m-1)M/16.           (GI4)

All unselected offsets and the anchor are still executed. X and Y are
integer bijections of Z, have affine period H, and

    |X(i)-i|<=D,   D=H(1+2mM).                  (GI5)

This bound is uniform over the arbitrary endpoint y, since
|Y(i)-i|<H and every inverse displacement is less than2H M in magnitude.

The endpoint-fixed choice is essential for the OLD prefix. In the height
wave tau(u)=Pi(i)-i, EACH digit summand is zero at both ends of its own
full base-B digit; the other summands need not vanish there.
Adding or subtracting one nonzero digit term changes only its current
wave and at most one higher stopping wave: all intervening carry or
borrow resets have zero contribution. Hence its variation is at most
8HM per digit term. A depth-k coordinate shift alpha_k B^j has at most
k nonzero base-B digits after modular truncation, so every genuine old
offset G>=R^kH satisfies

    Pi(i+G)-Pi(i)>=G-8HMk
                    =G-RHk/32 >=31G/32 >=H.    (GI6)

Here R^(k-1)>=k; zero-residue old offsets and anchors are immediate.
Since GI2 orders every pair at physical distance at least H, GI6 proves
that X holds EVERY actual preceding gap, for EVERY choice of y. No
min-plus patch, new error budget or input replacement is involved.
This is RF5's uniform full-prefix compatibility, used with its stated
source-period meaning rather than an unproved finite exact fiber.

## GI3. A finite guarded export with globally separated child blocks

Now take a block size L, which need not be an H-multiple. Restrict this
one original X to positions0,...,L-1 and rank its distinct raw values
ONCE, obtaining an ordinary permutation x_L. Execute the global word's
actual prefix through row s. Every request before this row is inert by
GI6, including those merely vacuous at length L; its real comparisons
and scans are not deleted. Analyze the current row using the original
raw keys, which has exactly the same comparison trace as x_L.

Every actual finite complete pass preserves the pointwise raw envelope
i-D<=value_at_i<=i+D. Indeed its runner order statistics are trapped
between the already increasing lists i-D and i+D. The same holds on
the infinite periodic source. Every entry inversion has physical span
less than2D, and every key destination moves by at most2D. Thus a
complete output at a site is determined by the input within4D of it:
each possible incoming key is within2D and all its inversion partners
are within another2D. Exact finite/infinite agreement therefore loses
at most4D of margin at each complete pass.

With T<=m+1 row requests, the finite raw row output equals GI2 at all
sites in [4DT,L-4DT). Define the conservative guard

    Gamma=(4T+2)D+2H.

Retain every complete H-block [a,a+H) with a an H-multiple and

    [a,a+H) subset [Gamma,L-Gamma).              (GI7)

Let K be their count. Then

    KH>=L-2Gamma-2H,
    1-KH/L <=70 H m^2 M/L.                      (GI8)

For the last inequality use D<=3HmM and T<=2m; increasing the harmless
constant70 covers the two endpoint roundings.

These blocks are not merely correct in their interiors. They are
GLOBALLY rank-separated from every outside key. A finite output key in
the left bad boundary i<4DT has value at most i+D<4DT+D<Gamma.
All intermediate left sites already equal Y and lie in preceding
rank-separated H-blocks. Thus EVERY key left of a retained block is
smaller than all its H values a,...,a+H-1. The symmetric right-boundary
argument uses value_at_i>=i-D and gives the corresponding upper
separation. This extra envelope guard is indispensable.

After the ONE original rank-standardization the ordinary endpoint in
each retained block is therefore EXACTLY

    x_after(a+r)=a+y_r, 0<=r<H.                  (GI9)

There is no unknown additive rank shift or absent interior key: exactly
a keys lie to the left and below the block, and its H raw values occur
once each. The boundary keys remain in the actual array and actual word.

The SAME retained blocks also provide the current row fee. At any row
entry their sites and all right inversion partners are in the common
finite/infinite interior, because any inversion spans less than2D and
GI7 includes that extra margin. Count inversions by their LEFT endpoint
in these complete H-periods. No pair is counted twice. GI4 consequently
gives the genuine finite current-row lower

    W_current(x_L)>=KH w_s.                     (GI10)

## GI4. The true suffix acts independently inside each protected child

For ANY later physical gap g, no inversion can cross the globally
ordered value boundaries in GI9. Each retained block stays in its
positions, and all of its successful insertion exchanges are exactly
those of the ordinary length-H input y under that SAME gap g. Chain
roots with a predecessor outside the block only encounter smaller
left-block values; they do not create extra shifts or alter internal
destinations. Relative physical translation by a does not change the
numeric gap. Induct through the actual remaining word to obtain

    W_suffix(x_after)>=K W_suffix(y).           (GI11)

Other keys and boundary blocks may do additional nonnegative work.
Comparisons and scans are still real; for the eventual lower we use
C>=W rather than replacing comparisons by a network price.

Crucially, y may now be chosen recursively to be a hard input for a
later selected GLOBAL checkpoint. Its construction can make every
intervening global request inert on y, using GI6 at that later row.
Requests larger than its smaller length are simply vacuous. We never
restart the algorithm with new parameters or relabel a state during
execution. Nested rank-standardizations only define the ONE original
permutation before any sorting begins.

## GI5. A sparse global calendar retains a constant fraction of all keys

For P87, t=Theta(log h0), q=Theta(log h0), M=R/256<=h0 eventually.
Choose the first available GLOBAL anchor exponent at most h0/2. Then
select every

    k=ceil(8 log2(h0)/q)

global stages, stopping before its exponent falls below h0/4. There are

    J_*=Omega(h0/log h0)

selected checkpoints, all with m_s=Omega(h0/log h0). Consecutive selected
anchors obey H_next<=H_previous/h0^8. The first selected H is at most
2^(h0/2), whereas the top ordinary size N>=2^(h0-1), so it obeys the
same small ratio for all sufficiently large N.

At every recursive call the parent length L is the previously selected
anchor (or N at the root), and the next selected anchor is H. Since
m<=h0 and M<=h0, GI8 gives lost mass fraction at most70/h0^5. There
are at most h0 recursive levels. Their retained mass product is at least

    product_s(1-epsilon_s)>=1-sum_s epsilon_s>=1/2

for all sufficiently large N. If any very small finite parameter fails
these guards, it is outside this asymptotic lower's threshold; no claim
about a small-N production exception is needed.

Define the original inputs from the BOTTOM up. At the last endpoint
use the identity permutation of its chosen block size. At each preceding
level use the already constructed child y in GI2, build GI3, truncate
at that level's actual parent length, and rank once. Uniformity in y
in GI6 is what makes this a valid induction. It produces ONE top-level
ordinary permutation x_N, chosen before the entire fixed word.

If f_s denotes the achieved suffix moves per key at that level,
GI10--11 give the actual constructive recurrence

    f_s >=(1-epsilon_s)(w_s+f_(s+1)).             (GI12)

Expanding THIS compatible recurrence, not a sum of separate maxima,
and using w_s>=c m_s M yields

    W_word(N,x_N)
       >=c' N M h0^2/(log h0)^2
        =Omega(N R h0^2/(log h0)^2).             (GI13)

All skipped prefixes and suffixes are the original real requests.
The real final1 still sorts the original finite input. Actual key
comparisons and TOTAL inherit GI13 because C>=W.

## GI6. Consequences and boundaries

For P87, R=h0^(1/100+o(1)). Thus the candidate's worst successful-move
cost exceeds its intended N h0^2/(log h0)^2 total budget by a growing
factor R. It even exceeds the classical O(N h0^2) baseline asymptotically,
since R/(log h0)^2 tends to infinity. The positive entry, fine, anchor
and scan resource proofs remain valid; the unpriced actual coarse/mixed
bill must be large on this single recursively constructed input.

The same calendar proof covers the earlier P86 subpolynomial-R choice,
specifically q=Theta(log h0/loglog h0). Here kq<=8log h0+q=O(log h0),
so the number of selected levels remains Omega(h0/log h0). For that
choice R/loglog h0 tends to infinity, and GI13 exceeds its extra-loglog
scan budget as well. No such comparison is asserted from q>=1 alone.
Varying preselected C_s in P88 does
not evade the result, because only the actual products in GI1 and
their true physical depth costs enter GI6.

The proof does NOT cover every possible Shellsort schedule, a different
architecture, or arbitrary inserted helper gaps. It also does not make
the constant-R2 candidate fail at the same proposed rate: M=R/256>=4
is unavailable there, and even an adjusted constant-M lower would not
supply the growing R factor. The unrestricted matching problem remains
open. This is a whole-candidate boundary, not the final requested goal.

Root, lower and the algebra/global lanes independently checked the
finite guard and recursive quantifiers. The proof is the all-parameter
argument above. Fresh finite checks instantiate protected blocks and
the fixed-word recursion; they are not a substitute for the construction.

## GI7. Independent finite mechanism and calendar checks

Root's fresh `verify_root_oct28_recursive_inverse_stitch.py/.json`
constructs ONE two-level ordinary input at N65536, B16,R4,M4,rho15,
using the original word's checkpoints H256 and H16. These small
parameters are outside the asymptotic M=R/256 guard; every required
conjugated older order is checked EXACTLY instead of extrapolating the
production theorem. Its actual original envelope D=525 gives Gamma7862
and194 guarded outer blocks. The inner input has14 exactly isolated
H16 blocks. All4992 old-order phase checks pass. The real outer row
pays32608 shifts, and the complete future pays219060, including exactly
164512 protected shifts =194 copies of the same child's848-shift future.
Every one of397312 future ordinary block values and49664 raw endpoint
values matches the isolated child trajectory. The full original word
finishes sorted with251668 shifts,1656563 comparisons and1405092 scans.
No intermediate rank map or input replacement is performed.

Algebra's separate `verify_agent_oct28_recursive_fiber_stitch.py/.json`
uses N262144 and top unit -1 with the same small architecture and its
own child endpoint. The LOOSE symbolic D4352,Gamma61440 leaves544
guarded blocks. Every future state and per-block shift count agrees
exactly with the SAME isolated child, for1114112 value checks and
58752 protected shifts=544*108. The child has60 shifts at its selected
H16 row and14 globally separated inner blocks. Its35 real top-level
passes include final1 and pay245060 shifts,7347228 comparisons and
7102355 scans. Root inspected the scope; these are independent
mechanism checks, not claimed finite production-parameter tests.

Root's `verify_root_oct28_inverse_calendar.py/.json` separately checks
24 exact large-integer P87/P86 parameter cases, including original-size
first-anchor guards, actual stage indices, total retained loss, partial-
top digit lower counts and the normalized recursive lower coefficient.
It does NOT materialize or claim to execute their enormous arrays.
Lower's updated RF audit was also independently rerun by root, including
its3072 globally rank-separated finite blocks and exact older orders.
All these fresh checks completed with exit zero. No frozen verifier or
registered proof section was rerun or edited.

## GI8. No choice of fixed physical ratio in this polynomial-radix family reaches the target joint budget

The comparison with scans gives a broader architecture boundary without
claiming a lower for arbitrary words. Fix B=h0^(theta+o(1)), with one
constant0<theta<1, and allow ANY dyadic physical ratio2<=R<B/2 chosen
in advance for the entire N-word. Retain GI1's bounded integer unit
updates and the same complete row requests. Put L0=log2 h0 and
q=log2 R. Then t=Theta(L0) and q=O(L0).

There are Omega(h0/q) actual rows with exponents between h0/4 and h0/2,
and each has Omega(h0/t) requested offsets. Every such gap is at most
2 sqrt(2N), so every such complete pass performs at least N/2 scans
for all sufficiently large N. Consequently, independently of the input,

    scans >=c N h0^2/(t q).                       (GI14)

When R>=1024, the same uniform GI calendar and M=R/256 give

    worst_moves >=c' N R h0^2/(t L0).            (GI15)

Here M divides B and M<=h0, so all loss and level-count constants used
above can be chosen uniformly over these R. A standard complete
insertion pass makes at least one actual key comparison for each outer
root scan, and at least one for each successful shift. Thus its worst
actual comparison cost is at least the larger of GI14 and GI15.

If q<=log2 L0, GI14 is at least c N h0^2/(t log2 L0). If q>log2 L0,
then R>L0 and eventually R>=1024, so GI15 is stronger than that same
lower. Hence EVERY fixed-R choice in this stated architecture obeys

    worst_comparisons, worst_TOTAL
       =Omega(N h0^2/[log h0 * loglog h0]).      (GI16)

This exceeds the proposed N h0^2/(log h0)^2 joint budget by a growing
factor. GI16 does not assert that this architecture attains its lower,
nor that successful moves alone satisfy GI16 for small R: in that case
the obstruction can be its input-independent scan bill. Constant R2
may still admit an improved upper of its own larger scan order; the
unrestricted optimal Shellsort problem still allows entirely different
row structures, helpers, orders and schedules and remains open.

## GI9. Predetermined variation of the physical ratios does not remove the joint obstruction

The same joint architecture lower extends to an arbitrary predetermined
sequence of dyadic physical ratios, without recomputing any parameter
from the input. Keep ONE B=h0^(theta+o(1)),0<theta<1, for the word, and
let each anchor transition have2<=R_s<B/2 and q_s=log2R_s. Continue
the actual rows through the interior exponent band as before, and
retain GI1's bounded odd integer update |lambda_s|<B. Gaps or helper
operations outside this specified row architecture are not covered.

First, a selected row needs only ITS IMMEDIATE ratio R_s to be large.
At depth k its older physical anchor is at least R_s*2^(k-1)H, because
all other older ratios are at least two. For M_s=R_s/256 the carry error
is8HM_s k=R_s H k/32<=G/32, using k<=2^(k-1). Thus GI2--4 and the
uniform arbitrary-endpoint full-prefix fiber hold with this row's own
M_s, regardless of the other ratios. M_s divides B and is at most h0.
Nothing requires the selected rows' M_s to be equal.

Put L0=ceil(log2h0); eventually t<=L0. Let p count all actual ending
anchor exponents in [ceil(h0/4),floor(h0/2)]. If

    p>=h0/(1024 log2 L0),                         (GI17)

then their actual offsets and scans already give
C>=c N(h0/t)p>=c' N h0^2/(t log2L0), as in GI14.

Otherwise partition the interior band into COMPLETE half-open bins
(a,a+32L0] of width32L0, discarding at most two endpoint fragments.
There are at least h0/(256L0) such bins for all sufficiently large h0.
For rows whose ENDING exponent lies in a bin, the sum of their q_s
is greater than32L0-t>=31L0. Indeed include the incoming transition
from above the bin; the last ending exponent is at most a+t, because
the next transition, of size at most t, leaves the bin. This is a
telescoping statement about the actual anchor sequence.

Call a bin good if its row count is at most L0/log2 L0. The number
of bad bins is less than p log2L0/L0<h0/(1024L0). Hence a positive
fraction of all bins, Omega(h0/L0), are good. Every good bin contains
an actual row with

    q_s>=31log2L0, hence R_s>=L0^31.               (GI18)

Choose one parity of the ORIGINAL bin indices that contains at least
half the good bins, then choose such a row in each retained good bin.
This parity is not taken in a compacted list of good bins. Consecutive
chosen exponents are separated by at least32L0, so their anchor sizes
drop by at least h0^32. The first chosen anchor is below2^(h0/2).
They are therefore a valid guarded recursive calendar with
Omega(h0/L0) levels, uniform m_s>=c h0/t, and total lost mass tending
to zero by GI8's bound70Hm_s^2M_s/L_parent. The chosen M_s exceed4
eventually. All child words retain the ORIGINAL varying ratios/units;
the recursive input construction never changes them.

GI12 on this one static recursively constructed input now gives

    worst_moves>=c N (h0/L0)(h0/t)(L0^31/256),     (GI19)

which is much stronger than N h0^2/(t log2L0). Combining the sparse-
row branch GI19 with the dense-row scan branch GI17 proves

    worst_comparisons, worst_TOTAL
      =Omega(N h0^2/[log h0 * loglog h0])         (GI20)

for this entire variable-ratio polynomial-radix architecture. This
includes occasional fast jumps separated by small-ratio rows; their
old physical prices still satisfy the immediate-ratio bound above.
It does not lower successful moves alone in the dense-scan branch,
does not establish an upper attaining GI20, and does not apply to
arbitrary fixed Shellsort words. In particular the main unrestricted
matching objective remains open.
