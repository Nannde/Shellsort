# Slowly growing cosets are compatible with the weighted spectral conditions

Independent retree_61 note, 2026-10-11. This extends the probability interface in `scratch-agent-weighted-band-spectral-upper-61.md`. It shows that the registered weighted spectral **conditions** do not exclude a slowly growing common coset modulus. It does not identify the lexicographically first unconstrained tuple with such a tuple, and does not prove an actual full-band or full-word lower.

## Local old-window theorem

Fix a sufficiently large dyadic anchor `m`; put `L=ln m`, `t=2 sqrt(ln L)`, `delta=e^{-t}`, `b=floor(t/(4 ln 2))`. In each old band `[2^k m,2^{k+1}m)`, `0<=k<=b`, take the registered number

\[
r_k=\left\lceil\max(128,16\ln(2^{k+1}m)/\ln\ln(2^{k+1}m))\right\rceil
\ge16L/\ln L
\]

of independent central-window jitter draws. In band `k`, constrain every draw to `g=1 mod d_k`, where the `d_k` are powers of two dividing `m`, and

\[
4\le d_k\le D\le e^{t/8}.
\tag{CS1}
\]

All central windows contain many allowed points, because their lengths are of order `2^k m/r_k`. The window and full-band hypotheses used below hold uniformly for sufficiently large `m`.

Set `E_k(u)=r_k^{-1} sum_g sin^2(pi u g/m)`, and retain the registered weights

\[
w_k=\frac{2^{-k}}{(k+1)^2Z_b},\quad
Z_b=\sum_{k=0}^b\frac{2^{-k}}{(k+1)^2}\in[1,2],\quad
\lambda_w=2\min_{1\le u<m}\sum_kw_kE_k(u).
\]

Then

\[
\Pr\{\lambda_w<2\delta\}
\le2D e^{t/4-r_0/32}+m^{1-2/\ln2}.
\tag{CS2}
\]

The bound is summable over dyadic anchors under (CS1), and has the same asymptotic form as the unconstrained weighted theorem.

### Proof: quotient character periods

Let a nonzero character `u` have order `T=m/gcd(u,m)`; `T` is a power of two. Failure at this character implies, for every `k`,

\[
E_k(u)<\delta/w_k\le e^{-t/2},
\tag{CS3}
\]

using exactly the registered inequality `ln 2+2 ln(b+1)<=t/4` for `t>=64`. In particular `E_0(u)<2delta<1/8`.

If `T|d_k`, every allowed draw gives the same character phase as `g=1`, and the reduced character numerator is odd. Hence

\[
\sin^2(\pi u g/m)\ge\sin^2(\pi/T)\ge4/T^2\ge4/D^2.
\tag{CS4}
\]

This exceeds both `e^{-t/2}` and `2delta` under (CS1). Thus a band where `T|d_k` cannot obey (CS3). This deterministic lower is the reason a slowly growing coset is permitted; a character of order `d_k` is weak but is still much stronger than the required exponentially small threshold.

If `T>d_k`, write `g=d_k j+1`. Its character values run through a shifted uniform grid of quotient order

\[
Q_k=T/d_k\ge2.
\tag{CS5}
\]

The full-grid mean sine-square is `1/2`, including `Q_k=2`.

For low orders `T<=D e^{t/4}`, consider band zero. If `T|d_0`, failure is impossible by (CS4). Otherwise each central-window draw population contains at least two complete quotient periods. Complete periods cover at least half its points, so every individual draw has expected sine-square at least `1/4`. Hoeffding bounds `Pr(E_0<1/8)<=e^{-r_0/32}`. The number of dyadic characters of order at most `D e^{t/4}` is below `2D e^{t/4}`, proving the first term of (CS2).

For high orders `T>D e^{t/4}`, every quotient period obeys `Q_k>e^{t/4}`. Call a draw small when its sine-square is at most `16e^{-t/2}`. On a shifted uniform grid, the union of the two small arcs occupies at most `4e^{-t/4}+2/Q_k<=6e^{-t/4}` of the grid. Each complete physical band has length divisible by `T`, hence its allowed coset population is a whole number of quotient periods.

The central windows are disjoint. Their smallest allowed population is at least `2^k m/(3r_kd_k)` for sufficiently large `m`. Summing their small-point counts and dividing by that lower bound shows that the average of the independent small-draw probabilities is at most `18e^{-t/4}`, which we enlarge to `20e^{-t/4}`. No individual high-order window is assumed to mix.

Condition (CS3) forces at least `ceil(15r_k/16)` small samples. The elementary symmetric polynomial bound gives

\[
\Pr\{\text{band }k\text{ obeys (CS3)}\}
\le2^{r_k}(20e^{-t/4})^{15r_k/16}
\le e^{-r_kt/8},\qquad t\ge64.
\tag{CS6}
\]

Independent bands, `b+1>=t/(4 ln2)`, and `r_k>=16L/ln L` give probability at most `exp[-(2/ln2)L]` for a high-order character. Union over fewer than `m` characters proves the second term of (CS2).

The constrained low-order count has increased by a factor `D`. Its logarithm is at most `t/8`, whereas `r_0` grows as `ln m/lnln m`, so the first term remains summable.

## AL3 can be imposed on the same sampling experiment

