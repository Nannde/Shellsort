# Audit of the cheap-conductor depth claim and a stable/gcd-changing split

Independent note (2026-10-10); no shared-main edits.

## 1. Finite target conductor has an exact gcd prerequisite

For a prefix semigroup (S\subseteq\mathbb N), let (d=\gcd(S)) and

\[
 T_h(S)=\{k\ge 0:kh\in S\}.
\]

The target conductor of (T_h(S)) is finite iff (d\mid h). Indeed, if
(d\mid h), divide by (d): (S/d) is a numerical semigroup and
(T_h(S)=T_{h/d}(S/d)) is cofinite. If (d\nmid h), every element of
(S) is divisible by (d), while (kh) is never divisible by (d) for
(k) in the offending residue class; hence (T_h(S)) has infinitely many
holes. In particular, a strictly decreasing word whose initial prefix has
(d=p_0) cannot have bounded finite target conductors at the next gap
(p_1<p_0) unless (p_0\mid p_1), which is impossible when (p_0>p_1).

This is the precise vacuity in the old “all-prefix bounded conductor” claim.

## 2. Correct checkpoint suffix statement

Fix a completed checkpoint prefix whose smallest selected generator is
\(a>1\). Append strictly smaller gaps \(p_1>\cdots>p_r=1\). Suppose every
suffix target, including the final \(1\), has conductor at most an integer
\(C\ge2\) in its preceding semigroup.

At target \(p\), the membership \(Cp\in S\) has a positive representation by
previously selected generators. Each such generator exceeds \(p\), and at
least one chosen summand \(q\) therefore satisfies

\[
             p<q\le Cp.
\]

Starting at the terminal target \(1\), repeatedly choose a parent. Earlier
suffix indices strictly decrease, so the chain eventually reaches a
checkpoint generator \(q\ge a\). A chain with \(k\) edges has \(q\le C^k\);
therefore

\[
                   r\ge k\ge\lceil\log_C a\rceil.
\]

This confirms the proposed repair. It requires the conductor assumption at
every suffix node on the chain, including final gap \(1\). Gcd one need not
be imposed separately: finiteness at final gap \(1\) forces it by that stage.
A first-pass move budget bounds the first selected gap, not the minimum
\(a\) at this later checkpoint; it cannot automatically yield a logarithm
in the first gap or in \(D\).

## 3. Stable-gcd and gcd-changing decomposition

At any checkpoint let (d=\gcd(S)). A pass (h) with (d\mid h) is
**stable-gcd**: the quotient problem is (S/d) against (h/d), and a bounded
target conductor can be used there. A pass with (d\nmid h) is
**gcd-changing** (the next prefix gcd is (\gcd(d,h)<d)); its old quotient
target conductor is infinite, so it cannot be charged by the cheap-conductor
parent argument. Such a pass must instead be handled by a gcd-barrier or
local fixed-cut lower bound. After the first checkpoint with (d=1), all
later targets have finite conductors and the suffix parent-depth statement
applies.

There is also an exact quotient identity at a gcd-changing pass. Write
\(e=\gcd(d,h)\), \(r=d/e\), \(s=h/e\), and \(\bar S=S/d\). Then

\[
                  T_h(S)=rT_s(\bar S).
\]

Indeed \(kh\in S\) first requires \(r\mid k\), and after writing \(k=r\ell\)
the remaining condition is \(\ell s\in\bar S\). The holes split into all
nonmultiples of \(r\) plus scaled quotient holes. This cleanly distinguishes
the periodic gcd barrier from the finite genus part.

Thus every descending schedule splits into alternating stable-gcd runs and
gcd-changing transitions. On a stable run, bounded conductors force the
parent-depth logarithm in the quotient scale. At each gcd-changing transition,
one must pay an independent barrier lower (or explicitly account for its
Green connector cost); it is invalid to silently continue the finite-conductor
argument across that transition.

### A valid route back to a D-dependent depth corollary

The last gcd-changing pass gives a usable checkpoint minimum through an
actual lower bound, independently of the first-pass lower. Theorem 81.1
already supplies the sharper direct bound, valid at every gcd-changing
pass \(h\):

\[
       W\ge\frac{D^2}{16h}-\frac D8.
\]

To independently audit its remainder, put
\(\theta=\{D/h\}\), \(\phi=\{D/(hq)\}\), \(q=d/\gcd(d,h)\ge2\). The exact
binary-color expected count equals its quadratic leading term plus

\[
 \varepsilon=\frac h8\theta(1-\theta)
              -\frac{hq}{8}\phi(1-\phi).
\]

The upper is at most \(h/32<D/32\). If \(hq\le D\), the negative term is
at least \(-hq/32\ge-D/32\); if \(hq>D\), it equals
\(-D(1-D/(hq))/8\ge-D/8\). Thus the claimed uniform remainder bounds hold.
The prefix-fixed residue-color construction applies to any completed prefix,
so this is not limited to the first gcd drop.

If the whole schedule's worst moves are at most \(MD\), then every such
pass obeys \(h\ge D/(16M+2)\). Let \(a\) be the last gcd-changing gap.
Assuming its entire later suffix has target conductors at most \(C\),
Section 2 now yields

\[
                 r\ge\left\lceil\log_C\frac{D}{16M+2}\right\rceil.
\]

This recovers a logarithm in \(D/M\) through the last gcd barrier. It does
not follow from the first-gap lower alone. When the last gcd change is
already gap \(1\), the bound is nonpositive or bounded and gives no
nontrivial suffix requirement.

## 4. Two-parent (3h,4h) connectors have finite ratio types

There is a simple arithmetic obstruction to varying a two-parent connector
continuously. Suppose (g_1,g_2>h) and

\[
  3h=a g_1+b g_2,
  \qquad 4h=c g_1+d g_2,
\]

with nonnegative integer coefficients. Since each parent exceeds (h), all
coefficient row sums satisfy \(a+b\le2,\ c+d\le3\). The coefficient matrix
cannot be singular: proportional nonzero rows giving totals \(3h,4h\)
would have first-row coefficients divisible by \(3\), contradicting
\(a+b\le2\). Elimination gives

\[
 \frac{g_1}{h}=\frac{3d-4b}{ad-bc},\qquad
 \frac{g_2}{h}=\frac{4a-3c}{ad-bc}.
\]

For \(g_1,g_2\le3h\), the complete unordered ratio list is

\[
 \{5/4,3/2\},\quad\{4/3,3/2\},\quad\{4/3,5/3\},\quad
 \{4/3,3\},\quad\{3/2,2\},\quad\{3/2,5/2\},\quad\{2,3\}.
\]

This follows by enumerating \(a+b\le2,c+d\le3\) in the displayed inverse.
Each pair has an immediate positive witness: for example
\(2(5h/4)+(3h/2)=4h\) and \(2(3h/2)=3h\).

Thus a two-parent \(3h,4h\) connector cannot avoid these finite rational
ratio types merely by changing integer scales. To obtain genuinely varying
phase ratios, one needs at least three parents or different target-lag
patterns. Arbitrary switching among the seven types is not excluded here.

This corrected split preserves the intended logarithmic obstruction while
avoiding the impossible global hypothesis (c_h(S)<\infty) before the gcd
has reached (1).
