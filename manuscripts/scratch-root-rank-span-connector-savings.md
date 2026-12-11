# Whole-word savings require paid nonadjacent-rank transport

2026-10-14. This is a uniform per-input bound for actual connector costs,
plus an explicit source whose old circulation is excluded while its paid
cost increases. It reuses §307's adjacent numerical-rank Lipschitz theorem;
the transposition decomposition is classical. No priority or Lean claim.
It does not close the all-fixed-gap-word optimum or reject the burst candidate.

## Universal statement, including the prefix fee

Fix any two input-independent finite gap words P,Q and a genuine input
permutation x. They may have arbitrary order and repetitions; Q need not
complete sorting. Let y=P(x). In the conceptual adjacent-q-chain exchange
realization of standard complete insertion passes, let

    w=W_P(x), c=C_P(x),
    A=sum_(successful exchanges in P) (larger global rank-smaller global rank).

The ranks refer to the same original ordering of all N distinct keys;
they are not physical distances or ranks within an individual chain.
This realization has exactly the standard insertion move/comparison fees.
The actual whole-word budgets satisfy

    W_Q(x)-2(A-w) <= W_(P Q)(x) <= W_Q(x)+2A,
    C_(P Q)(x) >= C_Q(x)+c+w-2A.

Equivalently, the achievable savings obey

    W_Q(x)-W_(P Q)(x) <= 2 sum_(P exchanges) (rank span-1),
    C_Q(x)-C_(P Q)(x) <= 2A-w-c <= 2(A-w).

These are necessary savings capacities, not sufficiency statements. A large
rank-span sum need not produce any saving, and these inequalities do not
upper-bound the full sorting cost by that sum. They retain the one input,
the unchanged suffix, and the entire actual prefix fee.

If every successful prefix exchange has global numerical rank span1,
A=w and consequently

    W_(P Q)(x) >= W_Q(x),
    C_(P Q)(x) >= C_Q(x)+(c-w) >= C_Q(x).

Thus such a prefix cannot improve this input's paid moves or comparisons,
even if it imposes new retained order constraints. Physical adjacency,
chain matching, or adjacency among a chain's ranks is not the hypothesis:
the exchanged values must be adjacent among all N global numerical ranks.

## Proof using the fixed suffix, without a conditional-max substitution

Exchange adjacent numerical labels r,r+1 in two initial arrays. Until
their first common q-chain in the fixed word Q, all comparisons with any
third label have the same outcomes, outputs remain label-swapped, and
stage costs agree. At the first common chain, the complete sorted outputs
coincide. Its input inversion count differs by one; the minimum-record
correction makes standard comparison costs differ by at most one too.
All future arrays and costs agree. If no such common chain occurs, all
costs agree throughout. Therefore, for every Q,

    |W_Q(x)-W_Q(label_swap_(r,r+1) x)| <= 1,
    |C_Q(x)-C_Q(label_swap_(r,r+1) x)| <= 1.

This is the already proved whole-original-input Lipschitz fact of §307.
It is not a statement about conditional output maxima or cumulative
cost-weighted fibers; those have separate known amplification boundaries.

Swapping labels a<b is a sequence of2(b-a)-1 adjacent numerical label
swaps: move the first label up the intervening labels, then undo the
interior changes in reverse order. Hence a transposition of rank span d
can change either fixed-suffix fee by at most2d-1. Follow the actual
successful exchanges of P on the same initial input. Triangle inequality
gives

    |W_Q(y)-W_Q(x)|, |C_Q(y)-C_Q(x)| <= 2A-w.

Add the paid prefix costs w or c to obtain the theorem. This is an
analytic proof for every N and every finite pass count; finite audits
check its implementation rather than extend its scope.

The factor2 in the move-saving bound is sharp. For N>=3 let x be full
reverse, P=(N-1), Q=(1). The prefix makes one successful exchange of
rank span N-1, eliminating2N-3 ordinary inversions. Adding its one move
back, the paid saving is exactly2(N-2)=2(A-w). This is an explicit
all-length attainment example, not an optimal-complexity theorem.

## Exact arc guards distinguish a state from a whole rank cycle

On a k/(k+1)-sorted rank cut define the conserved slack of §341:

    sigma_i=1+1{i=k-1}+a_i-a_(i+1 mod k), sum sigma=k+1.

For an old gap g=ell*k+s,0<=s<k, summing differences along a cyclic arc
gives

    a_(r+s mod k)-a_r=s+floor((r+s)/k)-sum_(j=0)^(s-1) sigma_(r+j mod k).

