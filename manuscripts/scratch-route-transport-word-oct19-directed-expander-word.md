# Directed expander bands: an actual fixed word with uniform sparse pair geometry

2026-10-19. This is a new nonfundamental whole-word construction. It proves
linear worst-case moves for two-valued inputs, and an ordinary common thick
exchange bound. It does **not** prove an improved ordinary worst-case order.
All passes below are standard complete insertion passes, not matchings.

## DE1. The word

Put q0=2^1024. An infinite, computable family B_q is selected for dyadic
q>=q0, with B_q a subset of {1,...,q-1}. It has the following properties:

* |B_q| <= ceil(1024 log(8q));
* for every nonzero character r modulo q,
  | |B_q|^-1 sum_(a in B_q) exp(2 pi i r a/q) | < 1/2;
* the physical distance support
  T={2^j:j>=0} union {q+a:q>=q0 dyadic,a in B_q}
  has a uniform bounded codegree, independent of q and N.

Take B_q empty for q<q0. The construction of the family, including the
third condition, is proved in DE2. The stronger live selections in DE8 and DE11
can be used without changing any cost proof below. For size N>=2, let Q be the largest
dyadic integer <=N-1. Execute stages q=Q,Q/2,...,1. A stage first executes
the complete q-pass, then the complete (q+a)-passes in the fixed order
sigma_q selected in DE10. Increasing a was the earlier ASC prototype;
all DE2--DE9 positive estimates are independent of this order change.
Gaps >=N are omitted: their order is vacuous. There are no other passes.
In particular the last pass is 1, so the word sorts every input.

At the end of stage q all of P_q={q} union (q+B_q) is held, as are all
earlier complete gaps. No condition 2g-held, 3g-held, or matching-entry is
asserted for a mixer g=q+a. The number of passes is O(log^2 N).

## DE2. Computable selection with bounded codegree

Start with the infinite anchor set A={2^j:j>=0}. Select the additional gaps
in increasing dyadic q. During one stage select d=ceil(1024 log(8q))
distinct gaps g=q+a. Prohibit every nontrivial signed relation of length
at most four involving the new gap with nonzero coefficient and with all
other entries in the already selected support or A. Cancel identical
entries on opposite sides before calling a relation nontrivial.

Only anchors <=32q need be examined. Indeed, at most three anchor terms
can occur besides a new gap. A nonzero signed sum of at most three powers
of two, with largest term H, has absolute value at least H/4; repetitions
and cancellations do not invalidate this assertion. All nonanchor terms
in this relation have total absolute value at most 8q. Consequently an
anchor larger than 32q either cancels out or cannot participate.

If M is the number of earlier selected gaps together with these anchors,
the forbidden values are contained among solutions of

    t g = +/- x +/- y +/- z,  1<=t<=3,

allowing fewer terms and repetitions. Thus at most 100(M+1)^3 values are
forbidden. Throughout this selection one can use the loose uniform bound

    M <= 2^15 (1+log q)^2,
    forbidden-count + 1 <= 2^62 (1+log q)^6 < q/32.             (DE2.1)

The last inequality holds at q0 and remains true thereafter, since
(1+log q)^6/q decreases for log q>5. There is no dense finite fallback
support: the finitely many smaller scales have B_q empty. This avoids a
circular large forbidden set at the first active scale.

For existence of a small-bias selection, sample each next gap uniformly
from the currently allowed candidates in (q,2q). For every nontrivial
character Z_i=exp(2 pi i r(g_i-q)/q), its conditional mean has modulus
at most 1/31, by (DE2.1) and cancellation of the full character sum.
The real and imaginary centered increments have absolute value at most
2. Azuma and a union bound give

    P( some nonzero r has |d^-1 sum_i Z_i| >=1/2 )
       <= 4 q exp(-d/128) < 1.                              (DE2.2)

Here 1/(2 sqrt(2))-1/31>1/4 is enough for the exponent. Therefore an
allowed tuple with all character biases strictly below 1/2 exists.
Choose the lexicographically first such tuple and put its residues in
B_q. This is an input-independent computable definition: character
inequalities can be decided using real algebraic arithmetic on roots of
unity, or a strict-inequality search with certified approximations.
The proof does not sample the sorting word during execution.

