# Matching expander compilation with all parent acquisitions paid in the binary and thick bills

2026-10-19. Independent mutable oct19 construction. The ordinary thin bill
remains open; no improved ordinary asymptotic bound is claimed. This
construction retains the new binary O(N) property while making EVERY
actual standard pass a matching. Edge-once plus bounded codegree alone
does not imply a small ordinary bill: the Apéry whole orbit excludes that
inference. The new binary property must remain in any subsequent argument.

The starting point is the actual directed-expander word and its proofs
DE1--DE4 in scratch-route-transport-word-oct19-directed-expander-word.md.
The compilation below changes the actual word, pays its additional parent
passes in the SAME binary/thick histories, and explains how its enlarged
support can still have a uniform codegree. It does not identify the
compiled word with the original word at internal checkpoints.

## MC1. A finite-N choice avoids future-anchor problems

Write L=ceil(log_2(2N)), and set

    R=1+ceil(log_2(64L)),
    M=L^2(1+4096R^2),
    F=1024 L (2M+1)^3.

Take q_* to be the smallest dyadic integer at least
max(2^1024,64F). Thus q_* is at most a fixed polynomial in log(2N),
with an absolute constant factor, and

    log q_* = O(1+log log(2N)).                              (MC1)

The precise constants are deliberately loose. Predeclare the finite
anchor set A_N={2^a3^b<N}. For each dyadic q>=q_* below N, choose
d_q=ceil(1024 log(8q)) distinct cores c=q+a, 1<=a<q. Their residues
must have all nontrivial character averages of modulus below 1/2.

With each core c associate its whole finite tube

    E(c)={m c : m=2^a3^b<=64L}.

Tube entries >=N may be retained during selection even though they will
never be executed. A tube has at most R^2 entries. The number of selected
cores is at most 4096L^2, so A_N and all previously selected tubes have
at most M entries.

When selecting c, forbid every nontrivial signed relation with at most
four terms among the old entries and E(c), except relations lying wholly
inside E(c). Cancel identical terms on opposite sides first. In any
remaining mixed relation, combine all terms from E(c). Their coefficient
on c is a nonzero integer v with |v|<=256L. If that coefficient were
zero, two new terms would have cancelled identically; three new terms
would leave one nonzero old term; four terms would be wholly internal.
All these cases have already been excluded or allowed explicitly.

The remaining at most three old terms therefore give

    v c = signed sum of at most three old entries.

The number of forbidden integer c is at most F. In particular the
candidate deletion fraction is below 1/32 at every active q. This also
forbids an intersection of a new tube with an old tube or the anchors.
The selection order among active q may be fixed arbitrarily; all anchors
are already present, so a later large anchor cannot introduce an
unexamined relation.

The conditional-mean/Azuma argument of DE2 applies unchanged to uniform
sampling from allowed candidates: each nontrivial character has
conditional mean of modulus at most 1/31, and

    P(any bias >=1/2) <=4q exp(-d_q/128)<1.

Hence a good tuple exists. Choose the lexicographically first one. This
is a finite, input-independent computable definition for every N; no
efficient search is asserted or required for the moves branch.

## MC2. Uniform codegree of the FULL expanded support

Let T_N be the union of A_N and the selected tubes, intersected with
[1,N). A common neighbor of two physical positions at difference D
produces a signed two-term representation of D by entries of T_N.

If two nonidentical unordered representations use different tubes, or
one uses anchors and the other a tube, their equality is a prohibited
mixed relation of length at most four. The same is true of two distinct
representations whose terms lie in different tubes. Thus either D has
one mixed representation, or all its representations lie in one tube,
or all lie in the anchors.

Inside a tube, division by c reduces the problem to the graph of all
{2,3}-smooth distances. The uniform S-unit codegree theorem proved in
scratch-joint-history-oct19-forbidden-poset-unit-pool.md, UP3 and its
preceding proof, gives one absolute bound independent of D and c. Its
primary input is Beukers--Schlickewei, Theorem1.1, *The equation x+y=1
in finitely generated groups*, Acta Arith.78 (1996),189--199,
https://webspace.science.uu.nl/~beuke106/s-units.pdf . A unique mixed
representation produces at most two physical neighbors. Consequently

    codegree(G_(T_N)) <= C_23                               (MC2)

