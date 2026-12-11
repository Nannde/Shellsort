# Smooth-only schedules have exact worst-case move order Theta(N log^2 N)

This is a deterministic partial closure of the main objective. It covers
every fixed schedule whose gaps are 2,3-smooth, including arbitrary order,
repetitions and unparented requests. It does not cover schedules containing
rough gaps; any potential O(N log N) deterministic construction must leave
this support class.

Provenance correction: S1--S3 below summarize the already completed AW10--11
result from October19. Their later replay was not a new asymptotic discovery.
S4 below is a guarded cutoff consequence of that result and OLD block
stitching, with all scans and actual comparison termination accounted for.

## S1. Parent-respecting smooth words

For each k>=1, use the explicit periodic integer-lift source R_k from
`scratch-joint-history-oct19-apery-wholeword-obstruction.md`, restricted and
rank-normalized to an ordinary finite array. Its degree layers contain all
gaps 2^a3^b with a+b<=k. For ANY linear extension of the parent relations
2g,3g before g, the actual source trajectory is inherited by parity copies:
every active pass is a perfect matching of density1/2, and the total periodic
fee is exactly

    k(k+3)/4 per physical site.                    (S1)

The induction tracks the actual position map

    P(m)=tq+C+sum_(a<k) e_a w_a,

where each w_a has exact 2-adic valuation a. The first pass in column a
changes w_a from -g to +g; later passes in that column change it from 3g to
g. This proves the same fee for every parent-respecting interleaving, not
just numerical descending order. Finite boundary loss is paid by deleting a
radius equal to the sum of all active gaps; choosing N=100*3^k leaves a
linear bulk, giving Omega(N log^2 N) real successful moves.

## S2. Arbitrary smooth words reduce pointwise to the parent-respecting case

Take any fixed smooth-only sorting word w. Remove its suffix after the first
gap1 and insert all missing smooth gaps before that final1; every inserted
pass acts inside the one gap1 runner and lowers ordinary inversion count.
The resulting endpoint-preserving word has no more moves on any input.
Now replace each request by the actual recursive acquisition 2g,3g,g,
skipping gaps already held. This is the old MR compiler: every active pass
is matching, every original pass boundary is identical, and moves are
pointwise no larger than the original word.

The compiled word explicitly contains every smooth gap below N once and
respects parent precedence. Applying S1 to the same finite R_k input gives

    W(w,R_k) >= W(compiled,R_k) = Omega(N log^2 N).  (S2)

For arbitrary N choose the largest N_k=100*3^k below N, embed the rank-
normalized source in the first N_k sites, and append increasing higher ranks.
The tail is inert and N_k>N/3, so the lower is Omega(N log^2 N) for all
sufficiently large N. Pratt supplies the matching O(N log^2 N) upper.

Therefore

    inf_{smooth-only fixed words} max_x W(w,x)=Theta(N log^2 N). (S3)

The theorem is about successful moves only. It transfers no comparison
upper by pretending C=B+W; all actual scans and terminal comparisons remain
separate costs. It also does not prove that rough gaps improve the order;
it proves that rough gaps are necessary for any improvement.

## S3. Independent finite checks

`python scratch_joint_history_oct19_apery_wholeword.py --max-level 12`
replays the actual lift through period4096. It returns exact moves-per-site
45 at level12, agreeing with k(k+3)/4. The analytic S1--S2 argument is
all-size; the finite replay checks matching prerequisites, inherited output
maps and exact insertion fees.

Source: `scratch-joint-history-oct19-apery-wholeword-obstruction.md`.
The unrestricted deterministic main objective remains active only through
rough-gap schedules and the associated actual-history comparison/scan
accounting.

## S4. Rough gaps confined to large scales cannot remove the small-block lower

Fix ANY sorting word w on N sites, including nonmonotone order, repetitions
and any number of passes. Assume every gap less than an integer d<=N is
2,3-smooth. Equivalently d can be the smallest nonsmooth requested gap,
or N if there is none. This refers to gaps, not the rough cofactor in
their prime factorization. Let

    L=min(d,floor(N/4)),
    k=max{j>=1:100*3^j<=L}, m=100*3^k,              (S4)

when L>=300. The local word retaining exactly requests g<m is smooth-only
and sorts m sites, since it still includes gap1. Use the ONE ordinary
AW source z_m. The prior finite-boundary proof gives, on this same z_m,

    W_(w restricted to g<m)(z_m)>=m k(k+3)/8.       (S5)

