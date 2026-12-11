# Exponent-column thinning: saved scans are traded for actual same-input merging work

2026-10-28, solo continuation. This tests a concrete FIXED deletion mask,
rather than leaving the signed batch-injection budget unspecified. It
reuses the proved exact two-sorted fold/action formula in
`scratch-root-two-sorted-fold-action.md`; no new claim about the general
integer-fold optimization is made. The conclusion applies to this
particular thinning family, not all Shellsort schedules.

Credit/scope clarification: the older project note
`scratch-root-growing-radix-pratt-barrier.md` already proves the uniform
regular-full-grid comparison obstruction, with a sharper leading
constant for its scan-plus-inert-source certificate. RT1--4 are a
different explicit actual-action calculation, NOT a new general
regular-grid lower. The extension here is the arbitrary column-mask
common source in RT5, its consequences, and the dual arbitrary-row
argument in RT8--9. The affine source used there specializes the
existing periodic-window interface; it is not a new general affine
pass formula.

RT5 below strengthens the initial regular-stride calculation to arbitrary
complete-column masks, arbitrary request ordering and repetitions, on
ONE original input perN independent of the mask. RT6 prices the signed
batch-deletion account when such a mask is obtained by deleting from
the ordinary descending Pratt word.

## RT1. One original-N word, including all its even requests

For an odd integer B>=3 define the complete descending word

    H_(N,B)={2^a B^b<N:a,b>=0},                 RT1

each distinct gap once. Gap1 is present for N>=2; N1 needs no request.
When B=3^s, s>=1, this is exactly the fixed mask of the ordinary Pratt
word retaining the gaps whose exponent of3 is divisible bys. The stride
s may depend arbitrarily on ORIGINAL N. More generally the argument
below applies to every odd B, without needing it to be a power of3.

Fix m=floor(N/2). Choose an ORIGINAL 2-sorted permutation using its
rank-color word

    O^j (EO)^(m-j) E^j,

where E/O specifies even/odd physical position, ranks are assigned in
increasing order to the specified parity, and an extra E is appended
when N is odd. This defines one ordinary input before any request.
Every actual even gap is inert throughout, because2-order is preserved
by complete sorting. Its comparisons/scans are still paid. The only
active odd requests are the descending powers ofB, followed by1.

Let A_B(e) be the exact accumulated centered integer-fold edge fee for
those odd requests. The established rank-path action formula gives on
THIS one input

    W=sum_(e=1)^j A_B(e)+(m-j)A_B(j).           RT2

It counts actual successful insertion shifts and follows the same rank
edges through all passes. No separately maximizing row inputs are added.
All parameters, includingB, remain those of the original lengthN word.

## RT2. A geometric odd-word move lower with an explicit common attainer

Suppose B<=m and let k=floor(log_B m)>=1, computed as the largest
integer satisfyingB^k<=m. Choose

    j=(B^k-1)/2 <=m/2.

The centered B-adic digits ofj are all (B-1)/2 in positions0,...,k-1.
At the largest active odd scaleB^(k-1), centered division removes
exactly (B-1)/2 and leaves, up to the fold sign, (B^(k-1)-1)/2.
All larger odd requests are inert on this edge. Induction and the
evenness of the remaining action therefore give the exact identity

    A_B(j)=k(B-1)/2.

Keep the nonnegative prefix-area term in RT2, obtaining

    W >=(m-j)k(B-1)/2 >=mk(B-1)/4.             RT3

In particular, for3<=B<=sqrt(m), k>=log_B(m)/2 and

    W >= m ln(m)(B-1)/(8 lnB).                RT4

For B>sqrt(m), use instead

    j=min(floor(m/2),(B-1)/2).

The entire original rank path lies in[-j,0], inside the fixed band of
EVERY odd request>=B. Those requests, as well as all even requests,
are inert on this SAME source. Thus only final1 moves, and RT2 becomes

    W=j(j+1)/2+(m-j)j >=(m-j)j
      >=m^(3/2)/8                            RT5

