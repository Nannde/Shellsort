# The balanced cell construction meets the clean-anchor inventory uniformly

2026-10-14. Root continuation after§346. This is a positive
necessary-condition statement, not an actual Shellsort cost upper or a
claim that the counterexample family has all its boundary costs controlled.
All-fixed-word optimality remains unresolved; no Lean verification.

LetH=ceil(log2N), Klargestpositivek withk2^k<=H (K1forH1),
B=2^K,R=ceil(H/K). Useall dyadic/minus-one anchors, descending, and one
fixed sampled integer in EVERY cell of eachburst bandj=0modK, count
min(R,bandwidth). Cell choices are arbitrary; the PRNG seed is irrelevant
to the theorem. LetP be the actualdeduplicated passcount, andC_d be the
registered§346 clean-anchor set.

## Exact band characterization

For d=2^a,m=2^b, anextra gapg forbidsm precisely when

    m<=g<2dm.

Ifc=floor(log2g), this is exactlyb<=c<=b+a. Thus the clean inventory
depends only on which physical dyadicbands have at leastone extra;
there is no residue or within-band rounding approximation in this statement.
Eligibleb rangea<=b<=floor(log2(N/(8d))). Bit-support certificates can
compute allC_d from occupiedextra bands independently of closest-gap search.

## Uniform exclusion of short old gaps before a clean anchor

For an eligiblem=2^b, j=H-b>=a+3. Letdelta be the unique integer1..K
such thatl=j-delta is a nonnegative multipleofK and the closest STRICTLY
OLDER burst has scaleM=2^delta*m. Ifdelta<=a+1 thenM<=2dm<=N/4,
so thatburst is fullylegal and untruncated byN.

IfM>=8 andR>=4, it has at leastfour distinct sampled cells. OnlyM/2
andM-1 are backbone gaps in[M/2,M); therefore at leasttwo sampled gaps
are genuineextras, alloldgaps>=m andone suchg<M<=2dm. The anchor cannot
be clean. The only small-band exception for nonemptyC_d isd=m=2,M4,
which can contribute at mostONE anchor and weighted inventory2. Nonempty
C_d impliesN>=32, henceH>=5 andR>=4 in this parameter construction.

Thus for every a>=1,

    |C_(2^a)| <=ceil(H/K)*max(K-a-1,0)+1{a=1}.

For a>=K-1 onlythe small exception is possible. For a<=K-2, put
t=K-a-1>=1. Since t<=2^(t-1),

    2^a*(K-a-1)=B*t/2^(t+1)<=B/4.

Consequently, forK>=3,

    max_d d|C_d| <=(B/4)*ceil(H/K)+2.

This is a bound on a provenLOWER inventory, not an upper onactualmoves.

## Comparing with actual pass count

ForH>=64, K>=4,B>=16,R>=B andH>=4K. Letb_min=ceil(log2(8R)).
SinceR<=H/4+1, 8R<=4H andb_min<=H/4. There are at least
floor((H-b_min)/K)>=H/(2K) fullylegal burstbands withj>=K andM>=8R.
Eachhas R distinct cells and at leastR-2 genuineextras; bands are disjoint.
Therefore

    P >=(R-2)*H/(2K)>=RH/(4K)>=BH/(4K).

The preceding inventorybound yields

    max_d d|C_d| <=P+B/4+2 <=(11/8)P <2P.

The allH arithmetic is elementary: H>=K2^K impliesH>=4K; with
u=floor(log2H)>=6, b_min<=u+3<=2^(u-2)<=H/4. The last power inequality
holds at u6 and persists by doubling.

ForH<64, nonemptyinventory requiresH>=5. IfK<=2, the phasebound leaves
onlythe weightedexception<=2. IfK3 (H24..63), inventory<=2ceil(H/3)+2,
which is <=2H-2 and hence <=P because all legalbackbone gaps already
contribute at least2H-2 distinct passes. SmallerN has emptyinventory.
Thus the clean necessary condition has the uniformallN property

    d|C_d| <=2P forEVERYeligiblepower-of-twod.

The construction also retains target-order scansTheta(N(H/logH)^2), as
proved in the separate spacing/count note. These properties hold forANY
fixed cellchoices, not just a lucky randomsample or finite seedtests.
They do not implymaxW=O(NP), controlinput-sensitive histories, or remove
the independentinverse-spectral-price barrier atdenseburst phases.

## Verification boundary

Independent occupied-band bitmasks reconstruct allsaved old/balanced
inventoryprofiles, andallH integerregimes/counts arechecked. Exact word
reconstruction checksnonpower lengths andeveryeligibleperiod. No candidate,
profile driver, affine kernel or frozenverifier isimported. The universal
cellchoice assertion follows from the four-distinct-cell argument above.

Completed independent occupied-band audit:10 savedactual schedules,
1964 profiles,10653 clean-anchor count coordinates,161584 allH arithmetic
checks and2008 nonpower-length period checks. The independent bandbitmask
method matches the discovery closest-gap search exactly. UniversalallN and
allcellchoice conclusions are analytic; these checks do not prove an actual
cost upper. All jobs exited0. Registeredproof/verifier/audit/data bytes
are frozen upon registration and should not be regenerated casually.
