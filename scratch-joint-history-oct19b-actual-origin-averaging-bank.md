# A common quadratic bank for origin averaging along the actual history

2026-10-19. Positive identity for the actual successful gates. It does
not assert that arbitrary entropy increase is paid by this quadratic
bank, and hence does not close the large-span remainder.

## OA1. The averaging process shares the complete actual gate list

At every physical site begin with a unit mass at that original site.
At each successful inverted exchange of the actual ordinary Shellsort
execution, replace BOTH endpoint origin distributions by their
average. Keep every actual successful gate, including those involving
keys outside any particular numeric interval. No gate is inserted or
removed, and the original Shellsort key execution is unaffected.

Let mu_i be the mean original physical label at the current site i.
Let x_i be the actual current numeric key at that site and put
e_i=mu_i-x_i. Initially mu_i=i, so sum_i e_i^2=Q(x_initial).

## OA2. Exact comparison-with-averaging identity

At an actual gate i<j with x_i=a>b=x_j, write delta=a-b. Averaging
projects the two mu coordinates onto their common mean; the actual
keys are exchanged. Thus, on these two coordinates,

    e_new = average_projection(e_old) + (delta/2,-delta/2).

The two terms are orthogonal. Consequently

    ||e_new||_2^2
       =||e_old||_2^2-(e_i-e_j)^2/2+delta^2/2.      OA1

Summing over the ENTIRE same actual history gives

    sum_gates (e_i-e_j)^2
       <=2 Q_initial+sum_gates delta^2.              OA2

This is independent of matching participation, gap order, and any
symbolic origin disjointness assertion.

## OA3. The origin variance is jointly bounded

The total origin distribution variance at current sites is

    V_t=sum_i [E(origin_label^2 at site i)-mu_i^2]
       =sum_i i^2-sum_i mu_i^2.

Averaging increases it by (mu_i-mu_j)^2/2 at a gate. Since
mu_i-mu_j=(e_i-e_j)+delta, OA2 yields

    V_t <=sum_gates[(e_i-e_j)^2+delta^2]
        <=2 Q_initial+2 sum_gates delta^2.           OA3

Both OA2 and OA3 use one initial quadratic bank; they do not restart
when a new interval, core, or phase is inspected.

For example, suppose all gaps in a portion of the history satisfy
g>=q and its initial hard displacement is R. Hard displacement never
increases, so every inverted endpoint pair has delta<2R. Its actual
quadratic drop is 2g delta, and therefore

    sum delta^2 <=(R/q)sum 2g delta
                <=(R/q) Q_initial.                 OA4

If R/q is bounded by an absolute constant, OA3 gives
V_t=O(Q_initial). Also OA1 gives ||mu-x||^2=O(Q_initial).
As current Q(x) never exceeds Q_initial, triangle inequality gives
||mu-position||^2=O(Q_initial). Consequently the complete origin
physical second moment obeys

    sum_i E[(origin_label-i)^2]
       = V_t+||mu-position||^2=O(Q_initial).         OA5

In the common scale regime Q_initial=O(Nq^2), the average origin
spread stays O(q), even after the entire actual matching history.
For unbounded R/q the explicit dependence in OA3--4 must be retained.

## OA4. What a move admission would additionally need

If the two incoming symbolic origin supports are disjoint, this
averaging gate increases the sum of their Shannon entropies by exactly
2 log(2). Such disjointness is supplied by the already proved origin
argument inside an appropriate coefficient-free support band; it is
not supplied automatically over a reordered or concatenated word.

OA5 alone permits many disjoint origins densely clustered in an
interval of length q, hence permits entropy of order log(q) per key.
It cannot be converted into a constant price for each successful gate
without a geometric or arithmetic statement about the actual origin
distribution. The intended use is to put that branch geometry and
the shared physical quadratic moment in one history, rather than
optimizing their witnesses separately.

## OA5. Numeric origins retain the actual span-squared source

Alternatively label every initial origin by its initial numeric key,
so e_initial=0. The identical actual gate list then gives the sharper
identities and bounds

    ||e_final||^2 + (1/2)sum (e_i-e_j)^2
       =(1/2)sum delta^2,
    V_final <=2 sum delta^2.                         OA6

In particular this uses all numeric spans in the ONE actual history,
including its large-span external comparisons. It does not assume
that every participating key belongs to a preselected interval.

If input origin supports at every gate of this complete block are
disjoint, its entropy is exactly 2W log(2). An integer-valued random
variable of variance v has entropy at most
(1/2)log(2 pi e (v+1/12)): add independent uniform noise of width one
and apply the Gaussian maximum entropy inequality. Apply this to
each site's origin law, then use concavity of log and OA6. It follows
that

    W <= C N log(2+sum_actual_gates delta^2/N).        OA7

Thus an arithmetic origin argument can retain the actual numerical
span-squared source instead of immediately replacing every origin
range by N. Disjointness over the entire stated block is essential.
Keeping the averaging distributions between different coefficient
bands does not make it true: overlapping supports have a smaller
Jensen--Shannon gain and need a new admission proof.

## OA6. Conditional physical index entropy needs only log(R/K)

For the physical-label process OA1, fix ANY integer K>=1 and write
Z=origin_label mod K. At each wire the exact information decomposition
is H(origin_label)=H(Z)+H(origin_label|Z). Conditional on Z, labels
are on a lattice of spacing K. The same discrete Gaussian entropy
bound used in OA5, applied to (origin_label-Z)/K, gives

    sum_wires H(origin_label|Z)
      <=(N/2)log(C[1+V_total/(N K^2)]).              OA8

Here conditional variance averaged over Z is at most the full
variance at that wire, and concavity of log justifies the sum. No
balanced output population conditional on Z is asserted or needed.

If the actual portion has hard R=K d, gaps at least K, and
Q_initial<=N K^2 d^2, OA3--4 yield the explicit general bound
V_total=O(N K^2 d^3), and thus OA8 is O(N log(2+d)). If additionally
R/K is an absolute constant, the sharper OA5 bound applies directly.
This controls the physical index entropy even when a g-runner has
length N/g much larger than d.

The coarse term sum H(Z) is still present. Moreover, passing origin
laws across an earlier completed phase may create overlaps, removing
the fixed entropy gain per successful gate. Neither resetting the
coarse labels for free nor treating conditional child counts as
balanced follows from OA8. Those are exactly the outstanding common
history admission obligations.
