# Mandatory companion doubles, but no mandatory doubling tower

2026-10-28. A seed-order-independent lower for EXACT acquisition of DM's
semigroup, together with an actual all-size counter to extending it into
a full doubling-tower lower. This narrows the remaining joint-acquisition
problem. It does not settle unrestricted Shellsort or the optimal prefix
price even in this family.

## MD1. Fixed target and two missing representations

Let k>=2, N>=3*4^k+1, g=3^k, and

    h_j=4^j3^(k-j)-g, 2<=j<=k,
    S=<2g,3g,h_2,...,h_k> union[N,infinity).

Fix j and put h=h_j. Neither h nor2h is a nonnegative combination of
the OTHER displayed generators. To see this, suppose y=h or2h has such
a representation. It is below N. If some h_l with l>j occurs, take the
largest such l. Its3-adic valuation is k-l, strictly below that of every
other available summand and of y. Its coefficient must therefore be
divisible by3. But

    3h_l>=3h_(j+1)=4h_j+g>2h_j,

which is impossible by positivity. With all l>j excluded, every remaining
generator has3-adic valuation at least k-j+1, whereas y has valuation k-j.
This too is impossible. The case j=k simply omits the first exclusion.

It follows further that the ONLY representations of h and2h using ALL
displayed generators are respectively one and two copies of h. For2h,
using exactly one h would leave the forbidden representation of h by
other generators; using zero was already excluded.

## MD2. Any exact universal-matching prefix pays both explicit requests

Suppose a fixed complete-pass prefix starts from the vacuous semigroup
and ends with closure EXACTLY S. Its order, helpers, and repetitions are
arbitrary; it must be universally matching at each pass. Since orders
are preserved, every nonvacuous requested gap belongs to S.

Because h is irreducible in S, attaining h-order requires an explicit
h request. Immediately before its first such request,2h must be held,
by the OLD HC universal matching criterion. Expand a representation of
that held2h through previously executed gaps into the displayed generators
of S. MD1 says the expansion consists solely of two copies of h. Each
positive requested summand must therefore be h or2h. The first h request
has not happened yet; hence2h itself was explicitly executed earlier.

Thus EVERY such exact matching prefix contains both h_j and2h_j for
every j2..k. All2(k-1) requests are distinct: their3-adic valuations
distinguish different j, and h_j differs from its own double. Since
h_j<=h_k<4^k<N/3, their exact unavoidable scan price is

    B_prefix >= sum_(j=2)^k [2N-3h_j] > N(k-1).      MD1

For maximal k with3*4^k+1<=N, this is Omega(Nlog N), independent of the
choice or order of seed acquisition. The earlier SC construction supplies
an O(Nlog^2 N) upper, leaving a real logarithmic gap for this exact-prefix
problem. MD1 is NOT a lower for every sorting word: prefixes that acquire
additional orders outside S do not satisfy its exact-closure premise.
It is also not an actual successful-move lower.

## MD3. An explicit way to omit4h_j

For k>=5 and4<=j<=k-1, put h=h_j, u=h_(j-1), v=h_(j-2). The neighboring
identities give

    3h=4u+g=u+4v+2g.                               MD2

In particular3h belongs to the semigroup of all displayed generators
EXCEPT h. Define

    a=h+u, b=3h-u=4v+2g,
    a+b=4h.                                         MD3

These are positive members of S; b needs no h. First request every
displayed generator except h, and then a,b. Compile these requests by
the OLD recursive2/3 compiler, skipping semigroup-held requests. Its
whole output stays inside S and really acquires all those orders.

No compiled request can equal4h. Each helper is a positive multiple of
its target, and4h is not divisible by ANY of these targets:

*2g,3g and h_l for l<j have a larger3-adic valuation than4h.
*For l>j, divisibility would need a multiplier divisible by3^(l-j).
  If l=j+1 the first possibility3h_(j+1)=4h+g is already too large;
  larger l are larger still, so they cannot divide4h.
*We have u<h<2u, so2<4h/(h+u)<3. Thus a does not divide4h.
*We have2h<b<3h, so1<4h/b<2. Thus b does not divide4h.

Nevertheless4h is genuinely HELD after the two helper targets because
of MD3. The same checkpoint holds3h by MD2, and hence6h. It still lacks
h and2h: MD1 prevents either from being represented using the new a
(which contains h plus a positive remainder) or the other targets.

Now execute2h followed by h. The2h pass has4h and6h held; the h pass
has2h and3h held. Both are actual universally matching passes. At the
end, all displayed generators are held, the closure is exactly S, and
gap4h was NEVER executed. It is nonvacuous because j<=k-1 implies
4h<3*4^k<N.

All requests are fixed before seeing the input. Every macro and its
comparisons/scans are real. A coarse O(Nk^3) prefix cost follows from
the OLD per-target smooth-cone count; no scan improvement over SC is
claimed. This construction is solely a universal obstruction to the
proposed MANDATORY full doubling towers. Such towers cannot be charged
as unavoidable in every exact acquisition.

The earlier neighboring bridge16h_j=3h_(j+1)+16h_(j-1)+3g is also valid,
but MD3 shows why a lower proof based only on explicit doubles already
fails at the second doubling. No general short completion follows from
either identity without paying the orders on its right-hand side.

## MD4. Independent verification and open boundary

Run python verify_root_oct28_companion_mandatory_doubles.py.
It verifies72 exact missing representations for k2..9 using closure of
ALL other displayed generators. It constructs15 actual omitted-tower
words, checks every true parent and exact final closure, and confirms
that the omitted4h is nonvacuous and never requested. Nine ordinary/
binary histories execute270 literal matching passes with W,C,B retained.
The saved JSON reports PASS. The all-size claims are proved above, not
inferred from these finite checks.

The main all-schedule optimal complexity remains unresolved. Specifically,
joint acquisition might improve the SC seed cost, but no such growing
saving is proved. The exact-prefix scan optimum is currently bounded
between Omega(Nlog N) and O(Nlog^2 N); neither side is promoted to an
unrestricted successful-move or comparison theorem.

## MD5. The companion-only seed ray stabilizes, and the seeds can be deferred

This addresses the order of genuine acquisition in DM; it does not claim
that acquiring the companions alone is cheap. For k>=4 let

    C_k=<h_2,...,h_k>, g=3^k, h_j=4^j3^(k-j)-g.

Before adjoining the finite vacuous tail, the EXACT quotient on the seed
ray is independent of k:

    {t>=0:tg in C_k}=<7,8,9,10>.                   (MD4)

The semigroup on the right has conductor14 and holes1,...,6,11,12,13.
For inclusion, the four explicit positive representations are

    7g=9h_2,
    8g=5h_2+3h_3,
    9g=h_2+6h_3,
    10g=h_2+2h_3+3h_4.                            (MD5)

Their sums contain every integer multiple tg with t>=14: the seven
integers14,...,20 are sums of7,...,10, and addition of7 extends this
to the whole tail. Only the alleged holes t<=13 need exclusion.

In any representation of tg, let l be the largest companion index used.
Its coefficient must be divisible by3: h_l has valuation nu_3=k-l,
while all lower companions and tg have strictly larger3-valuation.
If l>=6, its contribution is at least

    3h_l/g >=3[(4/3)^6-1]=10101/729>13,

contradicting t<=13. Thus the entire exclusion reduces to the fixed four
rational generators h_j/g, j2,...,5 (or a subset when k4). Multiply by243:

    (243h_2/g,243h_3/g,243h_4/g,243h_5/g)
       =(189,333,525,781).

Exact nonnegative integer membership up to13*243 gives

    {t in[1,13]:243t in<189,333,525,781>}={7,8,9,10}. (MD6)