for an absolute constant. This is a bound for the enlarged actual
support, not an unjustified transfer of DE2 to parent dilations.

The forbidden-poset unit-prefix theorem therefore applies to the
compiled word's support. It pays an arbitrary wholly global-unit prefix
by O(N), with an absolute constant. It does not pay unit events
interleaved with nonunit acquisitions.

## MC3. Positive semigroup conductor from the same directed expansion

At an active q put P_q={q} union {q+a:a in B_q}. The character bound
implies both incoming and outgoing neighborhood expansion by at least
8/5 for sets of size at most q/2, exactly as in DE3. Let

    t(q)=ceil(log(q)/log(8/5))+1,
    D(q)=4 t(q) q.

Forward exact-length-t(q) neighborhoods from residue0 and backward
exact-length-t(q) neighborhoods from any residue v both have more than
q/2 elements. Once an exact-length neighborhood exceeds q/2 it cannot
shrink at a later step: regular directed convolution always has
|N(S)|>=|S|, since its |S|d outgoing edges meet at most d incoming edges
per target. Thus the same t(q) works for every starting residue. The two
neighborhoods intersect. Thus every residue v is the sum modulo q
of exactly 2t(q) selected a's. Replacing a by q+a gives a positive
integer G_v<D(q) in the semigroup generated by P_q, with residue v.
Every integer h>=D(q) equals G_v plus a nonnegative multiple of q.
Therefore

    [D(q),infinity) subset <P_q>.                           (MC3)

This is a positive representation and hence a genuine held-order
statement, not an uncharged moves estimate. The point of (MC3) is to
truncate which parent passes can actually be requested.

## MC4. The actual compiled standard word

Maintain the exact input-independent numerical semigroup S of acquired
orders, initially {0} union [N,infinity). Define the following finite
recursive procedure:

    acquire(g):
        if g>=N or g in S: return
        acquire(2g)
        acquire(3g)
        execute the complete ordinary g-pass
        replace S by S+<g>

Recursion strictly increases g before making an actual pass, so it
terminates. Every actual pass has its true 2g and 3g parents held. It is
a matching on the ONE ordinary current permutation. A gap is executed
at most once; adding it to S may skip other requested gaps.

Process active dyadic q from the largest q<N down to q_*. At stage q
request acquire(q), then acquire(q+a) for a in B_q in increasing order.
Every actual pass requested in this stage has gap at least q.

After stage q the same S contains P_q, including vacuous generators
>=N, so it contains [D(q),infinity). For a subsequent active stage q,
its entry S contains [D(2q),infinity). Thus a parent request for a main
core c>=q can only be executed when

    m c < D(2q),  m=2^a3^b,
    m < D(2q)/q=8 t(2q)<=64L.                              (MC4)

The first stage has q>=N/2, so all nontrivial parent requests there are
vacuous. Hence EVERY executed parent of a rough core lies in its
preselected tube. Parents of a dyadic anchor are in A_N. This proves
that (MC2) covers the actual word.

After the final active stage, finish with all smooth anchors
g<D(q_*), in decreasing numeric order, skipping held/vacuous gaps.
This is again parent-ready: a parent below D(q_*) was considered earlier,
and a parent above it is already held by (MC3). Gap1 is eventually
acquired, so the word sorts every ordinary input.

If no scale is active, use the ordinary decreasing Pratt word instead.
By (MC1), the total number of tail passes in either case is
O((1+log log(2N))^2). The active requests give at most

    O(log^2(2N) (1+log log(2N))^2) actual passes.             (MC5)

The internal parent checkpoints differ from the original DE word. At
the END of each main core call, however, there is exact equality with
the original DE checkpoint, as proved in MC9 below. All extra parent
exchanges remain in the actual bills.

## MC5. Complete binary bill, including all parent calls

Use the binary inversion-area M of DE3. Every inverted exchange at
physical gap g decreases M by exactly g, for a standard complete pass
as well as for a matching.

