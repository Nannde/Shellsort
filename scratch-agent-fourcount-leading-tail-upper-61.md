# A six-region quadratic certificate proves the four-pass leading coefficient

2026-10-10. Independent scratch proof; shared manuscript unchanged.

Let \(k\ge2,D=4k\). For the complete word
\[
                       Q=(2k+1,2k,2,1)
\]
the actual worst moves obey
\[
 \boxed{\frac{7k^2-3k}{2}
       \le W_{4k}(Q)\le\frac{7k^2}{2}+5k-2.}
 \tag{T1}
\]
Thus \(W_D(Q)=7D^2/32+O(D)\) unconditionally. The exact common-image tail
formula \((7k^2-3k)/2\) remains unproved; the upper below has a linear slack.

For standard complete gapped insertion, each pass has between \(\kappa_g\)
and \(\kappa_g+D-g\) key comparisons. The four overhead terms sum to
\(12k-4\). Hence the worst key comparisons of this same fixed word lie
between the closed lower \((7k^2-3k)/2\) and
\(7k^2/2+17k-6\), also giving leading coefficient \(7D^2/32\).
This is not an optimum claim over all four-pass words.

## Four counts and an unconditional layer decomposition

Every output of the first two passes is simultaneously \(2k\)- and
\((2k+1)\)-sorted. At a low-rank threshold \(t\), let \(a,b\) count selected
even first-layer and even second-layer tokens, and \(c,d\) the corresponding
odd counts. The physical lists \((r,r+2k)\) and offset arcs imply
\[
 0\le a,b,c,d\le k,\qquad
 b\le a,\quad d\le c,\quad d\le a,\quad b\le c+1.
 \tag{T2}
\]
For example, each selected odd second-layer token has a selected even
first-layer predecessor; each selected even second-layer token except the
one at index \(2k\) has a selected odd first-layer predecessor.

Let \(R\) be gap-2 moves, \(S=\operatorname{Inv}(F_2x)=F(F_2x)/2\),
and let \(C\) count second-layer tokens preceding first-layer tokens in
rank order within the same parity. Each parity chain's first-layer and
second-layer inversion counts are at most \(\binom k2\), and all its
cross-layer inversions are counted by \(C\). Therefore
\[
                    R\le2k(k-1)+C.
                    \tag{T3}
\]
No descending-layer normal form is assumed.

The threshold Hamming after gap 2 is exactly
\[
 H_t=|a+b-c-d-(t\bmod2)|,\qquad
 S=\frac12\sum_{t=0}^{4k-1}H_t.
 \tag{T4}
\]
Along rank selection, \(C\) has increments \(b\) on selecting an even
first-layer token and \(d\) on selecting an odd first-layer token, with
zero increment on selecting a second-layer token.

## A symmetric continuous relaxation and its potential

For nonnegative real counts satisfying
\[
                     b,d\le\min(a,c),
                     \tag{T5}
\]
write \(\delta=a+b-c-d\). Set
\[
\begin{aligned}
 U_0(a,b,c,d)={}&\frac32k^2-\frac14a^2+\frac14c^2
 +\frac14b^2+\frac14d^2\\
 &-\frac12(ab+ac+ad+bc+cd)+\frac12bd,\\
 U_2={}&U_0+(a-c)(c-b+d),\\
 U_4={}&U_0+\frac12(b-d)^2.
\end{aligned}
\tag{T6}
\]
For \(\delta\ge0\), define \(U\) by:

* \(U=U_0\) when \(a\ge c,\ b\ge d\);
* \(U=U_2\) when \(a<c\) (which forces \(b>d\));
* \(U=U_4\) when \(b<d\) (which forces \(a>c\)).

For \(\delta<0\), use the same definition after exchanging
\((a,b)\) and \((c,d)\). These six regions cover the domain.
The branches agree at every common boundary: \(U_2-U_0\) has factor
\(a-c\), \(U_4-U_0\) has factor \((b-d)^2\), and on a sign boundary
\[
 U_2(a,b,c,d)-U_4(c,d,a,b)=-\delta^2/2.
\]
Hence \(U\) is continuous and piecewise quadratic.