for sufficiently large m (uniformly inB). This includesB>=N, when
there is no nontrivial odd request in the actual word. RT3--5 retain
all prefix costs and do not assume a new source at the final pass.

## RT3. Uniform tradeoff for EVERY preselected stride

Put h=lnN and assumeN sufficiently large. If B<=h, the original word
contains every gap with

    0<=a<=floor(h/(4ln2)),
    0<=b<=floor(h/(4lnB)).

All these gaps are at mostsqrt(N), are distinct, and each actual pass
has at leastN/2 scans. Hence, independently of the input,

    scans >= N h^2/(32 ln2 lnB)
           >= N h^2/(32 ln2 lnh).             RT6

If h<B<=sqrt(m), RT4 and m>=N/3, ln(m)>=h/2 give

    worst W >= N h B/(72 lnB)
             >= N h^2/(72 lnh).              RT7

The final inequality uses that z/lnz is increasing forz>e. If
B>sqrt(m), RT5 is stronger than the same target for all sufficiently
largeN. The constants and size threshold may be chosen independently
ofB. Combining the cases proves

    worst actual comparisons, worst TOTAL
      =Omega(N (logN)^2/loglogN)              RT8

UNIFORMLY over every preselected odd B=B(N)>=3, in particular every
Pratt exponent-stride s=s(N). Comparisons are at least scans and at
least successful moves. The scan branch is input-independent, while
the move branches use the explicitly constructed single original
rank-path input. No incompatible maxima are added.

Consequently regular deletion of entire exponent layers cannot reach
the joint budgetN(logN)^2/(loglogN)^2. This is a family-specific lower,
not a matching upper for that family and not an unrestricted lower.
It does NOT rule out an improvement overNlog^2N somewhere in the
remaining window, nor an irregular deletion pattern or another gap
architecture. The main all-schedules optimality objective remains open.

## RT4. Paid upper baseline and verification scope

The word is a genuine complete sorter on all ordinary inputs, not only
the hard2-sorted subclass: gap1 executes. Its usual local certificate
also remains explicit. Beforeg, parents2g andBg have already executed
or are vacuous. Their normalized semigroup has only the odd holes
1,3,...,B-2. An inverted partner can only be at one of these distances.
A key cannot have an inverted partner on EACH side: the two outer
keys would form an inversion at an even multiple ofg, contradicting
2g-order. Thus the entry inversion degree is at most(B-1)/2 and
W_g<=N(B-1)/4. This is only a valid upper baseline; multiplying it
by the number of passes is not a sharp global cost theorem.

The exact scan count for all finiteN is computed using

    c_b=bitlength(floor((N-1)/B^b)), B^b<N,
    P=sum_b c_b,
    scans=NP-sum_b B^b(2^c_b-1).               RT9

Fresh `verify_root_oct28_regular_pratt_thinning.py/.json` constructs
42 explicit original inputs, executes all597 physical requests, and
checks the exact integer-fold action against literal insertion moves,
continued2-order, exact RT9 scans, actual comparisons and final sorting.
All checks exit0. OddN andB>=N are included. No giant arrays are
claimed executed and no asymptotic bound is inferred by curve fitting.

ForN2049, strides1,2,3 (B3,9,27) give respectively48,27,21 passes;
the exhibited original inputs pay5,418,10,350,22,074 moves while the
scan bills fall from77,121 to44,235 to33,318. AtB2187 the only active
odd request is final1: the same-input construction pays393,472 moves
despite only20,493 scans. These are exact finite examples of the
proved tradeoff, not evidence of a globally optimal stride.

## RT5. Arbitrary complete-column masks have the same obstruction on ONE common original

The exponent spacing need not be regular. Let T_N be ANY preselected
subset of nonnegative integers containing0, and execute the full set

    {2^a3^b<N:a>=0,b in T_N}.                  RT10

The requests may appear in ANY predetermined order, with arbitrary
repetitions, provided every member of each retained column is actually
executed. No additional gaps outside the chosen columns are assumed.
This includes the descending word as a special case. Columns beyond
the finite boundary can be discarded. Since0 is retained, gap1 occurs
and every original is ultimately sorted, even if further requests follow1.

