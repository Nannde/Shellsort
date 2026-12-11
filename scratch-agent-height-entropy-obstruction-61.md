# A short completed-prefix obstruction to footrule plus bounded height entropy

Independent research note for §§95,111,114,116. No shared-main-text edits.

## 1. A two-pass orbit with quadratic footrule stalls

Let $D=3m$ and use the legal schedule $(3,1)$, with $m$ sufficiently large that gap 3 is below $D$. Define
\[
 x_m=(2m,m,0,\;2m+1,m+1,1,\;\ldots,3m-1,2m-1,m-1).
 \tag{E1}
\]
Each modulo-3 residue chain is strictly increasing, so the completed gap-3 prefix is a no-op. This is an actual completed Shellsort prefix and a common fixed-image permutation, rather than a formal arbitrary state.

### Theorem E: exact final cost and exact number of stalled exchanges

For $x_m$, the final gap-1 insertion pass has
\[
 M=\frac{3m(m+1)}2,
 \qquad
 \mathcal F(x_m)=2m(m+1)+\left\lfloor\frac{m^2}2\right\rfloor.
 \tag{E2}
\]
Exactly
\[
 S_m:=M-\frac{\mathcal F(x_m)}2
 =\left\lfloor\frac{(m+1)^2}4\right\rfloor
 =\Theta(D^2)
 \tag{E3}
\]
of its actual swaps have zero footrule drop. Every other swap drops footrule by exactly 2.

**Proof.** All residue lists are increasing. For every ordered pair of distinct residue bands in high-to-low order, an inversion arises exactly when the high-band element with index $i$ precedes the low-band element with index $j$, equivalently $i\le j$. There are three band pairs, each contributing $m(m+1)/2$, giving $M$.

For high ranks $2m+i$ at positions $3i$, displacement has absolute value $2m-2i$, and the total is $m(m+1)$. For low ranks $i$ at positions $3i+2$, the absolute displacement is $2i+2$, with the same total. For middle ranks $m+i$ at positions $3i+1$, the absolute displacement is $|2i+1-m|$. Summing this arithmetic progression gives $\lfloor m^2/2\rfloor$, proving (E2).

For any adjacent physical inversion swap of ranks $a>b$ at positions $i,i+1$, the footrule difference is 2 if $b\le i<a$ and 0 otherwise. This follows directly by expanding the two affected absolute displacements; the swap never increases footrule. The final state has footrule zero, so the number of swaps with drop 2 is exactly $\mathcal F(x_m)/2$. Subtracting from $M$ gives (E3). These facts concern the actual standard insertion sequence, independent of any proposed ordering of swaps. ∎

## 2. Precise entropy-repair obstruction

Suppose a proposed identity-normalized terminal inventory has the form
\[
 U_D(x)=\frac12\mathcal F(x)+B_D(x)-B_D(\mathrm{id}),
 \tag{E4}
\]
where the correction has subquadratic upward range
\[
 \sup_x[B_D(x)-B_D(\mathrm{id})]=o(D^2).
 \tag{E5}
\]
Then $U_D$ cannot uniformly upper-bound the remaining actual moves at completed-prefix outputs. Indeed the two-pass family above has
\[
 M-U_D(x_m)
 =\left\lfloor\frac{(m+1)^2}4\right\rfloor
   -[B_D(x_m)-B_D(\mathrm{id})]>0
\]
for sufficiently large $m$.

Consequently, it also cannot be a telescoping move-payment potential whose per-comparison or per-pass decrease pays the whole future cost: such a payment rule would imply precisely the upper contradicted above. This argument allows arbitrary nonlinear or nonlocal $B_D$. For a history- or lineage-dependent correction, the same contradiction holds if its net entry-minus-final correction is uniformly $o(D^2)$ along these actual traces; a fixed identity baseline must not be silently substituted for a varying terminal history.

A concrete relevant class is normalized entropy of residue-height allocations. For rank threshold $t$, let $\ell_{t,r}$ count ranks below $t$ in residue $r\pmod3$ and put
\[
 p_{t,r}=\ell_{t,r}/t,\qquad
 H_t=-\sum_{r=0}^2p_{t,r}\log p_{t,r}
 \quad(1\le t<D),
\]
with $0\log0=0$. Each $H_t$ lies in $[0,\log3]$. Any fixed combination $B_D=\sum_t c_t H_t$ with $\sup_t|c_t|=O(1)$ has total range $O(D)$, and even $\sum_t|c_t|=O(D\log D)$ remains too small. The obstruction is valid for these nonlinear height entropies, not merely fixed additive inversion weights.

More generally, if the leading coefficient is $\alpha_D\mathcal F$ and the correction is $o(D^2)$, (E2) forces
\[
 \liminf\alpha_D\ge\lim\frac{M}{\mathcal F(x_m)}=\frac35.
 \tag{E6}
\]
Here the liminf is along the subsequence $D=3m$. In particular the tempting coefficient $1/2$, which pays each nonstall adjacent swap exactly, is inadequate after a genuine constant-width residue prefix.

