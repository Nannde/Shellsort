# Paid matching-cleanup deferral through an actual cross-chain module

2026-10-27 solo continuation of WD. Unregistered, not Lean verified.
Uses existing whole-word adjacent-label first-collision/charged-distance
transport (307/506). The new application bounds its cross-child price
for a postponed matching cleanup; no global asymptotic improvement is
claimed and no arbitrary input is replaced by a favorable rank allocation.

## CD1. Same original state, real cleanup, common subsequent word

Let d divide a, t=a/d>=2. Let x be any actual ordinary state holding
2a and3a. The complete a-pass therefore consists of disjoint inversions
within each a-chain; their numeric ranks WITHIN THAT CHAIN are adjacent.
Let y=F_a(x), and write w,c,s for its actual moves, comparisons, scans.
Let R=w+s-c be its nonroot prefix-minimum record count.

Let Q be any fixed word of multiples of d; it may be nonmonotone,
repeated, and have long insertion chains on the actual postponed state.
The compared executions are

    baseline:  x --a--> y --Q--> Q(y),
    deferred:  x --------Q--> Q(x).

Each d-chain is a real parent, containing at most t child a-chains.
The two states have exactly the SAME numeric multiset in each parent.
Use intrinsic ranks of that multiset to define its adjacent-NUMERIC-label
Kendall distance, and sum these distances over all parents. Denote the
initial sum by D and the sum after Q by D_Q. These local metrics are
legitimate because every step of Q preserves each parent's multiset.
No claim is made after a later gap mixes different d-parents.

## CD2. Exact internal fee cancellation; bounded cross-child price

The Kendall distance equals the number of physical-pair comparisons
whose orientations differ between x and y. Comparisons within a single
child change exactly on its initially inverted pairs, so their total
is precisely w. Let X be the remaining count, between DIFFERENT child
chains inside the same parent. Then exactly

    D=w+X.                                         CD2a

For a uniform bound, analytically repair one child at a time. Its
swapped pairs are disjoint adjacent ranks in its own sorted key set.
Their open numeric intervals are disjoint. An outside key of that
parent belongs to at most ONE such interval, and contributes at most
two changed comparison indicators with this child. For a parent with
length m and child lengths m_i, this gives at most
sum_i2(m-m_i)<=2(t-1)m cross-child changes along the repair path.
Triangle inequality bounds the final distance by that path distance;
the internal part is w exactly. Summing over genuine parents yields

    0<=X<=2(t-1)N.                                 CD2b

No global-rank-span bound on the swapped keys is required. Their ranks
can be far apart globally; the disjoint CHILD intervals control how
often the other parent's keys can be affected. This is why merely
charging each swap by its global span would miss this linear bound.

## CD3. Keep the unconsumed distance at every real checkpoint

Apply the existing first-collision argument in each parent's intrinsic
rank space. Along a shortest adjacent-label path between two inputs,
a complete gap-sort either preserves an edge or coalesces its endpoints.
Fee differences can occur only on coalescing edges. If there are z such
edges, |Delta W| and|Delta C| are at most z, while the output distance
is at most D-z. Hence for a whole common Q, by telescoping,

    |W_Q(x)-W_Q(y)|<=D-D_Q,
    |C_Q(x)-C_Q(y)|<=D-D_Q.                         CD3a

Substitute D=w+X and subtract the actually executed baseline cleanup:

    W_deferred-W_baseline <= X-D_Q,
    C_deferred-C_baseline <= X-s+R-D_Q,
    scans_deferred-scans_baseline = -s,
    TOTAL_deferred-TOTAL_baseline <=2X-2s+R-2D_Q.    CD3b

All signs and records matter. These are upper bounds, not equalities
of actual costs and not pointwise dominance of either construction.
At Q empty, the bounds recover the exact savings of omitting the
cleanup. The residual D_Q must stay attached to the actual two states;
it cannot be erased when later mixing different parent key sets.

## CD4. A common completed endpoint permits genuine word substitution

If Q ends with d (or establishes full d-order), both paths finish at
the unique sorted arrangement of their common d-chain multisets. Thus
Q(x)=Q(y) and D_Q=0. Any arbitrary common suffix can then be appended,
with identical subsequent states and fees. The move penalty is at most

    2(t-1)N; in particular at most2N when d=a/2.

This licenses a fixed, input-independent deletion in a full Shellsort
word whenever the actual entrance's2a,3a orders are proved uniformly and
the following module stays within d-chains until its completed endpoint.
The deferred module need NOT inherit the baseline's matching orders;
CD3 applies to literal full insertion and pays any long chains.

Multiple deletions require checking those entrance premises AFTER the
other deletions, and accounting for every remaining cross-child price.
One cannot remove several cleanup passes using only the orders acquired
by the original undeleted word. Nor does O(N) per deletion prove a
subquadratic-log bound if their number is quadratic-logarithmic.
The lemma is a paid interleaving primitive, not an already optimized
whole-word construction or a stronger version of the unrestricted goal.

## Literal same-input verification

scratch_root_oct27_deferred_matching_cleanup.py forms a genuinely paid
common prefix [4a,6a,2a,3a] before each tested deletion. It computes the
full intrinsic pair distance in each parent, its exact internal/cross
split, actual records, and both subsequent executions at EVERY common
pass checkpoint. It also checks equality at the final d-sort.

All5912original permutations at N2..7, a2,d1 were checked, plus150
ordinary larger cases through N256 and t2,3,4 with unequal parent sizes.
One actual N6 source [2,1,0,5,4,3], a2,d1,Q=(5,3,1) has
w2,c5,s4,D6,X4. Deleting the cleanup adds4moves, removes1comparison
and4scans: TOTAL decreases by1. This realizes the exact move allowance
X, while demonstrating why moves/comparisons/scans cannot be conflated.
No finite maximum is extrapolated as an asymptotic theorem.

