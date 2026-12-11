# Multiscale digit / quotient anchor: precise composition barriers

Date: 2026-10-10. Agent scratch; does not modify the shared main laboratory.

The remaining positive obligation is an actual legal early prefix of cost
`O(D log D)` whose entire output image has footrule
`O(D (log D)^2/(loglog D)^2)`, followed by the already proved §108 digit
block and dyadic tail. This note does **not** solve that obligation. It proves
three precise statements about a natural proposed compositional mechanism.

Write `L = ceil(log_2 D)` and
`F_D^*(P) = max_{x in Fix(P)} sum_i |x_i-i|`.
The preservation/retraction theorem identifies `Fix(P)` with the output
image of the completed prefix, so all fixed witnesses below are actual
inputs that survive that prefix unchanged.

## 1. A middle-scale polylog-soft flag is already too expensive

The useful new conclusion is stronger than the fixed-constant flag refusal
in Report 75: even allowing a **polylogarithmic** softness loss at every
middle-scale checkpoint still needs superlogarithmically many gaps.

### Lemma 1 (middle-scale quotient-flag obstruction)

Let a decreasing distinct-gap word have, for every integer

    ceil(L/4) <= j <= floor(L/2)-2,

some completed checkpoint with smallest completed gap `q_j` satisfying

    2^j <= q_j < 2^(j+1),
    F_D^*(P_j) <= A D q_j,

where `A >= 1` may depend on `D`. There are absolute constants `c>0,D_0`
such that, if `D >= D_0` and `A <= D^(1/8)`, then the union of completed
prefix gaps has at least

    c L^2 / (log(A+2))^2

members. All the gaps counted in this bound are below `D/2`.
Consequently the whole word has, for **every** input, at least

    c D L^2 / (2 (log(A+2))^2)

standard gapped-insertion key comparisons.

#### Proof

Use the explicit finite-parameter constants in Report 75 / §107:

    M = ceil(pi(A+2)),
    R = ceil(2 pi M)+1,
    Q = 2M+2,
    C_cut = 4M+1.

For each checkpoint with `D >= C_cut q_j`, its proof gives

    |P_j intersect [q_j,Q q_j]| >= log(q_j)/log R.       (1)

These constants are all bounded above by `c_0(A+2)` for an absolute
constant `c_0`. Here `q_j < 2^(L/2-1)` and `2^(L-1)<D<=2^L`.
Thus `C_cut q_j <= c_0(D^(1/8)+2) 2^(L/2-1) < D` for all sufficiently
large `D`, uniformly over the stated range of `A`. The same estimate
shows `Q q_j < D/2`.

The intervals in (1) are contained in

    I_j = [2^j, Q 2^(j+1)].

Set `s = ceil(log_2(2Q))+1`. Select indices from the prescribed range
in one arithmetic progression with spacing `s`, choosing the progression
with the most members. For consecutive selected indices,
`2^(j+s) > Q 2^(j+1)`, so their containing intervals `I_j` are disjoint.
If `J` is the number of available checkpoint indices, this selection
has at least `J/s` members (the progression starting at the first index
already has `ceil(J/s)` members). Here `J>=L/5` for sufficiently large
`D`. Each (1) contributes at least

    (L/4) log 2 / log R

distinct gaps. Since `s=O(log(A+2))` and `log R=O(log(A+2))`, summing
over disjoint intervals proves the claimed lower bound.

Every gap `h<D/2` requires at least `D-h>D/2` key comparisons in
standard gapped insertion: every inserted key is compared with its
predecessor at least once. This applies on every input, so no simultaneous
move witness or sum of incompatible maximizers is used. QED.

### Corollary 1.1 (the intermediate loss has to be enormous)

Suppose the whole word has `O(D L)` comparisons, and the hypotheses of
Lemma 1 hold with a uniform loss `A=A_D`. Then

    log(A_D+2) = Omega(sqrt L),
    A_D >= exp(Omega(sqrt(log D))).

If `A_D>D^(1/8)`, the second conclusion already holds trivially; otherwise
it follows directly from Lemma 1.

In particular, for each fixed exponent `gamma>=0`, an architecture that
certifies at every middle dyadic scale

    F_D^*(P_j) <= C D q_j (log D)^gamma

has comparison cost at least

    Omega(D (log D)^2/(loglog D)^2).

