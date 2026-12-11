# A first-tail-moment soft reference with a fully paid fixed sorting suffix

2026-10-27. This sharpens the existing CB5/IK2 soft-to-hard ANALYSIS
reference and uses the existing §307 numeric-label whole-word transport.
The new part is the clip-and-rank projection with first-tail-moment
distance, replacing CB7's32 times squared tail. It yields an actual
complete suffix with moves, actual comparisons and scans controlled on
ANY input obeying the prescribed soft bound. No hard maximum-displacement
premise is imposed on that executed input. No improved final ALL-input
Shellsort asymptotic order, global prefix cost or Lean verification is
claimed.

## SP1. Clip actual values at physical sites, then rank the clipped values

Let x be ANY ordinary permutation on0,...,N-1, and prescribe an integer
R>=1 independently of x. For every physical site i define

    z_i=clip(x_i, i-R, i+R).

Let y_i be the rank of(z_i,i) in lexicographic increasing order. Thus y
is an ordinary permutation, even when z has ties. Define the ACTUAL
original tail footrule

    L_R(x)=sum_i (|x_i-i|-R)_+.

Then

    max_i |y_i-i|<=2R,
    sum_i |x_i-y_i|<=2L_R(x),
    K_numeric(x,y)<=2L_R(x).                           SP1

Proof of the hard bound: if j>i+2R, then
z_j>=j-R>i+R>=z_i, so such j cannot precede i in the sorted list.
Hence y_i<=i+2R. Conversely every j<i-2R satisfies
z_j<=j+R<i-R<=z_i and must precede i, proving y_i>=i-2R.
Ties at the endpoints cause no problem; all inequalities involving
excluded j are strict.

The clipping displacement is EXACTLY sum_i|x_i-z_i|=L_R(x). Increasing
matching minimizes total absolute distance between two real multisets.
Match sorted z to the ranks0,...,N-1: this is precisely sum_i|z_i-y_i|.
The original matching z_i to x_i uses the SAME rank multiset and is a
feasible alternative, so

    sum_i|z_i-y_i|<=sum_i|z_i-x_i|=L_R(x).

The triangle inequality proves the label L1 bound in SP1.

For completeness, K_numeric here means the number of ADJACENT NUMERIC
LABEL transpositions, as in §307, not adjacent physical-site swaps.
The relative label permutation t is t(x_i)=y_i, so

    K_numeric(x,y)=Inv(t),
    sum_a|t(a)-a|=sum_i|y_i-x_i|.

The elementary Kendall<=footrule inequality gives the final bound.
One short proof: sort t by fixing its leftmost incorrect site i.
Its current value j>i and the current site k>i of value i are swapped.
The footrule drop is2min(j-i,k-i). The inversion drop is1+2m, where
m counts middle positions with values strictly between i and j, and
m<=min(j-i-1,k-i-1). Thus the inversion drop is at most the footrule
drop. Sum through the actual finite fixing process to the identity.

This proof must be done at PHYSICAL sites using x_i as a value. Clipping
the inverse-position vector and then invoking §307 with its physical
footrule would use the wrong metric. The independent checker calculates
the actual relative LABEL permutation and its inversion count.

The projection also preserves EVERY already ordered forward physical
pair. If i<j andx_i<x_j, then each input of(x_i,i-R,i+R) is strictly
below the corresponding input of(x_j,j-R,j+R). Their median is the
clamp, so z_i<z_j; ranking gives y_i<y_j. Thus the physical inversion
set ofy is contained in that ofx. This immediately preserves every
held gap and indeed any already ordered forward position poset.

There is an exact distance corollary:

    K_numeric(x,y)=Inv(x)-Inv(y).                       SP1b

To see this, an inversion of the relative LABEL permutationt compares
two ranks x_i,x_j whose physical-pair orientation changed. A pair
ordered inx cannot become inverted iny by the preceding proof. Hence
every such change removes exactly one original physical inversion,
and the count is exactly the inversion-number difference. This does
NOT assert Shellsort cost monotonicity under the projection: §307's
first-collision signs may still make either actual cost difference
positive. It supplies the exact metric paid in SP2.