For this larger family a SINGLE original x_N, independent ofT_N and
of the request order, suffices for the joint lower. Set

    m=floor(N/2), b_*=floor(log_3(sqrt(m))),
    q_*=3^b_*, j=(q_*-1)/2.

Use RT1's original rank-color word with this j. All even requests are
inert forever. Every odd request greater thanq_* is initially inert,
since the path lies in[-j,0]. For a2-sorted state, once an odd gap p
has sorted, every later odd q>=p is held: q=p+2k. Thus the only possibly
active odd requests are strict decreasing record minima. This follows
from actual order preservation; it does not reorder the word.

List the effective odd record exponents at mostb_* as

    b_1>b_2>...>b_p=0,

with p>=1. Put b_0=b_* (allowing b_0=b_1), and
R_i=3^(b_(i-1)-b_i). The product isq_*. Exactly as in RT2, centered
division of the current edge radius at each record removes
(R_i-1)/2 and leaves, up to sign, the next edge radius. Therefore

    A_w(j)=(1/2)sum_(i=1)^p(R_i-1),
    W_w(x_N)>=(m-j)A_w(j)
       >=(m/4)[sum_i R_i-p].                  RT11

This follows one original edge through the actual effective record
history. It neither sums row maxima nor changes the original input
for a different mask. Even and inert odd requests remain in the
actual comparison/scan bill.

Let P count ALL retained columns with b<=b_*, including ones whose odd
request is later made inert by request order. Then1<=p<=P. Each such
column contains at least h/(3ln2) distinct requests of size<=N/2 for
all sufficiently largeN, whereh=lnN: indeed3^b<=sqrt(m) and the full
column contains all dyadic multiples up toN/2. Unique factorization
prevents overlap across columns. Consequently

    scans >=N h P/(6ln2).                     RT12

If P>=h/(8lnh), RT12 already givesOmega(Nh^2/lnh). Otherwise put
a=b_*ln3, which is at leasth/3 for sufficiently largeN. The arithmetic-
geometric mean inequality and RT11 give

    W_w(x_N)>=(m/4)p[exp(a/p)-1].              RT13

For fixed positivea, the function z[exp(a/z)-1] decreases onz>0:
its derivative is exp(a/z)(1-a/z)-1<0. Since p<=P<h/(8lnh),

    p[exp(a/p)-1]
       >= [h/(8lnh)] [h^(8/3)-1].

Together withm>=N/3 this is stronger than cNh^2/lnh for one absolute
c>0 and all sufficiently largeN. Combining the dense-column scan
case and sparse-column actual-move case proves, on this SAME x_N,

    C_w(x_N), TOTAL_w(x_N)
      >=c N(logN)^2/loglogN                    RT14

for EVERY complete-column mask RT10 and EVERY permitted request
ordering/repetition. The threshold and constant are uniform over the
mask. This strengthens RT8's regular-stride conclusion substantially.

The complete-column condition is essential to RT12. RT14 does not
cover arbitrary deletions of individual2-exponents inside each column,
extra helper gaps, or all Shellsort schedules. Nor does it claim a
matching upper for RT10. For example, merely taking the odd record
requests without their entire dyadic columns removes the scan argument
and belongs to a different family; the existing2-sorted merger theory
does not by itself price such a word on arbitrary originals.

The same checker additionally executes88 complete-column histories on
four sizes, including arbitrary irregular masks, randomly permuted
request order, repeated requests and gap1 appearing before the end.
Every mask at a given size uses the SAME original rank path. It checks
the exact effective-record factorization in RT11 against literal moves,
all even-pass inertness, actual comparisons/scans and final sorting.
All checks exit0. RT12--14 are analytic uniform bounds, not conclusions
drawn from those finitely many masks.

## RT6. At the proposed scan scale, the same-input move cost is superpolynomial in logN

Keep the complete-column scope of RT5. Suppose for some fixed C>0 the
actual scan count is at most

    C N h^2/(lnh)^2,      h=lnN.

