# A local affine-wedge Green obstruction beyond the Hibbard backbone

2026-10-10. Independent continuation. Main text unchanged. This is a
conditional local lemma for a class of backbones, not a universal
arbitrary-schedule lower or an amortized dependency theorem.

## A local hypothesis that does not mention Hibbard powers

Fix positive integers C,kappa with `kappa<=2C`. Let r be sufficiently large
relative to these fixed constants, and consider a next target

`r/2<=q<r`.

Put

\[
 n=\lfloor r/(4096C^2)\rfloor,\quad
 R=\lfloor r/(128C)\rfloor,\quad
 B=\lfloor r^2/(32C)\rfloor\le D.
 \tag{W1}
\]

Suppose the completed prefix contains gaps r and `2r+kappa`, and every
prefix gap g below B has an integer representation

\[
 g=rZ_g+\epsilon_g,\qquad Z_g\ge1,
 \quad0\le\epsilon_g\le C Z_g.
 \tag{W2}
\]

There is no restriction on the number of such generators or the coefficients
Z_g, and generators at least B are unrestricted. Positive sums of (W2)
remain in the same one-sided cone. Pure Hibbard prefixes are the special
case `C=kappa=1`, `g=2^j(r+1)-1=2^j r+(2^j-1)`.

**Lemma (uniform affine-wedge target obstruction).** Under these hypotheses,
the prefix semigroup S satisfies

\[
 \Gamma_q(S;B)\ge n^2R/3=\Omega_{C,\kappa}(r^3),
 \qquad
 \max_{\rm inputs}\kappa_q\ge\Omega_{C,\kappa}(Dq).
 \tag{W3}
\]

The maximum is reached by a same-input protected Green construction. No
claim is made that every input pays the lower.

## Proof

Every semigroup point x<B has a representation

`x=rZ+epsilon`, `0<=epsilon<=CZ`,

because generators at least B cannot participate. Since x>=rZ,
`Z<r/(32C)` and `epsilon<r/32`. In particular its ordinary residue modulo r
is epsilon and its quotient is Z. Hence every such point satisfies

`residue(x)<=C floor(x/r)`.

Use the sources

\[
 G=\{u r+v(2r+\kappa):0\le u,v\le n\}.
 \tag{W4}
\]

They are semigroup points with quotient `u+2v<=3n` and residue `kappa v<=kappa n`.
They are distinct: equality between two representations implies r divides
`kappa(v-v')`; but `|v-v'|<=n<r/gcd(r,kappa)` for large r. Therefore
`|G|=(n+1)^2>=n^2`.

Write `d=r-q`, so `1<=d<=r/2`. For multiplier `1<=k<=R`, put
`eta_k=kd mod r`. Whenever

\[
 \kappa n+1\le\eta_k\le r-C(3n+R)-1,
 \tag{W5}
\]

a source s has translated residue `r+kappa v-eta_k`, exceeding
`C(3n+R)`, whereas its translated quotient is at most `3n+R-1`. Thus the
translate is outside the cone and is a hole. It remains below B since

`s+kq<=3nr+kappa n+Rr<B`

for sufficiently large r, by (W1).

The complement of (W5) is one circular arc. Choose its safe width

`W=kappa n+C(3n+R)+2`.

The parameters give `W<r/4` and `W<=1.2 C R` for sufficiently large r.
For `d>4C`, set `a=ceil(W/d)`. Then `a<=0.3R+1<R/3` for sufficiently
large r, while `delta=ad` lies between W and W+d, hence between W and r-W.
The bad circular arc and its translate by delta are disjoint. Consequently
for each `1<=k<=R-a`, at least one of k and k+a is good. Each good index is
counted in at most two such pairs, so there are at least
`(R-a)/2>=R/3` good multipliers.

For `1<=d<=4C`, there is no wrap: `kd<=4CR<=r/32`. Every
`k>=ceil(R/2)` has `kd>=R/2>kappa n` and
`kd<r-C(3n+R)`, so at least R/2 multipliers satisfy (W5). Here we use
`kappa<=2C`, giving `kappa n/R<=1/16+o(1)`.

At least R/3 multipliers therefore work for every source. Distinct (s,k)
give distinct Green pairs `(s+kq,s)`, proving the first part of (W3).
Copy the standard principal Green witness into increasing rank-band blocks
of length B. Every earlier generator below B is already incorporated in S;
every earlier gap at least B has no internal block edge and its cross-block
comparisons are sorted. Thus all earlier passes leave the one input fixed,
and target q costs at least

`floor(D/B) Gamma_q(S;B)>=D Gamma_q(S;B)/(2B)=Omega(D r)`.

Since `r/2<=q<r`, this proves the second part of (W3).

## What the lemma says about a dependency edge

If a proposed near-linear word retains the local source gaps r and
`2r+kappa`, and q is larger than the permitted O(log D) scale with B<=D,
then not all its earlier short gaps can satisfy (W2). It needs an earlier
gap g<B that breaks this residue cone, or it needs a different local
backbone that does not supply the source pair. This is a genuine necessary
departure from a whole class of bounded one-sided rounding backbones, not
only from Hibbard powers.

It does not imply a multi-layer tree lower. The same earlier cone-breaking
gap may be visible to many descendant q targets, and could be reused. No
bound on that reuse or on its actual cost is established. In particular,
assigning one “parent connector” to every obstructed target does not permit
summing their separate Green witness costs.

## An explicit escape at the target, with earlier cost retained

To demonstrate the limitation, for sufficiently large q use the descending
prefix/target word

`(3q, 2q+3, 2q, q+1, q)`

with `3q<D`, and append 1 if a full sorting word is desired. Before target q
it contains r=q+1 and `2r+1=2q+3`, so the Green source pair exists. But the
gap `2q=2r-2` breaks (W2) for every fixed C when q is large: its quotient is
1 and its positive residue is `r-2`, far above C. The gap 3q similarly lies
outside that cone.

By the already proved `2q,3q` arithmetic cycle bound, target q costs at most
D/2 moves for every input. Thus a cone-breaking connector can *actually*
repair this target, not merely be visible to its old witness.

This is not a cheap schedule. The reverse input pays at least

`D^2/(6q)-D/2`

moves already at the first gap 3q by chain capacity. For D>=q^2 and
sufficiently large q this is Omega(Dq). The escape transfers possible
expense earlier; it supplies no near-linear full schedule and no universal
proof that such transfers must remain costly under richer prior history.

The valid advance is therefore the local cone lemma (W3), plus a precise
escape example. An arbitrary-backbone potential budget would still need
to handle signed/multiple residue cones, connector reuse, and same-input
correlation across its proposed dependency graph.

An inline exact-integer diagnostic used C=1,2,4, kappa=1 or 2C, and
`r=4096 C^2*32`. For ten boundary step sizes per parameter pair, it checked
the good phase count and 1,117,503 source-shift inequalities
`x mod r>C floor(x/r)`, all passed. This supports the endpoint algebra;
the general cone and cyclic-arc argument above is the proof.