This is a fixed finite arithmetic certificate, independently exhausted
by the accompanying verifier. Explicitly, for each t one can enumerate
0<=x_5<=floor(243t/781),0<=x_4<=floor((243t-781x_5)/525),
and0<=x_3<=floor((243t-781x_5-525x_4)/333), then test whether the
remaining nonnegative integer is divisible by189. These finite ranges
cover every possible representation; no large-k search is substituted
for the valuation reduction. MD5 and MD6 prove MD4 for all k>=4.

### A real constant-pass deferred seed

Suppose a fixed matching prefix P_C has actually acquired EXACTLY C_k
plus the tail at the real length N>=3*4^k+1. Both2g and3g are missing.
The fixed additional requests

    12g,6g,4g,3g,2g                               (MD7)

are a valid matching seed acquisition, skipping only already held or
vacuous requests. Their parents are, successively,

    (24g,36g), (12g,18g), (8g,12g), (6g,9g), (4g,6g).

All are genuinely in C_k by MD4, were executed earlier in MD7, or are
vacuous. Thus no seed is assumed acquired for free. The additional scans
are at most5N. Every new gap is a positive combination of2g and3g, so
the final closure is EXACTLY DM's S=<C_k,2g,3g> plus tail, still lacking g.
The subsequent g-pass and any completion keep all original fees.

For a concrete executable construction, acquire companions h2,...,hk
by the ordinary true-parent recursive compiler, then execute MD7.
This proves the deferred order is feasible, including finite tail
cases; it does NOT give a small companion acquisition. Indeed this
particular construction's first h2 acquisition is a pure-smooth sorter
on its longest h2-runner. It already requires every h2*s<N with s smooth,
and costs Omega(N log^2(N/h2))=Omega(Nk^2) at DM's N=3*4^k+1. The same
seed bottleneck has merely moved to that first companion in this compiler.

The constructive consequence is therefore precise: in a different
successful joint acquisition of all companions, the remaining seed
orders would cost only O(N). Cheap seed-first acquisition is not logically
necessary. The unresolved expense is obtaining C_k itself while sharing
parents, with all actual W/C/scans paid. No o(Nlog^2N) prefix is proved.

Independent verifier verify_root_companion_seed_ray.py checks the fixed
MD6 arithmetic certificate, all four positive identities, and seed-ray
membership at k4,...,8. It constructs the actual companion-only matching
prefix, verifies its EXACT closure and absence of2g/3g, then executes
MD7 and checks all real parents and final S. Four ordinary complete
histories at k4,5 execute the full acquisition, deferred seed, g and
sorting completion with W/C/B/R. All pass; larger cases are arithmetic
schedule/closure checks, not claimed literal array executions.

## MD6. Late companions form genuine ternary gluings, starting exactly at level9

Write h_l(k)=4^l3^(k-l)-3^k and C_k=<h_2(k),...,h_k(k)>.
The construction route and root independently checked the following
positive representation threshold:

    3h_j(k) in <h_2(k),...,h_(j-1)(k)>
        if and only if j>=9, for2<=j<=k.           (MD8)

Unlike the OLD SC triple-parent identities, this statement uses NO
seed2g or3g. The elementary geometric sum is

    3h_j(k)=sum_(l=2)^(j-1) h_l(k)+(3j+1)g/3.    (MD9)

For j9,...,15 the last term has the following explicit coefficients on
(h2,h3,h4,h5). The normalized weights on these four companions are
(189,333,525,781) after multiplying by243/g:

| j | coefficients for (3j+1)g/3 |
|---:|:---|
|9|(12,0,0,0)|
|10|(8,3,0,0)|
|11|(4,6,0,0)|
|12|(0,9,0,0)|
|13|(0,5,3,0)|
|14|(0,1,6,0)|
|15|(0,1,2,3)|

Each row is the exact integer equality with81(3j+1). Raising j by7
adds7g=9h2 to that remainder, so adding9 to the first coefficient
proves every later case. All these companions occur strictly before j.
For j2,...,8, factor out3^(k-j) and set k=j. Exact nonnegative closure
of the finitely many earlier generators up to3(4^j-3^j) excludes this
target. The verifier exhausts these seven finite instances; the largest
cutoff is176925. This proves the negative direction of MD8 independently
of k. It is a finite base certificate after an exact scaling reduction.

Now let r_k=4^k-3^k. The generator identity holds at every k>=3:

    C_k=3 C_(k-1)+r_k N_0.                         (MD10)

For k>=9, MD8 divided by3 shows r_k belongs to C_(k-1). Also r_k=1
modulo3. Thus every such step is a GENUINE gluing satisfying exactly
UP21's hypotheses, not just a formal decomposition into generators.
For k3,...,8 the required membership fails, so that theorem cannot be
silently applied starting from C2. The tower must retain the real base C8.

The positive representations are explicit and depend only on integer k.
They certify that, after a real acquisition of3 C_(k-1), the triple parent
3r_k is already held. A descending dyadic acquisition of r_k then has
true parents, ending at the exact next C_k. No key-dependent choice,
reranking or independent entry installation is used. Every double helper
and every scan still has to be paid; MD10 does not make this a one-pass
operation. The actual local array length grows relative to its canonical
parameter when descending the recursive3-runner decomposition.

This identifies a concrete place to attempt shared acquisition: adjacent
layers can supply their late triple parents without any seed. It does
not prove that the remaining doubles can be obtained in O(1) passes per
layer, or that a sequential gluing strategy has subquadratic-log scans.
Nor does the existence of a gluing representation identify a common
worst-case input for all acquisition stages. The static gluing-source
price theorems have different quantifiers and cannot be added for free.

The SAME verify_root_companion_seed_ray.py now checks all seven base
coefficient identities, all seven early exclusions, and eight exact
gluing representation instances k9,10,11,12,16,32,64,128. Large k uses
integer identities only, not arrays or asymptotic inference. The original
seed-ray and four complete ordinary history checks remain PASS.

## MD7. A positive-representation cut for arbitrary cross-layer bootstrap

Fix2<=j<k. Any positive y divisible by3^(k-j) with

    y<3h_(j+1)=4h_j+g                              (MD10)

has NO representation in C_k using a companion h_l with l>j. This
statement concerns ALL positive representations, not just a chosen
descending word or a compiler. It also holds in the larger target S
that includes2g,3g, since these extra generators have higher3-valuation.

Suppose a representation uses a higher index, and take its largest such
index l. Every other companion in the representation, y, and both seed
generators have strictly higher3-adic valuation than h_l, whose exact
valuation is k-l. Reduction after division by3^(k-l) forces its coefficient
to be a positive multiple of3. Its contribution is then at least3h_l,
which is at least3h_(j+1)>y. Positivity gives the contradiction.

In particular NONE of the four ray values h_j,2h_j,3h_j,4h_j can use a
higher-index companion in ANY representation. Thus completing h_k early
does not directly supply one of these lower layer's ray-parent orders
through a positive sum containing h_k. Such assistance must first act
through a different acquired helper and its more distant parents.

This has a precise interpretation for a real arbitrary matching prefix
whose final closure is exactly C_k (or S). Every requested helper is in
that final semigroup, by held-order preservation. If an actual held
y<N satisfying MD10 is represented as a sum of earlier requested gaps,
expand each requested gap into the primitive target generators. The
resulting representation cannot contain any index>j. Since all terms
are nonnegative, EACH actually used requested summand has a representation
using only companions of index<=j (and the seeds when working in S).
So the entire immediate positive-sum certificate for that low parent is
confined to the lower-index subsemigroup, even if the chronological word
has already executed many higher-index requests.

