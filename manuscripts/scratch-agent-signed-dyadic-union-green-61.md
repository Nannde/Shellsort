# A signed-cone Green lower for the complete dyadic connector union

2026-10-10. Independent scratch; main text unchanged. This proves a specific
natural multi-band union is expensive. It does not extend to arbitrary
signed cones or arbitrary backbone schedules.

## Schedule and statement

For array size D, execute the decreasing deduplicated union of all legal
gaps in these four families:

\[
 2^j-1,\qquad 3\cdot2^j-1,\qquad 2^j+1,\qquad 2^j.
 \tag{Y1}
\]

Any later finishing suffix may be added. For a power of two q>=256 with
`q^2<=D`, consider its connector target

`g=3q-1`.

**Proposition.** With S the semigroup of every completed gap above g,

\[
 \boxed{\Gamma_g(S;q^2)\ge q^3/2^{21},\qquad
        \max_{\rm inputs}\kappa_g\ge Dq/2^{22}.}
 \tag{Y2}
\]

Choosing the largest power of two q<=sqrt(D) shows the whole family has
worst moves and comparisons Omega(D^(3/2)). This includes *all* previous
larger connectors from (Y1), not just the Hibbard backbone; the proof does
not reuse a witness after ignoring visible earlier gaps.

## The completed prefix's signed cone

Put r=2q. Every earlier gap in (Y1) has the form

\[
 rZ+\epsilon,\qquad Z\ge2,\quad\epsilon\in\{-1,0,1\}.
 \tag{Y3}
\]

For Hibbard gaps the smallest one above g is `4q-1`; for the 3-times-power
family it is `6q-1`; for plus-one powers it is `4q+1`; for plain powers it
is `4q`. Thus the claim includes the entire finite legal prefix. In
particular both source generators `4q-1` and `4q+1` occur and are legal,
since D>=q² and q>=256.

Every semigroup representation x has

\[
 x=rT+e,\qquad |e|\le T/2,
 \tag{Y4}
\]

by summing (Y3). If x<B=q², then

\[
 (2q-1/2)T\le x<q²,
 \qquad T<q²/(2q-1/2)<q.
\]

Consequently |e|<q/2. Its centered quotient T modulo r is unique, because
the remainder e lies strictly inside `(-r/2,r/2)=(-q,q)`. Therefore, an
integer x<B whose own centered remainder has |e|>T/2 is a hole.

The bounded *signed* errors alone are not enough: the proof below checks
the target's particular resonance against the sharper slope 1/2.

## Explicit sources and even target multiples

Since q is a power of two >=256, let the integer `n=q/256`. Use

\[
 G=\{u(4q-1)+v(4q+1):0\le u,v\le n\}.
 \tag{Y5}
\]

The generators have gcd one; u,v ranges are smaller than either generator,
so all source points are distinct. There are `(n+1)^2>=n²` sources. Their
centered representation is

`s=2q[2(u+v)]+(v-u)`.

For every integer `8n<=j<=16n`, add the even target multiple `2j g`:

\[
 \begin{aligned}
 s+2j(3q-1)
 &=2q\,T'+e',\\
 T'&=2(u+v)+3j,\qquad e'=v-u-2j.
 \end{aligned}
 \tag{Y6}
\]

Its signed deficit exceeds the allowable cone width:

\[
 -e'>T'/2
 \iff 2j+u-v>u+v+3j/2
 \iff j>4v.
\]

This always holds because j>=8n and v<=n. Meanwhile

`|e'|<=33n<q`,

so this is genuinely the centered quotient/remainder, not a carry artifact.
The translated point remains within the cutoff:

`s+2j g<=8qn+96qn=104qn<q²`.

Thus every such source and every such j produces a hole above its semigroup
source. The ordered Green pairs are distinct: the source determines s, and
the lag 2j determines j. Hence

\[
 \Gamma_g(S;q²)\ge(n+1)^2(8n+1)
 \ge8(q/256)^3=q^3/2^{21}.
\]

Copies of the reflected principal Green witness in increasing rank-band
blocks are fixed by **every** preceding gap, because their full local
semigroup is S. Larger gaps have no internal block edges, and all cross-block
pairs are in rank order. The actual target cost is at least

`floor(D/q²) Gamma_g(S;q²)>=Dq/2^{22}`,

proving (Y2) on one input. Later connectors cannot erase already paid moves.

## Relation to the cheap two-connector motif

The isolated high-scale motif using `3q-1` and `q+1` can make the subsequent
target q uniformly linear through positive 3q,4q relations. This proposition
does not dispute that q-target upper. It shows that putting such motifs at
every dyadic scale creates an actual expensive connector at a scale
q=Theta(sqrt D), even after all the larger motifs have executed. The signed
row geometry survives those specific larger connectors.

A different connector system may break the slope-1/2 cone or resonate
within it differently. This proof provides no universal signed-cone theorem,
no arbitrary-schedule complexity lower, and no summation across incompatible
dyadic witnesses. Only the one q near sqrt(D) is needed for the family no-go.

Independent actual semigroup dynamic-programming checks used q=256,512,1024,
cutoff B=q², and all prior legal gaps from all four families below B. They
confirmed membership of every explicit source and nonmembership of every
constructed translate: respectively 25,29,33 prior generators and 36,153,825
explicit Green pairs. All passed. These checks test the true truncated
semigroup rather than only the cone inequality; the infinite proof remains
the signed-quotient argument above.
