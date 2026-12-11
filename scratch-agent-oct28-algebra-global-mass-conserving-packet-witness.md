# A mass-conserving entropy witness and exact cross-cut origin flow

2026-10-28. Positive analytical refinement of LS/MP. Shannon concavity,
lazy graph mixing and the conditional-entropy bound used here are
classical tools; no priority claim is made for them. The application is
one precise ORIGINAL-key witness following the actual Shellsort history.
The probability vectors are proof objects only. The executed algorithm,
input, gaps, comparisons and scans are entirely unchanged.

The point is to avoid copying one origin into arbitrarily many units of
mass. This gives a rigorous whole-history control of cross-cut origin
entropy. It does not pay actual mixed-support edges for free once the
entropy has saturated, or settle the rotating word's coarse fee.

## MS1. One fixed packet and its synchronous lazy graph update

Fix I, a set of k original named keys, throughout one actual history.
Index both rows and origin columns by I. Initially p_v is the point
mass at origin v. At each complete physical pass let G be its ACTUAL
ENTRY I/I inversion graph. Its edges are precisely the I/I named-key
pairs exchanged by standard complete insertion, including all long
runner inversions. Choose U>=maximum degree, U>0; an edgeless pass can
use the identity. Define a simultaneous analytical update from the OLD
row vectors by

    p'_v=(1-deg(v)/(2U))p_v+(1/(2U))sum_(w:vw in E(G))p_w.   (MS1)

This is a nonnegative symmetric doubly stochastic matrix on the key
rows, with self-weight at least1/2. Outside I keys do not carry origins.
Their actual exchanges and actual transport remain in the physical
history; the same named I-key carries its vector at its actual output.

Every row has probability mass1. Every original origin has TOTAL mass1
across all keys forever:

    sum_v p_v(o)=1,   sum_o p_v(o)=1.              (MS2)

There is no physical randomization, independent input resampling, or
mass cloning. The analytical update depends on the true entry graph.

## MS2. The same sharp strict-row packet bound

Let Phi=sum_v H_2(p_v), where entropy uses base2 and 0log0=0.
For ANY graph update MS1, concavity and column stochasticity imply

    Phi_after>=Phi_before,
    0<=Phi<=k log_2 k.                            (MS3)

If the OLD distributions at the two endpoints of EVERY current edge
have disjoint supports, put alpha_v=deg(v)/(2U). The neighbor mixture
has support disjoint from p_v, so its mixture entropy contains the exact
binary term h_2(alpha_v). Neighbor-mixture concavity and the symmetric
weights then give

    Phi_after-Phi_before
       >=sum_v h_2(alpha_v)
       >=2sum_v alpha_v=2|E(G)|/U.               (MS4)

The second inequality uses h_2(a)>=2a on0<=a<=1/2. For isolated vertices
alpha=0 and no undefined neighbor distribution is needed.

In MP's strict multicolor row, every current edge has disjoint origin
supports for exactly the same residue reason as LS: earlier actual gaps
preserve origin/current position modulo the next B_i d_i, while the
edge's entry colors differ. Mixing current neighbors preserves the lower
d_i residue, and actual key motion is a multiple of g_i. Thus the sharp
paid packet bound is retained:

    sum_i W_II(i)/U_i <= (k/2)log_2 k.             (MS5)

Unlike a component union, MS1 preserves the total mass of each origin.
Its entropy generally grows by less than a large component's log-support
potential, while still supplying MS4's genuine disjoint-edge fee.

## MS3. Exact foreign-mass balance across fixed original-rank children

Fix a partition of I into b>=2 ORIGINAL-rank children C_1,...,C_b.
Write C(v) for the carrying key's child and

    p_v(a)=sum_(origin o in C_a)p_v(o),
    F=sum_v [1-p_v(C(v))].                        (MS6)

F is the TOTAL mass whose origin child differs from its carrier key's
child. It starts at0. The globally uniform row and column marginals in
MS2 also imply, for each child, that outgoing origin mass equals incoming
foreign mass. In particular a binary cut has F equal to twice either
direction's crossing mass, even if the two child sizes differ.