Construct a single ordinary N-key input as follows. Place an increasing
low-rank guard of length m-1 first. Then place

    b=floor((N-m+1)/m)

copies of z_m, giving successive blocks disjoint increasing rank intervals,
and finish with the remaining largest keys in increasing order. All of
these are real sites; there is no padding outside the input array.

OLD rank-separated block stitching holds at EVERY actual pass boundary:
no success crosses a block boundary, and each block executes precisely
the original word restricted to gaps smaller than its length. Thus every
rough request, whose gap is at least d>=m, is inert on the entire source.
Its full comparisons and scans still execute and remain in B(w). Smooth
requests>=m are likewise inert. The copied block fees add exactly, so

    W_w(x)=b W_local(z_m)>=b m k(k+3)/8
          >=N k(k+3)/16,                           (S6)

using bm>N-2m>=N/2. This is one fixed original independent of w's ordering,
not a sum of independently selected stage maxima. The block length can
depend on the given support cutoff d and N, as a lower witness may.

Every moving insertion is in a copied block at global starting offset
A>=m-1, and its active gap g<m. Its local runner root has a preceding
global same-runner site because A+(i mod g)>=g. That preceding key lies
in an earlier lower-rank block. The insertion therefore terminates with
a failed key comparison, never at a global runner root. The guard and
trailing increasing block do not move. Consequently the exact root count
R_w(x) is ZERO, and ordinary complete-insertion accounting gives

    C_w(x)=B(w)+W_w(x),
    TOTAL_w(x)=2B(w)+2W_w(x).                      (S7)

In particular (S6) is additive to the ENTIRE actual scan bill in comparisons:

    C_w(x)>=B(w)+N k(k+3)/16,
    TOTAL_w(x)>=2B(w)+N k(k+3)/8.                  (S8)

The equalities S7 are source-specific. They do not assert the false general
inequality C>=B+W on arbitrary original inputs.

## S5. Necessary scale of rough support, and its precise limit

If d grows, S4 gives k=Theta(log d) up to absolute constants for d<=N,
and the lower has order Omega(N log²d). More explicitly, if a family
has W*_w<=N U_N, then S6 forces k<=4sqrt(U_N). Maximality of k gives

    min(d,floor(N/4))<300*3^(4sqrt(U_N)).            (S9)

Thus W*=O(NlogN) would require a nonsmooth requested gap below
exp(O(sqrt(logN))) once N is large. If the first rough gap is N^epsilon
or larger for any fixed positive epsilon, the same input already forces
Omega_epsilon(Nlog²N) moves and the additive comparisons bound S8.
For a family claiming W*=o(Nlog²N), its smallest rough gap must be N^o(1).

This is only a necessary small-scale support condition. One fixed gap5
already evades it, as does the existing{1,5,11} rough-core family. It does
NOT require a positive density of rough gaps or a rough gap in every band,
and says nothing about how helpful a small rough request actually is.
In particular the rough-core transducer's diagonal lower is still unproved.
No unrestricted upper/lower matching follows from S9.

## S6. Independent guarded ordinary-history audit

verify_root_rough_cutoff_stitch.py constructs the AW ordinary source from
its integer digits and ranks it once, independently of the old source
scripts. It executes nonmonotone/repeated as well as descending words with
genuinely nonsmooth gaps above the cutoff. The12 finite cases use k1..4,
unequal final remainders and arrays through N35100. Across these histories,
1103973 actual successful shifts and56 rough passes are checked. The audit
verifies every rough pass has zero moves, the exact copied-block fee,
global R=0, C=B+W, TOTAL=2B+2W and S6. JSON reports PASS.

Finite literal checks calibrate the block and comparison transfer; the
all-size lower uses the already proved AW bound S5. No new novelty is
claimed for the old smooth-only source or the guard trick. This consequence
rules out rough support confined to macroscopic scales, not all rough
schedules. The deterministic main objective remains ACTIVE/OPEN.

## S7. Temporal obstruction: the real prefix has already paid