There is also an ALL-convex-moments contraction. Choose a shortest path
fromx toy of adjacent NUMERIC-label transpositions, lengthK. Each such
step changes ordinaryInv by exactly+1 or-1. SP1b says the total change
is-K, so EVERY step removes one inversion and is an inverted exchange
at two actual physical positions. For an inverted exchange ofa>b at
i<j, the old displacements x_i-i=a-i andx_j-j=b-j have difference
(a-b)+(j-i)>a-b. The new pair subtracts a-b from the larger displacement
and adds a-b to the smaller, keeping both inside the old interval and
preserving their sum. Every convex displacement sum therefore decreases.
Sum through the analytical shortest path to obtain, simultaneously for
EVERY convex realfunctionphi,

    sum_i phi(y_i-i)<=sum_i phi(x_i-i).                  SP1c

Thus y retains the same actual second-moment and subgaussian certificate
asx, in addition to hard2R and ALL originally held position orders.
The same statement holds for sign-reversed position-minus-rank. This
does not execute the analytical adjacent-label path and does not waive
its whole-word distance charge in SP2. It gives a stronger sound
reference when several retained-order/moment properties are required.

## SP2. One analytical reference, no executed repair and no pass multiplier

For ANY fixed complete-insertion word w, including arbitrary order,
repetitions and vacuous gaps, existing §307 gives

    |W_w(x)-W_w(y)|<=K_numeric(x,y),
    |C_w(x)-C_w(y)|<=K_numeric(x,y).

Scans depend only on w andN. Therefore SP1 gives the SAME-word bounds

    W_w(x)<=W_w(y)+2L_R(x),
    C_w(x)<=C_w(y)+2L_R(x),
    TOTAL_w(x)<=TOTAL_w(y)+4L_R(x).                    SP2

The y construction is solely a proof reference. ONLY x executes the
word. No clipping, relabeling, sorting of z or repair prefix is executed
or treated as a free operation of Shellsort. The error is paid ONCE
for the entire word, not once per pass or helper.

This is the same legitimate soft-reference framework as CB5 in
`scratch-route-global-construction-oct19-color-block-localization.md`.
Its old reference cost was32 sum_(D>R)D². SP1 replaces it by
2 sum(D-R)_+, and handles actual comparisons simultaneously through
the already proved §307 theorem.

If the actual x additionally holds any retained setS, y ITSELF already
holdsS by SP1b's preceding pair-preservation proof. Thus SP2 directly
uses the SAME retained image, hard2R and within2L_R ofx. Unlike the
older IK2 repair of its older reference, no extra analytical S-sorts
are required here. No reference repair is executed on the actual input.

## SP3. A concrete complete fixed suffix, actual W/C/scans included

Given the prescribed R and lengthN, execute once each gap

    w_R={2^a3^b<min(N,4R):a,b>=0}, in decreasing order.

Gap1 is present forN>=2, so this sorts EVERY original permutation,
not only its reference. On hard2R reference y, ALL gaps>=4R are held:
for physical separation h>=4R, the two displacement bounds imply
ordered distinct values. Consequently every w_R-pass has real2g/3g
parents on y, from earlier passes or the original held tail. Each
reference pass is truly matching. Its move fee is at most floor(N/2).

Let t=|w_R| and the exact deterministic scan bill be

    B_R(N)=sum_(g in w_R)(N-g).

The ACTUAL original x need not have matching passes. Nevertheless SP2
and the hard reference give the full uniform upper

    W_(w_R)(x)<=floor(N/2)t+2L_R(x),
    C_(w_R)(x)<=floor(N/2)t+B_R(N)+2L_R(x),
    scans_(w_R)=B_R(N),
    TOTAL_(w_R)(x)<=2floor(N/2)t+2B_R(N)+4L_R(x).     SP3

Every earlier prefix producing x remains paid separately. Here no
Gaussian input is silently replaced by a uniform hard-neighbor input;
the unbounded actual tail retains its explicit2L_R/4L_R bill.

## SP4. Only a second moment is needed for the total complexity order

Suppose a prescribed V>=0 bounds the actual second moment,

    sum_i(x_i-i)²<=NV.

For R>0 and any d>=0, (d-R)_+<=d²/(4R), since(d-2R)²>=0 on d>R.
Therefore L_R<=NV/(4R). Choose the FIXED integerR=max(1,ceil V).
Then L_R<=N/4. Since t=O(1+log²(R+1)), SP3 proves the complete
suffix bound

    TOTAL=O(N[1+log²(V+2)]).                           SP4