One current entry edge uv contributes linearly to the synchronous
update with weight w=1/(2U). If C(u)=C(v), its contribution to DeltaF
is exactly0. If C(u)=a,C(v)=b are different, its exact signed contribution is

    DeltaF_uv=w[p_u(a)+p_v(b)-p_v(a)-p_u(b)],
    -1/U<=DeltaF_uv<=1/U.                        (MS7)

Every probability on the right is the SAME old row probability; MS1
is simultaneous. Sum the actual entry edges and then all actual passes:

    F_T=sum_passes sum_(current cross-child edges)DeltaF_uv,
    0<=F_T<=sum_passes E_cross(pass)/U_pass.       (MS8)

Negative return flow remains in the equality and is not silently clipped.
Arbitrary intervening within-child graphs cannot increase F. Outside-I
physical events also do not create analytical origin mass. These facts
are specific to mass conservation and fixed original children, rather
than to a potentially spreading copy-set witness.

## MS4. The full-history conditional-entropy consequence

Let Y be the ORIGINAL origin child and define its carrier-conditioned
entropy bank

    B_Y=sum_v H_2((p_v(a))_(a=1..b)).

This bank also starts at0 and is nondecreasing under EVERY MS1 update:
coarsening origin columns commutes with the same doubly stochastic row
mixture, so the proof of MS3 applies. Moreover the pointwise entropy
bound with a nominated correct class C(v) gives

    B_Y<=k h_2(F/k)+F log_2(b-1).                 (MS9)

Indeed a row with foreign mass epsilon has child entropy at most
h_2(epsilon)+epsilon log_2(b-1); average over carrier rows and use
concavity. This is an entropy bound on one actual coupling, not on
independently chosen extreme inputs.

Put A_T=sum E_cross/U and a=min(A_T,k(b-1)/b). The safe bound using the
cumulative ACTUAL cross-edge flow budget is

    B_Y<=k h_2(a/k)+a log_2(b-1)<=k log_2 b.       (MS10)

The cap at k(b-1)/b is essential: the right side of MS9 is increasing
only up to that maximum. In a binary split, one cross edge with U=2
can introduce at most1/2 total foreign mass. Regardless of how many
later within-child graph updates spread it, B_Y stays at most
k h_2(1/(2k))=O(log(k+1)), instead of a copied component's order-k
refinement refund. This does not assert that later cross edges are free.

The exact entropy chain rule is

    Phi=B_Y+sum_v sum_a p_v(a) H_2(p_v(.|a)).     (MS11)

Zero-mass conditionals contribute0. The second term is also a concave
function of each row distribution, so it is nondecreasing under every
doubly stochastic row mixture. Its uniform capacity is

    sum_a |C_a| log_2|C_a|,

because MS2 fixes the total mass of origins in each child. Nested origin
partitions therefore give genuine nonnegative conditional entropy banks
on the same complete history. This is not a reset of a packet's origins
at a later scale.

## MS5. Boundary: the actual overlapping-edge fee is still real

MS3 and MS8--11 are unconditional analytical conservation/entropy
statements. The strict move price MS4 REQUIRES disjoint old endpoint
supports. If distributions have become equal, another real I/I edge
can have zero entropy increase. Neither the finite capacity nor the
foreign-mass bound removes that edge's actual cost.

A complete upper proof must still pay mixed-support edges (or prove
that enough of the real relevant edges have quantitative separation),
and must pay all coarse edges, failed comparisons and scans. The current
rotating sparse word has no established such whole-input payer. The
positive result here is a sharp strict-row witness together with an
exact cross-cut mass ledger and its entropy consequence, not a final
deterministic worst-case Shellsort bound.

## MS6. An exact actual-edge price for foreign-mass residence

The flow equality also gives a quantitative mixed-edge price. Write
f_v=1-p_v(C(v)) in the OLD state and X=E_cross/U for one real pass.
For a current cross-child edge uv, subtract MS7 from its true fee1/U:

    1/U-DeltaF_uv
      =[f_u+f_v+p_v(C(u))+p_u(C(v))]/(2U).       (MS12)

Every term is nonnegative. Both cross-child probabilities are foreign
mass, hence their sum is at most f_u+f_v. If R is the sum of the right
side over current cross-child edges, then

    X=DeltaF+R,
    0<=R<=sum_cross_edges(f_u+f_v)/U<=F_before.  (MS13)

