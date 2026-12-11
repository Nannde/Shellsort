# A growing-height score reconciles all local maximizers

2026-10-10. Independent scratch; shared manuscript unchanged.

The four-token reconciliation extends to genuinely growing chain height
for a sparse adjacent-gap history. The resulting bound excludes an
extensive joint deficit in one growing-height regime, but leaves taller
chains and denser multi-layer histories open.

## Actual family and explicit compatible rank score

Take integers `h>=2,k>=2`, put `L=2k`, `D=Lh`, and complete the sorted-input
prefix `(kh+1,kh)` before target h. Its observed poset is exactly

\[
 r<r+kh\ (0\le r<kh),\qquad
 r<r+kh+1\ (0\le r<kh-1).                            \tag{1}
\]

Every assignment respecting (1) reproduces both no-move passes.
Physical h-chain c contains k known two-token lists

\[
 A_{a,c}=(c+ah,\ c+(a+k)h),\qquad0\le a<k.
\]

Each pair of these lists is naturally alternating and contributes at
most 3 inversions. Ordering the whole lists by descending a attains all
pair maxima simultaneously. Thus the unconstrained local maximum is
`3 binom(k,2)`. We now realize all of those maxima under the actual
cross-chain history as well.

Index a token's position in this descending-list local rank order by
`ell=2(k-1-a)+e`, where `e=0,1` is its occurrence in its two-token list.
Assign global ranks by increasing score

\[
 \boxed{s(c,\ell)=2(\ell-c)+(\ell\bmod2),}            \tag{2}
\]

breaking ties by token label. Within one chain its successive score
increments are 3 and 1, so its local rank order is exactly the desired
descending list-block order.

The same-list gap-kh relation has score increment 3. For a gap-(kh+1)
arc, if `c<h-1`, the target is the second occurrence in the same a-list
of chain `c+1`, giving score increment 1. At `c=h-1`, the target is the
second occurrence of list `a+1` in chain 0, giving score increment
`2h-3>0`. Consequently every arc in (1) is respected, including the
wrap arcs between physical h-chains.

This single actual compatible input therefore has

\[
 R=R_{\max}=3h\binom{k}{2}.                          \tag{3}
\]

No independent local extremizer has been spliced without checking its
cross-chain constraints.

## Universal footrule upper with L tokens per chain

For any h-sorted permutation of length `Lh`, a low-rank threshold t has
chain heights `0<=n_c<=L`, `sum n_c=t`. Write `t=jh+r`, `0<=r<h`.
Its physical-prefix heights are j+1 on the first r chains and j on the
others. Convexity gives `(n-a)_+<=n(L-a)/L`, hence

\[
 H_t\le\frac2L\left[(L-j)t-(t-L(h-r))_+\right]
       =h B_L(t/h),                                  \tag{4}
\]

\[
 B_L(u)=\frac2L\left[(L-\lfloor u\rfloor)u
       -((L+1)u-L(\lfloor u\rfloor+1))_+\right],
 \qquad0\le u\le L.
\]

Set `B_L(L)=0`. On interval `[j,j+1]`, its concave corner is at
`L(j+1)/(L+1)`. Direct integration there gives

\[
 \int_j^{j+1}B_L(u)du
 =\frac2L(L-j)(j+1/2)-\frac{(j+1)^2}{L(L+1)}.
\]

Summing the two elementary power sums yields

\[
 \int_0^L B_L(u)du=A_L:=\frac{L(2L+1)}6.              \tag{5}
\]

All convex corners of `h B_L(t/h)` lie at integer mesh points `jh`;
the only corners inside unit mesh intervals are concave. Its sampled
trapezoid sum is therefore at most the integral. By footrule coarea,

\[
 \boxed{F\le A_Lh^2}                                \tag{6}
\]

for every h-sorted output, irrespective of the earlier history.

## Comparing the score word with reverse whole-chain blocks