The signed-relation prohibition implies the asserted bounded codegree.
For anchors alone, every positive difference D has only boundedly many
representations +/-2^i +/-2^j=D: the odd part of D determines the exponent
difference, apart from the constant-sized equal/adjacent-power cases.
Every additional unordered signed pair has a value D different from
every earlier nontrivially distinct signed pair. A common neighbor of
positions x,y gives just such a representation of |x-y| by its two
distances to x,y. A single unordered representation produces at most two
physical common neighbors. Hence the graph on integer positions with
edges at distances in T has an absolute uniform codegree (for example 8
is a safe bound). Restricting to [0,N) cannot increase it.

## DE3. One-sided expansion gives binary variance without reverse gaps

At a binary checkpoint held at P_q, let n_r be the LOW population on
q-runner r, and A_r=n_r+r/q, r=0,...,q-1. The q-order makes each runner a
LOW prefix. The order at g=q+a gives the exact one-sided implication

    A_(r+a mod q) <= A_r + 1+a/q < A_r+2.                 (DE3.1)

It is valid for finite runners and for vacuous g>=N. It follows directly
by mapping a LOW target to its predecessor g places earlier whenever
that predecessor exists; the initial missing portion contributes the
integer carry 1+floor((r+a)/q).

Let T be the uniform directed convolution on B_q. Its mean-zero L2 norm
is less than 1/2. For S of size s<=q/2,

    ||T 1_S||_2^2 <= s^2/q + (s-s^2/q)/4 <= 5s/8.

The L1 norm is s, so Cauchy-Schwarz gives both incoming and outgoing
neighborhood sizes >=8s/5. The same estimate applies to T adjoint.

All A_r are distinct (their fractional parts are r/q). Choose m between
the two middle heights. For upper tails H_t={A>=m+2t}, every incoming
neighbor lies in H_(t-1), by (DE3.1). For lower tails L_t={A<=m-2t}, every
outgoing neighbor lies in L_(t-1). Thus, with rho=5/8,

    |H_t|+|L_t| <= q rho^t,  t>=0.

Integrating this tail in intervals of length two gives

    sum_r (A_r-mean A)^2
       <= sum_r (A_r-m)^2
       <= 4q (1+rho)/(1-rho)^2 < 64q.                     (DE3.2)

No reverse shift 2q-a, common-neighbor multiplicity, or paired matching
has been used.

For a binary array with K LOWs define

    M = sum_(LOW positions i) i - K(K-1)/2.

It is nonnegative, at most N^2/4 initially, and each inverted exchange at
gap g decreases M by exactly g. The exact runner identity is

    M = (q/2) sum_r (A_r-mean A)^2 - (q^2-1)/24.

Therefore every active stage ends with M<=32q^2.

## DE4. Actual complete-word binary moves and ordinary thick moves

For an active scale q following scale 2q, its entry M is at most 128q^2.
At the first scale, Q>=N/2 gives initial M<=Q^2. Every exchange in stage q
has gap at least q, so the actual stage move count is <=128q. Summing
dyadic q gives O(N). The finite inactive tail q<q0 costs at most its entry
M=O(q0^2), which is O(q0 N) whenever an active stage exists. If no active
stage exists, initial M<=N^2/4<=q0 N/2. Consequently

    sup_binary-input W(word_N,input) <= C N               (DE4.1)

with one absolute, albeit enormous, constant C for all N. This is a real
fixed word statement, not a per-input expected-word statement.

Now give the input distinct ranks 0,...,N-1 and put

    Qrank = sum_keys (physical-position - key-rank)^2.

Threshold coarea gives exactly Qrank=2 sum_(tau=1..N-1) M_tau. Every
threshold evolves under the SAME complete word. Thus stage q ends with

    Qrank <=64(N-1)q^2.

An ordinary inverted exchange of physical gap g and numeric rank span
delta decreases Qrank by exactly 2g delta. Therefore the actual events
of one active stage satisfy

    sum_events delta <=128 N q,
    #{events with delta>=epsilon q} <=128 N/epsilon.      (DE4.2)

The entire word has O(log N) stages, so its thick moves are
O(N log N / epsilon), independent of the O(log q) mixers per stage.
The inactive finite tail contributes only O(N), with an absolute fixed
constant. This is a shared same-input budget, not separate optimization
of individual threshold runs.

