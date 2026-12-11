# A growing residue mesh gives an actual n^(3/2-o(1)) lower on the low-budget router family

2026-10-11. New standalone constructive proof and actual-source verifier.
Registered notes and verifiers unchanged. This is a successful-move lower
on one explicit same distinct-rank input, including every scheduled gap.

## Family and theorem

Use the registered family

\[
 A=2^s,\quad n=2^A,\quad K=\lfloor A/s\rfloor,
 \quad Q_n=\{2^a3^b<n:0\le b\le K\}
        \cup\{2^a-1:2\le a<A\},                  \tag{1}
\]

in descending order, s>=5, with duplicates removed. Its mandatory comparison
budget is Theta(n A^2/s)=o(n A^2). The simple parity source is paid in O(n)
crossings by the first odd router, and fixed-mesh sources need not supply
a larger lower. Here the mesh grows with n.

Let d be the largest binary power satisfying d^2 3^K<=n, and put

\[
 \beta=64n/d.                                      \tag{2}
\]

Then d>=128, beta is an integer binary power at most n/2, and an explicit
permutation x_n satisfies

\[
 \boxed{W_{Q_n}(x_n)\ge nd/4096
       >\frac1{8192}n\sqrt{n/3^K}
       \ge\frac1{8192}
          n^{3/2-(\log_2 3)/(2s)}.}               \tag{3}
\]

In particular its actual move cost is at least n^{3/2-o(1)}, and therefore exceeds
n log n. The comparison cost is at least this actual move count. This is
a family-specific lower, not a strengthened universal Poonen theorem.

## The explicit rank refinement

Start with the periodic binary word

\[
 (1^{d/2}0^{d/2})^{n/d}.
\]

Replace zeros by ranks 0,...,n/2-1 in increasing physical order, and ones
by ranks n/2,...,n-1 in increasing physical order. This gives one fixed
distinct-rank input; its low/high root threshold is the stated binary word.
For position p=jd+r, 0<=r<d,

\[
 x_p=\begin{cases}
 n/2+j(d/2)+r,&r<d/2,\\
 j(d/2)+r-d/2,&r\ge d/2.
 \end{cases}                                      \tag{4}
\]

It is d-ordered, but not 2-ordered. This avoids the fixed 2-sorted-source
class whose odd-router trajectory has only O(n log n) moves. No separate
inputs are chosen at different scales or times.

## Prefix geometry: all long Pratt gaps preserve residues

Consider the actual prefix of every pass q>=beta. If a Pratt gap
q=2^a3^b has a<log2 d, then

\[
 q<d3^K\le n/d<\beta.
\]

Therefore every Pratt pass in this prefix is divisible by d and cannot
change any token's residue modulo d. It may reorder distinct ranks within
residue chains; the argument does not replace those passes by absent edges.

If an odd router q=2^a-1 is in the prefix, then q+1>beta>=64d, because
d^2<=n. In particular a>=log2 d, so

\[
 q\equiv-1\pmod d.                                \tag{5}
\]

Thus only the large odd routers can move residues, and they change residue
by one per net chain step. Odd pure 3-powers and all other Pratt gaps not
divisible by d lie strictly below beta and are included in the tail.

## A deterministic no-leap bound through all large routers

During one complete q-sort, a token stays on its physical q-chain. Its
net position change is kq with

\[
 |k|\le\lfloor(n-1)/q\rfloor.
\]

This concerns the net displacement at a pass boundary; it is valid even
if the token participates in many elementary insertion exchanges and
without any matching assumption. For a router satisfying (5), its net
residue change is -k modulo d. For a Pratt gap divisible by d it is zero.

Let a0 be the least integer a>=2 with 2^a-1>=beta, whether or not that
exponent occurs in the finite schedule. Summing the absolute step limits
over all prefix routers, and then extending to this infinite tail, gives

\[
 J\le\sum_{a\ge a_0}\lfloor(n-1)/(2^a-1)\rfloor
   <2n\sum_{a\ge a_0}2^{-a}
   =4n/2^{a_0}<4n/\beta=d/16.                     \tag{6}
\]

The finite actual schedule has still fewer terms. Every token's residue
at prefix exit therefore differs from its initial residue by a signed
integer of absolute value at most J, taken modulo d. The estimate includes
all coupling between different passes and all long routers.

Deep residue quarters cannot change their binary color. At any position
with residue in [d/8,3d/8), its original token residue must lie in the high
half [0,d/2). At any position with residue in [5d/8,7d/8), its original
token residue must lie in the low half [d/2,d). The margin exceeds (6),
so there is no wraparound ambiguity. Consequently the actual prefix-exit
binary projection is 1 at every deep-high position and 0 at every deep-low
position, regardless of how other ranks have been mixed.

Since n/2 is a multiple of d, there are n/8 such forced high positions
in the first physical half and n/8 forced low positions in the second.
Every one of these pairs is inverted. Therefore the actual root reserve
at that boundary satisfies

