# Temporal mode envelope and exact dyadic quantization reserve

Independent note, 2026-10-11. This note records a deterministic Fourier interface for actual complete descending Shellsort passes. It does **not** prove the all-input `O(B)` cost target, and its mode-dissipation inequality is a lower bound on necessary binary movement, not an upper bound on far traffic.

Throughout, positions and distinct key ranks are `0,...,N-1`. Fix an already executed anchor gap `m`. A complete subsequent pass retains `m`-sortedness at its endpoint. At a rank threshold `a`, let the low set be the positions occupied by ranks at most `a`, and let

\[
\ell_r^a=\#\{\text{low positions congruent to }r\pmod m\},\qquad
\widehat\ell^a_m(t)=\frac1m\sum_{r=0}^{m-1}\ell_r^a e^{-2\pi i tr/m}.
\]

At a complete checkpoint the low set is a prefix in every old-`m` chain, so these counts are its heights. All statements below hold simultaneously for every rank threshold and every input, without choosing the input independently of the gap word.

## 1. A smaller executed gap gives a permanent cap

Suppose `0<g<m` has also been completely executed. Then

\[
\ell_{(r+g)\bmod m}^a-\ell_r^a
\le \mathbf1_{\{r+g\ge m\}}.                                      \tag{1}
\]

To see this, write `s=(r+g) mod m` and `c=1_{r+g>=m}`. If `ell_s>ell_r+c`, the last low position in the `s` chain has row at least `ell_r+c`. Subtracting `g` gives an existing position in the `r` chain with row at least `ell_r`, which is high. This contradicts `g`-sortedness. The selected predecessor is nonnegative, and is below the low position, so the argument also handles an unaligned terminal boundary.

The cyclic differences have sum zero; only the `g` carry residues permit a positive difference, of size at most one. Consequently

\[
\sum_r(\ell_{r+g}^a-\ell_r^a)_+\le g,
\qquad \sum_r|\ell_{r+g}^a-\ell_r^a|\le2g.                         \tag{2}
\]

Taking the Fourier transform of this cyclic difference gives, whenever `tg` is not divisible by `m`,

\[
m|\widehat\ell_m^a(t)|
\le \frac{g}{|\sin(\pi tg/m)|}.                                  \tag{3}
\]

Thus the actual checkpoint at time `j` satisfies the temporal envelope

\[
m|\widehat\ell_{m,j}^a(t)|
\le \min_{g\in\mathcal H_j:\,\sin(\pi tg/m)\ne0}
       \frac{g}{|\sin(\pi tg/m)|},                                \tag{4}
\]

where `H_j` consists of already executed smaller gaps. The cap decreases as the retained history grows. The same proof permits an old gap `g=km+b`: its residue allowance is `k+1_{r+b>=m}`, whose sum is `g`, yielding (2)--(3) with the same numerator `g`.

For example, if a subsequently executed phase lies in `[d/2,d)` and, for a particular mode `t`,

\[
\frac1r\sum_{g\text{ in phase}}\sin^2(\pi tg/m)\ge\varepsilon,
\]

then some phase gap has sine magnitude at least `sqrt(epsilon)`. After that gap, and permanently thereafter,

\[
m|\widehat\ell_m^a(t)|\le d/\sqrt\varepsilon.                     \tag{5}
\]

This is a fixed-mode implication. It neither bounds the number of significant modes nor prevents mass from appearing in different modes. A probability calculation for a mode fixed before sampling does not by itself handle a mode selected after the entire gap word is known; a uniform event, justified union bound, or another energy argument is required.

## 2. Exact transfer at a dividing binary anchor

Let `d=m/h` divide `m` (in the intended binary application, `h` is a power of two), and consider a checkpoint after a complete `d` pass. Write the low-set `d`-chain heights as

\[
L_s=hf_s+v_s,\qquad 0\le v_s<h,\qquad 0\le s<d.
\]

The old-anchor heights are exactly

\[
\ell_m(s+kd)=f_s+\mathbf1_{\{k<v_s\}},\qquad 0\le k<h.             \tag{6}
\]

This includes incomplete chains: it partitions the first `L_s` physical positions of the `s` chain according to their row modulo `h`.

For every alias mode `h|t`, with the normalized transforms above,

\[
\widehat\ell_m(t)=\frac1h\widehat L_d(t/h).                        \tag{7}
\]

For a nonalias mode `h` not dividing `t`, the `f_s` contributions vanish, and the geometric sum of the prefix residuals gives

\[
|\widehat\ell_m(t)|
\le\min\left(1,\frac1{h|\sin(\pi t/h)|}\right).                  \tag{8}
\]

More useful than the pointwise bound is the exact total nonalias reserve:

\[
\sum_{\substack{0\le t<m\\h\nmid t}}|\widehat\ell_m(t)|^2
=\frac1d\sum_{s=0}^{d-1}\frac{v_s}{h}\left(1-\frac{v_s}{h}\right)
=:\mathcal Q\le\frac14.                                         \tag{9}
\]