This is a consequence of OLD AW10--11 and OLD conditional smooth-hole
completion (registered542), not a new smooth-only theorem. Fix m=100*3^k,
k>=1, with m<=floor(N/4). Split an arbitrary fixed sorting word as P followed
by V. Assume only that every request less than m in P is 2,3-smooth.
Requests at least m in P may be rough; V is unrestricted. In particular V
may contain small rough gaps such as5 and7. Let P_m retain requests less
than m, and let S be its additive closure, truncated below m with all
integers at least m adjoined as vacuous orders. Define

    H=|{2^a3^b<m : 2^a3^b not in S}|.

The original ordinary AW source z_m obeys the SAME-INPUT prefix bound

    W_(P_m)(z_m) >= (m/8) [k(k+3)-4H]_+.          (S10)

Proof: from the actual output P_m(z_m), diagnostically execute all H
missing smooth gaps in decreasing numerical order. Before h, both2h and3h
are held: they were in S, are vacuous, or occurred earlier in this
completion. Each complete insertion pass is consequently a disjoint
matching on its runners and costs at most floor(m/2) successful shifts.
The resulting smooth-only word P_m Q sorts every ordinary m-key input,
because gap1 is held at its end. AW's common-source bound gives

    W_(P_m)(z_m)+W_Q(P_m(z_m)) >= m k(k+3)/8,
    W_Q(P_m(z_m)) <= m H/2.

Subtract and use nonnegativity to obtain S10. Q is only a proof comparison;
it is not substituted for the actual suffix V and no prefix is free.
An exact finite variant subtracts sum_(h in Q) M_m(h), where

    M_m(h)=h floor(m/(2h))+max(0,(m mod 2h)-h)

is the sum of floor(runner_length/2) over the h unequal runners.

Use exactly the guarded rank-separated original from S4, with b copies of
z_m. Block isolation holds for the ENTIRE word P V, even when V has small
rough gaps. Thus the actual prefix costs b W_(P_m)(z_m). No later pass
can refund successful shifts. Since bm>N/2, on this one ordinary input x,

    W_(P V)(x) >= (N/16) [k(k+3)-4H]_+,           (S11)
    C_(P V)(x) = B(P V)+W_(P V)(x),
    TOTAL_(P V)(x) = 2B(P V)+2W_(P V)(x).

The guard proof applies to every suffix pass too: a gap>=m has zero moves;
a moving insertion with gap<m meets an earlier lower-rank real key before
reaching its global runner root. All scans and comparisons of P V are paid.
In particular W*_(P V)<=N U implies the necessary condition

    H >= k(k+3)/4-4U                              (S12)

at EVERY prefix checkpoint meeting the local smoothness assumption.
This is about constraints already acquired in a real history; it is not
a sum of independently chosen worst-case entries.

## S8. Conductor threshold for the first small rough intervention

Let c=max(1,1+max{j<m:j not in S}), with an empty hole set assigned c=1.
Then every missing smooth gap is below c. Write a=ln2 and b=ln3. The
number of pairs (u,v)>=0 with au+bv<ln c is at most

    (ln c+a+b)^2/(2ab).                           (S13)

Indeed attach a disjoint unit square to every such lattice point. All
squares lie in the first-quadrant triangle a x+b y<ln c+a+b; its area
is the displayed expression. Combining H<=S13 with S12 yields

    c >= (1/6) exp(sqrt(2 ln2 ln3
                         [k(k+3)/4-4U]_+)).       (S14)

For maximal k with 100*3^k<=floor(N/4), m=Theta(N). If a family achieves
W*=o(N log^2 N), then every qualifying prefix checkpoint must have

    c >= m^(alpha-o(1)),
    alpha=sqrt(ln2/(2ln3)).                       (S15)

Equivalently a rough-free local prefix cannot first drive its conductor
below m^beta for any fixed beta<alpha and only then invoke rough gaps:
that prefix alone already forces Omega_beta(N log^2 N) moves. The prefix
before the first requested rough gap<m is one such checkpoint. This does
not exclude schedules that request small rough gaps early.

For a simple explicit finite constant, if k>=4 and c^4<=3^k, then

    H <= (1+log_2 c)(1+log_3 c)
      <= (1+k/2)(1+k/4),
    k(k+3)-4H >= k^2/2-4 >= k^2/4.

Consequently W_(P_m)(z_m)>=m k^2/32 and W_(P V)(x)>=N k^2/64.
Neither S14 nor S15 asserts that a large remaining conductor or early
rough pass suffices for an improved schedule. The unrestricted minimax
orders remain unresolved.

## S9. Temporal ordinary-history audit