For completeness the ordinary baseline cost is O(N log^2 N), including
scans. At an active entry Qrank=O(Nq^2), so the ordinary rank footrule is
O(Nq), and remains so during the stage. In a complete g-pass, sort the
keys separately on each runner. Its target-to-current footrule is at
most twice the global rank footrule (runnerwise monotone matching
minimizes L1 distance to global key ranks). Kendall distance is at most
this runner footrule, giving W_g<=2F/g=O(N). The first stage has g>=N/2
and the same conclusion from F<=N^2. The finitely many inactive tail
scales have O(N) cost with a constant depending only on q0. Hence all
ordinary moves and comparisons are O(N log^2 N).

## DE5. The remaining ordinary problem

The fixed support's bounded codegree permits the forbidden-poset unit
pool theorem to give O(N) for an arbitrary wholly numeric-unit prefix.
It does not give O(N) for units interleaved with nonunits. Bounded-span
microhistories on stars already forbid that inference without complete
pass constraints. Here each gap occurs just once, and each complete pass
permanently preserves its order; repeated-spoke microstar schedules are
not executions of this word. The open target is a SAME-HISTORY estimate
for the remaining delta<<q exchanges, using this one-acquisition rule and
the directed expansion. Neither (DE4.1), (DE4.2), nor codegree alone is
claimed to pay them.

## DE6. A same-word ordinary exponential displacement tail

The directed height argument gives more than its quadratic corollary.
There are absolute constants c,C>0 such that, at the exit of every active
stage q and for every rank threshold K,

    #{LOW positions i >= K+tq} <= C q exp(-ct),
    #{HIGH positions i < K-tq} <= C q exp(-ct),  t>=0.     (DE6.1)

Here LOW means original ordinary rank <K. To check the first inequality,
on runner r the number of LOWs beyond the cutoff is at most

    (A_r-K/q-t+1)_+ <= (A_r-mean A-t+3/2)_+.

The integral of the geometric height tail in DE3 bounds the sum of these
positive parts by Cq exp(-ct). The distance from median to mean is an
absolute constant, since the integral of the two median tails is
bounded. HIGHs use the lower tail and the identical runner calculation.
No threshold is independently rescheduled.

For an ordinary key of rank k whose position p obeys p-k>=2tq, every
integer K in (k,k+tq] counts that same key in the first set of DE6.1.
For t>=1 there are at least tq/2 such thresholds. Summing (DE6.1) over
all K, and doing the reflected calculation for negative displacement,
therefore proves

    #{keys: |position-rank| >= 2tq}
         <= (C N/t) exp(-ct),  t>=1.                     (DE6.2)

In particular, for another pair of absolute constants,

    sum_keys exp(c |position-rank|/q) <= C N,
    sum_keys |position-rank|^p <= C^p p! N q^p, p>=1,     (DE6.3)
    max_key |position-rank| <= C q log(2N).

This is a genuine ordinary, simultaneous-rank conclusion of this fixed
word. It is stronger than deriving only a polynomial tail from Qrank.
Moreover every inverted exchange weakly decreases
sum_keys phi(position-rank) for every convex phi: the two-point Monge
inequality applies to positions i<j carrying ranks a>b. Consequently the
exponential-moment bound at scale 2q remains true throughout the next
stage q, with the same physical scale 2q. This does not by itself count
small-delta exchanges: relabeling two almost equal ranks can have very
small convex-potential decrease even at physical gap q.

## DE7. Ordinary price of arbitrary long complete passes

Let d_x=|position(x)-rank(x)| at entry to any complete g-pass. Its exact
move count is the number of inversions of the entry lists on the g
runners. An inverted entry pair at i<j with ranks a>b satisfies

    j-i <= |i-a|+|j-b|.

Charge the pair to the endpoint x with larger d_x, breaking ties in a
fixed way. Its other endpoint is on the same runner within distance
2d_x. There are at most 4d_x/g such positions, and a charged endpoint
necessarily has d_x>=g/2. Therefore, without any matching premise,

    W_g <= (4/g) sum_(x:d_x>=g/2) d_x.                    (DE7.1)

If the current state satisfies the exponential moment in DE6 at scale
h, this gives, for g>=h,

    W_g <= C N (1+g/h) exp(-c g/h).                       (DE7.2)