The numerical cutoff is exact for this representation statement:
3h_(j+1) itself is divisible by3^(k-j) and is represented by three copies
of h_(j+1). For a mixed helper a appearing in a representation of4h_j,
we know a<=4h_j and a belongs to the lower-index subsemigroup. Its parents
2a,3a can nevertheless exceed4h_j+g and use higher-index companions.
This is the specific boundary across which genuine bootstrap remains
possible. MD10 does NOT make4h_j an explicit mandatory request, does not
forbid high-index requests earlier in time, and does not yield an
Omega(Nlog^2N) acquisition lower. OLD MD3's omission construction remains
valid; its helpers are a=h_j+h_(j-1), b=3h_j-h_(j-1), both lower-index
positive combinations in S.

The updated existing verifier independently enumerates positive-sum
membership and tests whether ANY representation can use a higher-index
companion, for every divisible y below the cutoff at small k. It checks
the sharp boundary and the four ray-parent corollaries, while retaining
the existing real omitted4h_j words. This tests the dependency cut's
actual scope rather than imposing a forbidden doubling tower.

## MD9. The missing eighth multiple obstructs a one-helper bootstrap

Write D_(k,j)=<h_l:2<=l<=k,l!=j>, with NO vacuous tail and no seed
generators. For every2<=j<=k,

    8h_j notin D_(k,j).                              (MD14)

This extends the previously used missing h_j,2h_j representations in a
way relevant to mixed-helper parents. It is not a mandatory8h_j request
theorem, and it is specific to companion-only acquisition.

Proof. If a representation of8h_j uses an index l>=j+4, take the largest
such index. Its coefficient is a positive multiple of3 by the same3-adic
argument as MD7. Since h_(j+4)>(4/3)^4 h_j, its contribution exceeds8h_j.
Thus the only permitted higher companions are h_(j+1),h_(j+2),h_(j+3),
with coefficients a,b,c; nonexistent indices have coefficient zero.
All lower companions are divisible by3^(k-j+1).

Put u=3^(k-j). Multiply the alleged equality by27/u and reduce modulo81.
Every lower-companion contribution is divisible by81. With

    L=36a+48b+64c, T=a+b+c,

the residual lower-companion contribution is

    (216-L)4^j+27(T-8)3^j.                          (MD15)

The congruence says L=216 modulo81; also L is divisible by4. Therefore
L=216+324z for an integer z>=0. If L=216, the only nonnegative solutions
are(a,b,c)=(6,0,0),(2,3,0). Their totals T are6 and5, so MD15 is negative.
If L>=540, then T<=L/36. Since j>=2 and(4/3)^j>=16/9, MD15 divided by
3^j is at most

    (216-L)*16/9+27(L/36-8)=168-37L/36<0.

Both cases contradict the nonnegative lower-companion remainder. This
proves MD14 for all k,j, with no finite-size extrapolation.

### Actual acquisition consequence

Suppose a real matching prefix has closure contained in D_(k,j) plus the
tail at N, where N>8h_j. It may already have acquired ALL other companions
and any helpers built from them. ONE further active matching request a
cannot make4h_j held. Indeed2a was held before that request. Since adding
a fundamental gap changes a semigroup S to S union(a+S), a newly acquired
4h_j would have form a+s with s in the earlier S. Then

    8h_j=2a+2s

would already lie in the earlier S. Because8h_j<N, tail-vacuity cannot
explain this membership, contradicting MD14. The conclusion applies even
if a itself contains h_j in its representation and its larger parents
use higher-index companions.

Thus after any initial prefix consisting solely of helpers from the
other-companion semigroup, at least TWO further active acquisitions are
needed before4h_j becomes held. Subsequent first2h_j and firsth_j requests
remain mandatory by MD1--2. This is a real lower bound on the shortest
mixed-helper dependency segment; it does not sum such segments for
different j, because one request may assist several targets.

The next power does not share this universal missing-multiple property.
For every k>=5 there is the exact positive identity

    16h_4=25h_2+4h_3+3h_5.                         (MD16)

So16h_4 IS supplied by the other companions. This explicit boundary
prevents promoting MD14 into a compulsory infinite doubling tower or
into an unproved quadratic-log acquisition lower. It also leaves open
two-or-more-helper bootstrap sequences with shared costs across layers.

The existing independent verifier checks missing8h_j against unrestricted
positive-sum membership of ALL other companions, the finite coefficient
cases behind MD15, the identity MD16, and the one-helper implication on
actual states. It retains earlier omitted4h_j words as a scope regression.

## MD10. Interior other-companion rays stabilize; four passes suffice conditionally

For every9<=j<k, with D_(k,j) as in MD9, the EXACT infinite ray is

    {t>=0:t h_j in D_(k,j)}=<3,7,11>.                (MD17)

This has conductor9 and holes1,2,4,5,8. Thus this conditional ray's
non-3 thresholds do NOT grow with j or with k-j. The minimum held
multiplier congruent to1 modulo3 is7, and the minimum congruent to2 is11.
This is a negative conclusion for a proposed growing-ray-threshold lower,
and a precise small dependency gadget; it does not acquire the other
companions for free.

For inclusion, MD6's seed-free late triple relation supplies3h_j from
strictly lower companions when j>=9. Two local positive identities give

    7h_j=3h_(j+1)+4h_(j-1),
    11h_j=6h_(j+1)+h_(j-1)+4h_(j-2).                (MD18)

These follow by substituting h_l=4^l3^(k-l)-3^k and hold for all their
defined indices. Hence3,7,11 belong to the ray. They generate every
integer>=9, since9,10,11 are held and addition of3 extends the tail.
Among smaller positive integers,3,6,7 are held. MD14 excludes8. If1,2 or4
were held, a positive multiple would give8; if5 were held, adding the
already held3 would give8. These exclusions prove the exact equality.

Suppose an actual matching prefix has acquired exactly D_(k,j) plus the
real tail, and N>8h_j. The four requests

    8h_j,4h_j,2h_j,h_j                               (MD19)

are legal and universally matching. Their parents are respectively
(16h_j,24h_j), (8h_j,12h_j), (4h_j,6h_j), (2h_j,3h_j), all supplied by
MD17, preceding requests, or actual vacuity. Their exact scan bill is
4N-15h_j. They acquire C_k exactly, without introducing a gap outside it.

The minimum number of ACTIVE requests for this conditional acquisition
is exactly four. MD9 requires at least two active requests before4h_j
can become held from the other-companion entry. The first2h_j and firsth_j
are explicit mandatory requests by MD1--2, and must follow that event.
MD19 attains four. This is an exact PASS-COUNT statement, not a proof
that4N-15h_j is the minimum scan bill among all four-pass alternatives.

The high endpoint differs sharply: for j=k>=9, all other companions are
divisible by3 while h_k is coprime to3. MD6 supplies3h_k, so its exact ray
is3*{0,1,2,...}; no multiplier congruent to1 or2 is available without a
new acquisition. For interior j, MD18 relies on a higher companion as
well as lower ones. All interiors cannot simultaneously treat each other's
orders as free. Therefore MD19 is a genuine cyclic-bootstrap component,
not a complete joint schedule or a sum of independent four-pass costs.

A real, possibly expensive prefix for its entry is supplied by the usual
matching compiler applied to every companion except h_j. Every helper
stays in D_(k,j), and the endpoint closure is exact. The ensuing four-pass
gadget therefore has an honest paid-prefix interpretation. Constructing
all such prerequisites together more cheaply remains the open issue.

The updated audit checks the exact ray against full positive-sum membership
at interior j, both identities and the endpoint residue obstruction. It
constructs genuinely paid other-companion prefixes and verifies every
parent of MD19 with exact closure. These large cases are arithmetic
schedule/closure checks, not claimed ordinary-array executions.

## MD8. Exact arithmetic membership through the real C8 base

The genuine late gluing in MD6 gives an exact normal form usable without
allocating an array of exponential length. For k>=9 put r=4^k-3^k and
write any integer x uniquely as

    x=3v+u r,  u in {0,1,2},  u=x mod3.

