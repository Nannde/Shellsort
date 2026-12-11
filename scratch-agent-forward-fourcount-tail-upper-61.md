# An independent forward six-branch upper for the actual (2,1) tail

2026-10-10. Independent scratch; shared manuscript unchanged.

For `D=4k`, every permutation x that is both 2k- and (2k+1)-sorted obeys

\[
 \boxed{\kappa_2(x)+\kappa_1(F_2x)\le\frac72k^2+2k.} \tag{1}
\]

Together with the all-k closed attainer `(7k squared-3k)/2`, this proves
the conditional tail has leading coefficient `7/2` in k, with a linear
error. The independently audited backward certificate in
`scratch-agent-fourcount-leading-tail-upper-61.md` improves the linear
term in (1) to `k-1`; it is suitable for the main manuscript. The proof
here uses a forward potential and gives a second analytic certificate.

## Exact decomposition and the four counts

At a rank threshold let a,b count selected even first/second-layer tokens,
and c,d count odd first/second-layer tokens. Actual physical fixed-image
relations give

\[
 b\le a,\quad d\le c,\quad d\le a,\quad b\le c+1.    \tag{2}
\]

Set `delta=a+b-c-d`. The gap-2 output has two sorted parity chains, so
`S=Inv(F_2x)=F(F_2x)/2`, and the actual complete tail cost is `R+S`.
S has rank-selection rewards `delta_+` on even selections and
`(1-delta)_+` on odd selections.

Let C count second-layer tokens before first-layer tokens in rank order
within the same parity. Within each layer there are at most `binom(k,2)`
inversions per parity, so

\[
 R\le2k(k-1)+C.                                      \tag{3}
\]

View each known physical list `(r,r+2k)` as its rank interval from first
token to second token. Two such intervals of the same parity are either
disjoint, contributing one to C, or overlap, contributing zero. If O
counts overlapping same-parity interval pairs, then

\[
 C=k(k-1)-O.                                         \tag{4}
\]

Opening an even interval contributes `a-b` to O, and opening an odd
interval contributes `c-d`. Closing one contributes zero. Thus if
`W=S-O`, equations (3)--(4) give

\[
 R+S\le3k(k-1)+W.                                   \tag{5}
\]

## Continuous six-branch forward potential

On the convex cone `b,d<=min(a,c)`, with all counts nonnegative and real,
write `z=a+b-c-d`. Define Q by this table. Every row is feasible only
when the cone and its listed signs hold.

| signs | Q |
|---|---|
| `z>=0,a>=c,b>=d` | `ab+b²/2-bc-bd+cd` |
| `z>=0,a>=c,b<=d` | `ab-b²/2` |
| `z>=0,a<=c,b>=d` | `z²/2+cd-d²/2` |
| `z<=0,a>=c,b<=d` | `z²/2+ab-b²/2` |
| `z<=0,a<=c,b>=d` | `cd-d²/2` |
| `z<=0,a<=c,b<=d` | `ab-ad-bd+cd+d²/2` |

These six cells cover the cone. Q is continuous: the first two agree
at `b=d`; the first and third agree at `a=c`; the second and fourth
agree at `z=0`; the third and fifth agree at `z=0`. The remaining
boundaries follow by exchanging `(a,b)` with `(c,d)`. For example,

\[
 Q_1\big|_{a=c}=b^2/2-bd+cd
       =Q_3\big|_{a=c}.
\]

The continuous edge profits for W are

\[
 r_A=z_+-(a-b),\quad r_B=z_+,\quad
 r_C=(-z)_+-(c-d),\quad r_D=(-z)_+.                   \tag{6}
\]

In each cell `partial_j Q-r_j` is given by the following table, in
coordinate order a,b,c,d:

