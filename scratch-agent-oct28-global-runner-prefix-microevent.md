# Literal insertion rectangles from runner-prefix order statistics

2026-10-28. A concrete exact interface for actual complete-insertion
microevents, followed by legitimate old-gap interlacing and an ACTUAL
all-input per-pass move/drop payer when many g-r,g+r orders are held.
It does not yet pay the full-row or whole-word coarse fee. It distinguishes
pass ENTRY constraints from literal
microstates; old gap orders are not assumed to survive inside insertion.

Existing IE4 proves small-rectangle packing in matching windows, while
IE5 shows that H-order alone permits one high key to recur in Theta(n)
literal empty rectangles on long runners. The formulas below retain
the prefix chronology which that escape uses.

## MP1. Exact state before an insertion's successful adjacent exchange

Fix one ordinary distinct entry array x of length N and real gap g.
At outer root i>=g, put a=i modulo g and B=x_i. Define, for every
residue r in[0,g),

    P_r(i)={r+kg:0<=r+kg<i},
    n_r=|P_r(i)|,
    S_r=sorted list of ENTRY keys x_s,s in P_r(i).

At the start of outer root i, every runner's processed prefix is exactly
S_r in increasing physical positions; unprocessed positions s>=i retain
x_s. This follows directly by induction over earlier REAL outer roots.

During this insertion let B's current site be p=i-lg, l>=0, and suppose
the next comparison succeeds against A at q=p-g. Write

    K=(p-a)/g, so A=S_a[K-1]                   MP1

with zero-based list indexing. Earlier shifts of THIS B affect active
runner sites at or to the right of p. Every site strictly between q andp
belongs to another residue. It lies belowi and has not changed during
this insertion. For each r!=a, let k_r be its unique site in(q,p), and
put v_r=(k_r-r)/g. The literal open-rectangle occupancy is EXACTLY

    h_e=sum_(r!=a) 1{B<S_r[v_r]<A}.             MP2

It is neither the pass-entry rectangle nor an arbitrary compatible
prefix state. The original prefix multisets and the actual root i fix
every order statistic in MP2, including same-pass imported keys.

## MP2. Exact CDF inequalities from genuine entry old gaps

Let a positive gap d genuinely be held at this pass ENTRY. Let

    b=(r+d) modulo g,
    ell=(r+d-b)/g,
    C_r(v)=#{s in P_r(i):x_s<v}.

An entry source site r+kg maps under +d to b+(k+ell)g whenever
k+ell<n_b. The target key is strictly larger than its source key.
There are

    target_unmatched=min(n_b,ell),
    source_unmatched=max(0,n_r-max(0,n_b-ell)).

Thus, for EVERY threshold v,

    C_b(v)<=C_r(v)+min(n_b,ell).                MP3

The safe whole-list quantile consequence is particularly simple:

    S_r[k-ell]<S_b[k],  ell<=k<n_b.             MP4

The source index exists: every target prefix site after its first ell
physical sites has a valid source predecessor belowi, so n_b-ell<=n_r.
To prove strict MP4, put v=S_b[k]. Of the k+1 target prefix keys<=v,
at mostell are unmatched. Every other key has a DISTINCT source key
strictly belowv. Thus at leastk+1-ell source keys are belowv, proving
MP4. This proof is pure entry order plus original-prefix multiset
accounting. It asserts no old d-order at a literal microstate.

In particular MP3 is an UPPER target-CDF bound, not a lower bound.
It can force target order statistics ABOVE a given source key. It does
not by itself force a point inside a successful event's numeric interval
(B,A). Reversing this direction would incorrectly turn old comparisons
into guaranteed rebate donors.

## MP3. The incoming LOW belongs in the target prefix

For a complementary order mapping an interior runner INTO the active
runner, the honest target prefix can include the current original root
i. Its entry key is the actual incoming LOW B=x_i. Put

    S_a^+=sorted(S_a union{B}).

All other runner prefix lists at cuti+1 are unchanged from cuti.
Applying MP4 at this cut retains the TRUE old entry inequalities,
while capturing the key which earlier same-pass interlacing omitted.

In particular if g-r is held, the literal interior key Z_r atq+r obeys

    Z_r<S_a^+[K]=A.                            MP5

The equality holds because A=S_a[K-1]>B: inserting B into the sorted
prefix moves A's index fromK-1 toK. The physical residue-wrap terms
cancel. This applies even at the FIRST successful crossing, where the
old list alone has no larger HIGH neighbor. No old-order assertion at
a literal microstate is being used.

## MP4. All but the LAST success have actual old-order donors

Let S be the genuinely retained additive gap semigroup at this pass
ENTRY, including earlier acquired orders at their original paid costs.
Set

    R_g={r:0<r<g, g-r inS and g+r inS},
    D_g=|R_g|.

For every r in R_g, the complementary lower bound from heldg+r is

    S_a[K-2]<Z_r                               MP6

whenK>=2. If this success is NOT the last successful crossing of its
outer insertion, the next original prefix HIGH S_a[K-2] exists and is
still strictly aboveB. Combining MP5--6 gives

    B<Z_r<A, for EVERY r inR_g.

