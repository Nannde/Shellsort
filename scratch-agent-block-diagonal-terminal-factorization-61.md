# Exact elimination of internal merge dimensions for block-diagonal history

2026-10-10. Independent note; shared main text unchanged. This is a strict
positive terminal/source factorization under a strong and explicit history
condition. It gives no coupling gain or cheap-prefix theorem.

## History condition and local quantities

At a reachable prepass state `(pi,P)`, fix next gap h. Let C_c be the current
physical h-chain `c,c+h,...`, with token sequence pi restricted to it and
length N_c. Suppose P has **no relation between different h-chains**.
Equivalently P is the disjoint union of its restrictions P_c to these token
sets. This is a statement about current physical chain membership, not
merely about token-name residues.

Define the exact local inversion maxima

`K_c=max_{sigma extends P_c} Inv(pi_Cc,sigma)`.

When P_c has the two known alternating lists plus only same-orientation
cross arcs, main §141's union-area formula computes K_c in linear time.
For an arbitrary P_c it may still require a more costly oracle; factorization
does not solve arbitrary local precedence optimization.

## Exact factorization and h-dimensional global terminal

Any choice of local total extensions sigma_c and any interleaving of their
lists gives a total extension of P. Conversely every global extension has
exactly such local restrictions and chain-label interleaving. Because P has
no cross-chain relations, these two choices are independent.

The next-pass inversion reward depends only on sigma_c. After the complete
h sort, the token of rank t belonging to chain c is placed at physical
position `c+h j`, where j counts earlier ranks in the same chain. Therefore
the postpass footrule depends **only** on the chain-label word, not on its
internal local token orders.

Let `F_h(D)` be the maximum footrule over all increasing h-chain output
permutations (no extra cross-chain knowledge). Then the exact joint functional
is

\[
 \boxed{\max_{\text{compatible assignments}}
        [M_h+2F_{\rm post}]=\sum_cK_c+2F_h(D).}
 \tag{D1}
\]

This is an attained equality, not only an independent upper: combine each
local maximizing order with a chain-label interleaving maximizing F_h.

The label maximum has an exact h-coordinate grid. State k_c counts ranks
already assigned to chain c, total t=sum k_c. An edge selecting chain c
with k_c<N_c incurs footrule cost `|c+h k_c-t|`, then increments k_c.
Every label interleaving corresponds to exactly one path. Thus F_h is a
longest path on at most

`product_c(N_c+1)=O((D/h+1)^h)`

states and h times as many edges. This removes the two-list internal count
dimensions from the general 2h-coordinate grid: exponent h rather than 2h.
It remains fixed-h polynomial, not uniformly polynomial for growing h.

For any global threshold and a prescribed chain cutoff k_c, **every** local
extension still has a first k_c tokens and hence a valid local ideal cut.
Consequently the maximum complete local inversion reward conditioned only
on k_c is still K_c. A scalar total-cut count alone gives no local arc price.
To couple internal arc geometry to another chain one needs token membership
or other cross-chain history information that is absent from (D1).

## Closed form for next gap h=2

Put D=2b or 2b+1. The physical even and odd output chains have lengths
`a=b` or `a=b+1`. They are increasing. Their ordinary inversion maximum is
`max{a(a-1)/2,b(b+1)/2}=b(b+1)/2` by the two-list endpoint theorem.
For any permutation, footrule is at most twice its ordinary inversions;
therefore `F_2(D)<=b(b+1)`.

Whole-chain rank blocks attain that bound: for D=2b assign the odd chain
the lower rank block and the even chain the upper block; for D=2b+1 assign
the even chain the lower block. Summing the physical/rank displacements
gives exactly b(b+1) in either case. Hence

\[
 \boxed{F_2(D)=b(b+1),\qquad
 \max[M_2+2F_{\rm post}]=K_0+K_1+2b(b+1).}
 \tag{D2}
\]

If both local K_c use §141's union-area price, the entire joint value is
computed in O(D+number of local arcs) time, without any global-grid state
enumeration. This is a genuine structural exact compression, but the terminal
is still quadratic and there is no reward/terminal correlation gain: they
are provably independent in this history class.

For example, the real sorted-input prefix `(4)` has no cross h=2 chain
relations and forces each modulo-4 list increasing. The exact values are:

| D | local maxima (K0,K1) | exact next+2postfootrule |
|---:|---|---:|
| 5 | (1,1) | 14 |
| 6 | (1,1) | 26 |
| 7 | (3,1) | 28 |
| 8 | (3,3) | 46 |
| 9 | (3,3) | 46 |
| 10 | (3,3) | 66 |

An independent global rank-grid implementation checked each row and agreed.
The table is a diagnostic of the general exact factorization, not a new
asymptotic sorting bound.

## Scope and a smallest coupling boundary

The h=2 D4 entrance `P={0->3}` after a sorted-input gap-3 pass violates the
block-diagonal condition: its arc connects the two physical chains. Then
local K0=K1=1 and unconstrained F2=6 would give factorized value 14, whereas
the true joint maximum is 8. This known actual example shows why local
one-arc prices and cutoff counts cannot be inserted into (D1) while discarding
cross-chain history.

Similarly a physical history prefix consisting only of gaps divisible by h
keeps all comparisons within h-chains. Without subsequent nondivisor gaps,
it cannot establish any cross-chain terminal softness; the interleaving
maximum remains F_h(D). A successful global terminal certificate must impose
cross-chain rank allocation, not just optimize internal merges.

This result is complementary to a sparse-cross-arc corridor oracle. It
handles multiple chains exactly only when their histories are independent;
the corridor oracle optimizes a richer internal chain but does not remove
global chain allocation. Neither statement closes the actual early-prefix
cost gate.