## CD5. Simultaneous deletions have one signed distance-injection account

2026-10-28, solo root continuation. The earlier single-cleanup theorem
does not license reusing its entrance premises after arbitrary deletions.
There is, however, a correct simultaneous comparison which keeps those
premises on ONE baseline history and pays the actual discrepancy of the
modified history. It reuses the existing first-collision contraction;
the contribution is the explicit batch formula and its sharp limitation.

Fix one ordinary original x and one finite baseline word w. Choose a
KEEP/DELETE mask before seeing the input. Run the baseline y through
every request and the target z through the kept requests only. Both
start at x. At every baseline checkpoint define

    D_t=dist(z_t,y_t)

in ONE fixed adjacent-NUMERIC-label Kendall metric. The full ordinary
rank metric works for arbitrary gaps. A fixed parent-chain intrinsic
metric is also possible if EVERY compared request preserves the same
parent multisets; changing parent partitions is not free.

At a kept request, the already proved same-word contraction gives

    D_t<=D_(t-1),
    |W_t(z)-W_t(y)|, |C_t(z)-C_t(y)|
       <=D_(t-1)-D_t.                           CD5a

At a deleted request, z does nothing and only y executes its real
complete pass. Define its SIGNED discrepancy injection

    J_t=D_t-D_(t-1),
    J=sum_(deleted t) J_t.

An individual J_t may be negative. It must not be replaced by the
distance of an independent repair unless one deliberately accepts a
weaker bound. Telescoping this ONE distance yields the exact identity

    sum_(kept t)[D_(t-1)-D_t]=J-D_T.            CD5b

In particular the TOTAL J is nonnegative and at least D_T, even though
individual injections need not be. Let W_del,C_del,S_del be the actual
baseline fees of deleted requests, on their genuine baseline entries.
Summing CD5a, subtracting those omitted fees, and keeping the exact
scan difference gives

    W_target-W_base <=J-W_del-D_T,
    C_target-C_base <=J-C_del-D_T,
    scans_target-scans_base =-S_del,
    TOTAL_target-TOTAL_base
       <=2J-(W_del+C_del+S_del)-2D_T.          CD5c

These are simultaneous whole-word inequalities for ONE original input.
Every baseline acquisition and target request is present in its own
actual fee. The target is not assumed to remain matching or inherit
an order established only by a deleted pass. If final gap1 is kept,
both words sort and D_T=0. More generally a proved common terminal
order in fixed parent chains gives the corresponding equality of
endpoints. Without it, the target must not be called a completed sorter.

For an optional upper bound, let kappa_t be the numerical-label
distance between y immediately before and after the deleted pass.
Triangle inequality gives J_t<=kappa_t. When the BASELINE entry holds
2g,3g, CD2 may bound kappa_t by W_t plus its cross-child price in a
legitimate fixed parent metric. This needs no matching premise on z.
It is a valid way to compare many deletions without applying a
single-deletion entrance theorem to the wrong history.

The potential improvement is in the actual signed J, which can be
smaller than sum kappa_t. The theorem does NOT prove that J is O(N),
or independent of the number, size, or location of the deleted gaps.
For a useful sparse word, that bound must hold uniformly over the
original input class and include any real prefix producing it.

## CD6. The batch move bound can be exactly sharp with a quadratic penalty

The initial error cannot be made small solely by batching all deletions.
Take the ordinary reverse input x_i=N-1-i and the full descending Pratt
word of2^a3^b<N. Its complete passes have their genuine2g,3g parents
already held or vacuous, so the baseline has W_base=O(Nlog^2N) and
all comparisons/scans are paid. Delete every request except final1.
The target is the same reverse input until that last common pass.

For ANY intermediate ordinary baseline state y,

    dist(reverse,y)=binom(N,2)-Inv(y).

This follows directly from the relative label permutation: composing
with reversal complements the inversion count. Hence the signed
injections telescope through the deleted prefix to

    J=binom(N,2)-Inv(y_before_final1).

The baseline final1 moves are exactly Inv(y_before_final1), while the
target final1 moves are binom(N,2). Since D_T=0,

    W_target-W_base
      =binom(N,2)-W_base
      =J-W_del.                               CD6

Thus the CD5c MOVE bound is an equality on this actual family. Its
penalty isTheta(N^2) for sufficiently largeN. This is not merely a
large overestimate caused by using separate local repair bounds;
the signed global account itself must pay that much in this case.
The target comparisons are also binom(N,2), while the baseline has
O(Nlog^2N) comparisons. The huge loss is actual, not a scan convention.

This excludes no carefully selected smaller deletion mask. It proves
that a batch argument must use substantive information about which
requests remain and how their common execution dissipates discrepancy.
The ordinary all-pass baseline guarantees alone are insufficient.

Fresh `verify_root_oct28_batched_cleanup_deferral.py/.json` executes267
paired complete ordinary histories, with3,742 kept/deleted checkpoints.
It checks every CD5 formula at every checkpoint, actual baseline
parent premises where invoked, and complete sorting of BOTH outputs.
The histories include repeated/nonmonotone/vacuous requests and215
strictly NEGATIVE individual injections; their signs are retained.
Seven reverse-input Pratt families verify the exact CD6 equality.
All checks exit0. AtN512, deleting all but1 increases moves from668
to130,816, and J-W_del=130,148 equals that actual increase exactly.
The global optimality goal remains open; no uniformly inexpensive
deletion pattern has been proved here.
