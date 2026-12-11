# A rank-witness max branch for the negative-anchor rising core

Independent continuation, 2026-10-11. This note proves a local negative-fold
inequality. It does not by itself assert its hypotheses at every checkpoint of
the registered orbit or complete a finite-input full-word lower bound.

Let `v` be an integer affine bijection on an even period `d`, with weak cyclic
unimodality and odd reflection. Consider a negative-residue gap `q=-1 mod d`.
Assume every old rising gradient is at most `2q`. The rising path below may be
either the minimal rising arm or the extended rising complement of the minimal
falling arm. For the extended version, additionally assume every edge of the old
minimal falling arm is strictly negative. This allows endpoint plateaus in the
extended rising path and imposes no unique-extremum assumption.

Write its consecutive vertices as `v_0,...,v_P` at lifted indices `a,...,a+P`.
Use negative-pass phase coordinates

\[
R_j=a+j-v_j/q,\qquad 0\le j\le P.
\]

The steps lie in `[-1,1]`. Its image interval `I=[min R,max R]` has width less
than `d`. Let `R_c=(R_1,...,R_(P-1))` be its trimmed phase path and set

\[
A_c=\max_{1\le i<j\le P-1}(R_j-R_i)_+,
\qquad
\eta=\frac1q\sum_{\text{old falling edges}}(-g-q)_+.
\tag{RW1}
\]

The empty or singleton trimmed path has `A_c=0`. The numerator `q A_c` is exactly
the maximum old trimmed rising block deficit at target slope `q`.

For the output `w`, let `D_new` be the maximum trimmed rising block deficit at
target slope `q/2`, using the same minimal or extended convention. Then

\[
\boxed{\displaystyle
\frac{D_{\rm new}}q\le\max\left\{\frac{A_c}{2},\;4+\frac\eta4\right\}.}
\tag{RW2}
\]

In particular, if `D_old` measures the old trimmed rising core at target slope
`(2q+1)/2`, then `q A_c<=D_old`, giving

\[
\frac{D_{\rm new}}q\le
\max\left\{\frac{D_{\rm old}}{2q},\;4+\frac\eta4\right\}.
\tag{RW3}
\]

The mesh error occurs only in the constant branch. If the old positive gap `p`
is retained sorted, then `eta<=d(p-q)/q`. This is the requested distinction from
an additive recurrence of the form `C_new<=C_old+K+eta`.

## 1. Geometry and a whole-path witness

The complementary falling phase path is monotone. Its lifted endpoints are
`R_P` and `R_0+d`; its total span is `d-(R_P-R_0)<2d`. Outside `I`, the sorted
phase gaps are at least one. For the minimal output rising arm, trimming the
two boundary shoulders therefore leaves its phase vertices inside `I`.

For the extended version, strict old falling gradients make the exterior gaps
strictly greater than one. Thus the output extended rising complement has at
most one boundary shoulder on each side, and trimming again puts it inside `I`.

Take any output trimmed block. Its phase endpoints, lifted into `I`, are
`J=[lo,hi]`, of width `t`, and it contains `ell` consecutive sorted gaps. These
gaps lie in `(0,1]`, so `ell>=t`. Its normalized deficit is

\[
D(J)/q=t-\ell/2=(2t-\ell)/2.
\tag{RW4}
\]

If the old rising path visits a point at most `lo` before a later point at least
`hi`, its forward excursion is at least `t`. Hence the old forward excursion
pays for the new deficit exactly: `2t-ell<=t`. No mesh error is charged in this
case.

Otherwise every upper visit precedes every lower visit. Put

\[
e=\operatorname{clip}_{J}(R_P)-\operatorname{clip}_{J}(R_0)
\in[-t,t].
\]

The path visits both sides of `J`, because `J` lies in its image. Three successive
passages, from the initial point to the upper side, across to the lower side,
and to the final point, cover total phase length at least `2t+e` inside `J`.
A passage of covered length `b` and steps of absolute value at most one has at
least `b-1` vertices inside `J`. Choosing disjoint passage interiors therefore
gives the conservative count

