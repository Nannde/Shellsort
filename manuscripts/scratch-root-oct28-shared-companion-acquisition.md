# A fully paid quadratic-log acquisition of the simultaneous-drop family

2026-10-28. Explicit all-size positive construction accompanying DM's
potential counterexample. It improves the PROVED prefix upper from the
coarse O(Nlog^3 N) bound to O(Nlog^2 N). It does not improve Pratt's
sorting bound, prove a new successful-move lower, or settle the minimum
cost of acquiring this semigroup over all possible prefixes.

The recursive2/3 matching compiler and held-order preservation are reused
from MR/HC. DM's logarithmic potential-drop lower is reused unchanged.

## SC1. One fixed word for every array size

For N>=49 choose the largest integer k with3*4^k+1<=N; then k>=2. Put

    g=3^k, a_j=4^j3^(k-j), h_j=a_j-g, 2<=j<=k.

Maintain a set of gaps explicitly executed. An already executed request
or a request>=N is skipped. No input key is consulted. Two routines are:

* acquire(h): recursively acquire2h and3h, then execute h.
* dyadic(h): execute all2^a h<N in strictly decreasing order, with the
  same explicit-seen skips. Its caller must already hold3h.

The whole prescribed word is:

1. acquire(2g), acquire(3g);
2. dyadic(3h_2), dyadic(h_2);
3. for j=3,...,k: execute3h_j, then dyadic(h_j);
4. execute g;
5. acquire(1), to complete sorting.

For N<49 use acquire(1) directly (the empty word at N1). The implementation
uses an explicit stack, so a large bit-length N is not restricted by the
Python interpreter's recursion-depth limit. This is an exact integer
schedule generator; no floating-point scale selection is used.

## SC2. Every helper has its real parents

The first two acquisitions use the established ordinary compiler. Once
they finish,2g and3g are held and hence every multiple mg with m>=2 is
held. For the first companion,

    9h_2=7g=2g+2g+3g.

Thus dyadic(3h_2) has its required triple order9h_2. Each of its double
parents is a preceding dyadic request or vacuous. It acquires3h_2; this
then licenses dyadic(h_2).

For every j>=3 there are the exact positive identities

    6h_j=8h_(j-1)+2g,
    9h_j=12h_(j-1)+3g.                              SC1

Both right-hand sides are held at the actual checkpoint. Therefore3h_j
is a fundamental-ready request, possibly already inert; executing it
holds3h_j. The following dyadic(h_j) again has all its double and triple
parents. This inductively acquires every companion without introducing
g itself.

Every prefix helper is a positive multiple of one of the target
generators2g,3g,h_2,...,h_k. Consequently the prefix closure is contained
in their semigroup. All targets are held at the end, proving equality.
DM proves g is missing from that exact semigroup; in particular it has
not been executed or obtained for free. Step4 is now a true matching
g-pass with both parents paid. Step5 completes actual ordinary sorting.

Every single pass of this fixed word is matching on EVERY original
ranked input. Binary threshold executions are covered by the same real
parents; the proof does not select independent threshold states. The
finite runners can have different lengths throughout.

## SC3. The entire prefix, target, and completion are O(Nlog^2 N)

Let M=N/g. By maximality of k,

    3(4/3)^k < M < 12(4/3)^k+1/g,
    ln M=Theta(k), ln N=Theta(k).

Write P(x)=#{(a,b)>=0:2^a3^b<x}, with P(x)=0 for x<=1. Each seed
acquisition uses at most P(M/2) or P(M/3) passes, hence O(k^2) together.
This counts all actual seed helpers, including those above the eventual
companion scales.

For a positive h<N, the dyadic routine requests exactly
ceil(log_2(N/h)) gaps before seen skips. Every companion satisfies
h_j>=h_2=7g/9. Thus every dyadic companion routine has O(1+log M)=O(k)
requests. There are two routines for j2, and one routine plus at most
one3h_j request for each later j. ALL companions together cost O(k^2)
passes. This is the sharing improvement over summing independent
two-dimensional smooth cones for k-1 different companions.