In each nonnegative-\(\delta\) region, the four residual derivatives
\[
 -\partial_jU-\frac{\delta}{2}
       -(b,0,d,0)_j
\]
are, respectively,
\[
\begin{array}{c|cccc}
 U_0&c+d-b&c-b&0&c-b\\
 U_2&0&a-b&2c-a-b+d&2c-a-b\\
 U_4&c+d-b&c+d-2b&0&c-d
\end{array}
\tag{T7}
\]
All entries are nonnegative by (T5) and the region conditions.
The negative-\(\delta\) cases follow by parity exchange.

Therefore every monotone absolutely continuous path in (T5) satisfies
\[
 U(x_{\rm start})-U(x_{\rm end})
 \ge\frac12\int|\delta|\,dt+\int b\,da+\int d\,dc,
 \tag{T8}
\]
where time is the sum of count increments. Integrate the derivative
inequalities on each region and use continuity at crossings.

## Boundary shift and exact discrete correction

For the actual integer path (T2), replace \(c\) by \(\tilde c=c+1\).
Then \(b,d\le\min(a,\tilde c)\), so (T8) applies.
Its endpoints are
\[
 (0,0,1,0)\longrightarrow(k,k,k+1,k).
\]
The potential values are
\[
 U_{\rm start}=\frac32k^2-\frac14,\qquad
 U_{\rm end}=-2k-\frac14.
\]
The two last integrals in (T8) are exactly \(C\), because only a first-layer
selection changes \(a\) or \(c\), and its increment is the currently
selected second-layer count.

Write \(\tilde\delta_t=a+b-\tilde c-d=\delta_t-1\).
On each unit rank-selection interval it changes by one between integers,
so \(|\tilde\delta|\) is linear on that interval. Both endpoint absolute
values are 1, and thus
\[
 \frac12\int_0^{4k}|\tilde\delta|\,dt
       =\frac12\sum_{t=0}^{4k-1}|\tilde\delta_t|.
\]
At odd \(t\), (T4) equals \(|\tilde\delta_t|\). At even \(t\), it exceeds
that value by at most 1, while at \(t=0\) the difference is \(-1\).
There are \(2k\) even thresholds in the displayed sum; consequently
\[
 S\le\frac12\int|\tilde\delta|\,dt+k-1.
\]
Combining with (T8) proves the unconditional common-image bound
\[
 \boxed{S+C\le\frac32k^2+3k-1.}
 \tag{T9}
\]
Equations (T3) and (T9) give the actual \((2,1)\)-tail upper
\[
                       R+S\le\frac72k^2+k-1.
                       \tag{T10}
\]

## Actual prefix payment and matching leading lower

The first two passes contain at most \(2k-1\) and \(2k\) swaps respectively:
all their nontrivial chains have two tokens. Thus their actual total is
at most \(4k-1\). Adding it to (T10) proves the upper in (T1).

The closed common-image rank word
\[
 (2k-1,2k-3,\ldots,1),\quad
 (2a,2k+2a+1)_{a=k-1,\ldots,0},\quad
 (4k-2,4k-4,\ldots,2k)
\]
makes both prefix passes no-ops and has exact tail cost
\((7k^2-3k)/2\), proving the lower in (T1).

This is a matching leading coefficient for this specified four-pass
family. Its cost is quadratic; it is not a near-linear Shellsort
construction or a universal lower over arbitrary schedules.

## Independent exact verification

The verifier verify_agent_fourcount_leading_upper_61.py checked 63,700
exact rational edges of the literal four-count relaxation for \(k=1,\ldots,12\).
It independently checked 1,323 physical fixed-image assignments, including
the closed lower witnesses, and 630 arbitrary inputs replaying all four
passes for \(k=2,\ldots,64\). Root separately verified all three derivative
rows and the sign-boundary quadratic identity symbolically.
