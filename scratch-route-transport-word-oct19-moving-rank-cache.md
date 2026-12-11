# Small rank sets moving through the actual directed-expander word

2026-10-19. This concerns the ORIGINAL nonmatching DE word, with its live
DE8 selection and DE10 priority. The priority is immaterial to the
statements below. It gives a common fee for actual internal exchanges
across many complete passes, retaining the external membership edits.
It does not yet absorb those edits into a new ordinary worst-case bound.

## RC1. Physical support on small sets

Let S consist of dyadic powers and distinct additional mixer gaps. Suppose
every signed relation of total length at most L has coefficient zero on
EVERY mixer after identical terms are cancelled. Pure relations among
the dyadic powers are allowed. For every K-point set A of integer sites,

    L >= 64 log(2K)  implies  e_S(A) <= 2 K log_2 K.          (RC1)

Here e_S counts unordered distinct physical edges with distance in S.
The logarithm in the condition is natural. The conclusion is uniform in
the ambient interval and the number or size of the mixer gaps.

First the graph of ALL dyadic distances has e(A)<=K log_2 K. Split A into
its two parity classes. Internal edges scale to the same problem, while
the only odd distance is 1, giving at most twice the smaller class size
crossing edges. For p<=1/2, binary entropy satisfies H_2(p)>=2p, so

    k0 log_2 k0+k1 log_2 k1+2 min(k0,k1) <= K log_2 K.

If only one parity is occupied, divide all differences by their common
power of two until a genuine split occurs. Induction on K then applies.

The same edge bound holds for a finite subset of the Cartesian product
of this dyadic integer graph with any finite number of ordinary integer
lines. Indeed, in each coordinate fiber of size m its internal edges
are at most m log_2 m. For the uniform random point X of A, summing these
fiber bounds gives

    e(A)/K <= sum_i H(X_i | X_(all other coordinates))
            <= H(X)=log_2 K.                               (RC1.1)

The last inequality follows by conditioning each term on all earlier
coordinates only and using the entropy chain rule.

It remains to reduce a general induced graph to small-diameter pieces.
Work in its current nonisolated induced remainder and set
R=ceil(8 log K). Around any nonisolated root form the graph balls B_r,
using current degrees for volume. From volume(B_0)>=1 and total volume
<=K^2, some 0<=r<R has

    volume(B_(r+1)) <= K^(2/R) volume(B_r)
                    < (4/3) volume(B_r).

Every edge leaving B_r is counted in the shell's volume. Its cut thus
has at most one third of volume(B_r) edges, whereas B_r has at least
one third of that volume internal edges. Remove B_r and continue. The
total number of cut edges is at most the total number retained inside
the pieces. Every piece has a root-path tree of radius at most R.

Lift a piece as follows. Along a tree path record the signed number of
uses of each mixer. For a non-tree edge the resulting closed walk has
length at most 2R+1<=L, so all its mixer coefficients vanish. The mixer
coordinates are therefore consistent on every edge of the piece. Give
the remaining coordinate to the physical position minus the sum of
mixer gaps times their coordinates. A mixer edge changes just its unit
coordinate; a dyadic edge changes just the remaining coordinate by its
dyadic length. The lift is injective because the original physical
position can be recovered. Thus (RC1.1) bounds every retained piece,
and the cut/retained inequality proves (RC1). The stated 64 log(2K)
condition leaves more than enough room for the integer roundings.

For DE8, take any consecutive group of stages whose mixer scales all
have L(q)>=L. Its actual gap support satisfies RC1's hypothesis. A
relation that has a nonzero mixer coefficient would contradict DE8 at
the latest selected mixer in that relation. The dyadic-anchor relations
are exactly the allowed background in the lift. In particular K can
grow as exp(c L), rather than only linearly with L.

## RC2. Membership edits pay a whole-history edge pool

Consider ANY history of exchanges using this support. Divide the global
numeric ranks into disjoint consecutive blocks, each of size at most K.
For each block I, its keys occupy a changing physical set A_I of fixed
size |I|. A swap with exactly one endpoint rank in I replaces one member
of A_I; call this one membership edit of that block. Let M be the total
number of such edits over all blocks and the entire chosen history.
An exchange between blocks contributes two edits.

Suppose every fixed physical edge is used at most t times in the part
of the history being counted. Then its actual internal exchanges obey

    W_internal <= C t (N+M) log(2K),                        (RC2)

provided L>=64 log(4K). This is a whole-history statement, not a new
initial pool for every pass.

