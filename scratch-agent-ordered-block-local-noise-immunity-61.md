# Ordered rank blocks defeat arbitrary polynomially large gap noise

2026-10-11. Standalone local extension suggested by the root agent.
It uses the growing-mesh source inside ordered rank-interval blocks.
Every added large gap is actually inert on one explicit full-array input.
All original smaller gaps, including every odd gap, remain in the orbit.

## Exact separation of the actual full-array trajectory

Let L divide N. Choose a local distinct-rank permutation z of {0,...,L-1}
and define one full-array permutation

\[
 x_{jL+p}=jL+z_p,\qquad 0\le j<N/L,\quad 0\le p<L.       \tag{1}
\]

Every physical block contains precisely its own consecutive rank interval.
Every rank in an earlier block is smaller than every rank in a later
block, even while each block is internally unsorted.

If q>=L, every comparison at distance q crosses a block boundary and is
already ordered. The complete q-pass therefore makes zero successful
moves. If q<L, a successful exchange can occur only within one block;
a cross-block comparison is ordered and stops that insertion. The
restriction of the complete global q-pass to each block is exactly the
complete local q-sort. The block's starting offset modulo q changes
the names of the residue chains, not their local edges or sorted outputs.

These statements preserve the ordered rank-block invariant after every
pass. Thus for any whole scheduled word,

\[
 \boxed{W_{\rm global}(x)
       =(N/L)\,W_{\rm local}(z;\hbox{the full subword }q<L).} \tag{2}
\]

This is an exact actual-move identity on one input, not a sum of maxima
over separately selected inputs. Large comparisons need no move guard:
the rank-interval order makes them actually fail. Their comparison cost
can still be charged, but comparison cost is at least successful moves.

## The induced local Pratt/router word and its extra router

Use the registered global family

\[
 A=2^s,\quad N=2^A,\quad K=\lfloor A/s\rfloor,
 \quad Q_N=\{2^a3^b<N:0\le b\le K\}
           \cup\{2^a-1:2\le a<A\},
\]

descending and deduplicated. Let L=2^B with 2<=B<A. The exact subword q<L
is

\[
 \{2^a3^b<L:0\le b\le K\}
 \cup\{2^a-1:2\le a\le B\}.                            \tag{3}
\]

In particular it retains the inherited global cap K, rather than replacing
it by a smaller cap selected from L. It also contains the extra router
L-1, which the global schedule includes. Neither discrepancy is omitted.

Let d_L be the largest binary power with d_L^2 3^K<=L and assume d_L>=128.
Set beta_L=64L/d_L. Use the explicit local rank refinement of

\[
 (1^{d_L/2}0^{d_L/2})^{L/d_L}.
\]

Every local prefix Pratt gap q>=beta_L is divisible by d_L; a nondivisible
one lies below d_L3^K<=L/d_L<beta_L. Each local prefix odd router,
including L-1, is congruent to -1 modulo d_L. During one complete local
q-pass, a rank token's net q-chain steps have absolute value at most
floor((L-1)/q). Therefore the total residue drift through all large
routers, including the extra L-1 pass, is

\[
 J\le\sum_{2^a-1\ge\beta_L}\lfloor(L-1)/(2^a-1)\rfloor
   <4L/\beta_L=d_L/16.                                \tag{4}
\]

The sum may be extended beyond a=B for the geometric estimate; the finite
local schedule uses only fewer terms. The deep high and low phase quarters
survive at the actual prefix exit, giving at least L^2/64 local binary
inversions. Every later local gap is below beta_L, including all small
odd Pratt gaps, all smaller routers and the final 1. Their actual crossing
moves exhaust the stock, each exchange removing exactly its gap q global
binary inversions within the block. Hence

\[
 \boxed{W_{\rm local}(z)\ge Ld_L/4096,
        \qquad W_{\rm global}(x)\ge Nd_L/4096.}          \tag{5}
\]

All copies use the same explicit z. Their low/high thresholds lie within
their own ordered rank intervals, forming disjoint nodes of one common
rank flag. The physical supports remain protected by actual cross-block
order throughout the full word; there are no outside-rank swaps.

## Arbitrarily many added gaps above N^epsilon

