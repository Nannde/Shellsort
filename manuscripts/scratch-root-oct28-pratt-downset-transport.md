# Permanent held orders and original-rank transport: divisor-closed Pratt masks cannot improve the log-squared scale

2026-10-28, solo continuation. This extends the axis-strip assessment
to arbitrary deletions, orderings and repetitions, then treats every
divisor-closed Pratt support. The finite original-rank identity is
proved below; no raw-height displacement is substituted for ordinary
rank displacement. The general affine source and complete-sort order
preservation are established project tools. No external novelty or
Lean verification is claimed. The unrestricted optimum remains open.

Positive-candidate follow-up:
`scratch-root-oct28-coarse-grid-exact-ray.md` evaluates a concrete
nonclosed coarse lattice satisfying DT11 at the target scan scale.
It proves an exact full-prefix ray identity and the value of its
individual-pass upper certificate; the candidate's sharper actual
whole-word move upper remains unproved.

## DT1. A finite original has a large, exactly justified ordinary footrule

Letd=2^u withu>=1, p=3^v withv>=1, andN>=4dp. For every integeri put

    j_i=p^(-1)i mod d, 0<=j_i<d,
    c=(p-1)(d-1)/2,
    Y_i=i+c-(p-1)j_i.                         DT1

The centerc is an integer. The mapY is an integer bijection, satisfies
Y_(i+d)=Y_i+d, and|Y_i-i|<=c. IndeedY_i=j_i+c mod d, so its window
residues are a permutation. Its window sum is normalized:

    sum_(r=0)^(d-1)Y_r=d(d-1)/2.

Take ONLY the original finite keysY_0,...,Y_(N-1) and rank them once,
producing the ordinary inputR. For integer thresholdt define

    Q(t)=sum_(r=0)^(d-1) ceil((t-Y_r)/d).

Distinct window residues implyQ(t+1)-Q(t)=1. The normalized window
sum and the same residue multiset implysum_r floor(Y_r/d)=0, so
Q(0)=0 andQ(t)=t for every integert.

If c<=t<=N-c, every omitted positioni<0 hasY_i<t, while every omitted
positioni>=N hasY_i>=t. Thus the above arithmetic counts require no
clipping at either finite boundary, and the number of theN ORIGINAL
keys strictly belowt isQ(t)=t. Consequently

    R_i=Y_i whenever 2c<=i<N-2c.              DT2

This is a finite identity, not an unproved periodic rank approximation.
On each full d-block inside this central interval,

    sum |R_i-i|=(p-1)d^2/4,

becausej_i runs once through0,...,d-1 andd is even. The total length
of full d-blocks contained in that interval is at leastN-4c-2d.
Since4c+2d=2pd-2p+2<2pd andN>=4pd, this length is at leastN/2.
Therefore the ORIGINAL ordinary footrule satisfies

    F(R):=sum_(i=0)^(N-1)|R_i-i|
       >=N(p-1)d/8>=Npd/12.                  DT3

The original is alsod-sorted andp-sorted: at distanced its numerical
key difference isd; at distancep it is either1 or1+(p-1)d. Original
rank compression preserves these strict orders.

## DT2. A rectangle certificate for ANY Pratt cell mask and ANY request order

Letw be any finite word of Pratt gaps2^a3^b<N containing1, with an
arbitrary preselected mask, order and repetitions. Define

    G_w(u,v)=max{2^a3^b requested: a<u and b<v}.

This maximum exists because1 is requested. Every request outside
this exponent rectangle is divisible byd orp. Since the original
holds both orders and EVERY complete gap sort preserves held orders,
all these outside requests are inert FOREVER, even if they occur after
smaller active requests. Their actual comparisons/scans remain paid.

Thus every successful elementary insertion swap has physical length
at mostG=G_w(u,v). Each such swap contributes2g to the total physical
travel of its two keys, and can change the global ordinary footrule
by at most2g. The actual word eventually sorts, because it contains1.
The triangle inequality along this single history gives

    F(R)<=2 sum_(actual moves)g<=2G W_w(R).