The bound applies to each COMPLETE insertion pass, not to separately
invented microstates, and the entry exponential moment remains available
after any earlier inverted exchanges. Consequently, in a stage starting
with the scale-h exponential moment, any collection of at most P extra
complete passes with gaps at least C h log(2P) costs O(N) in total. This
pays all sufficiently long parent calls of a finite matching compiler:
when P is polylogarithmic in q and h=2q, parent gaps >=Cq loglog(3q)
have actual ordinary total O(N) per stage, regardless of their numeric
rank spans. The cost of acquiring these parents is not silently deleted;
it is paid by (DE7.1) using the same ordinary input's displacement tail.
An independent fresh exact-rational check covered every permutation at
N=2,...,8 and every g<N: all 316646 entry profiles satisfied DE7.1.
This is a check of the new universal inequality, not a frozen verifier.

## DE8. Explicit growing relation exclusion in the same fixed word

The following strengthens DE2, and is the selection used for subsequent
repeat-pair traffic bounds. Write u=1+log q and set

    L(q)=max{4, floor(u/[1024 log u])}, q>=q0.

Replace DE2's four-term exclusion by exclusion of every nontrivial
integer signed relation with total coefficient length <=L(q) involving
the new gap with nonzero coefficient. All older nonanchor gaps and ALL
dyadic anchors may participate. Internal cancellations are removed;
pure anchor relations themselves remain allowed. This is not a graph
girth assertion: commutators have identically zero coefficients and are
not forbidden.

Here are explicit bounds making the selection genuinely computable.
In a relation under consideration all nonanchor entries have size <2q,
and total coefficient length <=L. Thus the sum of its anchor entries has
absolute value <=2Lq. Remove zero-sum anchor submultisets. In the remaining
anchor multiset, with m<=L terms, the largest anchor H satisfies

    H <= 2^(m-1) |signed anchor sum| <= 2^L L q.          (DE8.1)

For the elementary first inequality, merge equal-sign identical powers
of two. An opposite-sign cancellation at any point would exhibit a
zero-sum original submultiset, already removed. After merging, the two
signs have disjoint binary supports. At most m-1 terms below the largest
power can approach that power to within less than H/2^(m-1). Additional
terms on its own side only increase the difference. This proves the
bound and explains why an arbitrarily large canceling anchor cannot
defeat the finite search.

Only anchors <=2^L Lq therefore need inspection. Along with all selected
gaps at scales <=q, their count is safely bounded by

    M <= 2^20 u^2.

The number of forbidden values is at most

    4L (2M+1)^L <= q^(1/4) < q/32, q>=2^1024.          (DE8.2)

For L=4 the logarithm of the first expression is at most
log16+4 log(2^21 u^2+1)<(u-1)/4 at u>=1+1024 log2.
When L>4, insert L<=u/(1024 log u) and
log(2^21 u^2+1)<=5 log u; the resulting bound is even smaller.
These inequalities are monotone beyond the stated lower endpoint.

The same conditional-character-mean and Azuma argument of DE2 now
applies with an even smaller excluded fraction. Choose the
lexicographically first admissible small-bias tuple under this stronger
test. This defines a single infinite computable input-independent
family, not separate good words for each input or rank threshold.

Consequently every nontrivial relation in the full support containing
any mixer has length greater than L(q_max), where q_max is the largest
scale of its participating mixers. Indeed that largest-scale mixer was
selected last among the participating nongenerators and tested against
all smaller-scale mixers and all anchors. This is the actual joint
premise needed by repeat-pair separation; it holds even when the other
participating phases are arbitrarily far away in the sorting word.

This explicit selection validates the growing-relation premise of
DT7--8 in `scratch-joint-history-oct19-dissociated-band-traffic.md`:
group stages by exp(2^j)<=q<exp(2^(j+1)), choose tiny spans
K_j=floor(epsilon*(min_group L-2)/4), and retain ONE first-pair charge
per entire group. The actual tiny-mixer fee is then

    W_tiny <= O(N log N/loglog N)+epsilon W_total.

All dyadic-anchor phases cost O(N log N) by DE4's shared footrule entry
bound. Together with DE4 thick traffic, this pays a growing tiny-span
part of the actual ordinary word. Mesoscopic spans K_j<<delta<<q remain
outside these bills; this last display is not an ordinary whole-word
upper bound by itself.

## DE9. A pointwise cheaper matching implementation for the moves problem