This obstruction only needs checkpoints around `D^(1/4)` through
`D^(1/2)`. It does not rely on what happens at the terminal polylogarithmic
scale, and the §108 relaxed radius does not remove it.

The exact boundary is the intermediate checkpoint assumption. A successful
correlated early prefix may keep much larger `F/(Dq)` at most intermediate
scales and then collapse it only near the final checkpoint. Lemma 1 does
not exclude that possibility, nor does it prove a moves lower bound.

## 2. An explicit full-digit ladder and its exact failure boundary

For `m=2^t`, `t>=1`, define the already proved block

    Q_m = (m+m/2, m+m/4, ..., m+1, m).

Consider the explicit legal candidate

    Q_(m_0) || Q_(m_1) || ... || Q_(m_s),

where every `m_i` is a power of two, `m_0 <= D/3`, and
`m_(i+1) <= m_i/2`. Every block lies in `[m_i,3m_i/2]`; the blocks are
disjoint and the concatenation is strictly decreasing.

Its cumulative closure after block `i` satisfies

    genus <= t_i m_i/2,
    F_D^* <= D t_i m_i/2,                              (2)

because its closure contains `<Q_(m_i)>` and earlier gaps only reduce
holes. This is a perfectly valid composition certificate. If the entry
footrule to block `i` is `E_i`, its moves satisfy

    M_i <= 2(t_i+1) E_i / m_i.                         (3)

Combining (2) and (3), for `i>=1`, gives the safe recursive upper

    M_i <= D (t_i+1)t_(i-1) m_(i-1)/m_i.              (4)

The first block can be paid by the universal footrule bound
`E_0<=D^2/2`. Equations (2)--(4) are upper certificates, not assertions
that these bounds are attained by one input.

### Lemma 2 (full-digit ladder cannot have near-linear total comparisons)

Fix constants `K,C>=1`. If the candidate above has worst total moves at
most `K D L` and its final image satisfies the relaxed §108 requirement

    F_D^* <= C D L^2/(log(L+2))^2,

then, for all sufficiently large `D`, it necessarily has

    Omega_K(L^2/log(L+2))

distinct gaps, and hence

    Omega_K(D L^2/log(L+2))

standard comparisons on every input. Thus it cannot satisfy the intended
`O(D L)` total comparison bound.

#### Proof

The largest first gap is `h_1=3m_0/2`. The reverse-input lower bound of
§103 gives

    h_1 >= D/(2KL+1),
    t_0 >= log_2 D - O_K(log L).                      (5)

The final minimum gap is `m_s`. The length-`m_s` block-reversal fixed
witness of §103 has footrule at least `D m_s/8`; therefore the relaxed
radius forces

    m_s <= 8 C L^2/(log(L+2))^2,
    t_s = O_C(log L).                                (6)

Across a block boundary the consecutive gaps are
`p=m_(i-1)` and `q=3m_i/2`. The adjacent-drop lower bound of §103 gives

    p/q <= max{2,8KL}.

Consequently

    1 <= t_(i-1)-t_i <= B,
    B = ceil(log_2((3/2)max{2,8KL})) = O_K(log L).     (7)

Since every block contributes `t_i+1` distinct gaps, one can restrict
to blocks whose exponent is at least `t_0/2`. To descend from `t_0`
to below `t_0/2`, (7) requires at least `t_0/(2B)-1` such blocks.
Each has at least `t_0/2` gaps. From (5)--(6), this portion is reached
for large `D`, so the count is `Omega_K(L^2/log L)`.

Every candidate gap is at most `3m_0/2<=D/2`; therefore each costs at
least `D/2` key comparisons on every input. QED.

This proof has two independent pressures: skipping scales too fast already
violates the **moves** budget, while filling the resulting scale ladder
with full digit blocks violates the **comparison** budget. It does not
claim that all digit-inspired correlated schedules fail: an incomplete,
nonuniform block that reuses old constraints is outside this lemma.

The unit-step example `m_i=2^(t_0-i)` explicitly has

    sum_i |Q_(m_i)| = Theta(L^2)

if it spans from a linear top scale down to a polylogarithmic one. Its
comparison overhead alone is `Theta(D L^2)`. The safe recurrence (4)
gives a weaker `O(D L^3)` move upper bound; that upper is not offered
as a sharp worst-case estimate.

