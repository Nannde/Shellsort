# Independent audit of the round-robin multilist block oracle

2026-10-10. Shared main text unchanged. The multilist positive claim is
valid with a precise distinction between polynomial branches and actual
endpoint costs, and a precise scope for additional history constraints.

## Two-list geometry and the two kinds of branches

For residues r<s in one round-robin k-list physical h-chain, the pair
projection before cutoff is `A0,B0,A1,B1,...`. Its original lengths a,b
satisfy `a=b` or `a=b+1`. Keep **original** lengths and cutoff counters i,j;
the tails must not be relabelled as a fresh alternating pair. Put

`m=a-i`, `n=b-j`, `z=i-j`, `delta=a-b in {0,1}`.

The actual inversion rewards from finishing the A tail before the B tail,
or vice versa, are

\[
 E_A=\sum_{p=i}^{a-1}(p-j)_+,
 \qquad E_B=\sum_{q=j}^{b-1}(q+1-i)_+.
 \tag{L1}
\]

These are piecewise quadratic. Their simpler polynomial branches are

\[
 Q_A=mz+m(m-1)/2,
 \qquad Q_B=n(1-z)+n(n-1)/2.
 \tag{L2}
\]

An individual polynomial need not equal its actual endpoint reward. For
a=b=3,i=2,j=0, the endpoint rewards are `(E_A,E_B)=(2,1)` but the polynomial
branches are `(Q_A,Q_B)=(2,0)`. This is not a counterexample to their maximum.

The precise identities are

\[
 \begin{aligned}
 Q_A-Q_B&=(z+\delta-1)(m+n)/2,\\
 E_A-E_B&=(z+\delta-1)\min(m,n),\\
 \boxed{\max(Q_A,Q_B)&=\max(E_A,E_B).}
 \end{aligned}
 \tag{L3}
\]

The first follows by expanding (L2), using `m-n=delta-z`. For the second,
if z>=0 then E_A=Q_A and the difference is `m(z+delta-1)`; if z<0 then
E_B=Q_B and the difference is `n(z+delta-1)`. This equals the min formula;
the only seeming exception delta=1,z=0 has zero multiplier. At either empty
tail the actual rewards are both zero and the polynomial maximum is zero.

Both differences have the same sign. The preferred polynomial branch is
in its untruncated validity region, hence equals the preferred endpoint
reward. Therefore the maximum identity holds including all ties and empty
boundaries. Do not replace the second identity by the first one's average
factor; they concern different branch definitions.

## Why pair maxima are attained at whole-tail endpoints

For two increasing physical lists, any merge has cross inversions
`sum_B |k_B-a_B|`, where k_B counts A tokens below that B in rank order,
and a_B counts A tokens physically before it. Choose a uniformly random A
token in the merge and compact all A into one block at that location. The
new count k'_B is either 0 or m with mean k_B. Convexity gives
`E|k'_B-a_B|>=|k_B-a_B|`, so some compacted merge does not reduce reward.

For the remaining position of this one A block, moving the successive B
tokens from after to before it changes the objective by `2a_B-m`. Since
a_B is nondecreasing in the physical B list order, these increments are
nondecreasing: the block-placement objective is convex. Its maximum is
at either endpoint, all A first or all B first. Thus any pair merge has
reward at most max(E_A,E_B). This argument is also valid for truncated tails.

## One common block order reaches every pair maximum

Let original list lengths be n_r and current prefix counters i_r. Define

\[
 S_r=k(i_r+n_r-1)+2r.
 \tag{L4}
\]

Finish whole remaining lists in decreasing S_r order, breaking ties
arbitrarily. For r<s, put
`z+delta=i_r-i_s+n_r-n_s`. Then

`S_r-S_s=k(z+delta)-2(s-r)`.

If `z+delta>=2`, the A-first branch is preferred and `S_r-S_s>0`.
If `z+delta<=0`, B-first is preferred and `S_r-S_s<0`.
If `z+delta=1`, the pair rewards tie; either common priority orientation
is optimal. Empty tails have zero pair reward and impose no condition.
Consequently this one total block order attains all pair maxima at once.

Summing pair upper bounds and using the common attainer proves

\[
 \boxed{W(i)=\max_{\text{all list-preserving merges}}
     \operatorname{Inv}(\text{remaining physical tails})
    =\sum_{r<s}\max(Q_A^{rs},Q_B^{rs}).}
 \tag{L5}
\]

This value can be evaluated in O(k²) arithmetic operations. It avoids a
k-dimensional local path enumeration and factorial local orders for this
specific unconstrained merge reward problem.

As an exact remaining-reward value it also satisfies the local Bellman
inequalities `W(i)>=g_r(i)+W(i+e_r)` for every next-token selection, with
equality for at least one choice. Hence the O(k²) formula supplies an
explicit local flow-dual potential without listing the k-dimensional grid.
Extra history constraints can only remove choices, so these inequalities
remain valid uppers there, although their simultaneous attainer may be lost.

## Additional history is a scope restriction, not automatically removed

Equation (L5) is exact among merges preserving the known list orders. An
arbitrary token history P may additionally order tokens across these lists.
The common block attainer can violate those extra relations. In that case
W is a valid upper, not necessarily the exact P-compatible local value.

For example D=4, complete sorted-input prefix `(3,2)` and take next h=1,
k=2. Physical lists `(0,2)` and `(1,3)` are ordered. Their list-only oracle
is W=3, attained by block order `(1,3,0,2)`. But history also forces `0->3`,
which forbids that block order. Compatible extension `(1,0,3,2)` attains
only 2 inversions, and the five actual history extensions have maxima 2.
The oracle therefore retains a genuine inter-list history gap even locally.

Similarly, an inversion-reward-only remaining oracle does not account for
the position-dependent terminal footrule or cross-chain global rank order.
These still need global ideal/path constraints or a separately certified
relaxation. The positive local formula does not compress the complete
joint next-cost plus terminal optimization.

## Independent diagnostics

An inline exact dynamic program selected next lowest tokens from the known
lists and charged physically earlier remaining tokens, without using the
block formula. It checked all 29,524 cutoff states for D=1,...,12 and
k=1,...,D, including empty tails and unequal original list lengths. In
every state:

1. both identities and the max identity in (L3) held;
2. decreasing (L4) block order attained the sum in (L5);
3. that sum equaled the independent merge-grid DP optimum.

All passed. This supplements the general proof; no floating-point
optimization, new near-linear schedule, or arbitrary-history exactness
claim is made.