Root's complete all-word reduction
`scratch-root-oct19-all-word-matching-move-reduction.md` applies to this
actual word. Replace each original g-pass by recursively acquiring 2g
and 3g before g, skipping already acquired gaps and gaps >=N. All these
comparisons stay within the original g-runners. The block ends in the
same g-sorted array as the original pass. Every exchange decreases the
entry runner inversion count by at least one, so its total move count
is at most that of the original complete insertion pass, pointwise for
EVERY input. Every implemented pass now starts 2g- and 3g-held and hence
has matching successes. The original stage checkpoints are identical.

Consequently the matching word retains DE4's whole binary O(N), ordinary
thick O(N log N/epsilon), DE6's exponential displacement checkpoints and
DE7's actual long-pass price. Its ordinary total moves remain at most
the O(N log^2 N) baseline. This is a legitimate moves-only variant;
the number of acquired parent passes, and therefore comparisons and
scans, can increase. They are not silently charged to the old pass count.

For this matching implementation Root's success-component coalescence
theorem additionally pays ALL successful exchanges joining distinct
components at pass entry by N floor(log_2 N). Original-key components
always occupy exactly their original physical site sets. Charging a
cross-component matching edge to its smaller old component makes the
charged key's component size at least double after that complete pass.
The result is a whole-history O(N log N) bill, not a fresh stage budget.

One restriction must be kept explicit: the expanded parent support has
unavoidable short 2/3 relations. The original DE2/DE8 geometry cannot
be asserted for every individual compiled gap. The finite-N tube
selection in `scratch-route-global-construction-oct19-matching-expander-compiler.md`
addresses bounded codegree between distinct rough cores; original-core
relation separation must be used in that form. Ordinary internal work
inside old success components is still unpaid, and none of these
reductions alone closes the final asymptotic gap.

## DE10. One fixed order for polynomially many one-child interval sources

The mixer order is additional design freedom: the expander endpoint,
displacement moments, global gap support and dissociation estimates do
not depend on it. The following selection replaces the ASC prototype.
It is an actual input-independent whole-word choice, although its new
cost conclusion applies only to the explicitly described source class.

Put u=1+log q and d=|B_q|. Form a family F_q of total orders on B_q:

* sort a by (v+t a) mod q, for odd 1<=t<q and 0<=v<q;
* sort a by 2t(a mod m)-floor(a/m), breaking ties by a, for
  1<=m<=q and integer -q<=t<=q.

There are at most 4q^2 such orders. This includes quotient/residue
priorities, which need not be affine permutations modulo q. Duplicates
may be removed. These are orders of the selected colors, not assertions
that an arbitrary coordinate relabeling preserves a physical Shellsort
execution.

For each order in F_q, view an execution permutation sigma of B_q as
priorities on its d sorted sites. Its Cartesian tree has the earliest
site at the root and recursively does the same on the two sides. There
exists a sigma_q for which EVERY one of these trees has height at most

    2 k_q,  k_q=ceil(32u/log u).                              (DE10.1)

Here and below height counts vertices. To prove existence, choose sigma
uniformly. For a fixed site, its ancestors on either side are contained
among the successive record minima obtained by scanning outward from
that site. Each side's count is dominated by the record count R_d of a
uniform random permutation, whose generating function is

    E z^R_d = product_(j=1)^d (1+(z-1)/j)
             <= exp((z-1) H_d).

Consequently P(R_d>=k)<=(e H_d/k)^k when k>=H_d. Since d<=1024 log(8q)+1,
H_d<=log u+8. For u>=1+1024 log 2 one has

    32 sqrt(u) >= e log u (log u+8),

first by direct substitution at the endpoint and then by logarithmic
derivatives: 1/2 > 1/log u+1/(log u+8). Thus k_q/(eH_d)>=sqrt(u), and
the tail is at most exp(-16u). A union over two sides, d sites and at
most 4q^2 orders is less than one quarter. The height conclusion follows because
every root-to-site path is the union of its left and right ancestor
records.