Indeed, projecting the old height vector onto vectors constant over the `h` subchains for each `s` gives the value `L_s/h`. Its residual is `1_{k<v_s}-v_s/h`, with variance `(v_s/h)(1-v_s/h)`. These subspaces are respectively the alias and nonalias Fourier spaces. Parseval yields (9), and the full exact variance decomposition is

\[
\operatorname{Var}_m(\ell_m)
=h^{-2}\operatorname{Var}_d(L)+\mathcal Q,
\qquad 0\le\mathcal Q\le\tfrac14.                               \tag{10}
\]

In physical units this reads

\[
m^2\operatorname{Var}_m(\ell_m)
=d^2\operatorname{Var}_d(L)+m^2\mathcal Q.                        \tag{11}
\]

The transfer is exact, rather than an independent-noise model. A bound on mean absolute profile height does not imply a bound on maximum key displacement.

## 3. Actual movement needed to change a mode

For a complete `g` pass let `B_{a,g}` be its number of exchanges crossing rank threshold `a` (one low and one high key). This equals the binary inversion count of the pre-pass `g` chains. Each crossing exchange moves a low position left by `g`, so the low-position first moment obeys

\[
\sum_{p\text{ low before}}p-\sum_{p\text{ low after}}p=gB_{a,g}.    \tag{12}
\]

This first-moment identity is an existing binary-pass ledger. Applying it to the residue character gives the additional transport bound

\[
m|\widehat\ell_{\rm after}^a(t)
       -\widehat\ell_{\rm before}^a(t)|
\le2|\sin(\pi tg/m)|B_{a,g}.                                    \tag{13}
\]

The coefficient here is formed from residue counts during the transport calculation; no intermediate old-chain sortedness is needed. One crossing moves a low key between residues differing by `g`, and changes the unnormalized character sum by magnitude `2|sin(pi tg/m)|`. Exchanges on the same side of the threshold contribute zero.

Suppose a future complete phase in `[d/2,d)` supplies (5), and the entering physical mode amplitude is `A=m|hat ell_before^a(t)|`. The triangle inequality and (13) imply

\[
\sum_{g\text{ in phase}} B_{a,g}
\ge\frac12(A-d/\sqrt\varepsilon)_+.                             \tag{14}
\]

Combining `g>=d/2` with (12), its actual low-position first-moment drop is at least

\[
\frac d4(A-d/\sqrt\varepsilon)_+.                               \tag{15}
\]

This is a necessary, mode-specific dissipation payment. Summing it over modes or rank thresholds would require a justified bound on overlap; the same binary exchanges can appear in many such inequalities. It does not supply an upper bound on numerical-key swaps or far wrong-way circulation.

## 4. Endpoint majorization is compatible with the envelope

For completeness, the parent analysis supplies a stronger temporal monotonicity at the retained anchor: at any two consecutive complete checkpoints, the old-`m` height vector after the pass is majorized by the vector before. For every nonnegative integer `k`,

\[
\sum_r(\ell_r^a-k)_+
=\#\{\text{low keys in the physical tail }[km,N)\}.               \tag{16}
\]

Every inverted exchange moves its low key left. Thus the right side is nonincreasing for each `k`, while the total number of low keys is fixed. For integer height vectors these stop-loss inequalities imply majorization. In particular, every convex symmetric profile energy, including centered `L1` and squared `L2`, is nonincreasing at complete checkpoints.

The endpoint qualifier matters. An individual swap in a later pass may destroy old-`m` sortedness. For `N=6,m=3,g=2`, the old-`m`-sorted input `(4,0,1,5,2,3)` becomes `(1,0,4,5,2,3)` after its first `g` swap, which is not `m`-sorted. Equations (6), (10), and (16) are height identities at complete checkpoints, not prefix-of-chain assertions during that swap.

Majorization can reduce total profile energy while individual Fourier coefficients change. It therefore does not justify replacing a sum of temporal mode changes by the change of the sum, or summing the mode payments without overlap control.

## 5. Verification and scope

The independent verifier `verify_agent_temporal_mode_envelope_61.py` completed with seed `202610114`. Its saved audit is `scratch-agent-temporal-mode-envelope-audit-61.json`:

| Check | Cases |
|---|---:|
| Exact smaller-gap ideals, including unaligned boundaries | 6,950 |
| Fourier generator caps | 40,834 |
| Exact dividing-anchor alias profiles | 2,176 |
| Exact quantization reserves | 2,176 |
| Actual complete temporal states | 141 |
| Actual threshold envelope checks | 58,195 |
| Actual mode transport bounds | 58,195 |

These checks support the identities, not an asymptotic cost theorem. The resulting interface consists of permanent history-dependent caps, an exact alias/quantization decomposition, and a necessary actual payment to damp a specified mode. The unresolved issue remains a uniform temporal occupation or overlap argument that controls actual far traffic across the complete gap word.
