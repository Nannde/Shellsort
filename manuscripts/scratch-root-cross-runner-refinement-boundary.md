# Cross-runner constraints obstruct static-cost matching refinement

UPDATE: scratch-root-endpoint-refinement-rigidity.md proves that every
exact conditional endpoint refinement reduces to multiples-only helpers
after deleting genuinely held requests. XR5's scan separation therefore
extends to ALL universally matching exact endpoint refinements, even when
arbitrary helper gaps are allowed. The single-target prefix-cost limitation
in XR5 is superseded at whole-word scope by XR7--10. XR11--14 further
allow EVERY original endpoint array to change: preserving only the final
acquired closure/image still has an unbounded price. Acquiring EXTRA
orders, hence a strictly smaller final image, remains outside that result.

WHOLE-WORD EXTENSION: XR7--10 below now amortize one spectral acquisition
over many fresh missing target rays, then append a full Pratt suffix.
They establish an unbounded ACTUAL whole-sort comparison/scans ratio
for every universally matching refinement preserving all original pass
endpoints. The older XR5 limitation applies to its single-target family;
it is superseded by this different multi-target construction, not erased.

This note resolves the proposed extension of TS6 in one specified compiler
class. It gives a family where a direct g-pass has uniform O(N) actual
comparisons/TOTAL on its TRUE prefix image, but EVERY endpoint-preserving
universally matching refinement using only multiples of g needs
Omega(N loglog m) scans. Thus no universal constant can pay such a macro
using only the direct pass's true static worst cost. The already-paid
prefix remains real and is not erased. This is not a lower on unrestricted
Shellsort schedules. ER's later rigidity theorem supplies the necessary
scope extension from multiples-only to all exact endpoint refinements.

The asymptotic family reuses OLD sections84/116's spectral prefix and
footrule theorem. No new spectral assertion or concentration proof is
claimed here. The new step selects a target ray completely absent from
the truncated semigroup, and applies the matching criterion on that ray.

## XR1. Independent runner maxima can overestimate by an arbitrary factor

For r>=3 set N=3r-1, target g=2r-1, and actually execute the prefix gaps
r,r+1,...,2r-2 in any fixed order. Its truncated closure contains every
distance in[r,N) except g, and no distance below r. Indeed the original
interval is held and its pair sums cover[2r,3r-2]. It cannot generate g.

The g-pass has exactly r possible comparison pairs (i,i+g),0<=i<r,
all in distinct length2 runners. Two such pairs i<j cannot BOTH be
inverted: their cross distances g-(j-i) and g+(j-i) are held, and the
two proposed inversions plus those two held inequalities would form a
strict cycle. Hence its actual successful-move maximum is at most1.
It is exactly1 because g is a hole: reversing the incomparable poset
pair(0,g) and taking a linear extension supplies a prefix-fixed input.

Every runner independently permits its one inversion. Therefore

    sum_runner(independent maximum)=r,
    max_(x in Fix(S)) W_g(x)=1.                     (XR1)

This proves that the terminal TS3 bound cannot simply be copied to each
g-runner. Here the capacity is only1, and scans N-g=r already pay the
actual single matching pass, so XR1 alone is NOT a costly-refinement
counterexample. XR2--4 supply that stronger boundary.

## XR2. A true spectral prefix with an entirely missing target ray

Use the OLD section116 family, for arbitrarily large odd primes m. Take
d=ceil(128 ln m) offsets with the spectral property84.8, and let the
actual prefix P consist of their complementary gaps

    {m+a,2m-a:a in B_m} subset(m,2m),
    R=floor(ln m/64), N=2mR.

OLD116.4 proves for S=<P> that |S intersect[0,N)|<sqrt(m), while OLD84.12
gives on EVERY ordinary x in Fix(P)

    footrule(x)<=3(1+sqrt2)m(N-1).                  (XR2)

The proof only requires the spectral condition, not84.9's additional
short-relation constraint. The whole prefix is fixed before the input
and has O(log m) real passes. All its comparisons and scans remain paid.

Call g in[m,2m) forbidden if some positive multiple kg<N belongs to S.
For each positive s in S below N, at most2R integers g in that interval
divide s: such a divisor is determined by k=s/g<2R. Thus the number of
forbidden g is at most2R sqrt(m)<m for all sufficiently large m. There
exists an allowed g; choose the smallest one. It obeys

    kg notin S for EVERY1<=k<=floor((N-1)/g),
    q=floor(N/g) in[R,2R].                         (XR3)

This is a fixed finite arithmetic choice from the prefix and N, not an
input-dependent choice. The target's entire quotient starts with no
positive held distances before the vacuous tail.

## XR3. The real direct pass is uniformly linear

The OLD complete-insertion footrule transfer71.22/100 applies to every
gap: W_g(x)<=2 footrule(x)/g. Since g>=m, XR2 gives

    W_g(x)<=6(1+sqrt2)(N-1),
    C_g(x)<=W_g(x)+N-g,
    TOTAL_g(x)<=2W_g(x)+2(N-g)=O(N).               (XR4)

These hold for every x in the actual prefix image, with ALL cross-runner
constraints retained. The upper is not a sum of independent runner maxima.
Since N-g=Theta(N), the actual comparisons/TOTAL are Theta(N) uniformly.

## XR4. Every matching multiple-gap replacement has superlinear scans

Let Q be any fixed replacement consisting only of gaps kg, with arbitrary
order and repetitions, that has the direct g-pass endpoint on EVERY x in
Fix(P), and whose every pass is universally matching on that same class.
The OLD exact image/matching criterion HC/SM says each noninert request
must have its2kg and3kg distances in the current closure. This criterion
is about the full actual prefix, not merely a sufficient proof rule.

The closure's quotient on g multiples updates exactly as a numerical
semigroup: any representation of tg using new multiples and old S has
its old remainder itself divisible by g. Initially XR3 gives no positive
quotient element below the actual runner cutoff. Consequently discard
requests with multiplier>=q, and read the others as a word on q sites.
This quotient word is universally matching even on arbitrary q-key
inputs: the original parent readiness transfers after distances>=q
are made vacuous.

The quotient word contains1 and hence sorts all q-key arrays. To justify
that necessity, if physical gapg were never executed, adding multiples
>=2g to S cannot generate g; a fixed point of the final closure with a
g-inversion would remain unchanged by P and Q, contradicting the required
g-sorted endpoint. This uses the exact prefix-image criterion, not an
assumption that the replacement explicitly requested its target.

Let B_q be the scans of this q-key word. Standard matching accounting
gives worst comparisons<=3B_q/2. The elementary comparison decision-tree
lower gives worst comparisons>=log2(q!), so

    B_Q=sum_(kg in Q)(N-kg)
        >=g B_q >=(2g/3)log2(q!)
        =Omega(N log q)=Omega(N loglog m).         (XR5)

All omitted terms are nonnegative. Arbitrary repeated and nonmonotone
requests are covered. This lower uses only comparison information and
the matching scan relation; the stronger classical Poonen bound is not
needed to show divergence.

Thus B_Q/[N-g+max_Fix(P)W_g] tends to infinity, by XR4/5. In particular
the hoped-for bound B_Q<=C(B_g+I_g(S)) for a universal constant C is false
in the multiple-gap universally matching compiler class. The target
itself is nonmatching for large q; permitting that original pass avoids
the refinement cost, as it should.

## XR5. Prefix and whole-word scope

Historical scope of the SINGLE-target construction: the multiple-target
whole-sort extension in XR7--10 below removes this particular limitation.

P really executes first. On an original x already in Fix(P) its moves
are zero but it pays every prefix scan/comparison; on other original
inputs its complete costs must be counted too. The prefix has O(log m)
passes, so XR5 does not establish an unbounded ratio after charging the
entire prefix. No final sorting suffix is claimed cheap here. Appending
gap1 makes both alternatives full sorting words but may overwhelm this
local separation; no unsupported whole-word lower is inferred.

TS6's terminal normal form remains valid. A route to a stronger global
normal form must reuse prefix expenditure across multiple replacements,
allow helpers outside the target's multiples, or exploit joint actual
history in another way. The present counterexample does not rule out
those possibilities, nor does it resolve the original all-word optimum.

## XR6. Exact finite evidence and external dependency boundary

`verify_root_cross_runner_refinement_boundary.py` independently computes
linear-extension optima for the small N5 andN11 compatibility examples.
It checks the actual prefix-fixed ordinary attainers and literal costs:
N11 has independent runner sum4 but true maximum1, with prefix scans18.
For126 values r3..128 it also checks the closure, all cross-pair cycle
premises and an explicit attainer whose increasing-rank site order is
(1,...,r-1,g,0,r,...,g-1,g+1,...,N-1), executing its real prefix and target.
The analytic XR1 proof supplies all r; no finite ratio is extrapolated.