These are D_g DISTINCT physical interior keys at the LITERAL event.
Thus

    h_e>=D_g for every nonlast success.         MP7

The last-success boundary is necessary: IE5's repeated smallest-HIGH
cover events are precisely last crossings, and do not contradict MP7.
There is no first-success exception and no reuse of adjacent-HIGH rank
gap inventory. An earlier weaker two-HIGH-neighbor bracket and its
rank-gap gate were superseded by including the incoming B in MP3.

Let I_g be the actual number of outer insertions making at least one
successful shift. There is exactly ONE last success per such insertion,
so over the SAME complete pass

    sum_e h_e>=D_g(W_g-I_g).

The exact ordinary inverted-transposition identity, applied at literal
microexchanges, gives

    Delta Inv=Inv(entry)-Inv(exit)=W_g+2sum_e h_e.

Consequently the ACTUAL all-input inequality is

    (2D_g+1) W_g <=Delta Inv+2D_g I_g,
    I_g<=(N-g)_+.                              MP8

Every acquired old order used in D_g is a real entry property; no
same-pass old order is assumed and no fresh input is substituted.
This is a per-pass payer, not merely a small rectangle representation.
For D_g=0 it reduces to the always valid W_g<=Delta Inv.

Actual comparisons satisfy C_g<=W_g+(N-g)_+, and scans equal(N-g)_+,
so MP8 retains the real failed comparisons/scans when used in a joint
bound. A whole-word upper must still control the chronological D_g
profile and the sum of the SAME actual inversion drops and scan bills.
No construction with the desired global budget is asserted here.

For a genuinely STRICTLY DECREASING gap word, every previously acquired
positive generator is larger than the current g. Its additive semigroup
has no positive element belowg, so D_g=0. MP8 is therefore directly
useful for nonmonotone revisits/helpers or another explicitly acquired
cross-order class. It does NOT pay descending DL/P87 targets merely
because they have a larger rho*g parent. Their useful complementary
orders are treated at their honest L=rho price below.

## MP5. Remaining whole-row obligation

MP2 expresses every actual small rectangle using one original entry
array and its prefix quantiles. MP3 and its matched-subsequence version
constrain those same quantities simultaneously for all genuinely held
old gaps. MP8 pays all nonlast events when both cross-orders exist.
For another architecture whose retained old orders provide only wider
complements, a useful upper proof still needs to pay repeated events or
their prefix-quantile escape, retaining the unmatched boundaries.

Neither summing independently extreme prefix lists nor replacing them
by conditional means preserves MP2's actual values. IE5's repeated-high
escape remains compatible with its H-order, and its fuller old odd-gap
constraints require their own analysis. No all-input coarse payer is
claimed merely from the exact representation for other retained classes.

## MP6. Complementary true parent orders give wider HIGH bands

Let d and Lg-d be genuinely held entry gaps for an integer L>=2, with
d=a_0g+r, 0<r<g and0<=a_0<=L-1. The same exact argument gives

    S_a[K-a_0-1]<Z_r<S_a^+[K+L-a_0-1].          MP9

whenever those indices exist. The upper list INCLUDES B. Since its
index is at leastK, that upper value equalsS_a[K+L-a_0-2] when that
old-list index exists. This recovers MP5 exactly forL=2,a_0=1.
It keeps the price L of the held
complementary parent instead of pretending it gives a width-two bracket.

For a collection of D DISTINCT nonzero residues, possibly with different
a_0 but one common L, assume the conservative interior conditions

    K>=L, S_a[K-L]>B, K+L-2<n_a.

Every corresponding literal Z_r is aboveB and belowU=S_a[K+L-2].
At leastD-h_e of them lie strictly in(A,U). In addition the L-2 original
active-runner HIGH keys S_a[K],...,S_a[K+L-3] lie in that interval and
are distinct from every other-residue Z_r. Consequently

    U-A-1 >=D-h_e+(L-2),
    U-A >=D-h_e+L-1.                            MP10

The same-a_0 version has its sharper L-a_0 upper band and lower boundary;
MP10 intentionally uses one uniform safe band for arbitrary a_0.

This applies honestly to a positive rho*g parent decomposition: each
genuinely held positive summand d has a genuinely held positive
complement rho*g-d, using the other summands and held anchors. Here
L=rho, and one must discard zero residues and duplicate residues before
countingD. For DL's displayed decomposition, at mostK far targets, one
old gap and one anchor residue contribute, so D<=K+2. With K about
rho/8, the HIGH band costs widthrho while D is onlyO(rho). MP10 supplies
no automatic asymptotic saving, no small occupancy contradiction, and
no reason to discard its O(rho) first/last insertion boundaries.

## Fresh exact audit and actual paid-prefix example

`scratch-agent-oct28-global-runner-prefix-microevent-audit.py` and its
JSON check4270 genuine complete passes,11578 literal successes,
104986 processed-prefix order-statistic values,316653 true held-order
quantile interlacings and31863347 CDF inequalities. They additionally
check3892 nonlast-success donor gates,1274 low-included one-sided upper
bounds,5202 complementary low-included bounds,1744 corrected wider-band
gates, and the actual MP8 aggregate on every pass. All checks pass.
Some classes have D_g=0, which is retained explicitly rather than
presented as a positive donor contribution;400 forced donor points
are counted in the nonlast gates.

