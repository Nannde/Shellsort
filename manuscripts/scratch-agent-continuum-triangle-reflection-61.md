# Exact continuum triangle reflections and a robust same-model reserve

Independent retree_61 note, 2026-10-11. This proves a closed continuum triangle dynamics, following the same model state through every pass. It is not a theorem about discrete affine arrays: no triangle is substituted for an actual discrete checkpoint. The outstanding bridge is uniform shape tracking, not a new choice of input for each band.

## Coordinates and the continuum folding operator

On a residue circle of length `d`, take a centered cyclic triangle with physical rising slope `A>0` and falling slope `-B<0`. Its rising and falling arc lengths are `dB/(A+B)` and `dA/(A+B)`, respectively. Its range is `dAB/(A+B)`, and its squared energy is

\[
\mathcal E(A,B)=\frac{d^3}{12}\left(\frac{AB}{A+B}\right)^2.
\tag{CT1}
\]

The continuum negative `q` folding operator is the continuous quantile version of the exact negative-cycle torus-residue fold: use phase `x-f(x) mod 1` with `f=v/(dq)`, rearrange its opposite-phase representatives increasingly, choose the cyclic cut and translation fixing the original mean, and subtract the uniform coordinate. The output is expressed back in **physical residue orientation**. Positive folding is the mirror operation. This operator is a continuum model of the exact discrete fold; it is not an additional sorting algorithm applied to the original finite array.

If `A<=q`, the negative phase map is monotone and the negative operator is inert. Suppose instead

\[
a=A/q>1,\qquad b=B/q>0,\qquad a\le2.
\tag{CT2}
\]

The phase map has a single decreasing branch and a single increasing branch. The decreasing branch spans

\[
D=\frac{b(a-1)}{a+b}<1,
\]

and the increasing branch spans `1+D`. Thus the torus overlap topology consists of one arc of length `D` with one negative and two positive preimages, and its complementary arc with one positive preimage. The phase densities are exactly

\[
\rho_{\rm high}=\frac1{a-1}+\frac2{1+b},\qquad
\rho_{\rm low}=\frac1{1+b}.
\tag{CT3}
\]

In increasing quantile coordinates the output slopes are `+b` and `-beta`, where

\[
\beta=1-\rho_{\rm high}^{-1}
=\frac{a+(2-a)b}{2a+b-1}.
\tag{CT4}
\]

Returning from the negative-cycle coordinate to physical residue orientation reverses these signs and arcs. The physical output is therefore a triangle with **rising slope `q beta` and falling slope `-B`**. The negative operator changes `A` and preserves `B`. Likewise the positive operator changes `B` and preserves `A`. There is no physical interchange of the two slopes.

The bound `a<=2` suffices for the stated overlap topology for every `b>0`: `b(a-1)<a+b`. More generally the formulas apply whenever that strict inequality holds and `beta>0`, but only the domain (CT2) is used below.

## Möbius reflection identity

For the active negative operator, write the new physical rising slope as

\[
A'=\frac{A(q-B)+2qB}{2A+B-q}.
\tag{CT5}
\]

Direct algebra gives the exact identities proposed independently by the parent:

