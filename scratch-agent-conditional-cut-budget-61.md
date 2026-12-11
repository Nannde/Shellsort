# Conditional merge-cut budgets and an actual joint tradeoff

2026-10-10. Independent scratch; shared manuscript unchanged.

## Exact conditioning at one or several marked cuts

Let `P` contain two internally physically/rank sorted lists A and B and
any cross arcs between them. A legal cut `(I,J)` selects exactly their
first `I,J` tokens. Write `L` for this ideal and `R` for its complement.
For any physical order, let `p_u` count physical B predecessors of `A_u`.
The deterministic inversions with one low selected and one high remaining
endpoint are

\[
 C(I,J)=\sum_{u<I}(p_u-J)_+
       +\sum_{u\ge I}(J-p_u)_+.                       \tag{1}
\]

Let `K(P[X])` denote the exact inversion maximum within the induced
physical subword `X`, subject to its induced poset. Then the exact maximum
**among complete merges passing through this particular cut** is

\[
 \boxed{K_{\rm cut}(I,J)=K(P[L])+C(I,J)+K(P[R]).}      \tag{2}
\]

The three pair classes are disjoint and exhaustive. Conversely, the
prefix and tail maximizers can be concatenated: ideal closure excludes
every relation from `R` to `L`, while relations from `L` to `R` are
automatically satisfied. Thus (2) is equality, not a sum of independently
maximized terms that might use incompatible choices.

For natural alternating lengths `a=b` or `a=b+1`, with
`T(z)=z_+(z_++1)/2`, equation (1) simplifies to

\[
 C(I,J)=T(I-J-1)+T(J-I).                              \tag{3}
\]

The prefix and tail terms in (2) are instances of the boundary-block
compression theorem in `scratch-agent-sparse-corridor-compression-61.md`.
Their physical predecessor counts are clipped affine sequences, even
when their list lengths or initial counters differ. Thus (2) can be
evaluated in `O((c+1)^2)` arithmetic for `c` supplied local cross arcs,
without computing all source-to-cut and cut-to-sink rank-grid values.

More generally, fix a nested sequence of legal cuts, including empty and
full cuts, with counters `(i_l,j_l)`, `l=0,...,s`, and let `X_l` be the
tokens selected between successive cuts. The exact conditional maximum is

\[
 K_{\rm marked}=\sum_{l=1}^{s}K(P[X_l])+C_{\rm between},            \tag{4}
\]

where `C_between` counts physically inverted pairs lying in different
rank blocks, once each. The same concatenation argument proves equality.
For natural physical order this deterministic count is

\[
 C_{\rm between}=\sum_{l=1}^{s}\left[
 T(i_l-j_l-1)-T(i_{l-1}-j_l-1)
 +T(j_l-i_l)-T(j_{l-1}-i_l)\right].                  \tag{5}
\]

The first difference charges low A tokens in block `l` against later B
tokens; the second charges low B tokens in block `l` against later A
tokens. Every interval problem again has clipped-affine physical counts.
If `c_l` arcs have both endpoints in interval `l`, then `sum c_l<=c` and
the compressed arithmetic is

\[
 O\!\left(\sum_l(c_l+1)^2+s\right)=O(c^2+c+s),       \tag{6}
\]

after assigning arcs to their marked intervals. The cross-block term is
not a sum of all one-cut cross terms: that would repeatedly charge pairs
whose endpoints straddle several marks.

## Valid linear envelopes and their precise strength

Let `R_C` be the total inversion reward of a local physical h-chain in a
common-law model. If `z^t_{I,J}` is its probability of taking cut `(I,J)`
at global rank threshold `t`, then

\[
 \mathbb E R_C\le\sum_{I,J}K_{{\rm cut},C}(I,J)z^t_{I,J}
 \qquad\text{for every }t.                           \tag{7}
\]

The same statement holds for joint marked-cut laws using (4). These
envelopes preserve correlations with any terminal or height variable
measured from the same cuts. Their role is different from an independent
bound `E R_C<=K(P_C)`: a cut that cannot lie on a maximizing merge has a
strictly lower right-hand coefficient.

There is an important limitation. If the model already carries an exact
probability law on complete P-compatible local merge paths, with all its
cut marginals linked to that law, (7) is implied by the path formulation.
It does not strengthen that exact local convex hull. It is useful as a
compressed valid envelope when those complete paths have been projected
out, or when a weaker flow omitted some local history restrictions.
Cross arcs between different physical h-chains remain a separate global
compatibility issue. Applying (2) separately to their induced local posets
gives an upper; it does not make their local extremizers jointly feasible.

Several instances of (7) may be imposed simultaneously. They cannot be
summed as if each paid another copy of `R_C`. A convex combination with
nonnegative weights summing to one is valid, as is a genuinely joint
marked-cut law and the once-only decomposition (4).

## A strict actual family of weighted joint objectives

Use `D=8`, actual completed prefix `(5,4)`, next gap 2, and the history
obtained on globally sorted input. The physical token order is identity.
Its observed arcs are exactly

\[
 0<4,\ 1<5,\ 2<6,\ 3<7,\quad 0<5,\ 1<6,\ 2<7.
                                                               \tag{8}
\]

Every assignment satisfying (8) reproduces both no-move passes, so this
is one actual reachable history class. Let `R` be next-gap-2 moves and
let `F` be the postpass footrule. The two parity chains each merge two
length-2 internally ordered lists, hence `R<=3+3=6`.

After gap 2, each parity chain is sorted. Let `S` be the inversion count
of their natural physical merge. Then

\[
 F=2S.                                               \tag{9}
\]