The concentrated-drop target uses one pass. The actual final completion
adds at most P(N)=O(k^2) passes, with global seen skips retained. Therefore
the WHOLE word has T=O(k^2), not just its selected target stage.

Its exact deterministic scan bill and literal cost bounds are

    B=sum_executed_h (N-h) <= NT=O(Nlog^2 N),
    W(x)<=NT/2,
    B<=C(x)<=(3/2)B,
    2B<=W(x)+C(x)+B<=3B.                            SC2

The matching comparison/TOTAL estimates are SM2/FS2, including failed
comparisons and runner-root termination. Nothing in the prefix, target,
or final cleanup is omitted from B.

## SC4. This particular seed order already forces the old scan scale

At the first call acquire(2g), the seen set is empty. That recursive
call visits and executes every distinct2g*2^a3^b<N exactly once. The
implementation skips only explicit duplicates, not implied semigroup
orders. This support statement follows directly from its recursion
tree, even though its chronological order need not be decreasing.

In particular the P(M/4) gaps with2g*2^a3^b<N/2 each cost>N/2 scans.
An elementary rectangle of exponents gives P(M/4)=Omega((ln M)^2):
take both a ln2 and b ln3 at most one half of ln(M/4), with harmless
endpoint adjustments. Hence THIS actual prefix already costs

    B_seed >= (N/2)P(M/4)=Omega(Nk^2).               SC3

Together SC2 and SC3 establish, for this explicit all-N family,

    scans = Theta(Nlog^2 N),
    C(x), TOTAL(x) = Theta(Nlog^2 N) on EVERY input.  SC4

They do not establish Theta(Nlog^2 N) successful moves. Nor does SC3
lower-bound a different way of obtaining the companions: it uses the
specific first seed acquisition of this construction. Reordering or
jointly acquiring seed and companion orders is not excluded.

The positive implication for the proof boundary is precise: DM's
Theta(log N) simultaneous potential drop can occur after a real prefix
whose scan budget is already O(Nlog^2 N), and within a complete sorting
word at that same budget. It is not an artifact of the previous coarse
cubic-log upper. Conversely, this construction cannot improve the
comparison/TOTAL optimum because its first seed has already paid SC3.

## SC5. Executed checks and finite interpretation

Generator: scratch_root_oct28_shared_companion_acquisition.py.
Independent verifier: verify_root_oct28_shared_companion_acquisition.py.
It checks23 arithmetic words and1263 pass premises by a separate exact
semigroup closure, including off-grid N and the exact companion-prefix
closure. It compares the first seed support with independently enumerated
scaled smooth numbers. Literal standard insertion on6207 ordinary/binary
histories executes31278 passes, checks genuine parents and disjoint swaps,
and records every phase's W,C,B and final sorted endpoint. All pass.

There are separate GENERATION-ONLY checks at k20,80,256; the last produces
97968 passes at a514-bit size N. These are schedule/scan checks, not array
executions or large semigroup membership audits. The JSON labels them.

The new generator uses explicit-seen skipping for a simple reproducible
support proof. It need not beat the earlier semigroup-aware compiler in
finite pass count: at k10 the new prefix has66 passes, versus59 in DM's
earlier audit. The improvement is the new UNIFORM analytic O(k^2) prefix
bound and positive identities SC1, not a claimed finite runtime win.

Main goal remains ACTIVE and unsolved. This closes the acquisition-cost
upper for the preceding potential counter, not the unrestricted matching
asymptotic complexity or the arbitrary-order fundamental scan lower.

## SC6. Optional removal of already implied triples using OLD MD2

The generator now exposes omit_redundant_triples=True, or command-line
--omit-redundant-triples. The default word and its earlier certificates
are preserved. This is an executable refinement using the ALREADY PROVED
identity MD2 in scratch-root-oct28-companion-mandatory-doubles.md:

    3h_j=h_(j-1)+4h_(j-2)+2g, j>=4.