Impose one additional, stronger family of tests on the SAME sigma_q.
Let H_q contain the increasing-a order, all affine modular orders with
odd 1<=t<=d and arbitrary v, and the quotient/residue priorities
2t(a mod m)-floor(a/m) for 1<=m<=d and arbitrary real t. Only distinct
total orders are kept; ties use a. There are at most 4d^3 of them:
for a fixed affine slope, varying v gives at most d cyclic rotations;
for fixed m the d affine functions of t have at most choose(d,2)
crossing parameters, so even retaining separate tie orders gives at most
d^2+1 total orders. Every tree from H_q must have height at most 2h_q,
where, writing hcount=|H_q|,

    h_q=ceil(log_2(16 d(d+1) hcount))
       =O(log d)=O(loglog q).                              (DE10.1a)

For the same record count, E 2^R_d=d+1 exactly, so Markov and a union
over two sides of d sites in hcount orders give failure probability at
most 2d(d+1)hcount/2^h_q<=1/8. Thus this test and all the previous tests hold
simultaneously with positive probability. The finite search for the
lexicographically first sigma_q satisfying BOTH tests is an unambiguous
computable selection. No extra gap or scan is added. The real-slope
family is still a finite computable test: its critical parameters are
rational pairwise crossings. This is a priority selection only; an
actual-source certificate is still needed for every coordinate frame.

The operational consequence is precise. Suppose a genuine actual source
has an active color interval in one F_q order; the earliest executed
color in that interval is its next successful pivot; after that pivot
the remaining possible successful colors lie in ONE of the two open
subintervals; and colors outside that surviving interval are inert for
the remainder of this source. Then the actual successful pivots follow
one Cartesian-tree branch. Restricting the initial color interval only
contracts/deletes ancestors in the same tree. Thus this source has at
most 2k_q active phases. If every active phase costs at most C N, its
complete stage cost is at most

    2 C N k_q = O(C N log q/loglog q).                        (DE10.2)

This is simultaneous over all sources satisfying the stated actual
one-child premise in any listed order, including either left or right
survivors selected adaptively by the input. It therefore improves the
worst order for these parametric source families using ONE fixed word.
The full finite certificate DR1--DR5 in
`scratch-joint-history-oct19-descending-row-one-child.md` supplies this
premise for ANY two individually decreasing rows with their vertical
q-order held. It includes all Catalan interleavings and all boundary
events, not only an affine interior reflection approximation. Its
surviving original-offset color set is an interval in increasing a.
The stronger test (DE10.1a) therefore gives the actual ordinary bound

    W_stage <= 2 q h_q = O(N loglog q)                     (DE10.3)

for this entire input class, using the same fixed whole-word choice
that simultaneously retains (DE10.2) in all the other coordinate orders.
The affine AS5--AS9 certificate in
`scratch-joint-history-oct19-ascending-affine-stage.md` is a special case.

It does not assert that a general DE history has the one-child premise.
An arbitrary affine coordinate relabeling alone is not an actual-source
certificate. Paying the ordinary mesoscopic history still requires a
common mechanism beyond (DE10.2).

## DE11. Strong same-stage relations in the live support

Adopt the additional finite selection test LR1--LR3 from
`scratch-root-oct19-local-relation-selection.md`. With u=1+log q put

    L_loc(q)=max(4,floor(2^(-24) u)).

In addition to all DE8 tests, forbid every nontrivial signed relation of
total coefficient length at most L_loc(q) containing the newest mixer
with nonzero coefficient, all other mixers from this SAME stage, and
arbitrary dyadic anchors. Pure anchor relations are allowed. Select the
lexicographically first tuple satisfying both tests and the old Fourier
gate, and then apply DE10's fixed priority tests to this new tuple.

The referenced coefficient-multiset count gives a local forbidden set
of size <exp(u/8)<q/64; the global DE8 set is <q^(1/4)<q/64. Their union
still leaves the same DE2 conditional-bias/Azuma construction applicable.
No gap or scan is added. This is an explicit change to the support
definition, not a property asserted for the old lexicographic tuple.

All global DE2--DE9 estimates persist. In addition, a single stage plus
any dyadic anchors has no nontrivial mixer relation of length at most
L_loc(q)=Theta(log q). RC1 in
`scratch-route-transport-word-oct19-moving-rank-cache.md` therefore applies
to physical site pools of size q^epsilon for some fixed epsilon>0.
RC5's complete bounded-span stage theorem has the corresponding fixed-
power growing range. Across multiple arbitrary stages only the older
global DE8 length is available; the stronger parameter is not substituted
into SCC's multi-stage group bill. This support enhancement still needs
the ordinary large-component/mesoscopic production to be paid.

