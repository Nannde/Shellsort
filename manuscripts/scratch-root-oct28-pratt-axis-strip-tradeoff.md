# Arbitrary-width axis strips: an exact comparison/scan tradeoff, with no asymptotic gain over Pratt

2026-10-28, solo continuation. This is a completed assessment of a
specific family of individual-cell deletion masks, not a resolution of
unrestricted optimal Shellsort. It extends RT10 in
`scratch-root-oct28-regular-pratt-thinning.md`. The proof uses the
project's established affine two-parent sources and retained numerical
semigroup mechanism. No external novelty or Lean verification is claimed.

Subsequent strengthening: DT1--5 in
`scratch-root-oct28-pratt-downset-transport.md` replace the specified
target-pass lower by a finite original-rank transport lower. That
lower survives ANY submask, request order and repetitions of the strip
alphabet. The optimized full-strip comparison/TOTAL obstruction thus
also survives arbitrary orders, and every divisor-closed Pratt mask
has the same log-squared obstruction. The matching upper in this note
still uses the specified descending order.

## AS1. Family and precise uniform statement

For ORIGINAL lengthN and arbitrary nonnegative integersA,B, execute the
distinct gaps in decreasing order from

    V_(N,A,B)={2^a3^b<N: a<=A OR b<=B}.          AS1

Gap1 is present forN>=2; use the empty word forN1. The widths may depend
arbitrarily onN. There are no other requests, repetitions or reorderings
in this theorem. Put

    h=lnN, delta=2^A3^B,
    L=min(A+B+1,h),
    F=N h L + N^(3/2)/sqrt(delta).

Uniformly inA,B for sufficiently largeN, with absolute constants,

    scans = Theta(N h L),
    max_original C = Theta(F),
    max_original TOTAL = Theta(F).             AS2

Here TOTAL is the sum of successful moves, actual key comparisons and
scans under the established accounting. We also prove

    max_original W=O(F),
    max_original W>=N^(3/2)/(192 sqrt(delta))
      whenever N>=256 delta.                   AS3

We do NOT assert that the scan term is a moves lower. In particular
AS2 does not settle the worst-moves order of the full Pratt word.
ForA=B=0, the second term dominates and recovers RT10's sharp
Theta(N^(3/2)) worst moves as well.

Optimizing over every possible pair of widths gives

    inf_(A,B) max_original C,
    inf_(A,B) max_original TOTAL
        =Theta(N(logN)^2).                     AS4

Thus even growing or asymmetric full axis strips cannot give a
little-o improvement over the Pratt comparison/TOTAL scale. This
excludes this family only; arbitrary interior cell masks remain open.

## AS2. All scans remain in the actual word

The number of gaps is at most a constant times each of
(A+B+2)h andh^2: count theA+1 possible dyadic exponents in the first
strip and theB+1 ternary exponents in the second, or use the entire
Pratt triangle. Hence scans<=O(N h L).

For the lower, the first strip includes the rectangle

    0<=a<=min(A,floor(h/(4ln2))),
    0<=b<=floor(h/(4ln3)).

Every gap is at mostsqrtN and costs at leastN/2 scans. Unique
factorization makes the gaps distinct. This gives a constant times
N h min(A+1,h). Interchanging the roles givesN h min(B+1,h).
The larger lower bound is at least a constant timesN h L. We do not
add overlapping rectangles. This proves the scan statement in AS2.

## AS3. A single original with an inert full prefix and a costly boundary pass

AssumeN>=256 delta. Letd be the largest power of two such that

    16 d^2 3^B <= N 2^A.

Then

    (1/8)sqrt(N2^A/3^B)<d<=(1/4)sqrt(N2^A/3^B),
    d>=2^(A+2).

LetP be the smallest power of three strictly greater thand/2^(A+1),
and put

    p=3^B P,         g=(d/2)3^B.

HereP>=3 andP<3d/2^(A+1). The actual gapg is on the horizontal outer
boundary: its dyadic exponent exceedsA and its ternary exponent isB.
The following estimates ensure it is a genuine nonvacuous gap and
provide room for a finite source:

    pd<3N/32,       d<=N/(64*3^B)<=N/64,
    g<=N/128.

Define the ORIGINAL numerical keys

    j_i=p^(-1)i mod d, 0<=j_i<d,
    X_i=i-(p-1)j_i, 0<=i<N.                   AS5

These keys are distinct sinceX_i=j_i mod d. Rank them ONCE to obtain
an ordinary input; no future state is re-ranked. As in RT30, this
source isd-sorted andp-sorted. At distancep the numerical difference
is either1 or1+(p-1)d, and at distanced it isd.

Every actual requestq>g in AS1 is held on this original:

* If its ternary exponentb<=B, then2^a3^b> d3^B/2
  forces2^a>d/2, hence2^a>=d andq is a multiple ofd.
* If its dyadic exponenta<=A, then3^b>g/2^A.
  By the definition ofP, the least ternary power above that threshold
  isp=3^B P. Thusq is a multiple ofp.

These alternatives cover the entire union of strips. Therefore the
ENTIRE actual prefix beforeg is inert on this SAME original, with
all its comparisons and scans still paid.