At the companion-j checkpoint all terms on the right are genuinely held.
Thus the explicit3h_j request is inert and may be removed. Its order is
still available to every following dyadic helper. The generator records
these implied gaps so a later acquire(1) traversal also skips them;
otherwise the removed prefix scan would simply reappear in the cleanup.
Only these explicitly justified implied gaps are added to this skip set.

The optimized whole word is exactly the original whole word with these
inert occurrences deleted. Every remaining actual array boundary agrees
with the old execution, the successful moves agree POINTWISE, and actual
comparisons and scans each decrease by

    D_N=sum_(j=4)^k (N-3h_j).                         (SC5)

All3h_j are legal at the stated maximal k. The project TOTAL decreases
by2D_N. This is not merely a comparison of upper certificates: each omitted
pass has no successful insertion and executes precisely N-3h_j failed key
comparisons. For k>=4, with Hsum=sum_(j=4)^k h_j,

    Hsum=4^(k+1)-256*3^(k-3)-(k-3)3^k,
    D_N=(k-3)N-3Hsum=Theta(Nk).

The first seed is unchanged and still pays Theta(Nk^2), so this removal
does not improve the complete asymptotic order or solve joint seed
acquisition. The positive identity and its implication that3h_j is held
are OLD MD2; the contribution here is preserving this known fact in the
actual generator through the entire cleanup rather than reexecuting it.

At k10,N3145729, the default complete word has217 passes; the refined
word has210. The exact scan and comparison reduction is12356836 on every
input, and moves agree. Both costs still include all seed/companion and
sorting completion passes. No optimality of the refined prefix is claimed.

The existing independent verifier saves the actual refined prefix and
complete gap word, every omitted gap, both full scan bills, and ordinary
paired executions. It checks all true parent premises and exact target
closure. Cases too large for array execution are labelled arithmetic-only.

## SC7. A sequential recursive gluing still pays quadratic-log scans

The companion identity C_j=3C_(j-1)+<r_j>, r_j=4^j-3^j, suggests acquiring
the smaller core first and then adding r_j; the late-stage relation
r_j in C_(j-1) makes the triple parent available. This does NOT make
the double-parent acquisition a constant-cost operation. The following
bound rules out that complete-recursion architecture even if every gluing
stage uses an optimal matching helper word instead of a dyadic chain.

Use the real global size N=3*4^k+1. At recursion level j, put d=3^(k-j)
and r=r_j. The stage begins only after the exact scaled entry
d*3C_(j-1) has been acquired, with the original vacuous tail at N. It uses
only gaps divisible by d and ends after d*r is held; the stage may use
arbitrary matching helpers in the intended final closure d*C_j, in any
order and with repeats. Earlier unfinished-level helpers outside the
stated entry are excluded by this sequential architecture assumption.

At any checkpoint let M be the smallest positive held distance divisible
by d but NOT by3d, including the tail. Initially

    N<=M_0<N+3d,

because the genuinely acquired entry contains only multiples of3d. If an
active matching request lowers M, its gap g has valuation exactly
nu_3(g)=nu_3(d) and the new minimum is g. A request divisible by3d cannot
lower this minimum; nor can adding a larger nonmultiple create a smaller
positive element. The double2g still has that same3-adic valuation and
must already be held, so

    M_old<=2g=2M_new.                                (SC6)

This includes vacuous parents: then2g>=N is still at least the old least
tail representative whenever it has the required residue. Since the stage
eventually holds d*r (r coprime3), its last such minimum is at most d*r.
The last J record requests therefore have gaps at most

    d*r, 2d*r, ..., 2^(J-1)d*r,

where J=max(0,floor(log_2(N/(2d*r)))). These requests exist: (SC6) and
M_0>=N require at least J records. Every selected gap is below N/2 and
costs at least N/2 actual global insertion scans. Consequently

    B_stage >= (N/2) max(0,floor(log_2(N/(2d*r_j)))). (SC7)

