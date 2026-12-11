# One cross-history arc: an exact branch price, and a semigroup hole supersolution

2026-10-10. Independent agent scratch. The shared manuscript is not edited.
All paths below reveal ranks from smallest to largest; this is auxiliary
rank time, not the time sequence of actual insertion swaps.

## 1. Exact source value with one cross arc

The physical word is `A0,B0,A1,B1,...`, with list lengths `a=b` or
`a=b+1`. The history poset consists of the two internal list orders and
one additional relation

\[
 A_p<B_q,\qquad 0\le p<a,\quad 0\le q<b.
\]

The objective is the inversion count of the physical word relative to a
compatible rank order. Write

\[
 A_*={a(a-1)\over2},\qquad B_*={b(b+1)\over2}.
\]

**Theorem.** The exact compatible source maximum is

\[
 \boxed{K=\max\{A_*,\ B_*-(p+1)(b-q)\}.}                 \tag{1}
\]

Thus a single history arc has a compact, exact rectangle price on the
otherwise preferred B-first branch. For `a=b=2`, `p=0,q=1`, the
unrestricted value is 3 and (1) gives 2. The legal order
`B0,A0,B1,A1` attains 2; the all-A-first order only attains 1.

When `a=b+1`, `A_*=B_*`. The all-A-first order is compatible, so the
unrestricted upper already proves `K=A_*`, which agrees with (1).
The nontrivial proof is therefore for `a=b=m`.

### Gate proof and exact accounting

Every compatible order selects `A_p` immediately after a state `(p,j)`
with `0<=j<=q`: the previously selected set is exactly
`A0,...,A(p-1),B0,...,B(j-1)`. Conversely, every such gate can be used.
Before that gate neither endpoint of the new cross arc has been selected,
so the prefix has only its two internal list constraints. After the gate
the cross arc is satisfied, so the remaining merge is unrestricted.

Let `T(z)=z(z+1)/2` for nonnegative integer `z`, and use `T(z_+)`
when the argument can be negative. The selected-prefix internal maximum is

\[
 M(p,j)=\max\left\{
 \sum_{u=0}^{p-1}\min(j,u),\quad
 \sum_{v=0}^{j-1}\min(p,v+1)\right\}.                    \tag{2}
\]

This uses the exact two-list endpoint theorem. Selected-versus-remaining
inversions, already charged at their selected low endpoint, contribute

\[
 T((p-j-1)_+)+T((j-p)_+).
\]

The edge selecting `A_p` contributes `(p-j)_+`. Consequently the exact
total reward through the gate, excluding all remaining-versus-remaining
pairs, is

\[
 C_p(j)=T((p-j-1)_+)+T((j-p)_+)+M(p,j)+(p-j)_+
 =\begin{cases}T(p)-j,&j<p,\\T(j),&j\ge p.\end{cases}    \tag{3}
\]

There is no double counting: (2) charges pairs within the selected prefix,
the two triangular terms charge pairs with exactly one selected endpoint,
and the gate edge charges pairs whose low endpoint is `A_p`.

The exact unrestricted reward among the tokens remaining after that edge is

\[
 V(p+1,j)=\max\left\{
 {(m-p-1)(m+p-2j)\over2},\quad
 {(m-j)(m+j-2p-1)\over2}\right\}.                       \tag{4}
\]

Thus the exact gate score is `F(j)=C_p(j)+V(p+1,j)`, and the exact
compatible maximum is `max_{0<=j<=q} F(j)`.

For `j<p`, the first branch in (4) is active, giving

\[
 F(j)=A_*-(m-p)j\le A_*.
\]

For `j>=p`, equations (3)--(4) give

\[
 F(j)=\max\{f_A(j),f_B(j)\},
\quad f_A(j)=T(j)+{(m-p-1)(m+p-2j)\over2},
\quad f_B(j)=B_*-(p+1)(m-j).                            \tag{5}
\]

The first function is convex on `[p,m-1]`. With `c=m-p-1`, its endpoint
values are `f_A(p)=A_*-pc` and `f_A(m-1)=A_*+c(1-c)/2`, both at most
`A_*`. Hence `f_A(j)<=A_*` throughout that interval. The second function
is increasing. Also, if `q<p`,

