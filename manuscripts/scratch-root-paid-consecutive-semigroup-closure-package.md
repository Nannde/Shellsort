# Paid acquisition plus exact Apéry-window closure for a consecutive pair

2026-10-14. Root alone. This is a main-direction accounting lemma that
continues section420: the retained semigroup is acquired by actual passes,
then its moving-window basis is executed. It is a generic image-class
bound, not a claim that an optimal unrestricted word must close every
band. New derivation is not Lean-verified.

## Setup

Take N=2H and H=tq with integers q>=2 and t>=1. Execute the two actual
passes q and q+1, then execute once every missing first-window basis gap

    B={H+r : t+1<=r<=q-1}.

The positive retained closure after the first two passes is
S=<q,q+1>. Section420 gives, exactly,

    B_S(H)=B,                 |B|=b=max(q-1-t,0).

The order of q,q+1 and the basis gaps is arbitrary for the semantic
closure statement. Here “paid package” means that all of these passes are
actually present in one fixed input-independent word; no prefix cost is
discarded.

## Exact mandatory scan price

Every gap g<N insertion pass makes at least N-g key comparisons on every
input. Therefore this package has the exact input-independent mandatory
scan price

    P(N,q,t)=(N-q)+(N-q-1)+sum_(r=t+1)^(q-1)(N-H-r).

At N=2H this is the exact total comparison count for the generic basis
closure component, because every first-window basis gap b lies in[H,2H)
and each of its chains has at most two positions. The q and q+1 passes
may make additional comparisons on longer chains; P is their compulsory
scan component and is not asserted to be their full cost.

Writing b=max(q-1-t,0), the closed form is

    P(2tq,q,t)=4tq-2q-1 + b*tq - b*(t+q)/2.       (422.1)

If t>=q-1, b=0: the pair q,q+1 already holds the entire band[H,2H)
through its additive closure, and the package price is4tq-2q-1. This does
not mean the whole input is sorted; it only means this band adds no generic
primitive obligation.

For t<q-1, the basis contribution is exactly

    P_basis=b*tq-b*(t+q)/2,

because the required gaps are H+t+1,...,H+q-1. Thus joint semigroup
sharing removes t first-window passes relative to retained q alone, while
the two acquisition passes cost 2N-2q-1 mandatory comparisons. This is an
actual paid tradeoff, not a free Apéry-state reduction.

## Longer arrays and the move component

For N>2H, additionally suppose all older gaps >=2H are already held at
entry. Section387's span barrier makes every basis gap in[H,2H) a matching
on the actual history, so the basis moves are at most floor(N/2)b. The
same package therefore satisfies the comparison upper

    C_package <= (N-q)+(N-q-1)
       + floor(N/2)b + sum_(r=t+1)^(q-1)(N-H-r).    (422.2)

This bound deliberately leaves the actual q and q+1 acquisition moves and
extra failed comparisons explicit; it is not an all-word upper. If those
two passes themselves are supplied by a previously proved matching entry
class, their move terms can be added separately, but that premise cannot
be inferred from the semigroup alone.

## Consequences for cross-scale stitching

The formula gives a concrete shared-obligation rule. At scale H=tq, adding
q+1 to an already retained q is worthwhile only after charging its roughly
N scan fee; its benefit is exactly t removed basis colors, with scan value
approximately tN. The ratio is therefore controlled by the actual integer
parameters, rather than by independently summing q-1 obligations for each
divisor. In the conductor regime t>=q-1, later band closure is free in the
generic semantic sense, but reaching that regime still paid for the pair
and does not settle smaller scales or the final gap-one sort.

This package is compatible with the 421 warning: for random-input work,
the state “S=<q,q+1> retained” does not reset the pushforward distribution
to a uniform image. The present statement is an ALL-entry scan/closure
accounting identity and uses no average distribution. It also does not
prove that a single schedule can acquire the same pair cheaply and
compatibly at every scale. That cross-scale actual-traffic problem remains
the main unresolved task.

## Verification scope and boundary

The companion verifier independently computes additive closure, the
Apéry-window holes, the symbolic scan sum and literal insertion comparison
counts for N=2H. It tests all q<=32 and t<=32 parameter pairs, plus
rectangular N>2H basis matching cases with a held long-gap entry. The
all-size formulas follow from section420's exact basis theorem and the
arithmetic progression sum, not from these finite tests.

This is a paid generic closure component, not a matching lower for all
Shellsort schedules, not a full sorting upper, and not a secondary
uniform-input O(N log N) result. Main worst-case matching and secondary
average-total questions remain OPEN/ACTIVE.