Then x belongs to C_k if and only if v belongs to C_(k-1). For the
nontrivial direction, any representation x=3w+a r has a=u+3t with t>=0;
since r belongs to C_(k-1), v=w+t r belongs to that same semigroup.
The converse is immediate. Negative v is rejected, not replaced by a
finite-tail convention. Repeating this step ends at the ACTUAL C8 base.

For that base, m=h2(8)=5103. The Apéry table A[s] is the minimum
representable integer in residue s modulo m. Dijkstra on the m residue
vertices with the seven positive companion generators computes this
finite table exactly. The generators have gcd1, so every residue is
reachable; x belongs to C8 exactly when x>=A[x mod m]. Bases C3,...,C7
use the same construction, while C2=<7> is handled by divisibility.

The implementation scratch_root_companion_membership.py exposes contains
for the infinite semigroup and held for the explicit actual-length tail.
A query at k>=9 uses k-8 big-integer reduction steps and a fixed C8 table,
not an O(4^k) closure bitmap. This is a membership algorithm only. Its
arithmetic operations are not claimed to have unit bit cost, and a
membership certificate does not acquire an order in a sorting history.

The same normal form gives the exact Frobenius recurrence

    F_k=3F_(k-1)+2(4^k-3^k),   k>=9.

Indeed, a missing x has v<=F_(k-1), so x<=3F_(k-1)+2r; equality is
missing by the u=2 normal form. The actual base table gives F8=410402.
Solving the recurrence yields, for every k>=8,

    F_k=8*4^k-(13122k+8910)*3^(k-8).

The conductor is F_k+1. In particular these infinite conductors must not
be confused with the finite sorting length N=3*4^k+1, or with the much
smaller conductor14 on the special g-ray proved in MD5.

The existing seed-ray verifier compares the oracle to INDEPENDENT
positive-sum bitset closure at k2,...,10, densely at k<=6 and on strided,
generator, ray, and conductor-boundary samples at larger k. It performs
238022 membership comparisons. Every tested Frobenius integer is absent,
and the following full multiplicity-length interval is held. Additional
k16,32,64,128,256 checks use big-integer arithmetic for all generators,
the known seed-ray holes and members, and conductor boundaries. These
checks retain the earlier literal complete sorting histories; they do
not substitute static membership for the still-open joint acquisition
expense.

## MD11. A missing block of companion layers has an exact dyadic threshold

Fix j>=9,w>=1,j+w<=k. Let

    E=<h_l:2<=l<j OR j+w<=l<=k>, h=h_j.

This is the entry with a width-w consecutive block of companions absent,
while both lower and upper groups have been acquired. It does not assume
that the entry can be acquired cheaply. Its EXACT first dyadic multiple is

    2^d h notin E for0<=d<=2w+1,
    2^(2w+2)h in E.                                (MD19)

In particular the number of absent layers has a real linear dependency
cost, not a constant four-pass price independent of front separation.

For the exclusion let t=2*4^w. Suppose th is represented in E. Split the
representation into lower-index terms U and upper-index terms H. Every
term of U is divisible by3^(k-j+1), while th has exact valuation k-j,
so H is nonempty. Write a_l=4^l3^(k-l), g=3^k, and

    H=sum_(l>=j+w)c_l(a_l-g)=A-Cg,
    A=sum c_l a_l, C=sum c_l.

Since U and Cg have3-valuation at least k-j+1, A is divisible by3^(k-j).
Every term of A is divisible by4^(j+w). Therefore

    A=z 4^(j+w)3^(k-j), z a positive integer.

Reduction modulo3 after division by3^(k-j) gives z=2 modulo3, hence z>=2.
For every l>=j+w, the ratio h_l/a_l=1-(3/4)^l is at least its value at
j+w. Positivity now gives

    H>=z3^w h_(j+w)>z4^w h_j>=2*4^w h_j=th,

contradicting U+H=th. Smaller dyadic multiples are also absent, since
doubling any of them would yield the excluded th.

For the upper, MD6 gives3h in the lower-companion semigroup because j>=9.
The following exact positive identity uses one lower and one upper order:

    (4^(w+1)-3^(w+1))h
       =3^w h_(j+w)+4(4^w-3^w)h_(j-1).             (MD20)

Its coefficients are positive. Adding the already held3^(w+1)h yields
4^(w+1)h=2^(2w+2)h in E, proving MD19 for all parameters.

Assume the real length satisfies N>2^(2w+1)h, so the missing multiples
remain nonvacuous. Then the fixed binary word

    2^(2w+1)h, 2^(2w)h,...,2h,h                     (MD21)

is genuinely matching from this entry. Its initial double is supplied by
MD20, subsequent doubles are earlier requests, and every triple is a
multiple of the genuinely held3h. All requested gaps are legal. It acquires
h-order at exact scan price

    (2w+2)N-(4^(w+1)-1)h.                           (MD22)

Moreover no arbitrary matching helper word can acquire h in fewer than
2w+2 active steps: one fundamental acquisition S->T obeys2T subset S,
so after D such acquisitions h held implies2^D h was held at entry.
MD19 excludes D<=2w+1. This argument allows helpers of different cores
and valuations, not merely multiples of h. The corresponding stronger
scan lower follows by tracking the distinct first-acquisition times of
h,2h,...,2^(2w+1)h; it is recorded separately in SC8 of
scratch-root-oct28-shared-companion-acquisition.md. Combined with MD21,
that result makes MD22 the exact matching scan optimum for acquiring h
from this specified entry.

The finite-tail version needs no large-N restriction. Let D be the smallest
nonnegative d for which either d>=2w+2 or2^d h>=N. The real entry E plus
tail first holds exactly2^D h. Applying SC8 gives exact optimum
D N-(2^D-1)h, attained by2^(D-1)h,...,h; D=0 gives an empty acquisition.
This accounts for all finite tail regimes without treating a vacuous
parent as a genuinely acquired infinite order.

This is a conditional two-front result. Acquiring E has its own real
cost; the missing block's other w-1 companions have not automatically
been acquired by reaching h. Helpers used to cross one block may also
help another, so these conditional bounds cannot be summed over blocks
without a separate nonoverlap or amortization proof. No cheap complete
joint C_k acquisition is inferred.

The independent audit checks the exclusion against full positive-sum
membership for bounded instances, validates MD20 exactly, constructs the
paid entry prefix and every parent of MD21, and checks large-parameter
identities with integer arithmetic. Large cases are not ordinary-array
executions. The all-size threshold follows from the divisibility and
positivity proof, not from finite membership trends.

## MD12. One paid matching request can own linearly many first-arrival charges

The proposed global charge must handle substantial simultaneous acquisition,
even within the exact companion target C_k. For every k>=10 use the actual
N=3*4^k+1, put r=h_2, and define

    a_j=4h_j-r, 9<=j<=k-1,
    T=<2r,3r,a_9,...,a_(k-1)> union[N,infinity).      (MD23)

Then T is a subsemigroup of C_k plus tail, r is missing with both parents
held, and EVERY one of the k-9 distinct targets4h_j is missing from T.
The SINGLE genuine matching request r acquires all these targets at once:

    4h_j=r+a_j in T+<r>.                           (MD24)

All targets are below N:4h_(k-1)<3*4^k<N. Thus these are new real orders,
not vacuous endpoints. Their3-adic valuations k-j are all distinct.

For T subset C_k, reuse the already proved seed-free identity from MD6:

    3h_j=sum_(l=2)^(j-1)h_l+(3j+1)g/3.

Its final term belongs to<h_2,...,h_5> for every j>=9 by the seven fixed
coefficient certificates and the positive period increment. Consequently

    a_j=h_j+sum_(l=3)^(j-1)h_l+(3j+1)g/3

is genuinely in C_k. All primitive generators of T exceed r, so r is
missing. Its parents2r and3r were included explicitly.