\[
n_R(J)\ge2t+e-3.
\tag{RW5}
\]

The old monotone falling phase covers `J` with total multiplicity length `t-e`.
There are at most two lifted pieces. A monotone edge has length at most two plus
its contribution to `eta`. Count each distinct edge only once, even when it
meets both pieces. The number of such edges is at most the number of contained
vertices plus two. Consequently

\[
n_F(J)\ge(t-e-\eta)/2-2.
\tag{RW6}
\]

The two paths share at most their two arm endpoints. Their union contains at
least

\[
2.5t+0.5e-\eta/2-7\ge2t-\eta/2-7
\]

old torus vertices in `J`. These phases are distinct. The sorted output block
contains exactly `ell+1` torus vertices, so `2t-ell<=8+eta/2`. This proves the
whole-path version with constant branch `4+eta/4`.

## 2. Charging the old trimmed path without an additive shoulder error

Odd reflection gives

\[
R_j+R_{P-j}=2a+P.
\]

Thus `I` and the trimmed interval `I_c=[min R_c,max R_c]` have the same center.
The omitted two endpoint phases are either both inside `I_c`, or one lies on
each side outside it.

If the endpoint drift `R_P-R_0` is nonnegative and those endpoints are outside,
they are the endpoints of `I`. The monotone falling phase misses its interior,
so the interval contains only old rising vertices. Output rising edges can
extend only to these endpoints; removing the first and last output edges removes
them. The retained block lies in `I_c`. If the omitted endpoints are inside,
`I=I_c` already.

If the drift is negative and the endpoints are outside, `R_0` is the whole-path
maximum and `R_P` its minimum. Neither can enlarge a forward excursion. The
whole-path forward excursion is exactly `A_c`, and Section 1 proves RW2.

It remains to consider `J` inside `I_c`. Apply the witness alternative to the
old trimmed path. A forward crossing pays from `A_c` exactly. Otherwise RW5
holds for the trimmed path, with clipped endpoint difference `e_c`.

Each omitted shoulder changes a phase endpoint by at most one. Therefore the
whole-path clipped difference `e` differs from `e_c` by at most two, and RW6
gives

\[
n_F(J)\ge(t-e_c-2-\eta)/2-2.
\]

The trimmed rising vertices and falling vertices are disjoint, so here no
shared-endpoint subtraction is needed. Their union contains at least

\[
2.5t+0.5e_c-\eta/2-6\ge2t-\eta/2-6.
\]

This yields the stronger reset constant `3.5+eta/4`. The uniform constant four
in RW2 therefore covers both cases. If there is no old trimmed interval, the
whole old path has only one edge, its width is at most one, and the same constant
branch suffices.

Internal rising plateaus are allowed throughout: their phase steps equal one.
The extended version also includes endpoint plateaus. The strict-falling
hypothesis needed there follows from a retained falling-core slack `C<p`, since
a zero falling core gradient would contribute `p`, while the minimal falling
shoulders are strictly negative by definition.

## Scope and verification

This is a generic local negative-fold theorem. Its use on the registered orbit
still requires the separate positive-pass extended-core copying statement,
retained-gap sortedness, sufficiently small inherited falling-core cap, and
finite-input transfer. It must not be described as a completed same-input lower
without those steps.

`verify_agent_affine_rank_witness_cone_61.py` checks exact phase selectors,
whole/core endpoint cases, witness alternatives, vertex counts, and both minimal
and extended rising conventions on independent reflected integer affine
profiles with internal and endpoint plateaus. Its audit is
`scratch-agent-affine-rank-witness-cone-audit-61.json`.

The final audit passed 774 profile/convention checks (387 minimal and 387
extended), covering 276,851 output blocks. Of these, 270,992 used the exact old
core forward-witness branch, and 5,859 used the constant reset branch. Reset
cases also check the exact torus-vertex union equality `n_union=ell+1`, the
three-passage count, the falling coverage count, and reflection's endpoint
replacement. The explicit static lattice-plateau family contributes 5,760 reset
blocks, including small gaps where lattice rounding is visible. Seed:
`2026101120`.