Four separate finite complementary-prefix examples at N310,610,1270,2510
have completely absent target rays and q9. For12 real original inputs the
checker executes and charges the prefix, compares direct and compiled
target endpoints, checks pointwise moves and physical/quotient scans.
These small examples do NOT certify the large-m spectral constant XR2;
the saved JSON explicitly says so. XR2 and the asymptotic prefix existence
are reused from the completed sections84/116, while ray selection and
XR5 are analytic. All new finite checks PASS. Main goal remains ACTIVE.

## XR7. Many fresh target rays share ONE paid spectral acquisition

Reuse ONLY the OLD spectral existence theorem84.8 and uniform footrule
bound84.12, as in XR2. No new spectral theorem is asserted. Take an
arbitrarily large odd prime m, write L=ln m, and choose a fixed offset
set of size d=ceil(128L) satisfying84.8. Let P contain its complementary
gaps {m+a,2m-a}, in any fixed order; it has at most256L+2 requests, all
in(m,2m). Fix, for example, the lexicographically first such finite set.
This is an input-independent existence construction, not a claimed
efficient spectral search algorithm.

Use a SHORTER physical multiple than XR2:

    R=floor[L/(128 ln L)], N=2mR, p=ceil(L^2).     (XR6)

Take L>=65536 throughout, increasing the harmless absolute threshold
if needed. Greedily choose p further gaps g_i in[m,2m), each the
smallest integer whose entire positive ray below N is missing from
the CURRENT closure of P,g_1,...,g_(i-1). This depends only on the
fixed gap word, not on the key input. The following count proves that
every one of these choices exists, including its full preceding history.

At every stage the number A of available generators is at most
256L+2+p<=2L^2. All generators are at least m. A represented number
below N=2mR therefore uses fewer than2R generator tokens. Pad a sorted
representation to2R symbols with zeros; the crude count suffices:

    |S intersect[0,N)| <=(A+1)^(2R)
       <=exp[(L/(64 ln L))*3 ln L]
       =m^(3/64)<m^(1/16).                       (XR7)

The finite set on the left includes0. Nonunique representations only
make this an overcount. For a positive represented integer s<N, at
most2R candidate gaps in[m,2m) can divide it: their integer quotients
s/g are among1,...,2R. Thus fewer than2R m^(1/16)<m candidate rays
are forbidden. The interval contains m candidates, so at least one
fresh gap exists. A selected earlier g is itself represented and hence
cannot be selected again. This proves the ENTIRE p-step greedy chain.

## XR8. The actual ORIGINAL full sorter has Pratt-order comparisons

Define the complete original word

    w_N=P, g_1,...,g_p, Pratt_N,                  (XR8)

where Pratt_N is the ordinary descending smooth-gap sorter. It is
fixed before the input, universally sorts, and pays every original
prefix, target and suffix scan. On ANY original array, each P-pass
has runner length at most2R, so its successful shifts are at most NR
and its comparisons at most N(R+1). Therefore its entire actual
acquisition costs O(NRL)=O(N L^2/ln L), including moves and scans.

After P the real state is in Fix(P). Every later complete pass
preserves ALL P-orders. OLD84.12 therefore applies uniformly at EVERY
target entry, not just to one specially chosen source:

    footrule(x)<=3(1+sqrt2)m(N-1).

Since each g_i>=m, the OLD actual insertion bound W_g<=2footrule/g
gives W_(g_i)<=6(1+sqrt2)(N-1), and its C is at most that plus N-g_i.
Thus all p target passes cost O(Np)=O(NL^2) on every original input.
Appending Pratt costs O(Nlog^2N) for EVERY actual current permutation;
no direct final gap1 with an uncontrolled residual fee is substituted.
Since logN=Theta(L), the full original word obeys

    max_x C_(w_N)(x)=Theta(Nlog^2N),
    B(w_N)=Theta(Nlog^2N),
    max_x TOTAL_(w_N)(x)=Theta(Nlog^2N).           (XR9)

The lower here is the actual scan bill of the p target passes, each
with g_i<2m and N-g_i>=N/2 for R>=2. The upper retains every original
acquisition cost. No claim that its successful-move worst is matching
Theta(Nlog^2N) is needed for this comparison result.

## XR9. Every exact-boundary matching refinement has a larger ACTUAL scan bill

Let v_N be ANY fixed universally matching replacement that preserves
the array after EVERY original pass of w_N on EVERY original input.
Helper gaps, orders and repetitions are unrestricted. At the boundary
before g_i its full image is EXACTLY Fix(S_i), with S_i the original
prefix closure. The original prefix map is a retraction onto this image:
every common fixed point is its own original preimage. Exact preservation
at the preceding original boundary gives that same FULL image to the
refined macro, not just the states reached from a chosen source. OLD
ER1--3 in scratch-root-endpoint-refinement-rigidity.md
prove that, after deleting universally inert requests, every active
helper in the next macro MUST be a positive multiple of g_i. The
adjacent-rank indistinguishability proof applies to the entire true
prefix image, even if preceding macros had different internal states.
Thus arbitrary nonmultiple helpers do not evade the following price.

By construction S_i has NO positive multiple of g_i below N. Its
quotient therefore starts empty before vacuity. Set n_i=floor(N/g_i),
so R<=n_i<=2R. The actual matching macro restricted to multipliers<n_i
is a universally matching sorter on n_i arbitrary keys, exactly as in
XR4: parent readiness transfers through the quotient and the endpoint
requires multiplier1. Its scan count B_i consequently satisfies

    B_i >=(2g_i/3)log_2(n_i!)
        >=(N/6)log_2(R/2), R>=4.                (XR10)

For the last inequality use log_2(n!)>=n log_2(n/2)/2 and
g_i n_i>=N-g_i>=N/2. This counts literal helper scans and allows every
permitted matching refinement; it is not an overestimated capacity
certificate. Original macro intervals are disjoint in the refined
word, so their deterministic scan bills genuinely add. Hence

    B(v_N)>=p(N/6)log_2(R/2)
       =Omega(Nlog^2N loglogN).                  (XR11)

Combining XR9 and XR11 gives the actual full-sort separation

    inf_(exact-boundary universally matching v_N)
       B(v_N)/max_x C_(w_N)(x)=Omega(loglogN).    (XR12)

Every input of v_N pays its scans, so its worst actual comparisons
and TOTAL satisfy the same lower order. The original nonmatching
sorter remains at the Pratt order on ALL inputs. Thus no universal
constant can pay an arbitrary word's exact-boundary matching
compilation by its actual whole-word worst comparisons. This applies
in particular to the same-core smooth helper compilers and UP32's
band-order compiler, since they belong to the stated refinement class.

The family uses a GROWING rough-core alphabet. It does not refute a
constant bridge restricted to a fixed finite core alphabet, nor a
method permitted to change original intermediate endpoints. Preserving
only the final sorted endpoint trivially permits replacing w_N by
Pratt itself. No lower for unrestricted optimal Shellsort follows:
this is an obstruction to one global compilation/payment route.
Arbitrarily large prime m gives a sufficient infinite size family
to disprove a uniform constant; no all-N extension is asserted here.

## XR10. Verification scope for the whole-word extension

The all-size proof uses the OLD spectral existence and footrule theorem,
the explicit counting bounds XR6--7, exact endpoint rigidity, and the
elementary comparison decision-tree bound. Finite tests below calibrate
the repeated-ray arithmetic and actual original/refined trajectories;
they do NOT claim to realize the asymptotic spectral constants at small m.

The independent whole_word_repeated_ray_audit in the SAME verifier
completed exit0/PASS. It uses four finite complementary-prefix analogues
at N310,610,1270,2510; they admit respectively1,2,3,5 sequential fresh
target rays. Seventy-nine missing-multiple checks retain the full actual
closure after each target. Twelve ordinary original histories execute
the COMPLETE original prefix/target/Pratt word and a real exact-boundary
matching refinement, checking567 original boundaries, all target entry
orders, real footrule move bounds, pointwise macro move domination,
literal complete W/C/B/TOTAL and sorted endpoints. No small analogue
is claimed to satisfy84.8 or exhibit the asymptotic ratio.

Four further counting-only tests use exact integers m=2^e, with
e=2^17,2^18,2^19,2^20. They compute the stars-and-bars count and the
crude bound, then certify count<=crude, crude^16<m and2R*crude<m by
exact integer arithmetic. These m need not be prime: the tests verify
ONLY the counting inequalities, whereas the proof invokes OLD84.8's
spectral existence on the actual prime family. Decimal100-digit
arithmetic chooses rounded p,d,R for these audits; their asserted
capacity inequalities themselves are exact integers. Saved data are
under whole_word_repeated_ray in verify_root_cross_runner_refinement_boundary.json.
The prior audit sections remain preserved. This closes the general
constant exact-boundary compilation/payment route; it leaves
endpoint-changing refinements and fixed finite-core restrictions open.

