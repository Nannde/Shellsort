# Random-prefix cost is controlled by an actual residual second moment

2026-10-16. Root alone, continuing451 and the open uniform-full-WORD
static-energy gate. New not Lean-verified. Classical finite order
statistics, polynomial sums and conditional isometry are not claimed
as new. Uses399's literal D_H one-child orbit,392's active-color law,
449/451's numeric rank-edge matrix interpretation. Establishes exact
ALL-H/k formulas for a specified legal word-law family, not matching
bounds over all schedules, not a uniform-INPUT result.

## The specified input and random-prefix/ascending-tail family

On N=2H positions use the ordinary distinct-rank input

    D_H=(2H-1,2H-3,...,1 | 2H-2,2H-4,...,0), H>=1.

All FULL macro gaps H,...,2H-1 appear once. Choose the first k distinct
gap offsets uniformly as an ORDERED sample without replacement, then
execute every unused offset in NUMERICALLY ASCENDING order,0<=k<=H.
The word is sampled before the input is run. Every full pass and all
numeric exchanges are retained. Each word pays comparisonsH(H+1)/2.

399 proves that a genuinely active color on a remaining copy D_K,
at local offset d, costs K-d moves and leaves at most one child D_J,

    J=max(K-2d-1,2d-K,0).

The child has its own literal rank-shifted/position-shifted embedding;
its color map is increasing and all its colors remain unprocessed.
The J values permute0,...,K-1 as d ranges0,...,K-1. Edges outside
the child are ordered forever. These are actual array transitions,
not independently chosen lower-bound subinstances.

Let R_t be the actual surviving child's width after t FULL prefix
passes, including inert exposures. For M=H-t unprocessed colors,
there are exactly R_t active ones, and every j<R_t has exactly one
active color producing that child width. Thus, conditionally on the
actual prefix and R_t=K,

    P(R_(t+1)=j | prefix)=1/(H-t), 0<=j<K,
    P(R_(t+1)=K | prefix)=(H-t-K)/(H-t).                 (1)

This full-exposure clock differs from doing one uniform EFFECTIVE
jump at every prefix position. Many full colors are inert.

## The residual has exactly the minimum order-statistic law

Start with H labels0,...,H-1 and sample t without replacement. Their
running minimum, with empty minimumH, obeys EXACTLY(1): all labels
below the current minimum remain unseen; larger unseen labels leave
the minimum fixed. Consequently R_t has the same DISTRIBUTION as
that minimum. It need not equal the numeric minimum of the PHYSICAL
gap offsets on the same history; J(d) is a permutation, not J=d.

For1<=k<=H, this gives

    P(R_k=r)=binom(H-r-1,k-1)/binom(H,k), 0<=r<=H-k,
    E R_k=(H-k)/(k+1),
    E[R_k(R_k-1)]=2(H-k)(H-k-1)/[(k+1)(k+2)].           (2)

At k=0,R_0=H and the moment formulas still hold. The probability
count fixes the smallest sampled label r and chooses the other k-1
above it. The moment identities follow by counting the gap before
the first sampled label in a uniform composition of H-k unselected
labels among k+1 gaps, or directly by finite binomial sums.

## The paid prefix and the CHANGED tail have an exact joint price

For the uniform word on a remaining D_K,399 proves expected future
movesK. Its one-step expected fee plus child width is thereforeK;
inert full exposures leave both unchanged. Until the prefix ends,
paidMoves+R_t is a martingale. Thus the actual prefix price is

    E W_prefix=H-E R_k=k(H+1)/(k+1).                    (3)

The ascending remaining word restricts to the ascending word on the
ACTUAL child because its embedding preserves color order. Its actual
fee is R_k(R_k+1)/2, by399's deterministic ascending trajectory. Hence

    E W_tail=(H-k)(H+1)/[(k+1)(k+2)],

    E W_total
      =(H+1)[H+k(k+1)]/[(k+1)(k+2)]
      =H+(H-k)(H-k-1)/[(k+1)(k+2)].                  (4)