RT12 forces P<=alpha h/(lnh)^2, where alpha=6C ln2. Substitute this
upper bound, p<=P and a>=h/3 into the decreasing function in RT13:

    W_w(x_N)
      >= [N alpha h/(12(lnh)^2)]
            [exp((lnh)^2/(3alpha))-1].          RT15

For every fixed powerk this exceeds N h^k for sufficiently largeN;
the size threshold may depend on C andk. This is a conditional actual
move lower on the SAME original, not just a failure of a local upper
certificate. It is compatible with the general quadratic move bound,
since exp(O((lnlnN)^2)) is still subpolynomial inN.

For descending column masks obtained by actual deletion from the full
Pratt word, connect RT15 to CD5's ONE signed distance-injection budgetJ.
The baseline has W_base=O(Nh^2). CD5c implies

    J>=W_target-W_base+W_del>=W_target-O(Nh^2),

because both words retain final1 and W_del>=0. Therefore J itself
cannot fit any N times fixed-polylogarithmic budget at the stated scan
scale. The baseline's correctly acquired parent orders do not prevent
this discrepancy; the target's actual sparse odd merging creates it.

The signed-injection conclusion in this paragraph assumes a deletion
mask of the SAME baseline ordering. RT14--15 themselves allow other
request orders, but a reordered word is not silently treated as a pure
deletion in CD5. None of these results covers arbitrary individual-cell
masks or helper architectures outside RT10. The main unrestricted
matching objective remains open.

## RT7. Necessary shape of an arbitrary individual-cell mask at the target budget

The exact common-input action in RT11 does NOT need complete columns.
Only its scan lower RT12 needs that condition. This distinction gives a
necessary constraint on a genuinely arbitrary preselected subset of
Pratt cells2^a3^b<N, including1, in any request order with repetitions.
There are no extra gaps outside this set. Keep the SAME x_N,j,b_* of
RT5, independent of the cell mask. Even requests remain inert; odd
record minima at mostq_* are the only effective actions. If their
number is p, the exact ratio product and RT11--13 still give

    W_w(x_N)>=(m/4)p[exp(a/p)-1],
    a=b_*ln3>=h/3, h=lnN.                     RT16

Suppose the word has worst actual TOTAL at most C N h^2/(lnh)^2
for a fixed C>0. Then its cost on x_N is at most that amount, and so
is its input-independent scan bill. For sufficiently largeN, RT16
forces

    p>=h/(8lnh).                              RT17

Indeed smaller p gives the stronger power-growth contradiction already
used in RT5. There are at most b_*+1 distinct effective odd requests.
More locally, for every consecutive effective exponent difference
Delta b_i (including the virtual starting exponentb_*), RT11 implies

    3^Delta b_i <=p+12C h^2/(lnh)^2,
    Delta b_i <=2log_3 h+O_C(1).              RT18

Thus deleting cells does not permit a long unbridged gap in the
effective small odd scale sequence at this budget.

Each of these p effective odd records belongs to its own exponent
column. A complete version of that column has at least h/(3ln2)
distinct dyadic multiples<=N/2 for all sufficiently largeN. But the
ENTIRE actual word can contain at most

    Q<=2C h^2/(lnh)^2

distinct requests<=N/2, since each such request costs at leastN/2
scans; repetitions only increase cost. Combining with RT17 shows that
the average number of retained small dyadic multiples in these p
effective columns is at most16C h/lnh. More invariantly, the retained
fraction among ALL available dyadic cells<=N/2 in these columns is
at most

    48C ln2/lnh.                              RT19

This is an aggregate density restriction on the effective columns,
not a separate upper bound for each column. It says that any putative
target-budget Pratt cell mask must simultaneously keep sufficiently
many odd records and delete a fraction1-O_C(1/loglogN) of their
available small even/dyadic requests. Full columns, or columns retaining
a fixed positive fraction of those requests, are incompatible with
that budget.

RT17--19 do NOT prove that such a thin cell mask works, or that no
such mask can work. They give necessary actual-history constraints
for testing the remaining deletion problem. An odd helper not equal
to a power of3 would change the fold-ratio argument and is outside
this theorem. The unrestricted objective remains open.

