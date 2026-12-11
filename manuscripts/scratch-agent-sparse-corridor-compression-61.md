# Exact two-list corridor values from the history boundary complexity

2026-10-10. Independent scratch; the shared manuscript is not edited.

## Statement and scope

Consider two lists A and B whose internal rank orders agree with their
physical orders. Their physical interleaving may be arbitrary. The history
poset consists of those internal orders and `c` supplied cross-list arcs,
in either orientation. All constraints are assumed consistent. Put

\[
 L_i=\max\bigl(\{q+1:B_q<A_p\text{ is supplied with }p\le i\}
                   \cup\{0\}\bigr),
\quad
 U_i=\min\bigl(\{q:A_p<B_q\text{ is supplied with }p\ge i\}
                   \cup\{b\}\bigr).
                                                               \tag{1}
\]

Both sequences are nondecreasing, and `L_i<=U_i`. A rank merge is
equivalent to a nondecreasing integer vector `x` with `L_i<=x_i<=U_i`,
where `x_i` counts B tokens preceding `A_i` in rank order. Let `p_i`
count B tokens preceding `A_i` in physical order. Then `p_i` is
nondecreasing and the inversion objective is exactly

\[
 I(x)=\sum_{i=0}^{a-1}|x_i-p_i|.                       \tag{2}
\]

Partition the A indices into `r` maximal consecutive blocks on which the
pair `(L_i,U_i)` is constant. Let their common bounds be `(l_j,u_j)` and
let `E` be the distinct values among all `l_j,u_j`, in increasing order.

**Theorem.** There is an optimum in which:

1. every constant-bound block has one constant `x` value;
2. every such value belongs to `E`.

Thus the exact maximum is computed by a max-plus prefix recurrence on
`r` blocks and `|E|<=min(b+1,2r)` levels. For natural alternating lists,
including arbitrary legal selected tails, all its block weights have
constant-time triangular formulas. The exact value then takes

\[
 O(r|E|)\subseteq O((c+1)^2)
\]

arithmetic operations after constructing the boundary events. Sorting
`c` supplied arcs and their endpoints takes `O(c log(c+1))` operations;
the cap partition itself need not be expanded over all A indices.
If `a=0`, the value is zero and no blocks are needed.

This is useful when the history has few cross-arc boundary events. In
the worst case `r` can be of order `a`, and the result does not improve
the usual quadratic worst-case scale. It is an exact sparse-history
compression, not a claimed solution to the general Shellsort schedule.

## Block flattening

Fix one block `[s,t)` of a feasible vector, temporarily holding all other
coordinates fixed. Every coordinate in the block lies in the same
conditional interval

\[
 \lambda=\max(l_j,x_{s-1}),\qquad
 \mu=\min(u_j,x_t),
\]

with an omitted neighbor replaced by 0 or `b` respectively. The remaining
condition is monotonicity inside that interval.

The polytope of nondecreasing vectors in `[lambda,mu]` is the convex hull
of the step vectors that equal `lambda` up to one cut and `mu` after it.
Convexity of (2) therefore puts some maximizing vector among those steps.
As the cut moves past index `i`, its objective changes by

\[
 |\lambda-p_i|-|\mu-p_i|.
\]

This is nondecreasing in `i`, since `p_i` is nondecreasing. The step
objective is consequently discrete convex in the cut, so one of its
two endpoint cuts is best. The entire block may be replaced by the
constant `lambda` or the constant `mu`, with no loss and no change
outside the block.

Apply this operation once to each block. Each operation preserves all
constraints and the constancy of already processed blocks. Thus a global
optimum exists with one value `z_j` per constant-bound block.

## Why the global boundary levels suffice

The remaining feasible polytope is

\[
 l_j\le z_j\le u_j,\qquad z_1\le\cdots\le z_r.
                                                               \tag{3}
\]

Its objective is the convex function
`sum_j W_j(z_j)`, where `W_j(z)=sum_{i in block j}|z-p_i|`.
A convex function on this compact polytope has a maximizing vertex.
At a vertex, every maximal constant plateau must touch a lower or upper
bound of at least one coordinate in that plateau. Otherwise the whole
plateau could be shifted by a sufficiently small positive or negative
amount without violating a bound or either neighboring strict inequality,
making the point the midpoint of two distinct feasible points.

Hence every plateau level is a member of `E`. All such levels are
integers, so this maximizing vertex is also a feasible original integer
merge. The argument proves equality with the discrete problem, rather
than merely a relaxation upper.

The levels are **global** boundary values. Restricting a coordinate to
its own two local bounds is false. For example,
`L=(0,1,1,1,1)`, `U=(2,2,2,2,2)`, natural `p_i=i`, has optimum
`x=(1,1,1,1,1)` of value 7. Its first coordinate equals neither of its
own local bounds. Block compression retains level 1 from the later block
and handles this example exactly.

## Exact recurrence and certificate

Write `E=(e_1,...,e_s)`. Let `D_j(k)` be the best objective through block
`j`, conditional on its value being `e_k`. With infeasible values set to
minus infinity,

