# A variable-phase 3h,4h motif and its rolling-triple boundary

2026-10-10. Independent scratch note. Main text unchanged.

For any positive integers h,delta with 0<delta<h, select three parents

\[
 x=h+\delta,\qquad y=2h-\delta,\qquad z=3h-\delta.
\]

All parents lie in (h,3h), and

\[
 x+y=3h,\qquad x+z=4h.
\]

Hence the prefix quotient contains <3,4> and the target h has conductor at
most 6. Its only possible inverted lags are 1,2,5, giving the standard
universal 3D per-pass upper. The phase delta/h varies freely, so a
three-parent motif escapes the finite-ratio classification for two parents.
This is an arithmetic local certificate; it does not pay the connectors.

The original delta=1 motif has already been studied and can be expensive.
The following limitation concerns only a precise rule for reusing the
variable-phase motif.

**Rolling-triple rule.** At each step use the latest three selected gaps as
parents x,y,z, choose a smaller child h satisfying the displayed motif, add
h, and discard the largest parent z from the active parent window.

This rule permits at most two consecutive child insertions.

To prove it, normalize h=1 and set t=delta/h in (0,1). The current parents
are {1+t,2-t,3-t}. After inserting 1 and removing 3-t, the next parents are
{1,1+t,2-t}. A positive triple with largest C and smaller entries A<B is
of the motif form iff either

\[
 A+4B=3C\quad\hbox{or}\quad B+4A=3C.
\]

For t<1/2, substitute A=1,B=1+t,C=2-t. These two equations give
t=1/7 and t=1/4. For t>1/2, use A=1,B=2-t,C=1+t; they give t=6/7 and
t=3/4. At t=1/2 the two repeated parents give neither equation.

In the 1/7 and 6/7 cases, the remaining parent triple is
{1,8/7,13/7}; its child is 5/7 and its next phase is 2/5.
In the 1/4 and 3/4 cases the parent triple is {1,5/4,7/4};
its child is 3/4 and its next phase is 2/3.
Neither 2/5 nor 2/3 belongs to {1/7,1/4,3/4,6/7}. Therefore the next
rolling parent triple cannot support a third child.

This does not rule out a larger active window, reusing older parents,
switching the target lag pair, or other positive-relation motifs.
It identifies a concrete obstruction to the smallest variable-phase
correlated descent scheme, without assuming a fixed substitution matrix
or extrapolating a finite search.

## The smaller connector retains the reduced phase denominator

There is a second necessary condition that permits arbitrary reuse of the
two larger motif parents, but assumes no additional history. Put
\(d=\gcd(h,\delta)\), \(H=h/d\), \(\Delta=\delta/d\); then
\(\gcd(H,\Delta)=1\).

For \(\delta<h/2\), the smaller connector is \(x=h+\delta\), preceded by
\(y,z>x\). If \(kx=ay+bz\), then

\[
 (k-2a-3b)H+(k+a+b)\Delta=0.
\]

Hence \(H\mid(k+a+b)\). Positivity and \(y,z>x\) give
\(0<k+a+b<2k\), so every positive representable target lag satisfies
\(k>H/2\).

For \(\delta>h/2\), the smaller connector is \(y=2h-\delta\), preceded
by \(x,z>y\). A representation \(ky=ax+bz\) gives

\[
 (2k-a-3b)H+(-k-a+b)\Delta=0.
\]

Here \(a+b<k\), so \(0<k+a-b<2k\); again \(H\mid(k+a-b)\), and
\(k>H/2\).

Therefore in either strict-order phase the smaller connector's target
conductor exceeds \(H/2\). A uniform bound \(C\) forces \(H<2C\), leaving
only finitely many reduced phases \(\Delta/H\). To use phases of unbounded
reduced denominator while keeping this connector cheap, older history must
provide a representation of a low multiple of the smaller connector that
is absent from the two-parent motif semigroup. Generators above \(C\) times
that connector cannot participate in its conductor-\(C\) representation.

This is an arithmetic conductor bound, not an actual moves lower.