## DE12. Separated gaps and a terminal-independent large-gap graph

Make the following further computable enhancement to the live tuple.
First adopt LR4--LR5's weighted test in
`scratch-root-oct19-local-relation-selection.md`, in addition to DE8
and DE11. For largest mixer scale q=2^J, an old mixer at scale 2^j
has coefficient cost 1+J-j; anchors have cost one. No relation involving
the new mixer may have weighted length <=max(4,floor(2^(-32)(1+log q))).
The referenced generating-function estimate excludes <q/64 candidates.
This does not replace the old unweighted DE8 guarantee.

Put d(q)=ceil(1024 log(8q)) and

    r(q)=floor(q/[2^20 d(q)]).

At each draw of a mixer offset a, also exclude offsets within distance
less than r(q) from 0, q, and every previously chosen same-stage offset.
There are at most d(q)+1 such forbidden intervals. Their total size is
at most 2(d(q)+2)r(q)<q/2^18. The original global, local, weighted, and
spacing tests therefore remove fewer than

    (3/64+2^(-18))q < q/20

candidates in total. The conditional Fourier mean distortion is at
most 1/19<1/16 (the deleted fraction divided by the remaining fraction).
In the
original projection/Azuma proof,

    1/(2 sqrt(2))-1/16 > 1/4,

so the same d(q), Fourier threshold 1/2, and exponent 1/128 still work.
Select the lexicographically first tuple satisfying all these support
tests and the Fourier gate, and then apply DE10's two priority gates.
No pass or scan is added. All previous caps and actual-history premises
remain valid. This is a new tuple definition, not an automatic property
of the earlier lexicographic tuple.

The benefit is geometric. At a fixed stage the gaps lie between q+r(q)
and 2q-r(q) and are mutually separated by at least r(q). The anchor q
has the same separation from those gaps. The function r(q) is
nondecreasing along active dyadic scales: d(2q)<=d(q)+711<4d(q)/3,
and the unrounded ratio consequently grows by at least 9/8. Across
adjacent stages their common boundary anchor gives the same minimum
separation; nonadjacent stages have still larger separation. Therefore,
for any active dyadic H, distinct support gaps >=H are separated by
at least r(H).

Let G_H have all physical edges whose gaps belong to this support and
are >=H. If I is ANY consecutive interval of integer sites with

    |I|<min(H,r(H)),

then I is independent in G_H, and every outside vertex has at most two
neighbors in I. Indeed all possible neighbor distances on either side
lie in an interval of width <r(H), containing at most one selected gap.
Both claims concern the literal physical distance graph; no runner
relabeling or rank projection is used.

For a fully sorted terminal array, the physical sites of a consecutive
numeric-rank block are exactly such an interval. RC10 in
`scratch-route-transport-word-oct19-moving-rank-cache.md` uses this
terminal independent set to remove the fresh N term from a full-history
large-gap cache estimate. All intervening outside hooks are still kept.

## DE13. Recent-scale relation selection in the live word

Adopt LR7--LR8 from
`scratch-root-oct19-local-relation-selection.md` as a further support
selection test, in addition to ALL tests of DE8, DE11, and DE12. At a
new mixer of stage q set

    u=1+log q,  b=1+log log(eu),
    L_win(q)=max(4,floor(2^(-32)u/b)).

Forbid every nontrivial signed relation involving that newest mixer
with nonzero coefficient, total coefficient length <=L_win(q), other
mixers ONLY at scales s in [q/u^64,q], and arbitrary dyadic anchors.
Pure anchor relations and net-cancelled mixer terms remain allowed.
Select the lexicographically first tuple satisfying ALL these support
tests and the old Fourier gate; then select DE10's fixed priority.

The referenced finite coefficient-multiset calculation bounds this
additional exclusion by exp(u/8)<q/64 uniformly from the active cutoff.
The four relation tests and spacing therefore exclude less than

    (4/64+2^(-18))q <q/15.

Their conditional Fourier mean distortion is <1/14, and
1/(2sqrt(2))-1/14>1/4. The same d(q), Fourier threshold 1/2, and
Azuma exponent 1/128 still prove existence. No request or scan is
added, and every earlier word-cost theorem retains its premises.