The extra cost is exactly E binom(R_k,2). All prefix acquisition
moves are already included in(4). It is not legitimate to retain
the old uniform-future priceR_k after changing the suffix to an
ascending word. Here that entire-tail change has an EXPLICIT paid
regeneration defect, instead of435's invalid free reuse of a terminal
price or423's missing acquisition excess.

For this specified family, linear WORD-mean moves hold if and only if
k+1=Omega(sqrt(H)), uniformly as H grows. Necessity follows from(4):
if k<sqrt(H)/2 and H is large, its numerator(H-k)(H-k-1) isTheta(H²)
and denominatorTheta((k+1)²); if k already comparable to H the stated
condition holds. Sufficiency follows from bounding the excess by
H²/[(k+1)(k+2)]. More precisely for k/sqrt(H)->c in(0,infinity),

    E W_total/H -> 1+1/c².                            (5)

In particular k=O(log H) leaves meanTheta(H²/(log H)²) when k is
Theta(logH); every k=o(sqrtH) leaves a superlinear mean. This is a
sharp threshold for the RANDOM-PREFIX + ASCENDING-TAIL FAMILY ONLY.
It is not a lower bound on how much randomness every good word law
needs, nor on arbitrary deterministic schedules. Other tail orders
are not excluded. FULL-support scans are quadratic throughout.

## A uniform first color is not a uniform remaining word

Consider the H cyclic shifts of the ascending FULL offset word,

    (d,d+1,...,H-1,0,...,d-1), with d uniform0,...,H-1.

They have a perfectly uniform FIRST color. On D_H their entire
numeric successful trajectories are the same as choosing just the
first color uniformly and putting every unused color ascending:
after that first event the only child colors lie entirely above d
or entirely below d; all intervening colors are genuinely inert.
Thus(4) at k=1 gives

    E_CYCLIC W=(H+1)(H+2)/6.                           (6)

The SAME input under a fully uniform color permutation has meanH,
already399. The conditional remaining order, not the uniform first
color alone, is indispensable to392/449/451's uniform-state recursion.
In the cyclic law the first color reveals the entire future word;
uniform-full-word prediction values cannot be inserted afterward.

## Exact mean matrix: static energy itself becomes quadratic

For a physical macro edge from L_i to R_(i+c),0<=c<H,0<=i<H-c,
set

    b(i,c)=ceil(c/2)+min(i,H-i-c-1),
    A=2H-1-2i, B=2H-2-2(i+c),
    r=2H-c-1-2i.

In the cyclic word whose FIRST offset is c, the edge swaps original
numeric ranks A>B exactly once. In any word where the edge succeeds
LATER, it swaps the fixed ADJACENT ranks r,r-1. This follows directly
from the child's ascending orbit: at global color c its active left
value is2H-c-1-2i and right value is one less, for either child's
embedding in399.

Count the later successes by first offset d. A low-branch first
offset allows the edge precisely when2d+1<=c, givingceil(c/2) choices.
A high-branch first offset d has child coordinates[H-d,d); its
ascending color c succeeds at i precisely when H-d<=i<d-c, giving
min(i,H-i-c-1) choices. These account for ALL later successes.

For c>0 the four ranks A,B,r,r-1 are distinct: the first-event and
later-event contributions cannot cancel. The expected signed matrix
entries on this edge are

    U_(A,e)=1/H, U_(B,e)=-1/H,
    U_(r,e)=b/H, U_(r-1,e)=-b/H.                       (7)

When c=0 the two pairs coincide, giving entries+(b+1)/H and
-(b+1)/H. Therefore its WHOLE-input static trace is

    S_H=2 T_H/H²,

    T_H=sum_(i=0)^(H-1) [min(i,H-i-1)+1]²
        +sum_(c=1)^(H-1)sum_(i=0)^(H-c-1) [b(i,c)²+1]. (8)

This comes from the actual JOINT numeric rank path, not independent
rank attainers. Expanding the finite sums gives the exact parity forms

    T_(2m)=m(3m³-m²+12m-2)/3,              m>=1,
    T_(2m+1)=(3m⁴+5m³+15m²+10m+3)/3,       m>=0.       (9)