Let V be the global chain-label word `(h-1)^L,...,0^L`, and let W be
the score word (2). In V, occurrence ell of chain c has rank
`L(h-1-c)+ell`. In W, every score of chain `d>=c+L` is below every score
of chain c; every score of `d<=c-L` is above every score of chain c.
Only the at most `L-1` closer chains on either side can change which
other-chain tokens precede this occurrence.

Its rank changes by the number of newly preceding lower-chain tokens
minus the number of missing higher-chain predecessors. Both numbers
are at most `L min(h-1,L-1)`. Therefore the total rank-position change is

\[
 \sum_{c,\ell}|\operatorname{rank}_W(c,\ell)
                   -\operatorname{rank}_V(c,\ell)|
 \le L^2h\min(h-1,L-1).                              \tag{7}
\]

After sorting each h-chain, these occurrence ranks are precisely its
assigned output values. Footrule is 1-Lipschitz in those assigned ranks.

The comparison block word has

\[
 F(V)=\sum_{\ell=0}^{L-1}\sum_{c=0}^{h-1}
       |(h-1)(L-\ell)-(L+1)c|.
\]

For each ell, convexity and the composite trapezoid lower bound give

\[
 F(V)\ge A_L(h-1)^2+\frac{L(L+1)}2(h-1)
 =A_Lh^2-\frac{L(L-1)}6h-\frac{L(L+2)}6.              \tag{8}
\]

Combining (7)--(8), the actual compatible score input satisfies

\[
 F(W)\ge A_Lh^2-
 \left[L^2\min(h-1,L-1)+\frac{L(L-1)}6\right]h
 -\frac{L(L+2)}6.                                    \tag{9}
\]

V is only a numerical comparison word and need not obey history. W obeys
every actual arc, so (9) is a valid simultaneous construction with (3).

## Exact consequence for joint deficits

On the full compatible history class (1), define

\[
 J_{h,k}(\alpha)=\max(R+\alpha F/h),\quad
 S_{h,k}(\alpha)=\max R+\alpha\max F/h,
 \qquad\alpha\ge0.
\]

Equations (3), (6), and (9) prove

\[
 \boxed{0\le S_{h,k}(\alpha)-J_{h,k}(\alpha)
 \le\alpha\left[
 L^2\min(h-1,L-1)+\frac{L(L-1)}6+
 \frac{L(L+2)}{6h}\right].}                          \tag{10}
\]

For fixed alpha this is `O(alpha k^3)`. In particular, for any growing
integer sequence `k=o(sqrt(h))`, with `D=2kh`, the deficit is `o(D)`.
Thus merely making these chains slowly taller does not force an
Omega(D) joint gain. More generally, relative to the natural
`Theta(k^2h)` move/normalized-footrule scale, the reconciliation error is
`O_alpha(k/h)` when `k=o(h)`.

The theorem does **not** rule out an Omega(D) deficit when `k` is of order
sqrt(h) or larger. It also does not cover a denser prefix with additional
cross-list or cross-chain arcs, arbitrary non-noop routed histories, or
an amortized sum over a whole schedule. The plausible next gate is to
force a loss larger than the O(k^3) score reconciliation error, or to
break the score ordering through several compatible layers of history.

## Verification

`verify_agent_growing_height_reconciliation_61.py` constructs score inputs,
checks every actual arc and replays all three passes, checks the exact
local maxima and rank-distance bound, and verifies the universal secant
integrals and trapezoid direction with rational arithmetic. No exact
growing rank-grid optimization or solver is required for the theorem.

The run passed 569 actual score constructions, including `(h,k)=(100,100)`,
`(1000,10)`, `(10,100)`, and `(2,200)`. Every observed history arc,
both no-move prefix passes, exact target reward, rank-position change,
and simultaneous terminal bound was checked. It also passed 600 exact
rational secant integrals/sample comparisons for `L<=20,h<=30` and
8,000 integer height fields. TeX display delimiters were checked separately.
