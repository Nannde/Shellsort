# The direct D8 growth has only a bounded normalized joint deficit

2026-10-10. Independent scratch; shared manuscript unchanged.

The finite D8 gain extends to an actual growing history family, but its
normalized deficit cannot grow linearly in D. This note proves that
limitation analytically, without extrapolating the small exact tables.

## Actual history family and result

Let `h>=3`, `D=4h`, complete gaps `(2h+1,2h)`, and take next gap `h`.
Reach the history on globally sorted input. Its physical token order is
identity, and its observed arcs are exactly

\[
 r<r+2h\quad(0\le r<2h),\qquad
 r<r+2h+1\quad(0\le r<2h-1).                         \tag{1}
\]

Every compatible assignment reproduces both no-move passes. Let `R` be
next-gap-h moves and `F` the postpass footrule. For a fixed real
`alpha>=0`, define

\[
 J_h(\alpha)=\max_{\operatorname{Lin}(P_h)}(R+\alpha F/h),\qquad
 S_h(\alpha)=\max R+\alpha\max F/h.                  \tag{2}
\]

**Theorem.** For every `h>=3`,

\[
 \max R=3h,\qquad \max F\le6h^2,
\]

\[
 (3+6\alpha)h-10\alpha-2\alpha/h
 \le J_h(\alpha)\le S_h(\alpha)\le(3+6\alpha)h,
                                                               \tag{3}
\]

and, more precisely,

\[
 \boxed{0\le S_h(\alpha)-J_h(\alpha)
              \le10\alpha+2\alpha/h.}               \tag{4}
\]

Thus for fixed alpha both objectives are `(3+6 alpha)h+O_alpha(1)`.
The relative deficit tends to zero. These are full compatible-history
maxima for (1), not a restriction to independent cloned inputs.
The certificate is uniformly O(D) for the normalized joint objective;
it does not give an improved leading coefficient over separate maxima.

## A universal terminal footrule bound for four-token chains

First consider any h-sorted permutation of length `4h`, without imposing
the earlier history. At low-rank threshold `t`, its h-chain occupancies
are integers `0<=n_c<=4` with `sum n_c=t`. Write `t=kh+r`, `0<=r<h`.
The ordinary physical prefix has heights `a_c=k+1` for `c<r` and `k`
otherwise. Its Hamming distance is

\[
 H_t=2\sum_c(n_c-a_c)_+.
\]

The convex secant bound `(n-a)_+<=n(4-a)/4`, valid for `0<=n<=4`, gives

\[
 H_t\le\frac12\left[(4-k)t-\sum_{c<r}n_c\right]
 \le\frac12\left[(4-k)t-(t-4(h-r))_+\right].          \tag{5}
\]

Put

\[
 B(u)=\frac{(4-\lfloor u\rfloor)u
              -(5u-4(\lfloor u\rfloor+1))_+}{2},
 \quad 0\le u\le4,
\]

with `B(4)=0`. Then `H_t<=h B(t/h)` and direct integration gives
`integral_0^4 B(u)du=6`. Its convex corners are at integers `u=1,2,3`;
its concave corners are at `u=4/5,8/5,12/5,16/5`. For the scaled function
`f(t)=h B(t/h)`, every convex corner lies at the integer mesh point `kh`.
On each unit interval the function is either linear or has only a concave
corner. The trapezoid on that interval therefore lies below its integral.
Since `f(0)=f(4h)=0`,

\[
 F=\sum_{t=1}^{4h-1}H_t
 \le\sum_{t=1}^{4h-1}hB(t/h)
 \le h^2\int_0^4 B(u)du=6h^2.                        \tag{6}
\]

This bound holds for every h-sorted output, so in particular for all
outputs compatible with the actual prefix (1).

## An actual compatible construction with maximal R and nearly maximal F

Chain `c` consists physically of tokens `c,c+h,c+2h,c+3h`. Its two
known gap-2h lists are `A=(c,c+2h)` and `B=(c+h,c+3h)`. A local merge
has at most 3 inversions, attained by the unique B-first order

\[
 c+h,\ c+3h,\ c,\ c+2h.                             \tag{7}
\]

Construct a global rank word by the following chain-label word `W_h`:

```
[h-2,h-1,h-1,h-1]
for c=h-3,h-4,...,0: append [c,c+1,c+1,c+2]
append [0,0,0,1].
```

Every label occurs four times. At its successive occurrences use the
tokens in (7), and assign ranks by word position.