The SAME verifier now also checks12 temporal cases, k1..4, with dense,
thresholded and randomly ordered smooth prefixes. Each prefix has an
additional globally legal rough gap m+1, locally vacuous, to exercise the
local rather than global smoothness hypothesis. From the actual prefix
output it checks both actual parent orders at EVERY diagnostic
completion pass, the unequal-runner matching capacity M_m(h), the AW
same-source lower and S10. The actual tested suffix is (5,7,11,5,1),
so the proof is exercised with small rough interventions after the prefix.
On the guarded ordinary arrays it checks prefix additivity, S11, R=0,
C=B+W and the finite conductor corollary. The analytic lattice argument
S13--15 is not inferred from these finite cases.

Reproduction: python verify_root_rough_cutoff_stitch.py. Both the12
spatial cases of S6 and these12 temporal cases report PASS. The comparison
word Q only diagnoses the already-paid prefix; the actual whole-word
costs always include the original prefix and rough suffix.

## S10. A scaled acquisition can be expensive before it completes its order

Combine the SAME-INPUT subtraction in S7 with the actual q-runner lift
used in RB11a of scratch-agent-constructive-single-rough-bridge.md. This
removes the completed-q-order hypothesis; it does not remove the local
single-core support condition. Fix q>=1, k>=1, ell=100*3^k and
m=q*ell<=floor(N/4). Let P be ANY prefix such that every request g<m
has the form q*s for a smooth s. Larger requests may be arbitrary rough
gaps. No matching, monotone ordering or completion assumption is made.

Let A be the multiplier word obtained from P by keeping gaps below m
and dividing them by q. In its true additive closure on ell sites, let
H count the missing smooth multipliers below ell. Construct an m-site
ordinary block by

    x_(qj+r)=q*z_ell(j)+r, 0<=j<ell,0<=r<q,

using the OLD AW original. Each runner executes exactly A; all requests
>=m are inert on the block. The diagnostic completion of S7 has at most
ell*H/2 moves in each runner, whereas OLD AW forces the completed local
word to pay ell*k(k+3)/8. Therefore the ACTUAL UNFINISHED prefix pays

    W_P(block)>=m [k(k+3)-4H]_+/8.                  (S16)

The diagnostic suffix is not executed in the real word. Use the real
guard and repeated increasing-rank blocks of S4, then append ANY actual
sorting suffix V, including arbitrary nonmultiple and rough requests.
The identical source and root-count proof give

    W_(PV)(x)>=N [k(k+3)-4H]_+/16,
    C_(PV)(x)=B(PV)+W_(PV)(x),
    TOTAL_(PV)(x)=2B(PV)+2W_(PV)(x).               (S17)

Thus W*_(PV)<=NU requires H>=k(k+3)/4-4U at every checkpoint satisfying
this LOCAL scaled-support condition. The bound remains valid if gap q
has not been requested and q-order is not universally held. In particular,
for any fixed delta>0, H<=(1/4-delta)k^2 already gives
W*>=delta N k^2/4. A nearly completed acquisition cannot evade its paid
bill merely by postponing its final base request.

This uses one local scale at a time. It does not sum witnesses from
different q values, does not assume that earlier small foreign-core
requests were inert, and does not cover a history containing such requests
below m. Those genuinely mixed small requests remain a possible way to
alter the source before this argument applies.

The existing ordinary-history verifier now checks nine additional actual
prefixes with q=1,5,11 and k=3. They deliberately omit multiplier1, or
1,2,3, or1,2,3,4, so base order is unfinished in every case. The remaining
requests are shuffled and preceded by actual requests m+1,m. It checks
the local missing inventory and diagnostic fee, exact q-runner/block
additivity, the real prefix lower, arbitrary rough completion, and full
C/B/W/R identities. All nine pass; the largest whole array has118801
real sites. This audit extends the same file, not a duplicate summary.

## S11. Too few early record-minimum drops cannot hide the rough cutoff

This combines the elementary abrupt-gap reverse-block witness with the
already proved S4--S9. It generalizes the short-prefix cases MD19--20;
the reverse-block ingredient is not claimed as a new source construction.
Fix an arbitrary N-site sorting word, any order and repeats, and write
U=W^*/N for its actual worst successful moves divided by N.

