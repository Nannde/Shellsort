# Irregular far orders do not force a rebate at each actual coarse inversion

2026-10-28. Focused actual-edge test after DL/DC. This is not a new
schedule/resource template and does not infer cheap work from sparse-
reference counting. It tests one potential way to pay the true coarse
bill and gives an exact failure, while retaining a precise aggregate
obligation that remains open.

## IE1. The proposed actual-edge charge and existing interfaces

DA6 in `scratch-root-oct27-coarse-fine-donor-absorption.md` proves that
small actual certificate rebate implies a sparse position-by-rank
rectangle. A possible irregular-far argument would run in reverse:
many genuinely held old/far constraints might force at least cK actual
intermediate-rank points in every coarse g-inversion rectangle, thereby
providing a large ordinary inversion drop per actual move.

That reverse implication is FALSE, including on the exact full-prefix
image and for numeric spans much larger than a polynomial rank packet.
The following construction proves its failure without a probabilistic
input, a new state at the target, or a hidden old acquisition.

## IE2. One explicit original ordinary block

Fix B>=2 and full H=B^m, m>=1, with current unit c=1. The real current
row has H followed by H+B^(m-1),...,H+B,H+1. Write g=H+1 and let

    F={H+B^j:1<=j<m},
    P={H+2,...,2H-1} minus F,
    delta=|P|+1=H-m.

Define an ordinary permutation x of length2H as follows:

    x_i=i-1, 1<=i<H,
    x_g=H-1,
    x_0=H-1+delta=2H-m-1.

At the sites in P put exactly the ranks H,...,H+delta-2 in ANY order.
At the m remaining sites {H} unionF put exactly the m largest ranks
2H-m,...,2H-1, also in any order. These groups are disjoint, have the
stated sizes, and exhaust every rank0,...,2H-1 once. For m1 the setF
is empty and the same definition is valid.

The block is H-ordered: position0 has its H-successor among the largest
ranks, and every other H-pair starts at one of the ranks0,...,H-2 and
ends at rank at least H-1. It is f-ordered for EVERY f inF for the same
reason, except that the pair starting at0 ends at its deliberately high
site f. Hence the real H anchor and ALL higher offsets are inert.

For the actual g-runner entry, the pair(0,g) is inverted. Every other
valid g-pair starts at i in{1,...,H-2}, so its left rank is belowH-1
and its right rank is at leastH. Thus the COMPLETE g-pass exchanges
exactly the ONE pair(0,g), making exactly one successful insertion shift.

Its ORIGINAL numeric rank span is delta=H-m. Every site strictly between
0 andg is either at1,...,H-1 with rank below x_g, or atH with rank
above x_0. Therefore its actual open position-by-rank rectangle has

    #{0<k<g : x_g<x_k<x_0}=0.                 (IE1)

The ordinary inversion drop of this actual swap is exactly1. It is a
strong-Bruhat cover even though its original numeric rank span is
Theta(H). No internal same-rank-packet approximation is used.

## IE3. The entire genuine older prefix is held

Repeat the block with rank-separated consecutive rank intervals, or use
one block followed by an increasing tail. Every gap at least2H is then
strictly held: if both sites exist they belong to distinct ordered blocks.
In particular ALL genuinely older rows at physical anchors at least
RH, R>=2, are inert, including their nonvacuous comparisons and scans.
This is uniform in every old odd unit and in every irregular positive
far polynomial Lambda=rho-sum_(a in S)B^a.

Choose the old units backwards from c=1 through that actual Lambda so
the same deterministic word really reaches this current row. Its entire
earlier prefix is inert on this ONE original input; all current higher
passes are inert by IE2. Thus IE1 is an actual last-target entry edge on
the exact full-prefix image. Every selected far order has been acquired
in the same numerical execution, even if S contains several nonconsecutive
active positions belowm. Higher positions simply use the real H anchor.