\[
 (p+1)(m-q)\ge(p+1)(m-p)
 =m+p(m-p-1)\ge m=B_*-A_*.
\]

Therefore (5), together with `F(0)=A_*`, proves (1). If the second term
in (1) strictly beats `A_*`, necessarily `q>p`. In that case the four-block
order

\[
 (B_0,\ldots,B_{q-1}),\ (A_0,\ldots,A_p),\
 (B_q,\ldots,B_{m-1}),\ (A_{p+1},\ldots,A_{m-1})
\]

attains the second term: it changes exactly `(p+1)(m-q)` inverted pairs
of the all-B-first order into correctly ordered pairs. This also supplies
an explicit extremizer, without a Bellman-grid search.

**Scope.** Formula (1) concerns the source with exactly one extra cross
relation. It is not asserted for an arbitrary selected tail, several
cross arcs, or richer actual history. In particular, independent rectangle
prices cannot be added without a compatibility argument.

## 2. A compact rank-grid certificate from semigroup holes

Suppose the actual completed history forces every forward physical lag
`dh` in `S=<k,k+1>` within each physical h-chain. This holds at the common
fixed image after complete passes of gaps `kh,(k+1)h`; richer history is
allowed. Let `R` be the remaining tokens at a legal rank-revelation node.
Define

\[
 U_S(R)=\#\{\{x,y\}\subseteq R:
 x,y\text{ lie in one h-chain and their chain distance is not in }S\}.
                                                               \tag{6}
\]

**Supersolution.** If the next legal low token is `z`, and its immediate
inversion reward is `g(z,R)`, then

\[
 U_S(R)-U_S(R\setminus\{z\})\ge g(z,R).                \tag{7}
\]

Indeed, each inversion counted by `g` has an earlier physical token `x`
still remaining. If its distance from `z` were a nongap, history would
force `x<z`, contradicting legality of revealing `z` first. Thus every
reward pair is a hole pair incident to `z`, and every such pair disappears
from (6). Other disappearing pairs only enlarge the potential drop.

If the h-chain lengths are `L_r`, its source is explicitly

\[
 U_S(R_0)=\sum_{d\notin S}\sum_{r<h}(L_r-d)_+
 \le D\,g_S,\qquad g_S={k(k-1)\over2}.                 \tag{8}
\]

For completeness, write `d=tk+r`, `0<=r<k`. Membership in `<k,k+1>`
is equivalent to `t>=r`: the minimum representative in residue `r` is
`r(k+1)`. The holes in residue `r` have `t=0,...,r-1`, giving
`g_S=sum_{r=1}^{k-1}r=k(k-1)/2`. For `k=1` there are no holes.
The source (8) needs only the hole list and the h-chain lengths. During
rank revelation, (6) can be maintained by checking the positions at
distances `dh` on either side of the removed token for each hole `d`.
No optimization over rank assignments is required.

**Scope and relation to prior bounds.** This is the localized uniform
history-pair inventory from the existing semigroup/history bounds,
expressed as an explicit rank-grid supersolution. It proves an `O(Dg_S)`
inversion upper; it is not a new best asymptotic bound and does not pay
postphysical Hamming or all future actual passes. Extra history may lower
the true value without lowering (6). The spectral construction separating
history inventory from compatible inversions by a logarithmic factor
therefore remains an obstruction to claiming this inventory is an exact
or constant-factor oracle for general actual history.

## 3. Independent finite verification

`verify_agent_single_crossarc_hole_61.py` checks (1) against legal-grid
dynamic programming for every `a=b` and `a=b+1`, `1<=b<=32`, and every
legal `p,q`. It also independently enumerates small semigroup ideals and
checks (7) edge by edge. The size-independent proofs above establish the
claims; these computations check indexing and boundary cases.

The run passed 23,408 single-arc instances, 12,175,944 legal grid states,
and 296,208 independently counted gate prefixes. The hole check passed
150 posets, 21,985 legal ideals, and 94,794 legal edges, covering
`D<=11`, `h<=3`, and `k<=5`. The verifier uses only the Python standard
library and contains no optimizer.