For an explicit check, put `Q_c=4(h-1-c)`. The four occurrence positions
of each chain label in `W_h`, indexed from zero, are:

| chain label | its four rank positions |
|---|---|
| `c=0` | `Q_c-4, Q_c, Q_c+1, Q_c+2` |
| `1<=c<=h-2` | `Q_c-4, Q_c+1, Q_c+2, Q_c+7` |
| `c=h-1` | `1,2,3,7` |

These formulas hold also at `h=3`.

The gap-2h arcs in (1) hold automatically. The gap-(2h+1) arcs become

\[
 A_{0,c}<A_{1,c+1},\quad B_{0,c}<B_{1,c+1}
 \quad(0\le c<h-1),\qquad
 A_{0,h-1}<B_{1,0}.                                  \tag{8}
\]

From the occurrence formulas, the first occurrence of `c` precedes the second
of `c+1`, and the third of `c` precedes the fourth of `c+1`. Also the
third occurrence of `h-1` is at position 3, before the second occurrence
of label 0. Thus all (8) hold. This is a compatible original rank array
whose prefix passes perform no moves, and whose next pass has

\[
 R(W_h)=3h.                                          \tag{9}
\]

It remains to lower-bound its output footrule. Compare its sorted-chain
rank positions with the reverse chain-block word

\[
 V_h=(h-1)^4,(h-2)^4,\ldots,0^4.
\]

This comparison word need not obey history. Its footrule is

\[
 F(V_h)=\sum_{l=0}^{3}\sum_{c=0}^{h-1}
       |(h-1)(4-l)-5c|.                              \tag{10}
\]

For each l the summand is convex as a function of c. The composite
trapezoid bound on `[0,h-1]` yields

\[
 F(V_h)\ge6(h-1)^2+10(h-1)=6h^2-2h-4.                \tag{11}
\]

Here the four integrals total `6(h-1)^2`; half the sum of their endpoint
values is `10(h-1)`. From the occurrence-position table, the sum of absolute changes
in the four rank positions of each chain is 7 for labels 0 and `h-1`,
and 8 for every other label. The total is `8h-2`. Absolute displacement
is 1-Lipschitz in its assigned rank, so

\[
 F(W_h)\ge F(V_h)-(8h-2)\ge6h^2-10h-2.               \tag{12}
\]

Combine (6), (9), and (12): the independent maximum can exceed this
single actual compatible joint construction by at most
`alpha(6h^2-F(W_h))/h<=10 alpha+2 alpha/h`. This proves (3)--(4).

## What the small exact tables do and do not suggest

Exact global ideal diagnostics, retaining every actual cross-chain arc
in (1), gave:

| h | max R | max F | max(hR+4F) | separate minus joint |
|---:|---:|---:|---:|---:|
| 2 | 6 | 14 | 64 | 4 |
| 3 | 9 | 36 | 162 | 9 |
| 4 | 12 | 74 | 336 | 8 |
| 5 | 15 | 124 | 556 | 15 |
| 6 | 18 | 186 | 828 | 24 |
| 7 | 21 | 260 | 1152 | 35 |

For h=4,...,7 the normalized deficit is `h-2`, which could misleadingly
suggest a linear-in-D gain. Equation (4) proves that this trend cannot
persist for a fixed normalized weight. The table is diagnostic; none
of its apparent exact formulas are asserted for general h.

The limitation is specific to this growth of the D8 history, where every
local chain still has four tokens and one can reconcile all local R
maximizers while losing only O(h) terminal footrule. It does not rule out
a different family with growing chain lengths, additional history arcs,
or cross-scale constraints that force a macroscopic terminal loss.
It also does not turn this normalized next-pass certificate into a bound
for all earlier actual passes or the whole Shellsort schedule.

## Verification

`verify_agent_growing_joint_scope_61.py` constructs the actual rank arrays,
checks every history arc and replays all three passes, verifies (9)--(12),
checks the threshold trapezoid bound using exact rational arithmetic,
and independently reconstructs the small global ideal table. The
size-independent proof above establishes the theorem.

The default run checked every construction `h=3,...,500`, including all
observed arcs, both no-move prefix replays, next-pass move count `3h`,
rank-position distance, and the terminal lower/upper bounds. It checked
3,905 integer height fields at `h<=5`, and exact rational sampled envelopes
and integrals through `h=500`. The independent global ideal DP reproduced
the displayed rows through `h=6`; `--max-exact-h 7` also reproduces the
previously checked h=7 row. No larger exponential scan is needed for the
size-independent conclusion.