Combining with DT3 proves the explicit finite certificate

    W_w(R)>=N 2^u3^v/(24 G_w(u,v)),
       whenever4*2^u3^v<=N.                 DT4

For fixedN,u,v, this is ONE common original for all such masks and
orders. It does not add fees from different originals or assume that a
particular target pass is retained. Complete insertion can equivalently
be expanded into its adjacent runner swaps, one for each successful
shift, so the counted moves are exactly the user's cost model.

## DT3. Arbitrary subsets and reorderings of axis strips retain the move obstruction

FixA,B>=0, delta=2^A3^B, N>=256delta. Use the parameters from AS3 in
`scratch-root-oct28-pratt-axis-strip-tradeoff.md`: d is the largest
power of two with16d^2 3^B<=N2^A; P is the smallest power of three
above d/2^(A+1); p=3^B P andg=(d/2)3^B. In particularpd<3N/32,
so DT1's finite premiseN>=4pd holds.

Every gap in the union of stripsa<=A OR b<=B which exceedsg is a
multiple ofd orp, by AS3's exact arithmetic. This statement concerns
the alphabet, independently of request order. For ANY subset of that
alphabet containing1, with ANY ordering and repetitions, DT2 therefore
hasG<=g and gives

    W_w(R)>=Npd/(24g)=NP/12
       >N^(3/2)/(192 sqrt(delta)).           DT5

The source is the same original for all these subwords at the stated
N,A,B. In the earlier AS proof the prefix was inert before a specified
boundaryg. Here every large allowed gap is inert throughout the
entire history, so deletingg or moving it elsewhere cannot evade the
total travel requirement.

If all members of the strips are required, their scan lower from AS2
is also unchanged by ordering, and repetitions only add scans. Hence
the best worst comparisons/TOTAL over ALL full axis-strip widths,
orderings and repetitions are stillTheta(Nlog^2N). The matching upper
uses the descending full Pratt choice. No upper for an arbitrary
reordering is asserted.

## DT4. Every divisor-closed Pratt support has worst comparisons/TOTAL Omega(Nlog-squared N)

Call a Pratt supportS divisor-closed when

    2^a3^b in S =>2^i3^j in S
      for all0<=i<=a and0<=j<=b.              DT6

Consider ANY word whose distinct requested gaps form such a support,
contains1, and whose order/repetitions are arbitrary. Suppose a mixed
cellq=2^a3^b witha,b>=1 is missing. No retained cell can have BOTH
exponents at leasta,b, since its divisorq would have to be retained.
Consequently the ENTIRE word is a subset of the strips

    a'<=a-1 OR b'<=b-1.

DT5 applies withdelta=q/6. If there is ANY missing mixed cellq<=sqrtN,
then for all sufficiently largeN the size premiseN>=256q/6 holds,
and this one original gives

    W>=sqrt(6)/192 *N^(5/4).                  DT7

Otherwise every mixed Pratt gap<=sqrtN is present. There are
Omega((logN)^2) such distinct gaps, each costing at leastN/2 scans.
In either case actual comparisons and TOTAL areOmega(Nlog^2N), with
constants and an eventual threshold uniform over supports and orders.

The descending full Pratt support is divisor-closed and has genuine
2g/3g parents at every pass, givingO(Nlog^2N) actual comparisons/TOTAL.
Therefore

    inf_(divisor-closed supports, orders, repetitions)
         max_original C,
    inf_(same class) max_original TOTAL
       =Theta(Nlog^2N).                       DT8

This includes arbitrary staircase-shaped downward-closed masks, not
only rectangular cuts or complete rows/columns. It does NOT include
all arbitrary Pratt subsets: a non-downward-closed support can retain
a mixed gap while omitting one of its divisors. Such masks, and gaps
outside the Pratt alphabet, are not ruled out by DT8.

## DT5. A polylogarithmic move budget forces almost all small cells in a downset