To prove4h_j is missing, note that a_l has exact3-valuation k-l for l>=9.
If a representation uses some l>j, take its largest index. Its coefficient
must be a positive multiple of3, but

    3a_l>=3a_(j+1)>4h_j,

contradicting positivity. Excluding higher indices, every other available
generator, including2r,3r, has3-valuation greater than k-j. The coefficient
of a_j must be1 modulo3. Since2a_j>4h_j it must equal1, leaving exactly r
to be represented by T, which is impossible. This proves the asserted
simultaneous missing orders for all k, not just a finite sample.

### The prefix is real, and the consequence is a charging obstruction

Acquire the target list2r,3r,a_9,...,a_(k-1) by the established true-parent
recursive compiler, skipping only held requests. Every helper is a positive
multiple of a target in T, and the final closure is EXACTLY T. Hence none
of the4h_j targets was accidentally obtained earlier. This is a fixed,
universally matching actual prefix; its scans and comparisons are paid.
Execute r next. It is the first acquisition time of ALL these dyadic
targets simultaneously, at the single physical scan price N-r.

For a complete exact-C_k acquisition one may then compile the remaining
companions; all helpers remain in C_k and every companion is eventually
held. The deferred seed and actual sorting completion may also be appended
as in MD5. These completions are real and paid, but no small total bound
is claimed from them. The elementary compiler bound for this explicit
prefix is O(Nk^3), and the first2r acquisition by itself already has
Omega(Nk^2) scans at the stated N. This construction is not a better
sorting algorithm.

Its rigorous negative implication is narrower and directly relevant to
joint acquisition: a single actual request can be the first-arrival owner
of Omega(k) DISTINCT dyadic companion targets, including targets in
different3-adic layers. Therefore summing SC8-style target chains over j
and assuming constant per-request overlap is invalid. The restriction to
exact-C_k prefixes, or to companion-contained helpers, does not repair it.
A successful global lower must charge the acquisition of the a_j mixture
orders as well, or prove a different amortized bound on overlap. This
example does not refute an Omega(Nk^2) global acquisition lower.

The independent audit constructs exact T prefixes, verifies every true
parent and every simultaneous first arrival, and completes to C_k. Large
k examples are labelled arithmetic-only. Smaller analogous mixed-helper
entries are executed on ordinary inputs to check the same paid-history
mechanism; they are not substituted for the analytic all-k proof.

## MD13. Exact low-base ray from two upper anchors, with the entry paid

Consider the concrete upper-anchor strategy: genuinely acquire h_J,h_(J+1)
before attempting h_2, where3<=J<k. This section computes its exact
infinite ray and gives a real full-prefix implementation. It does not
assume the anchors are free or infer a scan lower from a conductor alone.

Divide the physical gaps by d=3^(k-J-1). In these units the two anchors
and the low target h_2 are respectively

    A=3(4^J-3^J), B=4^(J+1)-3^(J+1), H=7*3^(J-1).

Here gcd(A,B)=1: B=4(A/3)+3^J, A/3 is coprime to3, and B is coprime
to3. Every nonnegative target integer v belongs to<A,B> exactly when

    B*((v*B^(-1)) mod A)<=v.                         (MD25)

The residue gives the least nonnegative coefficient of B; subtracting
that term leaves a multiple of A, whose coefficient must be nonnegative.
Thus the exact h_2-ray is

    Q_J={t>=0:B*((tH*B^(-1)) mod A)<=tH}.            (MD26)

The test uses only integer arithmetic and is independent of k. For actual
arrays, t*h_2>=N is separately vacuous; that condition is not included in
this infinite ray.

Put G=gcd(A,H), P=A/G. Since A/3 is coprime to3, G is3 or21. As t runs
through residues modulo P, its canonical coefficient of B runs exactly
through0,G,...,A-G. For each residue r in[0,P), let y_r be that coefficient
and define

    z_r=max(0,ceil((B*y_r-H*r)/(H*P))).

The ray members in this class are exactly r+Pz for integers z>=z_r.
Therefore its conductor c_J has the exact finite formula

    c_J=1+max_{r:z_r>0}[r+P(z_r-1)].                 (MD27)

The maximum is over finitely many actual residue classes; no extrapolation
is used. The formula can return0 if the set is empty, although that case
does not arise for J>=3 here.

In particular the class with y_r=A-G has a missing member within P of
the real threshold B(A-G)/H. The two-generator Frobenius bound supplies
the opposite inequality, giving

    B(A-G)/H-P-1 <= c_J
       <= ceil((A-1)(B-1)/H).                       (MD28)

Both estimates are uniform in J. Since G is bounded, H/B=O((3/4)^J),
and A,B=Theta(4^J), the exact ray conductor satisfies

    c_J=(AB/H)[1+O((3/4)^J)]
       =Theta((16/3)^J).                            (MD29)

This supplies a genuine growing arithmetic threshold for upper anchors
trying to acquire the low base; unlike MD10's all-other-companion entry,
two upper anchors do not give a constant-conductor h_2 ray.

### Executable prefix and its precise limitation

One concrete fixed word first acquires h_(J+1),h_J using the true-parent
compiler, then acquires h_2,...,h_8 that exist at the chosen k, then all
remaining companions. Every helper is a positive smooth multiple of one
of these primitive targets, and hence stays in C_k. At every step the
real double/triple parents are acquired before the request. The final
prefix closure is EXACTLY C_k, so MD5's deferred seeds and an actual
sorting completion may follow with their fees retained.

For conditional h_2 acquisition, MD26 permits the old missing-smooth-hole
completion using only multipliers below min(c_J,ceil(N/h_2)); it gives
O(N[1+log min(c_J,N/h_2)]^2) scans. This is a valid upper certificate,
not a lower on the best helper word. The exact word described above is
also checked with semigroup-aware skips, allowing the anchors to help.

That particular first-target compiler architecture still pays the old
quadratic-log order. Its first h_(J+1) acquisition is pure smooth on the
longest h_(J+1)-runner, costing Omega(N(k-J-1)^2) scans away from constant
endpoints. When it subsequently acquires h_2, both anchors are at least
h_J; below h_J they are vacuous. Restricting the new h_2-multiple requests
to that region forces the scaled pure-smooth support below h_J, and costs
Omega(N(J-2)^2). These are disjoint actual chronological pieces. For
canonical N=3*4^k+1 their sum is Omega(Nk^2), uniformly in the chosen J.
Finite improvements in the number or locations of helpers do not change
this conclusion for this compiler order. A shared mixed-helper construction
before h_2 acquisition is still not excluded.

The updated audit checks MD25 against independent positive-sum membership,
MD27 against literal ray enumeration at small J and its exact upper/lower
bounds at larger J, and saves complete paid upper-anchor words with phase
scan bills and exact C_k endpoints. Ordinary histories at manageable sizes
include both acquisition and the deferred-seed sorting completion.

## MD14. Immediate ray-gain greed cannot start a mixed bootstrap

The full-ready-set experiment led to an exact policy limitation. Fix an
initial target h, and suppose every currently held positive distance<N
is a multiple of h. This includes the original vacuous entry. For a
universally matching request a, the exact closure update is

    T=S union(a+S).

If a is NOT a multiple of h, no new multiple of h below N can appear:
an equality y=a+s with y divisible by h and s in S below N would force
a divisible by h. Thus every off-ray request has ZERO immediate gain
for ANY statistic depending only on the held h-ray.

If h is still missing, let y be the LARGEST missing multiple of h below N.
Both2y and3y are held (larger ray distances) or vacuous, so y itself is
a legal matching request. For companion acquisition, when h is one of
the final primitive targets, y also belongs to the final allowed C_k.
Executing y immediately fills that largest hole and improves both the
ray conductor and its hole count. It also strictly decreases any positive
weighted sum of missing ray orders.

