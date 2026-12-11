# Reachable history inventory can exceed exact final inversions by Theta(log D)

2026-10-10. This note addresses the §115 pointwise compression question. No
shared main text is edited. The sharper commutative counting step below was
suggested by the sibling retree agent and independently checked here.

For a reachable completed-prefix state `(pi,P)`, define

\[
 K(\pi,P)=\max_{\sigma\in\operatorname{Lin}(P)}
               \operatorname{Inv}(\pi,\sigma).
\]

This is exactly the maximum possible final gap-1 moves among assignments
consistent with that state's observed comparison history. The assignments
reproduce the entire adaptive trace; all such assignments are therefore
reachable with the same output state. It is not necessary to enumerate
linear extensions to prove the separation below.

**Theorem.** There is an infinite family of standard Shellsort prefixes `Q`
with `|Q|=Theta(log D)`, and actual states obtained by running these prefixes
on globally sorted inputs, such that

\[
 \Psi(\pi,P)=(1-o(1))\binom D2,\qquad
 K(\pi,P)=\Theta\left(\frac{D^2}{\log D}\right),
 \qquad\frac{\Psi(\pi,P)}{K(\pi,P)}=\Theta(\log D).
 \tag{G1}
\]

In particular, no universal constant `C` gives `Psi<=C K` for all reachable
completed-prefix states; `C=2` is already impossible.

## Construction and arithmetic inventory

Use the spectral expander gaps from main §84. For all sufficiently large odd
primes `m`, take `B subset {1,...,m-1}`, `d=ceil(128 ln m)`, satisfying

\[
 \frac1d\sum_{a\in B}\sin^2\frac{\pi r(m+a)}{3m}\ge\frac18
 \qquad(1\le r<3m).
 \tag{G2}
\]

Let `Q` be the distinct gaps in

\[
 \{m+a,\ 2m-a:a\in B\}
 \tag{G3}
\]

in descending order. Its number of gaps `k` is at most `2d`. No no-short-
relation hypothesis from §84 is needed: the proof uses only (G2), the fact
all gaps exceed `m`, and the complementary identity
`(m+a)+(2m-a)=3m`. Set

\[
 R=\left\lfloor\frac{\ln m}{64}\right\rfloor,
 \qquad D=2mR,\qquad S=\langle Q\rangle.
 \tag{G4}
\]

For `ln m>=128`, we have `R>=ln m/128` and `k<=258 ln m`, so
`k/(2R)<=16512`. Every element of `S` below `D` is represented by fewer than
`2R` generators, since all generators exceed `m`. The number of possible
nonnegative multiplicity vectors with total at most `2R` is

\[
 \begin{aligned}
 |S\cap[0,D)|
 &\le\binom{k+2R}{2R}
 \le\left[e\left(1+\frac{k}{2R}\right)\right]^{2R}\\
 &\le[e\cdot16513]^{2R}
 <e^{22R}\le m^{11/32}<\sqrt m.
 \end{aligned}
 \tag{G5}
\]

The strict numerical step uses `1+ln(16513)<11`. Counting multiplicity
vectors can overcount semigroup elements, which is harmless for this upper.
No assumption of distinct representations or modular independence enters.

Run `Q` on the globally sorted input. By §115 (or the direct adjacent-gap
history calculation), `pi=(0,...,D-1)` and `P` is exactly the semigroup
position poset. Thus

\[
 \begin{aligned}
 \Psi(\pi,P)
 &=W_D(S)\\
 &\ge\binom D2-D\sqrt m
 =(1-o(1))\binom D2.
 \end{aligned}
 \tag{G6}
\]

All prefix moves for this actual witness are zero. Its large remaining
inventory is uncertainty about compatible alternate assignments, not a
claim that the sorted witness itself later pays any moves.

## Uniform compatible-extension inversion upper

Every extension of `P` assigns a permutation `x` that is fixed by every gap
in `Q`. Conversely, every such fixed permutation assigns an extension.
Therefore `K(pi,P)` is the maximum ordinary inversion count over this common
fixed image. The spectral bound from §84 applies to **all** these extensions,
not merely to the globally sorted assignment used to reach the state:

\[
 \mathcal F(x):=\sum_i|x_i-i|
 \le3(1+\sqrt2)m(D-1).
 \tag{G7}
\]

For clarity, its threshold/height proof uses no absent-relations hypothesis.
Put `q=3m in S`. For a low-rank threshold ideal, write `ell_r` for the number
of occupied positions in residue `r mod q`. Each residue consists of its
initial segment because the word is `q`-sorted. Both complementary gaps in
(G3) imply `|ell_{r+m+a}-ell_r|<=1`, with indices modulo `q`. For the finite-
boundary detail, set `g=m+a`, `r'=(r+g) mod q`, and
`delta=floor((r+g)/q)`. Ideal closure for gap `g` gives
`ell_r'<=ell_r+delta`; closure for the complementary gap `q-g` gives
`ell_r<=ell_r'+1-delta`. Thus
`-(1-delta)<=ell_r'-ell_r<=delta`, proving the claimed absolute bound even
for finite arrays with partially filled last residue chains.

The Fourier spectral inequality (G2) gives

\[
 \sum_{r<q}(\ell_r-\bar\ell)^2\le2q,
 \qquad\sum_{r<q}|\ell_r-\bar\ell|\le\sqrt2q.
 \tag{G8}
\]

The ordinary initial segment of the same total weight has residue heights
each within 1 of `bar ell`. Its Hamming distance from the threshold ideal
is therefore at most `(1+sqrt2)q`. Summing these Hamming distances over all
`D-1` rank thresholds is exactly the footrule, proving (G7).

The conservative general charging inequality from §71,
`Inv(x)<=2 F(x)`, now yields

\[
 K(\pi,P)\le6(1+\sqrt2)m(D-1).
 \tag{G9}
\]

The classical sharper `Inv<=F` could improve the constant, but is not needed
for the conclusion and is not used here.

## Matching order of magnitude, with an explicit extension

Partition the positions into `2R` consecutive blocks of length `m`. In each
block reverse its consecutive ranks, while ordering the rank intervals of
the blocks increasingly. Every gap in `Q` exceeds `m`, so no constrained
position pair is within one block; every constrained pair joins different
blocks and is in correct rank order. This is a compatible extension of `P`.
It has exactly

\[
 2R\binom m2=\frac{D(m-1)}2
 \tag{G10}
\]

ordinary inversions. Hence `K=Theta(Dm)`. Combining (G6), (G9), and (G10),

\[
 \frac{R}{6(1+\sqrt2)}(1-o(1))
 \le\frac{\Psi}{K}
 \le\frac{D-1}{m-1}=2R+o(R).
 \tag{G11}
\]

Since `R=Theta(ln m)` and `ln D=ln m+O(ln ln m)`, (G11) proves (G1).
The expander prefix has at most `2ceil(128 ln m)=O(log D)` gaps. It also has
`Omega(log D)` distinct gaps: the subset `{m+a:a in B}` alone has `d` gaps.

## What this resolves and what it leaves open

This is a true completed-prefix, empty-initial-knowledge, standard-insertion
history family. It rules out universal constant approximation of exact final
gap-1 cost by the scalar history inventory. Its source is simultaneous order
compatibility: almost all individual pairs remain reversible, but one
extension cannot jointly reverse more than `O(Dm)` pairs.

For §115, this means a `J_D(Q)=max(M_Q+Psi_Q)` certificate can be much stronger
than independently maximizing its two summands, yet still overestimate a
compatible suffix's true cost by a logarithmic factor at individual states.
Replacing `Psi` by a structure-aware polynomial certificate can matter.
The theorem does not solve the optimal schedule problem: the prefix's worst-
case moves have not been made cheap here, and no bound for every general
history state sharper than the trivial `Psi<=binom(D,2)` is proved. The
possibility of a universal logarithmic (or other growing-factor) bound
`Psi/K` for reachable states remains open in this note.

Verification is by size-independent proof. The expander existence is the
already established spectral assertion (84.8); no new solver claim or exact
exponential DP value is used. (G5), (G10), and all asymptotic substitutions
are elementary independent checks. Very large asymptotic `m` is required
by these deliberately loose constants, so small finite searches need not
display the divergence.