For any original rank packet width p=o(H), choose an analytical packet
boundary strictly between x_g andx_0. The edge is coarse for that genuine
original-rank partition, with zero actual rectangle occupancy. Offset
averaging also makes it coarse with probability1-o(1). Consequently no
uniform implication 'a coarse edge has at least cK rectangle points'
or a corresponding per-edge cK ordinary-inversion rebate is available
merely from these held old/far constraints.

This counter DOES NOT refute an aggregate coarse-fee upper: it has only
one such event per2H keys. It isolates the required missing step. A
successful irregular-far proof must either bound the NUMBER/packing of
these sparse coarse rectangles through the SAME complete history, or
charge them to another actual transport/occupation quantity. Treating
every edge as carrying K new intermediate-rank donors is not valid.

FA3 in `scratch-agent-oct28-global-full-apery-row-probe.md` has a valid
conditional constant-degree upper, but its all-lower-phase independence
premise is absent for general sources. The example here does not supply
that premise or an all-input aggregate payer. The main unrestricted
optimality goal remains open.

The accompanying checker executes a genuinely irregular positive-far
word from a vacuous top, including every nonvacuous old request, the
current higher offsets, the one-event target and a real gap1 tail. It
records literal comparisons/scans and the actual event rectangle. It
does not test a new asymptotic upper by finite fitting.

Fresh completed audit:
`scratch-agent-oct28-algebra-global-irregular-coarse-edge-check.py/.json`
executes two literal ordinary originals, including the genuinely irregular
S={1,3} case B16,H65536,R2,rho15,N262144. Its12 actual old requests
and four current anchor/higher requests are inert; the real gap65537
makes exactly TWO shifts, one in each original rank-separated block.
Each exchanged pair has ORIGINAL numeric span65532 and open rectangle
occupancyZERO. The same untouched word ends with a real gap1 and is
fully sorted. Its18 actual passes pay777,666 shifts,2,289,087 comparisons
and1,511,423 scans. The smaller B8,H4096 control also passes. Every
check exits zero; the gap1 bill is included, not claimed small or used
to support an asymptotic conclusion.

## IE4. Actual small rectangles DO pack in a single matching window

There is a complementary positive aggregate statement, developed with
root. Let x be ANY ordinary permutation of lengthn and execute ONE real
complete g-pass with2g>=n. Every nontrivial runner has length two, so
its real successful exchanges form a physical matching and execute in
increasing left-site order. For an actual event e let [L_e,H_e] be its
numeric endpoint interval and h_e its open rectangle occupancy at the
LITERAL microexchange, as in DA6/BT. Select any events with h_e<=s.
Then

    sum_selected (H_e-L_e)<=(s+1)(n-1),
    #{selected e:H_e-L_e>=p}<=(s+1)(n-1)/p.   (IE2)

No H-order, old-generator premise or independent input law is needed.

Proof. Fix one original numeric rank cut between t andt+1, and suppose
r selected intervals cross it. Choose their event e with largest HIGH
key H_e. Every other selected high key H_f lies STRICTLY between
L_e andH_e, since H_f>t>=L_e and all ordinary ranks are distinct.
If f's left site is smaller thane's, f has already moved H_f to its
right site. That site lies strictly INSIDE e's physical interval. It
stays there because the physical exchanges form a matching. If f's
left site is larger, H_f is still at that left site, again strictly
inside e's interval. Thus all r-1 DISTINCT high keys are actual
rectangle points of e at its own event time. Hence r<=h_e+1<=s+1.
Summing this rank-cut multiplicity over t=0,...,n-2 proves IE2.

For s0, all actual cover intervals are pairwise disjoint in numeric
rank-cut measure, with total span at most n-1. The IE2 statement also
pays the positive-but-small occupancy classes; it does not discard them
by considering only exact covers. DA6's actual rebate r_e>=h_e implies
that every selected rebate class r_e<=s satisfies the same bound.