No local-array rounding is hidden here: d*r_j and every paid request
are physical gaps in the SAME original N-site array. The record argument
uses a minimum of real acquired orders, not a virtual independent input.

These stages are disjoint chronological portions of the actual word.
For9<=j<=floor(k/2), d*r_j<3^(k-j)4^j, and therefore

    N/(2d*r_j)>(3/2)(4/3)^(k-j).

Thus each such stage has Omega(k) paid record requests, and there are
Omega(k) stages. Summing their disjoint actual scan bills yields

    B_sequential_gluing=Omega(Nk^2)=Omega(Nlog^2 N).   (SC8)

The bound is independent of how each stage shares its double parents and
does not require an explicit doubling tower to be mandatory. It therefore
does not conflict with OLD MD3's counterexample to mandatory4h_j. The
argument only requires enough successive minimum records, whose individual
gap values may be completely different from the dyadic chain.

This is NOT a lower for arbitrary joint acquisition of C_k. A genuinely
interleaved construction may acquire future-level nonmultiples before
completing d*3C_(j-1), so the stage's initial M_0 can be much smaller than
N. The unresolved constructive possibility is precisely such cross-level
bootstrap; the exact triple-parent identity alone does not supply it.

The independent gluing audit executes complete matching prefixes with
three different legal helper-order policies, records every physical
minimum update, and verifies SC6--7 against actual scans. Larger symbolic
integer checks validate the stated count without allocating arrays and
are explicitly separated from ordinary original-input histories.

## SC8. First arrivals give exact scans with a held triple, even across runners

This extends the already proved RB15 held3 completion price to an arbitrary
target h and permits helpers NOT divisible by h. Let S be the actual
acquired additive semigroup, including the real tail [N,infinity), at a
checkpoint of a universally matching word. Suppose 3h is held, with
1<=h<N, and define

    D=min{d>=0: 2^d h belongs to S}.

Among ALL subsequent universally matching words that make h held, with
arbitrary rough support, order, repeats, and helpers crossing h-runners,
the exact minimum additional scans are

    D N-(2^D-1)h.                                  (SC9)

The entry prefix is genuinely executed and retains its full cost. This
is a conditional acquisition optimum, not a general Shellsort optimum
and not an optimum for moves or actual comparisons.

Proof of the lower bound does not need the held-triple assumption. If
one matching request a changes S_old to S_new=S_old+a N_0, its genuine
double parent gives 2a in S_old. Hence

    2 S_new is a subset of S_old.                   (SC10)

For each d=0,...,D-1 let tau_d be the FIRST subsequent request after
which x_d=2^d h is held. These requests exist because the final h-order
implies every positive multiple. Formula SC10 shows x_(d+1) was held
BEFORE tau_d, so tau_(d+1)<tau_d whenever d+1<D. Thus these are D
distinct requests in the SAME chronological execution; no independent
worst-case sources or checkpoint maxima have been added.

If the actual gap at tau_d is a_d, positivity in
x_d=s+t a_d, t>=1, implies a_d<=x_d. The old tail cannot supply x_d,
since every x_d was absent at the initial checkpoint and is below N.
The real scan price at this request is N-a_d>=N-2^d h. Adding only
these distinct actual requests proves SC9 as a lower bound. This proof
also works when x_d becomes held by a sum rather than an explicit
request x_d; it therefore does not impose a mandatory doubling tower.

For the upper bound, execute the binary chain

    2^(D-1)h, ..., 4h, 2h, h.

Every double is either initially held or just acquired, and every triple
is an initially held multiple of 3h. Minimality of D ensures all these
are legal gaps below N and initially absent. The chain is matching,
adds only multiples of h, ends at exactly S+<h>, and attains SC9.
Although the lower bound permits extra acquired orders, the attaining
word respects this exact endpoint as well. D=0 gives the empty word.

### Application to a missing interval of companion indices