Consequently any deterministic greedy policy that ALWAYS prefers positive
immediate h-ray progress to zero progress remains confined to multiples
of h until h is held. Dividing the positive gain by the positive real
scan price N-a does not alter this conclusion. This is an induction on
actual matching prefixes, and it holds even when the candidate set is
EVERY eligible member of C_k. It is not a finite-search failure and does
not require a bounded-coefficient helper restriction.

The theorem explains why optimizing immediate h_2-ray conductor cannot
discover an off-ray bootstrap. A successful search must give explicit
credit to some real prerequisite request with zero immediate ray gain,
for example by a paid lookahead. This is a limitation of the stated
greedy objectives, not of all fixed words or of mixed positive sums.

### Executed full-ready-set words and complete cost comparison

`scratch_constructive_companion_ray_greedy.py` enumerates ALL C_k members
below the actual N and admits a candidate only when its two parents are
already truly held. Its fixed policies optimize immediate ray hole count,
ray conductor, total new orders per scan, or the decrease of a fully paid
conditional Pratt completion. The last policy can switch to the next
missing primitive target after each target is acquired. The generator
records the whole actual word, every ready-set size, first h_2 acquisition
and exact prefix scans. It reports feasible upper bounds only.

At k4,5,6 (N769,3073,12289), the conductor/hole policies perform only
h_2-multiple requests until h_2 is held, exactly as proved above. The
policy using paid completion credit and then switching primitive targets
produces the following complete, independently verified bills:

| k | scans through first h_2 | exact C_k prefix scans | completed sorting scans | Pratt sorting scans |
|---:|---:|---:|---:|---:|
|4|3317|6712|25195|22013|
|5|16128|38225|144220|128567|
|6|78097|210090|788108|706621|

In these selected words every request is a multiple of SOME primitive
companion; no genuinely mixed request is chosen. The first-h_2 price
equals the scaled Pratt acquisition price in every row. The deferred
seed and sorting completion are fully included in the completed bills,
which are worse than Pratt at these sizes. No asymptotic or optimality
conclusion is inferred from the table.

`verify_constructive_companion_ray_greedy.py` imports neither the generator
nor its closure implementation. It reconstructs positive-sum closure using
independent set arithmetic, checks every candidate's real parents, exact
C_k endpoint, first-h_2 time and scan bill for all15 saved words, and then
executes four complete ordinary original histories for the selected
policies at k4,5. Both the exact scan bills and actual W/C/B/R are retained.
The finite discovery therefore leaves reviewable executed candidates;
the all-size conclusion of this section is the ray-gain policy limitation.

## MD15. Two-step off-ray lookahead has a cheaper direct ray replacement

Fix an ODD target h>1 and a real entry S whose every positive held
distance below N is divisible by h. The vacuous tail is included in S.
Consider two active universally matching requests a,b, where the first
a is not divisible by h. The following is an exact finite-tail statement:
any new h-ray orders produced by the pair can be obtained by ONE request
already matching at S, with strictly smaller scans.

First, a>=N/2. Otherwise2a<N would be held at S and hence divisible by h;
because h is odd, this forces h|a, a contradiction. The true closure after
a is T=S union(a+S), and its h-ray has not changed, by MD14.

If b is divisible by h, its two parents are ray distances. They therefore
already belonged to S (or were vacuous), so b was ready before a. The
direct b-pass from S has exactly the same final held h-ray as the pair,
and saves N-a scans. This statement concerns held orders, not array-map
equality or pointwise moves.

Otherwise both a,b are off-ray. Their full closure update is

    U=S union(a+S) union(b+S) union(a+b+S).

Only the last term can add an h-ray distance. A genuine gain thus requires
c=a+b<N and h|c. In particular b<N/2. The matching double parent2b<N
cannot belong to S, since h odd and h does not divide b. It must instead
have form2b=a+s, s in S. Reduction modulo h gives a=2b mod h, and h|a+b
then implies h|3b. Therefore3 divides h; if h is coprime to6, two active
off-ray steps cannot improve its ray at all.

The same equation implies b>=a/2, and hence

    3N/4<=c=a+b<N.                                  (MD30)

Both2c and3c are vacuous, so c was a genuine ready request at the original
entry. Its direct closure S union(c+S) has EXACTLY the same h-ray as U.
The actual scan bills compare as

    B_(a,b)=2N-c, B_c=N-c,
    B_(a,b)-B_c=N, B_(a,b)>=5B_c.                    (MD31)

If the allowed gaps are the full final C_k and h=h_2, c belongs to C_k
because a,b do; no outside-support request is introduced. All assumptions
apply because h_2=7*3^(k-2) is odd. Thus a two-step policy scored ONLY
by resulting h_2-ray orders (or a conditional multiple-of-h_2 completion
price) and real scans cannot prefer this off-ray pair to its direct ray
replacement. It must credit prerequisites useful after the second step
or to other target rays if it is to choose mixed acquisition.

The additional off-ray orders produced by the pair may still be useful
later. MD31 does NOT justify deleting the pair inside an arbitrary full
word, whose subsequent parents might depend on those orders; nor does it
compare actual arrays or successful moves. Its scope is precisely the
two-step ray-only lookahead objective and its complete immediate price.

For an actual small example take N16, h3 and the paid prefix(12,6), whose
held finite set is{0,6,12}. The pair(8,7) is genuinely matching and newly
holds the ray distance15. Direct15 was already matching and gives exactly
the same held3-ray. The pair costs17 scans, while direct15 costs1. The
prefix is included identically in either complete immediate bill. This
example illustrates the permitted finite-vacuity mechanism rather than
claiming two-step gain is impossible in all cases.

The independent existing greedy-word verifier exhausts1914 finite
pure-odd-ray semigroups and293531 legal ordered pairs at N4..40 within
its stated enumeration bound. It finds31 genuine two-off-ray gains and
checks the direct replacement, localization, divisibility and exact prices
for every one. Its prior15 full companion-prefix checks and four complete
ordinary sorting histories still pass. The analytic proof above supplies
the all-N conclusion; the finite examples expose the tail exception that
would be lost by assuming every parent lies in range.

## MD16. Executed multi-target two-step prepayment search and its score boundary

The next experiment allows zero-immediate-gain mixed requests and scores
the ACTUAL one- or two-request block by all primitive targets together.
For each current closure S and primitive h_j, R_j(S) is the exact scan
bill of the legal descending missing-smooth-multiple completion of that
ONE target from S. It is computed by actually updating its diagnostic
closure and checking every parent, not by assigning independent hole
prices. The selection objective is

    F(S)-F(U)-sum_(g in chosen block)(N-g),

where F is either sum_j R_j or max_j R_j, and U is the closure after the
candidate block. ALL members of C_k below N are considered, and each
second request is tested for true readiness AFTER the first. A first
request with zero immediate target benefit is permitted. The aggregate
credit is a search heuristic only: separate diagnostic target completions
can count overlapping work, so no upper bound for a combined completion
or optimality certificate is inferred from F.

`scratch_constructive_companion_ray_greedy.py --joint2` records every
chosen request, exact before/after closure, per-target residual bills,
targets whose diagnostic bills decreased, and the actual paid scan cost.
The completed discoveries were:

| k | aggregation | exact-C prefix passes | prefix scans | mixed requests | completed sorting scans | Pratt scans |
|---:|:---|---:|---:|---:|---:|---:|
|4|SUM|17|6712|0|25195|22013|
|4|MAX|110|25041|90|43524|22013|
|5|SUM|23|38225|0|144220|128567|

SUM changed the chronology of primitive acquisitions but selected no
genuinely mixed requests and improved no simultaneous-target residuals
on these instances. Its actual bills equal earlier feasible prefixes;
they are not a new upper improvement. MAX selected mixed requests, but
the observed mechanism was a plateau:98 chosen blocks had zero reduction
in F and paid19758 scans. When every one/two-step option leaves the maximum
diagnostic residual unchanged, the net objective reduces to choosing the
smallest immediate scan cost. That cannot by itself distinguish useful
prepayment from cheap irrelevant orders. The completed MAX word was
substantially more expensive. These observations diagnose this recorded
run; they are not an all-size lower against lookahead or mixed acquisition.