The same-order conclusion with V=sigma² is O(Nlog²(sigma+2)). Thus
this order is NOT uniquely Gaussian: the sharper Gaussian information
improves the actual truncation radius and finite resource bill.

## SP5. Gaussian tails give a much shorter physical cutoff, no logN factor

Suppose the actual deterministic displacement histogram has

    (1/N)sum_i exp(theta[x_i-i])<=exp(theta² sigma²/2)
    for EVERY realtheta,

with a prescribed sigma. This is exactly the ordinary displacement
stock supplied by geometry's actual rank-time concentration theorem;
sampling the histogram is analysis only, not random INPUT or WORD.

Chernoff and integration yield, for sigma>0,

    L_R/N <=2 integral_R^infty exp(-t²/(2sigma²))dt
           <=(2sigma²/R)exp(-R²/(2sigma²)).            SP5

Choose before input

    R=max(1,ceil[sigma sqrt(4ln(sigma+2))]).

The exponential factor is at most(sigma+2)^(-2), so SP5 is O(1)
uniformly; hence L_R=O(N). If sigma0, the input is identity andR1
still gives a valid bound. The actual complete suffix thus satisfies

    TOTAL=O(N[1+log²(sigma+2)]),                       SP6

using cutoff4R=O(1+sigma sqrt(log(sigma+2))) rather than the
second-moment choice O(1+sigma²). The cutoff has NO logN or maximum
displacement in it. Rare original keys beyond2R are retained and paid
by SP5. Deleting their cost or declaring the actual input hard2R would
be unjustified and is not used.

## SP6. Arbitrary finite joint-cost kernels can replace Pratt

This reuses the established finite rank-window/joint-cost transfer in
`scratch-route-word-selection-window.md`, F4/F5. Let c=4R and take
the cofinite held setS={0} union[c,infinity). Its least gapq=c has
Apéry maxima<=2c-1, hence normalized height at most2 and the safe
joint finite-window padding K_J<=4c=16R.

Let w be ANY original ALL-input sorter on lengthm>16R with a proved
uniform TOTAL certificate F(m). Restrict and canonicalize its suffix
onFix(S), deleting only genuinely held inert gaps, repeats and suffix
after first1, to obtainU. Existing F4/F5 give on ALL lengthsN and
every hard2R reference

    TOTAL_U(y)<=N F(m)/(m-16R).

Combining the SAME actual U with SP2 yields the complete soft-input
word estimate

    TOTAL_U(x)<=N F(m)/(m-16R)+4L_R(x).                SP7

U contains1, so it really sorts the original x at EVERY N. Its actual
comparison/scans bill is included in the finite TOTAL transfer. The
source w must have a true all-original-input certificate; an optimum
over independently chosen threshold states is not a substitute.

For Gaussian checkpoints, take R fromSP5. For example m>=32R gives
TOTAL<=2N F(m)/m+O(N). Taking m/R to infinity slowly makes the density
factor1+o(1), while logm/log(sigma+2)->1 for a polylogarithmic ratio.
This gives a precise recursive building block at a soft concentration
scale, without an executed dense repair or a boundary factor involving
N. It does not itself pay the global prefix that produced sigma.

## SP7. Fresh exact projection and literal complete histories

Run:

    python scratch-agent-oct27-global-build-soft-projection.py

The new standalone checker imports no old verifier or project analyzer.
It exhausts362879 projection cases: every ordinary permutation through
N8 and every integerR1..N. It checks clipping/ranking L1 separately,
hard2R, and the ACTUAL numeric-label Kendall distance obtained by
inverting t(x_i)=y_i. It also checks preservation of EVERY originally
ordered forward pair and the exact SP1b inversion-drop identity.
It additionally checks all ordered-displacement partial sums, an exact
finite convex-majorization certificate for the simultaneous SP1c claim.
It separately checks5912 arbitrary full words
(including repetitions and vacuous gaps) and5912 complete truncated-
Pratt words against literal original/reference W/C/scans. Actual
reference parents and complete matching counts are checked before
every reference pass. No matching assertion is made onx.

