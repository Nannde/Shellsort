# Atomic pass plus a structured height terminal: a finite transition relaxation

2026-10-10. This note gives a strict transition lemma linking §106 atomic
choices to the height-moment SDP. Main text is unchanged. It does not claim
a cheap early anchor or an asymptotic construction.

## Setup and shared choices

Take a reachable prepass state `(pi,P)`, completed prefix semigroup `S`, and
next gap `h`. Let `S^+=<S,h>`. Choose `1<=q<=D` in `S^+`, and any additional
postpass arithmetic gaps used for valid height-difference constraints.
Write `C` for the physical gap-h residue chains. Assume every such chain
has length at most a fixed `L`.

Use the atomic local order choices `sigma` and variables `x_{C,sigma}` from
§106, with chain normalizations and any finite valid family of its directed
cycle cuts. A local choice inconsistent with `P` inside `C` can be deleted.
All fixed/variable arc rules, including directed 2-cycles, are unchanged.
The next pass reward is counted exactly once:

\[
 w(x)=\sum_{C,\sigma}w(C,\sigma)x_{C,\sigma}.
 \tag{T1}
\]

For each threshold `1<=t<D`, expand the local state to

\[
 a=(\sigma,k),\qquad 0\le k\le|C|.
\]

Its meaning is that the low-rank ideal consists of the first `k` tokens in
the increasing order `sigma`. Introduce nonnegative `z^t_{C,a}` satisfying

\[
 \sum_k z^t_{C,(\sigma,k)}=x_{C,\sigma}.
 \tag{T2}
\]

Thus all thresholds share the **same** atomic-order choice marginal `x`.
They do not independently choose different next-pass routings.
For each unordered pair of chains introduce nonnegative joint laws
`y^t_{CE,ab}` with marginals `z^t_C,z^t_E`. These are local-consistency
constraints; a global distribution over all chains is not assumed.

## Explicit compatibility constraints

For each local state, token membership in the low ideal is the indicator
`m_u(a)=1` exactly when `u` occurs among the first `k` tokens of `sigma`.
If a fixed history arc `u -> v` has `m_u=0,m_v=1`, that joint local state
is forbidden: delete a `z` entry if both tokens are in one chain, or set a
`y` entry to zero if they lie in different chains. This enforces every
known downclosure constraint using only unary or pair factors.

The **postpass physical** occupancy at the `j`th position in chain `C` is

\[
 b_i(a)=\mathbf1\{j<k\}.
 \tag{T3}
\]

Although the token name there depends on `sigma`, whether it is below the
threshold depends only on `k`. This removes the apparent ambiguity of
postpass residue labels.

For every `i<j` with `j-i in S^+`, forbid joint states with `b_i=0,b_j=1`.
If both positions are in one h-chain this is a unary deletion; otherwise
it is a `y=0` constraint for their two chains. These constraints are valid
because complete-pass preservation makes every `S^+`-difference physical
pair sorted. In particular they enforce pairwise postpass q-chain-prefix
shape. One can use a selected subset for a weaker but valid relaxation.

## Moments derived from chain factors, not free poststate moments

For each q-residue `r` and h-chain `C`, define the integer feature

\[
 f_{rC}(a)=\#\{i\in C:i\equiv r\pmod q,\ b_i(a)=1\}.
 \tag{T4}
\]

This counts that chain's contribution to the postpass q-height. Define

\[
 \begin{aligned}
 \mu^t_r&=\sum_{C,a}f_{rC}(a)z^t_{C,a},\\
 H^t_{rs}&=\sum_{C,a}f_{rC}(a)f_{sC}(a)z^t_{C,a}\\
 &\quad+\sum_{C<E}\sum_{a,b}
  \bigl[f_{rC}(a)f_{sE}(b)+f_{rE}(b)f_{sC}(a)\bigr]y^t_{CE,ab}.
 \end{aligned}
 \tag{T5}
\]

Impose

\[
 M^t=\begin{pmatrix}1&(\mu^t)^T\\\mu^t&H^t\end{pmatrix}\succeq0,
 \qquad\sum_r\mu^t_r=t,
 \qquad\sum_{r,s}H^t_{rs}=t^2.
 \tag{T6}
\]