At an active stage exit P_q is held, so DE3 gives M<=32q^2. At stage q
entry, the preceding active stage gives M<=128q^2; at the first stage,
M_initial<=N^2/4<=q^2. Every parent and main exchange of this stage has
gap at least q. Therefore the total actual stage moves, including all
parent acquisitions, are at most 128q. Summing active dyadic q costs
O(N).

At the tail entry M<=32q_*^2. All subsequent exchanges decrease M by
at least1, so the tail costs at most that amount. Since q_*(N) is a
fixed polynomial in log(2N), sup_N q_*(N)^2/N is finite. In the no-active
case N itself ranges over a bounded set, by (MC1), so its Pratt cost is
also at most an absolute constant times N. Consequently

    sup_binary x W_compiled(N,x) = O(N).                    (MC6)

The implicit constant is enormous but independent of N. Parent passes
have not been omitted, frozen, or billed on another binary history.

## MC6. Complete ordinary thick bill, including all parent calls

Run an ordinary permutation with distinct ranks through this SAME word.
At every active exit, binary threshold coarea of (MC6)'s stage exit
estimate gives Qrank<=64(N-1)q^2. A success at gap g and global numeric
span delta decreases Qrank by exactly 2g delta. Hence the ACTUAL
stage-q events, main and parents together, satisfy

    sum delta <=128 N q,
    #{delta>=epsilon q} <=128 N/epsilon.                    (MC7)

There are O(log N) active scales. Thus the whole active thick bill is
O(N log N/epsilon). The finishing tail has only
O((1+log log N)^2) true matching passes, each costing at most N/2,
and so its complete ordinary bill is O(N(1+log log N)^2).

The first and last boundary cases have the same interpretation as in
MC5. In particular a parent may be much larger than q; its moves are
still charged at its actual larger gap, or conservatively at q, in
this very stage's Qrank drop.

## MC7. What is still unpaid

The remaining ordinary events have delta<epsilon q in their actual
requesting stage. The construction now has all of the following at
once: true matching passes, each gap used at most once, uniform
codegree, one input-independent fixed word, actual binary total O(N),
and the ordinary same-history thick O(N log N/epsilon) bill.

The first three properties alone are insufficient, as the Apéry
parent-respecting smooth whole orbit shows. Any useful thin estimate
must also use the across-scale expander/binary confinement, including
the generated parent states. The candidate advantage is that numeric
bucket occupation now sees each physical gap-edge at most once; a
single full-pass repeated-runner crossing has been removed by a paid
compilation. No static conductor or forbidden-poset capacity has been
called a payment for mixed ordinary events. Research continues on the
shared occupation of multiple numeric clusters.

## MC8. A growing-window ordinary payment for ALL far parent passes

The new DE6 exponential displacement theorem in
scratch-route-transport-word-oct19-directed-expander-word.md supplies an
actual additional bill for the compiled word. It depends only on the
retained P_q orders, so MC4's stage exit obeys the same estimate:

    sum_keys exp(c |position-rank|/q) <= C N.                (MC8.1)

Every inverted exchange weakly decreases the sum of any convex function
of displacement. Explicitly, for positions i<j carrying ranks a>b, put
g=j-i and delta=a-b. The old two displacements are d_a=i-a and
d_b=j-b, with d_b-d_a=g+delta. The new values are d_a+g and d_b-g,
both inside [d_a,d_b] and with unchanged sum. They are therefore a
two-point convex contraction. This applies to exp(c|d|/(2q)), including
all parent passes, all individual exchanges, and all stage boundaries.

Consequently at EVERY instant of active stage q,

    #{keys: |position-rank|>=Rq} <= C N exp(-c_1 R).        (MC8.2)

Use (MC8.1) from the preceding 2q stage. At the first stage |displacement|
<N<=2q gives the same estimate with adjusted absolute constants.

An inverted exchange at gap g has d_b-d_a=g+delta>g. If g>=2Rq, one
endpoint therefore has absolute displacement at least Rq. A matching
pass uses each site and key at most once; an outlying endpoint of a
success was already outlying at the pass entry. Thus a SINGLE actual
pass at such a gap costs at most C N exp(-c_1 R).