Eighty-four larger complete moment-controlled histories throughN1024
include local disturbances and rare distant errors; actual original
W totals15886. Two cases have max actual displacement>2R, explicitly
checking that the executed input was not assumed hard. It verifies
the sharp tail point inequality4R L_R<=sumD² and the complete SP3
bound. All checks passed; the accompanying NEW soft-projection-audit.json
retains the data. The all-size projection and complexity statements
follow from SP1--7, not from the finite samples.

The useful global gate is now quantitative: construct a legal prefix
whose actual shared sigma (or V) and complete prefix TOTAL allow SP7
to close a better recurrence. Current rectangle/H-order acquisition
fees are NOT discarded, and this suffix compiler alone does not
improve the unrestricted optimum.

## SP8. A real low-move tail repair, with its quadratic scans retained

There is also an ACTUALLY executed soft-to-hard option, sharpening the
old CB4 real repair for the move-only objective. Execute every gap
N-1,N-2,...,2R once in decreasing order (empty if2R>=N). By the existing
full-descending maximum-inversion-span lemma, before every successful
g-exchange with g>=2R, ALL inversions of larger span are already absent.
For swapped valuesa>b at positionsi<j=i+g, this forces

    i<=b<a<=j.

Indeed every site left ofi has its key belowb, givingb>=i; every site
right ofj has its key abovea, givinga<=j. An inverted exchange at this
maximum span preserves all greater-span orders, so the assertion applies
at every actual microexchange, not only at pass boundaries. This is the
old FD1 mechanism, reused rather than claimed as a new invariant.

Let delta=a-b, t1=a-i, t2=j-b. Both old displacement magnitudes are
nonnegative and at leastdelta; after swapping they becomet1-delta
andt2-delta. Since t1+t2=g+delta>=2R+delta, the ACTUAL hinge-tail drop is

    L_R(before)-L_R(after)
      =min(delta,(t1-R)_+)+min(delta,(t2-R)_+)
      >=delta.

If either positive part is at leastdelta this is immediate; otherwise
their uncapped sum is at least t1+t2-2R>=delta. Therefore on the SAME
original executed repair prefix,

    sum_actual_repair_swaps delta <= L_R(initial),
    W_repair <= L_R(initial).                         SP8

All later physical inversions have span<2R. Its actual output holds
DenseTail(2R), has max displacement<2R, retains every original heldS,
and retains all convex displacement bounds by real inverted-exchange
contraction. The hard-displacement conclusion follows, for example,
because a key displaced right by at least2R would need at least2R
larger-key predecessors, whereas all its inversions are within2R-1
physical sites; the left-displaced case is symmetric.

No comparison saving is hidden. Its exact scan bill is

    B_dense=binom((N-2R)_++1,2),
    C_repair<=W_repair+B_dense.

Gaussian R fromSP5 or second-moment R fromSP4 gives an ACTUAL O(N)-move
repair. One may then append a real truncated Pratt suffix or any true
hard-image finite kernel, preserving all actual endpoint premises.
The dense scans remain potentially quadratic, so SP8 cannot replace
SP2/SP3/SP7 in a claimed fast TOTAL construction. It is a sharper
move-only implementation interface, not a waiver of actual key tests.

The NEW soft-projection checker additionally exhausts22742 real repair
histories throughN7, with36931 actual exchange checks of FD1 enclosure
and the hinge drop>=numeric span. It checks the real dense scan formula,
final hard envelope and every held tail pair. All passed. No registered
FD or old CB verifier was rerun.

## SP9. Exact g-acquisition with a collective intrinsic Gaussian and joint TOTAL kernel

This upgrades the EXISTING exact-runner mechanism LR1--LR6 in
`scratch-route-global-construction-oct19-local-runner-seed.md`.
Exact endpoint acquisition and the collective-runner requirement already
occur there. The new parts here are the all-theta Gaussian intrinsic
stock, the sharper first-tail reference, and a true joint-TOTAL finite
kernel transfer, without a separately added worst pass count.

At any actual ordinary inputx with Gaussian proxysigma², prescribe an
arbitrary gapg. Let x'=F_g(x) be its ACTUAL direct complete g-sort output,
used for analysis. For named keya define D0(a)=p_x(a)-a and
D1(a)=p_x'(a)-a. All convex displacement sums contract under this real
pass, soD1 has the same Gaussian upper asD0. In the original g-runner
ofkeya, letk(a) be its initial runner coordinate andell(a) its intrinsic
rank among that runner's OWN actual key multiset. Sorting places it
at the unique site with coordinateell(a). Therefore the exact intrinsic
signed displacement is

    e(a)=k(a)-ell(a)=[D0(a)-D1(a)]/g.