The k5 MAX run stopped at its40-second resource limit. Its chosen prefix
was checked but is explicitly retained as TIME_LIMIT, with no exact-C
completion or upper bound claimed. Numerical timeouts are not evidence
of infeasibility. The successful rows use no numerical optimizer.

Independent `verify_constructive_companion_joint_lookahead.py` reconstructs
the saved closures using set arithmetic, recomputes every diagnostic
R_j from scratch, verifies all selected one/two-step parent premises,
and checks actual full word costs after deferred seed and sorting cleanup.
It reports178 checked selected requests and six complete ordinary histories.
The partial timed-out prefix remains separate. All recorded comparisons
include initial acquisition and all cleanup scans. The unrestricted main
objective and the cheap joint-C_k acquisition problem remain unresolved.

## MD17. A mixed two-target block is executable, but its complete bill is worse

To test dependency-width credit rather than the previous residual-bill
scores, take k11,j9, u=h9=2182149,v=h10=2968581 and N=40u+1=87285961.
The real specified entry is E=<h2,...,h8,h11> plus the actual tail. The
entry is missing exactly the two primitive targets under investigation;
it is not a free initialization in the full cost comparison below.

This E has the exact representation27*C8+<h11>. Since h11 belongs to C8,
membership reduces to one canonical coefficient modulo27 plus an exact
C8 Apéry test. The bounded discovery considered271 nonheld positive
combinations a*u+b*v<N, retained only requests with genuinely held2g,3g
at each checkpoint, and used a beam of1000 states through depth10.
The score favored smaller maximum first-held dyadic depth of u,v, then
their summed depths, then actual accumulated scans. The summed depths
were a heuristic ranking only, not claimed additive lower bounds.

It found the following valid mixed word:

    2u+18v, u+9v, 8v,8u,4v,4u,2u,2v,u,v.

Every parent is truly held at its actual checkpoint. The first two mixed
requests help reduce the dependency depths of both targets, so this is
a real shared-parent execution, not a merely hypothetical support cover.
Its scan bill is708900526. The legal sequential comparison word

    32u,16u,8u,4u,2u,u,8v,4v,2v,v

costs690855508, which is18045018 LESS. Both words have10 requests and
end with exact C11 closure. The discovery did not find a nine-pass word,
but its bounded beam does not prove nine passes impossible or certify
the comparison word optimal. Changing the beam score to maximum depth
and cost without the summed-depth tie-break stalled at cheap high-gap
requests; that unsuccessful finite branch is not an asymptotic claim.

The independent audit acquires E by actual true-parent compilation of its
primitive generators. Every helper remains in E, all target generators
are executed, and the closure is therefore exact. This shared paid prefix
costs11228504016 scans. It then checks each proposed gadget against an
independent Apéry computation and finite subset-sum update, and appends
the SAME real deferred seed and full descending Pratt sorting cleanup.
The two entire sorting bills are31450171751 and31432126733. All prefixes,
gadgets and completion requests are included. These are exact arithmetic
schedule checks; no87-million-key array execution is claimed.

Discovery and saved candidate:
scratch_constructive_companion_pair_probe.py/.json.
Independent audit and full words/costs:
verify_constructive_companion_pair_probe.py/.json.
The audit verifies20 gadget passes and both complete fixed-word certificates.
This establishes the candidate's executable scope and rejects its cost
advantage. It supplies no new optimality theorem and no growing profitable
construction. Simultaneously reducing dependency depths is insufficient
unless the actual gaps and the shared entry acquisition are also cheaper.

## MD18. Global physical band ordering cannot supply a free shared residue bank

The shared-bank compiler UP32 assumes a genuinely held modulus before it
processes a target's smooth MULTIPLIER bands. Applying a related ordering
globally from the unconstrained entry has a different effect. For DM's
canonical N=3*4^k+1 consider the explicit joint support

    A_k=union_(j=2)^k {h_j*2^a3^b<N:a,b>=0}.

Partition its PHYSICAL GAPS into[2^t,2^(t+1)), process bands from high to
low, and within each band request gaps in increasing order, skipping held
requests. This word is universally matching: every in-range2g or3g lies
in a higher physical band and in the same primitive's smooth cone.
It acquires exact C_k because every helper is a multiple of a companion
and every companion is requested.

Nevertheless NONE of these requests can be skipped. At a current gap x
in[L,2L), every earlier requested positive gap is at least L. Any sum of
two or more earlier gaps is at least2L>x; a one-term representation would
require x already requested, which cannot happen after set deduplication.
The real vacuous tail cannot represent x<N. Thus x remains missing when
visited. Strictly descending physical order also has no implied skips,
and therefore executes exactly the same support at the same scan bill.

In this family the primitive cones are disjoint even before deduplication:

    h_j=3^(k-j)(4^j-3^j),

and the rough cores4^j-3^j are pairwise distinct, odd, and coprime to3.
Two smooth multiples can coincide only if their rough cores coincide.
For2<=j<=floor(k/2), h_j<4^j3^(k-j), so

    N/(2h_j)>(3/2)(4/3)^(k-j).

Each of these Omega(k) primitive cones therefore contains Omega(k^2)
distinct smooth multiples below N/2. All of them execute and each costs
at least N/2 scans. Conversely each cone has O(log^2(N/h_j)+1)=O(k^2)
members, and there are k-1 cones. Consequently this complete joint
acquisition has

    B=Theta(Nk^3)=Theta(Nlog^3 N).                    (MD33)

This is an all-size statement about the explicit global physical-band
architecture, not a growth fit. It is worse than the already proved SC
quadratic-log construction. The failure pinpoints the missing premise:
UP32 uses a small held modulus to make later same-residue helpers inert;
the global high-band sweep has acquired no smaller positive request that
could provide such translations. This does not refute UP32 or a genuinely
interleaved multi-target implementation that pays for a small modulus.

The existing greedy discovery script now has --bands mode and records both
orders' actual words. Its independent verifier checks18 words at k4..12,
984 genuine parent premises, exact support disjointness and the no-skip
inequality2*min(earlier gaps)>current gap. Four ordinary complete executions
at k4 append a paid matching sorting suffix and retain W/C/B/R. Larger
cases are exact schedule/scan checks, not ordinary array executions.
Both orders agree at every tested size, as the proof predicts; the
asymptotic conclusion follows from the analytic lattice counts above.

## MD19. A paid extra first order: parameterized construction and a full-word boundary

This experiment permits the final closure to strictly contain C_k. Start
from an arbitrary original array by requesting a single extra gap q,
1<=q<N. This pass need not be matching. Then acquire every companion and
finally1 using UP32's same-core smooth-multiplier bands: high bands first,
increasing multiplier inside each band, skipping truly held helpers.
The q-order is genuinely obtained by the first pass and is retained.
Every later helper has its actual double/triple parents, and each macro
ends at exactly the closure of its requested target. There is no exact-C_k
restriction: the retained q and all its sums are allowed throughout.

For N=a q+r, 0<=r<q, the first pass has exact worst successful moves AND
exact worst key comparisons

    I_q=r*a(a+1)/2+(q-r)*a(a-1)/2.                  (MD34)

There are r runners of length a+1 and q-r of length a. One insertion
episode has at most its number of earlier runner sites in comparisons
and shifts. Reversing each runner attains both sums simultaneously.
The first scans are exactly B_0=N-q. If B_1 is the actual fixed scan bill
of the compiled matching remainder, then for EVERY original input

    C<=I_q+3B_1/2,
    TOTAL<=2I_q+B_0+3B_1,
    B=B_0+B_1.                                     (MD35)