For any actual recent window [s,q] with
s>=q/(1+log q)^64, its union of stage supports and all dyadic anchors
has common nontrivial mixer relation length >=L_win(s). In particular
RC13's finite horizon q down to q/polylog(q), with the fixed power
used there, has length Theta(log q/logloglog q), once fixed finite
cutoffs are absorbed in constants. RC1's site-pool range inside that
ONE same-history window grows to exp(c logq/logloglogq).

This is a change to the live tuple; it is not a property asserted for
an older lexicographic support. It does not replace the global DE8
unweighted bound across arbitrarily separated stages, and it is not
automatically inherited by the 2/3-parent compiler. The actual large
cyclic-core and logarithmic numeric-span bills are still unpaid.

## DE14. Live priority: metric tree plus broad coordinate tests

The support is exactly DE13. Replace the earlier DE10 PRIORITY choice
by the following one, using MW1--MW6 in
`scratch-joint-history-oct19-metric-one-child-linear.md`. No support or
pass is added. The previous stronger O(log d) height gates for every
small-parameter H_q frame are not retained by this new definition.

Build the metric tree on the selected offsets: in a physical search
interval choose the available offset closest to its midpoint (with a
fixed numeric tie rule), then recurse on the two open child intervals.
Let d=|B_q| and use the integer upper bound

    J=2 ceil(log(2^21 d)/log(4/3))+3.

The factor 2^21 absorbs the floor in r(q)>=q/(2^21d). The two-level
metric-width contraction bounds this tree's vertex height by J.
Require that every ancestor executes before all its descendants.

For a uniform random permutation of its d vertices the ancestor event
has exact probability 1/product_v s_v, where s_v is subtree size.
The coarse AM--GM lower bound J^(-d) can be improved using the
actual metric intervals, as proved in MW6c--MW6e. Put

    C_met=36*2^21.

For widths in [2^b r(q),2^(b+1) r(q)), any ancestor chain has at
most six nodes by the two-level 3/4 contraction. Their interval
multiplicity is at most six, so the sum of these widths is <=6q.
There are <=6q/(2^b r(q)) nodes in the class, each with subtree
size <=2^(b+2). Consequently

    sum_v log_2 s_v <=36 q/r(q)<=C_met d,

and the ancestor event has probability at least 2^(-C_met d).
This uses the literal spatial intervals, not height alone. Let R_d
be the record-minimum count with exact generating function

    E z^R_d=product_(j=1)^d[1+(z-1)/j].

Define k_q as the least integer k in {1,...,d+1} satisfying

    8 q^2 d P(R_d>=k)<2^(-1-C_met d).                  (DE14.1)

Both sides of DE14.1 are exactly computable rationals, and k=d+1
is a finite fallback. The union bound for DE10's unchanged family F_q
(at most 4q^2 coordinate orders) says that failure of any Cartesian
height <=2k_q has probability less than half the ancestor-event mass.
Thus a priority satisfying BOTH conditions exists. Select the
lexicographically first such priority as the live word order.

MW6c--MW6e give the uniform asymptotic bound

    k_q=O(log q/loglog q)=o(log q),                    (DE14.2)

with the finite definition covering the fixed initial range. Every
genuine actual one-child source in any F_q coordinate order retains
the 2k_q phase bound. The tree in the ordinary ASC offset order is
the metric tree itself, so its height is <=J=O(log d).

For the entire genuine two-DESC-row vertically q-held DR bank,
MW1--MW3 now give the stronger ACTUAL ordinary stage fee <=8q for
this SAME priority, including inert pivots and all finite boundaries.
This upgrades DE10.3's O(q loglog q) class bound to O(q). MW7 also
pays any inherited physical offset subinterval of length m by 18m,
so aligned numerically ordered DR populations with total window
length q have actual SAME-history total fee <=18q. No fresh ambient
q is charged for each population. It does not
assume that arbitrary ordinary rows are one-child. Their multi-branch
shared history is still the unresolved ordinary fee.

All support-dependent endpoint moments, binary bounds, thick-event
payments, RC9--RC15 transfer inequalities, and relation/spacing
conditions remain valid because those proofs do not depend on the
execution order of the selected stage mixers. Earlier DE10.1a's
additional small-frame simultaneous gates are historical properties
of the older choice, not claims about the present DE14 priority.