## RT8. Dual obstruction for arbitrary complete ternary rows

There is also an obstruction to retaining entire rows while deleting
arbitrary powers-of-two exponents. Precisely, let A_N be any preselected
set of nonnegative integers containing0, and let the word contain EVERY
gap

    {2^a 3^b<N:a in A_N,b>=0}.                 RT20

Every request belongs to this set; order and repetitions are arbitrary.
The conclusion is again worst actual comparisons/TOTAL
Omega(N(logN)^2/loglogN), uniformly over the set and ordering. Unlike
RT5, the hard original constructed below can depend on the word. We
do NOT claim one universal original for all RT20 words.

Here is a finite, directly counted source which avoids needing a new
three-color fold theorem. For powers of two1<=q<=Q<=N/2, put

    D=3 floor(Q/6),
    X_i=i+v_(i mod3),       v=(D,0,-D), 0<=i<N. RT21

These numerical keys are distinct: within each residue they increase,
and modulo3 their residues are their physical residues. Rank them ONCE
to obtain an ordinary input. It is3-sorted. Moreover2D<Q (since a power
of two is not divisible by6), so EVERY gap at leastQ is strictly held.
Every multiple of3 is held as well. These facts hold at the finite
endpoints without a periodic-to-finite approximation.

For a starti congruent0 mod3 with0<=i<N-Q, choose positivek satisfying

    kq=2 mod3,        kq<2D.

The endpoint is in residue2 and is inside the original finite array.
The original pair is strictly inverted, since its numerical difference
is2D-kq>0. These pairs are DISTINCT real inversions in theq-runners.
There are at least(N-Q)/3>=N/6 allowed starts. The number of allowedk
is at least2D/(3q)-1, hence at leastQ/(3q)-3 because2D>=Q-6. If this
last expression is negative, use the trivial zero count. In particular
the safe bound

    W_q(X)>=N/36 * (Q/q-9)_+                 RT22

holds for all the stated integer parameters. In fact the count above
permits36 to be replaced by18; the weaker constant is kept throughout.
This is an actual insertion fee, not an endpoint displacement bound.

Set Q_*=2^floor(log_2 sqrtN), and consider the actual strict decreasing
records among the powers-of-two requests at mostQ_*. Include a first
request equal toQ_* if it occurs; larger requests are ignored. Write

    Q_0=Q_*, Q_1,...,Q_p=1,
    R_i=Q_(i-1)/Q_i,       product_i R_i=Q_*.

For the largest ratioR_i, choose RT21 withQ=Q_(i-1),q=Q_i. BEFORE
that actual request every nonmultiple-of-three request is a power of
two at leastQ, by the definition of consecutive records. Every other
request is a multiple of3. Thus the ENTIRE actual prefix on this ONE
chosen original is inert, including repeats, nonmonotone requests and
the recordQ itself when present. The actualq fee is at least RT22.
The original is then continued through the entire remaining word,
including its genuine gap1; all subsequent costs are nonnegative.
We never install RT21 at a later checkpoint.

Let P count all retained exponentsa with2^a<=Q_*. Thenp<=P, and
lnQ_*>=h/3 for all sufficiently largeN, whereh=lnN. The maximum ratio
is at leastexp(lnQ_*/p). Consequently

    worst W >=N/36 [exp(h/(3P))-9]_+.         RT23

Each of those P COMPLETE rows contains at leasth/(3ln3) distinct
requests at mostN/2, for all sufficiently largeN. Indeed its initial
power of two is at mostsqrtN and all its ternary multiples are present.
Unique factorization makes the rows disjoint, so

    scans >=N h P/(6ln3).                    RT24

IfP>=h/(8lnh), RT24 givesOmega(Nh^2/lnh). IfP<h/(8lnh), RT23 gives
at leastN/36[h^(8/3)-9], which is larger than that scale for largeN.
Comparisons are at least scans and at least moves. Therefore

    worst C, worst TOTAL=Omega(Nh^2/lnh)      RT25

uniformly over ALL words RT20. A source only needs to be selected in
the move branch; scans are input-independent. No addition of maxima
or independent stage sources is used.