For each I, cut its time line into epochs with |I| membership edits,
allowing a final shorter epoch. During an epoch its set of physical
sites is contained in a union of at most 2|I| sites. RC1 bounds all
distinct internal edges occurring there by C |I| log(2|I|). Multiply by
t and sum at most 1+M_I/|I| epochs. Summing over I gives (RC2), since
sum_I |I|=N and sum_I M_I=M. Nothing assumes that an outside hook is
inert; every such hook is explicitly included in M.

## RC3. Actual insertion passes give a bounded-multiplicity remainder

In an ordinary complete g-insertion pass, call an insertion long if its
held key makes at least t leftward g-steps. Discard its swaps. Every
fixed adjacent physical g-edge is now used fewer than t times in this
pass: an insertion crossing that edge must start at one of fewer than
t runner sites immediately to its right. Every insertion start occurs
once. Since every DE gap is executed once, the retained part of the
whole group has physical-edge multiplicity at most t.

This discarding has a genuine small actual price. NC1--NC4 in
`scratch-route-global-construction-oct19-nonmatching-coalescence-fee.md`
prove from DE6's persistent displacement moment that for every actual
pass in stage q the key participation degrees d_x satisfy

    sum_x exp(c d_x) <= C N.

The sum of the lengths of long insertions is at most
sum_(d_x>=t) d_x, because the held key's leftward steps are part of its
actual participation count. Consequently for a group with P passes,

    W_long <= C N P (t+1) exp(-c t).                        (RC3)

Choosing t=C' log(2P) makes W_long<=C N. For DE scale groups with
P=O(log^2 Q), this is t=O(loglog Q). This removes a concrete set of
actual swaps; it does not replace the insertion process by a matching
process or assume a cost-preserving synthetic microhistory.

## RC4. The resulting actual numeric-span transfer

Apply RC2 to the retained exchanges of RC3, and include ALL exchanges
when counting membership edits. Choose the rank-block boundary offset
uniformly from {0,...,K-1}, with end blocks truncated at ranks 0,N-1.
For a fixed actual exchange of numeric span delta, the probability that
it crosses a block boundary is min(delta/K,1). The input, word, actual
trajectory and the long-insertion deletion are fixed before choosing
this offset. Hence averaging the exact same history yields

    sum_(retained events) (1-delta/K)_+
      <= C t log(2K) [N+sum_(ALL events) min(delta/K,1)].    (RC4)

In particular, for D<=K/2,

    W_(retained,delta<=D)
      <= C t log(2K) [N+sum_ALL min(delta/K,1)].             (RC4.1)

The sums here are over the complete chosen group of phases on ONE input.
This exposes the exact unpaid transport price: a larger-span outside
exchange can replace membership in several small-rank pools. Its price
is logarithmic in K after amortization, rather than K for each edit,
but it is not free. Substituting only the stage Q budget would give a
term of order N q/K and does not by itself close ordinary mesoscopic
traffic. The next step must use the same rank-tree/time history to pay
these weighted edits, or change the whole word so their reuse is limited.

RC1--RC4 use the original DE8 support. Applying them to the full 2/3
parent compiler requires a different background edge theorem and new
short-relation selection; those statements are not being imported here.

## RC5. A growing bounded-span phase theorem

There is a direct positive consequence when the complete actual history
under consideration has numeric spans at most D. Suppose its physical
edge multiplicity is at most t, and choose K with

    K >= 4(C t log(2K)+1) D,
    64 log(4K) <= L,                                       (RC5.1)

where C is the absolute constant in RC4. Then RC4, with no deletion,
absorbs its own weighted membership term and gives

    W <= C' N t log(2K).                                  (RC5)

Indeed its left side is at least (1-D/K)W and its weighted edit sum is
at most (D/K)W. Condition RC5.1 makes the combined coefficient at most
one quarter. Taking K=O(t D log(2+tD)) when the second condition allows
it yields W=O(N t log(2+tD)). No terminal sorting assumption is needed.

If long insertions are discarded as in RC3, and ALL actual exchanges
still satisfy delta<=D, the same absorption includes their contribution
to the edit sum. It gives

    W <= C' N t log(2+tD)+C' W_long.                       (RC5.2)

For a DE group with P passes this is

    W = O(N log(2P) log(2+D log(2P))),

whenever log(D log(2P) log(2+D log(2P))) is at most a sufficiently small
absolute multiple of L. Thus the allowed D can grow exponentially in
L, rather than being restricted to a fixed unit-span class.