A separate literal ordinary N=1024 original x_(2r)=512+r,x_(2r+1)=r
executes the actual complete word(2,4,3,1). The genuinely acquired2/4
passes are inert, paying1022 and1020 actual comparisons/scans. Its
g3 pass hasD_g=1 and pays43776 successful shifts,44795 comparisons
and1021 scans. It has511 nonempty insertions/last successes and
literal occupancy sum43605, so

    Delta Inv=43776+2*43605=130986,
    3W=131328 <=130986+2*511=132008.

The real final1 sorts the SAME original and pays342 shifts,1364
comparisons and1023 scans. No intermediate source, rank map or
unexecuted old-order assumption is used. The finite checks instantiate
the proof; no asymptotic construction is inferred from them.

## MP7. Both coefficients of the actual revisit payer are sharp

2026-10-28, root continuation. The MP8 coefficients cannot be uniformly
improved using only D_g and I_g. This sharpness statement concerns one
actual pass and its real acquisition, not optimal unrestricted sorting.

Fix ANY odd g=2a+1>=3. Take N=2m with m>=a+1 and the ordinary original

    x_(2r)=m+r, x_(2r+1)=r, 0<=r<m.

Execute the complete word (2,g,1). The first gap2 pass is inert on this
input, but its comparisons/scans are paid. The retained semigroup
generated by that actual acquisition is 2Z_nonnegative. Its complementary
residues are r=1,3,...,2a-1, so D_g=a. No old odd order is assumed.

IE5--6's literal alternating-source classification applies to every odd
g, without requiring g-1 to be dyadic. Every target event is

    high=m+u, low=b=u+a+t g<m, u,t>=0,
    literal occupancy h_e=min(u,a).

For a given low b>=a, its last success has u=(b-a) mod g, while every
earlier success has u>=g and therefore h_e=a=D_g EXACTLY. There are
L=m-a nonempty insertions. Writing L=qg+r with 0<=r<g gives exact fees

    I_g=L,
    W_g=g q(q+1)/2+r(q+1),
    J_last=sum_(k=0)^(L-1) min(k mod g,a),
    Delta Inv=g W_g-2a I_g+2J_last.             MP11

The last equation follows by counting the nonlast and last literal
rectangle points separately. Thus MP8's slack on the SAME input is
exactly 2J_last; its nonlast donor count has no hidden extra factor.

For each fixed g and m tending to infinity, W_g=Theta_g(m^2), I_g=O(m)
and J_last=O_g(m). Hence Delta Inv/W_g tends to g=2D_g+1. No inequality

    beta(D_g) W_g<=Delta Inv+alpha(D_g) I_g

with finite alpha(D_g) and beta(D_g)>2D_g+1 can hold on all ordinary
inputs satisfying those actual old orders. This uses a complete legal
history, not independently chosen entry or output statistics.

The boundary coefficient is sharp as well. At m=a+1, the target pass
has exactly one success, its actual rectangle is empty, and
W_g=I_g=Delta Inv=1. Therefore, when the left coefficient is 2D_g+1,
the coefficient of I_g must be at least 2D_g. This is an actual smallest
runner example, not a limit argument.

The sharp family does NOT make gap2 acquisition cheap on every input.
For example, on the reverse ordinary input of even size N, the same
first complete gap2 pass pays exactly

    W_2=(N/2)(N/2-1)=Theta(N^2).

Thus the whole fixed word (2,g,1) has quadratic worst-case moves,
regardless of how favorable the subsequent MP8 certificate is on the
alternating source. A useful nonmonotone construction must obtain the
smaller complementary order after a separately paid effective prefix;
MP8 does not absorb that earlier acquisition into a later inversion drop.
Its actual comparisons and TOTAL are quadratic as well: C>=W, every
swap decreases ordinary inversions, C<=W+3N, and scans<=3N. These
bounds hold uniformly even when the chosen odd g depends on original N.

Fresh root checker `verify_root_oct28_cross_order_payer_sharpness.py`
and JSON execute sixteen complete ordinary (2,g,1) histories, checking
74,428 actual target moves, their literal occupancy, last-event
compensation, independent entry/exit inversion counts, and actual
comparisons/scans through final sorting. Four reverse originals check
the exact acquisition fee separately. All checks complete with exit0.
The sharpness and acquisition statements are the all-parameter proofs
above; the finite cases do not establish an improved sorting rate.

## MP8. Complementary donors are surviving holes, not consumed acquisition credit