\[
 \boxed{J_{\rm root}(x_{\rm exit})\ge n^2/64.}      \tag{7}
\]

This is an actual retained rank-threshold inventory, not an immutable
semigroup image or a static contact capacity.

## Every smaller gap pays the same retained reserve

After the boundary, every remaining scheduled gap satisfies q<beta. This
includes every small odd 3-power, every other nondivisible Pratt gap, every
smaller odd router, and the final 1. Nothing is omitted as a supposed no-op.

Threshold projection commutes with full gap sorting. On each q-chain,
every high/low inversion crosses exactly once during insertion sorting,
and same-child exchanges do not change this chain's binary inversion
count. Consequently the projected pass has exactly the same crossing
count as the actual distinct-rank pass, irrespective of internal ranks.
An elementary
successful insertion exchange with high rank at p and low rank at p+q
removes exactly q ordinary binary inversions on the whole array. Equal-
threshold exchanges do not change the reserve. This identity follows by
counting the endpoint pair and the q-1 intermediate binary labels, each
of which removes one of the two endpoint-relative inversions.

The final 1-pass sorts the whole rank array and exhausts the root reserve.
If X_tail is its total high/low crossing swaps after the boundary, then

\[
 n^2/64\le\sum_{\text{tail crossings}}q
        <\beta X_{\rm tail},
 \qquad X_{\rm tail}\ge nd/4096.                  \tag{8}
\]

These crossings are actual successful unit insertion moves, so total
actual cost is at least X_tail. This is also the root-node protected-window
payment lemma: the root has no outside ranks, its actual entry reserve is
(7), its exit reserve is zero, and every payer span is below beta.

Finally maximality of d gives d>sqrt(n/3^K)/2, and K<=A/s gives the last
bound in (3). All parameter conditions hold for s>=5: since K<=A/5 and
log2(3)<2, we have 3^K<2^{2A/5}, so
d>=2^{floor(3A/10)}>=512. Thus beta<=n/8, in particular beta<=n/2.
Both n and d are powers of two, with d<=sqrt(n)<=n/2, so d divides n/2
and beta=64n/d is an integer power of two. These facts also justify the
integer deep-quarter endpoints and the exact n/8 position counts.

## What changes relative to the failed parity source

The odd routers change residue by one per chain step. A fixed mesh of two
is cheap to traverse, so its full source can disappear during one long
router. The growing mesh forces a bounded-residue prefix: until gaps fall
below beta, the total number of available router chain steps is too small
to reach the deep high/low quarters. The remaining source is then paid
with genuinely smaller physical spans. The limited opposite-prime range
b<=K is essential for ensuring that every long Pratt pass is divisible
by this mesh; no such assertion is made for a full Pratt rectangle.

The theorem does not optimize the constant or prove a matching upper for
this family. It does settle a super-n log n actual lower with all odd gaps
present and one explicit common rank threshold.

## Independent verifier

`verify_agent_dyadic_router_growing_mesh_lower_61.py` checks original-family
parameters for s=5,...,8 using exact integers. For manageable generic cases
of the same source lemma it executes every prefix pass on distinct ranks,
tracks each token's net chain steps and residues, checks forced deep-quarter
colors and the entry reserve, then executes every remaining gap on the
binary projection. At each tail pass it checks the exact identity
Inv_before-Inv_after=q*(crossing moves), and asserts final exhaustion and
the lower (8). These projected crossings are exact crossing counts for
the distinct-rank refinement, even when same-child moves are not simulated
in the tail. The exact original-family sizes are too large for these
trajectory runs; their parameter checks are separate from the manageable
generic trajectory cases below. The asymptotic lower is supplied by the
proof above, rather than inferred from these finite checks.

Exact original-family parameter checks:

| s | A | K | log2(d) | prefix residue-step budget |
|---:|---:|---:|---:|---:|
| 5 | 32 | 6 | 11 | 30 |
| 6 | 64 | 10 | 24 | 262142 |
| 7 | 128 | 18 | 49 | 8796093022206 |
| 8 | 256 | 32 | 102 | 79228162514264337593543950334 |

In each row the exact residue-step budget is strictly less than d/16.

Manageable every-gap trajectories of the same source lemma:

| n | K | d | beta | prefix step bound | entry binary Inv | tail crossings |
|---:|---:|---:|---:|---:|---:|---:|
| 65536 | 0 | 256 | 16384 | 2 | 534675587 | 1830777 |
| 65536 | 1 | 128 | 32768 | 0 | 537919488 | 938400 |
| 262144 | 0 | 512 | 32768 | 6 | 8547795584 | 14646198 |
| 262144 | 1 | 256 | 65536 | 2 | 8530821635 | 7503477 |

Completed verifier output:

```text
PASS: actual_prefix_moves=2066, actual_prefix_passes=15,
actual_source_trajectories=4, all_gap_tail_passes=143,
original_family_parameters=4, tail_crossing_moves=24918852
```