For the literal two-row bank N=2q, every g=q+a comparison is a matching
and every physical edge is used at most once. In this case t=1, and ANY
actual q-held stage whose exchanges all have delta<=D costs O(N log(2D))
under the same growing-D relation condition. This does not assume two
decreasing rows. The two-DESC-row theorem instead handles unbounded
spans through the distinct one-child mechanism.

For a mixed history with larger-span exchanges, (RC4) retains their
weighted edits; they cannot be deleted before invoking RC5. In
particular RC5 is not being asserted for the thin subhistory obtained
by removing arbitrary larger-span events from a general execution.

## RC6. A general interpolation for edge-once histories

The moving-set argument has a separate consequence that needs only
bounded physical codegree, not DE8. Let every pair of sites have at most
C common neighbors in the allowed physical graph, and let the actual
history use every physical edge at most once. It may be any prefix and
need not sort. Put S=sum_actual delta. Then

    W <= C_C (N+sqrt(N S)).                               (RC6)

In particular an entire actual history with delta<=D obeys W=O_C(ND).
This last conclusion is NOT asserted for an arbitrary selected bounded-
span subhistory with its outside edits omitted.

For completeness, double counting common-neighbor triples gives the
standard induced-edge estimate e(A)<=C_C |A|^(3/2). Applying the same
epochs as in RC2 yields internal events <=C_C (N+M) sqrt(K). With a
uniformly shifted rank partition, all events decompose exactly into
internal events and cross-block edits, whose expected count is

    H_K=sum_actual min(delta/K,1) <= S/K.

Since M=2H_K, it follows that

    W <= C_C N sqrt(K)+C_C sqrt(K) H_K+H_K
      <= C'_C (N sqrt(K)+S/sqrt(K)).                      (RC6.1)

Choose K comparable to max(1,S/N) when this is at most N. If S/N>N,
the static whole-graph bound W<=C_C N^(3/2) gives RC6 directly. Finally
S<=D W in the bounded-span case, and the quadratic inequality from RC6
gives W=O_C(ND).

Equivalently, writing E=sum_actual(delta-1), so S=W+E, solving the same
quadratic gives the actual rank-excess interpolation

    W <= C_C (N+sqrt(N E)).                               (RC6.2)

Thus an edge-once bounded-codegree history with E=O(N) has O(N) total
exchanges, even when some individual spans are large. This retains the
entire history and does not try to bound ordinary inversions from a
few missing-gap defects.

This identifies why the repeated-spoke microhistory does not contradict
the estimate: edge-once is an explicit hypothesis. A compiled matching
word has this hypothesis. RC6 alone is quantitatively too weak to give
a new general ordinary Shellsort order; RC1's local lift replaces the
square-root pool size by a logarithm in the range where DE8 applies.

## RC7. Unit traffic is paid by the number of nonunit events

Under RC6's bounded-codegree and edge-once hypotheses, there is also a
counting version that avoids charging the full span of an outside hook.
For every integer D>=1, the SAME complete actual history satisfies

    W_(delta<=D) <= C_C D [N+W_(delta>D)].                  (RC7)

In particular,

    W_unit <= C_C [N+W_nonunit].                          (RC7.1)

This is not a claim of constant recourse for a single nonunit event.
The initial N pool is shared over the whole history; every used physical
edge must still have multiplicity one.

To prove it, take shifted rank blocks of length K, with sqrt(K) a
sufficiently large constant (depending only on C) times D. A small-span
event is internal with probability at least 1-D/K. The expected number
of crossing events is at most

    (D/K) W_(delta<=D)+W_(delta>D).

The general cache estimate from RC6 bounds internal events by
C_C sqrt(K) times N plus twice this crossing count. The coefficient of
W_(delta<=D) on the resulting right side is O_C(D/sqrt(K)), which is
at most one quarter by the choice of K. Absorb it. Since sqrt(K)=O_C(D),
this gives RC7. If K>N, static edge density or the trivial bound
W_(delta<=D)<=C_C N^(3/2)<=C'_C ND supplies the same conclusion.

The proof retains all larger-span events as edits, priced by their
COUNT. It therefore applies to the full mixed history; it is stronger
in this respect than first deleting those events and treating the unit
part as a separate prefix. It also explains how one nonunit event may
unlock a large star while many repeated uses of the same spokes would
violate the hypothesis.

