# A linear-cost prefix can create exponential bias inside its retained image

2026-10-14. Root alone. Secondary uniform-INPUT research, with a
main-direction boundary on what retained-semigroup information prices.
This specializes Reports03/29 and section271's weighted-fiber interface;
nonuniform fibers themselves are already known there. The contribution
here is an explicit all-size cheap-prefix amplification, same-support
order comparison, and exact paid continuation costs. Not Lean-verified.

## Exact model and elementary four-position calculation

Let N=4d, d>=1. The input is a uniformly random permutation of N distinct
keys. Use complete standard insertion passes, with successful shifts W
and actual key comparisons C. Consider the two fixed prefixes

    A_d=(3d,2d),             B_d=(2d,3d).

Both have the SAME retained positive closure S=<2d,3d> truncated below
4d, the SAME image H_S, and EXACTLY 3d comparisons on EVERY input.
Their chains have at most two entries in either pass, so each gate
makes exactly one comparison. Both prefixes have EW=7d/6, and W<=3d.
Acquisition of this retained S is therefore actually paid and linear.

The residue classes modulo d are independent four-position components.
Condition on the allocation of four keys to each labeled component.
Uniform original input then gives independent uniform relative
permutations in those components. In relative ranks 0,1,2,3, their five
possible output patterns and raw fiber sizes are:

| output pattern y | fiber a(y) for (3,2) | fiber b(y) for (2,3) | inv(y) | C_1(y) |
|---|---:|---:|---:|---:|
| (0,1,2,3) | 6 | 4 | 0 | 3 |
| (0,1,3,2) | 4 | 4 | 1 | 4 |
| (0,2,1,3) | 8 | 4 | 1 | 4 |
| (1,0,2,3) | 4 | 4 | 1 | 3 |
| (1,0,3,2) | 2 | 8 | 2 | 4 |

These five patterns are exactly the linear extensions of the position
constraints 0<2, 1<3, 0<3. The first word is the comparator network
(0,3),(0,2),(1,3), and the second swaps the two layers. Sorting each
two-entry chain is exactly the corresponding insertion pass. Enumerating
the24 assignments proves this finite table; the all-size result follows
from the independent component factorization, without extrapolation.
The total prefix shifts over those24 originals are28 for each word.
Weighting the last two table columns by a gives20 shifts and86
comparisons for the next pass; weighting them by b gives28 and88.

## Exact all-size fiber law and exponential density distortion

There are M=(4d)!/24^d possible allocations of four keys to each labeled
component. Each allocation has exactly5^d image states. Consequently

    |H_S| = M 5^d.

For an output y, let z_r be its four-entry relative pattern in component
r. Its number of original preimages under A_d is product_r a(z_r), and
under B_d is product_r b(z_r). Thus the actual uniform-INPUT output
law mu_A and the artificial uniform-image law U_S satisfy

    mu_A(y)/U_S(y) = product_r [5 a(z_r)/24].

For A_d the minimum density is (5/12)^d and the maximum is (5/3)^d,
both attained by ordinary outputs. The largest raw fiber divided by
the smallest is4^d. For B_d, the corresponding minimum and maximum
are (5/6)^d and (5/3)^d. These are cheap-prefix counterexamples to a
dimension-independent, or even polynomial, uniform-image domination
constant over all retained supports.

More strongly, mu_A and U_S become separated in total variation:

    TV(mu_A,U_S) >= 1-alpha^d,
    alpha=(sqrt(6)+4+3sqrt(2))/sqrt(120) < 1.

To prove this, use TV(p,q)=1-sum min(p,q) and min(p,q)<=sqrt(pq).
The one-component affinity is sum_y sqrt(a(y)/(24*5))=alpha;
independence multiplies it. The common allocation distribution cancels.
The strict inequality alpha<1 follows from Cauchy--Schwarz because the
five actual probabilities are not all1/5. No numeric approximation is
needed for the bound.

The SAME retained S does not even identify the actual pushforward law:

    TV(mu_A,mu_B) >= 1-beta^d,
    beta=(12+2sqrt(6)+4sqrt(2))/24 < 1.

Here beta=sum_y sqrt(a(y)b(y))/24. At the output with every component
pattern (1,0,3,2), mu_B/mu_A=4^d. Acquisition costs, support and all
retained gap orders agree, while the two laws have asymptotically
disjoint typical sets. This does not contradict equality of their
supports or any valid ALL-entry upper bound in419/420.

## Exact paid costs after the next divisor pass

Append gap d. This sorts each four-entry component completely. By the
table, and accounting for the actual input law rather than uniform H_S,

    A_d then d: E W_d=5d/6,    E C_d=43d/12;
    B_d then d: E W_d=7d/6,    E C_d=11d/3.

Uniform H_S would instead predict EW_d=d and EC_d=18d/5. It is wrong
for both histories. This is only a linear discrepancy for this bounded
four-entry continuation, despite the exponential density distortion;
no asymptotic complexity separation is claimed.

Including the PAID prefixes gives

    E W_(3d,2d,d)=2d,        E C_(3d,2d,d)=79d/12;
    E W_(2d,3d,d)=7d/3,      E C_(2d,3d,d)=20d/3.

Both completed histories now produce the uniform distribution on the
d-sorted image: each final state has24^d original preimages. This is
section271's completed-divisor/gcd barrier in a small explicit case.
Each cost law also factors over the components; there is no assumption
of uniform output at the INTERMEDIATE retained semigroup.

For ANY common fixed legal suffix tau, its expected moves and comparisons
are identical after these two histories, so the differences remain

    E W_(2d,3d,d,tau) - E W_(3d,2d,d,tau) = d/3,
    E C_(2d,3d,d,tau) - E C_(3d,2d,d,tau) = d/12.

Taking tau=(1) gives ordinary complete sorting words for every N=4d.
They share the same support and scan budget10d-1, counting the repeated
gap1 when d=1. Their common suffix may have large cost; this example
does not achieve an all-N average O(N log N) bound and does not exclude
one. No input adaptivity or random WORD is involved.

## Consequence for the two research directions

The retained semigroup remains an exact semantic state for generic
closure obligations, as420 proves. It does not determine the probability
measure needed for random-INPUT continuation budgets, even after a paid
O(N) prefix. A potential valid on ALL entries can still be used safely;
an averaged potential must use the actual pushforward mass, a proved
dominating measure with its paid constant, or an actual restoration
barrier such as the completed d-pass above.

Reports29/271 already supply weighted-fiber pushforward and divisor
restoration. This example quantifies why those interfaces must accompany
Apéry-window support optimization. It does not rule out compressed
upper bounds, rank/residue estimates or useful small observables, and
does not revive the general fixed-order exact-distribution closure
already excluded in336. Main matching and secondary uniform-INPUT TOTAL
O(N log N) remain OPEN/ACTIVE.

Independent verification is recorded separately. It checks literal
insertion against the comparator network, all original permutations
through N=8, complete local products at N=12, exact conditional fibers,
comparison counts, suffix transfer, and the algebraic density formulas.