For a productive new gap g, assume g is NOT in the genuinely held
semigroup S; otherwise its pass is inert. Every r counted by D_g is
itself a hole of S: if r belonged to S, adding the held g-r would put
g in S. Since 0<r<g, adjoining g cannot fill this r either. Moreover,
r and g-r cannot both be counted by D_g, since that would put both
positive summands in S and again imply g in S. For even g the midpoint
r=g/2 is excluded for the same reason. Therefore

    D_g <= min(floor((g-1)/2),
               #{0<r<g:r notin <S,g>}).         MP12

If the new semigroup has finite genus, the second count is at most
that remaining genus. The factor in inequality MP8 is therefore at most
g for productive odd g (and at most g-1 for even g). This is consistent
with MP7's exact odd-gap attainers.

It would be incorrect to treat D_g as a count of holes consumed by
the acquisition. For example, start with S=<2,2L+1> and adjoin
g=2L-1, L>=2. Here D_g=L-1, but the genus decreases only from L to
L-1: exactly ONE hole is filled. The donor residues are the smaller
odd holes that survive. Repeating smaller odd acquisitions can use
many of the same remaining residues, and each real scan remains paid.
MP12 is a structural restriction on a proposed accounting argument,
not a new lower bound for arbitrary Shellsort words.

A conditional odd-gap merger of already 2-sorted inputs is not a new
route around this acquisition problem. The project already treats
its O(N log N) upper and matching comparison obstruction in sections
272--274 and318. Completing recursive binary sorted barriers therefore
does not become a faster unrestricted construction merely by expressing
the same local work through inequality MP8. A new application must use
a genuinely different paid interleaving or another inherited state class.

## MP9. Missing old orders cannot be paid solely by their net inversion-count drop

An approximate-old-order version would be useful, because an arbitrary
small-gap acquisition cannot be assumed inexpensive. The following
seven-key example excludes one natural proposed correction, without
weakening the exact-held theorem.

Take the ONE ordinary original

    x=(2,3,0,4,5,6,1)

and execute the full word (4,3,1). The gap4 prefix is genuinely inert.
At the gap3 entry, gap2 is NOT held: its runner inversion count is3,
while gap4's count is0. The real gap3 pass produces

    F_3 x=(1,3,0,2,5,6,4).

Its only two successes insert the original low key1 at root6, first
past high4, then past high2. Both literal rectangles are empty, so

    W_3=2, I_3=1, sum h_e=0, Delta Inv=2.

Treating the missing pair of orders2,4 as if it supplied D=1 would
give left side3W=6 and right sideDelta Inv+2I=4. The deficit is2.
But the two old runner inversion counts after the pass are STILL3
and0, respectively. Thus their net drops are BOTH ZERO.

No finite multiple of these net drops can correct the deficit. This
also excludes taking their positive parts in this example, since each
individual drop is zero. It does not exclude charging the initial
defect, weighted defects, or an actual chronological disagreement bank.
In particular the proved inequality MP8 remains valid: for the truly
held semigroup generated by4 there is no complementary pair atg3,
so its legitimate D_g is0.

The same original completes the real final gap1 and sorts. The root
sharpness checker now records this literal history, both old-order
defect counts, the target endpoint, and comparisons/scans. It also
checks MP12 on1,686 productive semigroup-gap cases and the one-filled-
hole example at63 values ofL. All checks complete with exit0. None of
these checks supplies the still-missing global approximate-order payer.

## MP10. Even all diagonal binary-tail drops can vanish while the donor deficit is positive

2026-10-28, root solo continuation. The fixed-physical-lag positive-span
stock and its single-threshold binary components are already known to
contract under every complete gap sort; see section247 and
`scratch-agent-fixed-lag-weighted-contraction-61.md`. Section334 and
`scratch-root-twolevel-lag-unit-transport.md` further retain the distinct
two-threshold tails. Those classical/project interfaces are reused here,
not claimed as new. The point is a precise boundary on an approximate
version of the current donor payer.

For a physical lag d define

    T_d(u,v;x)=#{i:i+d<N, x_i>=v, x_(i+d)<u},
    U_d(x)=sum_i (x_i-x_(i+d))_+
          =sum_(t=0)^N T_d(t,t;x).

Consider the ONE ordinary original of length20

    x=(13,0,1,10,2,3,16,6,4,12,5,8,17,7,14,15,18,11,19,9).

Execute the complete word (6,3,1). Its genuine gap6 prefix is inert,
so the target has actual 2g-order at entry; analytical median-round
availability cannot remove the issue. The real gap3 endpoint is

    y=(10,0,1,12,2,3,13,5,4,15,6,8,16,7,11,17,9,14,19,18).

The target pays W=8 and I=6, with literal occupancy sum1. Thus
Delta Inv=10, and pretending the missing cross-orders2,4 supplied
D=1 gives a positive deficit

    3W-Delta Inv-2I=24-10-12=2.                MP13

Nevertheless, for EACH of the two physical lags d=2,4 and EVERY
integer threshold t=0,...,20, the exact vectors satisfy

    T_d(t,t;x)=T_d(t,t;y).                     MP14

In particular U_2 stays45 and U_4 stays37. ANY potential depending
only on these two complete diagonal vectors has exactly zero change,
regardless of whether it is a linear combination or a nonlinear function.
Its net decrease therefore cannot supply the positive MP13 correction.
This is stronger than the unweighted runner-count example in MP9.

The statement is deliberately about those TWO physical lags. It does
not say that every multiple of them has zero loss, or exclude a reserve
using all old-runner lags. It also does NOT exclude the off-diagonal
two-threshold information. That distinction is witnessed explicitly:

    T_2(2,11;x)=1, T_2(2,11;y)=0,
    T_4(3,11;x)=1, T_4(3,11;y)=0.

There are26 strictly decreasing off-diagonal coordinates at lag2,
with total unit loss26, and21 at lag4, with total unit loss22. All
two-threshold tails satisfy the established nonincrease on this same
pass. Thus preserving the full diagonal binary histories does not
preserve the cross-rank information which an approximate donor account
may need. No bound by that finer information is proved merely by this
example; its event assignment and whole-history load remain obligations.

The root checker independently executes the prefix, records every
target microexchange, checks both full diagonal vectors and all462
ordered two-threshold coordinates, and executes the real final gap1.
The complete ordinary word sorts with50 moves,98 comparisons and50
scans. Every check exits zero. The exact-held MP8 theorem is unaffected:
the current genuinely held gap6 does not supply the missing cross-orders
2 and4, so its legitimate complementary count is0.

## MP11. A quadratic family invisible to both diagonal cross-lag inventories

The preceding finite example extends to an explicit all-parameter family.
Fix ANY g>=3 and m>=1, and put L=2m+1, N=gL and A=(g-1)L. Define a
length-L permutation P by

    P_(2r)=m+r, P_(2r+1)=r, 0<=r<m;
    P_(2m)=2m.

It is 2-sorted and its last value is its maximum. Build ONE ordinary
length-N original in cells of length g:

    x_(gj)=A+P_j,
    x_(gj+s)=(g-1)j+s-1, 1<=s<g, 0<=j<L.     MP15

The active residue0 contains all the large ranks A,...,N-1. Every other
site contains a smaller rank, assigned in increasing physical order.
Thus x is a true permutation and holds2g-order: the active chain is
2-sorted, and all other chains are increasing. Execute the actual word
(2g,g,1), whose first pass is inert and still pays its scans/comparisons.

The target g-pass sorts only P. Every physical interior site of any
successful exchange is one of the globally SMALL keys, strictly below
its incoming active key. Consequently ALL target microrectangles are
empty, regardless of how many previous shifts have occurred. Exactly
the m low members of P make nonempty insertions, giving

    W_g=m(m+1)/2, I_g=m, sum_e h_e=0,
    Delta Inv=W_g,
    3W_g-Delta Inv-2I_g=m(m-1).                 MP16

For fixed g, the attempted D=1 correction therefore has a quadratic
deficit in N, not just an isolated constant-sized defect.

Both complementary physical-lag diagonal vectors remain EXACTLY fixed.
At lag g-1, the only possible HIGH-to-LOW pairs start at every active
site gj and end at the final SMALL site of the same cell. At lag g+1,
they start at active sites j=0,...,L-2 and end at the first SMALL site
of the next cell. All SMALL-to-SMALL pairs are ordered, and a SMALL
source cannot exceed an active target.

For a threshold t<=A, all active keys are above the threshold; the
binary count depends only on the unchanged SMALL targets. For t>A,
all those targets are below it; the count depends only on the entire
active multiset at lag g-1, or that multiset with its fixed last maximum
removed at lag g+1. Sorting P changes neither. Hence, for EVERY t,

    T_(g-1)(t,t;x)=T_(g-1)(t,t;F_gx),
    T_(g+1)(t,t;x)=T_(g+1)(t,t;F_gx).           MP17

Their positive-span sums stay respectively

    U_(g-1)=[gL^2-(g-2)L]/2,
    U_(g+1)=(L-1)(gL-2)/2.

No net-drop potential depending only on these entire two diagonal
vectors, even with any additional O(N) root/scan allowance, can pay
the MP16 deficit uniformly in m. This does not rule out paying their
INITIAL stock: the displayed stocks are already quadratic. Nor does
it exclude other physical lags or off-diagonal rank information.

All costs belong to the same complete ordinary history. After the
target, the active keys are increasing but still precede SMALL keys
in later cells. The real final gap1 pays (g-1)L(L+1)/2 moves. Exact
whole-word counts are

    W_total=m(m+1)/2+(g-1)L(L+1)/2,
    C_total=W_total+3N-3g-3,
    scans_total=3N-3g-1.                       MP18

The comparison formula retains the one target insertion reaching a
runner root and the one final insertion reaching the global root.
No hidden sorting cost or re-ranking occurs.

## MP12. A coupled off-diagonal staircase does see the actual active work

The failure above identifies missing information rather than eliminating
the two-threshold route. In fact the same embedding admits an exact
positive certificate. For each j=0,...,L-1 select the ordered thresholds

    u_j=(g-1)(j+1), v_j=A+j+1

at the SAME physical lag g-1. These thresholds depend only on the fixed
cell geometry and rank allocation, not on the permutation P. More
generally, allow ANY ordinary P in the active residue; the following
single-target statement does not require it to be 2-sorted or to have
a fixed last maximum.

The small endpoint condition selects exactly cells t<=j. Therefore

    T_(g-1)(u_j,v_j;x)=#{t<=j:P_t>j},
    T_(g-1)(u_j,v_j;F_gx)=0.

The actual loss of this ONE fixed staircase is

    B_stair=sum_j Delta T_(g-1)(u_j,v_j)
           =sum_t (P_t-t)_+
           =(1/2)sum_t |P_t-t|.                MP19

The classical footrule/inversion inequalities give the concrete target
fee comparison

    B_stair<=W_g=Inv(P)<=2B_stair.             MP20

For MP15's explicit 2-sorted P, every high member moves only right and
every low member only left, so Inv(P)=sum(P_t-t)_+. Thus W_g=B_stair
EXACTLY even though both diagonal banks in MP17 have zero loss. The
ordinary target fee is being seen by a jointly chosen physical-lag and
two-rank-threshold staircase, not by a uniform threshold average.
This specializes the standard prefix-count/footrule identity and the
already established fixed-lag two-threshold interface; it makes no
priority claim for those underlying tools. On the bad family the
staircase bank itself is quadratic, so detecting it is not a smaller
complexity bound.

MP19--20 are restricted to the stated actual embedding. They neither
establish that an arbitrary prefix produces this rank allocation nor
supply a small initial staircase bank for arbitrary inputs. Choosing
different staircases at later scales needs a shared load argument; they
cannot be reset or independently maximized. The useful positive result
is the exact fee interface and its demonstrated distinction from the
insufficient diagonal information.

The expanded root checker executes eleven complete ordinary MP15
histories, including g=3,5,8, verifies all target rectangles and diagonal
equalities, the exact MP19 staircase loss, and all three whole-word costs
through final sorting. Seventy-two additional arbitrary active
permutations check the general MP19--20 interface, including59 cases
where W_g is strictly larger than B_stair; they do not silently assume
the special 2-sorted active pattern. Each also executes final gap1.
All checks finish with exit0. The parameterized
proof above, not finite extrapolation, supplies the quadratic obstruction
and the restricted staircase certificate.

## MP13. All diagonal tails of two ENTIRE runners can remain unchanged

2026-10-28, solo root continuation. Replacing the two exact physical
lags in MP10 by all their positive multiples does not provide a general
net-drop correction either. This section resolves that specific proposed
extension; it is not a lower bound for arbitrary schedules or a refutation
of two-threshold inventories.

Take the ONE ordinary original

    x=(9,1,5,0,10,2,11,3,12,8,15,4,13,7,16,14,17,6)

and execute the complete word (6,10,4,1). Its first two passes are
genuinely inert. They establish twice each desired cross-order3,5,
but do NOT establish3 or5 themselves. At targetg4, the only unsorted
runner segment is the sequence8,7,6 at physical positions9,13,17.
The real target makes exactly the following exchanges:

    root13: (8,7) at sites9,13;
    root17: (8,6) at sites13,17;
    root17: (7,6) at sites9,13.

Each literal open rectangle is empty. The target has W=3,I=2,
Delta Inv=3, and its endpoint y differs from x only by interchanging
values8 and6 at sites9 and17. Pretending the missing cross-orders3,5
supplied D=1 would require an extra

    3W-Delta Inv-2I=2.                         MP21

Nevertheless for EVERY positive multiple d of3 or5 with d<18,
and EVERY threshold t, one has

    T_d(t,t;x)=T_d(t,t;y).                     MP22

Here is a finite exact proof rather than an inference from sampling.
Only lags3,5,9 have nonzero inverted pairs; the others6,10,12,15 are
already held and stay held. At each of those three nonzero lags the
entire change of inverted endpoint pairs has the form

    removed: (p,8), (q,6);
    added:   (p,6), (q,8),      8<p<q,

with (p,q) respectively(11,16),(10,13),(9,12). All other inversion
pairs are unchanged. For t<=6 or t>8, the low-threshold status is
the same for both low endpoints. For6<t<=8, exactly one low qualifies,
and BOTH highs qualify. Thus the two old pairs and two new pairs
contribute the same binary count at EVERY t. This proves MP22.

In fact the separate HIGH and LOW endpoint marginals of the inversion
pairs are unchanged at every such lag. Any potential depending only
on those separate marginals has zero net change as well. This includes
every separable endpoint kernel f(high)+h(low), weighted across any
of these lags, and their positive-span sum. Explicitly,

    U_3=48, U_5=31, U_9=11

before and after, with all other relevant U_d zero. Hence the complete
runner stocks sum_(k>=1)U_(3k) and sum_(k>=1)U_(5k) also have zero drop.
There is no boundary truncation hiding an omitted positive multiple.

The JOINT rank pairing does change. For example,

    T_3(7,12):2 ->1,
    T_5(7,11):2 ->1,
    T_9(7,10):1 ->0.

The switched endpoint rectangles have10,6,6 strictly decreasing
two-threshold coordinates respectively. Thus the surviving route needs
joint high/low rank information, other physical lags, an initial
defect payment, or a different account. MP22 does not invalidate the
full two-threshold nonincrease proved earlier in section334.

The real final gap1 sorts the SAME original. Its complete word pays
44 moves,93 comparisons and51 scans. The positive MP21 deficit is
therefore compatible with a literal complete ordinary history and
paid old orders, not just two arbitrary arrays.

The example extends to any number k of rank-separated physical blocks
of length18. Every original block is a translated copy of x. No
inversion crosses a block boundary, so every old/current pass has the
same local successful trajectory. Cross-block pairs are always ordered.
Consequently MP22 holds for ALL positive multiples of3 or5 below the
new length18k, not merely the original seven lags. The target has
W=3k,I=2k,Delta Inv=3k and approximate deficit2k. This direct-sum
extension is only linear in N: it does NOT rule out an O(N) additive
allowance in a more permissive theorem. The quadratic MP11 family
and its stronger allowance obstruction concerned only two exact lags;
those two scopes must not be merged.

Fresh `verify_root_oct28_full_runner_diagonal_defect.py/.json` checks
the exact switched endpoint pairs and both marginals, all diagonal
tails and all ordered two-threshold tails of the base case, and four
complete direct-sum histories with1,2,4,8 blocks. Every actual prefix,
target and final1 executes, and all comparisons/scans are retained.
The total number of diagonal equalities is12,704. Every check exits0.
The explicit endpoint-pair calculation above proves the invariant
without extrapolating from those finite runs.

## MP14. Every width-three residue can be present without a nonlast donor

2026-10-28, solo root continuation. MP6's honest price L cannot be
replaced by the width-two nonlast-donor conclusion. An explicit family
shows the distinction even when ALL nonzero residues have true parent
pairs, and all parent requests are nonvacuous.

For any g>=2, put N=2g+1 and use the ordinary original

    x_0=g+1,
    x_i=i-1 for1<=i<g,
    x_g=g,
    x_i=i+1 for g<i<2g,
    x_(2g)=g-1.

Every gap d in[g+1,2g-1] is strictly held. A pair starting at0 ends
at one of the largest ranks; every other valid source is at a position
belowg with rank at mostg-2, whereas its target is larger, including
the last rankg-1. Execute these actual gaps in descending order. They
are inert on this SAME original and each has at least two valid roots.

For EVERY r=1,...,g-1 the two genuine positive orders

    d=g+r, 3g-d=2g-r

are in that acquired band. Thus the width-three complement set has
D=g-1 distinct nonzero residues. The actual targetg-pass nevertheless
has exactly three successes, all in the runner at sites0,g,2g:

    rootg: swap(g+1,g);
    root2g: swap(g+1,g-1), then swap(g,g-1).

Their literal rectangles are ALL empty: the first physical interval
contains only the smallest ranks, and the second contains only the
largest ranks. The middle event is genuinely NONLAST. Every other
g-runner is increasing. Consequently

    W_g=3, I_g=2, Delta Inv=3, sum_e h_e=0.     MP23

Replacing the width-two D_g by the width-three complement count would
make the alleged payer fail by2D=2(g-1). In particular even a positive
per-residue lower donor contribution at EVERY nonlast success is false
for width three. The original MP8 is unaffected: no acquired generator
is smaller thang, so its true width-two D_g is0.

This family does not refute a theorem which exempts the last TWO
successes of each insertion: all three events here are in that boundary
class. It also does not produce large aggregate work. Both limitations
are important when considering wider-parent extensions.

The complete word ends with real gap1. Put B=(g-1)(g+2)/2, the exact
scan bill of the descending parent band. Then

    W_total=2g+1,
    C_total=B+5g-1,
    scans_total=B+3g+1.                        MP24

The target alone has3 moves,g+2 comparisons,g+1 scans; final1 has
2g-2 moves and4g-3 comparisons. Thus the dense acquisition has a
quadratic scan bill on this length2g+1 source even though its moves
are zero. All actual costs remain present.

There is a complementary positive aggregate statement for this FULL
band, as a specialization of the existing semigroup partner-degree
method (not a new general principle). For g>=3,

    3g=(g+1)+(2g-1),
    4g=2(g+1)+(2g-2),
    5g=(g+2)+2(2g-1).

All summands belong to[g+1,2g-1]. Hence everykg for k>=3 is held.
In each target runner, every inversion therefore has index distance
at most2. If a key has inversion partners on both sides at farthest
distancesa,b, transitivity makes those two outer keys an inversion
of distancea+b, so a+b<=2. Its total entry inversion degree is at
most2. Summing degrees gives the all-input conditional bound

    W_g<=N,
    C_g<=N+(N-g)_+.                            MP25

Thus a fully acquired wide band can control TOTAL target traffic even
though no per-nonlast donor conclusion holds. The unresolved issue
for a fast construction is obtaining enough such aggregate restriction
with fewer paid passes, not forcing the false local donor implication.
MP25 alone does not price the original acquisition or improve any
unrestricted Shellsort bound.

Fresh root `verify_root_oct28_wide_parent_boundary.py/.json` executes
nine MP23--24 complete ordinary histories and directly inspects all27
target events. Sixteen additional histories execute the real parent
band on arbitrary originals, check every held order and every target
entry degree, then execute targetg and final1. All checks exit0.

## MP15. Four parents suffice locally, but their literal recursive closure is dense

2026-10-28, solo root continuation. The full band in MP14 is a
sufficient acquisition, not a necessary one. For g>=3, its three
displayed identities use only the distinct parents in

    P(g)={g+1,g+2,2g-2,2g-1}.                 MP26

All parents exceed g and lie below2g. If these four orders are genuinely
held, the same3g/4g/5g argument proves W_g<=N. Duplicates are removed;
forg3 the set is just{4,5}. Each nonvacuous parent must actually have
been acquired or be justified by earlier positive combinations.

However, using this rule recursively without an additional choice does
NOT give a sparse global word. The parentg+1 is present at everyg>=3.
Starting with target3 and closing this rule up to the finite vacuous
boundary N forces every gap3,4,...,N-1. Supporting target1 by2,3 and
target2 by4,6 then gives the whole descending listN-1,...,1 (forN>=4).
Its exact scan bill isN(N-1)/2. This is a proof about THIS literal
parent closure, not all ways to certify the same local target.

Thus the useful local fact is the four-parent certificate; the global
lesson is that its recursive sharing cannot be assumed inexpensive.
The next construction makes such sharing explicit and prices it fully.

## MP16. A fully paid two-state sparse compilation still has quadratic-log scans

There is an all-N sparse alternative to that consecutive closure, but
it does not improve the known asymptotic benchmark. It is a specialization
of the classical positive-semigroup/Pratt-style method, not a claim of
a new optimal rate or of literature priority.

Define two types of gaps

    A: q=2^a5^b,
    B: 3q=3*2^a5^b,          a,b>=0.

For an A gapq, request parents2q and3q. These are respectively A andB,
and genuinely establish all multipleskq withk>=2. Thus the target's
entry inversion degree is at most1 and W_q<=floor(N/2).

For a B gapg=3q, use parents4q and5q, both typeA. Their positive sums
give3g=4q+5q,4g=3(4q),5g=3(5q). Hence the entry degree is at most2,
and W_g<=N. Every parent is STRICTLY larger than its child. This is
an acyclic physical ordering; no same-size or future order is assumed.

For arbitrary finite N, execute once each member of

    H_N={2^a5^b<N} union {3*2^a5^b<N}

in decreasing numerical order. Any formal parent>=N is vacuously held
on every finite input; any smaller parent has already executed. By
induction and preservation of earlier orders, both per-pass bounds
hold on EVERY original ordinary input throughout this same word.
For N>=2 the last gap is1 and the output is sorted; N1 uses no passes.
Actual comparisons obey C_g<=W_g+(N-g), and all scans are included.

The set is exactly the parent closure from1: the A operations generate
2q directly and5q viaq ->3q ->5q, while every3q is also requested.
Unique prime factorization makes all exponent pairs distinct and the
two types disjoint. The two states have avoided the consecutive-gaps
chain, but they still generate a two-dimensional exponent set.

The resulting scan count can be computed exactly without generating
an array. For f=1 or3 and eachb with f5^b<N, put

    A_b(f)=1+floor(log2((N-1)/(f5^b))).

Equivalently A_b(f) is the bitlength of floor((N-1)/(f5^b)); this
avoids any floating-point boundary issue. Then

    P_N=sum_(f=1,3) sum_b A_b(f),
    sum_(g inH_N)g=sum_(f=1,3)sum_b f5^b(2^A_b(f)-1),
    scans=N P_N-sum_(g inH_N)g.                MP27

Counting the integer points under a log-linear boundary gives

    P_N=(lnN)^2/(ln2*ln5)+O(lnN).

For completeness, at each fixedb the sum of the geometric gaps is
less than2N. There areO(logN) values ofb for each type, so the total
gap sum in MP27 isO(NlogN). Therefore the actual mandatory scans are

    scans=N(lnN)^2/(ln2*ln5)+O(NlogN).         MP28

This is Theta(Nlog^2N) on EVERY input, including the already sorted
input whose moves are zero and comparisons equal scans. Combining
with the all-input per-pass upper proves that this particular family
has worst comparisons and TOTAL of orderTheta(Nlog^2N). Its successful
moves have the proved O(Nlog^2N) upper; a matching moves-only lower is
not inferred from scans. No all-schedules lower follows from MP28.

Thus constant-size parents and a finite list of gap types are not by
themselves enough to reduce the full scan count. This completed
compilation is not a new faster candidate: its exact count already
precludes the desired improved joint rate. Any variation intended to
improve that rate must change the global closure/sharing structure or
the all-input fee mechanism, not merely point to the two local states.

Fresh `verify_root_oct28_sparse_parent_acquisition.py/.json` executes
138 complete ordinary histories, includingN1, nonpowers, and sorted,
reverse and random originals. It checks4,278 true parent-order premises,
61,752 exact entry-key degrees, every per-pass fee and complete sorting,
and exact MP27 scan counts. Twelve additional giant symbolic cases
check exact counts without materializing their arrays. All finish with
exit0. AtN1025 the same52-pass word pays40,215 scans on every input;
the sorted original pays zero moves and40,215 comparisons, while the
tested reverse/random originals pay1,246/4,665 moves. These examples
instantiate the proof; the asymptotic conclusion follows from MP27--28.