The sharper stage-specific parent cutoff m<8t(2q)=O(log(8q)), rather
than its global 64L relaxation, bounds the number of actual passes by

    p_q <= C log(8q) [1+log log(8q)]^2.                    (MC8.3)

Combining these statements on the very same ordinary history gives,
for every R>=1,

    W_stage_q(g>=2Rq) <= C N p_q exp(-c_1 R).              (MC8.4)

This includes ALL successful exchanges of those passes, with arbitrary
numeric span. It does not merely bill their thick subset. Choose

    R_q=C_1[1+log log(8q)]

with a sufficiently large absolute C_1. Equations (MC8.3)--(MC8.4)
then pay O(N) per active stage, and hence

    W_whole(g>=C_2 q[1+log log(8q)] in its stage q)
       = O(N log(2N)).                                    (MC8.5)

All far parent calls are now included in a genuine growing-parameter
ordinary fee. In the remaining window, a parent of a main core c>=q
has smooth multiplier m=O(1+log log(8q)); there are only
O([1+log log log(16q)]^2) such multipliers per main core. The previously
unpaid factor-log(q) parent window has not been left as an assumption.

The outstanding ordinary bill is now the events simultaneously satisfying

    g < C_2 q[1+log log(8q)],       delta<epsilon q,

at their actual active requesting stage. MC7's warning still applies:
near mixed events are not paid by codegree or by deleting far parent
events from history. The far events remain in the actual state evolution;
their exchanges have merely been accounted for in (MC8.5).

## MC9. Pay a complete core call by its direct runner inversion count

This observation is due to the root continuation. Fix the state at the
entry to one main acquire(c) call, including all recursively generated
parents. Every executed gap is a positive integer multiple of c.
Consequently all its exchanges occur inside the ENTRY c-runners, and
each is an inverted exchange in that same runner's linear order.

Let Inv_c be the sum of ordinary inversion counts of these runners.
An inverted exchange at any multiple mc decreases this integer by at
least one: its own inverted pair disappears, and each intervening
runner key whose numeric value lies strictly between the endpoints
removes two more inversions. Therefore the ENTIRE actual core call,
not just its last c-pass, satisfies

    W_acquire(c) <= Inv_c(entry).                         (MC9.1)

At return, c is held. No key ever left its entry c-runner. Each runner
must therefore contain its unique increasing arrangement of its entry
keys. This is EXACTLY the output of a direct complete c-insertion pass
on the same entry state. If the compiler skips c because c was already
held, that direct pass also changes nothing. Thus main-call checkpoint
equality holds even with semigroup skips.

Inducting over the requested main gaps shows that the active compiled
word has precisely the original DE checkpoints. Its compiled main-call
move bill is no larger, pointwise on every ordinary input, than the
corresponding direct DE pass bill. This conclusion concerns moves and
output; it does not compare scans or comparisons.

For completeness the DE6 exponential displacement moment also pays
each direct main pass. At its entry c>=q. An inverted pair in one
c-runner, at physical distance mc, has mc<=D_a+D_b. Charging it to the
larger absolute displacement endpoint gives at most 4D/c partners for
that endpoint, all with D>=c/2. Hence

    Inv_c(entry) <= (4/c) sum_(D>=c/2) D <= C N,            (MC9.2)

using the stage-q moment sum exp(c_0 D/q)<=C_0 N. There are O(log q)
main cores in stage q and O(log N) active stages, so all core calls,
with ALL generated parents included, have the ordinary baseline

    W_active_compiler = O(N log^2(2N)).                    (MC9.3)

The finishing tail from MC6 costs O(N(1+log log(2N))^2). Thus no
additional parent-count factor is present in the ordinary baseline.
MC8 remains a more refined payment for the actual far-parent subset,
but is not needed to remove a parent-count overhead from (MC9.3).
The outstanding task is still a strict improvement of the main-core
whole-history thin bill, not a separate payment for every parent.