MD11's arithmetic entry consists of all companions with l<j or l>=j+w,
where j>=9, w>=1, j+w<=k, with the real finite tail added. Its infinite
closure holds 3h_j, and the first held dyadic multiple is exactly
2^(2w+2)h_j. Let D_tail be the least d>=0 with 2^d h_j>=N. Then

    D=min(2w+2,D_tail),
    optimal additional scans=D N-(2^D-1)h_j.        (SC11)

In particular N>2*4^w h_j gives the full price
(2w+2)N-(4^(w+1)-1)h_j. This handles every finite-tail boundary and
allows arbitrary mixed helpers, not just a single valuation row. The
identity identifying that infinite entry is MD11's separate algebraic
claim; SC9 applies to any actual entry regardless of its presentation.

The optimizing words for different targets may share many requests.
SC11 therefore cannot be summed over different missing intervals unless
their charged chronological requests are disjoint or a bounded-overlap
argument is supplied. Acquiring the entry itself is also still charged.

The existing sequential-gluing verifier now independently enumerates ALL
547 truncated additive semigroups for N3,...,13. For 4582 entries/targets
with held3h it solves the full matching shortest-path problem with every
gap allowed and compares the exact scan optimum with SC9. It checks
14756 legal transitions, including12196 helpers not divisible by h,
verifies SC10, and records the strict first-arrival ordering along the
optimal paths. No scaled single-runner restriction is imposed by that
audit. Earlier paid-prefix and ordinary execution checks are retained.

## SC9. A large dynamic bank can remain after a cheap, genuinely paid prefix

UP33's normalized bank is monotone under acquisition and decreasing held
moduli. That useful upper-accounting fact does not make the bank an
actual comparison lower. The following complete ordinary schedule shows
an unbounded gap even AFTER a nonvacuous order has really been acquired.

For m>=1 set q=2^m and N=q^2. First execute the descending smooth gaps

    q*k,  k=2^a3^b<q.

This is a real scaled Pratt prefix. Its double and triple parents have
already executed or are vacuous, and its final closure is exactly
S=<q> union[N,infinity). Then process every descending Pratt gap below
N, skipping only those currently held. The full word sorts, is fixed
and universally matching, and consists of a SUBSET of the distinct full
Pratt gaps: the earlier q-scaled gaps are already in that full support.
All prefix and continuation costs are paid. In particular

    B_whole<=N(2m+1)^2, C_whole^*<=(3/2)B_whole.

The support count bound is deliberately loose: both smooth exponents
are at most2m. Matching gives the comparison bound on every input.

At the actual completed q-prefix, each positive Apéry minimum is
w_s=N+s, 1<=s<q. The NORMALIZED bank, using base2 logarithms, is

    Gamma(S,q)=sum_(s=1)^(q-1) log_2((N+s)/s)
              =log_2 binom(N+q-1,q-1)
              >=(q-1)log_2 q=(q-1)m.

Consequently

    N Gamma(S,q)/C_whole^*
       >=2(q-1)m/[3(2m+1)^2] ->infinity.

Even N*Gamma without UP33's additional factor q cannot be charged to
the actual whole-word worst comparisons by a uniform constant. This
is not merely an artifact of the original vacuous modulus N: q=sqrt(N)
is nonvacuous, the prefix attaining it is explicitly executed, and the
remaining word really completes sorting. Using the weighted bank
q*Gamma makes the overestimate larger. Neither the bank identity nor
its monotonicity is contradicted; only the inference from available
bank credit to a same-input cost lower is ruled out.

This also does not disprove a cheap matching compiler. The ORIGINAL
word here is already matching and has the small bill above. A sharper
whole-history argument must cap or selectively use the bank rather
than demand payment of its entire numerical value from original costs.

The existing sequential-gluing verifier independently constructs the
full words for m1,...,7, checks every parent, exact acquired q-closure,
distinct smooth support, and full sorted closure. Exact Fraction
products verify both the Apéry and hole-product bank formulas. Eight
ordinary complete histories at m<=4 retain W/C/B/R. The all-size gap
follows from the displayed family and count, not its finite samples.