Indeed, each A-token displacement is `x_i-i`, whose absolute value counts
its cross inversions; the corresponding B-token absolute displacements
count the same pairs once again. There are no within-parity inversions.

Gap-2 sorting preserves gap-5 sortedness. The poststate's parity merge
therefore obeys

\[
 L=(0,0,0,1),\qquad U=(2,3,4,4).
\]

The diagonal barrier from the single-cross-arc theorem says that a merge
touching `x_t<=t` has `S<=6`. Otherwise all coordinates are above the
diagonal and `S=sum x_i-6<=7`. Equality `S=7` is unique:

\[
 x=(2,3,4,4),\quad\text{parity rank word }OOEOEOEE,
\]

with even ranks `{2,4,6,7}` and odd ranks `{0,1,3,5}`.

**Conditioning on this terminal extremizer forces `R<=4`.** The original
arcs `0<5` and `2<7` force both even first-list tokens 0 and 2 to occupy
the first two even ranks. Thus the even local reward is at most 2. If
it is at most 1, the odd reward at most 3 already gives `R<=4`. In the
only case with even reward 2, its local rank order is `2,0,6,4`, so
tokens 2 and 0 have ranks 2 and 4. Arc `0<5` then forces token 5 to have
odd rank 5. Arc `2<7` forces token 7 to rank at least 3. The odd
maximizer `3,7,1,5`, which would give reward 3, puts token 7 at rank 1
and is impossible. Thus the odd reward is at most 2, proving `R<=4`.

**Conversely, `R=6` forces `S<=5`.** Both local merges must take their
unique B-first orders: even `2,6,0,4` and odd `3,7,1,5`. With (8), the
global rank order must be

\[
 (2,3\text{ in either order}),\ 7,1,6,0,\
 (4,5\text{ in either order}).
\]

The four resulting parity words have `S=3,4,4,5`.
Since `R,S` are integers, these conditional facts imply the joint budgets

\[
 R\le6,\qquad S\le7,\qquad R+S\le11.                \tag{10}
\]

The two exposed endpoints are attained by compatible original rank arrays

```
R=6, F=10: (5,3,1,0,7,6,4,2)
R=4, F=14: (4,1,2,0,7,5,6,3).
```

Therefore for every real `lambda>=0` the exact weighted optimum is

\[
 \boxed{\max(R+\lambda F)=
 \max\{6+10\lambda,\ 4+14\lambda\}.}                 \tag{11}
\]

It is strictly below the independent sum `6+14 lambda` whenever
`lambda>0`. In particular `max(R+2F)=32`, while the separate maxima give
34. This is a family in objective weight at one actual finite history;
it is not a growing-D schedule construction. Its general mechanism is
conditioning on the same terminal routing choice and then enforcing
the actual cross-chain arcs. Equations (2)--(7) provide exact local
conditioned reward coefficients, but those alone do not replace the
cross-chain reasoning used here.

## What is still needed for accumulation over scales

The D8 gain uses one actual history class and a shared terminal choice.
It does not show that the same amount can be subtracted at every
threshold or at many chronological passes. Single-cut penalties cannot
be repeatedly added against one copy of the inversion reward: (7)
permits only a convex weighting, unless a joint marked-cut law and the
once-only decomposition (4) are used.

A useful next interface is consequently a joint interval budget. For
two successive marked global ideals it must retain the cumulative
inversion reward of the intervening rank segment and the terminal-height
occupation inside that segment under the same cross-chain constraints.
Its intervals must partition the rank path so each inversion is charged
once. Across actual passes, those budgets must also be connected by the
actual output/input history and routing law; unrelated optimal interval
choices cannot be spliced merely because their scalar endpoint bounds
agree. The sparse local corridor theorem supplies the exact inversion
part of such an interval interface, while the joint height part and
its useful bound across scales remain unresolved here.

## Selected-edge occupation identity: useful interface, no new uniform bound

For a natural local two-list rank path put `delta=i-j` and
`phi(delta)=(delta-1/2)^2/4`. The exact edge identities are

\[
 g_A=\Delta\phi+|\delta|/2,\qquad
 g_B=\Delta\phi+|\delta-1|/2.
\]

With list lengths equal or differing by one, source and terminal phi
agree. Thus actual local pass moves equal half the occupation of
`|delta|` at the endpoint before each A selection and after each B
selection. Across all chains, this keeps the selected chain and the
rank threshold together; replacing it by an independent maximum erases
that choice dependence.

If legal-node heights at modulus `2h` have a Dirichlet certificate,
it can bound these occupation terms. A uniform norm substitution is
generally weaker than the existing pre-footrule/h move bound combined
with the spectral terminal estimate. No improved uniform asymptotic
bound is claimed here. The unresolved use is to pay the selected-edge
occupation and the terminal routing reward from one shared path budget.

## Verification

`verify_agent_conditional_cut_budget_61.py` independently enumerates small
compatible two-list merges, checks the single- and multiple-cut identities
including (5), and checks the actual D8 weighted tradeoff by replaying
the prefix and next pass. The proof above establishes the claims; the
finite checks diagnose arithmetic and indexing.

The run passed 398 compatible corridors, 2,476 full merges, 4,268 distinct
single-cut laws, and 818 two-mark laws, including unequal interval tails.
The D8 check covered all 1,385 compatible assignments, independently
replayed both no-move prefix passes and the gap-2 moves, and confirmed
the frontier and both displayed extremizers. Six rational objective
weights were checked against (11); its proof covers every real
nonnegative weight. TeX display delimiters were checked separately.