At a STRICT record drop let a be the previous smallest requested gap,
using a=N before the first nonvacuous request, and let the new gap be
g<a. Partition the original N positions into floor(N/a) consecutive
blocks of length a, reverse each block's own increasing rank interval,
and leave the final shorter block increasing. Every earlier gap is at
least a and is inert on this ONE ordinary input. In the actual g-pass,
the full blocks execute their reversed g-runners independently. Their
covered length is at least N/2. The sum-of-squares runner bound gives

    W_g>=N a/(4g)-N/2, hence a/g<=4U+2.           (S18)

All previous passes still pay comparisons and scans, and subsequent
passes cannot refund these moves. Different record drops may require
different witnesses; S18 only bounds each by the SAME worst value W^*.
No sum of independently attained fees is used. Multiplying the ratios
over r record drops yields the minimum requested gap after that prefix:

    a_min>=N/(4U+2)^r.                             (S19)

The prefix may contain arbitrarily many nonrecord requests. Only its
strictly decreasing record minima are counted. In particular this also
bounds any prefix with at most r requests, but is a stronger statement.

Now suppose every NONSMOOTH request after that prefix is at least d0,
where d0>=N^epsilon for some fixed epsilon>0 (replace epsilon by min
of it and1 if needed). Then the entire sorting word has no nonsmooth
gap below

    d_*=min(d0,N/(4U+2)^r).

Use the integer cutoff floor(d_*); when it is large, S9 implies
min(floor(d_*),floor(N/4))<300*3^(4sqrt(U)). This is an actual whole-word
restriction on the same worst value, not a hypothetical completion bill.
If U=o((ln N)^2), the right side is N^o(1), hence eventually smaller
than d0 and N/4. Accounting for the floor gives the necessary inequality

    ln N < r ln(4U+2)+ln301+4 ln3 sqrt(U).         (S20)

If floor(d_*)<300, no use of S9 at an invalid small scale is needed:
eventually d0>300, so N/(4U+2)^r<301 directly implies S20. Otherwise
S9 applies, and adding at most one for the integer floor yields
N/(4U+2)^r<301*3^(4sqrt(U)), giving the same formula.

Consequently, if

    r=o(ln N/ln ln N),

every family in this class must have W^*=Omega(N(ln N)^2). To see the
uniform lower rigorously, a sequence with U/(ln N)^2 tending to zero
would make BOTH right-side terms in S20 o(ln N):
ln(4U+2)=O(ln ln N) and sqrt(U)=o(ln N). This contradicts S20. The same
lower holds for worst actual comparisons and TOTAL since each counts
all successful moves. It does not make standalone scan optimization
nontrivial, nor does it rule out prefixes with enough record drops or
later genuinely small rough requests.

For a purported W^*<=C Nln N, S20 gives a concrete stronger requirement:
if the later nonsmooth cutoff is at least N^epsilon, then the earlier
prefix needs r>=(1-o(1))ln N/ln ln N strict minimum drops. Merely adding
a bounded collection of initially direct large orders before a small
extra modulus cannot satisfy this condition. No assumption of matching,
fixed core support, divisibility or completed barriers was used in S18.

A quantitative version also excludes a small CONSTANT multiple of this
record budget. Suppose r<=alpha ln N/ln ln N with fixed alpha<1/2 and
0<epsilon<=1. Then

    liminf_(N->infinity) W^*/[N(ln N)^2]
       >= [min(epsilon,1-2alpha)/(4 ln3)]^2.       (S21)

Indeed along any subsequence with U/(ln N)^2 bounded, one has
ln(4U+2)<=2ln ln N+O(1). Formula S19 gives a_min>=N^(1-2alpha-o(1)),
so the actual whole-word rough cutoff is at least
N^(min(epsilon,1-2alpha)-o(1)). Apply S9 directly and take logarithms;
the floor(N/4) and integer cutoffs change only lower-order terms. Any
subsequence where U/(ln N)^2 is unbounded already satisfies the claimed
lower. This proves the liminf statement without assuming an upper
bound on the actual word's costs or extrapolating finite record counts.

The existing ordinary verifier checks862 actual record-drop cases through
N64, with nonmonotone repeated earlier requests. It verifies their zero
moves on the original reverse blocks, exact current-pass inversions,
S18's inequality, and a genuinely executed sorting continuation. The
all-size prefix obstruction is the analytic product S19 plus OLD S9,
not a trend inferred from these small arrays.