In particular no rank-separated2H-block repetition with g=H+1 can
turn IE2's single coarse cover into Theta(N) large-span cover events
inside those same isolated blocks. Each block obeys IE2 independently.
The genuine irregular-old source in IE2 remains consistent with this
bound: it makes just one such event per2H keys.

This proof does NOT extend for free to a general long complete g-pass.
When n>2g, earlier high keys can leave the prospective rectangle through
other same-runner exchanges before a later selected event. A long
insertion can also have several exchanges of its low key. Controlling
those actual escapes or their occupation is the remaining aggregate
gate. Entry rectangles cannot substitute for the literal rectangles:
BT4 already records how earlier same-pass siblings import missing
rectangle points. The exact checker below preserves this chronology.

Fresh independent
`verify_agent_oct28_small_rectangle_matching_packing.py/.json` checks
17,696 actual matching-window complete passes,17,770 real exchanges,
including11,226 with positive rectangle occupancy. It verifies122,422
small-occupancy classes and752,584 exact rank-cut multiplicities.
All checks exit zero. These finite checks instantiate IE4's argument;
the proof above supplies the unrestricted matching-window statement.

## IE5. Long runners can have Theta(n) actual coarse covers despite H-order

Root found an exact counter to extending IE4 using H-order alone. Let
n=2m and take the ONE ordinary original

    x_(2r)=m+r, x_(2r+1)=r, 0<=r<m.

It genuinely holds H2. Execute the full legal word(2,3,1): its first
complete pass is inert and its final real gap1 sorts. In the complete
g3 pass, each original low key b=1+3k<m enters the residue0 runner and
must cross that runner's smallest high keym. At the outer insertion
index2b+1=6k+3, the already processed prefix contains only original
low keys<=b and original high keys>=m: insertion has preserved the
prefix multiset. Therefore the ACTUAL rectangle of its exchange withm
has no value strictly betweenb andm. These are literal cover events,
not complete-pass entry snapshots.

More explicitly that exchange is at physical sites3k and3k+3. Its two
interior keys are3k<b andm+1>m. The other residue1 runner's processed
prefix hask+1 low keys0,3,...,3k followed by highs>=m+2; the residue2
runner hask low keys2,5,...,3k-1 followed by highs>=m+1. Thus their
sites3k+1 and3k+2 give those exact two values. This also verifies the
physical event chronology directly.

There are q=floor((m+1)/3) such actual cover events, all sharing the
SAME high keym. Their numeric spans sum EXACTLY to

    q(m-1)-3q(q-1)/2=Theta(n^2).              (IE3)

Already b<=m/2 gives at leastm/6-O(1) events with span>=m/2. Hence a
single genuine H2-ordered source can have Theta(n) ACTUAL coarse cover
events with spanTheta(n) in one full pass. The high key escapes one
physical3-window after each exchange, exactly defeating IE4's permanent
endpoint argument.

The complete(2,3,1) original word retains every comparison and scan.
This example does NOT hold arbitrary nonvacuous old odd orders or the
specific full irregular-far prefix, so it does not disprove a coarse-fee
upper using those constraints. It rules out closing that obligation
with H-order plus local matching-window packing alone. A useful full-
prefix proof must control precisely such repeated high-key escapes or
show that its genuinely acquired old odd orders exclude them.

## IE6. Full old odd orders permit Theta(R) same-high escapes, but this family still packs

The IE5 escape mechanism persists on a genuine complete old-prefix
image. Let H>=2 be dyadic, let2<=R<=H be dyadic, and use the TRUE
ordinary block length L=RH=2m. In each block put the SAME alternating
permutation x_(2r)=m+r,x_(2r+1)=r. Repeat it in rank-separated L-blocks,
using at least two blocks. It holds EVERY even gap and EVERY gap>=L.
Thus the entire old word at anchors>=RH is inert, including nonvacuous
old ODD offsets. Choose its units backwards through any actual irregular
Lambda so the current unit is1. The real current H-anchor and all higher
offsets H+B^j, j>=1, are EVEN and inert. The final current g=H+1 is the
first active request. No old odd order or anchor fee is omitted.