## XR11. Even dropping block endpoints can fail if the acquired image must stay exact

Allow the internal original boundaries AND the block's actual output
array to change. Require only that its output image still be EXACTLY
the same acquired Fix(U). This is weaker than the earlier endpoint
requirement, but stronger than merely outputting some array in Fix(U):
the latter would allow acquiring arbitrary extra orders, even sorting
the whole array immediately. The distinction is essential below.

There is a complete-sort family with original C*=Theta(Nlog^2N) for
which ANY universally matching acquisition of this exact checkpoint
image already costs Omega(Nlog^2N loglogN). It may reorder all helper
passes freely, change every intermediate and final checkpoint array,
and choose arbitrary helper gaps; the same-image constraint alone
forces the scan lower. This rules out a constant-cost generic batch
replacement which insists on the identical final held closure.

## XR12. Target grades remain unique through every positive representation

Use the same OLD spectral prefix P in(m,2m), L=ln m and p=ceil(L^2),
but choose the smaller radius

    R=floor[L/(1024 ln L)], N=2mR.                (XR13)

Again take L>=65536. Select p targets g_i in[m,2m) with a stronger
input-independent condition: EVERY integer relation of coefficient
l1 norm at most8R among P and the selected targets has ZERO coefficient
on each target. Relations involving only P are permitted, including
the complementary pair identities used by the spectral theorem.

These targets can be selected greedily. With A<=2L^2 prior generators,
a forbidden new g satisfies k g+sum_a c_a a=0 for some1<=|k|<=8R and
sum_a|c_a|<=8R. A signed token word padded by zeros bounds the number
of old coefficient vectors by(2A+1)^(8R). Each vector and k forbid at
most one integer g. Thus the number forbidden is at most

    16R(2A+1)^(8R)<m^(1/16)<m                    (XR14)

at the stated threshold: log(2A+1)<=3logL and
8R*3logL<=3L/128, while log(16R)<L/128. The candidate interval has
m integers. Choose its least allowed one. Any later forbidden relation
with a nonzero target coefficient has a latest-index target, and was
excluded when that target was chosen. This proves the full joint
short-relation condition after all p choices, without requiring the
OLD spectral prefix itself to be dissociated.

Let U be the actual positive closure of P and all g_i, truncated at N.
Each positive representation of y<N uses fewer than2R tokens because
all original generators are at least m. The difference of any two
representations has l1 norm less than4R, so the coefficient of EVERY
g_i is identical in both. Consequently each y in U below N has a
well-defined nonnegative integer target-grade vector gamma(y), additive
whenever the physical sum is below N. Original P-generators have
grade zero and gamma(g_i)=e_i.

In particular for1<=k and k g_i<N, one representation is k copies
of g_i. Any other representation must have the same target vector
k e_i. Its target contribution already equals k g_i, leaving no room
for a positive old-P contribution. Thus

    every representation of k g_i uses ONLY g_i. (XR15)

Different target rays do not intersect below N, by the same relation
condition. The grade is a property of positive representations in
the REAL final semigroup; it is not an assumed coordinate system for
keys or a relaxed source orbit.

## XR13. Matching acquisition cannot share service across the target rays

Take ANY fixed universally matching word Q whose final acquired
closure is EXACTLY U, starting either from the empty image or after
the real prefix P. Every requested gap below N belongs to U; otherwise
it would remain held at the end and make the closure strictly larger.
Delete truly inert requests, which only reduces scans. To obtain g_i,
the word must execute g_i: any positive expression of g_i in its
requests, expanded in the original U-generators, is restricted by XR15.

Now consider an executed pure-ray helper k g_i. Its actual matching
parents2k g_i and3k g_i, when below N, belong to the preceding closure.
Expand each earlier helper in a positive representation over P and
the g targets. XR15 forces EVERY contributing helper itself to be a
positive multiple of g_i; a zero-grade positive helper would leave
unaccounted positive numerical mass, and other target grades cannot
cancel. Thus its parents are acquired using ONLY earlier pure-i-ray
helpers. The starting prefix P contributes no positive pure-i-ray
order below N.

Restrict to multipliers below n_i=floor(N/g_i). Their chronological
subword is therefore a universally matching sorter on arbitrary n_i
keys, starting empty before vacuity and ending with multiplier1.
It costs at least(2g_i/3)log_2(n_i!) physical scans by the same exact
quotient and decision-tree argument as XR10. Different i use disjoint
physical helper requests; their scan costs really add. Hence

    B_Q>=p(N/6)log_2(R/2)
        =Omega(Nlog^2N loglogN).                 (XR16)

This lower does NOT use exact output-array preservation, prescribed
internal checkpoints, or independently chosen input witnesses. It
applies to an arbitrarily reordered matching acquisition of the one
final semigroup U, allowing all helper gaps in U and no target-core
restriction. Universal actual matching still means the real held
2h/3h criterion from OLD HC, not a heuristic sufficient test.

## XR14. The original batch and the complete suffix remain paid

The original nonmatching batch P,g_1,...,g_p genuinely acquires U.
Its original comparison worst is O(Nlog^2N): P pays O(NRL), and
each target is uniformly O(N) after that SAME true spectral prefix,
by retained P-orders and OLD footrule transfer. Its target scans give
the matching Theta(Nlog^2N) lower. Append the full original Pratt word;
it sorts every resulting array with O(Nlog^2N) extra cost.

Replace the entire batch by ANY universally matching acquisition Q
of EXACTLY U, permitting completely different endpoint arrays, and
keep that same Pratt suffix. The replacement is a real complete sorter,
but its unavoidable already-paid Q scans satisfy XR16. Thus this is
an actual full-word cost separation for closure-preserving batching,
not merely a poor certificate or an omitted suffix bill.

The family again has growing rough cores. If a replacement may acquire
STRICTLY more orders than U, XR15 no longer limits its helpers and
this obstruction does not apply. Such extra-order acquisitions change
the suffix entry class and must be assessed with their actual whole
history. No theorem here rules out a constant-price strategy in that
larger scope, nor a fixed finite-core version. The main unrestricted
optimal-complexity objective remains open.

## XR15. Independent closure-batch verification

`closure_batch_grade_audit()` in the existing verifier checks five finite
analogues, with respectively1,3,1,2,2 genuinely independent target rays.
It verifies25347 positive-representation splits,476 real matching-parent
premises, and15 ordinary full histories. All15 replacement batch endpoint
arrays differ from their originals; the identical Pratt suffix really
sorts both histories. Helpers remain in U and the final closure is exactly
U; pure-ray quotient matching and physical scan inequalities are checked.
Four additional huge-parameter integer counting checks certify the
forbidden-count bound. Their test moduli are NOT asserted prime and do
not certify spectral existence, which remains the explicitly OLD theorem.
The standalone run exited0, PASS, and its full result is stored under
`closure_batch_grade` in the existing JSON. Root independently reran the
same function with the same counts. This closes only the universal
constant-price SAME-CLOSURE batching proposal; extra-order batching and
fixed finite-core specializations remain distinct questions.

## XR16. One extra generator buys an exact larger-closure batch

Here is a positive escape from XR11--14, not a new sorting asymptotic.
The elementary ingredients are scaled Pratt acquisition and semigroup
residue minima; OLD TS6 only normalizes terminal1 and does not itself
give this batch formula. Fix the actual N and a genuinely acquired
prefix closure S. Let G be a finite nonempty target batch, every target
in[m,N), and choose an integer2<=q<m. Write

    P(t)=#{2^a3^b<t:a,b>=0}.

For each nonzero residue modulo q represented in G, retain only its
smallest target r. Denote this set by H and J=|H|<=min(q-1,|G|).
Targets divisible by q require no representative. The following fixed
macro Q is executed on the SAME real prefix output:

1. Acquire q by descending gaps q*2^a3^b<N, omitting genuinely held gaps.
2. For each r in H, acquire r by descending r*2^a3^b<N, again omitting
   genuinely held gaps. Any fixed ordering of H is allowed.

Every nonvacuous2h/3h parent of a requested helper h was processed
earlier in its own macro, or was already held. Thus ALL actual passes
are universally matching. Every helper lies in <q,G>, and each q,r is
eventually held. Since every g in G equals its residue minimum plus a
nonnegative multiple of q (or is itself a multiple of q), the FINAL
acquired closure is EXACTLY

    U'=<S,q,G>,                                  (XR17)