For a widthL=2a, the values min(i,L-i-1) have sum a(a-1) and
square sum a(a-1)(2a-1)/3. ForL=2a+1 those sums are a² and
a(2a²+1)/3. Substitution into(8), separating c even/odd, proves(9)
by ordinary polynomial sums. The verifier independently evaluates
these symbolic sums, rather than using polynomial interpolation.

Consequently the CYCLIC law has

    S_H=H²/8+O(H),
    total innovation=2 E_CYCLIC W-S_H=5H²/24+O(H).      (10)

The first-color reveal determines the whole final matrixD. Hence ALL
this innovation occurs at that one reveal; afterward future numeric
moves remain real but are conditionally deterministic. Fairness of
the first color supplies neither a linear static trace nor a linear
innovation budget. This is NOT a counterexample to those conjectures
under the FULL UNIFORM permutation law.

## Even one central rank has a linear static energy under the CYCLIC law

LetH=2m+1 and mark numeric rankH initially at L_m. Let P be its
ascending full-word alternating path, with positively oriented edges

    e_(2r)=(L_(m-r),R_(m+r)), 0<=r<=m,

and negatively oriented edges

    e_(2r+1)=(L_(m-r-1),R_(m+r)), 0<=r<m.

For first offset0<=d<=m, its actual path is the shortcut
(L_m,R_(m+d)) followed by P's suffix beginning at edge2d+1. For
first offsetd=m+s,1<=s<=m, the path is P's prefix of length2s-1.
These are literal marker trajectories from the two child embeddings.
Across all H choices, edgee0 has multiplicitym+1, every other P
edge has multiplicitym, and each of the m off-path shortcuts has
multiplicity1. Their orientations agree. Thus

    ||U_central||²=(2m³+m²+3m+1)/(2m+1)²=H/4+O(1),
    E grossCentralTraffic=(2m²+2m+1)/(2m+1).             (11)

AlreadyH5 gives27/25>1. The full-uniform-word single-rank <=1 gate
remains UNPROVED; the change of word law is explicit and essential.

## Reproducible implementation and proof boundaries

`scratch_root_random_prefix_ascending_tail.py` contains pure closed
formulas for(2)-(4),(9)-(11) and the sparse physical-edge means(7).
The optional explicit residual distribution has a term limit returning
UNKNOWN without probabilities. No files are written by the module;
no uniform-INPUT or ALL-schedule estimate is returned.

The independent driver executes ordinary insertion Shellsort on EVERY
ordered prefix forH<=8, extracts current child width by counting TRUE
active numeric colors, and runs the entire remaining ascending tail.
It separately checks the full-exposure size chain, literal cyclic
rank matrices, endpoint multiplicities and classical symbolic sums.

Final audit:125672 literal complete insertion prefix/tail histories;
44 exact all-prefix fee/distribution checks;560 independent size-chain
distribution/moment checks;861 actual cyclic/k1 matrix pairs;12341
physical-edge endpoint means;21 central path-multiplicity checks;
41 joint static/innovation formulas;2 all-size symbolic parity-sum
identities;28 large exact prefix calibrations/4 large cyclic scale
calibrations;1 UNKNOWN-without-distribution/3 invalid-size rejections.
All passed. No old frozen verifier/audit was modified or rerun.

An additional UNREGISTERED discovery search tested30200 sampled
proper-color graphs/masks with11376000 complete full-color words;
it did not find a full-uniform single-rank static norm above1. That
is finite evidence only, not a proof. It led to testing whether fair
first-color or cyclic symmetrization could justify a reduction; the
ALL-size exact formulas here show that such a reduction is false.
No external matching theorem was imported from the literature search.

The useful completed gate is the exact SAME-history acquisition plus
ENTIRE-tail regeneration price(4), and the warning that cyclic/short
prefix randomization cannot silently inherit the full-uniform energy
law. The original all-schedules matching problem, the general full
uniform static/innovation bounds, deterministic ALL-input selection,
all-divisor occupation/rank-residue congestion/paid cross-band history,
all-N construction and comparisons transfer remain open. The audited
Poonen comparison lower and Pratt upper remain unchanged. Secondary
uniform-ORIGINAL-INPUT expected TOTAL O(NlogN) remains distinct and
open. Goal ACTIVE; new results not Lean-verified.