Fix 0<epsilon<1 and add any set of gaps g with N^epsilon<=g<N to the
global word, without removing or reordering its original passes. Take

\[
 B=\lfloor\epsilon A\rfloor,\qquad L=2^B.
\]

Then L divides N and N^epsilon/2<L<=N^epsilon. Every added gap satisfies
g>=L and is actually inert on (1), regardless of its residue and regardless
of how many such gaps are added. Every original q<L pass still executes
exactly the local word (3) in every copy.

Since K<=A/s and log2 L=epsilon A+O(1), one has
K=o(log L) as s tends to infinity. Thus d_L=L^{1/2-o(1)} and d_L>=128
eventually. Maximality of d_L gives the explicit full-array bound

\[
 \boxed{W(x)\ge Nd_L/4096
       >\frac1{8192\sqrt2}
          N^{1+\epsilon/2-(\log_2 3)/(2s)}
       =N^{1+\epsilon/2-o(1)}\quad\hbox{as a lower bound}.} \tag{6}
\]

For epsilon=1 the only conventional gaps g<N fail g>=N; the original
whole-array construction supplies the corresponding result with L=N
and no extra L-1 router. For every fixed epsilon in (0,1), (6) applies
for sufficiently large s; no finite-small-s parameter claim is made.

The number of added noise passes does not affect this successful-move
lower. If their mandatory comparison budget also preserves the desired
o(NA^2) budget, they still cannot remove the actual move obstruction.
This is the precise scope of the noise-immunity claim: the original word
is retained, and all added gaps are at least a fixed positive power of N.
It does not cover deletions of original passes or additions below L.

This local bound complements the adaptive macroscopic-mask lower. For
macroscopic connectors, adaptive masks can retain exponent 3/2-o(1).
For arbitrarily numerous modifications reaching down to N^epsilon,
ordered blocks retain exponent 1+epsilon/2-o(1) without any phase or
cardinality restriction on the added gaps.

## Independent actual-orbit verifier

`verify_agent_ordered_block_local_noise_immunity_61.py` runs the complete
augmented global word on distinct ranks, alongside one local reference
copy. It verifies per-pass state equality with all ordered copies, zero
moves for every q>=L, no successful cross-block exchanges for q<L, and
the exact global/local move and crossing identities. Its local projection
checks the extra L-1 router, retained actual reserve, and the all-gap tail
payment. Separate exact integer checks cover enormous original-family
parameters at several epsilon values. The manageable trajectory cases
use the same general local lemma and are separate from the enormous
original-family parameter cases; they do not estimate its asymptotics.

Completed full numerical trajectory results:

| N | L | K | copies | d_L | prefix router drift | actual local entry binary Inv | local tail crossings | full global numerical moves |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 65536 | 16384 | 0 | 4 | 128 | 1 | 33800193 | 228885 | 6339064 |
| 131072 | 65536 | 1 | 2 | 128 | 1 | 537853953 | 938407 | 17956556 |

Exact original-family local parameter checks:

| s | epsilon | log2(N) | log2(L) | inherited K | log2(d_L) |
|---:|---:|---:|---:|---:|---:|
| 6 | 1/2 | 64 | 32 | 10 | 8 |
| 9 | 1/4 | 512 | 128 | 56 | 19 |
| 16 | 1/8 | 65536 | 8192 | 4096 | 849 |

Each parameter row uses exact integers to certify L divides N,
N^epsilon/2<L<=N^epsilon, d_L>=128, beta_L<=L/2, the background drift
bound including the extra L-1 router, and maximality of d_L.

```text
PASS: actual_global_passes=90, actual_global_successful_moves=24295620,
actual_ordered_block_trajectories=2, all_local_tail_passes=67,
all_original_local_passes=72, extra_local_router_cases=2,
inert_added_noise_passes=16, inert_large_passes=18,
local_tail_crossings=1167292, ordered_cross_block_guards=1152934,
original_family_local_parameter_cases=3
```

The guard count records failed cross-block comparisons in the actual
numerical insertion loops. All actual successful moves occur inside
their original rank-interval blocks. The complete pass-by-pass global
states equal ordered copies of the local reference state, not merely
the terminal states or total counts.