For a BINARY child partition the first bound is an equality: the two
cross-child probabilities equal f_v and f_u. For more children MS12
keeps the exact nonnegative defect, rather than replacing it by F.
Within-child edges affect neither DeltaF nor R. Thus this statement
holds while the witness mixes on the FULL actual entry graph.

Summing the SAME original child partition over the complete history,
with no origin reset, gives an actual-edge accounting identity and bound:

    sum_t E_cross(t)/U_t
       =F_final+sum_t R_t
       <=F_final+sum_t F_(t-1).                 (MS14)

The last term is the residence of previously introduced foreign mass.
One initial cross edge with U=2 introduces at most1/2 foreign mass;
over L later passes it can contribute at most L/2 to the residence
bound, regardless of how many carrying keys receive small portions.
This removes the factor k from component spreading. It does NOT show
the residence small across arbitrarily many passes: MS14 exhibits the
remaining chronological debt explicitly.

## MS7. Quantitative entropy dissipation for the same mixed edges

There is also a sharp edge-by-edge entropy form. For two old probability
vectors define their Jensen--Shannon divergence in bits by

    J(p,q)=H((p+q)/2)-(H(p)+H(q))/2,  0<=J<=1.

The MS1 mixture can be decomposed at each vertex as

    p'_v=(1-deg(v)/U)p_v
                   +(1/U)sum_(w:vw in E)(p_v+p_w)/2.

The coefficients are nonnegative and total1. Entropy concavity, followed
by summation over vertices, therefore proves the unconditional bound

    DeltaPhi >= (2/U)sum_(uv in E)J(p_u,p_v).    (MS15)

Disjoint supports give J=1 and recover the exact sharp MS4 fee. More
generally, the fair endpoint label has conditional entropy1-J after
observing an origin drawn from the endpoint mixture. This identifies
the entire unpaid overlap term with an explicit ambiguity probability;
it is not charged a second time as new mass.

The same proof applies to the child-origin distributions r_v=(p_v(a))_a
and gives DeltaB_Y>=(2/U)sum_edges J(r_u,r_v). On a cross-child edge uv,
guess endpoint u from origin child C(u), and endpoint v otherwise. Its
error is at most(f_u+f_v)/2. The optimal binary decision error is at
most1/2, and binary conditional entropy is bounded by its error entropy.
Consequently, with h_2 the binary entropy,

    1-J(r_u,r_v)
       <=h_2(min(1/2,(f_u+f_v)/2)).             (MS16)

For0<epsilon<1 put c_epsilon=-log_2(2^epsilon-1)>0. The elementary
binary-entropy tangent-envelope bound h_2(x)<=epsilon+c_epsilon*x
holds on0<=x<=1/2 (its maximum gap equals epsilon). It follows that

    (1-epsilon) E_cross/U
       <=DeltaB_Y/2+c_epsilon*F_before/2.        (MS17)

In particular epsilon=1/2 gives

    E_cross/U <=DeltaB_Y+log_2(1+sqrt(2))*F_before.

MS13 is stronger when net foreign flow is useful; MS17 instead spends
the globally monotone child-entropy bank. Both display an explicit
foreign-mass residence price. Neither bounds that residence at the
desired Shellsort scale, nor turns a near-equal pair of distributions
into a free actual edge.

## MS8. A one-time refinement repair paid by actual cross flow

There is a mass-preserving way to refine the packet at a real checkpoint.
For each original child C_a, take P's diagonal block, with row deficits
r_v=sum_(o outside C_a)p_v(o) and column deficits
c_o=sum_(v outside C_a)p_v(o). Doubly stochasticity gives

    F_a=sum_(v in C_a)r_v=sum_(o in C_a)c_o.

Delete all cross-child entries. If F_a>0 add r_v*c_o/F_a to each entry
vo of the diagonal block; if F_a=0 leave its block unchanged. Call the
result Q. Its rows and columns each have mass1, and it contains only
child-local origins. Each original origin still has exactly one total
unit of mass. This is a deterministic analytical repair at this one
checkpoint, not a physical action or a fresh input.

The removed and added masses at row v lie in disjoint origin sets and
each total r_v=f_v, so TV(p_v,q_v)=f_v exactly. More directly split p_v
into its normalized own-child and foreign parts. Entropy's mixture
formula and its concavity applied to q_v give

    H(p_v)-H(q_v)<=h_2(f_v)+f_v log_2(k-1).