It is not the original global rank divided byg. Cauchy--Schwarz over
ALLN named keys, followed by the two actual global moment bounds, gives

    (1/N)sum_a exp(theta e(a))
      <=sqrt[(1/N)sum exp(2thetaD0/g)
                 *(1/N)sum exp(-2thetaD1/g)]
      <=exp(2sigma²theta²/g²).                         SP9a

Thus the COLLECTIVE original intrinsic displacement histogram has
Gaussian proxy nu²=4sigma²/g². Individual runners need not each have
this bound relative to their own lengths. No maximum over runner
moments is taken. In particular the exact collective second moment
obeys g² sum e²<=4sum D0², agreeing with the older LR2 bound.

Prescribe

    R=max(1,ceil[nu sqrt(4ln(nu+2))]).

Apply SP1 analytically to each intrinsic runner input, using this ONE
radius for every runner. Their total hinge L=sum_a(|e(a)|-R)_+ is
O(N) by SP9a and the same Gaussian-tail integration asSP5. Each
runner's own projection is hard2R and keeps its intrinsic rank
multiset. Its numeric-label metric is at most twice ITS hinge; the
sum of metrics is therefore<=2L. The uniform aggregate tail is used
only after this exact decomposition.

Choose ANY genuine original ALL-input m-sorter with worst TOTAL
certificateF(m), m>16R. SP7 gives one fixed S-canonical wordU, for
S=DenseTail(4R), whose joint hard-reference density is

    rho_U<=F(m)/(m-16R).

Execute the ACTUAL GLOBAL wordgU, multiplying each request byg and
deleting only globally vacuous gaps. Its complete passes are exactly
the sameU on the original g-runners' actual intrinsic orders. Costs
add over these runners even though their actual key sets and lengths
differ; they partition the original keys. Applying SP2 in each
intrinsic metric to the ENTIRE module, then summing, proves

    TOTAL_(gU)(x)<=N F(m)/(m-16R)+4L
                  <=N F(m)/(m-16R)+C N.               SP9b

All actual comparisons and scans ofgU are included. It contains gapg
and sorts each original g-runner completely, so its ACTUAL ENDPOINT is
EXACTLY F_g(x), at every original lengthN. Every global held order
survives its actual complete passes. If an arbitrary common later
word is attached, its states and fees are identical to the direct
g-sort continuation. No suffix perturbation is charged repeatedly.

Additionally W_(gU)(x)<=W_g(x) pointwise: every successful module
exchange occurs inside one original g-runner, deletes at least one
of its ordinary inversions, and the final state has zero runner
inversions. This move domination does not imply comparison/scan
domination. For TOTAL one can choose beforehand between the direct
CTB upper and SP9b using the actual fixed prefix's proved moment and
finite-kernel certificates; no realized input decides the word.

Pratt as the finite source gives the existing same-order
O(Nlog²(2+sigma/g)) exact acquisition, with a Gaussian window
O((1+sigma/g)sqrt(log(2+sigma/g))) instead of the older exponential
windowdlogd. Using a better TRUE finite joint kernel can improve its
coefficient or inherited rate while preserving the same exact main
checkpoints. This is a real upgrade to LR, but does not assert that a
better finite-kernel family or final prefix rate has been constructed.

Fresh standalone SP verification adds40318 full original-input
exact-runner kernel histories: every permutation throughN7 and every
gapg1..N, with different prescribed intrinsic radii. It explicitly
rank-normalizes each ORIGINAL runner multiset, builds each local
projection, computes intrinsic label metrics, checks the collective
g²sum e²<=4Q, and executes the actual GLOBAL multiplied word. Every
entire finite endpoint agrees with the direct g-sort. Original and
reference module W/C differences, identical scans, and pointwise
move domination all pass. No old LR verifier was imported or rerun.
For every one of these40318 histories the expanded fresh check also
tests both SIGNS of the aggregate Cauchy/Hölder MGF step with exact
rational powers of2, and independently verifies the direct endpoint's
signed exponential contraction. Thus80636 exact collective MGF checks
are included; no separate runner Gaussian bound is assumed by the code.