Atg, consider a starti withj_i<d/2 and a positive oddk<=P-2. Since
p^(-1) and3^B are odd,

    p^(-1)kg=d/2 mod d,
    j_(i+kg)=j_i+d/2,
    X_i-X_(i+kg)=(d/2)[p-1-k3^B]>0.           AS6

The last inequality usesk<=P-2 andp=3^B P. These are distinct actual
g-runner inversions. Restrict starts to complete d-blocks contained in
[0,N-pd); every such block contains exactlyd/2 permitted starts. The
number of starts is at least

    floor((N-pd)/d)*(d/2)
       >=(N-pd-d)/2>=N/4.

All selected endpoints remain inside the finite input, because
kg<pd/2. Each permitted start supplies(P-1)/2 inversions. Thus

    W_g(X)>=N(P-1)/8
       >=N d/(24*2^A)
       >N^(3/2)/(192 sqrt(2^A3^B)).            AS7

For the middle inequality useP>=3 andP>d/2^(A+1), so
P-1>=(2/3)P>d/(3*2^A). This proves AS3's lower. The source starts
before the whole word, and its ordinary actual suffix continues through
gap1 to full sorting. There is no periodic endpoint approximation,
new checkpoint source, or sum of separately maximized rows.

## AS4. Paid upper for every original, including the two exceptional rays

Every gap other than the following two boundary rays has both2g and3g
in the word, or vacuous. Those larger requests have already executed.
Consequently its runner is2- and3-sorted, all inversion offsets except1
are excluded, and offset1 inversions form a matching. HenceW_g<=N/2.

On the horizontal rayg=2^a3^B witha>A, parent2g is present. Let
p=2^A3^t be the smallest member of the other strip strictly greater
thang. Thent>B, p<3g, andgcd(p,g)=delta. The actual retainedp-order
implies physical(g/delta)p-order; equivalently theg-runner is
P-sorted withP=p/delta, an odd power of three. It is also2-sorted.
The normalized semigroup<2,P> has(P-1)/2 positive holes, so

    W_g<=N(P-1)/2 <(3/2)Ng/delta.

On the vertical rayg=2^A3^b withb>B, use parent3g and the smallest
p=2^t3^B>g. Nowt>A, p<2g, gcd(p,g)=delta, and theg-runner holds3
andP=p/delta, a power of two. The semigroup<3,P> hasP-1 holes, so

    W_g<=N(P-1)<2Ng/delta.

All these parents are genuine earlier requests or vacuous gaps>=N.
Both rays consist of geometric progressions. The general finite
runner inversion bound also givesW_g<=N^2/(2g). Summing over either
ray below and above the thresholdsqrt(N delta) therefore gives

    sum_boundary W_g
       <=sum_boundary min(2Ng/delta,N^2/(2g))
       =O(N^(3/2)/sqrt(delta)).                AS8

This remains valid when the threshold exceedsN; then only the first
part is needed and its geometric sum is no larger than the displayed
bound. All remaining passes cost at mostN/2 each, so AS2's counting
gives totalW=O(F). The exact comparisons inequalityC<=W+scans proves
the upper forC and TOTAL.

IfN>=256 delta, AS7's original has both its proven move fee and the
input-independent scan bill. Since its comparisons are at least each
of those two quantities, they are at least half their sum. Thus no
addition of incompatible maxima is needed for AS2's lower.

IfN<256 delta, the second term ofF is less than16N, while scans are
alreadyOmega(NlogN). In this regime the scan term alone proves the
sameTheta(F) conclusion. AS7 is not used outside its finite-size
premise. This finishes the uniform statement.

## AS5. Optimizing widths cannot improve the Nlog-squared order

Ifdelta>=sqrtN, then

    (A+B)ln3 >=ln delta >=h/2,

so AS2's scan term isOmega(Nh^2). Ifdelta<sqrtN, its second term is
larger thanN^(5/4), again larger thanNh^2 for sufficiently largeN.
The constants and threshold are independent of the width choices.
This proves the lower in AS4. For the upper takeA sufficiently large
that AS1 is the full Pratt word; the true2g/3g parents make every pass
linear and there areO(h^2) passes. Thus AS4 is matching for this family.

The theorem does not exclude deleting a different pattern of mixed
cells, retaining isolated useful interior requests, adding non-Pratt
helpers, or changing the architecture. It also does not claim the
same bound for arbitrary reorderings of the strip set. Its purpose is
to complete a concrete scan/actual-work tradeoff before proposing such
a deletion as an improved global construction.

## AS6. Reproducible finite audit

`verify_root_oct28_pratt_axis_strips.py/.json` has an independent
literal insertion kernel and no frozen/candidate/periodic imports.
It runs54 complete ordinary histories and1943 actual passes, checking
3886 actual parent orders at the correct checkpoints. The16 constructed
originals include symmetric and asymmetric widths, exact and odd
lengths, and width pairs(0,4),(4,0),(1,3),(3,1),(2,3),(4,2). Their498
prefix passes are verified inert, target protected banks are verified,
and all actual suffixes finish sorted. The other38 histories use
random originals, including widths exceeding the source's finite-size
premise, to check the separate unconditional upper certificates.
All W/C/scans are counted literally. Final exit0.

The finite counts are implementation audits; AS2--5 are analytic
proofs with the stated quantifiers. Registered/frozen proof files and
the main all-schedules optimality claim are unchanged.