The zero-mass cases follow by continuity, including f_v=1. Thus the
entire unsigned entropy refund at this refinement satisfies

    Phi(P)-Phi(Q)
      <=k h_2(F/k)+F log_2(k-1)
      <=F log_2(e*k*(k-1)/F),                  (MS18)

where the last expression is0 when F=0. Its derivative is nonnegative
on0<F<=k for k>=2. Using MS8 with a=min(k,sum E_cross/U), a valid
bound charged to the SAME actual earlier cross edges is therefore

    Phi(P)-Phi(Q)<=a log_2(e*k*(k-1)/a).        (MS19)

It may also be capped by k log_2 k. The sharper MS18 retains actual F
and the true child sizes if the individual outside entropy supports are
used. In particular one earlier U=2 cross edge gives an O(log(k+1))
one-time refund, even after arbitrary subsequent within-child mixing;
it cannot create a component-size refund of order k.

There is an exact compatibility condition for preserving physical
residue witnesses. Suppose the SAME named-key class function A(v)
indexes rows and origins, and P_vo=0 whenever A(v)!=A(o). Perform the
completion separately in every child-intersection class C_a intersect
A^{-1}(z). Within each such block row and column deficits again have
equal sums, so this preserves the class support and proves the SAME
refund bound. This applies to MP's within-row original-position residue
invariant, since earlier gaps are divisible by the current residue
modulus and the same named key stays in its original class.

At a later rotated row, carrier physical residue classes need not equal
the old origin classes. MS19 supplies no missing compatibility theorem
there. After any legitimate repair, start that child's next local
foreign-flow ledger at0 with the SAME repaired origin masses. Repeating
this through a full hierarchy still requires charging the actual
cross-edge sums across those epochs and paying all mixed-edge defects;
MS19 by itself is not the whole-word bound.

## MS9. The chronological parent/parallel-child commutator contracts

The preceding repair is not needed for a direct comparison with parallel
child witnesses. Start the parent P at the original identity as before.
Start Q at that SAME identity and, throughout the SAME actual physical
history, update Q using only the current entry edges whose named keys
belong to the same fixed original child. Retain the parent's exact
weight1/(2U); add the omitted cross-edge weights to the corresponding
self-weights. Q is block diagonal by child and doubly stochastic forever.
No actual pass is rerun on a counterfactual input, and no physical key
or outside-child exchange is deleted.

Write M for the full parent mixing matrix and N for this child-only
matrix at one pass. Then

    P'=MP, Q'=NQ,
    P'-Q'=N(P-Q)+(M-N)P.                        (MS20)

Because N is nonnegative and column stochastic, it contracts the sum
of absolute entry differences. One cross-child edge uv contributes
w(p_v-p_u) in row u and its negative in row v, with w=1/(2U).
Consequently the total row variation D=(1/2)sum_vo|P_vo-Q_vo| obeys

    D_after<=D_before
              +sum_(current cross edges uv)TV(p_u,p_v)/U
           <=D_before+E_cross/U.              (MS21)

Starting from D=0, define the SAME actual-history budgets

    A_sep=sum_passes sum_cross TV(p_u,p_v)/U,
    A=sum_passes E_cross/U.

The entire chronological comparison satisfies D<=A_sep<=A. Parent
cross edges with equal old distributions create no analytical discrepancy;
their physical costs are still real. Intervening within-child mixing
cannot amplify any already-created discrepancy in this total-variation
metric, regardless of how many origins or carriers it reaches.

For each row put d_v=TV(p_v,q_v). The elementary entropy continuity
inequality gives

    |Phi(P)-Phi(Q)|
       <=sum_v[h_2(d_v)+d_v log_2(k-1)]
       <=k h_2(D/k)+Dlog_2(k-1)
       <=D log_2(e*k*(k-1)/D).                 (MS22)

The right side is0 at D=0. The last expression is increasing for
0<D<=k, so a=min(k,A_sep), or the weaker a=min(k,A), can safely
replace D in it. In particular

    |Phi_parent(final)-sum_children Phi_child(final)|
       <=a log_2(e*k*(k-1)/a).                 (MS23)

