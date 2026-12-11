# Sparse unit-increment threshold couplings detect the D10 Hall violation

2026-10-10. Independent note; shared main text unchanged. This provides
polynomial projected constraints, not a claim that full height-state
transport is polynomial for growing chain count.

## Subset-height scalar transport criterion

Let `ell^t` be the physical chain-cutoff vector of the lowest t tokens for
one common compatible total order, after a fixed atomic routing. Adjacent
thresholds satisfy

`ell^{t+1}=ell^t+e_r`

for exactly one chain r. For any selected subset J of chains, let
`H_J^t=sum_{r in J}ell_r^t`. Then its increment is 0 or 1.

**Lemma A.** For two integer marginal laws X,Y, there exists a coupling with
`0<=Y-X<=1` almost surely if and only if, for every integer a,

\[
 \boxed{\Pr(X\ge a)\le\Pr(Y\ge a)\le\Pr(X\ge a-1).}
 \tag{U1}
\]

Necessity follows from X<=Y<=X+1. For sufficiency use the common quantile
coupling: the first stochastic order gives `Q_X(u)<=Q_Y(u)`, and the second
gives `Q_Y(u)<=Q_X(u)+1`, for all quantiles except harmless endpoint sets.
Thus (U1) exactly certifies scalar unit-increment transport, with no global
height-state enumeration.

Apply (U1) to every selected J and adjacent thresholds. All inequalities
are linear in the available subset-height marginal probabilities.
For singleton J, there are `O(D sum_r(N_r+1))=O(D(D+h))` inequalities across
thresholds. For chain pairs, their total-height laws can be obtained from
existing pair factors; only polynomially many possible totals occur.
Enumerating *all* subsets J is exponential and is not proposed.

These projected transports need not come from one common full-height
transport. Lemma A gives sufficiency only for each individual scalar
projection, not simultaneous sufficiency for all projections or histories.

## The given Hall deficit is caught by a singleton cut

In `scratch-agent-combined-nesting-gap-D10-61.json`, the first two height
laws supplied by the parent are

\[
 \begin{array}{c|cc}
 t=1 &(0,0,1):3/5 &(0,1,0):2/5\\
 t=2 &(0,0,2):2/5 &(0,1,1):1/5\\
     &(0,2,0):1/5 &(2,0,0):1/5.
 \end{array}
\]

The first chain has height zero almost surely at threshold 1, but height
2 with probability 1/5 at threshold 2. Its inequality (U1) with a=2 says

`Pr(ell_0^2>=2)<=Pr(ell_0^1>=1)`,

or `1/5<=0`, a strict violation. Equivalently, for J consisting of the
other two chains, `H_J^1=1` almost surely but `H_J^2=0` with probability
1/5; the lower stochastic inequality with a=1 fails.

Thus the first displayed Hall obstruction does not require full height
transport to detect. Expected singleton nesting only asserts increasing
means/tails at matching thresholds; it does not prohibit jumping two cutoff
levels at once. The lagged upper tail in (U1) is the missing sparse constraint.
Adding it removes this particular supplied fractional solution. It is not
claimed, without reoptimization, that it closes the entire objective gap
52 versus 51.

## Exact two-token projected transport

Another sparse option uses rank-cut membership of two tokens or two fixed
postpass physical positions. For one common order, write binary membership
states `(A_t,B_t)` and `(A_{t+1},B_{t+1})`. Allowed transitions are stays,
`00->01`, `00->10`, `01->11`, and `10->11`; `00->11` is forbidden because
only one new element enters a threshold.

Let p and q be their four-state laws at the earlier and later thresholds.

**Lemma B.** These pair laws admit an allowed coupling if and only if:

\[
 \begin{gathered}
 p_{11}\le q_{11},\quad q_{00}\le p_{00},\\
 p_{10}+p_{11}\le q_{10}+q_{11},\quad
 p_{01}+p_{11}\le q_{01}+q_{11},\\
 \boxed{p_{00}+q_{11}\le1.}
 \end{gathered}
 \tag{U2}
\]

All are necessary: both-low and both-high event nesting, singleton nesting,
and the prohibition on no element low before but both low afterwards.
For sufficiency use the finite bipartite transportation Hall criterion.
The only nontrivial earlier-state subsets are `{11}`, `{01,11}`, `{10,11}`,
`{01,10,11}`, and `{00}`; their Hall inequalities are exactly (U2).
Every other earlier subset either has all four later states as neighbors,
or its inequality is implied by one of these (for example `{01}` is weaker
than `{01,11}`). Hence a coupling exists.

The last inequality can be written in membership-moment form as

\[
 \boxed{\Pr(A_{t+1}\wedge B_{t+1})
 \le\Pr(A_t\vee B_t)
 =\Pr(A_t)+\Pr(B_t)-\Pr(A_t\wedge B_t).}
 \tag{U3}
\]

This is the precise “both-low next versus either-low now” inequality. Its
equivalent both-high form is not an additional independent constraint.
Merely adding same-threshold both-low or both-high moments without the
cross-threshold inequality is insufficient.

For the D10 example, choose the first two postpass positions in chain 0,
physical positions 0 and 3. Their membership is `00` almost surely at t=1,
and `11` with probability 1/5 at t=2. Constraint (U2) gives `1+1/5<=1`,
again ruling out the supplied pseudo-solution. In a chain-prefix setting
(U3) for consecutive positions is exactly the singleton-height lagged-tail
cut at the corresponding level.

There are only O(D²) selected token/physical pairs and O(D) threshold
transitions if all pairs are used; each projected transport has four states.
Pair membership laws must be linked to the same existing atomic/cut factors.
They cannot be freely assigned to make these inequalities vacuous. This
is a polynomial constraint family when those factors are already available,
but it is not a complete global linear-extension or multi-chain coupling
description.

## Scope

These lemmas add exact projected unit-increment conditions with small
certificates. They separate monotone expected membership from one-element
rank growth, and detect the supplied rational Hall defect. They do not
assert that every bad full-height law has such a unary or pair violation,
that the full transition problem becomes polynomial, or that a new
near-linear Shellsort construction follows.

An inline exact-integer check enumerated all four-state laws with masses in
fifths, comparing all 15 bipartite Hall subset inequalities against (U2).
The same 3,136 law pairs checked (U1) against explicit common-quantile
couplings on supports 0,...,3. Both equivalences passed in every case.
These diagnostics supplement the general proofs and do not certify a
reoptimized D10 objective.