For the original DE word the analogous short-relation estimate gives
a factor O(t log(2+tD)) in place of O_C(D), plus the actual long-insertion
bill, whenever its growing-K condition is met. For an edge-once DE
variant with an appropriate short-relation background, the factor would
be O(log(2D)); no such background condition is asserted for the whole
2/3-parent support here.

## RC8. Keeping the full insertion history without a fixed truncation

RC3 can also be sharpened to an entropy price for the actual edge pools.
Divide any selected exchanges into E0 nonempty classes, each lying at
one fixed physical edge. Classes at the same edge must have disjoint
event sets; the edge/epoch classes in RC2 have this property. Let m_B be
the number of actual exchanges in class B. Then the participation-degree
tail used in RC3 implies

    sum_B m_B <= C E0 log(e+N P/E0).                      (RC8)

The classes and pools may depend on the actual history. Independence is
not assumed. To prove the estimate, remove insertion sweeps of length at
least r. Each physical edge has fewer than r remaining exchanges in the
whole group, since its gap occurs only once. A class of size at least 2r
therefore contains at least r removed exchanges. The event sets of all
classes are disjoint, so RC3's degree tail gives

    #{B:m_B>=2r} <= W_long(r)/r <= C N P exp(-c' r).

The first inequality can harmlessly adjust the factor 2 for integer
roundings. Summing the minimum of this exponential tail and E0 proves
RC8. If the number of nonempty classes is merely bounded above by E0,
monotonicity of z log(e+NP/z) gives the same statement.

Thus the dynamic rank pools have the alternative exact-history bound

    W_internal <= C A log(e+N P/A),
    A=C'(N+M) log(2K),                                   (RC8.1)

under RC1's growing-K condition. This avoids paying log P uniformly when
the occupied pools are already large. It retains the same membership
edit bill M and does not by itself eliminate the mixed-span obstruction.

## RC9. Local-relation mixed phase price with uniform constants

Use the enhanced DE11 tuple, so the support of ONE stage q, together
with all dyadic anchors, has no nontrivial mixer relation of length at
most Lloc(q)=max(4,floor(a(1+log q))), where a=2^(-24). Constants in
this paragraph are absolute, and do not depend on a later choice of
eta. Write P<=C1 log q for the number of actual passes in that stage.
The ordinary per-pass baseline gives W<=C0 N log q.

For a real D>=max(2,2 C0 log q), put K=ceil(D^2), and suppose

    64 log(4K) <= Lloc(q).                               (RC9.1)

Let U and V be the numbers of ALL actual exchanges with delta<=D and
delta>D, respectively. Then

    U <= C (N+V) log(2D)
             * log(e+N log q/[(N+V)log(2D)]).             (RC9.2)

No event of the actual mixed history is deleted. In particular V is
the COUNT of larger-span exchanges, not their total span.

Proof. Randomly shift the numeric rank-block partition of size K. The
expected number H of crossing exchanges is at most U/D+V (rounding
only changes an absolute constant). Since U<=C0 N log q and D is at
least 2 C0 log q, E H<=N/2+V. The total membership-edit count is M=2H.
RC1 and the epoch construction give at most

    A=C'(N+M)log(2K)

physical-edge/epoch classes for internal exchanges. RC8 applies to the
full insertion history with its actual participation-degree tail. The
function f(x)=x log(e+NP/x) is increasing and concave on x>0:

    f''(x)=-(NP)^2/[x(e x+NP)^2] < 0.

Thus Jensen, E M<=N+2V, and RC8 bound the expected number of internal
exchanges by C f(C''(N+V)log(2K)). Each exchange counted in U is internal
with probability at least 1-D/K>=1/2. This proves RC9.2, after absorbing
the absolute constants in P and log K. If K>N, one can equivalently
keep the truncated rank blocks; their physical site pools only become
smaller, so the same argument still applies.

For an explicit fixed exponent, choose 0<eta<=a/512 and set D=q^eta.
There is a cutoff Q(eta), depending on eta and the fixed constants C0,
C1, such that RC9.1 and D>=2 C0 log q hold for q>=Q(eta). Whenever
V<=B N at such a stage, RC9.2 implies

    W <= C (1+B) eta log(e+1/eta) N log q + B N.           (RC9.3)

Here C is uniform in eta and B; Q(eta) is not uniform in eta. This is
a conditional ordinary stage estimate, and does not assert that the
DE word has V=O(N) for every input. Letting eta be arbitrarily small
without proving that additional counting statement does not establish
a full-input little-o bound.