Suppose the worst moves of a divisor-closed word are at mostNf, f>=1.
DT5 withdelta=q/6 implies that any missing mixed cell within its size
premise must satisfy

    q>=N/(6144 f^2).

SinceN/(6144f^2)<3N/128, the size premise is automatic for anyq below
this threshold. Hence EVERY mixed Pratt cell

    q<N/(6144 f^2)                            DT9

must be retained. This is a necessary support statement under a
UNIFORM worst-input move bound, not the addition of different-source
lower fees.

In particular, if f<=C(logN)^k for fixedC>0,k>=0, the retained support
contains all mixed cells up toN divided by a fixed power oflogN.
The elementary lattice count

    #{2^a3^b<=X}=(lnX)^2/(2ln2 ln3)+O(lnX)

and removal of onlyO(logX) axis points imply

    scans >=N (lnN)^2/(2ln2 ln3)
             -O_(C,k)(N lnN lnlnN).          DT10

For this estimate subtract the sum of the retained small gap sizes,
which isO(X lnX), by summing geometric dyadic towers. Thus no claim
that every small gap has exactlyN scans is made. This gives the full
Pratt leading SCAN constant under any fixed-polylogarithmic move
budget. It does not give a matching leading constant for worst moves
or comparisons.

## DT6. What survives for arbitrary nonclosed cell masks: an explicit covering requirement

Equation DT4, the general rectangle certificate, does not require divisor
closure. Suppose ANY Pratt word has worstW<=Nf. Every integer corner
(u,v) withu,v>=1 and4*2^u3^v<=N must then have a retained cell
(a,b) strictly below it in both coordinates and satisfying

    2^(u-a)3^(v-b)<=24f.                      DT11

Choose for example the cell attainingG_w(u,v). It is at mostN/24,
since its exponents are each at least one below the corner. A single
retained cell can serve at most

    K(f)=#{(alpha,beta)>=1:2^alpha3^beta<=24f}

corners. IfT(N) counts the corners4*2^u3^v<=N, andQ is the number
of distinct retained gaps<=N/24, counting assignments gives

    T(N)<=Q K(f),
    scans >=(23N/24)Q.                        DT12

Equivalently, ifM(X)=#{2^a3^b<=X:a,b>=0}, thenT(N)=M(N/24)
andK(f)=M(4f), including exact threshold endpoints. This makes the
finite covering obstruction directly computable with integer products.

ForN withT(N)>0, K(f)=0 means the assumed move budget is impossible.
OtherwiseT(N)=Theta((logN)^2) andK(f)=O((1+log(f+1))^2), yielding

    scans=Omega(N(logN)^2/(1+log(f+1))^2).     DT13

This is a concrete support test for arbitrary individual-cell masks.
At polylogarithmicf it has the familiar loglog-squared denominator;
it is NOT a new unrestricted lower beyond the already established
Poonen baseline. It clarifies what DT8 loses without divisor closure:
isolated retained interior cells can cover corners while omitting
their lower divisors. The covering condition is necessary, not an
upper-bound construction or a proof that such masks are sufficient.

## DT7. Audit and remaining scope

`verify_root_oct28_pratt_downset_transport.py/.json` independently
constructs the finite original ranks and runs literal complete
insertion histories. The final audit passes:

* 100 complete arbitrary strip-subset histories, including58 actual
 divisor-closed supports,2073 passes,1567 permanently inert large
 requests,169632 exact central original-rank checks. The words include
 increasing order with1 first, random orders, missing boundary passes
 and repetitions; all finish sorted.
* 96 additional general rectangle histories,1395 actual passes, with
 finite ordinary footrule and DT4 checked for arbitrary cell masks.
* 32 exact rational covering audits checking every corner assignment,
 per-cell capacity and DT12, without asserting any empirical maximum
 is a universal worst-input upper.

The analytic proofs establish the all-N eventual bounds and uniform
quantifiers. These audits check the constructions and counting; they
are not asymptotic extrapolation. Existing frozen registrations and
the unrestricted all-schedule main objective remain unchanged.
