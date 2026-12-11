# Actual rank reserves after the first odd connector

2026-10-11. Independent note and verifier. Shared manuscript and registered
verifiers unchanged. This studies an active nondivisor prefix on a fixed
distinct-rank refinement of the parity binary source, rather than a new
no-op entrance selected after the prefix. It gives a super-n-log-n lower
for a one-odd-connector class, an exact cheap multiple-connector trajectory,
and an actual space-allocation variational comparison lower. It does not
prove a matching universal Pratt lower.

## 1. The source and its exact first-connector state

On n=2H positions put

    D_H = (H,0,H+1,1,...,2H-1,H-1).

Its threshold H is the binary source (1,0)^H, with both numerical bands
refined in increasing physical order. It is 2-sorted, so EVERY even pass
is initially inert. Preservation of 2-sortedness implies that every later
even pass also remains inert, including after arbitrary odd mixing passes.

Let the first odd connector have gap q<2H. All earlier even gaps leave
this exact original input unchanged. For low rank i, originally at 2i+1,
write r=(2i+1) mod q. Its new chain index is the number of earlier low
ranks in that chain, namely floor((2i+1)/(2q)). All high ranks in that
chain exceed it. Thus its actual completed-pass position is

    p_q(i)=r+q floor((2i+1)/(2q)).                       (OR1)

Its new physical parity is equivalently

    a_i=(1+floor((i+(q+1)/2)/q)) mod 2.                 (OR2)

The original source is invariant under reverse-complement. Complete
chain sorting commutes with that symmetry. Therefore the parity of high
rank H+i is 1-a_(H-1-i). The output is still 2-sorted; its parity assignment
to all ranks uniquely determines the full distinct-rank output.

In low-rank order, OR2 has an initial parity-1 run of length (q-1)/2,
then alternating full parity runs of length q, with a truncated last run.
This is an ACTUAL generated rank structure, not a fixed image assumed to
exist at entry to a later stage.

The first-pass cost is also exact. Its input inverted pairs are a high
rank at 2i and a low rank at 2j+1, j>=i. Their separation is 2(j-i)+1.
It lies in a q-chain precisely when

    j-i=(q-1)/2+tq,    t=0,1,... .

Writing A=floor((H+(q-1)/2)/q), the complete insertion cost is

    W_q(D_H)=A(H-(q-1)/2)-q A(A-1)/2.                 (OR3)

These are the input chain inversions of ONE source and one active pass.

## 2. Exact residual functional on every actual 2-sorted state

For any 2-sorted permutation x, let a_r be the physical parity of rank r
and N_b(r) the number of ranks s<r with a_s=b. Then

    p_r=2 N_(a_r)(r)+a_r.                            (OR4)

Both parity subsequences are increasing. A token can have inversions
with opposite-parity tokens only on one side: if a larger opposite-parity
token precedes it, no smaller token of that same increasing subsequence
can follow it, and conversely. The number of its incident inversions is
therefore exactly |p_r-r|. Summing counts each inversion twice. Hence

    Inv(x) = R(a) := (1/2) sum_r |2N_(a_r)(r)+a_r-r|.  (OR5)

The final 1-pass pays EXACTLY R(a). This functional works after any number
of actual nondivisor connectors, because 2-sortedness remains preserved.

There is an exact chronological update for an arbitrary next gap h. Form
the positions p_r from OR4. Set

    c_r = #{s<r : p_s == p_r (mod h)},
    p'_r = (p_r mod h)+h c_r,
    a'_r = p'_r mod 2,
    w_h = sum_r #{s<r : p_s>p_r and p_s==p_r (mod h)}.  (OR6)

Each residue chain is sorted by rank; c_r is the rank's completed position
within its actual input chain. The expression w_h counts its input chain
inversions once. Consequently OR6 gives the EXACT actual completed state
and move count, with no optimization or invented compatible entrances.
For even h, it reduces to a'=a and w_h=0. Repeated odd connectors are
handled by applying OR6 to the preceding actual state, not to OR2 afresh.

## 3. A first odd connector leaves a large within-band reserve

Consider a consecutive interval of ell ranks all assigned the same physical
parity. Their positions increase by 2 while their numerical ranks increase
by 1. Their displacements therefore form d,d+1,...,d+ell-1. For every
integer d,

    sum_(j=0)^(ell-1) |d+j| >= floor(ell^2/4).       (OR7)

This is attained by centering at a median. OR5 lets us add this bound over
DISJOINT rank runs of the same one actual output.