The frozen central-coset AL3 proof, `scratch-agent-coset-quasiuniform-long-insertion-61.md`, applies to exactly these independent window populations when `8d_k<=r_k`. Its failure bound can be taken as

\[
r_kd_k(7/8)^{r_k}+M_k^{-1},\qquad M_k=2^{k+1}m,
\tag{CS7}
\]

after a sufficiently large cutoff. This follows from its displayed small-modulus and medium-modulus bounds; large-modulus failure is impossible by the covering mesh. Under (CS1), `d_k=o(r_k)`, and these bounds are summable over dyadic phases.

Therefore the spectral and AL3 conditions can be imposed jointly by the union bound in the **unconditioned constrained-coset experiment**. Conditioning the draws on AL3 before invoking the independent spectral calculation would not be justified. The central-window geometry still gives the original quasiuniform mesh and exact phase cardinality.

## One globally compatible increasing coset schedule

The local theorem can be fitted into the registered finite-word selection. For the physical phase `[H,2H)`, choose a nondecreasing dyadic modulus

\[
d_H=\max\{4,\text{largest power of two at most }e^{t(H)/32}\},
\qquad t(H)=2\sqrt{\ln\ln H},
\tag{CS8}
\]

above a sufficiently large fixed cutoff. Constrain every regular gap in that phase to `1 mod d_H`. Powers of two make the schedule nested: `d_H` divides `d_{H'}` whenever `H<=H'`.

For a controlled old window based at `m`, all its lower endpoints satisfy `H<=2^{b(m)}m`. Since `b(m)=O(sqrt(lnln m))`, for sufficiently large `m` one has `t(H)<=t(m)+1`. Consequently

\[
\max_{H\text{ in window}}d_H
\le e^{(t(m)+1)/32}\le e^{t(m)/8},
\]

so (CS1) holds at every controlled base. The finitely many cutoff choices can use the original valid baseline. Sum (CS2) and the phase AL3 failure bounds above a large cutoff until the total is below one, as in the registered finite-`N` construction. Thus there exist finite words with the same budget order, phase mesh, AL3 requirements and all registered weighted spectral requirements, while the regular old gaps above any fixed phase are all `1 mod d_H` for its slowly growing modulus.

The mandatory dyadic and three-quarter anchors are `0 mod d_H`, and endpoint records are `-1 mod d_H`, once the phase is large enough that `d_H|H/4`. This gives exactly the prefix residue structure in the already proved triangular-coset source note. Its single-stage source extends to arbitrarily longer arrays, as proved next; hence its lower can be placed below a fitting full spectral window rather than relying on an uncontrolled near-top target.

### Repeating the actual triangular source in a longer array

Fix a regular target `q=dL+1`, put `c=L+1`, and assign all positions `i` numerical ranks in lexicographic order of

\[
\left(\lfloor i/d\rfloor+c\min(i\bmod d,d-1-i\bmod d),\ i\right).
\tag{CS9}
\]

The frozen triangular-coset proof shows that every old gap `g>q` with residue `0,1,-1 mod d` is sorted on this one permutation, including boundary ties. Thus the whole old prefix is inert.

In each physical `q` chain choose the first index whose residue is `d/2`, then repeat every `d` chain positions. At each such start, its next `ell=d/4` entries have raw score decreasing by exactly one at each step, and therefore their numerical ranks strictly decrease. The windows are disjoint within a chain and the physical chains are disjoint. A chain with `n_r` positions contains at least `n_r/d-2` such complete windows. Summing over the `q` roots gives at least `N/d-2q` windows. For `N>=4dq`, this is at least `N/(2d)`. Since `d>=8` implies `binom(d/4,2)>=d^2/64`, the actual full target pass satisfies

\[
W_q\ge\frac{N}{2d}\binom{d/4}{2}\ge Nd/128.
\tag{CS10}
\]

This remains valid when `N` is large enough to contain every old spectral band. Thus a prefix-inert single-stage lower `W_q=Omega(N d_H)` can coexist with all weighted spectral conditions, with `d_H` tending to infinity much more slowly than the AL3-only example. It uses one numerical permutation and complete actual prefix passes; it does not add the source's stage cost to costs of other sources.

This compatibility rules out deriving a universal constant per-pass `O(N)` bound from these weighted conditions alone. It does **not** rule out a full-word `O(B)` bound: one paid stage of size `N d_H` is far below `B`, and a band or multi-band trajectory lower requires its own proof. Nor does this existence result replace the registered lexicographically first unconstrained selection by a constrained selection. Its scope is the sufficiency of the stated selection properties, rather than the behavior of that specific tie-breaking rule.

## Status

The probability proof above is analytic. The independent verifier `verify_agent_coset_weighted_spectral_compatibility_61.py` passed all 5,115 character-grid cases, 24,980 shifted small-arc bounds, 14,988 low-order window means, and 97 probability-constant cases. It additionally checked four longer triangular numerical sources, 2,288 disjoint reversed windows, and 1,218,720 old-prefix comparisons. Its audit is `scratch-agent-coset-weighted-spectral-compatibility-audit-61.json`. No finite sample is offered as an asymptotic cost theorem. Actual periodic-band trajectory analysis remains assigned separately. The new conclusion is the compatibility of a slowly growing coherent coset with the **same weighted spectral threshold**, rather than an aggregate traffic lower.