A growing example illustrates the quantitative range without choosing
an arbitrarily small fixed constant: D=exp(sqrt(log q)) satisfies the
conditions eventually. If V<=B N, the same actual stage then costs
O_B(N sqrt(log q) log log q). The remaining all-input question is the
large-span COUNT V in this formula; its rank mass cannot simply be
replaced by a fresh stage-by-stage bound.

## RC10. A terminal cache with no initial N pool

Use DE12, fix one actual stage q, and count only its exchanges. Keep
the ENTIRE actual suffix from that stage's entrance through the final
sorted array for the membership edits below. Let G_q be the physical
distance graph of q and that stage's mixers only; no other stages or
parent-compilation gaps are inserted into G_q.

There is an absolute C, uniform in q and in the site-set size m, such
that

    e_Gq(A) <= C m log(2m),       m=|A|.                 (RC10.1)

For small m this is DE11 plus RC1. For m above exp(Lloc(q)/128), the
maximum degree 2(d(q)+1)=O(log q) is O(log(2m)), so the trivial degree
bound proves the same statement. Integer cutoffs and the finitely many
q before Lloc is large are absorbed in one fixed absolute C. This
extends the single-stage pool bound to ALL m; it does not extend the
unweighted local relation length across arbitrary stages.

For every consecutive interval I of integer sites with k=|I|<q, I is
independent in G_q. Every outside site has at most C log(2k) neighbors
in I. Indeed if k<r(q), DE12 gives at most two. If k>=r(q), then
log(2k)>=c log q and the maximum-degree bound gives the assertion.
Here r(q)>=sqrt(q) at the fixed active cutoff and thereafter; the loose
constant c=1/2 is sufficient.

Partition numeric ranks into consecutive blocks I of size k_I<=K<q.
Let M_I be the number of membership edits of the physical site set of
I's keys in the FULL suffix; M=sum_I M_I=2 times the number of suffix
exchanges crossing the partition. Then the actual stage-q internal
exchanges admit physical-edge/epoch classes numbering at most

    A <= C sum_I M_I log(2k_I)
      <= C M log(2K).                                   (RC10.2)

In particular there is NO fresh N term.

Proof. If M_I<k_I, use the whole suffix as one epoch and run backward
from the sorted terminal array. Its terminal site set is exactly the
consecutive interval I. The union of all sites occupied during this
epoch is contained in I union B with |B|<=M_I: each reversed membership
edit introduces at most one new site. There are no G_q edges inside I;
the I--B edges number at most C M_I log(2k_I). The B--B edges number
at most C M_I log(2M_I) by RC10.1, which is no larger than the same
bound with log(2k_I). The logarithm is not in general replaceable by
log(2M_I) for the I--B contribution when k_I>=r(q).

If M_I>=k_I, divide the time interval into epochs with between k_I
and 2k_I edits each, merging the last partial epoch into its neighbor.
Every epoch's union of occupied sites has size at most 3k_I. RC10.1
gives C k_I log(2k_I) edge classes per epoch. Their sum is bounded by
C M_I log(2k_I). Empty classes can be ignored. This also explains why
one must not leave an unpaid initial partial epoch after a naive
backward partition. When M_I=0, the terminal independent interval is
the site set for the whole suffix and there are no internal G_q edges.

Applying RC8 to these classes, with P_q<=C log q ACTUAL stage-q passes,
gives the full mixed-history estimate

    W_stage,internal
       <= C M log(2K) log(e+N P_q/[M log(2K)]).           (RC10.3)

The expression is interpreted as zero at M=0. RC8's long-sweep bound
is needed only for the counted stage-q passes, which have the uniform
DE6 moment at their actual gap scale. Later hooks need no such tail
bound; they enter M exactly, including all late small-gap operations.

For a randomly shifted rank-block partition, define

    J_K = sum_ALL_actual_suffix_events min(delta/K,1).

Then E M=2 J_K. Increasing concavity of x log(e+NP_q/x), together with
the probability that a span-delta event is internal, gives for D<K

    (1-D/K) W_stage,(delta<=D)
      <= C J_K log(2K)
            log(e+N P_q/[J_K log(2K)]).                 (RC10.4)

The suffix is one genuine history from the same input and fixed word.
It is not separately maximized for different rank blocks or different
thresholds. In particular this identity transfers stage traffic to
actual FUTURE hooks, whereas RC4 allowed a fresh initial pool.