Put a=(g-1)/2=H/2. The SAME high keym in each block crosses all low keys

    b=a+t g<m, t=0,...,q-1,
    q=1+floor((m-1-a)/g)=R/2.                 (IE4)

Each literal rectangle is empty by IE5's prefix-multiset argument.
For R>=4, already the first R/4 events have numeric span>=RH/4. Their
exact total span per block is

    q(m-a)-gq(q-1)/2
       =R^2(H-1)/8+R/4 >=R^2H/16.            (IE5)

Consequently the same full-prefix source gives Theta(R) actual coarse
covers sharing ONE high key, independent of how many irregular far
places were used. This refutes a putative uniform per-high bound such
as O(1+R/K) when K grows. All far places can be genuinely below H by
choosing sufficiently many digits; this exact proof is not restricted
to a partial-top numerical example. The old orders are satisfied by
the real rank-separated macroblocks, rather than assumed absent.

It is nevertheless essential not to turn this into an unproved dense
aggregate counter. There is an exact classification of ALL its actual
g-pass events. Each has the form

    high=m+u, low=b=u+a+t g<m, u,t>=0,
    outer insertion index=2u+(2t+1)g,
    actual left site=2u+t g.                 (IE6)

The actual rectangle occupancy is EXACTLY

    h_e=min(u,a).                             (IE7)

To verify IE7, no low key>b occurs in the processed prefix. For a
smaller high key m+v, write d=u-v>=1. Before this event it has crossed
t+ceil(d/g) earlier lows, so its current position relative to IE6's
left site is g ceil(d/g)-2d. This lies STRICTLY in(0,g) exactly when
1<=d<=a. The distinct intermediate high offsets are therefore
max(0,u-a),...,u-1, proving IE7. High keys>=m+u cannot contribute.
Current-insertion earlier exchanges have crossed larger highs; they do
not alter this smaller-high count.

Hence for0<=s<a the SAME pass has precisely

    A_s=sum_(u=0)^s max(0,1+floor((m-1-a-u)/g))
       <=(s+1)ceil(m/g)<=(s+1)R/2             (IE8)

events with h_e<=s per L-block. Across an ordinary lengthN consisting
of these blocks,

    # {actual h_e<=s} <=N(s+1)/(2H),
    sum_(actual h_e<=s) numeric_span <=N R(s+1)/4.  (IE9)

The zero-occupancy weighted span is also at least NR/16 by IE5. Thus
full old constraints do NOT eliminate repeated same-high escapes, while
this actual family still has exactly the sparse aggregate density
suggested by its H-window scale. It supplies neither a general IE9
theorem for arbitrary full-prefix inputs nor an mR row lower.

The remaining positive gate is now sharper: either prove a comparable
aggregate bound for arbitrary sources from their TRUE old semigroup,
including repeated high-key/window escapes, or construct a full-prefix
source whose aggregate is larger. Bounding each high separately by a
K-improved constant is insufficient and false.

The EXISTING irregular-edge checker now verifies IE6's entire event
classification on9,213 literal microexchanges and63 exact small-class
counts. Two complete same-original full-prefix words use at least two
rank-separated macroblocks, and each contains a genuinely NONVACUOUS
old odd offset; all old requests and current anchor/higher requests are
actually executed with zero moves. Their real sorting suffix is the
fixed descending Pratt2/3 word below L, ending in gap1. No suffix work
is deleted.

The H64,R16,B64 case has eight actual zero-rectangle escapes of the
same high per block; its49 total passes pay6,636 shifts,84,512 key
comparisons and77,931 scans. This case has a partial current table,
so its irregular far places truncate to the anchor; that limitation
is explicit in the JSON. The second case H65536,R4,B16,S={1,3} has
BOTH irregular places genuinely below H. Its two blocks have L262144
and total N524288; every small class s0,...,3 attains the upper count
N(s+1)/(2H) exactly. Sixteen actual small rectangles are directly
inspected there, while all event indices and predicted classes are
checked. Its134 complete passes finish sorted with2,053,852 shifts,
61,864,778 comparisons and59,861,706 scans. All updated checks exit0.