Assume H is a power of 2, H>=8. For 3<=q<=H/2, OR2 supplies at least
H/(4q) full low-rank runs of length q. Indeed, after the initial run of
length a=(q-1)/2, their number is floor((H-a)/q); H-a>=3H/4 and the
argument of this floor is at least 1. Thus OR5-OR7 imply

    R(a_q) >= H(q^2-1)/(32q) >= Hq/36.              (OR8)

On the other hand OR3 has at least floor(H/(2q))>=H/(4q) terms whose
individual contribution is at least H/2. Hence

    W_q(D_H)>=H^2/(8q).                            (OR9)

For q>H/2, the first same-parity rank run has length (q-1)/2>=H/4.
OR5-OR7, using ell>=2, give

    R(a_q)>=H^2/256.                               (OR10)

When q=1 the connector itself costs H(H+1)/2 and sorts the input.

**One-connector theorem.** Let a word contain arbitrary even passes,
one odd connector q before its final 1-pass, and otherwise only even
passes. The even passes are all inert on D_H. Its actual total moves are
W_q(D_H)+R(a_q). From OR8-OR10, splitting q at sqrt(H) and H/2,

    W_Q(D_H)>=H^(3/2)/256.                         (OR11)

The constants are deliberately loose. This applies even when the connector
is large enough that its own first-pass charge is merely O(H), and even
when the whole schedule has O(n log n) mandatory comparison budget.
It is a new residual-source statement; it does not repeat the initial gcd
or first-odd small-gap charge.

## 4. The largest connector pays the root cheaply but leaves quadratic children

Let H=2u>=4 and q=H-1. The two length-three q-chains and the remaining
length-two chains give, by OR3,

    W_(H-1)(D_H)=H/2+1.

Define two 2u-position blocks

    L_u=D_(u-1) directsum singleton directsum singleton,
    R_u=singleton directsum singleton directsum D_(u-1).

Here every direct sum has its own increasing physical and numerical rank
interval. The completed output is L_u directsum R_u, except that the two
adjacent central ranks H-1 and H are exchanged at adjacent positions.
This follows directly by listing the first connector's chains; it also
follows from OR1 and uniqueness of a 2-sorted output with given parities.

The root binary threshold has only that ONE surviving inversion. Inside
each numerical rank band, the D_(u-1) block has u(u-1)/2 inversions. Thus

    R(a_(H-1))=H^2/4-H/2+1,
    W_(H-1,1)(D_H)=H^2/4+2.                        (OR12)

Arbitrary inserted even passes do not change either expression. A root
crossing count of O(n) therefore conceals quadratic actual within-band
reserve. This answers the single-first-connector survival question on
the distinct-rank refinement of the binary source.

## 5. Further odd connectors can destroy these child reserves cheaply

The exact residual does NOT survive an arbitrary later odd mixing ladder.
For H=2^k>=4, use

    H-1, H/2-1, H/4-1, ..., 3, 1.                 (OR13)

Arbitrary even passes may be inserted anywhere. For a divisor u>=2 with
2u|H, define A_u by direct sums of H/(2u) copies of L_u, followed by
H/(2u) copies of R_u, and then exchange the adjacent central ranks H-1,H.
The first H-1 pass produces A_(H/2), as in the preceding section. Its
ordinary inversion inventory is exactly

    Inv(A_u)=H(u-1)/2+1.                           (OR14)

The blocks are autonomous. A complete gap-(2u-1) pass on L_(2u) gives
L_u directsum L_u and costs exactly u. To check this, the active part
is D_(2u-1) and the gap equals its half-size. Every inverted chain is
one of the u even-starting two-position chains; reading their output
gives the two claimed L_u blocks. R_(2u) is the reverse-complement of
L_(2u), so it gives R_u directsum R_u with the same cost.

There are H/(2u) such blocks in A_(2u), hence the whole pass costs H/2.
The central exchanged ranks remain fixed. They are consecutive numerical
ranks at adjacent physical positions; relabeling them changes no ordering
against any other token, and a gap >=3 never compares them to each other.
Their baseline singleton positions are fixed during the pass. Therefore

    gap (2u-1): A_(2u) -> A_u, cost H/2, u>=2.      (OR15)

The final gap-1 pass on A_2 costs H/2+1 by OR14. First and last passes
thus cost H/2+1, and the k-2 middle passes each cost H/2. Consequently

    W_(OR13)(D_H)=(H/2)k+2=Theta(n log n).           (OR16)