One can take K comparable to q, not just a tiny power of q. DE4 summed
over the actual later dyadic stages gives sum_suffix delta<=C N q
(with the fixed finite tail absorbed in C), hence J_K<=C N q/K. At
K comparable to q this alone recovers the baseline O(N log q), not an
improved full-input order. The new point is the exact future-hook
object in RC10.4: any further shared rank-tree or temporal payment must
price this SAME hook measure, rather than introducing a new N pool.

A fresh literal-insertion structural probe (not a frozen verifier) used
500 ordinary inputs, 69,047 suffix exchanges, and 31,430 shifted-rank-
block checks. In the 516 cases with fewer membership edits than block
keys, the reversed occupied-site union was contained in the terminal
interval plus at most M new sites; every counted internal stage edge
was in that union, and every zero-edit pool had no such edge. All
checks passed. The density, spacing selection, and entropy-price bounds
above are the all-size proofs, not inferences from this probe.

## RC11. One shared pool for all large-gap stages

There is also a genuinely multi-stage version of the terminal cache.
Fix an active dyadic H and count ALL actual exchanges with physical
gap g>=H, across the whole word at once. Suppose

    3K <= exp(L_global(H)/128),  K<min(H,r(H)).           (RC11.1)

All counted mixer scales are >=H, so DE8 makes RC1 applicable to every
pool of at most 3K sites in the ENTIRE counted support, together with
the large dyadic anchors. DE12 makes every final consecutive rank block
of size <=K independent in that support, with outside degree at most
two. The RC10 epoch proof therefore gives a SINGLE class budget

    A <= C M_all log(2K),                                (RC11.2)

where M_all counts all actual rank-block membership edits in the whole
sorting history. No new class pool is allocated for each counted stage.
RC8 uses P_H, the total number of counted passes, not a separate moment
maximum for each stage. Its random-shift consequence is

    (1-D/K) W_(g>=H,delta<=D)
       <= C J_K log(2K)
             log(e+N P_H/[J_K log(2K)]),                (RC11.3)
    J_K=sum_ALL_actual_events min(delta/K,1).

This keeps the global hook measure explicitly; it does not assert that
J_K is O(N).

The tempting next step would be to insert the DE6 span tail into (RC11.3)
and sum over H. That is not justified: one future exchange of span s is
seen by every earlier H in the interval below s, and the resulting
overlapping hook charges can recreate the old quadratic logarithm. Thus
(RC11.3) is deliberately left as a shared-history interface. It becomes
useful only after a separate terminal-hook or rank-tree argument proves
that one actual future hook is charged to O(1) (or summably many) H
levels. No bounded-span or all-input little-o theorem is claimed here.

## RC12. The terminal pool retains edit-mass entropy

In RC10 suppose additionally K<r(q), rather than merely K<q. Then the
class budget can be sharpened to

    A <= C sum_I M_I log(2 min(k_I,max(1,M_I))).          (RC12.1)

For M_I=0 the contribution is zero. All constants are absolute and the
counts M_I still include the ENTIRE actual suffix. This is the sharper
first expression that RC10 could not assert in the range K>=r(q).

If 0<M_I<k_I, the terminal epoch has union I union B, |B|<=M_I.
Spacing gives at most two I-neighbors for each vertex of B, hence at
most 2M_I cross edges, with no I--I edges. RC10.1 bounds B--B edges
by C M_I log(2M_I). If M_I>=k_I, the merged full-epoch construction
already gives C M_I log(2k_I). These are exactly the two cases in
RC12.1. RC8 can use this A without replacing it by M log(2K).

The same statement holds for RC11's ALL-large-gap pool whenever its
relation and spacing premises hold: replace M_I by membership edits
of block I over the same entire actual history. Every term uses its
actual edit mass, so sparse terminal epochs no longer pay the nominal
rank-block size. The resulting bound is

    W_counted,internal <= C A log(e+N P_counted/A).       (RC12.2)

This is an entropy of edit counts, not a Shannon entropy difference
between two static rank partitions. In particular one cannot infer a
telescoping parent-minus-child formula from the induced-edge bound:
the two parity halves of a high-dimensional cube are independent but
have many cross edges. Actual relocation, including the M_I edits,
remains essential to any cross-scale application of RC12.1.

## RC13. A finite-horizon terminal cache

The terminal-cache argument need not wait until the final 1-pass. Fix
an active stage q and an integer K<r(q)/4. Stop its cache at the exit
of a later active dyadic stage s, where

    s <= c r(q)/log(2q)                                  (RC13.1)