## IE7. A minimum high key saturates the ENTIRE retained semigroup's hole count

Root identified a stronger exact counter to per-high suppression. The
underlying binary Frobenius/semigroup source is classical (Poonen's
Frobenius pattern, already used in the project's AR and older cone
sources). The additional statement here follows its LITERAL insertion
microstates, rather than just its initial inversion pairs.

Let S be the nonnegative semigroup generated by ALL genuinely held
old-prefix gaps and all completed current higher offsets. Include0.
For the ORIGINAL finite positions0,...,N-1 mark i HIGH iff i belongs
toS, and LOW otherwise. Assign the LOW sites the ranks0,...,z-1 in
physical order, then the HIGH sites the ranksz,...,N-1 in physical
order. Call this one ordinary permutation x. Every genuine old order
is strictly held: closure forbids a HIGH-to-LOW pair at a generator
gap, and same-color pairs ascend. Its ENTIRE actual earlier prefix
and current higher passes are therefore inert, with comparisons and
scans retained. No old generator is dropped because it is inconvenient.

The key A=z at original position0 is the GLOBAL minimum HIGH key.
In the actual complete g-pass, it crosses EXACTLY the LOW keys at
positions ell*g<N with ell*g notinS. Each such key is the largest
LOW seen in the processed original prefix at its own outer insertion.
That prefix's multiset is preserved through earlier complete insertions;
all its other keys are either no larger than this LOW or at leastA.
Consequently EACH of these SAME-high exchanges has actual open
rectangle occupancyZERO. Standard complete insertion exchanges every
entry runner inversion once, so the resulting exact count is

    #{actual h_e=0 events with high A}
       =#{ell>=1:ell*g<N, ell*g notinS}.       (IE10)

Thus even the zero-occupancy subclass can saturate the generic retained
semigroup partner bound. The intra-pass escape mechanism does not cost
extra rectangle points for this source.

For a simple quantified example take S=<H,G>, H dyadic, G=RH+1,
2<=R<=H dyadic, andg=H+1. Write ell=aH+r,0<=r<H. Semigroup membership
is equivalent to a(H+1)>=r(R-1). If N contains all holes, the exact
right side of IE10 is

    sum_(r=1)^(H-1) ceil((R-1)r/(H+1))
       =[(R-1)(H-2)+H+1-gcd(R-1,H+1)]/2
       =Theta(RH).                           (IE11)

Both H and the old ODD G can be nonvacuous and actually executed
inertly. This disproves a universal O(R) bound on a single high key's
small-occupancy escapes based merely on those actual held orders.
It does not silently infer that <H,G> is an arbitrary full offset table.

There is also a full-table consequence using AR's EXISTING physical-
price argument. FixR2 and a constant odd rho>2; let B tend to infinity,
let current H be a multiple ofB, and use ANY actual odd current unit c.
For a fixed irregular lift Lambda==rho moduloB the true old depth-k,
place0 residue is c*rho^k moduloB. Every anchor, current higher gap,
and old place j>=1 is divisible byB. Suppose ell*g were in the TRUE
full semigroup, with g=H+(c modH), and let n_k count the old place0
atoms in one positive representation. Their TRUE old prices give

    P=sum_k n_k 2^k <=ell*g/H<2ell,
    sum_k n_k rho^k <=P^(log2 rho).

The second inequality is the elementary convex-power bound for positive
integer multiplicities, as in AR; no signed old basis is used. Put
d=floor(log_rho(B-1)) and T=2^(d-1), for d>=1. For ell<=T the last
sum is strictly below rho^d<B. Multiplying the residue equality by
c^(-1) moduloB therefore yields the exact INTEGER equality

    ell=sum_k n_k rho^k.