This does not exclude a larger footrule coefficient with dynamically recycled correction, a correction of quadratic range, unnormalized height energy, ancestry-aware flow, cross-threshold interactions, or a spectrum-dependent certificate at a more restrictive prefix. It specifically excludes using a subquadratic correction to repair the $\mathcal F/2$ terminal on all completed-prefix outputs.

## 3. Red-team checks against the mandated families

For the §95 $(2,1)$ family
\[
 y_m=(m,0,m+1,1,\ldots,2m-1,m-1),
\]
its gap-2 prefix is a no-op and the final cost is $m(m+1)/2$. Its footrule is $m(m+1)$, so $M=\mathcal F/2$ and every final swap drops footrule by 2. That sharp rank-product obstruction therefore does not detect the entropy-repair failure: three residue bands suffice to introduce a quadratic deficit absent for two bands.

For §114's all-gap triangular span-one orbit on $D=2m$, $\mathcal F(x_0)=2m^2$ and $M=m^2$. Every actual exchange has consecutive ranks, and an inverted placement of ranks $(k,k-1)$ necessarily straddles the corresponding sorted boundary in this orbit. The exact positions from §114 show all exchanges drop footrule by 2. Thus its linear rank-pair rebirth multiplicity likewise does not create a footrule stall deficit: it is a separate test of lineage multiplicity and weighted rectangle energy. Its $V=m^3$ versus $M=m^2$ remains the warning against conflating threshold area with moves.

The new family (E1) is complementary: it uses only two passes, has no need for rank-pair rebirth, and forces $\Theta(D^2)$ actual footrule stalls. A proposed nonlinear lineage potential must pass all three red-team families, since they expose different failures.

## 4. Diagnostic check

An inline standard-insertion simulation for $m=2,\ldots,100$ checks the no-op gap-3 prefix, final move count, initial footrule, and exact number of zero-drop swaps in (E2)--(E3). These finite checks supplement the closed-form proof and do not establish it. No shared verifier file is modified.

## 5. An exact nonlinear stall inventory, and its complete-pass rebirth

There is an exact position-coupled correction to footrule on the final gap-1 phase:
\[
 S(x):=\operatorname{Inv}(x)-\mathcal F(x)/2\ge0.
 \tag{E7}
\]
Its nonnegativity follows without a separate permutation inequality: adjacent inversion sorting performs exactly $\operatorname{Inv}(x)$ swaps, each dropping footrule by at most 2, and ends with footrule zero. During such a phase,
\[
 \Delta S=1-\Delta\mathcal F/2\in\{0,1\}.
 \tag{E8}
\]
It decreases by one exactly at a footrule-stall swap and remains unchanged at every other swap. Therefore $S(x)$ is exactly the number of future footrule stalls in any adjacent inversion sorting sequence. This explains the quadratic deficit in (E3) and gives a genuine nonlinear/position-dependent correction; however $\mathcal F/2+S$ is simply ordinary inversion count, so the identity itself is not a smaller complexity certificate.

Across a nonadjacent swap of ranks $a>b$ at positions $i<j$, let $N$ count middle tokens whose ranks lie strictly between $b$ and $a$, and let
\[
 L=\bigl(\min(j,a)-\max(i,b)\bigr)_+
\]
be the ordinary length of intersection of physical interval $[i,j]$ with rank interval $[b,a]$. Direct expansion of the affected displacements gives $\Delta\mathcal F=2L$, while §111 gives $\Delta\operatorname{Inv}=1+2N$. Hence the exact dynamic birth law is
\[
 \boxed{\Delta S=1+2N-L.}
 \tag{E9}
\]
The sign can be negative even across a **complete actual pass**. At $D=6$, start from
\[
 x=(2,4,0,5,1,3),\qquad \text{schedule }(3,1).
\]
The gap-3 pass has one swap, between positions 1 and 4 and ranks 4 and 1; its other comparisons do not swap. It gives
\[
 y=(2,1,0,5,4,3).
\]
Here $N=0$, $L=3$, so (E9) gives $\Delta S=-2$. Numerically
\[
 (\operatorname{Inv}(x),\mathcal F(x),S(x))=(7,14,0),
 \qquad
 (\operatorname{Inv}(y),\mathcal F(y),S(y))=(6,8,2).
\]
Thus a larger-gap pass can create the exact correction that final gap 1 needs, even though both ordinary inversions and footrule decrease. This demonstrates a real completed-pass obstacle to promoting the final-phase stall inventory into a globally monotone nonlinear potential. Any refined lineage flow would have to pay these births using the negative term $L-1-2N$, or obtain a schedule-specific bound on their total, rather than merely bounding the inventory at one threshold or residue checkpoint.