\[
 D_j(k)=W_j(e_k)+\max_{v\le k}D_{j-1}(v)
 \quad\text{when }l_j\le e_k\le u_j.                 \tag{4}
\]

For the first block the predecessor maximum is zero. The answer is
`max_k D_r(k)`. Each row uses one running prefix maximum, so (4) has
`O(rs)` time and `O(s)` working memory. A maximizing predecessor chain
returns an explicit compatible extremizer.

Equivalently, introduce prefix maxima `M_j(k)` and impose

\[
 M_j(k)\ge M_j(k-1),\qquad
 M_j(k)\ge W_j(e_k)+M_{j-1}(k)
 \quad\text{for each feasible block level}.          \tag{5}
\]

The minimal such array is the same max-plus DAG value. A table satisfying
these inequalities, together with its terminal upper, is a directly
checkable certificate. There are `O(rs)` comparisons and additions.
The required boundary values are `M_0(k)=0` for `1<=k<=s` and
`M_j(0)=-infinity` for `j>=1`; the terminal bound is `M_r(s)`.
Both the carry inequalities and every feasible weighted inequality in
(5) must be checked, along with these bases. A terminal number alone
does not certify the bound.
The block-flattening and vertex arguments certify that it upper-bounds
all original rank merges, including vectors using intermediate integer
levels. The compressed states index history-boundary blocks and levels;
they do not enumerate the `a*b` rank-revelation nodes.

For natural physical predecessor counts `p_i=i`, define `n=t-s` and
`k=max(0,min(n,z-s))` on block `[s,t)`. Then

\[
 W_{s,t}(z)=\frac{n(s+t-1)}2-nz
           +2k(z-s)-k(k-1).                          \tag{6}
\]

For arbitrary monotone physical counts, prefix sums of `p_i` and a binary
search for the last `p_i<=z` evaluate a block weight in `O(log(a+1))`.
Thus the same theorem also gives `O(r|E| log(a+1))` evaluation after
linear prefix-sum preprocessing for arbitrary physical interleavings.

Each supplied `B_q<A_p` can change a cap only at A index `p`; each supplied
`A_p<B_q` can change a cap only at index `p+1`. There are therefore at
most `c` interior breakpoints, giving `r<=c+1`. Redundant arcs and
coincident events can only reduce this number.

## Exact remaining values at legal rank-revelation nodes

Suppose `I` A tokens and `J` B tokens have already been selected as the
low-rank ideal. Remove them and restrict the poset to the remaining
tokens. A relation whose smaller endpoint was selected is satisfied;
a relation whose larger endpoint was selected but smaller endpoint
remains is impossible because the node was legal. Thus only cross arcs
with both endpoints remaining must be retained.

The tails again have internally ordered lists. Their physical predecessor
counts are

\[
 p'_u=\max(0,\min(b-J,p_{I+u}-J)).                   \tag{7}
\]

They are nondecreasing, so the entire compression theorem applies to the
**remaining-versus-remaining** inversion reward. Inversions between a
selected and a remaining token were already charged at the selected low
endpoint and are excluded from this tail value.
When the supplied arcs generate the original poset, retaining only arcs
whose two endpoints remain also generates the residual poset: a path
between remaining tokens cannot pass through a selected token, since
ideal closure would then force its preceding remaining token to have
been selected as well.

For natural alternating original lists, `p_{I+u}=I+u`, so (7) is a
clipped affine sequence. With `v_u=I-J+u` and `b'=b-J`,

\[
 |z-p'_u|=|z-v_u|-(-v_u)_+-(v_u-b')_+,
 \qquad 0\le z\le b'.                              \tag{8}
\]

Every sum in (8) over a consecutive block has a triangular formula.
Hence the `O((c'+1)^2)` arithmetic bound remains valid at every legal
tail, where `c'` is the number of remaining supplied cross arcs. An
exact two-list future-value oracle is obtained without building the
entire rank grid. As an exact future maximum it also satisfies the
usual rank-edge inequality `V(node)>=g(edge)+V(next)`.

This statement covers cross arcs between the two lists of this local
problem. Arcs coupling different physical h-chains, global routing,
postphysical Hamming at nonterminal passes, and costs summed over actual
passes still require additional structure. For a terminal next gap 1,
the postphysical Hamming term is zero and this local objective is the
appropriate inversion component.

## Verification

`verify_agent_sparse_corridor_compression_61.py` compares the compressed
recurrence against the literal integer isotonic DP, checks block weights
and the flattening operation, and covers all small corridors, arbitrary
physical interleavings, clipped natural tails, the row-local-bound failure,
and the reachable D8 counterexample from the preceding note. All arithmetic
is integer and no optimizer is used. The theorem is proved above;
computations diagnose boundary and indexing mistakes.

The run passed 21,366 exhaustive corridors through equal size 5,
5,000 deterministic random cases with arbitrary monotone physical
predecessor counts, and 5,000 independently checked constructive block
flattenings. It also passed 222 natural selected-tail corridors and
36,883 exact triangular-weight checks, including negative affine offsets,
empty B tails, and the explicit row-local-bound and reachable D8 examples.