At the proposed scan scale scans<=C N h^2/(lnh)^2, RT24 instead gives
P<=alpha h/(lnh)^2, alpha=6C ln3. Thus

    worst W >=N/36
      [exp((lnh)^2/(3alpha))-9]_+.           RT26

As in RT15 this exceedsN times every fixed power ofh eventually.
For descending deletion masks of the full Pratt word, CD5 implies
the corresponding signed injection budgetJ is at least this move
lower minusO(Nh^2), on the selected original. This conclusion aboutJ
does not silently treat a reordered word as a pure deletion.

The proof permits additional requests divisible by3 (they are inert
on the chosen source), but no other extra nonmultiples of3 besides
the specified powers of two. RT20 alone is the theorem's main scope.
It does not prove an unrestricted lower or a sharp family upper.

## RT9. Both axes of an arbitrary cell mask must be dense in record scale

RT21--23's ACTUAL PREFIX argument does not require complete rows.
For an arbitrary individual-cell mask of Pratt gaps2^a3^b, containing1,
every nonmultiple of3 is still a power of two. Use the actual effective
small power-of-two record countp_A, instead of the larger retained-row
countP. If the word's worst TOTAL is at mostC N h^2/(lnh)^2, RT22 and
the ratio product imply, for all sufficiently largeN,

    p_A>=h/(8lnh),
    R_i<=9+36C h^2/(lnh)^2 for EVERY record gap. RT27

For the second assertion apply the valid original RT21 separately to
each record interval; the uniform worst-input upper must hold on each
such original. We do NOT add their fees. Thus every corresponding
dyadic exponent difference is at most2log_2h+O_C(1).

RT7 already gives the analogous lower forp_B, the small odd ternary
records, with maximum exponent difference2log_3h+O_C(1). Hence BOTH
coordinate axes, and their actual request order, are constrained.
Deleting a long unbridged interval on either axis cannot be repaired
by adding interior Pratt cells: all those cells are multiples of the
respective source's permanently held modulus.

Let Q_small be the total number of distinct retained gaps<=N/2. The
scan bound givesQ_small<=2C h^2/(lnh)^2. Among thep_A effective rows,
the full available ternary cells<=N/2 number at leastp_A h/(3ln3).
Therefore the fraction actually retained across these rows is at most

    48C ln3/lnh.                             RT28

RT19 supplies the corresponding48C ln2/lnh bound across effective
columns. These are aggregate density restrictions, not a bound on
each row or column. They do NOT force the Cartesian products of all
retained axis points to be retained. In particular we have NOT proved
a larger scan lower for arbitrary cell masks, and have NOT ruled out
a sparse interior capable of paying its actual moves by another
mechanism. Two separate test originals do not automatically give one
source adding both lower banks.

Fresh independent verifier
`verify_root_oct28_dual_pratt_thinning.py/.json` executes210 complete
ordinary histories,3918 actual passes,1746 inert-prefix checkpoints,
and454875 explicitly counted protected inversion pairs. It includes
complete rows, arbitrary order and repeats, and genuinely incomplete
rows with individual cells deleted. Each history uses ONE finite
original ranked once; the actual suffix continues to full sorting.
Another198 isolated finite source/pass cases check RT22 and original
Q-order, including small and zero-height cases. All checks exit0.
The asymptotic claims follow the analytic arguments above, not these
finite counts. The main unrestricted matching objective stays open.

## RT10. Keeping both full axes but no interior cells has sharp N^(3/2) cost

RT27 alone is insufficient: a natural extreme sparse mask keeps EVERY
axis request, but no mixed cells. Consider the specific all-N word

    U_N=decreasing distinct union
      {2^a<N:a>=0} union {3^b<N:b>=0}.        RT29

ForN1 take the empty word. This has onlyTheta(logN) requests and
Theta(NlogN) scans. Nevertheless its worst actual moves, comparisons
and TOTAL are allTheta(N^(3/2)). The statement here is for THIS
descending word, not for every ordering of the same alphabet. The
proof reuses ordinary retained-semigroup counting and affine sorted
sources, without any external novelty claim.