The first-pass comparison upper is I_q, not I_q+B_0; all failed comparisons
are already included in the episode bound. The script computes B_1 from
the actual generated word, not from a fresh bank at each target.

`scratch_constructive_extra_order_bank.py` implements this all-N/q word
and evaluates its exact certificate for every q at N49,193,769. With
companions included, the best unrestricted q and best nonsmooth q were:

| N | best q | twice certified C upper | best nonsmooth q | its twice C upper | Pratt twice C upper |
|---:|---:|---:|---:|---:|---:|
|49|4|1560|7|1761|1467|
|193|27|11489|11|12778|10434|
|769|81|71535|99|79328|66039|

The Pratt column uses the same universal matching bound3B. These are
certificate comparisons, not measured minimax comparisons. Omitting the
companions and compiling only final1 gives smaller finite certificates
for some smooth q; that is also saved, but supplies no new asymptotic
result and no nonsmooth shared-acquisition mechanism.

### A general actual-cost obstruction for this first-order architecture

There is a stronger all-parameter conclusion, independent of the particular
compiler. On canonical N=3*4^k+1, let h_min=h_2=7*3^(k-2). Consider ANY
fixed sorting word whose first pass is q and whose subsequent NONSMOOTH
gaps are all at least h_min. Later passes may be nonmatching, nonmonotone,
repeated, and arbitrarily numerous. The same-core companion macros and
final smooth completion above belong to this class. Extra held orders are
permitted; exact C_k acquisition is not required.

For every k>=2, h_min^2>=N. Split the choice of q:

* If q<sqrt(N), the reverse original makes the initial pass alone pay
  I_q>=N^2/(2q)-N/2=Omega(N^(3/2)). The inequality follows from the
  runner-length sum of squares. Later passes cannot refund this fee.
* If q>=sqrt(N), every nonsmooth request in the ENTIRE word is at least
  d=min(q,h_min)>=sqrt(N). Apply the OLD guarded smooth-block theorem
  S4--S8 in scratch-root-smooth-only-minimax.md. For the largest m=100*3^ell
  below min(d,floor(N/4)), it constructs ONE ordinary original with
  W>=N ell(ell+3)/16, C=B+W and TOTAL=2B+2W. Since ell=Theta(logN),
  this is Omega(Nlog^2N) actual moves and comparisons on that source.

The branches may use different ordinary inputs, as legitimate worst-case
witnesses for different q-words. No unrelated costs are added between
inputs. Thus every word in this class has worst W,C,TOTAL=Omega(Nlog^2N),
uniformly over q. It is not merely an overestimate of the UP32 bank.

The class also has an O(Nlog^2N) upper: choose the genuinely nonsmooth
q=N-2 (odd and nondivisible by3 at these N), which is matching and costs
only two scans, then execute the OLD paid SC construction and sorting
completion. Its old matching premises remain true after the extra order,
and every rough helper is at least h_min. Therefore the optimal worst
W,C,TOTAL WITHIN THIS BROAD FIRST-ORDER CLASS have order Theta(Nlog^2N).
This upper is supplied by SC, not asserted for every parameter choice or
every implementation of the band compiler.

Consequently a useful small extra order cannot be obtained as one first
direct q-pass while retaining only large companion-core rough helpers
afterward. A genuinely earlier prefix can make a later q-pass cheaper,
or later small rough requests can escape the cutoff hypothesis. Those
possibilities remain outside this obstruction. Standalone unrestricted
scan minimization is not being asserted nontrivial: direct1 alone has
N-1 scans and expensive moves/comparisons.

The independent ordinary audit executes36 complete histories across the
chosen smooth/nonsmooth parameters, literal W/C/B/R, and their upper
certificates. It checks32640 exact first-pass formulas/convexity bounds
and127 integer k regimes for h_min^2>=N and the nonsmooth q=N-2 upper
choice. The large all-word lower is the analytic two-branch proof using
the already established guarded AW theorem, not a finite cost fit.

## MD20. Two real adjacent large passes do not make the later small order free

The next extra-order construction executes the actual direct prefix
(a,a+1), then a direct target q, then the companion/sorting same-core
band macros. All three direct passes may be nonmatching. At each direct
pass h, its incoming actual held semigroup S gives the valid move upper

    U_S(h)=sum_(t=h,2h,...<N; t notin S)(N-t).

The comparison bound used in the executable constructor is
min(I_h,U_S(h)+N-h), with I_h the ordinary all-input runner pair count.
It updates the real S after EVERY pass, so q is charged at the actual
two-generator image<a,a+1> plus tail. All matching helpers and final
sorting scans are then added. No free adjacent-order entry is assumed.
UP17 provides the complementary static comparison-price bridge at this
same two-generator image; it does not erase the prefix fees.

There is an all-parameter ACTUAL worst-case obstruction for the broader
class starting(a,a+1,q),1<=a,q<N, followed by ANY sorting continuation
whose nonsmooth gaps are all at least h_2. Exact C_k closure is unnecessary;
later passes may have arbitrary order, repetitions and capacities. Work
at canonical N=3*4^k+1, so h_2>=sqrt(N). Three cases exhaust the parameters.

1. If a<sqrt(N), the reverse original makes the first a-pass alone pay
   I_a>=N^2/(2a)-N/2=Omega(N^(3/2)).
2. If a>=sqrt(N) but q<N^(1/4), take m=min(a,floor(N/4)). Place a real
   increasing low-rank guard of length m-1, then b=floor((N-m+1)/m)
   decreasing blocks of length m with consecutive increasing rank ranges,
   followed by the sorted largest tail. Both a and a+1 passes have ZERO
   moves: gaps>=m cannot invert across these rank-separated blocks. The
   actual q-pass executes reverse insertion independently inside each
   block, paying at least m^2/(4q) shifts per block when m>=2q. Since
   bm>N/2, its total is at least N m/(8q). For sufficiently large N,
   m>=sqrt(N)/2 and m>=2q, giving Omega(N^(5/4)) real moves. The guard
   prevents global-root termination, so this source also pays C=B+W.
3. If a>=sqrt(N) and q>=N^(1/4), every nonsmooth gap of the entire word
   is at least min(a,q,h_2)>=N^(1/4). The OLD guarded smooth-block theorem
   S4--S8 supplies one ordinary original with whole-word
   W=Omega(Nlog^2N), C=B+W and TOTAL=2B+2W.

In case2, write m=sq+r with0<=r<q. The exact local reverse fee is

    r*s(s+1)/2+(q-r)*s(s-1)/2
       >=m^2/(2q)-m/2>=m^2/(4q).

The branch witnesses are different legitimate worst-input choices; no
fees on different inputs are added. Subsequent passes cannot refund the
already executed prefix and q costs. Therefore the optimal worst moves,
comparisons and TOTAL in this whole class are at least Omega(Nlog^2N).
Taking a=N-2 and q=N-2, then the OLD SC construction, gives the matching
O(Nlog^2N) class upper: the three initial passes cost O(N) (indeed constant
scans here), and all SC parents remain held. Thus the class order is
Theta(Nlog^2N), independently of the two-generator static certificate.

This extends MD19 from a single direct first order to two actually
executed adjacent large orders before the proposed small-q compression.
It does NOT cover a long mixed prefix that already moves keys within the
guarded small blocks, or later small rough helpers below h_2. Such changes
are necessary to escape this particular obstruction; no unrestricted
Shellsort optimality conclusion is asserted.

The existing extra-order builder now implements this three-direct-pass
construction and retains per-pass true-closure certificates. Its audit
checks six complete parameterized words and twelve ordinary histories,
as well as four explicit guarded reverse-block witnesses through N65536.
It verifies zero moves in both actual adjacent prefix passes, the exact
later q fee, root count and the finite scan/move inequality. The large
third-branch lower uses the existing analytic AW cutoff theorem.
