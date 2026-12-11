# Exact affine pass folding, an annihilation obstruction, and the sharp factor-four barrier

Independent retree_61 note, 2026-10-11. This note analyzes the same periodic numerical trajectory as the affine coset-band note. It does not splice fresh band profiles into a lower bound. The sharp counterexample below concerns a proposed inverse-pass inequality on a class of stable windows; it is not claimed to occur on the registered initial triangle's orbit.

## Verified literature interface

Gorsky, Mazin and Vazirani, *Affine permutations and rational slope parking functions*, [arXiv:1403.0303](https://arxiv.org/abs/1403.0303), Definition 2.8, define an affine permutation by periodicity `w(i+d)=w(i)+d` and the normalized window sum. Our `w(i)=i+v_{i mod d}`, `sum v=0`, has exactly this form after shifting the index convention from zero to one. Definition 2.13 defines `g`-stable by `w(i+g)>w(i)`, exactly the complete-gap sortedness condition here. Lemmas 2.15--2.16 describe these stable windows through a Sommers region isometric to a dilated fundamental alcove. Definitions 3.8--3.9 and Proposition 3.19 give inversion-based parking labels and their behavior under ordinary adjacent affine generators.

Those are static definitions, classifications, and adjacent-generator formulas. The paper does not supply a repeated Shellsort-pass persistence theorem. The pass-folding formula below is proved directly from actual periodic exchanges; the reference motivates its alcove coordinates, rather than certifying the new temporal claims.

The paper was downloaded to `tmp/pdfs/gorsky-mazin-vazirani-affine-1403.0303.pdf`; its relevant definitions on PDF page 6 were rendered and visually checked.

## 1. Canonical folding computes an actual complete pass

Suppose `X_i=i+v_{i mod d}` is a bijection of the integers and `sum v=0`. Let `q>0`, `s=q mod d`, and `gcd(s,d)=1`. Order the residues by `a_j=js mod d`, `0<=j<d`, and set

\[
y_j=v_{a_j}+qj,\qquad P=dq.
\tag{AF1}
\]

An inverted periodic `q` edge between residues `a_j,a_{j+1}` changes the two errors to `q+v_{a_{j+1}}` and `v_{a_j}-q`. In `y` coordinates it swaps adjacent coordinates. At the wrap edge it swaps them with opposite translations by `P`. Thus all such exchanges preserve the multiset of residues `y_j mod P` and their total sum.

These residues are distinct. A collision would say `v_{a_j}-v_{a_k}=q(k-j+nd)` for some integer `n`. Positions starting at residue `a_j` and differing by that nonzero multiple of `q` would have the same numerical key, contradicting the bijectivity of `X`.

At the complete sorted checkpoint, `q`-stability is precisely

\[
z_0<z_1<\cdots<z_{d-1}<z_0+P.
\tag{AF2}
\]

The strict inequalities follow from distinct numerical keys. There is a unique lift of the conserved residues satisfying (AF2) and the conserved sum. To compute it, sort the representatives `0<=R_0<...<R_{d-1}<P`, put

\[
K=(\sum_jy_j-\sum_jR_j)/P=dc+h,\qquad 0\le h<d,
\]

and take

\[
(z_0,\ldots,z_{d-1})
=(R_h,\ldots,R_{d-1},R_0+P,\ldots,R_{h-1}+P)+cP.
\tag{AF3}
\]

The output error vector is exactly `v'_{a_j}=z_j-qj`. Indeed, a strictly ordered lift of width less than `P` must be a cyclic rotation of the ordered residues with one wrap; its sum fixes both the global translation and the rotation. Actual inversion sorting terminates in such a lift and preserves its residues and sum, so it produces (AF3). This gives an `O(d log d)` formula for the same output as the inversion-count recurrence, not a different sorting rule.

In particular all circle characters of these torus residues are invariant through the pass. For `s=±1`, this is the parent's invariant

\[
\chi_t(v;q,s)=\frac1d\sum_a
 \exp\left(\frac{2\pi it}{d}\left[a+\frac{s v_a}{q}\right]\right).
\tag{AF4}
\]

The inverse character orientation only reindexes or conjugates it. For `1<=t<d`, the uniform phases of the identity window have zero character. Comparing each perturbed phase with that uniform grid gives the necessary energy floor

\[
\sum_av_a^2\ge\frac{d^3q^2}{4\pi^2t^2}|\chi_t(v;q,s)|^2.
\tag{AF5}
\]

This follows from `|exp(ix)-exp(iy)|<=|x-y|` and Cauchy--Schwarz. It is a mode-specific lower, not an upper on traffic.

## 2. A strict integer-path lemma

**Lemma.** Let `alpha:Z->Z` be a bijection with `alpha(i+d)=alpha(i)+d`, and suppose every adjacent increment lies in `[-1,2]`. Then `alpha` is a global shift followed by disjoint adjacent transpositions. If `sum_{a=0}^{d-1}(alpha(a)-a)=0`, the global shift is zero and `|alpha(a)-a|<=1` everywhere.

**Proof.** Zero increments are excluded by injectivity. A run of two or more negative increments would consist of steps `-1`. Its first subsequent positive step, of size one or two, lands on an already visited value. Such a positive step must eventually occur because periodicity makes `alpha(i)->+infinity` as `i->+infinity`. Thus every `-1` is isolated. If a negative edge sends `x` to `x-1`, its preceding positive edge cannot have size one, which would have already visited `x-1`; its following positive edge cannot have size one, which would return to `x`. Both flanking edges therefore have size two.

Swap the values at every negative adjacent pair. These pairs are disjoint. Near one such pair the old values are `(x-2,x,x-1,x+1)`, and the new ones are `(x-2,x-1,x,x+1)`. This operation makes the entire sequence strictly increasing, including neighboring corrected pairs. It remains a bijection of the integers; every strictly increasing bijection of the integers is `i->i+c`. Undoing the disjoint adjacent swaps proves the structural claim. Each swap contributes total displacement zero per period, so normalization gives `dc=0`, hence `c=0`.

## 3. A negative anchor cannot exactly annihilate a wide stable window

Let `q=−1 mod d`, and suppose the entering window is also sorted at a positive-residue gap `p=1 mod d` and an older negative-residue gap `Q=−1 mod d`, with

\[
p<2q,\qquad Q<3q.
\tag{AF6}
\]

If the complete `q` output is the identity, conserved residues imply `v_a=qk_a` with integers `sum k=0`, and `alpha(a)=a-k_a` is an affine bijection. Retained stability gives

\[
-1\le k_{a+1}-k_a\le2,
\]

so `alpha` has adjacent increments in `[-1,2]`. The lemma yields `|k_a|<=1`; consequently

\[
\max_a|v_a|\le q,\qquad E_{\rm before}\le dq^2.
\tag{AF7}
\]

Thus a window of energy comparable with `q^2d^3` cannot collapse exactly to identity under this negative anchor while retaining those two old stability constraints.

There is a precise small-output extension. Let the actual output be `e`, with `max|e|<=H`, and assume

\[
p+2H<2q,\qquad Q+2H<3q.
\tag{AF8}
\]

The conserved residues pair input residue `a` with output residue `b` and give an affine bijection `alpha` satisfying

\[
v_a=q(a-\alpha(a))+e_{\alpha(a)\bmod d}.
\]

Taking adjacent differences and using retained stability and `|delta e|<=2H` shows again that `alpha` has increments in `[-1,2]`. Normalized input and output means cancel its global shift. Therefore

\[
\max|v|\le q+H.
\tag{AF9}
\]

This excludes collapse to an output of very small maximum error. It does not establish a constant fraction of the original `d`-scale energy.

## 4. Factor four is sharp on the stability cone and in its unimodal continuum model

A proposed stronger route asks for `E_before<=C E_after+C q^2d` with `C<4`, since the next dyadic normalization multiplies by four. The two old stability conditions alone cannot imply this inequality. The limiting counterexample has cyclically unimodal entering and output profiles. Exact discrete output unimodality is checked in the examples below, but is not proved for every member of the family; the stronger discrete no-go with that additional hypothesis remains conditional on such a proof.

Let `d` tend to infinity through powers of two, take `q=dL-1` with `L` tending to infinity, put `c=L-4`, `h=floor(d/3)`, and define

\[
H_a=\begin{cases}2a,&0\le a\le h,\\
\max(0,3h-a),&h<a<d.
\end{cases}
\]

Let `pi_a` rank residues in the order `(-H_a,a)`, and use the distinct-key affine vector

\[
v_a=dcH_a+\pi_a-a-c\sum_bH_b.
\tag{AF10}
\]

Its sum is zero and its numerical residues form a permutation. Each correction `pi_a-a` has magnitude less than `d`. The height slopes lie between `-1` and `2`, so (AF10) is sorted at `p=q+2` and at `Q=2q+1`: its forward drop is at most `dc+2d<p`, and its backward drop at most `2dc+2d<Q`. Both are the required positive and negative residue classes. The rank-order correction preserves cyclic unimodality.

In the continuum limit, the entering normalized error `v_a/(dq)` tends to

\[
f(x)=\begin{cases}2x-1/3,&0\le x\le1/3,\\2/3-x,&1/3\le x\le1,\end{cases}
\qquad \int_0^1 f^2=1/27.
\tag{AF11}
\]

Its negative torus phase `x-f(x) mod 1` has density two on `[0,1/3]` and one-half on `[1/3,1]`. The opposite phase used by the sorted coordinates therefore has density one-half on `[0,2/3]` and two on `[2/3,1]`. Its representative mean is `2/3`; (AF3) fixes the lift mean at `1/2`, so the cyclic cut fraction tends to `5/6` with global translation `-1`.

Applying its elementary inverse distribution gives the output, in the negative-cycle coordinate,

\[
g(x)=\begin{cases}
-x/2-1/12,&0\le x\le1/6,\\
x-1/3,&1/6\le x\le1/2,\\
-x/2+5/12,&1/2\le x\le1,
\end{cases}
\qquad \int_0^1g^2=1/108.
\tag{AF12}
\]

This continuum output is another cyclically unimodal triangle, with half the range. Riemann sums converge to the entering distribution; the limiting distribution has a continuous strictly increasing inverse, so the sorted representatives and their canonical lifts converge in squared mean to (AF12). Thus

\[
\frac{E_{\rm before}}{q^2d^3}\longrightarrow1/27,
\qquad\frac{E_{\rm after}}{q^2d^3}\longrightarrow1/108.
\tag{AF13}
\]

The additive `Cq^2d` term is negligible at this scale. Hence every fixed `C<4` fails on this stability cone. It also fails in the continuum model with both profiles cyclically unimodal. This sharp obstruction does not rule out an inverse inequality using additional properties of the particular actual trajectory, or an exact discrete hypothesis not yet verified along the entire counterexample family.

## Verification and remaining scope

The independent verifier `verify_agent_affine_alcove_folding_61.py` passed 1,152 canonical passes against the existing exact inversion-count recurrence, 11,904 character invariance/energy-floor checks, 10,422 exhaustively generated small normalized affine path candidates (15 met the path hypotheses), 60 exact annihilation windows, and five rank-correct sharp-family examples with stable, unimodal endpoints. Its audit is `scratch-agent-affine-alcove-folding-audit-61.json`. Numerical ratios are checks of the formulas, rather than the proof of (AF13).

The remaining same-orbit issue is quantitative reserve after successive positive meshes and mandatory negative anchors. Exact folding and the integer-path obstruction constrain its possible collapse, but the factor-four example shows why a straightforward strict inverse-variance contraction is unavailable from the coarse stability cone.