\[
\frac{A'-q}{A'+B}=-\frac{A-q}{A+B},\qquad
\frac1{A'+B}=\frac2{B+q}-\frac1{A+B}.
\tag{CT6}
\]

In particular `0<A'<q`, and

\[
q-A'=(A-q)\frac{q+B}{2A+B-q}\le A-q.
\tag{CT7}
\]

The mirrored positive operator obeys the same formulas with `A,B` interchanged. The active formula is used only when the changing slope exceeds `q`; otherwise that slope remains unchanged.

For `1<a<=2` and `0<b<=1`, its inverse energy ratio is exactly

\[
\frac{\mathcal E(A,B)}{\mathcal E(A',B)}
=\left[\frac{a(1+b)}{a+(2-a)b}\right]^2\le4.
\tag{CT8}
\]

Indeed the square-root ratio is at most two precisely when `a+(4-3a)b>=0`. This holds on the stated rectangle; equality is attained at `a=2,b=1`. Thus the sharp factor-four example fits into an exact, non-strict reflection law for this model.

## Fine positive mesh: the slope lag never accumulates

Fix a band scale `M`, with a virtual already sorted positive gap `p_0` and decreasing regular gaps `q_1,...,q_r`. Let

\[
\delta\ge\max_j(p_{j-1}-q_j),\qquad p_j=q_j,
\]

and suppose the entering falling slope satisfies `B_0 in [p_0-delta,p_0]`. Assume every active positive pass is in the mirrored domain `1<B/q<=2`; the band hypotheses below ensure this.

After every positive checkpoint,

\[
q_j-\delta\le B_j\le q_j.
\tag{CT9}
\]

**Proof.** Suppose inductively `B in [p-delta,p]` before gap `q`, with `p-q<=delta`. If `B<=q`, the pass is inert and `B>=p-delta>=q-delta`. If `B>q`, the mirrored (CT7) gives

\[
0\le q-B'\le B-q\le p-q\le\delta.
\]

This proves (CT9) without an error sum over the number of passes. The physical rising slope `A` stays fixed throughout the mesh.

If the last gap lies in `[M/2,M/2+delta]`, then

\[
M/2-\delta\le B_{\rm final}\le M/2+\delta.
\tag{CT10}
\]

For example, a mesh with maximum decrement `delta<=2M/r`, `r>=128`, satisfies `delta/M<1/20`. Since its gaps are at least `M/2`, each active positive normalized changing slope is at most `1+delta/q<2`, as required. Exact integer endpoint changes such as `M/2-1` require separate relative-error bookkeeping when connecting to the registered discrete word; this model uses the ideal scalar negative anchor `M/2`.

## A robust dyadic invariant interval

After a negative anchor of scale `M`, let `x=A/M`. At the next ideal negative anchor `q=M/2`, its normalized entering rising slope is `a=2x`. By (CT10), if `delta/M<=1/20`, its normalized falling slope satisfies `b in [9/10,11/10]`.

The interval

\[
2/5\le x\le1
\tag{CT11}
\]

is invariant from one negative anchor to the next. If `a<=1`, the anchor is inert and `x_{\rm next}=a=2x in [4/5,1]`. If `1<a<=2`, the new normalized slope is `beta(a,b)`. It is strictly below one. It decreases as either `a` or `b` increases, because

\[
\partial_a\beta=-\frac{(1+b)^2}{(2a+b-1)^2},\qquad
\partial_b\beta=-\frac{2(a-1)^2}{(2a+b-1)^2}.
\]

Consequently

\[
x_{\rm next}=\beta(a,b)\ge\beta(2,11/10)=20/41>2/5.
\tag{CT12}
\]

This proves the invariant interval with a fixed margin; there is no accumulation of a small mesh error across bands.

In the zero-mesh-error case `b=1`, the exact map is

\[
x_{\rm next}=\begin{cases}2x,&x\le1/2,\\1/(2x),&x>1/2.\end{cases}
\tag{CT13}
\]

On `[1/2,1]` it is an involution. The orbit starting at one alternates between one and one-half; the fixed point is `1/sqrt(2)`. This is a statement about a single model orbit, rather than independent reinitializations of a triangle.

## Uniform model energy reserve

At the start of a band, suppose `A/M=x in [2/5,1]` and `B/M in [9/10,11/10]`, and let `delta/M<=1/20`. Equation (CT10) bounds the final falling slope by `11M/20`. Since the triangle energy increases with either slope, and the difference of its two squared harmonic ranges increases with `x`,

\[
\mathcal E_{\rm entry}-\mathcal E_{\rm final}
\ge\frac{M^2d^3}{12}
\left[\left(\frac{18}{65}\right)^2
      -\left(\frac{22}{95}\right)^2\right]
>\frac{M^2d^3}{1024}.
\tag{CT14}
\]

For the monotonicity used here, the derivative of `(xb/(x+b))^2` with respect to `x` is `2x[b/(x+b)]^3`, which increases with `b`; subtracting the values at `b=9/10` and `b=11/20` therefore has positive derivative. The minimum occurs at `x=2/5`, giving the displayed fractions.

Equations (CT9)--(CT14) prove indefinite positive reserve in the continuum triangle model under a sufficiently fine mesh. They do not prove a traffic lower or discrete reserve along the original finite numerical word. An actual proof must establish a suitable invariant shape class or a uniform discrete parameter approximation; resetting a fresh continuum triangle at each checkpoint would not establish that bridge. Although sorting pointwise perturbed raw arrays is nonexpansive in the supremum norm, this alone does not justify accumulating an `O(q)` quantile discretization error through arbitrarily many passes.

The independent verifier `verify_agent_continuum_triangle_reflection_61.py` passed 4,000 exact rational reflection/density identities, 2,000 exact inverse-four bounds, 1,281 robust interval states, and 51 exact involution states. It also followed one persistent continuum state through 2,048 bands and 262,144 regular passes, retaining both physical slopes and checking the nonaccumulating lag and energy reserve at every band. Its audit is `scratch-agent-continuum-triangle-reflection-audit-61.json`. This long model run illustrates the proved model invariants; it is explicitly not a run of the discrete registered gap word.