## 3. Pure quotient anchors leave a missing cross-residue variable

A second exact failure boundary concerns lifting a good anchor on each
quotient chain while postponing all cross-residue coupling.

### Lemma 3 (exact two-channel quotient counterexample)

Let `D=2N`. Define

    x_(2k)   = k,
    x_(2k+1) = N+k,        0<=k<N.

This permutation is fixed by **every positive even gap**, including a
complete quotient gap-1 pass on each parity chain, but its footrule is

    F(x) = N(N-1) = D^2/4-D/2.

Thus local quotient displacement can be exactly zero while global
footrule is quadratic. No composition lemma depending only on the
within-chain footrules can establish the required global anchor.

#### Proof

Both parity chains are increasing, hence all their subsequences at even
gaps are increasing. The even-position contribution is
`sum_k |2k-k| = N(N-1)/2`; the odd-position contribution is
`sum_k |2k+1-(N+k)| = sum_k(N-1-k)=N(N-1)/2`. QED.

Executing gap `1` next would require exactly

    N(N-1)/2

moves: each high value at odd position `2k+1` precedes `N-1-k` later
low values. So the missing cross-residue field has an actual cost, not
merely a bad norm estimate.

An early high-scale nonmultiple gap can break this pure-gcd protection;
Lemma 3 does not prohibit it. However §85's alternating-score theorem
shows why one cannot replace the missing field by a single old high-scale
anchor either: gaps `p>2b` and all earlier multiples of `2t` fix the same
score permutation, while a new gap `t` sees

    kappa_t = bD/(2t)-b^2/(2t)+b/2.

For `D>=2b`, this is at least `Db/(4t)`. Therefore a reusable quotient
interface must control a cross-residue height / rank-allocation field at
the descendant scale. Merely proving that quotient chains themselves
have been softened does not control that field.

## 3a. The relaxed terminal radius changes the local-width gate

The §107 growing-width statement was derived for the stronger `F<=CDL`
entry condition. It must not be copied unchanged onto §108's relaxed entry.
Let `R_*=L^2/(log(L+2))^2`, let `p` be the early prefix minimum gap, and
suppose `F_D^*(P)<=C D R_*`. Set `A=C R_*/p` and form the Report 75
constants `M,R,Q` as in Lemma 1. The same finite Dirichlet argument gives

    |P intersect [p,Qp]| >= log p/log R,               (8)

as soon as `D>=(4M+1)p`. Here

    (4M+1)p <= 4 pi C R_*+(8 pi+5)p.

The fixed length-`p` reversal gives `p<=8C R_*`; thus the cutoff in (8)
is automatically valid for large `D`.

If `p=Theta(R_*)`, then `A=Theta(1)`, so `Q=O(1)` and (8) demands
`Omega(log L)` near-terminal gaps in a fixed-factor band. This is a
real concentrated block requirement and is affordable in the pass budget.

If instead `p=Theta(m)=Theta(L/log L)`, which is still compatible with
legal stitching above `3m/2`, then `A=Theta(L/log L)`. Formula (8) only
forces a constant number of gaps in a factor-`O(L/log L)` window. The
old §107 growing fixed-band lower therefore does **not** transfer to this
end of the relaxed-entry range. This loss is a limitation of this
Dirichlet certificate, not evidence that such a thin prefix actually
achieves the required radius or moves budget.
## 4. What remains viable after these lemmas

The single final §108 relaxed anchor remains open. The results above
rule out two specific forms of compositional proof:

1. a full dyadic flag with polynomial-in-log softness at every middle
   scale (Lemma 1);
2. rebuilding complete binary-digit blocks at successive scales while
   respecting the actual moves budget (Lemma 2).

They also identify the missing state variable for pure quotient lifting
(Lemma 3): global allocation of rank mass among residue channels.

A surviving candidate would need a nonuniform, correlated prefix in which
intermediate `F/(Dq)` can be as large as `exp(Omega(sqrt(log D)))` on some
middle scales, while cheap historical constraints store enough information
to collapse the rank-allocation field near the final radius
`L^2/(log L)^2`. Nothing here supplies that collapse. In particular,
there is no justified implication from short additive relations, low local
quotient error, or a large-gap anchor alone to the required terminal
footrule bound.