Its mandatory budget is also Theta(n log n). OR16 is an EXACT actual
source-specific upper, including the internal numerical-rank costs
which a binary root projection cannot see. It is not a worst-input upper.
Each further connector roughly halves the residual rank inventory with
only O(H) successful moves, so simply carrying the first connector's
child stocks through this prefix would be incorrect.

## 6. A mobile rank-node ledger replaces fixed support by a no-leap condition

The earlier protected-window certificate required a rank node's physical
support to remain fixed. A useful weaker sufficient condition is available.
Fix one actual trajectory, one binary tree on consecutive numerical rank
intervals, and a window for each selected node B with child cut c. Let J_B
be the number of high-child-before-low-child pairs in the rank-order word
obtained by deleting all tokens outside B from the actual window entrance.

Assume the following in B's window:

* Whenever a successful exchange has exactly one endpoint in B, there is
  NO OTHER B-token strictly between its endpoints in physical order.
* At window exit, B's two-child binary word is sorted.
* Every successful exchange across B's child cut has gap at most q_B.

The first condition allows physical support to move. Such a boundary
exchange moves the selected B-token only past outside tokens, so B's
internal rank-order word is unchanged. Exchanges with both endpoints
outside B likewise leave it unchanged. Exchanges within one child leave
the binary labels unchanged. A successful exchange across the child cut
removes exactly one plus the number of intervening B-tokens, at most its
physical gap q_B. Therefore at least J_B/q_B actual across-child exchanges
must occur in the window. Every such exchange has unique rank-tree LCA B,
so the certified payments for all selected nodes are disjoint:

    W_Q(x)>=sum_B J_B/q_B.                         (OR17)

Nested nodes and overlapping windows are allowed. This proof uses each
node's ACTUAL entrance word, not independently optimized masks.

At a unit-gap suffix the no-leap condition holds automatically, even when
node supports change. OR12's surviving low-band and high-band inversions
therefore pay privately during the final 1-pass. More generally, selecting
every node of a numerical rank tree partitions all residual inversions by
their LCA, and OR17 at q_B=1 gives exactly Inv(x).

The condition is substantive for long connectors. On (2,1,0), a gap-2
exchange gives (0,1,2): the node {1,2}'s reserve disappears with no exchange
inside that node. The outside token jumps over its other member. The
multiple-router history in section 5 likewise must be checked against
OR17 rather than assuming all first-connector reserves stay protected.

## 7. An explicit variational lower using real allocated rank blocks

For arbitrary Q containing 1, define T_Q(H) as the exact full-word move
cost on D_H, calculated chronologically by OR4-OR6. Even gaps contribute
zero. Let

    h_*(H,Q)=max{q in Q: q odd and q<2H}.

This set is nonempty because Q contains 1. All other gaps are inert on
this local source. Choose integer multiplicities b_H and ONE guard length
g satisfying

    h_*(H,Q)<=g for every H with b_H>0,
    sum_H 2H b_H <= n-g.                           (OR18)

Use g lower-rank identity positions, b_H ordered rank-block copies of each
D_H, and higher-rank padding. All copies are autonomous under the same
original Q. Every moving insertion has active gap <=g and stops at an
ordered predecessor before its global chain boundary. The guarded identity
from section 196 therefore gives EXACTLY

    C_Q(x)=B_n(Q)+sum_H b_H T_Q(H).                 (OR19)

Maximizing the sum over the feasible integer allocations OR18 is a valid
variational comparison lower. Its cost can be bounded by OR11, by an
actual mobile-node certificate OR17, or evaluated exactly by OR6.
The common guard can be smaller than the largest source block when Q's
odd active gaps are small. OR19 charges every source on one actual input;
it does not add incompatible full-n sources at multiple H.

The first-connector theorem supplies a super-n-log-n certificate for its
restricted word class. The multiple-router theorem shows this particular
source family alone does not settle the general low-budget mixing case.
To advance the arbitrary-word lower, one needs a rank structure whose
OR17 reserves remain payable through further connectors, or another
source family with provably expensive actual prefix trajectories.

## 8. Independent audit

Run python verify_agent_first_odd_residual_61.py. It checks every odd first
connector state and exact cost for H=1,...,80, every subsequent even gap,
the displacement identity and lower estimates, exact largest-connector
residuals, guarded comparison counts, the two block identities in OR15,
full odd router ladders, arbitrary chronological parity updates, mobile
rank-tree ledgers, and the outside-jump obstruction. Finite verification
supports the displayed identities; the asymptotic claims follow from
the proofs above. No hillclimbing or rate fitting is used.
