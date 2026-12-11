# Residue-minimized real kernels and positive-closure dominance

Date: 2026-10-27. A constructive nonmultiple-parent extension of EP.
It preserves a uniform output theorem and the full kernel price bound;
no subquadratic-logarithmic whole-prefix fee is claimed. Its actual
output need not equal a direct old g-sort. The proof relies on real
matching passes and positive order closure, not an abstract network.

## RK1. General finite ready-word replacement lemma

Let H be truly held and let S be the actual retained positive semigroup.
Suppose a finite original word d_1,...,d_m is genuinely matching-ready
in positive closure: immediately before d_i, its 2d_i and 3d_i belong
to <S,d_1,...,d_(i-1)>. Construct a different ACTUAL word sequentially.
For the requested residue s_i=d_i mod H, choose the smallest positive
x_i in that residue whose double and triple are in the CURRENT true
semigroup. If x_i is already held, omit its pass; otherwise execute
one complete-insertion x_i-pass and adjoin x_i. Every decision depends
only on retained integer gaps, not on numeric input values.

Then at every checkpoint:

    x_i<=d_i,
    S_new,i contains <S,d_1,...,d_i>,
    at most i actual passes have executed.           (RK1)

Proof is induction. Containment before i makes d_i itself a feasible
ready representative, so x_i<=d_i. After the actual matching pass or
legitimate no-op, x_i is held. The integer d_i-x_i is a nonnegative
multiple of H, so d_i is held as well. This preserves containment.

The retained order set therefore dominates the original word's positive
closure, although the actual permutations may differ. All ordinary
convex displacement stocks contract along the new real passes. No
pointwise comparison between the two permutations' arbitrary suffix
fees is asserted. No old direct macro endpoint identity is required.

For exact Apéry w modulo H, x_i is the explicit integer

    b_i=max(1,ceil(w_(2s_i modH)/2),ceil(w_(3s_i modH)/3)),
    x_i=s_i+H max(0,ceil((b_i-s_i)/H)).

Each executed replacement pass is genuinely 2/3-ready and matching,
so TOTAL<=3n per executed pass, including actual comparisons and scans.

## RK2. Nonmultiple replacement of a paid ternary kernel

If a requested g has actual parents 2g and 3^a g, its usual literal
word 3^(a-1)g,...,g satisfies RK1. Request instead only those residues
in that order, choosing CURRENT ready minima at every step. In general
the resulting real helpers are NOT multiples of g. RK1 shows their
final positive closure contains every original helper and g, using
at most a matching passes. The last requested ready representative
x<=g is itself held and has the target residue.

This is a strict expansion of the paid EP choice grammar. It uses the
same original depth price, can obtain smaller nonmultiple ancestors,
and may make additional orders available for later macros. It does
not retain exact F_g as its numeric endpoint, so SELECTIVE theorems
requiring unchanged macro outputs cannot be applied to it unchanged.
Instead its output is proved from its genuinely acquired gaps.

## RK3. A uniform first-table-free full prefix

Use EP's H,t,p,J and cap power r. At each requested coefficient residue
c_j2^v, construct the RK2 replacement candidate for each depth
a=1,...,ceil(log_3(2^t+3)). Keep candidates whose last ready representative
x satisfies floor(x/H)<=A_v, where

    A_v=2^v2^ceil(r(h-v)/t).

Choose by any input-independent arithmetic policy, for example least
actual surviving pass count with smaller endpoint as tie-breaker.
Execute the chosen real replacement word on the original array. The
state used in every candidate computation is its actual entry semigroup;
the unchosen hypothetical words are not added to the retained state.

A feasible candidate always exists. EP4 supplies a true OP witness g
under the current actual endpoints with 2g and ell*g held. Setting
a=ceil(log_3 ell) makes 3^a g held, so the original ternary kernel is
ready. RK1 replaces it at no greater depth and with final x<=g. Thus
the cap and the genuine endpoint induction remain valid, without a
free near-H first table or unchanged numeric macro endpoint.

The FULL conditional prefix therefore has

    actual passes K<=hJ ceil(log_3 ell),
    TOTAL<=3nK, scans<=nK,
    C_out<=H(2^ceil(rh/t)+1)(p-1)(J+1)-H+1.         (RK2)

This is an all-size legitimate nonmultiple construction. The output
comes from actual positive negative-base root coverage. With
r/t<sqrt(2)-1 fixed below that boundary and t of order log h, it has
the same uniform PST-strength exponent as EP. The smaller desired fee
sum K=O(h^2/(log h)^epsilon) is still unproved.

## RK4. Reproducible finite candidates and continuing task

The companion standalone exact-AP driver evaluates every replacement
candidate, checks each real helper's true parents, and stores the
executed gap list. Least-price selection at h14,t4,r1 uses67passes with
conductor1147072, slightly stronger output than the earlier EP candidate
at the same67passes. Smallest-endpoint selection at h10,t3 uses68passes
with conductor536. These are finite observations, not a uniform fee
proof. No monotonicity of arbitrary future cost is inferred from the
positive-closure dominance.

The constructive target is to prove many future requests cheap because
the acquired NONMULTIPLE ready minima provide new positive parent
relations, or to choose a row/global depth budget with an aggregate
output certificate. RK1 makes this alternative an executable paid word
with a strong uniform fallback, rather than a fee-free closure rule.

The fresh standalone audit now verifies90 actual histories,2,466 true
matching-parent premises,1,233 executed passes and1,062 genuine module
held endpoints, including72 modules with genuinely nonmultiple helpers.
It records41,606moves,1,041,114key comparisons,1,000,623scans and a
separately executed entry acquisition TOTAL1,934,791. Independent fresh
residue Dijkstra recomputes10 complete output semigroups and checks
58,734 original-ready-kernel dominance cases, comparing every Apéry
entry rather than only its conductor. No exact old F_g endpoint is
assumed for the new word; its actual retained orders and displacement
bound are checked directly.