The first total condition is also `sum_C E[k_C]=t`. The second is not
redundant under pairwise consistency: it fixes the second moment of the
total and eliminates spurious positive total-height variance.

Introduce unary height laws `p^t_{r,j}`, `0<=j<=N^q_r`, with normalization,
mean `mu^t_r`, and second moment `H^t_rr`, exactly as in the standalone
height-moment SDP. Add all selected **valid** postpass arithmetic quadratic
height constraints, such as complementary-gap edge budgets.

Finally put

\[
 T_t(p)=\sum_{r,j}p^t_{r,j}|j-a_{t,r}|,
 \qquad\mathcal U_h=
 \max\left[w(x)+2\sum_{t=1}^{D-1}T_t(p)\right]
 \tag{T7}
\]

over this LP/SDP. The factor 2 uses the established conservative inversion/
footrule charging bound. All entries and features are finite and explicit.

**Transition lemma.** From the given prepass state, for every compatible
assignment and every future gap suffix,

\[
 \boxed{M_{\rm next}+M_{\rm suffix}\le\mathcal U_h.}
 \tag{T8}
\]

**Proof.** Fix the actual assignment. Use its atomic `sigma` choices, and
for each threshold its actual integer `k_C`. Embed all `x,z,y` as point
masses at those choices. Every fixed history and postpass physical ideal
constraint holds. Equations (T5) are exactly the expansion of
`ell_r=sum_C f_rC`; hence `M=(1,ell)(1,ell)^T`, with total `sum ell=t`,
is feasible in (T6). Choose point-mass unary height laws at `ell_r`.

The next-pass reward is (T1). For the poststate, every compatible extension
is included by the same point-mass construction, with the same fixed atomic
choices for that actual poststate. Its footrule is the sum of its threshold
Hamming distances (T_t). Therefore (T7) dominates next reward plus twice
the maximum poststate footrule; this dominates next reward plus exact
poststate `K`, and `K` pays any future swap suffix. Alternatively, for the
actual assignment the suffix costs at most its postpass ordinary inversion
count, itself at most twice that assignment's footrule. Either argument
proves (T8). No global convex-hull oracle is invoked.

The relaxation lacks nesting of thresholds and may admit inconsistent
fractional pair factors. These only enlarge the objective. Keeping one
shared `x` and deriving `H` from pair factors are concrete nontrivial
couplings beyond an independent terminal bound: arbitrary poststate moments
cannot be selected without respecting their pairwise atomic-origin equations.

## Analytic spectral envelope and limits

For any feasible point, the standalone centered PSD argument still applies.
If the chosen postpass height graph has weighted budget `B_t` and spectral
gap `gamma`, then

\[
 T_t\le\sum_r|a_{t,r}-t/q|+\sqrt{qB_t/\gamma}.
 \tag{T9}
\]

This gives an analytic certificate without solving the SDP. Constant
budgets can of course be inserted to obtain a coarse `max reward + terminal`
bound. To exploit cost/terminal correlation one must use (T5), or derive
choice-dependent valid budgets that constrain the same `z,y` variables;
the mere existence of (T7) does not prove such an improvement.

There are at most `L!(L+1)` local expanded states per h-chain. Across
thresholds, a full chain-pair formulation uses
`O(D h^2 [L!(L+1)]^2)` factor variables plus polynomially many moment and
constraint entries. It is polynomial in `D` for fixed `L`. It does not
expand exponentially in the number of chains or list full suffix routings.

The degree tradeoff is material. The simple choice `q=h` gives postpass
heights exactly `k_C`, making (T5) particularly transparent. But bounded
chain length forces `h=Omega(D/L)`, so such a q-terminal can be huge. A useful
small q may already lie in `S^+` and still be used in the general formulation;
bounded L alone supplies no spectral gap or cheap terminal. Once h-chains
are long, factorial local order choices return. This lemma supplies a
composable finite interface, not a near-linear anchor or completed solution.