| cell | derivative residuals |
|---|---|
| 1 | `c+d-b, 0, c-b, c-b` |
| 2 | `c+d-b, c+d-2b, c-d, 0` |
| 3 | `a-b, 0, 2c+d-a-b, 2c-a-b` |
| 4 | `2a+b-c-d, 2a-c-d, c-d, 0` |
| 5 | `a-b, 0, a+b-d, a+b-2d` |
| 6 | `a-d, a-d, a+b-d, 0` |

All entries are nonnegative from the cone and the cell signs. Therefore
along any monotone path inside the cone, Q's increase dominates the
integral of the appropriate continuous profits. A straight unit edge
can pass through several cells; continuity means their integrals
concatenate with no uncharged boundary jump.

## Actual carry and discrete correction

For the actual integer path (2), replace c by `c'=c+1`. Then
`b,d<=min(a,c')`. Each straight unit selection edge stays in this cone
because it is convex and both its endpoints are feasible. Its endpoints
over the whole path are

\[
 (0,0,1,0)\longrightarrow(k,k,k+1,k),
 \quad Q_{\rm start}=0,\quad Q_{\rm end}=k^2/2+k.     \tag{7}
\]

The shifted imbalance is `z=delta-1`. On an even first selection, the
actual W reward is at most `r_A+1`; on an even second selection it is
at most `r_B+1`; on an odd first selection it equals `r_C+1`; on an odd
second selection it equals `r_D`. These comparisons retain the actual
parity correction in S.

Along a first-selection unit edge, its continuous profit decreases at
rate at most 1. Hence its integral is at least its starting value minus
1/2. Along a second-selection edge, its profit is nondecreasing and its
integral is at least its starting value. It follows that Q's exact edge
increase upper-bounds the actual W reward with additive corrections
`3/2,1,3/2,0` for the four types. There are exactly k selections of each
type, so the total correction is 4k. Equation (7) gives

\[
 W\le k^2/2+5k.
\]

Combining with (5) proves (1). Every inequality is analytic on its
entire cone cell; no finite grid equality was extrapolated.

## Independent audit of the tighter backward certificate

The backward certificate's domain (T5) is convex, so the same shifted
unit edges and their interiors are feasible. Its branch differences
vanish on `a=c`, `b=d`, and `z=0`, including multi-cell corners; hence
its directional derivative integration has no jumps. Its derivative
residual table is nonnegative in all six cells.

For its exact Hamming correction, `H_t=|delta_t-(t mod2)|`. Shifted z
has absolute values 1 at both the source and sink and changes by one
between integer endpoints. Its absolute value is linear on each unit
interval; therefore the trapezoid integral equals the sum at the left
endpoints. At odd t, H equals `|z|`; at even t its difference is at most
1, with t=0 contributing -1. This proves the stated `k-1` total half-sum
correction. The resulting tighter tail upper is
`7k squared/2+k-1`.

The first two actual passes use at most `4k-1` moves, since all their
nontrivial physical chains have length two. Their output lies in the
common fixed image, regardless of input. Adding that prefix payment
therefore proves the unconditional complete-word upper
`7k squared/2+5k-2`, while the closed no-op-prefix witness gives the
lower `(7k squared-3k)/2`. Thus the specified four-pass word has actual
worst moves `7D squared/32+O(D)`. The exact conditional linear term
and global optimality over gap words remain unproved.

No mathematical issue was found in that certificate's domain, branch
continuity, rank-threshold parity, or actual tail identification.

## Verification

`verify_agent_forward_fourcount_tail_upper_61.py` checks this forward Q
certificate with exact fractions on the actual aggregate carry cone,
including whole-unit-edge feasibility and branch changes, then checks
the decomposition against actual compatible rank assignments. This
is independent of the backward-potential verifier.

The run passed 1,365 exact integer cone points, 28,732 actual whole-unit
carry edges through `k=10`, with interior quarter/half/three-quarter
checks, and 630 literal-history compatible assignments through `k=64`.
All arithmetic used exact fractions; the proof's derivative residual
table establishes the general bound beyond these diagnostic checks.