Thus that cut is g-sorted exactly when every length-s cyclic arc has
slack mass>=s-ell. This is an exact integer old-order constraint, not a
cost price or a marginal relaxation.

The ascending-color rank cycle0,1,...,k-1 increments each count once.
When sigma_(k-1)>0 this cycle is legal for the old k/k+1 constraints.
To retain g-order at **every phase** of that cycle, the stronger condition is

    arc mass >= s+floor((r+s)/k)-ell, for every r, when s>0.

For s=0 it is automatic. Nonwrapping arcs already have the initial
bound; a wrapping arc has a phase in which its target count was incremented
but its source count was not, requiring one extra slack unit. The same
condition says the honest affine cycle source X_i=i+v_(i mod k),
v_r=sum a-k a_r, is g-sorted. Admitting just the initial cut does not
admit the full original rank path.

This guard identity applies to the candidate's actual dyadic m/m-1
anchors by taking k=m-1. The dyadic/minus-one backbone above those anchors
is in<k,k+1>; only effective extra connectors impose nonredundant guards.
The independent guard/source exploration remains a separate unregistered
lab. No small cost follows from the guard identity alone.

## A long physical connector excludes the old cycle but increases paid moves

Use the exact k256/p257 count vector of §341 and its coherent period256
source v_r=3506-256a_r. The maximum backward count step is7, attained
only at residue59. Set g=7*256-1=1791. Every adjacent g-chain value
difference is

    X_(i+g)-X_i=256(7-(a_(r-1)-a_r))-1.

It is -1 at the sole residue59 and at least255 everywhere else. There
are no inversions at longer g-chain separations: any such path includes
a positive step unless it consists of the single negative step; over
one full residue cycle its value increment is256g>0. The negative edges
are disjoint. Therefore the full g-pass exchanges one global adjacent
numerical-rank pair per period, with moves1 and paid rank-span sum1.

For the old ascending rank cycle, the initial weak arc guards all hold,
but one whole-cycle guard fails at residue59. Thus adding g-order really
excludes that original high-fee normalized rank cycle.

Nevertheless, with Q=(255,...,1), exact whole-period fees are

    W_Q(X)=74576,
    W_Q(Q_g X)=74577,
    W_(g Q)(X)=1+74577=74578.

The exclusion does not make the paid input cheaper. The post-connector
input has its own actual trajectory; it cannot be replaced by a fresh
low-cost mixture merely because the original rank cycle is no longer
admissible.

The independently counted period values are source lower densities,
never finite whole-array uppers. For an exact finite audit, restrict the
same raw keys to N consecutive sites and rank-compress once. Old256/257
orders remain true. Every actual g-pass exchange is still a global
adjacent-rank pair: raw value difference1 leaves no intervening rank
after finite standardization. Hence the universal no-saving theorem
applies for every such finite N>1791, including all boundaries.

Independent literal results:

| N | Paid g moves | Original Q moves | Paid (g,Q) moves | Increase |
|---:|---:|---:|---:|---:|
| 2048 | 1 | 356151 | 356153 | 2 |
| 4096 | 9 | 908744 | 908758 | 14 |
| 8192 | 25 | 2091522 | 2091568 | 46 |
| 16384 | 57 | 4477954 | 4478064 | 110 |

All four paid comparison costs also increase. The varying finite excess
is retained; no periodic coefficient is substituted for the exact finite
boundary calculation.

## Audit and next quantitative obligation

Standalone verifier imports no optimizer, search module, old map, or fast
affine kernel. It checks49806 adjacent-label cost cases,145620 arbitrary
rank transpositions,35 explicit numerical-label decompositions,124008
paid-prefix inequalities including20498 all-adjacent-prefix cases, nine
sharp reverse families,511 direct periodic passes, and four complete
finite connector/suffix histories. Words include arbitrary order,
repetitions, empty suffixes, and harmless inert gaps. General statements
come from the analytic Lipschitz/decomposition and exact key-difference
arguments, not numerical extrapolation.

For the full Shellsort goal, successful admission into a more constrained
state set is insufficient evidence of a low fee. A connector must either
perform genuinely useful nonadjacent-rank transport, satisfy a paid drift
inequality on the same input, or move the actual weighted history into
a uniformly bounded fee envelope. The rank-span bound is a necessary
capacity, not that envelope. Neither this result nor the specific source
settles the burst candidate's all-input budget or the universal optimum.