including the ordinary vacuous tail. This does not preserve the old
array endpoint. It preserves its required orders and adds precisely the
closure forced by one extra generator q, not unspecified free repairs.
The actual scan bound, with every acquisition included, is

    B_Q <= N[P(N/q)+J P(N/m)].                    (XR18)

No static maximum or separately selected source appears here. For a
matching pass, W<=B and the actual insertion inequality C<=B+W give
C_Q<=2B_Q and TOTAL_Q<=4B_Q on EVERY real entry. We use these safe
constants, not an unjustified universal equality C=B+W. Also
P(t)<=(1+log_2 t)^2 for t>1. The displayed exact smooth counts retain
the potentially useful q and m dependence.

If S has no positive member below m, then q is newly acquired and the
least positive member of U' is q. In particular1 is still absent: Q is
not a global sort. For example a reversed pair at positions0,1 in an
otherwise increasing rank array is fixed by all of U' but is unsorted.
Thus Fix(U') is a STRICT subset of Fix(<S,G>), yet contains nonidentity
ordinary permutations. No distribution of actual inputs is assumed.

## XR17. A genuine whole-history payment when the suffix is matching

Keep an arbitrary real original prefix A with closure S. Let V be any
fixed suffix universally matching on Fix(U), U=<S,G>. Since U subset U',
the IDENTICAL suffix V remains matching after Q: its held2h/3h premises
remain true along the actual stronger closure history. Its actual cost
therefore satisfies C_V<=2B_V, regardless of the changed array endpoint.
For the original word A,G,V and replacement A,Q,V, on EACH same original
array x,

    C_new(x)<=C_A(x)+2B_Q+2B_V,
    C_old(x)>=C_A(x)+B_G+B_V.                    (XR19)

Consequently if the explicit bound in XR18 is <=K B_G, then

    C_new(x)<=max(2K,2) C_old(x).                (XR20)

This is pointwise comparison payment, not a sum of checkpoint maxima.
The prefix is literally identical, all suffix passes are actually
executed, and the same-input comparison follows from nonnegative scans.
The matching-suffix hypothesis is essential to this proof. There is no
constant transfer claimed for an arbitrary nonmatching original suffix.
The construction may change rough cores and does not yet solve a
fixed-core compiler problem.

## XR18. Applying the escape to the repeated independent-ray family

For XR11--14, replace the WHOLE original batch, including its spectral
prefix P, not merely its targets. Thus S is initially empty (apart from
vacuity), G=P union {g_1,...,g_p}, and every generator is in[m,2m).
Repeated requests, if any, only increase the original cost. Put

    D=P(2R),   q=floor(p/D),   p=ceil(L^2).

At L>=65536 the previous R is at least4, and2<=q<m. For example
D<=(1+log_2(2R))^2<=(1+log_2 L)^2 and p/D>2, while q<=p<m.
Since N/m=2R, J D<=q D<=p. Also lnN<2L and therefore
P(N/q)<=P(N)<=(1+2L/ln2)^2<=16p. XR18 gives

    B_Q<=17Np,     C_Q(x)<=34Np.                 (XR21)

The original batch's p target scans alone give B_G>=Np/2. Thus K=34
works in XR20, and the identical full Pratt suffix is universally
matching on either entry class. The COMPLETE ordinary sort satisfies

    C_(Q,Pratt)(x)<=68 C_(P,targets,Pratt)(x)      (XR22)

for EVERY original x. Its scan cost is O(N log^2N), against the
Omega(N log^2N loglogN) compulsory cost of every SAME-CLOSURE matching
replacement proved above. Meanwhile q tends to infinity, q<m, and the
batch output class still includes unsorted permutations. This escape
does not simply replace the entire sort by final Pratt: a nonterminal
matching batch acquires exactly one specified extra generator's closure,
and the original suffix is retained with a pointwise full-history bill.

The choice of q and the comparison constant are convenient, not claimed
optimal. This settles the scope of this particular obstruction, not the
main unrestricted optimal-complexity problem.

`extra_order_batch_audit()` independently checks16 finite batch settings,
including every permutation through N8 in four small settings and random
ordinary sources with genuinely paid nonempty prefixes through N127.
It checks550 actual matching-parent premises, both original and replacement
suffix entry classes, exact closure U', least held order q>1, the explicit
unsorted fixed source, and46272 complete same-original histories. Of these,
45035 batch endpoints actually change. Every full history sorts after the
identical suffix and obeys XR20 by exact integer cross multiplication.
The standalone run exited0 with PASS; `extra_order_batch` in the existing
JSON records the words, closures, original and new fees, and sample full
histories. These small tests verify the general compiler formula, not the
huge-parameter spectral theorem reused in XR18.

## XR19. Finite nonmatching suffix exposure, with the exact actual closure

There is a direct extension of XR19--20 using the OLD incomparable-pair
upper bound. It is an application of that capacity fact, not a new
independent lower or a universal suffix-stability theorem. Let an arbitrary
fixed suffix V have requests h_j. Its actual enlarged entry closure is

    S'_j=<S,q,G,h_1,...,h_(j-1)>.

Define B_j=N-h_j and the exact conditional ray-pair inventory

    E_j=sum_{k>=1,kh_j<N,kh_j notin S'_j}(N-kh_j).

On every actual entry, g-runner inversions equal successful insertion
moves, and an inverted physical pair cannot have a held distance.
Therefore W_j<=E_j, without any independent-runner source construction.
If both2h_j,3h_j are already held or vacuous, the stronger matching bound
W_j<=B_j applies. Set

    X=sum_{j not matching on S'_j} max(E_j-B_j,0).

The whole actually executed suffix satisfies C_V<=2B_V+X. If X<=lambda B_V
and the explicit XR18 bound is <=K B_G, the SAME-original comparison is

    C_(A,Q,V)(x)<=max(2K,2+lambda) C_(A,G,V)(x).  (XR23)

Both original and new suffix scans are identical and genuinely paid.
Sorting is also preserved when V sorts ALL of Fix(<S,G>): its new entry
is a subset. Alternatively one may verify a specific suffix's correctness
directly. No assertion about arbitrary fixed sorting suffixes on smaller
accidental images is required here.

The bound has concrete uniform classes: if every nonmatching suffix
request has at most L sites per runner, then E_j<=(L-1)B_j, and
X<=max(L-2,0)B_V, giving max(2K,L,2). More generally X can be computed
from the real growing closure and amortized over all actual suffix scans;
the number of exceptional requests need not be bounded. Without such a
bound, XR23 does not provide a universal constant.

For a nonvacuous example take q>=5, N=8q, G={m} with m=4q+1, and acquire
q plus m using XR16. The enlarged closure is exactly <q,4q+1>, still
with least positive member q. Start V with h=2q+1, followed by full Pratt.
The three distances h,2h,3h<N are ALL holes: their residues1,2,3 modulo q
have minimal possible generator contribution m,2m,3m respectively, which
exceeds the requested distance. Thus the first suffix request is genuinely
nonmatching on its true entry image, and

    E=12q-6,  B_h=6q-1,  E-B_h=6q-5 < B_h.

All later Pratt requests are matching even after this new pass. Hence
lambda=1 is valid for the ENTIRE suffix for every q>=5. This example
checks that the extension permits a real nonmatching stage; it is not an
improved sorting exponent or a hard-source lower bound.

`finite_suffix_exposure_audit()` runs this family for q5..40 on180 same
ordinary original histories. It checks873 actual closure stages, including
36 genuinely nonmatching first suffix stages, all ray inventories and
actual move inequalities, and XR23 by integer cross multiplication. The
standalone run exited0 PASS. Exact stage ledgers and complete comparison
bills are saved under `finite_suffix_exposure` in the existing JSON.

## XR20. One constant-cost extra order can cause linear suffix damage

The earlier rank-span transport theorem already bounds arbitrary fixed
suffix fee differences by2A-w, where A is the sum of global numerical
rank spans of the actual inserted exchanges, and w their move count.
Its old reverse-array example attains a SAVING. The following family
attains the upper bound as DAMAGE after a genuinely additional matching
order, and rules out replacing rank-span payment by its actual W,C,B,or
TOTAL fee alone. It does not rule out a constant ratio for whole comparisons.

For N>=4 set

    x=(N-2,N-1,2,3,...,N-3,0,1),
    q=N-1,    g=N-2,    V=(g,1).

The middle interval is empty at N4. On x the original g-pass swaps the
two endpoint pairs and produces identity. Thus its actual(W,C,B) is
(2,2,2); the final1 has(0,N-1,N-1). In particular

    W_V(x)=2,             C_V(x)=N+1.

Instead first execute q. It compares only positions0,N-1, exchanges
ranks N-2 and1, and costs EXACTLY W=C=B=1,TOTAL3. It is universally
matching, since both parents are vacuous. Its output is

    y=(1,N-1,2,3,...,N-3,0,N-2).

The SAME actual g-pass still performs two exchanges and costs(2,2,2),
but now produces

    z=(0,N-2,2,3,...,N-3,1,N-1).

The key N-2 contributes N-3 inversions; each of the N-4 middle keys
contributes one inversion against1. There are no others. Hence
Inv(z)=2N-7. Since position0 already contains0, the final1 insertion
never exhausts a chain to create a new minimum. Its exact comparison
count is therefore(N-1)+(2N-7)=3N-8. It follows that

    W_V(y)-W_V(x)=C_V(y)-C_V(x)=2N-7,             (XR24)
    W_(q,V)(x)=2N-4,       C_(q,V)(x)=3N-5.

The extra q's rank span is A=N-3 and w=1, so2A-w=2N-7:
the old whole-suffix rank-span upper bound is attained exactly in the
positive direction for both moves and comparisons. The rank transport
cannot be discarded merely because the added pass is matching and cheap.
Both sides use one original x and the literal same suffix; all q costs
are paid. No conditional maxima or relaxed states occur.

Equivalently use original batch G=(g), replacement Q=(q,g), and retain
suffix(1). Both batches are universally matching from empty. For N>=5,
their exact acquired closures below N are {0,g} and {0,g,q}, strictly
different; the same sets hold below N4 as well. The new final1 is genuinely
nonmatching for N>=5 because distance2 remains unheld. Thus XR17's
matching-suffix hypothesis is absent; the example does not contradict it.
Here q>g, so this is NOT a counterexample to any proposed additional
restriction q<min G as used by the residue-compression construction.

The added pass's fee and the replacement batch's fee are both bounded
constants, while suffix damage diverges. However the original final1
scans N-1 are paid: the complete comparison ratio(3N-5)/(N+1) tends to3,
and the complete scan ratio tends to1. Only the complete MOVES ratio
(2N-4)/2 diverges. No unrestricted comparison minimax separation follows.

The restriction q<min G does NOT rescue additive payment either. For
N>=6 append the largest key N-1 to the preceding source of length N-1:

    x'=(N-3,N-2,2,...,N-4,0,1,N-1).

Take original batch G=(N-1), extra q=N-2, and Q=(q,N-1). This is exactly
the XR16 residue compiler: both acquisition macros have one request,
and q<min G. The original batch is inert with C=B=1; the new q has
W=1,C=B=2, and the following N-1 is still inert. The original acquired
closure is {0,N-1}; the new one is {0,N-2,N-1}, with least order q>1.
Retain the IDENTICAL suffix V=(N-3,1). Its first pass is matching on both
entries. Its two nontrivial pairs evolve as above, and its third pair
ends at the appended maximum and is inert. The last1 likewise acquires
one additional inert scan and no moves involving that last key. Thus

    W_V(new)-W_V(old)=C_V(new)-C_V(old)=2N-9,
    C_(G,V)(x')=N+3,  C_(Q,V)(x')=3N-4.         (XR25)

The new q's C,B,TOTAL are2,2,5, all independent of N. The complete
comparison ratio still tends to3. This padded family directly excludes
an additive constant-price suffix-damage theorem even within XR16's
strictly smaller added-modulus rule; it does not exclude global payment
that includes the original suffix scans.

`extra_order_suffix_damage_audit()` executes the first family for N4..128
and the strict smaller-modulus family for N6..130. All250 same-original
pairs (500 complete histories,1500 actual complete passes) pass the exact
source, output, closure, W/C/B/TOTAL, and numerical-rank-span checks.
The standalone run exited0 PASS, with full stage fees saved under
`extra_order_suffix_damage` in the existing JSON. These tests support the
all-parameter formulas above; they are not a numerical extrapolation.

## XR21. Arbitrary suffixes defeat pointwise whole comparison payment

XR20 rules out additive payment from the new pass's own cost. A stronger
family rules out a uniform multiplicative SAME-INPUT comparison guarantee
for XR16 batching followed by an arbitrary unchanged sorting suffix,
even when the batch scan ratio is a fixed constant and q<min G.

For every integer t>=1 let N=8t, q=4t, g=7t. Write [b] for the
increasing consecutive rank block bt,...,(b+1)t-1. Use the ONE original

    x=([7],[1],[2],[3],[4],[5],[6],[0]).           (XR26)

The original batch G=(g) swaps the first and last t keys, producing
identity with W=C=B=t. Its suffix V=(1) has W=0,C=B=8t-1. Thus

    W_(G,V)(x)=t, C_(G,V)(x)=B_(G,V)=9t-1.

XR16 with the extra modulus q produces EXACTLY Q=(q,g): both q and g
already have vacuous double and triple parents, and g is the unique
nonzero-residue representative. Therefore both original and replacement
batches are universally matching, q<g, and the actual batch scans obey
B_Q=5t=5B_G. Their closures below N are respectively {0,g} and {0,q,g};
neither contains1. This is the actual residue compiler, not an arbitrary
bad macro outside its definition.

Execute Q on the same x. The q-pass swaps blocks0/4 and3/7, giving

    y=([4],[1],[2],[0],[7],[5],[6],[3]),
    (W_q,C_q,B_q)=(2t,4t,4t).

The following g-pass swaps blocks0/7, giving

    z=([3],[1],[2],[0],[7],[5],[6],[4]),
    (W_g,C_g,B_g)=(t,t,t).

The first four block indices have five inversions, as do the last four;
there are no cross-half inversions. Each reversed block pair contributes
t^2 ordinary inversions, so Inv(z)=10t^2. In the real final1 insertion,
exactly TWO incoming keys exhaust the runner to create new minima: the
first key of block[1] and the first key of block[0]. All blocks internally
increase. Thus the exact root correction is2, and

    W_1(z)=10t^2, C_1(z)=10t^2+8t-3.

The complete replacement, including acquisition and the identical suffix,
therefore costs

    W_(Q,V)(x)=10t^2+3t,
    C_(Q,V)(x)=10t^2+13t-3,
    B_(Q,V)=13t-1.                              (XR27)

Both words sort on EVERY input, and both really sort this same original.
On this input the whole comparison ratio is

    (10t^2+13t-3)/(9t-1)=Theta(t)=Theta(N).       (XR28)

This is stronger than an additive suffix-damage example: paying all
original suffix scans and all replacement-batch costs still does not
give a constant pointwise comparison factor. It rules out removing the
matching/exposure hypotheses from XR17--19 merely because extra order
acquisition is cheap. The closure has more orders, but that does not
order the two actual arrays by later cost.

The quantifiers are essential. The ORIGINAL word (7t,1) already has
worst-over-input comparisons Theta(N^2), for example on a suitable
7t-sorted entry with many ordinary inversions. Thus XR28 is NOT an
unbounded ratio of the two words' respective worst-case comparisons.
It does not rule out a minimax payment theorem with different maximizing
inputs, nor a construction permitted to redesign the suffix. It gives
no new unrestricted optimal-complexity lower.

The existing independent verifier directly executes both words for66
scales t1,...,64,96,128, checks every displayed block output, exact W/C/B,
the two runner-root terminations, strict closure enlargement and the fixed
batch scan ratio5. All132 complete ordinary histories (330 passes) pass.
The all-size separation is the explicit block calculation above; the
audit tests its implementation without fitting a growing ratio.

## XR22. Arbitrary suffixes admit a uniform WORST-comparison image bridge

This theorem uses only retained orders, prefix retraction, nonnegative
actual scans, and matching acquisition. It is not a pointwise bound and
does not contradict the preceding same-original counterexamples. Unlike
XR17 and XR19, the suffix needs no matching or exposure condition.

Let the original fixed complete sorting word be A,G,V on N distinct keys.
Here A is an arbitrary actual prefix, G a nonempty contiguous target
batch, and V the identical remaining suffix. Put U=<A,G>, including the
finite vacuous tail, and let M=max_x C_(A,G,V)(x). Replace only G by a
fixed matching acquisition Q that on the genuine image of A ends inside
Fix(U). It may acquire extra orders and change the endpoint array. Let
B_A,B_G,B_V,B_Q be their literal fixed scan sums and suppose B_Q<=K B_G.
All these requests are actually paid; no free prefix is inserted.

Define M_A=max_x C_A(x) and M_V=max_{y in Fix(U)} C_V(y). Every y in Fix(U)
is itself a legitimate ORIGINAL input fixed by EVERY A and G request.
Consequently V sorts every y in Fix(U), and

    M >= M_A+B_G+B_V,
    M >= B_A+B_G+M_V.                            (XR29)

The first inequality follows by taking a prefix-maximizing original
input, whose remaining costs include at least their scans. The second
takes a suffix-maximizing y in Fix(U); the literal earlier requests on
that original input are inert and cost exactly B_A+B_G. These are TWO
separate lower bounds on the SAME scalar M. They are not added as a
claim about a shared maximizing input.

For ANY new original input, the unchanged A costs at most M_A, the
matching Q costs at most2B_Q, and its resulting array lies in Fix(U),
where V costs at most M_V. Thus the replacement is a complete sorter and

    M_new <= M_A+2B_Q+M_V
          <=2M+2B_Q-2B_G-B_A-B_V
          <=max(2,2K) M.                         (XR30)

For K>=1 the last step uses B_G<=M; for K<1 the correction is nonpositive.
If A is empty, the stronger bound avoids the first prefix maximum:

    M_new<=M_V+2B_Q<=M+(2K-1)B_G
          <=max(1,2K) M.                         (XR31)

This proof is valid for arbitrary order, repeated gaps and arbitrary
nonmatching suffix requests. It uses no identity C=B+W, only the valid
matching C<=2B. The actual endpoint need not coincide with its original;
membership in Fix(U) suffices. Even an exact description of the enlarged
image is unnecessary for this theorem, though XR16 supplies one.

In particular the explicit residue compiler's XR18 budget B_Q<=34 B_G
gives M_new<=68 M for ANY retained original suffix V that completes the
original word, not only its chosen Pratt suffix. This is a worst-input
extension of XR18, not its false pointwise extension. The same-input
counterexamples have cheap particular old inputs but expensive other
old inputs; the latter legitimately pay M_V here.

The result is a ONE-BLOCK replacement theorem. Repeating it independently
at many checkpoints multiplies constants and does not give a universal
constant compilation of an arbitrary whole word. Nor is B_Q<=K B_G
automatic for arbitrary batches: XR16's q-dependent formula must actually
meet that budget. These two obligations remain substantive. This also
does not imply fixed-core preservation.

`arbitrary_suffix_worst_bridge_audit()` exhausts all original permutations
in24 settings on N5..8, with empty and genuinely executed nonempty A,
three arbitrary suffix words ending in1, and the actual residue compiler.
It executes554400 full old/new histories and checks98175 prefix-fixed
sources. Exact old/new comparison maxima, both separate XR29 inequalities,
the combined sharp scan correction, and XR30--28 all pass. The standalone
run exited0 PASS; full settings and exact maxima are saved under
`arbitrary_suffix_worst_bridge` in the existing JSON. The finite audit
checks the implementation; the all-N theorem is the image-inclusion proof.

## XR23. Explicit residue-budget selection and a strictly improving batch family

This supplies concrete batches satisfying XR22's paid scan hypothesis.
It uses XR16's compiler and XR22's WORST-comparison bridge, not a new
pointwise suffix-damage claim or unrestricted sorting exponent.

For a proposed batch G on N sites put m=min G, B_G=sum_(g in G)(N-g).
For each integer2<=q<m compute the ACTUAL number J(q) of nonzero residues
represented by G modulo q. The following exact arithmetic test suffices:

    N[P(N/q)+J(q)P(N/m)]<=K B_G.                     (XR32)

The finite set of q passing XR32 is directly enumerable; it may be
disconnected, so it must not be reported as one interval without checking.
No guess J=q is necessary. In particular for any0<theta<1 it suffices
simultaneously that

    P(N/q)<=theta K B_G/N,
    J(q)<=(1-theta)K B_G/[N P(N/m)].                 (XR33)

Using P(t)<=(1+log_2 t)^2, the first condition has the explicit sufficient
range q>=N*2^(1-sqrt(theta K B_G/N)) when theta K B_G/N>=1. This is only
a sufficient range; the exact count XR32 is sharper and remains the
implemented authority. The second condition uses measured residue count.

### A scale-separated family with arbitrarily large modulus

Choose integers L>=1,q>=2, a nonempty residue set R subset{1,...,q-1},
J=|R|, and define

    N=8Lq, m=4Lq,
    G={m+i q+r:0<=i<L, r in R}.                     (XR34)

Any fixed ordering of these JL DISTINCT requests is allowed. All of them
lie between N/2 and5N/8, so they are genuinely matching already from the
empty entry; their actual scans are paid. The XR16 replacement acquires
q and only the J representatives m+r. Each representative is a single
matching pass because it is at least N/2. The q acquisition uses exactly
q times every smooth multiplier below8L. Let

    P_L=P(8L), Z_L=sum_(s smooth,s<8L)s, Rsum=sum_(r in R)r.

No q-multiple helper is redundant before q in its descending acquisition.
The representatives have distinct nonzero residues, are below2m, and
cannot generate each other using q. Thus the two EXACT scan bills are

    B_G=q J L(7L+1)/2-L Rsum,
    B_Q=q[8L P_L-Z_L+4LJ]-Rsum.                    (XR35)

The acquired closure is exactly<q,G>, with least positive order q>1,
and includes unsorted ordinary arrays. This replacement does not silently
sort the whole array or substitute the eventual suffix.

Since B_G>=3NJL/8 and B_Q<=N(P_L+J), a sufficient half-budget condition is

    16(P_L+J)<=3JL.                                (XR36)

Strict inequality ensures2B_Q<B_G. For any fixed J>=1 it holds once L
is sufficiently large, UNIFORMLY in q>=J+1 and the selected residues.
Indeed P_L=O(log^2L), so B_Q/B_G=O(log^2L/(JL)+1/L) tends to zero.
The use of actual J allows q to grow arbitrarily without replacing that
small residue count by q.

For an empty preceding A and ANY unchanged suffix V that sorts the
original batch output, XR22 gives the strict additive worst-case benefit

    max_x C_(Q,V)(x)
       <=max_x C_(G,V)(x)-[B_G-2B_Q].              (XR37)

Thus XR35's positive margin is reviewable before a suffix is chosen.
The suffix may be nonmatching, reordered or repeated. XR37 compares two
worst-input scalars, not their costs on each same original. With a nonempty
actual A, XR32 still invokes the existing max(2,2K) whole-word factor; no
new additive improvement is asserted in that case.

For example L128,q7,R={1,2,4} gives N7168, B_G=1204672, B_Q=234150.
The identical arbitrary sorting suffix has a certified worst-comparison
reduction of at least736372 after replacing this batch. The original
batch is intentionally large; this is a practical certificate of batch
compression, not an improvement of the best known Shellsort asymptotic
order. Independent repetition at many checkpoints still requires its own
whole-history analysis; XR37 is applied once.

Implementation: scratch_constructive_residue_batch_budget.py computes
J(q), the exact sufficient q set, the compiler, XR35 and the margin.
The separate verify_constructive_residue_batch_budget.py checks five
family instances, exact closure/parent facts, three exhaustive small
worst-comparison comparisons and92176 complete ordinary histories.
It retains examples that fail the half-budget test as such, rather than
claiming every parameter choice improves cost. Large-L instances are
arithmetic schedule checks, explicitly distinct from exhaustive inputs.

## XR24. An additive prefix budget can be iterated without multiplying constants

This is a refinement of XR22's SAME worst-value argument. It isolates
the actual price lost when the original prefix is not fixed by the
new suffix-maximizing witness. It is not a free multiple-batch theorem.
For the current original word A,G,V define

    Delta_A=max_x C_A(x)-B_A >=0.

Let Q be any genuinely matching replacement on the image of A whose
output satisfies all original A,G orders. Extra orders and changed
arrays are allowed. Write M and M' for the original and new complete
worst comparison costs. Then

    M'<=M+Delta_A+2B_Q-B_G.                       (XR38)

Indeed every y in Fix(<A,G>) is a legitimate original fixed by A,G,
so M>=B_A+B_G+max_Fix(<A,G>) C_V. Every new suffix entry belongs to
that same fixed-point set. Its prefix costs at most B_A+Delta_A and
its matching replacement costs at most2B_Q. Subtract the first bound
from the second to obtain XR38. The two worst witnesses need not be
the same input; this only compares upper and lower scalar bounds.

If A is universally matching, standard actual matching accounting gives
Delta_A<=B_A/2. Therefore the fully scan-checkable condition

    B_G >= 2B_Q+B_A/2                             (XR39)

ensures that this replacement cannot increase the complete worst
comparison cost, for ANY unchanged suffix sorting the old image.
Strict inequality certifies an additive decrease of at least its margin.
For a nonmatching A, a separately proved upper bound on Delta_A can
be used instead; its scan bill alone does not bound that excess.

For several replacements, apply this to each CURRENT complete word,
with its CURRENT prefix, old batch and replacement. If their certified
excess bounds are D_i and their scan bills are B_(G_i),B_(Q_i), then

    M_final<=M_initial+sum_i[D_i+2B_(Q_i)-B_(G_i)]. (XR40)

This follows by ordinary telescoping of valid one-step inequalities.
There is no exponential product of approximation constants. Negative
terms can be retained, but all quantities must come from the word at
the time of replacement. Reusing a stale prefix bound or omitting its
cost is not permitted. A convenient sufficient architecture is to
replace successive initial batches, so that the already replaced prefix
is matching and each D_i<=B_(A_i)/2 is directly certified. Its growing
prefix scan cost still has to fit the next original batch's budget.

XR40 does not prove such budgets exist for an arbitrary low-cost word.
In particular a long expensive matching prefix can make XR39 fail.
This is a concrete additive admissibility test and a way to compose
successful replacements, not a solution of the unrestricted minimax.

The existing independent verifier exhausts18 settings at N5,6,7,
including empty, matching and genuinely nonmatching prefixes and two
arbitrary sorting suffixes. It computes exact prefix excess and both
complete worst values over70560 old/new ordinary histories, then checks
XR38 and the matching-prefix bound separately. All pass; the multi-step
statement is the algebraic telescope of this proved inequality.

## XR25. Successive active scale batches pay every current-prefix excess

Here is an explicit multiscale family meeting XR24's budget at EVERY
replacement. No repeated or previously held original request is used to
inflate the budget. The final compressed word is precisely a reordered
Pratt support, so this illustrates paid multibatch compression rather than
a new optimal Shellsort order.

Choose T>=1 and the smallest integer s>=5 satisfying

    L=2^(s-5)>=8(sT+2)^2.

Put D=2^s, N=2D^T, q_i=N/D^i for0<=i<=T, and let b be the largest
integer with3^b<=D. At level i define the smooth representative

    h_i=3^b q_i/2,
    G_i=(h_i,h_i+q_i,...,h_i+(L-1)q_i).              (XR41)

The original word is G_1,...,G_T followed by the fixed suffix
V=(3^(b-1),...,3,1). Its final1 sorts every original input. Each original
batch has L distinct requests in the same NONZERO residue q_i/2 modulo
q_i, so its actual residue count is1 even when q_i is huge.

The inequalities D/3<3^b<=D give

    q_(i-1)/6<h_i<=q_(i-1)/2,
    max G_i<h_i+q_(i-1)/32<q_(i-1),
    max G_i<2h_i.                                  (XR42)

Before any replacement, all earlier original gaps exceed max G_i. In
the hybrid word after the first i-1 replacements, the genuinely acquired
prefix has least positive order q_(i-1); this too exceeds max G_i. While
G_i is executed, any sum of two positive earlier gaps is at least2h_i,
larger than every member of the batch. A one-term representation would
require a duplicate, and none exists. Thus EVERY original request is
closure-active both in the original word and at the time its batch is
replaced. Distinct levels occupy disjoint gap intervals.

Replace G_i by XR16's actual matching acquisition Q_i of q_i and h_i,
skipping held helpers. Both targets are smooth, and all helpers remain
smooth. Every helper is executed at most once throughout the entire
compressed prefix: a repeated gap would already be held and skipped.
The endpoint is exactly the old prefix closure plus<q_i,h_i>, so it holds
all G_i and has least positive order q_i. Consequently the current prefix
A_i=Q_1,...,Q_(i-1) is matching, and

    B_(A_i)+B_(Q_i)<=B_Pratt(N)<=N P(N).             (XR43)

All original gaps are below17N/32, so in particular B_(G_i)>=NL/3.
Since P(N)<=(1+log_2N)^2=(sT+2)^2, the chosen L yields

    B_(G_i)>= (8/3)N P(N)
       > 2B_(Q_i)+B_(A_i)/2.                      (XR44)

Indeed the last expression is at most2N P(N), by XR43; even the looser
separate bound(5/2)NP(N) would suffice. Every CURRENT-prefix comparison
excess is therefore paid by the next active batch's savings. Applying
XR24 successively gives an additive strict decrease at every step,
without multiplying approximation constants. The unchanged suffix at
each step includes all remaining original batches and V, which still
sorts due to its final1; it need not be matching there.

After the last replacement q_T=2 and h_T=3^b are held. Hence V is genuinely
matching. It repeats no earlier request: earlier non-q target minima
are at least3^b, and q-target helpers have an even factor. The resulting
complete word is a pure-smooth universally matching sorter with no repeated
gap. Such a word must execute every smooth gap below N, by the compulsory
smooth-support argument in RB2. Its support is therefore EXACTLY Pratt's,
and its final scan bill is B_Pratt(N)=Theta(Nlog^2N).

The original word is much more expensive. Its TL distinct active batch
requests each cost a constant fraction of N, giving Theta(NTL) scans.
Minimality of s yields L=Theta((sT)^2) and s=Theta(log(T+2)); since
logN=Theta(sT), along this explicit family the original bill is
Theta(Nlog^3N/loglogN), while the compressed bill is Theta(Nlog^2N).
This quantifies the price of these generous replacement budgets. It does
not show that arbitrary near-optimal words contain comparable batches.

The constructive verifier verify_constructive_layered_batch_budget.py
stores every compressed word, each original batch by its exact arithmetic
progression, and all CURRENT-prefix, original-batch and replacement bills.
For T1..4 the certified lengths have19,40,62,86 bits; all margins are
strictly positive and the final support equals Pratt exactly. These are
integer schedule checks, not giant array executions. A separate N2048
two-layer instance executes four ordinary old/new histories and checks
the structural/closure mechanism; its small L does NOT satisfy the budget
condition and is explicitly labelled only a structural audit.

## XR26. Retain a proved prefix fiber floor instead of paying the prefix again

XR24 used the universal lower bound B_A on the cost already paid before
a desired suffix entry. The true exact-output fiber can give a stronger
bound, even though its pointwise variation need not be Lipschitz.
For the current original complete word A,G,V, write

    F_A(y)=max_{x:T_A x=y} C_A(x),
    M_A=max_x C_A(x), U=<A,G>,
    L_A(U)=min_{y in Fix(U)} F_A(y).

All fibers are nonempty because y in Fix(U) is fixed by A. In particular
B_A<=L_A(U)<=M_A. If a matching replacement Q after A produces only
states in Fix(U), then its complete worst comparison cost obeys

    M_new<=M_old+[M_A-L_A(U)]+2B_Q-B_G.           (XR45)

To prove this, choose a suffix-maximizing y in Fix(U), and an actual
A-preimage attaining F_A(y). The original G fixes y, and costs exactly
B_G. Therefore M_old>=L_A(U)+B_G+M_V, where M_V=max_Fix(U) C_V.
Every new trajectory costs at most M_A+2B_Q+M_V. Subtract to obtain
XR45. This uses one genuine preimage for the lower and valid separate
upper bounds for the new word; no sum of independently chosen lower
witnesses is asserted to coexist.

A certified lower ell<=L_A(U) can replace the exact minimum. Thus the
quantity that needs paying is the upper bound M_A minus an available
fiber floor, not necessarily the entire prefix excess M_A-B_A. The
exact fiber floor is a mathematical certificate, with no claim of a
cheap algorithm for evaluating it. UP35's one-scan fiber counterexample
does not invalidate this minimum over the specified entire entry class.

### A completed real barrier gives zero prefix penalty

Suppose every gap of A is a multiple of d and its last effective pass
completes d-order. For every prescribed y in Fix(d), the actual d-runner
rank sets are fixed by y. In each runner choose a relative permutation
maximizing the complete A/d word, then relabel by those prescribed keys.
Each runner can simultaneously attain its maximum, even when lengths
are unequal. Consequently F_A(y)=M_A for EVERY y in Fix(d).

Since Fix(U) is a subset of Fix(d), this gives L_A(U)=M_A, and hence

    M_new<=M_old+2B_Q-B_G.                        (XR46)

This applies after a possibly expensive genuinely executed barrier,
with an arbitrary original batch G and arbitrary unchanged sorting
suffix V. The extra 2B_Q<=B_G test is now sufficient for nonincrease;
there is no B_A/2 surcharge. This is OLD completed-barrier fiber
independence applied to the new batch inequality, not a claim that
arbitrary prefixes have constant fiber prices or that a barrier may
be inserted for free.

For multiple replacements, the XR45 corrections telescope as in XR24,
provided each M_A and fiber floor concerns the CURRENT word and image.
The hypothesis must be re-established after a prefix changes. This
improves an admissibility certificate; it does not show that arbitrary
near-optimal words contain enough admissible batches.

The independent existing verifier computes1596 exact prefix fibers
in18 settings at N5,6,7 and executes70560 complete old/new histories.
It includes nonconstant-fiber prefixes as well as true completed-barrier
prefixes, checks the stronger lower floor and XR45, and verifies constant
fiber prices in the barrier cases. All checks pass.

## XR27. Active barrier batches can be compressed within a quadratic-log budget

XR25 paid a large growing-prefix surcharge and started from a cubic-log
scan budget. The zero fiber penalty of XR26 permits the following family
whose original AND compressed words have Theta(Nlog^2N) scans. The
simultaneous attainability of completed-divisor epoch maxima is OLD
UP26/UP83 in scratch-agent-uncompleted-divisor-prefix-lift.md; it is reused
here, not claimed as a new barrier decomposition theorem.

Let N=2^K. For d=N/2,N/4,...,1, the preceding epoch has genuinely acquired
2d-order using only multiples of2d. Write M=N/d. At this epoch execute
the distinct gaps

    G_d={d*c*3^j<M*d:c in{1,5,7},j>=0},

in decreasing numerical order. Every quotient is odd. Consecutive
quotients have ratio at most3: the pure powers of3 alone ensure this,
and inserting the other two columns cannot increase a successive gap.
The first quotient also has its triple vacuous or held by the preceding
2d order. Every double is held by2d-order. Therefore the entire epoch is
universally matching and completes d-order.

Every original request is ACTIVE. On a quotient runner, the initial
semigroup is exactly the even distances plus its vacuous tail, because
all earlier physical requests are multiples of2d and2d was completed.
Each descending odd request becomes the new least held odd distance;
previous larger odd requests and even orders cannot represent it. The
three columns have distinct rough cores, and different epochs have
different exact2-adic valuations. No repeated or already held original
request is used to inflate the scan budget.

Replace an eligible epoch by the pure ternary completion

    Q_d=(d*3^j<M*d) in decreasing order.

It has the identical d-sorted endpoint: both words sort the fixed key
multiset of every d-runner. More importantly for XR26, the ENTIRE preceding
current prefix still uses only multiples of2d and has completed2d-order.
Thus its prefix fiber penalty is zero at EVERY subsequent replacement,
including after earlier epochs have changed.

For c in{1,5,7}, let p_c=#{j:c3^j<M} and

    B_c=N p_c-d*c(3^p_c-1)/2.

The exact prices are B_(G_d)=B_1+B_5+B_7 and B_(Q_d)=B_1. Put p=p_1.
Since5,7<9, p_5,p_7>=p-2. Also each weighted geometric sum is less than
3M/2. Consequently

    B_(G_d)-2B_(Q_d)=B_5+B_7-B_1>N(p-7).           (XR47)

For M>=1024, p>=7 and the margin is strictly positive. Replace exactly
those epochs, leaving the finitely many smaller-M epochs unchanged.
XR26 gives a strict additive decrease in the complete worst comparison
cost at each replacement, by at least its computed positive margin.
There is no growing-prefix surcharge and no product of constants.

The old complete support is the union of the three scaled Pratt columns
with rough cores1,5,7. Elementary lattice counting gives

    B_old=3N ln^2N/(2ln2 ln3)+O(NlnN).

The new complete support is Pratt plus only the non-Pratt requests from
the fixed nine top epochs M<1024. Hence

    B_new=B_Pratt(N)+O(N)
         =N ln^2N/(2ln2 ln3)+O(NlnN).              (XR48)

Both original and new words are universally matching, so their worst
comparisons and TOTAL also have order Theta(Nlog^2N). This construction
does not improve the optimum order; it shows that the fiber-floor method
admits a fully paid, multiscale compression inside the known optimum-order
scan class, without the expensive artificial budget of XR25.

### Exact small-epoch comparisons improve the conservative threshold

The scan-only sufficient test is not necessary. Exhausting ALL ordinary
2-sorted quotient inputs gives these exact maximum key comparisons:

| M | original G maximum C | ternary Q maximum C | improvement |
|---:|---:|---:|---:|
|2|1|1|0|
|4|5|5|0|
|8|20|16|4|
|16|72|47|25|

For a physical epoch there are d=N/M equal runners, so the exact epoch
differences are4d and25d in the last two rows. OLD completed-barrier
common-attainer independence UP26/UP83 makes these exact savings available
in the complete word, not just in unrelated local maximizations. Thus
the M8 and M16 epochs may ALSO be replaced with certified improvement,
even though the coarse2B_Q<=B_G test fails there. No exact optimum or
interpolation claim is made for M32,...,512; those are retained in the
conservative general construction.

The self-contained verifier verify_constructive_barrier_batch_budget.py
checks102 actual barrier stages,24 complete ordinary old/new histories,
and12948 exhaustive small quotient inputs for each of the two epoch words.
It records actual maximizers and literal W/C/B/R. Symbolic cases through
K128 verify every replacement margin and that only38 fixed top-epoch
non-Pratt requests remain. These integer schedule checks do not stand in
for a claim of executing arrays of those enormous sizes.

## XR28. Use the exact one-pass comparison cap in the replacement ledger

The factors 2B_Q in XR22--27 are valid but unnecessarily loose. The OLD
matching estimate C<=3B/2 already improves them; retaining runner lengths
also removes an avoidable charge at short runners. This is a sharpening
of these payment certificates, not a new asymptotic sorting bound.

For 1<=g<N write N=ag+r, 0<=r<g, and define

    H_N(g)=(N-g)+r floor(a/2)+(g-r)floor((a-1)/2).

Set H_N(g)=0 for g>=N. The EXACT maximum actual comparison count of a
single g-pass on Fix(2g,3g) is H_N(g). Indeed, each physical g-runner is
2- and 3-sorted, hence sorted at every distance at least2. Its only
possible inversions are disjoint adjacent pairs. On a runner of length
ell, an inversion at its first edge ends at the root and adds no
comparison over the baseline ell-1. Every other inverted edge adds
exactly one comparison. There can be at most floor((ell-1)/2) such
nonroot edges, and swapping edges (1,2),(3,4),... in a sorted zero-based
runner attains this bound while retaining the two parent orders.
Different runners can attain their bounds simultaneously. Summing the
r runners of length a+1 and g-r runners of length a proves the formula.

For any genuinely matching replacement word Q put H_Q=sum_g H_N(g),
counting occurrences, including repeated requests if they are executed.
Then C_Q(y)<=H_Q<=3B_Q/2 on its actual entry class. H_Q need not be the
maximum of the WHOLE word: its individual maximizers need not coincide,
and extra entry constraints can lower the attainable fee. Only the
upper bound is used here. In particular g>=N/2 gives H_N(g)=N-g exactly;
short matching runners cannot incur an extra failed root comparison.

Replacing 2B_Q by H_Q in the proof of XR45 gives

    M_new<=M_old+[M_A-L_A(U)]+H_Q-B_G.             (XR49)

After a real completed barrier satisfying XR26 this reduces to

    M_new<=M_old+H_Q-B_G.                         (XR50)

These corrections telescope on successive CURRENT words just as before.
No assumption that every arbitrary schedule admits these budgets is
introduced. For the coarser XR22 certificate B_Q<=K B_G, its separate
prefix/suffix lower bounds now give M_new<=max(2,3K/2)M_old; if A is
empty the factor is max(1,3K/2). This is a single-replacement statement,
not a license to multiply or ignore corrections for many replacements.

The independent enumeration checks all28 (N,g) settings for N2..8:
194055 parent-ordered actual inputs attain exactly the stated one-pass
maxima. The existing fiber-floor audit was rerun with the sharper H_Q:
18 settings,1596 exact prefix fibers and70560 complete histories pass.
Both audits are in verify_root_cross_runner_refinement_boundary.py/json.

### All XR27 epochs can in fact be replaced

The sharper cap closes the finite gap left by XR27's conservative test.
For quotient lengths M=16,32,64,128,256,512, direct integer evaluation gives

| M | B_G-H_Q on one quotient runner |
|---:|---:|
|16|8|
|32|42|
|64|130|
|128|384|
|256|1005|
|512|2507|

These six inequalities are exact evaluations of the proved cap formula,
not sampled input maxima. Each physical price multiplies by d=N/M.
For all M>=1024, XR27 already proves B_G>2B_Q>=H_Q. At M=2,4 the two
words are identical. At M=8 the complete conditional maxima20 and16
proved by XR27's exhaustive finite enumeration supply a decrease4d via
OLD UP83. Thus EVERY epoch may be replaced, successively on the actual
current word, and the resulting support is exactly Pratt, with no38
extra top-epoch requests. Its order is the stated divisor-epoch order;
no equality with the comparison cost of every other Pratt ordering is
asserted. For K>=3 the complete worst comparison cost strictly decreases.

This strengthens a concrete compression theorem, not its asymptotic
class: original and final words still have Theta(Nlog^2N) scans. The six
integer budgets are included in the matching-cap JSON audit. The M8
common-maximizer argument remains the independently enumerated finite
case from XR27, not an unsupported continuation of the cap inequality.
