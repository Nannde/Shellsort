# Exact competing-source dissipation; all sorted-half cover optima are harmonic

2026-10-14. Root alone. All-size exact refinement of194's source
harmonic drift, plus extension of409's static-cover optimum from
half rotation to EVERY internally sorted pair of halves. Not
Lean-verified. No general linear bound on the dissipation is proved.

## A measurable external-depletion term for every source slot

Fix a properly colored fixed-role bipartite min/max graph, one
numeric input, and uniform random color order. At a current exposed
state let d_i be the number of CURRENT inverted edges incident with
left slot i. All these edges are unprocessed; eligible sets only shrink.

For an actual color, if i swaps with a right partner of value-rank
q among its d_i CURRENT lower neighbors (rank1 is smallest), put
b_i=q−1. If i does not swap, put b_i=d_i. Now execute the ENTIRE
real matching, including all other source swaps, and measure its
new inverse degree d'_i. Then

    d'_i<=b_i,
    X_i=h_(b_i)−h_(d'_i)>=0.

b_i is the degree after i's OWN internal star swap only: its new
value equals the chosen right value and exactly q−1 of the other
old neighbors remain lower. Other right values can only rise, removing
additional candidates. If i did not swap, only those competing right
updates can reduce its degree. Thus X_i is actual competing-source
depletion, not frozen background or a guessed future partner law.
The global color is a matching, so those other updates do not touch i
and the analytical internal-first order commutes with the true pass.

Conditional on the exposed history with r remaining colors, each
current lower neighbor has its own distinct incident color. Summing
the baseline h_(d_i)−h_(q−1) over its d_i eligible colors gives d_i,
by sum_(q=1)^d h_(q−1)=d(h_d−1). Therefore

    E[fee_i+h_(d'_i)+X_i | history]=h_(d_i).

Summing over the SAME physical source slots and REAL global rounds,
not over independently worst ranks, gives the exact martingale

    W_t+sum_i h_(d_i(t))+sum_(actual earlier rounds c)sum_i X_(i,c).

All current degrees are0 at termination, so for EVERY input and
properly colored graph,

    E_WORD W = sum_i h_(d_i(0))−E_WORD sum_actual(i,c) X_(i,c).

194's inequality follows by discarding this nonnegative loss. The
new exact interface identifies which real feedback must be retained
to beat it. A symmetric right-slot version is obtained by complementing
values and reversing the sides. No cross-source independence is used.

The decomposition is also409's left-star cover with fixed initial
neighbor sets: every success belongs to exactly one star, each color
has at most one internal success per star, so there is no overcoverage
or internal batching rebate. The nonnegative remainder is precisely
the external harmonic drop X. This does not assume an optimal cover.

## Exact optimal local-cover price for ALL sorted-half macro inputs

Now specialize to the ordinary H-macro graph i<=j and an input with
L_0<...<L_(H−1), R_0<...<R_(H−1). Let

    lambda_i=#{j:R_j<L_i},
    d_i=max(lambda_i−i,0).

The current available inverse neighbors of Li are exactly the interval
j=i,...,lambda_i−1. Give each inverted available edge(i,j) the dual
price1/(j−i+1).

For ANY admissible local-cover block U,V and any one of its inverted
edges(i,j), let p be the local decreasing-left index of Li and q the
local increasing-right index of Rj. Sorted halves give p=#{u in U:u>=i}
and q=#{v in V:v<=j}. EVERY cross pair in those two subcollections
is numerically inverted, since L_u>=L_i>R_j>=R_v. Block admissibility
forces every such pair available, hence max(U>=i)<=min(V<=j).
Therefore j−i+1>=p+q−1>=max(p,q), even when the entire block is not
a complete geometrically available rectangle.

Summing this edgewise inequality gives the dual block constraint,
so every nonnegative fractional full cover costs at least

    sum_(available inverse i,j)1/(j−i+1)=sum_i h_(d_i).

The left-star blocks attain this exactly. Thus410's optimal cover
value R on EVERY sorted-half state is

    R(x)=sum_i h_(d_i).

This is stronger than409's half-rotation-only calculation. It is
an EXACT same-input optimization statement, not an asymptotic upper
obtained by maximizing different rows on different inputs.

## The sorted class stays closed and its log loss is external competition

For color d, the updated left prefix is min(L_i,R_(i+d)), with its
unchanged suffix; minima of two increasing sequences are increasing
and the boundary remains ordered. The right suffix is max(R_j,L_(j−d)),
with its unchanged prefix, and likewise stays increasing. Hence every
actual color keeps both halves sorted.

Choose left stars as the predictable optimal cover at EVERY prefix.
The old fixed stars' post-prices remain exactly sum_i h_(d'_i), since
ordered edges never become inverted. The new optimum is the SAME
value by the preceding dual proof. Thus410's overcoverage, internal
rebate and reoptimization-saving terms all vanish on this choice;
ALL cumulative dissipation is competing-source depletion X.

198's proved reflection formula consequently supplies the explicit
structured-class identity

    E sum_actual X = sum_i h_(d_i(0))
                     − (1/2)sum_(rank-path edges e) f_(lowerheight(e)),

with f negative-height0 and the original198 conventions. The total
expected fee is <2H. At half rotation the dissipation equals
(H+1)h_H−H−E_H=Theta(HlogH). This is an exact demonstration of the
large mandatory feedback for this closed class; it is not a proof
of the corresponding lower for arbitrary disorder.

The general remaining gate can be stated explicitly as

    E sum X >= sum_i h_(d_i(0))−C(P+Q),

for an absolute C in the relevant graph/input class. This is equivalent
to a linear mean through the exact identity and remains UNPROVED.
An isolated record star has X=0 and cost h_degree, which is harmless
relative to its large endpoint set. It forbids simply claiming every
source must receive a fixed positive feedback loss. Sparse stars and
dense competing rows must be accounted for jointly.

## Verification and full-objective boundary

The verifier independently compares every selected partner's CURRENT
rank to literal full matching updates, checks d'_i<=b_i and exact
conditional harmonic equality, and telescopes complete small color
words. Sorted-half dual inequalities are checked on every admissible
small block; the exact-certified410 oracle is used only as an algorithm
under test, not as the reference proof. Complete sorted-half words
verify closure, star-optimality and zero reoptimization loss; half
rotation reproduces198's exact expected cost and external-loss sum.

No frozen verifier is rerun or modified. All-size claims follow from
the conditional current-neighbor law and dual/order-statistic proof.
Main matching worst-case bounds and secondary uniform-INPUT expected
TOTAL NlogN remain OPEN/ACTIVE; all probabilities here are WORD laws.
407's actual band roles allow this source-depletion interface to be
used conditionally, but cross-band cumulative lower and deterministic
all-input word selection still require independent proofs.

Completed independent audit:746 complete small macro inputs over4370
complete color words;13058 exposed conditional source-competition
equalities and26066 numerical color transitions. Sorted-half checks
include107 inputs,7623 admissible block dual inequalities,1814 complete
closure words and99 exact LP crosschecks. Another120 bounded generic
proper-colored states verify the same conditional identity. All final
checks passed; general cumulative feedback lower remains unproved.