for a sufficiently small fixed c. If this cutoff has passed below the
active range, stop at the actual final sorted array instead. The
number of requesting dyadic stages between q and this endpoint is
O(loglog(4q)), with a uniform constant: r(q) is q divided by a fixed
constant times d(q)=Theta(log q).

At the active endpoint call a key bad when its actual displacement
has magnitude at least r(q)/8. DE6, applied to this SAME endpoint,
gives the deterministic count

    Z <= C N q^(-12),                                    (RC13.2)

after choosing c small enough. At the sorted endpoint put Z=0. This
count concerns the actual terminal keys; no independent input or
threshold maximization is introduced.

For a consecutive numeric rank block I of size k_I<=K, the good
terminal sites are contained in the integer interval obtained from I
by expansion by r(q)/8 at both ends. Its length is less than r(q)/2
(harmless rounding is absorbed at the fixed active cutoff). That
interval is independent in the stage-q graph, and every outside site
has at most two neighbors in it, by DE12. Let z_I be the number of
bad terminal keys in I, so sum_I z_I=Z.

Track the actual rank-block membership edits only from the entrance
of stage q to this finite endpoint. Write M_I for these edits and
M=sum_I M_I. The edge/epoch classes containing stage-q internal
exchanges satisfy

    A <= C (M+Z) log(2K).                                (RC13.3)

For M_I<k_I, the union of occupied sites is contained in the good
terminal interval plus at most z_I+M_I exceptional sites. The good
interval has no internal stage-q edges and outside degree at most
two; RC10.1 bounds the exceptional-exceptional edges by
C(z_I+M_I)log(2(z_I+M_I)). Since z_I<=k_I and M_I<k_I, this is at most
C(z_I+M_I)log(2k_I). For M_I>=k_I, use the same merged full-epoch
argument as RC10. Its cost is C M_I log(2k_I), independently of the
terminal state's form. Summing proves RC13.3.

For a randomly shifted rank-block partition set

    J_(q,s,K)=sum_actual_events_in_THIS_window min(delta/K,1).

RC8 and concavity give, for D<K,

    (1-D/K) W_stage_q,(delta<=D)
       <= C (J_(q,s,K)+N q^(-12)) log(2K)
          *log(e+N P_q/[(J_(q,s,K)+N q^(-12))log(2K)]).
                                                            (RC13.4)

All window events, including its later stages, remain as real hooks.
Only stage-q events are counted on the left, so P_q=O(log q) in the
participation-tail price. Zero endpoint error uses the continuous zero
convention. The small error alone contributes O(N q^(-10)), hence is
summable over all active q; it does not allocate a fresh N stock per
stage.

RC13 converts arbitrary far-future dependence into a bounded temporal
window of O(loglog q) scales. It does NOT yet close the ordinary move
bound: one actual hook can still belong to several such windows, and
the factor log(2K) in its pool price needs a shared payment. In
particular the window-count improvement is not silently multiplied by
an independent O(N) worst-case stage estimate.

## RC14. An unconditional whole-word small-span / large-count transfer

RC11 also yields a uniform mixed estimate for the COMPLETE original
DE12 word. Unlike a bound for an isolated phase, every actual event
is retained here. Let P be its total number of passes, choose

    t=ceil(C1 log(2P)),
    K=ceil(C2 D t log(2Dt)),                             (RC14.1)

for D>=1, with sufficiently large fixed C1,C2. Let H be the least active
dyadic scale for which

    3K<=exp(L_global(H)/128),  K<min(H,r(H)).             (RC14.2)

Such an H exists, depends only on D,P, and not on the input. If H is
above the actual largest stage, all events simply belong to the low
part below. For U=#ALL actual events with delta<=D and
V=#ALL actual events with delta>D, one has

    U <= C N[1+log^2(2H)] + C t log(2K) V.              (RC14.3)

Proof. Discard long insertion sweeps only for the purpose of counting
retained high-gap events. Their total actual cost over all P passes is
O(N), by RC3 and the choice of t. Retained occurrences of every fixed
physical edge have multiplicity at most t. Apply the ONE shared
terminal cache RC11.2 to ALL retained gaps g>=H. For any random shift,
the classes cost at most C t M_all log(2K). The edit measure still
counts ALL events, including the removed sweeps and every low-gap
pass. Its expectation is at most

    E M_all <=2[(D/K)U+V].