It can also be capped by k log_2 k. This is a genuine whole-history
parent/parallel-child entropy commutator priced by actual earlier
cross edges. Unlike MS8's optional repair, it requires no new matching
of origin and carrier residue classes at a later checkpoint. Each child
uses the same physical named-key trajectory and merely omits its
external analytical mixing. If a strict arithmetic row gives disjoint
origin supports for the relevant child edges, that existing fee proof
applies to Q; arbitrary later mixed-support edges retain their debt.

The charge in MS23 needs a load argument over multiple nested packets
or repeated epochs. MS10 below resolves the nested-node multiplicity
for one fixed tree. The physical coarse moves themselves remain unpaid.

## MS10. A fixed original-rank tree charges each physical edge once

For one FIXED original-rank partition tree the apparent ancestor
multiplicity in MS23 can be removed exactly. For every nonempty tree
node J define its own P_J, starting at the identity on the original
named keys in J. Through the SAME full actual history it mixes only
current actual entry edges internal to J. Use the SAME positive U_t at
every node at physical pass t, large enough for the full current graph.
One may designate a subset of physical passes for these updates and
use the identity analytically on the others; those omitted physical
passes still execute and retain their separate real costs.

At each internal node J, compare its P_J with the direct sum of its
children's matrices. These are exactly MS9's parent and parallel-child
witnesses. Its forcing edges are the actual pairs whose two endpoints
first separate at J, namely whose least common ancestor is J. Thus

    A_J=sum_(actual edges e with LCA(e)=J)1/U_(time(e)),
    sum_(internal nodes J) A_J
       =sum_(all designated actual edges e)1/U_(time(e)).   (MS24)

Every physical edge occurrence is charged ONCE, at its unique LCA.
This equality holds with arbitrary repeated edges and arbitrary
intervening physical sorts. It compares witnesses on one complete
history, not fresh extremizers at different nodes.

Let U_max=max_t U_t be finite and k_J=|J|. If A_J>0, then
A_J>=1/U_max. Apply MS23 with a=min(k_J,A_J). When A_J<k_J use
1/A_J<=U_max; when A_J>=k_J use a=k_J. Both cases give

    |Phi_J-sum_children Phi_child|
       <=A_J log_2(e*k_J^2*U_max).             (MS25)

The zero case has zero discrepancy. Summing MS25 and MS24 yields

    sum_J |Phi_J-sum_children Phi_child|
       <=sum_(designated actual edges e)
           log_2(e*U_max*|LCA(e)|^2)/U_(time(e)).            (MS26)

All potentials here are evaluated at the SAME final checkpoint. Their
signed sum also telescopes to the root potential minus the leaf sum;
MS26 controls their absolute values without discarding that sign.

For a common shifted dyadic ORIGINAL-rank tree, the logarithm of LCA
size is itself controlled by actual numeric rank span. Pad only the
analytical rank labels to M=2^ceil(log_2 k), giving empty labels no keys.
Choose one uniform cyclic shift of those M labels and use the nested
dyadic interval partitions. For a pair with ordinary rank span delta>=1,
at block length 2^j its endpoints lie in different blocks with probability
at most min(1,delta/2^j). Therefore

    E_shift log_2|LCA(e)|<=log_2(delta_e)+3.

This uses |LCA| no larger than its block length, and the tail sum of a
geometric series; it remains valid with empty padded labels. Average
MS26 over this ONE shift, common to every actual edge and checkpoint.
There exists a single tree for the complete designated history with

    sum_J |Phi_J-sum_children Phi_child|
      <=sum_(actual e)
          [log_2(e*U_max)+2log_2(delta_e)+6]/U_(time(e)).   (MS27)

Here e inside log_2(e*U_max) is Euler's constant; e in the sum indexes
physical edge occurrences. No dummy key is sorted and the numerical
word is unchanged. A contiguous original-rank packet can be treated
in the same way using its local rank labels, whose pairwise span agrees
with the original ordinary rank span.

MS27 is a paid static-tree entropy commutator, not a bound on successful
physical shifts. It controls one part of a prospective OD/HR account.
Repeated epoch restarts need another load argument, strict-edge fee
hypotheses may fail across rotated rows, and the actual coarse and
mixed-edge costs remain obligations.