So every ell<=T not divisible by rho is a TRUE full-semigroup hole.
At an actual checkpoint of the ORIGINAL fixed N-word satisfying Tg<N
(for example its stated interior band), retain those original word
parameters. IE10 on its single original source supplies at least

    T-floor(T/rho)=Omega(B^(log_rho 2))         (IE12)

actual zero-rectangle exchanges sharing ONE high key. This works for
arbitrary current units, not justc1. For a literal multi-far positive-
parent guard one may use constant rho15 and S={1,3}, since
rho>=2R+2|S|; using rho7 with TWO far places would not certify that
parent premise. The semigroup/microstate statement itself does not
assume the separate parent certificate.

IE12 refutes a uniform per-high O(R) bound even on the genuine full
offset-table prefix. It is a one-key boundary contribution, NOT an
m-fold or whole-word lower: other high keys may have very different
occupancy and one cannot sum independently selected minimum-high
sources across rows. A productive aggregate upper must retain this
real normalized-hole boundary term or charge its occupation through
the SAME complete original history.

The EXISTING checker now also verifies14 exact IE11 hole formulas.
Its S=<16,65> ordinary N1024 source has29 actual zero-rectangle
exchanges of the same high during gap17, with a genuinely nonvacuous
old odd65 pass inert. The full43-pass prefix/target/Pratt-suffix word
finishes sorted with4,386 moves,39,265 comparisons and34,889 scans.

Two separate genuine irregular full-prefix cases use B16,H256,R2,
rho15,S={1,3}, and current units1 and3. Their TRUE old-modulus Apéry
calculation includes all depths through5 and certifies omitted old
anchors>=16384 greater than the maximum relevant Apéry value. Both
ordinary originals have N16384 and execute FIVE nonvacuous old odd
requests inertly, as well as every old/current-higher request. Each
target257 or259 makes exactly16 actual zero-rectangle exchanges of
its one global minimum HIGH, matching ALL its true normalized holes.
Their smallest selected original rank spans are742 and792, respectively;
these are genuinely coarse events. Both102-pass complete words include
the real sorting suffix and finish sorted, paying respectively
(54,348 moves,1,343,012 comparisons,1,288,693 scans) and
(56,513 moves,1,345,177 comparisons,1,288,693 scans). All updated
checks exit zero. These literal cases check the entire prefix and
microstate semantics; the asymptotic IE12 follows from the displayed
AR price argument, not from fitting their finite counts.

## IE8. Exact per-high optimization is the normalized-hole count

Root's final corollary settles this local optimization completely. Let
S be ANY nonnegative additive semigroup containing0, let Fix_N(S)
be the ordinary permutations genuinely holding all its positive orders,
and define

    Delta_N(S,g)=#{ell>=1:ell*g<N, ell*g notinS}.

For EVERY s>=0 one has the EXACT equality

    max_(x in Fix_N(S), named key A)
       #{actual high-A events e in complete F_g(x):h_e<=s}
        =Delta_N(S,g).                         (IE13)

For the upper bound, every actual successful exchange with high keyA
is one of its ORIGINAL right g-runner entry inversion partners. Complete
insertion exchanges each original inverted named pair exactly once.
Its original physical difference is ell*g; a held ell*g would order
the pair and forbid that inversion. There is at most one partner per
coefficient ell, and starting away from position0 only shortens the
available suffix. Thus the count of ALL successful high-A events,
without any restriction on h_e, is at most Delta_N(S,g).

IE7's one original minimum-HIGH source attains every one of these
partners at ACTUAL h_e=0, so it attains the upper bound for every s>=0.
The maximization is over the named key as well as the original input;
it does not assert the same value for each fixed numeric rank.

No new test is needed for this corollary beyond the existing exact
all-holes/microevent identities. It proves that a per-high low-occupancy
improvement over the retained semigroup's normalized-hole bound is
impossible in this model. The remaining main positive obligation is
AGGREGATE occupation across many keys and the SAME complete history,
with actual comparisons/scans and original acquisition costs retained.