For the lower letN>=256, letg be the largest power of two at most
sqrtN/4, and letp be the smallest power of three strictly greater than
g. Then

    sqrtN/8<g<=sqrtN/4,        g<p<3g.

Putd=2g, letj_i=p^(-1)i mod d in{0,...,d-1}, and define ONE original
finite numerical array

    X_i=i-(p-1)j_i,       0<=i<N.            RT30

This is the familiar affine two-parent source, now used at an actual
checkpoint of the unchanged global word. It has distinct keys since
X_i=j_i mod d. At distance d its key difference isd. At distancep,
j increases by1 modulo d, so the key difference is either1 or
1+(p-1)d. Thus it is genuinelyd-sorted andp-sorted. Rank the ORIGINAL
array once; all comparisons and held orders are preserved.

Every request ofU_N precedingg is either a power of two at least2g,
hence a multiple ofd, or a power of three at leastp, hence a multiple
ofp. Consequently this entire paid prefix is INERT on RT30.

At the realg-pass, take any starti whosej_i<g and any odd
k in{1,3,...,p-2}. Sincep is odd, p^(-1)g=g mod2g, so the endpoint
i+kg hasj-coordinatej_i+g. Whenever the pair is in range its key
inversion span is

    X_i-X_(i+kg)=(p-1-k)g>0.

Restrict starts to complete d-blocks wholly inside[0,N-pg). Every
such block containsg permitted starts, yielding at least

    floor((N-pg)/(2g))*g >=(N-pg-2g)/2 >=N/4

starts. The last bound usespg<3N/16 and2g<=N/32 forN>=256. Each
start has(p-1)/2 distinct protected inversions. Therefore the actual
target fee, and hence the same original's whole-word fee, satisfies

    W_(U_N)(X)>=W_g(X)>=N(p-1)/8
       >=Ng/8>N^(3/2)/64.                    RT31

All finite endpoints are included in this direct count. The source
was not introduced atg, and its final actual suffix still executes.

For the matching upper take ANY original. At a dyadic requestg,
parents2g and the smallest ternary powerp>g have already executed,
or are vacuous. Hence the actualg-runner is2-sorted andp-sorted:
physicalpg-order follows from the held physicalp-order. Sincep is
odd, the numerical semigroup<2,p> has(p-1)/2 positive holes. Every
g-runner inversion has one of those offsets, so

    W_g<=N(p-1)/2<(3/2)Ng.

At a ternary requestg>1 use held parents3g and the smallest dyadic
powerp>g. Nowg-runners hold3 andp; p is coprime to3, and<3,p> has
p-1 holes. ThusW_g<=N(p-1)<2Ng. The shared request1 is counted once,
using the dyadic case. These are standard two-generator hole counts;
no output is assumed to have an unacquired parent order.

Independently everyg-pass has at mostN^2/(2g) inversions, by summing
the maximum inversion counts of its finite runners. Consequently

    W_g<=min(2Ng,N^2/(2g)).                   RT32

Summing2Ng over both geometric axes withg<=sqrtN givesO(N^(3/2));
summingN^2/(2g) over their larger requests gives the same order.
All scans areO(NlogN), and actual comparisons satisfyC<=W+scans.
Together with RT31 this proves the claimed matchingTheta(N^(3/2))
for worst W,C,TOTAL, andTheta(NlogN) for scans.

This is a fully paid assessment of one candidate: both axes are as
dense as possible and scans are small, yet deleting ALL mixed cells
loses the desired complexity. It does not show that every sparse
interior fails. The missing step for the unrestricted deletion route
is a controlled choice of interior cells or another architecture.

The same fresh verifier adds19 complete U_N histories,299 actual
passes: seven explicit RT30 originals of lengths256 through32769
(including nonpowers) and12 random originals for the upper-bound
checks. It verifies BOTH actual parent orders at EVERY pass, RT32's
finite inversion bound, the inert original prefix and protected target
bank where applicable, exact W/C/scans, and the fully sorted endpoint.
All checks exit0. These finite audits verify the construction; the
matching asymptotic statement is proved above.