A retained small-span event is internal with probability >=1-D/K.
Consequently its high-gap part is bounded by

    C N + C t log(2K)[(D/K)U+V].

All low-gap events g<H occur in stages q<H. There are at most
C log^2(2H) such requests and each costs at most C N by DE4, so they
cost at most C N log^2(2H). Choose C2 so that the displayed coefficient
of U is at most 1/4, and absorb it. This proves RC14.3 without erasing
any outside hook or invoking a bounded-span premise on a subhistory.

The explicit DE8 length and DE12 radius imply the quantitative choice

    log(2H)<=C log(2K) loglog(4K).                       (RC14.4)

For example, with x=log(6K), take log H=C3 x log(4x), round H upward
to a dyadic scale, and enlarge the fixed C3 to dominate the active
cutoff. Then (1+log H)/(1024 log(1+log H))>=128 log(3K), while
H/[2^20 d(H)]>K. Thus all constants in (RC14.3)--(RC14.4) are uniform
in N,D; the large fixed active cutoff affects only those constants.

Writing L_D=log(2Dt), a convenient consequence is

    U <= C N [L_D log(4L_D)]^2 + C t L_D V.              (RC14.5)

In particular, if the SAME whole actual history has no event of span
larger than D, its full move count is

    W <= C N [log(2D log(2P))
                    loglog(4D log(2P))]^2.              (RC14.6)

For D bounded by a fixed power of log(2N), this is
O(N [loglog(4N) logloglog(16N)]^2), with the constant depending on
that fixed power. More generally RC14.5 is unconditional and retains
the large-span count V as a genuine same-history bill. It does not
assert a new all-input worst-case order because V remains unpaid.
The point is a single shared pool over all high-gap stages and a
quantitative growing-D estimate, rather than a new pool per stage.

## RC15. One full-history logarithmic numeric-span payer

RC14 implies a useful whole-word transfer to a SINGLE logarithmic-span
bill, with no maximization over numeric blocks. Put

    B_log=sum_ALL_actual_nonunit_events log(delta),
    t=ceil(C1 log(2P)).

Then the same original complete DE12 word on EVERY ordinary input obeys

    W <= C N [log(2t) loglog(4t)]^2 + C t B_log.         (RC15)

All constants are uniform in N. To prove this, apply RC14.5 with
D=t^2 (t is enlarged to at least two). Its L_D=log(2Dt) is O(log(2t)).
Every event counted in V has log(delta)>log D=2 log t, so
V<=B_log/(2 log t). The factor t L_D in RC14.5 is consequently at
most C t B_log after substitution, and adding V to U changes only C.
This derivation retains every actual event and uses the SAME B_log;
it does not apply a per-event bounded-span theorem and sum it.

Since P=O(log^2(2N)), t=O(loglog(4N)). Thus a proof of the independent
actual inequality B_log=O(N log(2N)) for this word would imply
W=O(N log(2N) loglog(4N)), a genuine move-order improvement. No such
inequality is assumed here. In fact the whole-history version of that
target is FALSE: for N=2^k on the reverse input, anchor q performs N/2
swaps of span q, and all intervening mixers are inert between correctly
ordered rank blocks. Thus B_log=Theta(N log^2 N) while W=Theta(N log N).
One must remove the already-paid anchor bill before selecting a useful
log-span target; the reduction below does this explicitly.

Let B_mix=sum_log(delta) over nonunit MIXER exchanges only. The total
number A_anchor of anchor exchanges is <=C N log(2N), by DE4's O(N)
bound per anchor and the number of dyadic anchors. Applying RC14 with
D=t^2 once more, retain the entire anchor contribution as a COUNT:

    V_total <= A_anchor+B_mix/(2 log t).

Adding the already-paid anchors and substituting in RC14.5 gives

    W <= C N log(2N) t log(2t) + C t B_mix.              (RC15.1)

The finite inactive tail is absorbed in the first term. This is still
a whole actual-history statement; anchors were not deleted before
applying the cache theorem, and all their membership edits remain in
its proof. A bound B_mix=O(N logN polyloglogN) with any fixed power of
loglog would now yield a strict move-order improvement. That bound is
not proved here. HC11--HC12's signed-rail recourse uses the same type of
logarithmic nonunit bill, but its upper variation estimate is not an
upper bound for B_mix. Equation RC15.1 only identifies the remaining
unpaid logarithmic recourse object after removing a concrete false
whole-span target.
